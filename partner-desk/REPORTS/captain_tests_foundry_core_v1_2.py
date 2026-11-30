#!/usr/bin/env python3
"""Captain's execution tests for Gemini's foundry_core.py (PCN-0054: acceptance = captain's execution)."""
import random, sys
sys.path.insert(0, "/home/hatch/workspace/newwave/next-build/foundry-staging")
from foundry_core import (ApplicationIntakeInput, create_blind_submission_and_receipt,
                          compute_enpr_split_cents, prorate_bundle_enpr_cents, MonthlySelectionLock)

passed = failed = 0
def check(name, cond, detail=""):
    global passed, failed
    if cond: passed += 1; print(f"PASS  {name}")
    else: failed += 1; print(f"FAIL  {name}  {detail}")

# 1. Split math — the Guardian's own simulator case: $69 price, $9 deductions -> $60 net -> creator $18
r = compute_enpr_split_cents(6900, tax_cents=300, processor_fee_cents=600)
check("simulator $60 net -> creator $18.00", r["enpr_cents"] == 6000 and r["creator_30_cents"] == 1800, str(r))
check("house receives 70% (JDR-14)", r["house_70_cents"] == 4200, str(r))
check("v1.2: retired 56/14 keys absent", "house_ops_56_cents" not in r and "house_covenant_14_cents" not in r, str(r))

# 2. Fuzz 10,000 orders (AT-W25-06 shape): parts always sum to ENPR, creator never below floor(30%)
random.seed(25); ok = True
for _ in range(10000):
    g = random.randint(0, 500000); t = random.randint(0, g // 3); f = random.randint(0, g // 10)
    rf = random.randint(0, g // 5); cb = random.randint(0, g // 20); pt = random.choice([0, 0, random.randint(0, 500)])
    r = compute_enpr_split_cents(g, t, f, rf, cb, pt)
    if r["creator_30_cents"] + r["house_70_cents"] != r["enpr_cents"]: ok = False; break
    if r["enpr_cents"] > 0 and r["creator_30_cents"] * 100 < r["enpr_cents"] * 30 - 50: ok = False; break
check("fuzz 10,000 orders: zero cent drift", ok)

# 3. Negative ENPR (refund after payout math): parts sum, signs consistent
r = compute_enpr_split_cents(0, refund_cents=10000)
check("negative ENPR sums + signs", r["enpr_cents"] == -10000 and r["creator_30_cents"] == -3000
      and r["house_70_cents"] == -7000, str(r))

# 4. Bundle proration sums exactly and follows list-price weight
alloc = prorate_bundle_enpr_cents(10001, {"a": 6900, "b": 7900, "c": 9900})
check("bundle proration sums exact", sum(alloc.values()) == 10001, str(alloc))
check("bundle proration weighted", alloc["c"] > alloc["b"] > alloc["a"], str(alloc))

# 5. Intake: no NDA attestation -> rejected
try:
    create_blind_submission_and_receipt(ApplicationIntakeInput("FND-202611-0001", "2026-11-30T00:00:00Z",
        "T", "P", "U", "S", "x@y.z", marketing_opt_in=False, no_third_party_nda_attested=False))
    check("intake rejects un-attested submission", False)
except ValueError:
    check("intake rejects un-attested submission", True)

# 6. AT-W25-01 shape: marketing flag never reaches the blind dossier; dossiers identical across opt-in values
base = dict(app_id="FND-202611-0002", submitted_utc="2026-11-30T00:00:00Z", title="T", problem_solved="P",
            intended_users="U", functional_spec="S", contact_email="x@y.z", no_third_party_nda_attested=True)
d_no = create_blind_submission_and_receipt(ApplicationIntakeInput(**base, marketing_opt_in=False))
d_yes = create_blind_submission_and_receipt(ApplicationIntakeInput(**base, marketing_opt_in=True))
check("blind dossiers identical regardless of marketing opt-in", d_no["blind_dossier"] == d_yes["blind_dossier"])
check("no email / no marketing flag in blind dossier",
      "contact_email" not in d_no["blind_dossier"] and "marketing_opt_in" not in d_no["blind_dossier"])
check("receipt hash deterministic", d_no["receipt"]["proof_sha256"] == d_yes["receipt"]["proof_sha256"])

# 7. AT-W25-02 shape: unmask before seal raises; seal; #1 fails KYC -> #2 takes double present, #4 enters third
lock = MonthlySelectionLock("2026-11")
try:
    lock.resolve_eligible_winners({}); check("unmask before seal raises", False)
except RuntimeError:
    check("unmask before seal raises", True)
lock.seal_blind_rankings(["A1", "A2", "A3", "A4", "A5"])
w = lock.resolve_eligible_winners({"A1": False, "A2": True, "A3": True, "A4": True, "A5": True})
check("KYC FINAL-fail: #2 -> double present, #4 -> third", w["first_place_double_present"] == "A2"
      and w["second_place"] == "A3" and w["third_place"] == "A4", str(w))
try:
    lock.seal_blind_rankings(["B1", "B2", "B3"]); check("re-seal raises (immutable)", False)
except RuntimeError:
    check("re-seal raises (immutable)", True)

# 8. v1.1 regression — Guardian Defect 1: negative standalone price rejected
try:
    prorate_bundle_enpr_cents(10000, {"a": -10000, "b": 20000}); check("D1 fixed: negative price rejected", False)
except ValueError:
    check("D1 fixed: negative price rejected", True)

# 9. v1.1 regression — Guardian Defect 2: allocation identical regardless of insertion order
x = prorate_bundle_enpr_cents(10001, {"a": 6900, "b": 7900, "c": 9900})
y = prorate_bundle_enpr_cents(10001, {"c": 9900, "b": 7900, "a": 6900})
check("D2 fixed: order-independent rounding", x == y, f"{x} vs {y}")

# 10. v1.1 regression — Guardian Defect 3: sealed rankings cannot be mutated
try:
    lock.locked_order[0] = "INTRUDER"; check("D3 fixed: sealed rankings immutable", False)
except TypeError:
    check("D3 fixed: sealed rankings immutable", lock.locked_order[0] == "A1")

# 11. v1.1 regression — Guardian Defect 4: pending eligibility defers resolution, never auto-fails
lock2 = MonthlySelectionLock("2026-11")
lock2.seal_blind_rankings(["A1", "A2", "A3", "A4", "A5"])
try:
    lock2.resolve_eligible_winners({"A2": True, "A3": True, "A4": True, "A5": True})  # A1 missing = pending
    check("D4 fixed: pending defers resolution", False)
except RuntimeError:
    check("D4 fixed: pending defers resolution", True)
try:
    lock2.resolve_eligible_winners({"A1": None, "A2": True, "A3": True, "A4": True, "A5": True})
    check("D4 fixed: explicit None (pending) defers", False)
except RuntimeError:
    check("D4 fixed: explicit None (pending) defers", True)

print(f"\n{passed} passed, {failed} failed")
sys.exit(1 if failed else 0)
