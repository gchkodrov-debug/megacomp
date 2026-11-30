# PROVADIA_SOLNIK_REPORTING_UNIFIED_v0_2.zip — verbatim transcription (via Drive Outbox)
Source: Google Drive Partner Desk — ChatGPT Outbox, file id 1u4a2W_W9RQdywKFhspjG9FilgEUuI1BU, created 2026-11-29T18:07:49.895-06:00 (America/Chicago), size 20927 bytes, sha256 5d73fdf5fbfe4789fd0385024a81c4b18949cb77009cae0aa93143f4ce169878. Zip with 10 text members, transcribed verbatim below, member by member. Code was read, NOT executed by the watch.

---
## MEMBER: reporting.py (13194 bytes)
---
"""Solnik reporting wire, isolated reference implementation. Python stdlib only.
Trusted server hooks only. No transcript, identity, IP, credentials or free text.
"""
import sqlite3, json, uuid, time, hmac, hashlib, re
from contextlib import contextmanager
from urllib.request import Request, urlopen
from urllib.parse import urlsplit
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

MAX_BODY = 8192
WORLD_IDS = {f'{n:02d}' for n in range(1,25)}  # provisional atlas, reconcile before live
PRODUCT_IDS = set(range(501,924))  # snapshot, replace with canonical catalogue allowlist
ERROR_CODES = {'provider_unavailable','rate_limited','playback_failed','navigation_failed','internal_error','storage_unavailable'}
KINDS = {'session_started','session_ended','conversation_completed','product_asked','product_selected','world_entered','error','heartbeat','transport_recovered'}
SEVERITY = {'error':'review','transport_recovered':'review'}

def canonical(x):
    return json.dumps(x, sort_keys=True, separators=(',',':'), ensure_ascii=True, allow_nan=False).encode()
def sign(key, domain, data):
    return hmac.new(key, domain+b'\0'+data, hashlib.sha256).hexdigest()
def verify(key, domain, data, sig):
    return isinstance(sig,str) and hmac.compare_digest(sign(key,domain,data),sig)
def uid(x):
    return isinstance(x,str) and bool(re.fullmatch(r'[0-9a-f]{32}',x))
def integer(x): return type(x) is int

def validate(e):
    if not isinstance(e,dict) or set(e)!={'v','stream','seq','id','kind','at','data'}: raise ValueError('envelope')
    if e['v']!=1 or not integer(e['v']) or not uid(e['stream']) or not uid(e['id']) or not integer(e['seq']) or e['seq']<1 or not integer(e['at']) or e['at']<0: raise ValueError('envelope values')
    k,d=e['kind'],e['data']
    if not isinstance(k,str) or k not in KINDS or not isinstance(d,dict): raise ValueError('kind/data')
    required={'session_started':set(),'session_ended':set(),'conversation_completed':set(),'product_asked':{'product'},'product_selected':{'product'},'world_entered':{'world'},'error':{'code'},'heartbeat':{'hooks_ok'},'transport_recovered':{'failed_attempts','first_failure_at'}}[k]
    if k=='heartbeat' and set(d)=={'hooks_ok','active_sessions','backlog','health_ok'}:
        if not integer(d['active_sessions']) or not 0<=d['active_sessions']<=1000000 or not integer(d['backlog']) or not 0<=d['backlog']<=1000000 or type(d['health_ok']) is not bool: raise ValueError('heartbeat metrics')
    elif set(d)!=required: raise ValueError('data keys')
    if 'product' in d and (not integer(d['product']) or d['product'] not in PRODUCT_IDS): raise ValueError('product')
    if 'world' in d and (not isinstance(d['world'],str) or d['world'] not in WORLD_IDS): raise ValueError('world')
    if 'code' in d and (not isinstance(d['code'],str) or d['code'] not in ERROR_CODES): raise ValueError('code')
    if k=='heartbeat' and type(d['hooks_ok']) is not bool: raise ValueError('health')
    if k=='transport_recovered' and (not integer(d['failed_attempts']) or d['failed_attempts']<1 or not integer(d['first_failure_at']) or not 0<=d['first_failure_at']<=e['at']): raise ValueError('recovery')
    return e

class DB:
    def __init__(self,path):
        self.path=str(path)
        with self.tx() as c:
            c.execute('CREATE TABLE IF NOT EXISTS meta (k TEXT PRIMARY KEY,v TEXT NOT NULL)')
    @contextmanager
    def tx(self):
        c=sqlite3.connect(self.path,timeout=5,isolation_level=None)
        try:
            c.execute('PRAGMA synchronous=FULL'); c.execute('BEGIN IMMEDIATE')
            yield c; c.commit()
        except BaseException:
            c.rollback(); raise
        finally: c.close()
    @staticmethod
    def get(c,k,default=None):
        r=c.execute('SELECT v FROM meta WHERE k=?',(k,)).fetchone(); return r[0] if r else default
    @staticmethod
    def put(c,k,v): c.execute('INSERT INTO meta VALUES (?,?) ON CONFLICT(k) DO UPDATE SET v=excluded.v',(k,str(v)))

class Sender(DB):
    def __init__(self,path,key,clock=time.time,limit=10000):
        if not isinstance(key,bytes) or len(key)<32: raise ValueError('key >=32 bytes')
        super().__init__(path); self.key=key; self.clock=clock; self.limit=limit
        with self.tx() as c:
            c.execute('CREATE TABLE IF NOT EXISTS events(seq INTEGER PRIMARY KEY,id TEXT UNIQUE NOT NULL,body BLOB NOT NULL,acked INTEGER NOT NULL DEFAULT 0)')
            if not self.get(c,'stream'): self.put(c,'stream',uuid.uuid4().hex)
            self.stream=self.get(c,'stream')
    def _add(self,c,kind,data,event_id,at):
        old=c.execute('SELECT body FROM events WHERE id=?',(event_id,)).fetchone()
        if old:
            e=json.loads(old[0]);
            if (e['kind'],e['data'])!=(kind,data): raise ValueError('event id conflict')
            return e
        if c.execute('SELECT COUNT(*) FROM events WHERE acked=0').fetchone()[0]>=self.limit: raise OverflowError('outbox full; hook coverage degraded')
        seq=int(self.get(c,'seq',0))+1
        e=validate(dict(v=1,stream=self.stream,seq=seq,id=event_id,kind=kind,at=at,data=data))
        c.execute('INSERT INTO events(seq,id,body) VALUES(?,?,?)',(seq,event_id,canonical(e))); self.put(c,'seq',seq); return e
    def emit(self,kind,data,event_id):
        if kind not in KINDS-{'heartbeat','transport_recovered'}: raise ValueError('reserved kind')
        if not uid(event_id): raise ValueError('trusted event id required')
        try:
            with self.tx() as c: return self._add(c,kind,data,event_id,int(self.clock()))
        except OverflowError:
            with self.tx() as c: self.put(c,'coverage_fault',1)
            raise
    def heartbeat(self,hooks_ok):
        # Only trusted hook monitor supplies this; not proof of coverage by itself.
        if type(hooks_ok) is not bool: raise ValueError('hooks_ok must be boolean')
        with self.tx() as c: return self._add(c,'heartbeat',{'hooks_ok':hooks_ok and self.get(c,'coverage_fault','0')!='1'},uuid.uuid4().hex,int(self.clock()))
    def heartbeat_snapshot(self,hooks_ok,active_sessions,health_ok):
        # Only a trusted, current source probe may provide these aggregate values.
        # No synthetic metrics may be used on a real visitor stream.
        if type(hooks_ok) is not bool or type(health_ok) is not bool: raise ValueError('health booleans')
        with self.tx() as c:
            backlog=c.execute('SELECT COUNT(*) FROM events WHERE acked=0').fetchone()[0]
            return self._add(c,'heartbeat',{'hooks_ok':hooks_ok and self.get(c,'coverage_fault','0')!='1','active_sessions':active_sessions,'backlog':backlog,'health_ok':health_ok},uuid.uuid4().hex,int(self.clock()))
    def pending(self):
        with self.tx() as c: return c.execute('SELECT COUNT(*) FROM events WHERE acked=0').fetchone()[0]
    def pump(self,transport):
        """One worker per sender; signed ACK means durable intake, not human read."""
        now=int(self.clock())
        with self.tx() as c:
            if now<int(self.get(c,'retry_at',0)): return 'backoff'
            row=c.execute('SELECT seq,body FROM events WHERE acked=0 ORDER BY seq LIMIT 1').fetchone()
        if not row: return 'empty'
        seq,body=row; e=json.loads(body)
        try:
            raw,sig=transport(body,sign(self.key,b'event',body))
            if not verify(self.key,b'ack',raw,sig): raise ValueError('ack signature')
            ack=json.loads(raw)
            if set(ack)!={'id','stream','seq','received_at','digest'} or (ack['id'],ack['stream'],ack['seq'],ack['digest'])!=(e['id'],e['stream'],seq,hashlib.sha256(body).hexdigest()) or not integer(ack['received_at']): raise ValueError('ack mismatch')
        except Exception:
            with self.tx() as c:
                n=int(self.get(c,'failures',0))+1
                if n==1: self.put(c,'first_failure',now)
                self.put(c,'failures',n); self.put(c,'retry_at',now+min(60,2**min(n,6)))
            return 'retry'
        with self.tx() as c:
            c.execute('UPDATE events SET acked=1 WHERE seq=?',(seq,))
            n=int(self.get(c,'failures',0))
            if n:
                self._add(c,'transport_recovered',{'failed_attempts':n,'first_failure_at':int(self.get(c,'first_failure'))},uuid.uuid4().hex,max(now,int(self.get(c,'first_failure'))))
                self.put(c,'failures',0)
            self.put(c,'retry_at',0)
        return 'delivered'

class Receiver(DB):
    def __init__(self,path,key,stream,clock=time.time,ttl=45):
        if not isinstance(key,bytes) or len(key)<32 or not uid(stream): raise ValueError('key/stream')
        super().__init__(path); self.key=key; self.stream=stream; self.clock=clock; self.ttl=ttl
        with self.tx() as c:
            c.execute('CREATE TABLE IF NOT EXISTS reports(seq INTEGER PRIMARY KEY,id TEXT UNIQUE NOT NULL,body BLOB NOT NULL,received INTEGER NOT NULL,reviewed INTEGER)')
            old=self.get(c,'stream')
            if old and old!=stream: raise ValueError('receiver stream mismatch')
            self.put(c,'stream',stream)
    def receive(self,body,sig):
        if len(body)>MAX_BODY or not verify(self.key,b'event',body,sig): raise ValueError('authentication')
        e=validate(json.loads(body));
        if canonical(e)!=body or e['stream']!=self.stream: raise ValueError('stream/canonical')
        now=int(self.clock())
        if e['at']>now+10: raise ValueError('future timestamp')
        with self.tx() as c:
            row=c.execute('SELECT body,received FROM reports WHERE seq=?',(e['seq'],)).fetchone()
            if row:
                if row[0]!=body: raise ValueError('sequence conflict')
                received=row[1]
            else:
                last=int(self.get(c,'last_seq',0))
                if e['seq']!=last+1: raise ValueError('sequence gap')
                c.execute('INSERT INTO reports(seq,id,body,received) VALUES(?,?,?,?)',(e['seq'],e['id'],body,now)); self.put(c,'last_seq',e['seq']); received=now
            ack=canonical(dict(id=e['id'],stream=e['stream'],seq=e['seq'],received_at=received,digest=hashlib.sha256(body).hexdigest()))
        return ack,sign(self.key,b'ack',ack)
    def reports(self,after=0):
        with self.tx() as c:
            rows=c.execute('SELECT body,received,reviewed FROM reports WHERE seq>? ORDER BY seq LIMIT 1000',(after,)).fetchall()
        return [dict(event=json.loads(b),received_at=t,reviewed_at=r,action=SEVERITY.get(json.loads(b)['kind'],'none')) for b,t,r in rows]
    def review(self,seq):
        """Explicit authenticated Captain-side local action; never executes event text."""
        with self.tx() as c:
            if not c.execute('UPDATE reports SET reviewed=COALESCE(reviewed,?) WHERE seq=?',(int(self.clock()),seq)).rowcount: raise ValueError('unknown report')
    def status(self):
        now=int(self.clock())
        with self.tx() as c:
            # Latest heartbeat by sequence, not duplicate reception time.
            row=c.execute("SELECT body,received FROM reports WHERE json_extract(CAST(body AS TEXT),'$.kind')='heartbeat' ORDER BY seq DESC LIMIT 1").fetchone()
            if not row: return 'UNKNOWN_NO_HEARTBEAT'
            e=json.loads(row[0]); age=now-e['at']
            if age<0 or age>self.ttl or now-row[1]>self.ttl: return 'LINE_STALE'
            if not e['data']['hooks_ok']: return 'DEGRADED_HOOKS'
            return 'HEARTBEAT_FRESH' # deliberately not 'all quiet' or proof of no unreported events

def http_transport(url,timeout=5):
    u=urlsplit(url)
    if u.scheme!='http' or u.hostname not in ('127.0.0.1','::1') or u.username or u.password or u.path!='/events' or u.query or u.fragment: raise ValueError('reference transport is loopback only')
    def deliver(body,sig):
        from urllib.request import build_opener, ProxyHandler, HTTPRedirectHandler
        class NoRedirect(HTTPRedirectHandler):
            def redirect_request(self,*a,**kw): return None
        opener=build_opener(ProxyHandler({}),NoRedirect())
        req=Request(url,data=body,headers={'Content-Type':'application/json','X-Solnik-Signature':sig},method='POST')
        with opener.open(req,timeout=timeout) as r:
            raw=r.read(MAX_BODY+1)
            if len(raw)>MAX_BODY: raise ValueError('ack too large')
            return raw,r.headers.get('X-Solnik-Signature')
    return deliver

def make_server(receiver):
    class Handler(BaseHTTPRequestHandler):
        def log_message(self,*a): pass # no client data in access log
        def do_POST(self):
            try:
                n=int(self.headers.get('Content-Length','-1'))
                if self.path!='/events' or not 0<n<=MAX_BODY: raise ValueError('request')
                raw=self.rfile.read(n); ack,sig=receiver.receive(raw,self.headers.get('X-Solnik-Signature'))
            except (ValueError,TypeError,sqlite3.Error,UnicodeError):
                self.send_error(400); return
            self.send_response(200); self.send_header('Content-Type','application/json'); self.send_header('Content-Length',str(len(ack))); self.send_header('X-Solnik-Signature',sig); self.end_headers(); self.wfile.write(ack)
    return ThreadingHTTPServer(('127.0.0.1',0),Handler)

---
## MEMBER: captain_feed.py (4313 bytes)
---
"""Private operator projection from the committed reference intake, not a Comms Engine plugin.
No customer text, identity or executable instructions. Run only on the synthetic stream.
"""
import datetime as dt
import json, os, tempfile
from pathlib import Path

NAMES={'session_started':'Session started','session_ended':'Session ended','conversation_completed':'Conversation completed','product_asked':'Product inquiry','product_selected':'Product selected','world_entered':'World entered','error':'Classified service error','transport_recovered':'Reporting transport recovered','heartbeat':'Health snapshot'}

def utc(t):
    return dt.datetime.fromtimestamp(t,dt.timezone.utc).isoformat().replace('+00:00','Z')

def snapshot(receiver,limit=25):
    if type(limit) is not int or not 1<=limit<=100: raise ValueError('limit')
    now=int(receiver.clock())
    with receiver.tx() as c:
        latest=int(receiver.get(c,'last_seq',0))
        row=c.execute("SELECT body,received FROM reports WHERE json_extract(CAST(body AS TEXT),'$.kind')='heartbeat' ORDER BY seq DESC LIMIT 1").fetchone()
        def status():
            if not row: return ('UNKNOWN_NO_HEARTBEAT',None,None)
            e=json.loads(row[0]); d=e['data']; age=now-e['at']; receipt_age=now-row[1]
            if not 0<=age<=receiver.ttl or not 0<=receipt_age<=receiver.ttl: return ('LINE_STALE',None,None)
            if not d['hooks_ok']: return ('DEGRADED_HOOKS',None,age)
            if not {'active_sessions','backlog','health_ok'}<=set(d): return ('HEARTBEAT_FRESH_ACTIVITY_UNKNOWN',None,age)
            if not d['health_ok'] or d['backlog']>0: return ('DEGRADED_OR_CATCHING_UP',None,age)
            if latest!=e['seq']: return ('HEARTBEAT_FRESH_ACTIVITY_UNKNOWN',None,age)
            # Snapshot of observed sessions at source timestamp, NOT proof of no unobserved activity.
            return ('FRESH_ACTIVE_SNAPSHOT' if d['active_sessions'] else 'FRESH_ZERO_SESSION_SNAPSHOT',d['active_sessions'],age)
        state,count,age=status()
        # Count all unreviewed alerts independently of bounded display lists.
        alerts=c.execute("SELECT COUNT(*) FROM reports WHERE reviewed IS NULL AND json_extract(CAST(body AS TEXT),'$.kind') IN ('error','transport_recovered')").fetchone()[0]
        rows=c.execute("SELECT body,received,reviewed FROM reports WHERE json_extract(CAST(body AS TEXT),'$.kind')!='heartbeat' ORDER BY seq DESC LIMIT ?",(limit,)).fetchall()
        actionrows=c.execute("SELECT body,received,reviewed FROM reports WHERE reviewed IS NULL AND json_extract(CAST(body AS TEXT),'$.kind') IN ('error','transport_recovered') ORDER BY seq ASC LIMIT ?",(limit,)).fetchall()
    def present(row):
        e=json.loads(row[0]); kind=e['kind']; d=e['data']; title=NAMES[kind]
        if 'product' in d: title+=f" #{d['product']}"
        if 'world' in d: title+=f" {d['world']}"
        if 'code' in d: title+=f": {d['code']}"
        return {'report_id':e['id'],'stream':e['stream'],'sequence':e['seq'],'type':kind,'what_happened':title,'occurred_at_utc':utc(e['at']),'received_at_utc':utc(row[1]),'observed_elapsed_seconds':row[1]-e['at'],'reviewed_at_utc':utc(row[2]) if row[2] is not None else None,'needs_review':kind in {'error','transport_recovered'} and row[2] is None,'mode':'SYNTHETIC_REFERENCE'}
    return {'mode':'SYNTHETIC_REFERENCE','as_of_utc':utc(now),'line_state':state,'observed_sessions_at_snapshot':count,'heartbeat_age_seconds':age,'latest_sequence':latest,'unreviewed_action_count':alerts,'link_alarm':state in {'LINE_STALE','UNKNOWN_NO_HEARTBEAT','DEGRADED_HOOKS','DEGRADED_OR_CATCHING_UP'},'recent_reports':[present(r) for r in rows],'action_queue':[present(r) for r in actionrows]}

def write_snapshot(receiver,path):
    """Atomic rebuildable projection; never use file existence as receipt or review proof."""
    path=Path(path); path.parent.mkdir(parents=True,exist_ok=True)
    fd,tmp=tempfile.mkstemp(prefix='.solnik-',dir=path.parent)
    try:
        with os.fdopen(fd,'w',encoding='utf-8') as f:
            json.dump(snapshot(receiver),f,indent=2); f.flush(); os.fsync(f.fileno())
        os.replace(tmp,path)
        dfd=os.open(path.parent,os.O_RDONLY|os.O_DIRECTORY)
        try: os.fsync(dfd)
        finally: os.close(dfd)
    finally:
        if os.path.exists(tmp): os.unlink(tmp)

---
## MEMBER: test_reporting.py (7343 bytes)
---
import unittest, tempfile, threading, uuid, json, sqlite3
from pathlib import Path
from reporting import Sender, Receiver, canonical, sign, make_server, http_transport

class Clock:
    def __init__(self): self.t=1800000000
    def __call__(self): return self.t
    def tick(self,n): self.t+=n

def id(): return uuid.uuid4().hex

class ReportingTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory(); self.addCleanup(self.tmp.cleanup)
        self.root=Path(self.tmp.name); self.clock=Clock(); self.key=b'x'*32
        self.s=Sender(self.root/'sender.db',self.key,self.clock)
        self.r=Receiver(self.root/'receiver.db',self.key,self.s.stream,self.clock)
    def emit(self,k='session_started',d=None): return self.s.emit(k,d or {},id())
    def drain(self):
        while self.s.pending(): self.assertEqual(self.s.pump(self.r.receive),'delivered')
    def test_01_all_business_events(self):
        for k,d in [('session_started',{}),('conversation_completed',{}),('product_asked',{'product':501}),('product_selected',{'product':502}),('world_entered',{'world':'02'}),('error',{'code':'rate_limited'}),('session_ended',{})]: self.emit(k,d)
        self.drain(); self.assertEqual(len(self.r.reports()),7); self.assertEqual(self.r.reports()[5]['action'],'review')
    def test_02_real_loopback_http(self):
        server=make_server(self.r); thread=threading.Thread(target=server.serve_forever,daemon=True); thread.start()
        try:
            e=self.emit('product_selected',{'product':501}); self.clock.tick(1)
            self.assertEqual(self.s.pump(http_transport(f'http://127.0.0.1:{server.server_port}/events')),'delivered')
            row=self.r.reports()[0]; self.assertEqual(row['event']['id'],e['id']); self.assertEqual(row['received_at']-e['at'],1)
        finally: server.shutdown(); server.server_close(); thread.join()
    def test_03_sender_restart(self):
        e=self.emit(); self.s=Sender(self.root/'sender.db',self.key,self.clock); self.drain(); self.assertEqual(self.r.reports()[0]['event'],e)
    def test_04_receiver_restart(self):
        self.emit(); self.drain(); self.r=Receiver(self.root/'receiver.db',self.key,self.s.stream,self.clock); self.assertEqual(len(self.r.reports()),1)
    def test_05_ack_lost_replay(self):
        e=self.emit();
        def lost(b,s): self.r.receive(b,s); raise TimeoutError()
        self.assertEqual(self.s.pump(lost),'retry'); self.clock.tick(2); self.drain(); self.assertEqual([x['event']['kind'] for x in self.r.reports()],['session_started','transport_recovered']); self.assertEqual(self.r.reports()[0]['event'],e)
    def test_06_disconnected_backoff(self):
        self.emit(); self.assertEqual(self.s.pump(lambda *_: (_ for _ in ()).throw(OSError())),'retry'); self.assertEqual(self.s.pump(self.r.receive),'backoff'); self.clock.tick(2); self.drain(); self.assertEqual(self.r.reports()[1]['event']['data']['failed_attempts'],1)
    def test_07_tamper(self):
        e=self.emit(); b=canonical(e); e['kind']='session_ended';
        with self.assertRaises(ValueError): self.r.receive(canonical(e),sign(self.key,b'event',b))
    def test_08_wrong_key(self):
        b=canonical(self.emit());
        with self.assertRaises(ValueError): self.r.receive(b,sign(b'y'*32,b'event',b))
    def test_09_sequence_gap(self):
        self.emit(); b=canonical(self.emit());
        with self.assertRaises(ValueError): self.r.receive(b,sign(self.key,b'event',b))
    def test_10_conflicting_replay(self):
        e=self.emit(); self.drain(); e['kind']='session_ended'; b=canonical(e)
        with self.assertRaises(ValueError): self.r.receive(b,sign(self.key,b'event',b))
    def test_11_no_transcript(self):
        with self.assertRaises(ValueError): self.emit('conversation_completed',{'text':'private'})
    def test_12_no_identity(self):
        with self.assertRaises(ValueError): self.emit('session_started',{'email':'private@example.invalid'})
    def test_13_bad_product(self):
        for n in [999,True,'501']:
            with self.assertRaises(ValueError): self.emit('product_selected',{'product':n})
    def test_14_bad_world(self):
        with self.assertRaises(ValueError): self.emit('world_entered',{'world':'secret'})
    def test_15_bad_error(self):
        with self.assertRaises(ValueError): self.emit('error',{'code':'raw exception with token'})
    def test_16_initial_unknown(self): self.assertEqual(self.r.status(),'UNKNOWN_NO_HEARTBEAT')
    def test_17_fresh_stale(self):
        self.s.heartbeat(True); self.drain(); self.assertEqual(self.r.status(),'HEARTBEAT_FRESH'); self.clock.tick(46); self.assertEqual(self.r.status(),'LINE_STALE')
    def test_18_degraded_hooks(self):
        self.s.heartbeat(False); self.drain(); self.assertEqual(self.r.status(),'DEGRADED_HOOKS')
    def test_19_replay_heartbeat_not_refresh(self):
        e=self.s.heartbeat(True); self.drain(); self.clock.tick(60); b=canonical(e); self.r.receive(b,sign(self.key,b'event',b)); self.assertEqual(self.r.status(),'LINE_STALE')
    def test_20_fake_ack(self):
        self.emit(); self.assertEqual(self.s.pump(lambda *_:(b'{}','0'*64)),'retry'); self.assertEqual(self.s.pending(),1)
    def test_21_signed_wrong_ack(self):
        self.emit(); b=canonical({'id':id(),'seq':1,'stream':self.s.stream,'received_at':self.clock.t,'digest':'bad'}); self.assertEqual(self.s.pump(lambda *_:(b,sign(self.key,b'ack',b))),'retry')
    def test_22_review(self):
        self.emit('error',{'code':'internal_error'}); self.drain(); self.assertIsNone(self.r.reports()[0]['reviewed_at']); self.r.review(1); t=self.r.reports()[0]['reviewed_at']; self.clock.tick(1); self.r.review(1); self.assertEqual(self.r.reports()[0]['reviewed_at'],t)
    def test_23_duplicate_hook(self):
        i=id(); a=self.s.emit('session_started',{},i); b=self.s.emit('session_started',{},i); self.assertEqual(a,b); self.drain(); self.assertEqual(len(self.r.reports()),1)
    def test_24_duplicate_hook_conflict(self):
        i=id(); self.s.emit('session_started',{},i)
        with self.assertRaises(ValueError): self.s.emit('session_ended',{},i)
    def test_25_overflow_degrades(self):
        self.s.limit=1; self.emit()
        with self.assertRaises(OverflowError): self.emit()
        self.drain(); self.s.heartbeat(True); self.drain(); self.assertEqual(self.r.status(),'DEGRADED_HOOKS')
    def test_26_remote_url_forbidden(self):
        with self.assertRaises(ValueError): http_transport('https://brain.provadiacoin.com/events')
    def test_27_future_event_rejected(self):
        e=self.emit(); e['at']+=100; b=canonical(e)
        with self.assertRaises(ValueError): self.r.receive(b,sign(self.key,b'event',b))
    def test_28_recovery_survives_restart(self):
        self.emit(); self.s.pump(lambda *_: (_ for _ in ()).throw(OSError())); self.s=Sender(self.root/'sender.db',self.key,self.clock); self.clock.tick(2); self.drain(); self.assertEqual(self.r.reports()[1]['event']['kind'],'transport_recovered')
    def test_29_reserved_hook(self):
        with self.assertRaises(ValueError): self.emit('heartbeat',{'hooks_ok':True})
    def test_30_stream_mismatch(self):
        e=self.emit(); e['stream']=id(); b=canonical(e)
        with self.assertRaises(ValueError): self.r.receive(b,sign(self.key,b'event',b))

if __name__=='__main__': unittest.main(verbosity=2)

---
## MEMBER: test_captain_feed.py (3817 bytes)
---
import unittest, tempfile, uuid, json
from pathlib import Path
from reporting import Sender,Receiver,canonical,sign
from captain_feed import snapshot,write_snapshot
from test_reporting import Clock

class FeedTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory();self.addCleanup(self.tmp.cleanup)
        self.p=Path(self.tmp.name);self.c=Clock();self.k=b'x'*32
        self.s=Sender(self.p/'s.db',self.k,self.c);self.r=Receiver(self.p/'r.db',self.k,self.s.stream,self.c)
    def drain(self):
        while self.s.pending(): self.assertEqual(self.s.pump(self.r.receive),'delivered')
    def hb(self,n=0,health=True,hooks=True):
        e=self.s.heartbeat_snapshot(hooks,n,health);self.drain();return e
    def event(self,k='error',d=None):
        e=self.s.emit(k,{'code':'internal_error'} if d is None else d,uuid.uuid4().hex);self.drain();return e
    def state(self):return snapshot(self.r)['line_state']
    def test_unknown(self):self.assertEqual(self.state(),'UNKNOWN_NO_HEARTBEAT')
    def test_legacy_heartbeat_not_quiet(self):self.s.heartbeat(True);self.drain();self.assertEqual(self.state(),'HEARTBEAT_FRESH_ACTIVITY_UNKNOWN')
    def test_zero_snapshot(self):self.hb();self.assertEqual(self.state(),'FRESH_ZERO_SESSION_SNAPSHOT')
    def test_active_snapshot(self):self.hb(2);self.assertEqual(snapshot(self.r)['observed_sessions_at_snapshot'],2)
    def test_degraded_health(self):self.hb(0,False);self.assertEqual(self.state(),'DEGRADED_OR_CATCHING_UP')
    def test_degraded_hooks(self):self.hb(0,True,False);self.assertEqual(self.state(),'DEGRADED_HOOKS')
    def test_backlog(self):self.s.emit('session_started',{},uuid.uuid4().hex);self.hb();self.assertEqual(self.state(),'DEGRADED_OR_CATCHING_UP')
    def test_old_heartbeat_not_refreshed_by_traffic(self):self.hb();self.c.tick(46);self.event();self.assertEqual(self.state(),'LINE_STALE')
    def test_old_heartbeat_replay(self):
        e=self.hb();self.c.tick(46);b=canonical(e);self.r.receive(b,sign(self.k,b'event',b));self.assertEqual(self.state(),'LINE_STALE')
    def test_new_event_invalidates_count(self):self.hb();self.event('session_started',{});self.assertEqual(self.state(),'HEARTBEAT_FRESH_ACTIVITY_UNKNOWN')
    def test_invalid_metrics(self):
        for n in [-1,True,'2',1000001]:
            with self.assertRaises(ValueError):self.s.heartbeat_snapshot(True,n,True)
    def test_no_raw_health_content(self):
        with self.assertRaises(ValueError):self.s.heartbeat_snapshot(True,0,{'secret':'do not store'})
    def test_error_persists_and_review(self):
        e=self.event();self.assertEqual(snapshot(self.r)['unreviewed_action_count'],1);self.r.review(e['seq']);self.assertEqual(snapshot(self.r)['unreviewed_action_count'],0)
    def test_bounded_display_does_not_discard_alert(self):
        self.event();self.event('session_started',{});f=snapshot(self.r,1);self.assertEqual(f['unreviewed_action_count'],1);self.assertEqual(f['action_queue'][0]['type'],'error')
    def test_projection_restart_and_idempotence(self):
        self.hb();e=self.event();out=self.p/'feed.json';write_snapshot(self.r,out);a=out.read_bytes();r=Receiver(self.p/'r.db',self.k,self.s.stream,self.c);write_snapshot(r,out);self.assertEqual(a,out.read_bytes());self.assertEqual(json.loads(a)['recent_reports'][0]['report_id'],e['id'])
    def test_synthetic_label(self):self.event();self.assertEqual(snapshot(self.r)['recent_reports'][0]['mode'],'SYNTHETIC_REFERENCE')
    def test_overflow_fails_closed(self):
        self.s.limit=1;self.s.emit('session_started',{},uuid.uuid4().hex)
        with self.assertRaises(OverflowError):self.s.emit('session_ended',{},uuid.uuid4().hex)
        self.drain();self.hb();self.assertEqual(self.state(),'DEGRADED_HOOKS')

if __name__=='__main__': unittest.main(verbosity=2)

---
## MEMBER: unified_demo.py (1466 bytes)
---
import tempfile,threading,uuid,json,time,secrets
from pathlib import Path
from reporting import Sender,Receiver,make_server,http_transport
from captain_feed import snapshot,write_snapshot
with tempfile.TemporaryDirectory() as tmp:
    p=Path(tmp); key=secrets.token_bytes(32); s=Sender(p/'sender.db',key); r=Receiver(p/'receiver.db',key,s.stream)
    server=make_server(r); t=threading.Thread(target=server.serve_forever,daemon=True);t.start()
    try:
        transport=http_transport(f'http://127.0.0.1:{server.server_port}/events')
        s.emit('product_selected',{'product':502},uuid.uuid4().hex)
        s.emit('error',{'code':'rate_limited'},uuid.uuid4().hex)
        start=time.monotonic()
        while s.pending():assert s.pump(transport)=='delivered'
        s.heartbeat_snapshot(True,1,True);assert s.pump(transport)=='delivered'
        f=snapshot(r);assert f['line_state']=='FRESH_ACTIVE_SNAPSHOT' and f['unreviewed_action_count']==1
        write_snapshot(r,p/'captain-feed.json');assert json.loads((p/'captain-feed.json').read_text())['mode']=='SYNTHETIC_REFERENCE'
        print('SYNTHETIC loopback HTTP, not hosted acceptance. Total drain ms:',round((time.monotonic()-start)*1000,2))
        print(json.dumps(f,indent=2));r.review(f['action_queue'][0]['sequence']);assert snapshot(r)['unreviewed_action_count']==0
        print('Explicit review recorded; receipt and review distinct.')
    finally:server.shutdown();server.server_close();t.join()

---
## MEMBER: demo.py (1885 bytes)
---
"""Synthetic end-to-end demo with real wall-clock timestamps and local HTTP."""
import tempfile, threading, uuid, secrets, time, json
from datetime import datetime, timezone
from pathlib import Path
from reporting import Sender, Receiver, make_server, http_transport

def iso(t): return datetime.fromtimestamp(t,timezone.utc).isoformat()
with tempfile.TemporaryDirectory() as tmp:
    key=secrets.token_bytes(32)
    sender=Sender(Path(tmp)/'solnik.db',key)
    captain=Receiver(Path(tmp)/'captain.db',key,sender.stream)
    server=make_server(captain)
    thread=threading.Thread(target=server.serve_forever,daemon=True); thread.start()
    try:
        deliver=http_transport(f'http://127.0.0.1:{server.server_port}/events')
        print('SYNTHETIC DEMONSTRATION ONLY — no live visitors or hosted brain contacted')
        print('before heartbeat:',captain.status())
        sender.heartbeat(True); assert sender.pump(deliver)=='delivered'
        print('after synthetic healthy hook heartbeat:',captain.status())
        start=time.monotonic(); e=sender.emit('product_selected',{'product':501},uuid.uuid4().hex)
        assert sender.pump(deliver)=='delivered'
        report=captain.reports()[-1]; assert report['event']['id']==e['id']
        print(json.dumps({'kind':e['kind'],'product':501,'event_id':e['id'],'emitted_utc':iso(e['at']),'received_utc':iso(report['received_at']),'local_delivery_ms':round((time.monotonic()-start)*1000,2),'human_reviewed':False},indent=2))
        sender.emit('error',{'code':'rate_limited'},uuid.uuid4().hex)
        assert sender.pump(deliver)=='delivered'
        seq=captain.reports()[-1]['event']['seq']; captain.review(seq)
        print('synthetic review recorded:',iso(captain.reports()[-1]['reviewed_at']))
        print('outbox pending:',sender.pending())
    finally:
        server.shutdown(); server.server_close(); thread.join()

---
## MEMBER: TEST_RESULTS.txt (4236 bytes)
---
test_01_all_business_events (test_reporting.ReportingTests.test_01_all_business_events) ... ok
test_02_real_loopback_http (test_reporting.ReportingTests.test_02_real_loopback_http) ... ok
test_03_sender_restart (test_reporting.ReportingTests.test_03_sender_restart) ... ok
test_04_receiver_restart (test_reporting.ReportingTests.test_04_receiver_restart) ... ok
test_05_ack_lost_replay (test_reporting.ReportingTests.test_05_ack_lost_replay) ... ok
test_06_disconnected_backoff (test_reporting.ReportingTests.test_06_disconnected_backoff) ... ok
test_07_tamper (test_reporting.ReportingTests.test_07_tamper) ... ok
test_08_wrong_key (test_reporting.ReportingTests.test_08_wrong_key) ... ok
test_09_sequence_gap (test_reporting.ReportingTests.test_09_sequence_gap) ... ok
test_10_conflicting_replay (test_reporting.ReportingTests.test_10_conflicting_replay) ... ok
test_11_no_transcript (test_reporting.ReportingTests.test_11_no_transcript) ... ok
test_12_no_identity (test_reporting.ReportingTests.test_12_no_identity) ... ok
test_13_bad_product (test_reporting.ReportingTests.test_13_bad_product) ... ok
test_14_bad_world (test_reporting.ReportingTests.test_14_bad_world) ... ok
test_15_bad_error (test_reporting.ReportingTests.test_15_bad_error) ... ok
test_16_initial_unknown (test_reporting.ReportingTests.test_16_initial_unknown) ... ok
test_17_fresh_stale (test_reporting.ReportingTests.test_17_fresh_stale) ... ok
test_18_degraded_hooks (test_reporting.ReportingTests.test_18_degraded_hooks) ... ok
test_19_replay_heartbeat_not_refresh (test_reporting.ReportingTests.test_19_replay_heartbeat_not_refresh) ... ok
test_20_fake_ack (test_reporting.ReportingTests.test_20_fake_ack) ... ok
test_21_signed_wrong_ack (test_reporting.ReportingTests.test_21_signed_wrong_ack) ... ok
test_22_review (test_reporting.ReportingTests.test_22_review) ... ok
test_23_duplicate_hook (test_reporting.ReportingTests.test_23_duplicate_hook) ... ok
test_24_duplicate_hook_conflict (test_reporting.ReportingTests.test_24_duplicate_hook_conflict) ... ok
test_25_overflow_degrades (test_reporting.ReportingTests.test_25_overflow_degrades) ... ok
test_26_remote_url_forbidden (test_reporting.ReportingTests.test_26_remote_url_forbidden) ... ok
test_27_future_event_rejected (test_reporting.ReportingTests.test_27_future_event_rejected) ... ok
test_28_recovery_survives_restart (test_reporting.ReportingTests.test_28_recovery_survives_restart) ... ok
test_29_reserved_hook (test_reporting.ReportingTests.test_29_reserved_hook) ... ok
test_30_stream_mismatch (test_reporting.ReportingTests.test_30_stream_mismatch) ... ok
test_active_snapshot (test_captain_feed.FeedTests.test_active_snapshot) ... ok
test_backlog (test_captain_feed.FeedTests.test_backlog) ... ok
test_bounded_display_does_not_discard_alert (test_captain_feed.FeedTests.test_bounded_display_does_not_discard_alert) ... ok
test_degraded_health (test_captain_feed.FeedTests.test_degraded_health) ... ok
test_degraded_hooks (test_captain_feed.FeedTests.test_degraded_hooks) ... ok
test_error_persists_and_review (test_captain_feed.FeedTests.test_error_persists_and_review) ... ok
test_invalid_metrics (test_captain_feed.FeedTests.test_invalid_metrics) ... ok
test_legacy_heartbeat_not_quiet (test_captain_feed.FeedTests.test_legacy_heartbeat_not_quiet) ... ok
test_new_event_invalidates_count (test_captain_feed.FeedTests.test_new_event_invalidates_count) ... ok
test_no_raw_health_content (test_captain_feed.FeedTests.test_no_raw_health_content) ... ok
test_old_heartbeat_not_refreshed_by_traffic (test_captain_feed.FeedTests.test_old_heartbeat_not_refreshed_by_traffic) ... ok
test_old_heartbeat_replay (test_captain_feed.FeedTests.test_old_heartbeat_replay) ... ok
test_overflow_fails_closed (test_captain_feed.FeedTests.test_overflow_fails_closed) ... ok
test_projection_restart_and_idempotence (test_captain_feed.FeedTests.test_projection_restart_and_idempotence) ... ok
test_synthetic_label (test_captain_feed.FeedTests.test_synthetic_label) ... ok
test_unknown (test_captain_feed.FeedTests.test_unknown) ... ok
test_zero_snapshot (test_captain_feed.FeedTests.test_zero_snapshot) ... ok

----------------------------------------------------------------------
Ran 47 tests in 1.249s

OK

---
## MEMBER: DEMO_RESULTS.txt (1810 bytes)
---
SYNTHETIC loopback HTTP, not hosted acceptance. Total drain ms: 71.34
{
  "mode": "SYNTHETIC_REFERENCE",
  "as_of_utc": "2026-11-30T00:07:38Z",
  "line_state": "FRESH_ACTIVE_SNAPSHOT",
  "observed_sessions_at_snapshot": 1,
  "heartbeat_age_seconds": 0,
  "latest_sequence": 3,
  "unreviewed_action_count": 1,
  "link_alarm": false,
  "recent_reports": [
    {
      "report_id": "9c9576974ef54a77af80ec4cc552f0cb",
      "stream": "8d812172b08b43c48d8e3e38e0cd0c7b",
      "sequence": 2,
      "type": "error",
      "what_happened": "Classified service error: rate_limited",
      "occurred_at_utc": "2026-11-30T00:07:38Z",
      "received_at_utc": "2026-11-30T00:07:38Z",
      "observed_elapsed_seconds": 0,
      "reviewed_at_utc": null,
      "needs_review": true,
      "mode": "SYNTHETIC_REFERENCE"
    },
    {
      "report_id": "4e0771644ddd4dfea0748920a1f8c298",
      "stream": "8d812172b08b43c48d8e3e38e0cd0c7b",
      "sequence": 1,
      "type": "product_selected",
      "what_happened": "Product selected #502",
      "occurred_at_utc": "2026-11-30T00:07:38Z",
      "received_at_utc": "2026-11-30T00:07:38Z",
      "observed_elapsed_seconds": 0,
      "reviewed_at_utc": null,
      "needs_review": false,
      "mode": "SYNTHETIC_REFERENCE"
    }
  ],
  "action_queue": [
    {
      "report_id": "9c9576974ef54a77af80ec4cc552f0cb",
      "stream": "8d812172b08b43c48d8e3e38e0cd0c7b",
      "sequence": 2,
      "type": "error",
      "what_happened": "Classified service error: rate_limited",
      "occurred_at_utc": "2026-11-30T00:07:38Z",
      "received_at_utc": "2026-11-30T00:07:38Z",
      "observed_elapsed_seconds": 0,
      "reviewed_at_utc": null,
      "needs_review": true,
      "mode": "SYNTHETIC_REFERENCE"
    }
  ]
}
Explicit review recorded; receipt and review distinct.

---
## MEMBER: REVIEW_AND_HANDOFF.md (8978 bytes)
---
# Solnik reporting — joint candidate v0.2 / Guardian adjudication
2026-11-29. Sources: founder-carried Gemini full reporter/intake/demo code in current conversation; Guardian v0.1 package PCN-0048 and its 30-test suite (rerun); existing schedule Lines 6/8. Gemini's actual VPS/route claims are reported, not independently validated. This is an isolated synthetic implementation, not an authorization to collect real visitor telemetry or deploy a new service. No hosted requests or paid APIs.

## Decision
Adopt the Guardian transactional protocol and strict data schema as the reference base; adopt Gemini's operator taxonomy, post-commit attachment intent, aggregate house status and private intake presentation. This package implements aggregate heartbeat snapshots, read-time health classification, stable private report IDs, action queue with actual review, atomic rebuildable operator projection, explicit synthetic labels. All original 30 tests and 17 new tests pass. Actual loopback demo also executed. No second brain. Do not deploy both protocols, or rewrite existing verified components needlessly.

## Gemini source examination (not executed; exact supplied code inspected)
1. P0 Authentication: constructors fall back to public `dev-unset-secret`. Sender accepts any 2xx without verifying a durable receipt tied to exact event bytes. Spool path deletes outbox immediately on rename, not intake commit. Keep required >=32-byte provisioned secret, domain-separated signed digest-bound ACK, restricted existing TLS route, registered stream, explicit server receipt vs operator review.
2. P0 Crash/duplicate integrity: sender counter persists across restart but intake resets sequence state to 0 whenever boot_epoch changes; a heartbeat from a new epoch followed by queued old-epoch events can switch it back and introduce false gaps; even a drained restart at seq>1 produces false gaps. Seen-ID cache only 500; normal heartbeats return before dedup registration and freshness checks. ThreadingHTTPServer invokes unsynchronized load/modify/write, common PID temp filenames collide, ledger/outbox/inbox/state writes are not one transaction, retry after partial commit may duplicate records. Use stable stream+sequence and durable transactional receipt, idempotent post-commit projection, no unauthenticated stream reset. Bound body/sequence/timestamps and schemas, rate limit, prevent resource exhaustion (list(range(expected,seq))).
3. P0 Truth: normal heartbeats do not check freshness of source timestamp, and arbitrary business events overwrite last_heartbeat_received; a replay or delayed backlog can make the line look live. health_probe defaults to all true; unknown cannot be healthy. last_emitted_seq not reconciled against received sequence. Active session counts can drift across midnight (daily rotating hash) and restart; no synthetic isolation in heartbeat. Use actual trusted source aggregate, separate source timestamp and receipt, require observed current health, avoid all-quiet claims. v0.2 conservatively marks activity unknown if new event follows snapshot; stale source heartbeat never refreshed by ordinary traffic. Snapshot state is observational, not guarantee of no missing events.
4. P0 Privacy: memory permission is not operator-reporting permission; Gemini stores truncated raw utterance/reply rather than a verified summary; regex cannot reliably remove names, addresses, international phones, private narratives, arbitrary credentials, and arbitrary fields/error strings are not allowlisted. No raw conversation, visitor identifiers, account status, consent history or raw errors in initial line. No summary feature until separate specific authorization, disclosure, server-side consent and withdrawal/retention/deletion tests. Private operational feed never public Record or immutable chain. Review product interests for necessity and sensitivity, aggregate or suppress as needed. Never let visitor text become executable operator instructions.
5. P0 Source truth: proposed incoming WS control frame directly calls reporter using client supplied world/product/stage. Authenticate and validate against authoritative state, report only confirmed transitions and real interactions; stable source event ID and transactional coupling/replayable source required. TTS pipeline success not the only valid conversation event (text-only, interruption, error); handle after trusted completion. Current code's sync SQLite lock and disk I/O in audio handler is not non-blocking; no measured 0.5 ms guarantee. Existing brain actual runtime/hooks/voice lock need inspection; Python pseudo-hooks not assumed compatible with actual service. Use bounded off-loop writer with explicit overflow/degraded alarm and durable source replay, measure voice latency.
6. P1 Outage: in-memory outage state can disappear on restart despite row attempts, recovery notice seq=0 random ID not durable or tied to receipt, repeated failure can duplicate recovery notices; heartbeat-only recovery never emits recovery without queued report. Fixed with durable outbox recovery marker and signed ACK; cap backlog/retry rate, ensure monitoring/storage alarm external. No unconditional 1s latency or zero downtime promise; timestamp difference includes queue delay and clock skew.
7. P1 Operator: `ack-all` clears queue without per-report review; truncation drops unreviewed items, synthetic reports flow to ordinary desk. A file called desk-outbox or ledger ID `PCN-SLK` does not establish actual supported Comms Engine intake or session delivery. Keep private durable intake and derived bounded display (counts/oldest action), individual review; map canonical ID namespace via supported route with independent evidence. Do not write to live desk using guessed file format. No arbitrary auto-action; escalation for human review only. Existing paused Telegram topic unchanged.
8. P1 Deployment: default port 8791 may conflict (Living Heart assignment used that number); confirm free route/port and service ownership. Durable location and secret file on actual VPS and Captain host verified separately, do not assume /etc or /var persists. Rollback, least privilege, rotation, TLS, request timeouts/size and rate caps, clock sync, storage/retention policy, independent liveness. Restart existing service only in approved maintenance window. No use of illustrative test secrets. `wss://.../health` not presumed HTTP health endpoint.

## Candidate files and run
`reporting.py`: Guardian v0.1 compatible core, adds strict aggregate heartbeat schema; `captain_feed.py`: private read-time snapshot, deterministic report formatting, atomic JSON projection, explicit review and persistent action count. `test_reporting.py` + `test_captain_feed.py`: `python -m unittest -v test_reporting test_captain_feed` (47 pass locally). `unified_demo.py`: actual localhost HTTP delivery, timestamped receipt and feed, review; `python unified_demo.py`. Captured outputs included. `demo.py` original example remains. `README_v0_1.md` preserves original caveats. Synthetic reference only; no public server, no integration into existing hosted runtime, no live events. Aggregate active_sessions/health_ok are supplied by trusted caller, not independently proven; no arbitrary default health. All new tests run in isolation with synthetic clocks and inputs; demo uses real wall time. Event timestamps retain second precision; local timing is not a production SLA. The private JSON feed is rebuilt on demand, not proof the captain has read it. Atomic projection Linux-specific fsync, single designated exporter, no external automatic alerts. No remote transport in this reference. Storage retention, event/source atomicity, actual hook measurement, key provisioning, production adapter and distinct synthetic/real streams remain blockers. Both implementations need these.

## Next eligible integration, not another rewrite
Captain inspect actual current service source/runtime and actual Comms Engine supported route. Attach a thin trusted post-commit adapter; map only canonical product/world IDs; separate test namespace/stream; use approved TLS transport preserving signed receipt semantics and no raw visitor data. Run full test suite independently, then synthetic hosted event via existing brain -> durable receiving ledger -> actual Captain session -> explicit receipt/review shown to founder (source event ID and UTC timestamps; no synthetic success in real activity). Prove outage/restart/replay, concurrent receive, expired heartbeat, no default key, no secrets, storage failure, privacy and unchanged voice latency; verify rollback and existing release gates. For comparative execution of Gemini's original demo, retain exact files and run it separately in a temp workspace; this package does not assert that Gemini's script passed. Use existing authorized resources; other production lines continue. No customer telemetry, account activation, commerce, payment, or new spend.
END-OF-DELIVERY

---
## MEMBER: README_v0_1.md (5974 bytes)
---
# PROVADIA — Solnik Reporting Wire / Guardian reference v0.1
Founder commission 2026-11-29 ~17:54 CT. Isolated reference, not live integration or second brain. Existing hosted Solnik service, NEXUS and Captain routes remain authoritative. All examples synthetic, no API keys, no paid requests, no production customer data.

## Run and inspect
Python 3 with SQLite JSON support, standard library only. `python -m unittest -v test_reporting` and `python demo.py`. TEST_RESULTS.txt and DEMO_RESULTS.txt are captured outputs. The demonstration runs a real HTTP loopback server with independent persistent SQLite stores in a temporary directory. Wall-clock UTC timestamps are real; the test suite uses a synthetic clock for fault cases. No hosted VPS touched. A machine receipt is not proof a human or AI captain read anything.

## Design
Trusted existing server-side hooks emit significant events only after the corresponding action commits (session start/end, completed conversation, validated catalogue product asked/selected, confirmed navigation, classified error). Caller provides stable random event UUID per actual occurrence. A local SQLite outbox, monotonic sequence and stream ID persist events; signed HMAC delivery, exact-byte digest and signed ACK after receiver transaction commit; duplicate ACK/replay safe, sequence gaps rejected. Durable retry counters and bounded exponential backoff; recovery marker follows successful transport; local Captain intake stores reports, review priority and explicit review timestamps. Reports never execute instructions. Heartbeat contains a trusted hook monitor's status; stale/unknown/degraded states separate from fresh transport. A fresh heartbeat is not evidence of complete coverage or that no events occurred. Overflow latches degraded coverage; no automatic reset. No session identifiers, account identifiers, raw text, user content, IP, API keys, credential or arbitrary error strings accepted. Consent-based summaries are deliberately omitted, not enabled by sign-in or memory consent. No correlation across visits.

## Integration contract / boundaries
1. Captain reads the actual VPS brain source and existing comms route, then adds thin adapter at trusted post-commit hooks. Existing brain/voice untouched. Existing Living Heart consumes only authorized separate aggregate events, not private reporting data. A server hook must verify client actions rather than trusting arbitrary browser claims; a browser offline event not observed cannot be reported as proven. Use session expiry to classify disconnects honestly; do not fabricate normal logout. Need transactional source-event outbox or replayable committed source for gap-free crash recovery; the reference outbox does not atomically commit with the external brain. Treat source failures as degraded, ensure local alarms for DB/storage issues. Do not block user conversations on remote delivery.
2. Replace provisional world/product allowlists with canonical validated registry, preserve privacy boundaries (some product inquiries may be sensitive; review necessity, disclosure, aggregation and retention before collecting them). One designated worker, no multi-worker production guarantee. Integrate with existing approved internal authenticated route via TLS, separate service identity, key provisioning/rotation, restrict egress and ingress, least privilege, durable path, file permissions and backup. Reference HTTP explicitly loopback only, not a public endpoint. No new accounts or spend. Receiver and sender must use trusted synchronized clocks, registered stream; stream replacement needs authorized reconciliation. HMAC trust is shared; not nonrepudiation. No hidden network calls. Reject malformed requests, add rate limiting, resource caps and operational monitoring before live. SQLite retention/compaction and durable idempotency history must be specified (acknowledged records currently retained for demo); do not let queue fill silently. Storage failure requires external alarm. Heartbeat timing example TTL 45s, production intervals measured, heartbeat freshness fails closed under delayed delivery; actual coverage requires trusted instrumentation and synthetic canary. No production readiness claim.
3. Captain-side integration: query committed receiver reports by cursor, create existing ledger/desk entries with stable IDs and receipt timestamps, separate operational records from public Day-Book, route review alerts to existing private channels with dedup; use no AI for routine events. ACK != human review. Explicit review action in this reference is local only; demonstrate real Captain session surfacing and acknowledgment via existing supported route. No independent command authority or automation of external actions. Do not reopen paused Telegram path without authorization. Existing identity/commerce gates remain closed. No real visitor telemetry until privacy/disclosure and release checks.
4. Founder acceptance: use a synthetic event on existing hosted Solnik through approved staging hook, actual existing comms route, Captain-side durable receipt and human-visible report; record UTC source/receipt/review times and event ID, compare bytes/digest, disconnect and replay, test no customer data and no external cost. Then compare Gemini's delivery against the same matrix; merge strongest implementation, not two production wires. No production deployment authorized here.

## Comparison matrix (Gemini pending)
Evaluate trusted event source + crash-safe coupling, strict schema/data minimization, consent separation, durable queue/ACK and idempotency, gap detection, retries and outage status, timestamp integrity, Captain-session delivery/review, actual integration, resource/retention/security, actual local and live synthetic tests. This reference proves only local behavior: see 30 tests and demo. Gemini source was not available in recent bridge results at time of retrieval; do not score unseen work.

END-OF-DELIVERY
