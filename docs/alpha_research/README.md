# Alpha research, round 2 (top 2,000, 2012-2023): ideation prompts

**Status (2026-12-31):** closed. The daily alphas made from these catalogues were deleted, with their reports, for a fresh start (git tag `daily-alphas-final`). The catalogues, cards and briefs stay. The intraday rounds have their own folders, from [`intraday3/`](intraday3/testing_rules.md) on.

This page describes how the ideation was set up on 2026-12-16.

## How a prompt is assembled

Each ideation agent (Fable 5.2) gets three parts, in this order:

1. [`ideation_core.md`](ideation_core.md): shared instructions. Goal, setting, how to think, process, rules and output format.
2. `cards/<cluster>.md`: the **data card**. Tables, fields, coverage and when each field becomes known.
3. `briefs/<cluster>.md`: the **cluster brief**. Seed questions, pitfalls, and the old ideas in this area with their old results.

Each agent writes its catalogue to `ideas/<file>.md`. Opus 5.5 agents then implement the catalogues.

## Clusters

There are 13 clusters and 20 ideation agents. Large clusters are split by focus, so that one agent doesn't spend its effort on the obvious ideas. Each brief has a table giving every agent's focus, output file and ID prefix.

| Cluster | Card | Brief | Agents (ID prefix) |
|---|---|---|---|
| Daily prices and volume | [card](cards/price_volume.md) | [brief](briefs/price_volume.md) | 4: short horizon (PS), momentum (PM), risk (PR), stat-arb (PA) |
| Fundamentals (XBRL statements) | [card](cards/fundamentals.md) | [brief](briefs/fundamentals.md) | 3: levels (FQ), changes (FC), structure and actions (FS) |
| Earnings calendar and estimates | [card](cards/earnings.md) | [brief](briefs/earnings.md) | 1 (EA) |
| SEC filings, corporate events and filing text | [card](cards/filings_events.md) | [brief](briefs/filings_events.md) | 2: events and calendar (FL), filing text (FT) |
| Insider trades | [card](cards/insider_trades.md) | [brief](briefs/insider_trades.md) | 1 (IN) |
| Institutional holdings (13F, ADV, 13D/G, N-PORT) | [card](cards/institutional_holdings.md) | [brief](briefs/institutional_holdings.md) | 1 (OW) |
| News | [card](cards/news.md) | [brief](briefs/news.md) | 1 (NW) |
| Analyst actions | [card](cards/analyst_actions.md) | [brief](briefs/analyst_actions.md) | 1 (AN) |
| Short selling (FINRA, fails-to-deliver) | [card](cards/short_selling.md) | [brief](briefs/short_selling.md) | 1 (SH) |
| Company links | [card](cards/company_links.md) | [brief](briefs/company_links.md) | 2: economic links (LE), co-movement and co-attention (LC) |
| Macro, rates and ETFs | [card](cards/macro_etf.md) | [brief](briefs/macro_etf.md) | 1 (MA) |
| Alternative data (patents, FDA, trials, contracts, Congress, Wikipedia) | [card](cards/alternative.md) | [brief](briefs/alternative.md) | 1 (AL) |
| Cross-source combinations | all cards | [brief](briefs/cross_source.md) | 1 (XS), after the others |
| Intraday bars, trade features and the 15:30 snapshot (shared reference) | [card](cards/intraday.md) | none | none: added after ideation for the implementing agents ([decisions](decisions.md), 1 and 6) |

## Data to finish before testing (as listed on 2026-12-16)

This list is kept as history; most gaps were closed in the rebuilds of 2026-12-17 to 12-19. Per-thesis readiness, as of 2026-12-17: [`data_readiness.md`](data_readiness.md).

Ideation only needs the cards. These gaps, found while writing the cards, must be closed before the ideas are tested on the top 2,000:

- **Filing text, segments and share classes:** still mostly cover the old top 1,000. The SEC extension is running.
- **Benzinga earnings table:** rebuild so that new names get the 8-K release time.
- **Analyst actions and the intraday-derived event tables:** both stop at 2019-12-31; rebuild through 2023.
- **Company-link graphs:** rebuild per universe.
- **Government contracts:** stop at 2021-12; re-pull 2022-2023.
- **Wikipedia page views:** none for the new names (re-pull deferred).
- **Short interest:** starts 2017-12. N-PORT starts 2019-10. Both are thin by nature; nothing to fix.

## Principles agreed with Diego (2026-12-16)

- **A wide funnel, not a gate.** Aim for 100 or more theses per agent. The second pass removes only clear failures. Everything kept is tested, and Diego chooses by judgement; there are no automatic cut-offs.
- **A clear story, not a proof.** No need to show who loses or why the effect hasn't been arbitraged away.
- **Lookbacks fit the data's frequency.** An idea is robust if the sign holds across nearby lookbacks; equal strength isn't required.
- **Old ideas and their results are visible**, for inspiration. Nothing from 2024-2026 reaches the agents.
