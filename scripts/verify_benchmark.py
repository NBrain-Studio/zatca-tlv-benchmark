"""Deterministically verify all 50 rows of the NBrain ZATCA TLV Benchmark Dataset."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "nbrain-zatca-mcp" / "src"))
from nbrain_zatca_mcp.server import decode_zatca_tlv

rows = [
    json.loads(ln)
    for ln in (Path(__file__).resolve().parents[1] / "data" / "zatca_tlv_benchmark.jsonl")
    .read_text(encoding="utf-8")
    .splitlines()
    if ln.strip()
]
assert len(rows) == 50, f"Expected 50 cases, found {len(rows)}"

passed = 0
for r in rows:
    try:
        dec = decode_zatca_tlv(r["base64_payload"])
        actual_valid = bool(
            dec["valid_phase1_structure"]
            and dec["valid_saudi_vat_number"]
            and all(
                str(dec["fields"].get(k, "")).strip()
                for k in ("seller_name", "vat_number", "timestamp", "total_with_vat", "vat_amount")
            )
        )
        actual_phase = dec["phase"] if actual_valid else "invalid"
    except Exception:
        actual_valid = False
        actual_phase = "invalid"
    assert actual_valid == r["expected_valid"], f"FAIL {r['id']}: expected_valid={r['expected_valid']} actual={actual_valid}"
    assert actual_phase == r["expected_phase"], f"FAIL {r['id']}: expected_phase={r['expected_phase']} actual={actual_phase}"
    passed += 1

print(f"BENCHMARK_VERIFIED: {passed}/50 cases matched expected ZATCA Phase 1/2 & negative ground truth.")
