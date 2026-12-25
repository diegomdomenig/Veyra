# Alphas that use "this company has no trials, approvals, PMAs or patents"

Old rows of ClinicalTrials.gov and of the FDA files name today's owner. Where the original owner could not be found, a
company that was bought later seems to have none, so "has none" can still say a little about a purchase in the future.
The third repair round (790806e9, 24 December 2026) moved about 3,200 PMA rows, 1,900 approvals and 4,000 trials back to
their owners of the time. About 2,170 lead trials still look like a bought company's without proof, and 9,920 mapped rows
of generics were not checked. The list comes from reading the code, not from results. Paths: `src/veyra/research/alphas`.

**Few or none is the signal itself: judge these with care**
- `dx/fn_alt.py` `innov_efficiency` (no patents gives the lowest score)
- `r2/alternative.py` AL32, 1/(1 + earlier Phase 3 trials): main and most variants, above all `__newcond`, `__first`,
  `__few2`, `__few5`, `__few10`, `__many`, `__ls_few5`; AL1 `__ap_few`; AL48 `__ctrl_nweeks`

**Having some is a filter**
- `dx/fn_alt.py` `device_clearance_flow`; `dx/fn_misc.py` `recall_cluster`
- `r2/alternative.py` AL1, AL23, AL32, AL48, AL62; `research/intraday/r4_links2.py` `tech_edges` (at least 10 patents)

**None scores 0 across the universe (weaker)**
- `dx`: `patent_grant_low_attn`, `fda_approval_drift`, `trial_quiet_termination`, `generic_entry_anda`
- `r2/alternative.py`: the `univ` variants of AL1, AL23, AL32, AL48

**In strategies:** `strategy_ml.py` picks `r2_al23_rec_event_surge__flag1` and `r2_al32_trial_ph3_start__ls_h126`;
`composites.py` and `strategies.py` use `patent_grant_low_attn` and `recall_cluster`.

Purchases within two years among companies without any, against the number expected at equal size and year: trials of
drug makers 78 / 67.6 (z 1.6), of device makers 51 / 51.4, approvals 205 / 197.6, PMAs 72 / 73.1, health patents
80 / 69.5 (z 1.5), technology patents 236 / 237.2. The figures for device makers flatter: missing names were partly
looked for among bought device makers without trials.
