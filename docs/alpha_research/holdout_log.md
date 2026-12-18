# Holdout (2024-2026) access and correction log

Every time research code or an agent reads or changes anything dated 2024-01-01 or later, one entry here. Strategy runs on the holdout are also logged by `veyra.research.strategies` in `reports/holdout_log_2024_u2000.md`.

| date | what | data touched | returns or results seen? | approved by |
|---|---|---|---|---|
| 2026-12-17 | 9 false identity links in 2024-2026 cut into new security ids (`clean.identity.IDENTITY_BREAKS`): ESMT→AVBP, HRT→ALMS, OSG→SUNS, DNMR→ONEG, MUI→TIC, EGF→SVCC, YMAB→CHOW, MHN→ADAC, RMAX→ADBT. Found by the data-fix agent's review of price-continuity links (ticker map: names, CIKs, first and last bars). | ticker map and security names only | no | user |
| 2026-12-17 | 2 same-CIK re-listings cut into new security ids (`IDENTITY_BREAKS`): SFD on 2025-01-28 and AHL on 2025-05-08 (old shares paid out in cash, then a new listing under the same CIK). Found by the code-review identity fix (long gaps need FIGI or CIK). | ticker map and security names only | no | user (code-review fixes, 2026-12-17) |
| 2026-12-18 | Tick-trade feature parts 2022-2026 (`data/clean/intraday/trades/parts_holdout`) re-keyed to the rebuilt ticker map; the 2026-12-17 re-key had missed them (found by the second code review). Reviewers read only id, ticker and date columns and counts of 2024+ rows. | trade-feature security ids only | no | user (second code review fixes, 2026-12-17) |
| 2026-12-18 | Identity rules that read 2024-2026 segments: links across security types refused (HSC→DDFZ, PDCO→CHA, INFA→GRNJ, IAS→SVAQU and others had set 2008-2023 types from 2025-26 segments); the universe now uses the type of the segment holding each formation date. Found by the second code review. | ticker map, segment types and names only | no | user (second code review fixes, 2026-12-17) |
