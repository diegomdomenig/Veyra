# Cluster brief: alternative data

*For the ideation agent covering **alternative data**: FDA actions, clinical trials, patents, federal contracts, lobbying, congressional trades and committees, and Wikipedia page views. Read the shared instructions and the data card first. Your output goes to `docs/alpha_research/ideas/alternative.md` with ID prefix `AL`.*

| Agent | Focus | Output file | ID prefix |
|---|---|---|---|
| AL | Alternative data: FDA, trials, patents, contracts, lobbying, Congress, Wikipedia | `docs/alpha_research/ideas/alternative.md` | `AL` |

## What this data is good for

These sources record things companies do, or that happen to them, outside their own filings and press: a regulator's decision, a trial's progress, an invention, a government contract, money spent on lobbying, a politician's trade, public attention. Each covers only part of the universe — health care for FDA and trials, innovators for patents, contractors for awards — so most signals are **sparse**: a score for the firms with events, zero or missing for the rest. Expect three families:

- **event ideas** over days to weeks, around the moment a record becomes public;
- **slow ideas** over months, from flows of events (patent output, approvals pipeline, contract run rate, lobbying intensity);
- **relations between firms** built from the data itself (shared technology, citations, competing trials, shared government customers).

Cover every source, not only the richest. A few strong ideas on a thin source are worth more than a tenth variant of a patent idea.

## Questions to start from

These are starting points, not a checklist. Go well beyond them.

**Health: FDA and clinical trials**
- How do prices react to approvals that were or weren't expected? Material approvals (new molecular entities, efficacy supplements) against routine ones; priority against standard review; first approval for a small firm against one more for a large one.
- Generic approvals (ANDAs) against a brand: does the brand owner suffer after the first generics for its drug are approved?
- Device clearances and approvals: does the pace of a firm's clearances against its own history say something about its product cycle?
- Recalls: does a cluster of recalls, a Class I recall, or a recall of a top product predict trouble? Do competitors benefit? Recalls carry no product code, so competitors must be found through the firm's device clearances (`product_code`) or the recall text.
- Adverse-event reports (FAERS): does a rise in serious reports for a firm's main brands, against its history and the quarter's total, lead returns? The data arrives about four months after the quarter, and covers only 13-21 companies a year.
- Trials as a pipeline: late-stage trial counts, newly registered Phase 3 trials, results posted. Build on registration-time fields only ([decision 4](../decisions.md)); stop and completion dates are not usable.
- Competing trials: firms with trials in the same condition. Does one firm's approval, new registration or posted result move its rivals? (Collaborator lists are today's, so partnership ideas are out.)

**Innovation: patents**
- Grant value: KPSS value relative to market cap, and grants in weeks with little news (old 1.10). What else marks a valuable grant: claims, forward citations received, citations from other firms, technology class?
- Technology proximity: firms with overlapping patent classes (CPC) or that cite each other form peer groups that SIC codes miss. Does a firm lag its technology peers' returns, news or patent surge?
- Change in technology mix: entering new classes, concentrating or diversifying, moving toward classes where others are growing.
- Citations received as a slow measure of quality; citations given as a sign of whose technology a firm builds on.
- Patent output per unit of R&D (cross-source) and its change.

**Government: contracts and lobbying**
- Contract awards against a firm's own run rate, scaled by market cap: does the surprise drift? Which awards matter: new awards against modifications, sole against multiple-award, large against small relative to the firm?
- Obligations as a revenue nowcast for firms whose revenue depends on the government. Remember the 90-day delay for DoD actions.
- Lobbying: spend levels and changes, new issue areas, hiring of former officials (`covered_lobbyists`), stopping lobbying. Is a firm that starts lobbying on an issue facing a regulatory threat, or seeking a benefit?
- Firms that share a government customer or an issue area as a peer group.

**Congress**
- Purchases and sales by members, by owner (self or spouse), size range and filing delay. Does a late filing carry more information?
- Committee jurisdiction: trades by members on committees that oversee the firm's industry (committee spells from 2012-11).
- Clusters of members buying the same stock; trades just before relevant roll-call votes.
- Remember the licence: private research only.

**Attention: Wikipedia**
- Abnormal page views not explained by returns or news: the old thesis with a negative sign was consistently wrong-way (below). What mechanism would make unexplained attention a positive signal, and when would it turn negative?
- Attention before earnings or other scheduled events, as an amplifier of the reaction.
- Desktop against mobile views as a proxy for who is looking (professional against retail).
- Attention to peers: does a spike in a competitor's views move the firm?
- Only former top-1,000 names have views. Say so in each Wikipedia thesis.

## Pitfalls specific to this data

- **Hindsight in name matching.** The alias tables were written in 2026 from knowledge of which subsidiaries and acquisitions existed. Treat `alias` matches with care, and propose an `exact`-only variant for theses where it matters.
- **Today's version of the record.** FDA sponsors are current application holders. Trial phases, enrollment, sponsors and anticipated completion dates are as they read in 2026-12. Patent `cites_total` counts citations through 2024. Use only fields the card marks as point in time, or say why the hindsight is harmless.
- **Trial stop and completion dates, and collaborator lists, are not point in time ([decision 4](../decisions.md)).** `completed`, `terminated`, `withdrawn` and `suspended` events are dated by the record's last update, and the rows with a timely date are selected by never having been edited again. Don't build ideas on them. The old `dx_trial_quiet_termination` rested on termination events; it is listed below for reference only.
- **Assumed disclosure.** CRLs are dated on the assumption that companies disclosed them at once. Also, there are too few mapped CRLs for a stand-alone signal; combine them with other FDA events.
- **Short or broken coverage.**
  - DoD and USAspending: 2012-2021 only until the 2022-2023 re-pull ([decision 6](../decisions.md)). Mark these theses as *short history*.
  - Congressional trades: filings from 2014.
  - Wikipedia: former top-1,000 names only, and a definition break at 2015-05.
  - Recalls: from 2012-06.
- **Sparse and concentrated portfolios.** FDA and trial signals touch 40-400 firms a year, nearly all in health care. After industry neutralisation the comparison is within health care only, and a day may hold only a few names. Say whether the score should be zero, missing or carried forward between events, and how long it is held.
- **Scaling.** Award, patent and lobbying amounts mean little without the firm's size: scale by market cap or by the firm's own history.
- **Event date against known date.** Most sources have no time of day, so an event can't be placed before or after 15:30 within its day. Use `known` (usually the session after the event date). The decision time is 15:30 of *t* ([decision 1](../decisions.md)).
- **Licences.** Congressional trades are for private research only; don't copy rows into ideas.

## How the old library did here

Old results were for the top 1,000, in-sample 2012-2019. "Best gross" is the best variant's gross Sharpe; "Median gross" is the median over its variants. Read them as a rough map of what has been tried, not as a target. Some ideas also used other data, shown in the "Other data" column.

- **Strongest:**
  - attention without material news (many articles and Wikipedia views, nothing material, after a rise): 1.22, with news and LLM scores;
  - valuable patent grants with little news: 1.10 best, 1.05 median, so steady across variants;
  - repeated recalls: 0.78.
- **Middling, 0.38-0.55:** patents per R&D dollar, attention before earnings, government dependency, quiet trial terminations, device clearance pace.
- **Weak, 0.28 or below:** DoD award surprises, drift after FDA approvals, congressional purchase clusters, slow growth in consumer page views, generic entry against a brand, federal obligation growth (−0.11).
- **Wrong-way:** abnormal Wikipedia attention with a negative sign scored −1.03 best and −1.11 median. Every variant was wrong-way, so the opposite sign (attention followed by outperformance, in 2012-2019, top 1,000) is a live hypothesis.

Each source had one to four old ideas, with six variants each. Large parts are untouched: trials beyond terminations, adverse events, recalls' spillover to competitors, technology peers from patent classes and citations, lobbying, committee-linked congressional trades.

### The 15 old ideas that used alternative & government data

| Old idea | What it tested | Other data | Horizon | Best gross | Median gross | Variants |
|---|---|---|---|---|---|---|
| `dx_attention_no_materiality` | many articles, nothing new | News, LLM scores | 3-10d | 1.22 | 0.94 | 6 |
| `dx_patent_grant_low_attn` | valuable grants that nobody noticed | News | 1-3m | 1.10 | 1.05 | 6 |
| `dx_recall_cluster` | repeated recalls | Financial statements | 3-6m | 0.78 | 0.57 | 6 |
| `dx_innov_efficiency` | patents per dollar of R&D | Financial statements | 6-12m | 0.55 | 0.23 | 6 |
| `dx_wiki_pre_earnings` | attention before the announcement | Earnings calendar & estimates | 1-3m | 0.47 | 0.24 | 6 |
| `dx_gov_dependency` | exposure to government demand | Financial statements | 6-12m | 0.46 | 0.10 | 6 |
| `dx_trial_quiet_termination` | a late-stage trial stopped without a press release | News, LLM scores | 5-40d | 0.43 | 0.23 | 6 |
| `dx_device_clearance_flow` | the rate of device clearances |  | 3-6m | 0.38 | 0.22 | 6 |
| `dx_dod_award_surprise` | contract awards against the firm's run rate |  | 1-3m | 0.28 | 0.16 | 6 |
| `dx_fda_approval_drift` | after an approval |  | 1-4w | 0.25 | 0.24 | 6 |
| `dx_congress_cluster` | clustered purchases by members of Congress |  | 1-3m | 0.23 | 0.12 | 6 |
| `dx_wiki_demand_trend` | a slow rise in views of a consumer company |  | 3-6m | 0.15 | −0.08 | 6 |
| `dx_generic_entry_anda` | generic approvals against a brand |  | 1-3m | 0.04 | −0.22 | 6 |
| `dx_gov_obligation_growth` | federal obligations as a revenue nowcast | Financial statements | 1-6m | −0.11 | −0.21 | 6 |
| `dx_wiki_abn_attention` | abnormal page views | News | 1-4w | −1.03 | −1.11 | 6 |
