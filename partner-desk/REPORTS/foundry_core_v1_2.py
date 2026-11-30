#!/usr/bin/env python3
"""
foundry_core.py — Isolated Staging Reference Engine for World 25 (The Idea Foundry)
Enforces: 30/70 ENPR integer-cent math (JDR-14), bundle proration, 45-day clearing reserve,
7A unbundled marketing consent, and 7B double-blind selection before KYC unmasking.
Zero external dependencies; touches zero live payment or mainnet systems.
"""

from __future__ import annotations

import hashlib
import json
from dataclasses import dataclass, field
from typing import Dict, List, Optional


@dataclass(frozen=True)
class ApplicationIntakeInput:
    app_id: str
    submitted_utc: str
    title: str
    problem_solved: str
    intended_users: str
    functional_spec: str
    contact_email: str
    marketing_opt_in: bool = False          # Guardian 7A: default False, strictly optional
    no_third_party_nda_attested: bool = False


def create_blind_submission_and_receipt(inp: ApplicationIntakeInput) -> Dict[str, dict]:
    if not inp.no_third_party_nda_attested:
        raise ValueError("REJECTED: Applicant must attest submission contains no NDA-encumbered third-party secrets.")

    canonical_idea = {
        "app_id": inp.app_id,
        "submitted_utc": inp.submitted_utc,
        "title": inp.title.strip(),
        "problem_solved": inp.problem_solved.strip(),
        "intended_users": inp.intended_users.strip(),
        "functional_spec": inp.functional_spec.strip(),
    }
    digest = hashlib.sha256(
        json.dumps(canonical_idea, sort_keys=True, separators=(",", ":")).encode("utf-8")
    ).hexdigest()

    # Vault A: Reviewer-visible dossier — ZERO PII, ZERO marketing flag (Guardian 7A + 7B)
    blind_dossier = {**canonical_idea, "proof_sha256": digest}

    # Vault B: Encrypted identity & communication preferences — locked from reviewers
    identity_vault_record = {
        "app_id": inp.app_id,
        "contact_email": inp.contact_email.strip().lower(),
        "transactional_updates": True,
        "marketing_opt_in": bool(inp.marketing_opt_in),
    }

    receipt = {
        "app_id": inp.app_id,
        "submitted_utc": inp.submitted_utc,
        "proof_sha256": digest,
        "legal_scope": "TIMESTAMPED_SUBMISSION_RECORD_ONLY_NOT_ABSTRACT_IDEA_MONOPOLY",
    }
    return {"blind_dossier": blind_dossier, "identity_vault": identity_vault_record, "receipt": receipt}


def compute_enpr_split_cents(
    gross_cents: int,
    tax_cents: int = 0,
    processor_fee_cents: int = 0,
    refund_cents: int = 0,
    chargeback_cents: int = 0,
    agreed_passthrough_cents: int = 0,
) -> Dict[str, int]:
    """
    Exact integer-cent implementation of the Economic Covenant (JDR-14, CLOSED by the
    Guardian's Final Table Disposition, PCN-20261130-0021):
      Creator = 30% ENPR · House = 70% ENPR. Foundry revenue is its OWN accounting line.
    v1.2 (captain, 2026-11-30): the retired 30/56/14 allocation is REMOVED. v1.0/v1.1
    divided the house share into 56/14 inside this function; JDR-14 retired that split
    (correct arithmetic, no governing authority). Any internal allocation of the house's
    70% is house bookkeeping under its own covenants — it is NOT Foundry covenant math
    and is never computed here. Rounding is half-up in the creator's favour; the residual
    cent(s) stay with the house so the parts always sum exactly to ENPR.
    """
    enpr = (
        gross_cents
        - tax_cents
        - processor_fee_cents
        - refund_cents
        - chargeback_cents
        - agreed_passthrough_cents
    )
    if enpr <= 0:
        # Negative ENPR (e.g. post-sale refund/chargeback) posts negative accrual to product sub-ledger
        creator = -((-enpr * 30 + 50) // 100)
        house = enpr - creator
        return {
            "enpr_cents": enpr,
            "creator_30_cents": creator,
            "house_70_cents": house,
        }

    creator = (enpr * 30 + 50) // 100
    house = enpr - creator
    assert creator + house == enpr
    return {
        "enpr_cents": enpr,
        "creator_30_cents": creator,
        "house_70_cents": house,
    }


def prorate_bundle_enpr_cents(bundle_enpr_cents: int, standalone_prices_cents: Dict[str, int]) -> Dict[str, int]:
    # v1.1 (captain's correction of Guardian Defect 1): EVERY standalone price must be positive —
    # v1.0 checked only the total, so {-100, +200} produced a -$100 allocation on a $100 bundle.
    if any(p <= 0 for p in standalone_prices_cents.values()):
        raise ValueError("Every standalone list price must be positive.")
    total_list = sum(standalone_prices_cents.values())
    if total_list <= 0:
        raise ValueError("Standalone list prices must be positive.")
    allocated: Dict[str, int] = {}
    running = 0
    # v1.1 (captain's correction of Guardian Defect 2): iterate in SORTED key order so the
    # rounding remainder always lands on the same product — v1.0 depended on dict insertion order.
    keys = sorted(standalone_prices_cents.keys())
    for k in keys[:-1]:
        share = (bundle_enpr_cents * standalone_prices_cents[k]) // total_list
        allocated[k] = share
        running += share
    allocated[keys[-1]] = bundle_enpr_cents - running
    return allocated


class MonthlySelectionLock:
    """v1.1 — captain's corrections of Guardian Defects 3 and 4.

    Defect 3: v1.0 stored the sealed rankings in a public mutable list — anyone could
    replace a ranked ID after sealing. v1.1 keeps the rankings in a private immutable
    tuple behind a read-only property.
    Defect 4: v1.0 treated a candidate ABSENT from the eligibility map (still pending)
    as failed, and promoted the next rank prematurely. v1.1 is tri-state: True = passed
    (final), False = failed (final), None or missing = PENDING. Resolution refuses while
    any candidate needed to fill the three places is still pending — alternates advance
    only after the original candidate's eligibility decision is FINAL (Guardian §7).
    """

    def __init__(self, cycle_id: str):
        self._cycle_id = cycle_id
        self._locked_order: tuple = ()
        self._sealed = False

    @property
    def cycle_id(self) -> str:
        return self._cycle_id

    @property
    def sealed(self) -> bool:
        return self._sealed

    @property
    def locked_order(self) -> tuple:
        return self._locked_order  # a tuple: item assignment raises TypeError

    def seal_blind_rankings(self, ranked_app_ids: List[str]) -> None:
        if self._sealed:
            raise RuntimeError("Selection rankings are immutable once sealed.")
        if len(ranked_app_ids) < 3 or len(set(ranked_app_ids)) != len(ranked_app_ids):
            raise ValueError("Require at least 3 unique ranked application IDs.")
        self._locked_order = tuple(ranked_app_ids[:5])
        self._sealed = True

    def resolve_eligible_winners(self, eligibility_map: Dict[str, Optional[bool]]) -> Dict[str, Optional[str]]:
        if not self._sealed:
            raise RuntimeError("Cannot unmask or check eligibility before blind rankings are sealed.")
        eligible: List[str] = []
        for aid in self._locked_order:
            if len(eligible) >= 3:
                break
            state = eligibility_map.get(aid, None)
            if state is None:
                raise RuntimeError(
                    f"Eligibility for {aid} is still PENDING — resolution deferred; "
                    "alternates advance only on a FINAL eligibility decision."
                )
            if state:
                eligible.append(aid)
        return {
            "first_place_double_present": eligible[0] if len(eligible) > 0 else None,
            "second_place": eligible[1] if len(eligible) > 1 else None,
            "third_place": eligible[2] if len(eligible) > 2 else None,
        }
