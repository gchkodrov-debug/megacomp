# ATLAS_Grand_Library_Guardian_CPU_Diagnostic.zip — partner outbox transcription

Verbatim key-text transcription of the ChatGPT (Guardian) delivery in the Drive Partner Desk — ChatGPT Outbox, transcribed by the outbox watch 2026-12-01. Binary image members are inventoried with hashes below; the ZIP itself is kept at hidden_files/outbox_intake/ATLAS_Grand_Library_Guardian_CPU_Diagnostic.zip. Code was read, NOT executed, by the watch.

- Drive file id: 1VPyFxLCOkRmsRSjtk_FHtCt6r_MSOG2e
- Created (Drive): 2026-12-02T03:23:31.592Z (2026-12-01 21:23:31 CST)
- ZIP size: 2107957 bytes
- ZIP sha256: 30a7ebfa8dcc4f55a1f976f89863c0bdc87e23b647a868058ce133eb93734abb
- Members: 12
- SHA256SUMS verification by watch: 11/11 members match

## Member inventory (name — size — sha256)

- README.txt — 1272 bytes — 3c2add4a393b20f3ec0251c2d9f7bc9924227215fcb8ccd2fd11c1d6a49eb181
- render_atlas_cpu.py — 5143 bytes — 977989ae6486625a8f9b07221ef5943ddc41dcc68d1bcbb7727777185f4ca3d3
- report.json — 6251 bytes — 0b1a0799f1b3d69471308f5d209977c0802b8105c58bf9d40f4f4d70a9b9d60b
- CPU_contact_sheet.jpg — 387916 bytes — 8f6ecd9e43f5a3fae95136bbd64ff5bd1a292067efad3fbfe84203f982744bbd
- pose_01.png — 383876 bytes — b19e8df100ebfed4deea37ed3580ec351987402776a01ce2ef3aa6fb97a89edd
- pose_02.png — 215982 bytes — 10a7b33c04a08f7d47bce5dc6d9defb4a59b5b912d0f63e8b05a6cc6390434d1
- pose_03.png — 274967 bytes — 8976baa4952a2899d11603fa28066c11957761439e98570d1f4f04a84736c71b
- pose_05.png — 174192 bytes — 1963dcef9b666f73899af55e7d0ad226e7e359a86ac9e43f0f34632f9c38cc91
- pose_08.png — 224057 bytes — 24634d65fae6fb3231bbdda38efc060e2c12a07566888942d20066d03162d7aa
- pose_10.png — 228031 bytes — 986c1c1bca07425adcf2016c678c230de6866b7b1e4a8ccbe2c80173f32f9570
- pose_20.png — 218962 bytes — 4aa20166c9f39179ffc305f029191ec89957b104ac14b8ee34e36be14a7d5e0a
- SHA256SUMS.txt — 875 bytes — 9b65bfdbdf12d1aff1378990c12d03648de1c856bfc639ff1c5a97dceef41e71

## README.txt (verbatim)

```
PROVADIA ATLAS GRAND LIBRARY — Guardian CPU diagnostic evidence
Evaluation only, noncommercial. Not a production asset or Spark renderer parity test.

Run with Python 3 and numpy, scipy, numba, pillow installed:
OPENBLAS_NUM_THREADS=1 python render_atlas_cpu.py ATLAS_viewfinder-2026-12-02-02-57-39.zip output 1 2 3 5 8 10 20

The decoder accepts the specific legacy gzip SPZ v2 degree-zero layout of this export.
The render examines all source centers, culls to the camera, projects anisotropic covariance, sorts center depths and composites opacity front-to-back. 640x360, 0.25px^2 filter, 3-sigma support and 256px radius cap; near clip 0.03, alpha threshold 1/255, transmittance threshold .003. It is not Spark-equivalent; large near-camera splats and clipping may cause artifacts. No arbitrary source splat subsampling. Cameras are 1-based array indices from cameras.json, RUB convention. No reference photos used as render inputs. The original archive is read-only.
report.json contains source hash, camera matrices/parameters, approximate projected count and wall-clock timing (first includes JIT compilation). CPU stills can support reconstruction diagnosis but do not prove real-time rendering, full fidelity, collision, navigability or commercial eligibility.
```

## report.json (verbatim)

```json
{
  "source_sha256": "d0ad5915651e1c8cd892bc292e26cae9131f433cd20d04f9c996436f28ffd466",
  "source_splats": 2000000,
  "spz_version": 2,
  "sh_degree": 0,
  "flags": 64,
  "resolution": [
    640,
    360
  ],
  "renderer": "CPU approximate Gaussian covariance projection, depth-ordered alpha composition, 0.25px\u00b2 filter, 3 sigma, 256px radius cap, black background; no Spark parity",
  "frames": [
    {
      "pose": 1,
      "file": "pose_01.png",
      "source_frame": "01-founder-plate3-grand-library-hall-4k-2026-11-27.png",
      "camera": {
        "intrinsics": {
          "fx": 741.4857177734375,
          "fy": 741.4857177734375,
          "cx": 640,
          "cy": 360,
          "width": 1280,
          "height": 720
        },
        "extrinsics": {
          "position": [
            4.440892098500626e-16,
            7.058104515075684,
            0
          ],
          "quaternion": [
            -0.0630543663449872,
            0.3155121655875405,
            0.020711251767059024,
            0.9465977309825617
          ],
          "coordinateSystem": "rub"
        }
      },
      "projected_splats": 1097046,
      "radius_capped_candidates": 20259,
      "coverage_pct": 100.0,
      "seconds": 4.439
    },
    {
      "pose": 2,
      "file": "pose_02.png",
      "source_frame": "02-view.png",
      "camera": {
        "intrinsics": {
          "fx": 741.4857177734375,
          "fy": 741.4857177734375,
          "cx": 640,
          "cy": 360,
          "width": 1280,
          "height": 720
        },
        "extrinsics": {
          "position": [
            3,
            2.5,
            4
          ],
          "quaternion": [
            -0.15894571285596912,
            0.31175778710130225,
            0.05298190428532305,
            0.9352733613039068
          ],
          "coordinateSystem": "rub"
        }
      },
      "projected_splats": 899690,
      "radius_capped_candidates": 4976,
      "coverage_pct": 100.0,
      "seconds": 1.51
    },
    {
      "pose": 3,
      "file": "pose_03.png",
      "source_frame": "03-founder-plate-grand-library-2026-11-27.png",
      "camera": {
        "intrinsics": {
          "fx": 1024.5279541015625,
          "fy": 1024.5279541015625,
          "cx": 640,
          "cy": 360,
          "width": 1280,
          "height": 720
        },
        "extrinsics": {
          "position": [
            -0.03401862980584536,
            1.2469744682312012,
            0.025741458587392962
          ],
          "quaternion": [
            0.06292575873387339,
            0.31967540392844523,
            -0.02335653006486092,
            0.9451467915166835
          ],
          "coordinateSystem": "rub"
        }
      },
      "projected_splats": 937705,
      "radius_capped_candidates": 20638,
      "coverage_pct": 100.0,
      "seconds": 1.566
    },
    {
      "pose": 5,
      "file": "pose_05.png",
      "source_frame": "05-founder-plate3-solnik-library-entrance-4k-2026-11-27.png",
      "camera": {
        "intrinsics": {
          "fx": 962.977783203125,
          "fy": 962.977783203125,
          "cx": 640,
          "cy": 360,
          "width": 1280,
          "height": 720
        },
        "extrinsics": {
          "position": [
            -0.03401862980584536,
            0.6134907007217407,
            0.025741458587392962
          ],
          "quaternion": [
            0.0870743332790774,
            0.3188777234230914,
            -0.028913173718864038,
            0.943344627574681
          ],
          "coordinateSystem": "rub"
        }
      },
      "projected_splats": 1058574,
      "radius_capped_candidates": 18209,
      "coverage_pct": 100.0,
      "seconds": 1.527
    },
    {
      "pose": 8,
      "file": "pose_08.png",
      "source_frame": "08-founder-plate4-grand-library-dome-4k-2026-11-28.png",
      "camera": {
        "intrinsics": {
          "fx": 663.5833129882812,
          "fy": 663.5833129882812,
          "cx": 640,
          "cy": 360,
          "width": 1280,
          "height": 720
        },
        "extrinsics": {
          "position": [
            -0.03401862980584536,
            -0.7697922587394714,
            0.025741458587392962
          ],
          "quaternion": [
            0.254383151699693,
            0.3080471780001807,
            -0.08391472931783416,
            0.9128825041926102
          ],
          "coordinateSystem": "rub"
        }
      },
      "projected_splats": 1653728,
      "radius_capped_candidates": 12620,
      "coverage_pct": 100.0,
      "seconds": 1.611
    },
    {
      "pose": 10,
      "file": "pose_10.png",
      "source_frame": "10-founder-plate4-librarians-desk-of-light-4k-2026-11-28.png",
      "camera": {
        "intrinsics": {
          "fx": 760.0665893554688,
          "fy": 760.0665893554688,
          "cx": 640,
          "cy": 360,
          "width": 1280,
          "height": 720
        },
        "extrinsics": {
          "position": [
            -0.03401862980584536,
            0.8885319232940674,
            0.025741458587392962
          ],
          "quaternion": [
            -0.008067052215669534,
            0.32024774843377113,
            0.0007914929051423975,
            0.9472991480153622
          ],
          "coordinateSystem": "rub"
        }
      },
      "projected_splats": 958951,
      "radius_capped_candidates": 20087,
      "coverage_pct": 100.0,
      "seconds": 1.557
    },
    {
      "pose": 20,
      "file": "pose_20.png",
      "source_frame": "20-view.png",
      "camera": {
        "intrinsics": {
          "fx": 768.4472884640348,
          "fy": 768.4472884640348,
          "cx": 640,
          "cy": 360,
          "width": 1280,
          "height": 720
        },
        "extrinsics": {
          "position": [
            3,
            2.5,
            4
          ],
          "quaternion": [
            -0.15543273374268138,
            0.3159316029799364,
            0.0525487211763253,
            0.9344873029755607
          ],
          "coordinateSystem": "rub"
        }
      },
      "projected_splats": 881142,
      "radius_capped_candidates": 4912,
      "coverage_pct": 100.0,
      "seconds": 1.56
    }
  ]
}
```

## render_atlas_cpu.py (verbatim)

```python
"""SPZ v2 degree-zero diagnostic rasterizer. No GPU. Not Spark parity or production rendering.
Usage: python render_atlas_cpu.py ORIGINAL.zip OUTDIR [camera IDs, 1-based]
Requires numpy scipy numba pillow. Source archive never modified.
"""
import sys, zipfile, gzip, struct, hashlib, json, time
from pathlib import Path
import numpy as np
from scipy.spatial.transform import Rotation
from numba import njit
from PIL import Image, ImageDraw

@njit(cache=True)
def render(p, sc, q, rgb, alpha, R, t, fx,fy,cx,cy,w,h):
    # RUB camera world->image: right, down, forward
    pc=(p-t)@R.T
    order=np.argsort(pc[:,2]); out=np.zeros((h,w,3),np.float32); trans=np.ones((h,w),np.float32)
    count=0; capped=0
    for i in order:
        x,y,z=pc[i]; a=alpha[i]
        if z<=0.03 or a<1/255: continue
        u=fx*x/z+cx; v=fy*y/z+cy
        # project anisotropic 3D covariance via pinhole Jacobian
        qx,qy,qz,qw=q[i]; s0,s1,s2=sc[i]
        axes=np.array([[1-2*(qy*qy+qz*qz),2*(qx*qy-qz*qw),2*(qx*qz+qy*qw)], [2*(qx*qy+qz*qw),1-2*(qx*qx+qz*qz),2*(qy*qz-qx*qw)], [2*(qx*qz-qy*qw),2*(qy*qz+qx*qw),1-2*(qx*qx+qy*qy)]])
        axes=R@axes
        a00=0.25; a01=0.; a11=0.25
        for j in range(3):
            s=sc[i,j]; dx=fx/z*(axes[0,j]-x/z*axes[2,j])*s;dy=fy/z*(axes[1,j]-y/z*axes[2,j])*s
            a00+=dx*dx;a01+=dx*dy;a11+=dy*dy
        # 3 sigma bounds, capped for diagnostic runtime
        rx=3*np.sqrt(a00); ry=3*np.sqrt(a11)
        if rx>256 or ry>256: capped+=1
        rx=min(rx,256.);ry=min(ry,256.)
        lo=max(0,int(np.floor(u-rx)));hi=min(w-1,int(np.ceil(u+rx)))
        top=max(0,int(np.floor(v-ry)));bot=min(h-1,int(np.ceil(v+ry)))
        if lo>hi or top>bot:continue
        det=a00*a11-a01*a01
        if det<=0:continue
        inv00=a11/det; inv01=-a01/det; inv11=a00/det;count+=1
        for py in range(top,bot+1):
            dy=py+.5-v
            for px in range(lo,hi+1):
                T=trans[py,px]
                if T<.003:continue
                dx=px+.5-u;d=inv00*dx*dx+2*inv01*dx*dy+inv11*dy*dy
                if d>9:continue
                a2=min(.99,a*np.exp(-.5*d))
                if a2<1/255:continue
                for c in range(3):out[py,px,c]+=T*a2*rgb[i,c]
                trans[py,px]=T*(1-a2)
    return out,trans,count,capped

def main():
    archive=Path(sys.argv[1]);out=Path(sys.argv[2]);out.mkdir(exist_ok=True,parents=True)
    ids=list(map(int,sys.argv[3:])) or [1,2,3,5,8,10,20]
    with zipfile.ZipFile(archive) as f:
        blob=f.read('splats/01-splats-1.spz');cameras=json.loads(f.read('cameras.json'))
    sha=hashlib.sha256(blob).hexdigest();raw=gzip.decompress(blob)
    magic,ver,n,sh,bits,flags,reserved=struct.unpack('<IIIBBBB',raw[:16]);assert magic==0x5053474e and ver==2 and sh==0 and len(raw)==16+19*n
    b=np.frombuffer(raw,dtype=np.uint8,offset=16);p3=b[:9*n].reshape(-1,3,3).astype(np.int32);i=p3[:,:,0]+(p3[:,:,1]<<8)+(p3[:,:,2]<<16);p=((i^0x800000)-0x800000).astype(np.float64)/(1<<bits)
    alpha=b[9*n:10*n].astype(np.float64)/255
    # SPZ wide-range SH DC, colorScale=.15, SH_C0=.28209479.
    rgb=np.clip(.5+(b[10*n:13*n].reshape(-1,3).astype(np.float64)/255-.5)*(.28209479177387814/.15),0,1)
    sc=np.exp(b[13*n:16*n].reshape(-1,3).astype(np.float64)/16-10)
    xyz=b[16*n:19*n].reshape(-1,3).astype(np.float64)/127.5-1
    q=np.column_stack((xyz,np.sqrt(np.maximum(0,1-np.sum(xyz*xyz,axis=1)))));q/=np.linalg.norm(q,axis=1)[:,None]
    print('hash',sha,'count',n,'bounds',p.min(0),p.max(0),flush=True)
    logs=[]
    for k in ids:
        start=time.monotonic();cam=cameras[k-1]['camera'];intr=cam['intrinsics'];e=cam['extrinsics'];assert e['coordinateSystem']=='rub'
        R=np.diag([1.,-1.,-1.])@Rotation.from_quat(e['quaternion']).as_matrix().T;t=np.asarray(e['position'],dtype=np.float64)
        w,h=640,360;sx=w/intr['width'];sy=h/intr['height']
        img,T,count,capped=render(p,sc,q,rgb,alpha,R,t,intr['fx']*sx,intr['fy']*sy,intr['cx']*sx,intr['cy']*sy,w,h)
        name=f'pose_{k:02d}.png';Image.fromarray(np.uint8(np.clip(img,0,1)*255)).save(out/name)
        d={'pose':k,'file':name,'source_frame':cameras[k-1]['imageAsset']['url'],'camera':cam,'projected_splats':int(count),'radius_capped_candidates':int(capped),'coverage_pct':float(np.mean(T<.99)*100),'seconds':round(time.monotonic()-start,3)};logs.append(d);print(d['pose'],d['projected_splats'],d['coverage_pct'],d['seconds'],flush=True)
    (out/'report.json').write_text(json.dumps({'source_sha256':sha,'source_splats':n,'spz_version':ver,'sh_degree':sh,'flags':flags,'resolution':[640,360],'renderer':'CPU approximate Gaussian covariance projection, depth-ordered alpha composition, 0.25px² filter, 3 sigma, 256px radius cap, black background; no Spark parity','frames':logs},indent=2))
    sheet=Image.new('RGB',(1280,((len(ids)+1)//2)*390),(20,20,20));draw=ImageDraw.Draw(sheet)
    for j,k in enumerate(ids):
        x=(j%2)*640;y=(j//2)*390;sheet.paste(Image.open(out/f'pose_{k:02d}.png'),(x,y+30));draw.text((x+8,y+8),f'CPU diagnostic | exported pose {k:02d}',fill='white')
    sheet.save(out/'CPU_contact_sheet.jpg',quality=93)
if __name__=='__main__':main()
```

## SHA256SUMS.txt (verbatim)

```
3c2add4a393b20f3ec0251c2d9f7bc9924227215fcb8ccd2fd11c1d6a49eb181  README.txt
977989ae6486625a8f9b07221ef5943ddc41dcc68d1bcbb7727777185f4ca3d3  render_atlas_cpu.py
0b1a0799f1b3d69471308f5d209977c0802b8105c58bf9d40f4f4d70a9b9d60b  report.json
8f6ecd9e43f5a3fae95136bbd64ff5bd1a292067efad3fbfe84203f982744bbd  CPU_contact_sheet.jpg
b19e8df100ebfed4deea37ed3580ec351987402776a01ce2ef3aa6fb97a89edd  pose_01.png
10a7b33c04a08f7d47bce5dc6d9defb4a59b5b912d0f63e8b05a6cc6390434d1  pose_02.png
8976baa4952a2899d11603fa28066c11957761439e98570d1f4f04a84736c71b  pose_03.png
1963dcef9b666f73899af55e7d0ad226e7e359a86ac9e43f0f34632f9c38cc91  pose_05.png
24634d65fae6fb3231bbdda38efc060e2c12a07566888942d20066d03162d7aa  pose_08.png
986c1c1bca07425adcf2016c678c230de6866b7b1e4a8ccbe2c80173f32f9570  pose_10.png
4aa20166c9f39179ffc305f029191ec89957b104ac14b8ee34e36be14a7d5e0a  pose_20.png
```

## Watch visual note (not part of the delivery)

CPU_contact_sheet.jpg (1280x1560) viewed by the watch: pose 01 is recognizably the golden Grand Library hall (bridge/arch and glowing river visible, hazy and spark-heavy); poses 02, 03, 05, 08, 10 and 20 are far blurrier golden-brown splat clouds with large soft blobs and streak artifacts — consistent with the README's own caveat that the CPU rasterizer is not Spark-equivalent and large near-camera splats/clipping may cause artifacts. report.json claims 100.0% coverage on all 7 frames, 881,142–1,653,728 projected splats of 2,000,000 source splats, 640x360 renders, ~1.5–4.4 s per frame.
