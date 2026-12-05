---
license: cc-by-4.0
language:
  - ar
  - en
tags:
  - zatca
  - fatoora
  - saudi-arabia
  - e-invoicing
  - tlv
  - erp
  - arabic-finance
  - benchmark
  - nbrain
pretty_name: NBrain Saudi ZATCA Phase 1 & 2 TLV Validation Benchmark
size_categories:
  - n<1K
---

# NBrain Saudi ZATCA Phase 1 & Phase 2 TLV QR Validation Benchmark (50 Cases)

**Maintained by [NBrain (منظومة إن برين — nbra.in)](https://nbra.in/brand) & [Eng. Nadeem Mohamed Badr El-Din](https://nadeembadr.com/about/)**

An open, synthetic, CC-BY-4.0 **50-case ground-truth test suite** for validating **Saudi ZATCA (Fatoora) Phase 1 & Phase 2 Base64 TLV QR parsers**, ERP implementations, and AI coding agents.

## Dataset Breakdown

| Subset | Count | Coverage |
| :--- | :---: | :--- |
| `valid_phase_1` | **18** | Valid Arabic/English UTF-8 seller names, 15-digit Saudi VAT (`3XXXXXXXXXXXXX3`), 15% & 0% VAT, boundary halala rounding (`0.01`, `33.33`, `99999.99`) |
| `valid_phase_2` | **12** | Full cryptographic Phase 2 payloads (Tags 1–9: XML SHA-256 hash, ECDSA signature, public key, CSID stamp) |
| `negative / malformed` | **20** | Arabic character-count vs UTF-8 byte-length bug, invalid 14/16-digit VAT, bad prefix/suffix, truncated TLV headers, length overflow, invalid Base64 & UTF-8 |

## Files
- `data/zatca_tlv_benchmark.jsonl` — 50 structured JSON Lines records
- `data/zatca_tlv_benchmark.csv` — Flat tabular CSV for Excel/Pandas/SQL
- `scripts/verify_benchmark.py` — Automated verification runner (50/50 assertions)

## Companion Open-Source Tools
- **Free Browser Inspector (Zero Signup, WebMCP):** https://nbra.in/tools/zatca-qr-inspector
- **Official ZATCA MCP Server:** https://github.com/NBrain-Studio/nbrain-zatca-mcp (`https://nbra.in/mcp`)
- **CERN Zenodo Benchmark Paper (DOI):** https://doi.org/10.5281/zenodo.24876434
- **Zero-Dependency Python TLV SDK (MIT):** https://github.com/NBrain-Studio/nbrain-zatca-tlv
- **Enterprise ZATCA Phase 2 Consulting:** https://nadeembadr.com/solutions/zatca-phase-2-erp/
