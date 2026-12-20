# Intraday round 3: thesis families

*Grouping of the 483 theses from the four ideation lenses (lead-lag LL, flows FL, events EV, time series TS). Nothing is dropped: every thesis is in exactly one family. Machine-readable copy: `families.csv`.*

## Counts

- Theses: 483 (LL 118, FL 99, EV 160, TS 106).
- Families: 185. Size distribution: 59 of size 1, 52 of size 2, 25 of size 3, 24 of size 4, 12 of size 5, 6 of size 6, 4 of size 7, 2 of size 8, 1 of size 9.
- Families with members from more than one lens: 73.
- Roles: core 185, variant 208, duplicate 63, opposite 27.
- Families by theme: Auctions and overnight 19; Intraday continuation and reversal 28; Lead-lag and relative value 31; Flow and order-book footprints 22; News 18; Earnings 11; Filings and insider 12; Analyst 5; Macro and cross-asset 10; Calendar and index mechanics 27; Other 2.
- Data tags (families / theses): `bars` 152 / 432; `news` 81 / 255; `daily` 90 / 244; `edgar` 52 / 158; `session_tick` 38 / 121; `earnings` 31 / 84; `llm` 27 / 63; `macro_cal` 15 / 54; `bucket_tick` 17 / 52; `analyst` 10 / 38; `filing_text` 12 / 34; `index_cal` 12 / 25; `nbbo` 5 / 19; `insider` 6 / 19; `missing` 3 / 9.
- Execution (families / theses; a family can carry more than one): `continuous` 133 / 354; `auction` 66 / 175; `auction+cont` 43 / 144; `passive_limit` 23 / 55.

## How the grouping was done

I read the extract of all 483 theses and assigned each to a family, opening the full blocks only where the extract left the rule unclear. A family is a set of theses one implementation could test as one signal with variants: the same trigger or ranking variable, the same mechanism, compatible timing. Where the same mechanism is traded at very different points (for example a 15:30 cross-sectional book and a minute-level event rule), I kept them together when the trigger and the data are shared (the arms differ only in entry time), and split them when the trigger differs (a news timestamp against a price shock, an earnings release against any story). Roles: *core* is the reference thesis; *variant* changes the universe, timing or a conditioner; *duplicate* is a near-identical rule to another member (often from another lens); *opposite* predicts the opposite sign on overlapping events. Opposites are kept with the rule they oppose. Many theses also contain both arms internally (follow with news, fade without); those are noted in the family text and in the opposite list. Data tags and execution type are given per family; priority and horizon per thesis come from the agents. Families are ordered by theme, then by how closely they relate.

## Duplicate sets across lenses

Independent agents converged on these rules. Listed with the family that holds them; ids in brackets are close relatives in the same set.

1. **Day's residual at the close, reversed overnight, news flips the sign**: LL59, FL32, TS90, EV8 (EV/FL/LL/TS; F15). Four lenses.
2. **First half hour predicts the last half hour**: FL4, TS1, LL68, [LL60], [TS41], [EV142] (EV/FL/LL/TS; F20). Four lenses.
3. **No-news opening gap fades**: TS26, LL58, [FL29], [EV13] (EV/FL/LL/TS; F2). Four lenses; they disagree on the auction-volume condition.
4. **Pause or halt reopening overshoot**: FL68, TS61, EV28, [LL115] (EV/FL/LL/TS; F45). Four lenses.
5. **Same half hour, day after day**: LL61, FL7, TS98, [FL8], [TS13] (FL/LL/TS; F157).
6. **Overnight and intraday return components persist**: LL62, FL23, TS92, [FL24], [TS93] (FL/LL/TS; F16).
7. **High beta at night, low beta by day**: LL72, FL25, TS94 (FL/LL/TS; F17).
8. **Pre-FOMC drift**: FL87, EV135, TS19 (EV/FL/TS; F155).
9. **Attention stocks open rich and fade**: FL26, EV21, TS29 (EV/FL/TS; F4).
10. **No-news intraday residual fade**: LL51, EV6, TS46 (EV/LL/TS; F34).
11. **Rule 201 trigger bounce**: FL66, TS60, EV27 (EV/FL/TS; F44).
12. **Reversion to the session VWAP**: LL63, FL82, TS47 (FL/LL/TS; F30).
13. **Squeeze continuation into the close, then reversal**: FL71, TS62, [LL50] (FL/LL/TS; F42).
14. **Day-so-far move into the close (leveraged ETFs) and its overnight reversal**: FL1, TS2, FL3, TS3 (FL/TS; F21).
15. **Single-stock day move into the close**: FL6, TS85 (FL/TS; F21).
16. **Index bought at a weak close, sold at the open**: FL20, TS4 (FL/TS; F13).
17. **Limit-on-open provision**: FL28, TS27 (FL/TS; F5).
18. **Limit-on-close provision**: FL12, TS88 (FL/TS; F11).
19. **Closing print away from the late VWAP reverts**: FL13, TS89 (FL/TS; F12).
20. **Late NYSE opening print fades**: FL30, TS34 (FL/TS; F6).
21. **Morning after a rout: selling then bounce**: FL34, TS18, [TS96] (FL/TS; F25).
22. **Thin midday moves revert**: FL85, TS58, [TS8] (FL/TS; F26).
23. **European close inflection**: FL38, TS16 (FL/TS; F170).
24. **Smart money index**: FL93, TS20 (FL/TS; F19).
25. **Breadth against SPY**: LL80, TS21 (LL/TS; F58).
26. **Expiry pinning**: FL76, TS63 (FL/TS; F167).
27. **Block sales revert, block buys persist**: FL72, TS71 (FL/TS; F83).
28. **Odd-lot imbalance**: FL73, TS73 (FL/TS; F84).
29. **Retail buying of fallers is right**: FL74, TS75 (FL/TS; F89).
30. **Retail day traders flatten into the close**: FL18, TS86 (FL/TS; F90).
31. **First-half-hour signed flow continues**: FL31, TS37 (FL/TS; F79).
32. **Day's signed flow continues into the close**: FL14, TS78 (FL/TS; F80).
33. **Metaorder footprint (volume, efficiency, one-signed buckets)**: FL15, TS67 (FL/TS; F81).
34. **Settlement-window pressure (crude, gold, Treasuries)**: FL89, TS15, [FL88] (FL/TS; F169).
35. **Tick-constrained market making**: FL90, TS100 (FL/TS; F94).
36. **Resting limits around a market- or sector-adjusted VWAP**: LL77, TS101 (LL/TS; F98).
37. **Short covering into the close**: FL19, TS87 (FL/TS; F43).
38. **Early-close sessions**: FL86, TS106 (FL/TS; F179).
39. **Off-exchange (TRF) share as a signal of move quality**: TS72, FL75 (FL/TS; F86). Same feature, different rules.
40. **Air pockets on thin trading**: LL83, TS44, TS12 (LL/TS; F27). LL83's lone-jump arm.
41. **Round numbers and prior extremes**: FL80, TS52, FL81, TS49 (FL/TS; F31, F32). Two pairs.
42. **Index pre-market move resolved at the open**: TS14, EV140, [TS5] (EV/TS; F3).
43. **Trend or revert by regime**: FL5, TS23, [FL79], [TS24] (FL/TS; F22).
44. **Pre-market cross-asset moves and stocks' opening gaps**: LL100, EV139 (EV/LL; F1).
45. **Heavyweight drags unrelated members**: LL14, EV153, [LL81] (EV/LL; F55).
46. **FOMC: rate-sensitive stocks follow TLT**: LL19, EV138 (EV/LL; F148).
47. **Scheduled 10:00 releases reach matched sectors late**: LL18, EV143 (EV/LL; F147).
48. **EIA report and energy equities**: LL91, EV144 (EV/LL; F149).
49. **Gold to miners**: LL93, EV145 (EV/LL; F150).
50. **Peers of pre-open reporters drift**: LL23, EV64, [LL25] (EV/LL; F67).
51. **Sympathy gaps on weak links fade**: LL26, EV79 (EV/LL; F67).
52. **Pending reporters priced from peers**: LL27, EV77, [EV65], [LL118] (EV/LL; F127). LL27 contains both the U and O versions.
53. **Morning reporters and the sector ETF**: LL28, EV67 (EV/LL; F126).
54. **Customer earnings to suppliers**: LL29, EV66 (EV/LL; F69).
55. **Rating change spills to peers**: LL33, EV130 (EV/LL; F146).
56. **Takeover re-rates rivals**: LL35, EV37 (EV/LL; F72).
57. **Biotech read-through to the same drug class**: LL36, EV155 (EV/LL; F73).
58. **Untagged firms found by an LLM**: LL116, EV26, [EV154] (EV/LL; F71).
59. **ETF against a synthetic basket**: LL65, FL51 (FL/LL; F57).
60. **Sector rotation persists**: LL67, EV149 (EV/LL; F54).
61. **ETF flow lands on constituents**: LL106, FL50 (FL/LL; F93).
62. **Overnight follow-on rebound**: FL64, EV31 (EV/FL; F134).
63. **Guidance changes, own name and peers**: LL34, EV39, [EV63] (EV/LL; F124).
64. **Price-triggered and story-triggered news continuation**: LL52, EV1 (EV/LL; F34, F101). Kept in different families: LL52 is triggered by a price shock, EV1 by a story timestamp.
65. **New activist stake, target and siblings**: EV99, LL40 (EV/LL; F136).
66. **Stock merger spread**: LL47, EV105 (EV/LL; F66).
67. **Credit ETFs and equities**: LL87, TS17, EV146 (EV/LL/TS; F151). Same pair, disagreeing on direction.
68. **Relative strength in a sell-off**: TS59, LL69 (LL/TS; F36).

## Opposite pairs

Pairs (or arms inside one thesis) that predict opposite signs on overlapping events. Each is kept in one family so it can be run as one experiment; the separating variable is named.

1. LL51 / EV6 / TS46 (fade a no-news residual shock) against LL52 (follow it with news in the window) (F34). Separating variable: news in the 30 minutes before T.
2. EV6 (fade no-news shocks with RVOL of 3 or more) against TS45 (follow no-news moves with volume over 8x and trades over 5x) (F34). Separating variable: volume intensity; the thresholds overlap, so this is a direct test.
3. EV6 (fade) against EV7 (follow no-news moves with an institutional footprint) (F34). Separating variable: exchange-signed flow, block share and retail on the other side.
4. LL53 (follow heavy-volume residuals) against its own light-volume arm (fade) (F34). Separating variable: relative volume since the open.
5. EV1 (follow a story move on volume) against EV17 (fade a story move on thin volume) (F101). Separating variable: RVOL in the reaction window (3 or more against under 1.2).
6. TS26 / LL58 (fade no-news gaps) against TS28 (follow gaps with an opening auction over 4x) (F2). Separating variable: opening-auction volume; LL58 fades only above 1.5x and TS26 only below 1.5x, so the members disagree.
7. FL29 / EV13 fade arm (no-news gap) against their follow arm (gap with news or heavy pre-market volume) (F2). Separating variable: news overnight and pre-market volume.
8. TS5 fade arm (small index gaps) against its follow arm (large gaps) (F3). Separating variable: gap size in volatility units.
9. LL59 / FL32 / TS90 (fade the day's winners overnight) against TS91 (buy a close at the high on volume) (F15). Separating variable: close location in the day's range and relative volume.
10. FL1 / TS2 (follow the day's move into the close) against FL3 / TS3 (fade it from the close to the next open) (F21). Separating variable: holding window; both can be right at once.
11. FL5 (short-gamma proxy, high VIX: follow 60-minute moves) against TS11 (VIX above its 80th percentile: fade 30-minute moves) (F22). Separating variable: none stated; this is a contradiction on the same days.
12. FL34 / TS18 / TS96 (morning after a rout: buy the bounce) against TS9 (violent falling morning: short the afternoon) (F25). Separating variable: whether forced selling comes from the prior days or from today's morning volatility.
13. LL63 / FL82 / TS47 (revert to VWAP) against TS48 (never revisits VWAP: follow) (F30). Separating variable: persistence on one side of VWAP and the day's RVOL.
14. TS49 (break of yesterday's high on volume: follow) against TS50 (weak poke that falls back: fade) (F32). Separating variable: volume on the breaking bucket and whether the level holds.
15. FL80 / FL81 stall arms against their break arms (F31, F32). Separating variable: volume at the touch.
16. TS43 smooth arm (follow) against TS43 jumpy arm (fade) (F28). Separating variable: information discreteness of the morning path.
17. LL83 lone-jump fade against LL83 co-jump follow (F27). Separating variable: whether industry peers jumped in the same minutes.
18. LL74 confirmed breakout (follow) against LL74 lone breakout (fade) (F24). Separating variable: share of the industry breaking the same side.
19. TS59 / LL69 (stocks that held up in a sell-off lead) against LL64 undershoot arm (illiquid names that moved less than beta catch up) (F36). Separating variable: liquidity tier and whether the small move is buying or stale prices.
20. LL14 / EV153 / LL81 (fade unrelated members dragged by a heavyweight) against LL15 (follow true peers) (F55). Separating variable: economic link strength to the heavyweight.
21. LL25 / LL23 / EV64 / LL21 (peers that under-reacted at the open: follow) against LL26 / EV79 (sympathy gaps: fade) (F67). Separating variable: actual peer gap over its expected gap, and link strength.
22. LL2 / EV152 shared-cause arm (peers follow) against their firm-specific arm (rivals gain or fade) (F68). Separating variable: the LLM's cause class.
23. LL1 (followers catch up) against LL84 (leader retraces: followers unwind) (F48). Separating variable: whether the leader's move holds.
24. EV77 / LL27-U (late reporter drifts toward peers' reactions) against EV65 / LL27-O (borrowed move reverses at its own release) (F127). Separating variable: how much of the peer signal the stock has already priced.
25. FL31 / TS37 (follow first-half-hour flow) against TS33 (fade an exhausted first-half-hour price move) (F79). Separating variable: flow against price, and whether volume is fading.
26. TS67 / FL15 (join a live metaorder) against TS69 (fade once it stops) (F81). Separating variable: whether the one-signed flow is still running.
27. TS68 / TS79 (price follows the passive side) against EV16 (after news, follow the aggressive flow) (F88). Separating variable: a news event at the start of the window.
28. FL18 / TS86 (retail-heavy winners sag into the close) against TS77 (heavy net retail buying: wholesalers buy into the close) (F90). Separating variable: retail share of volume against net retail dollar imbalance; the theses disagree on the last half hour.
29. TS38 case A (retail herding into a rise: short) against TS38 case B (retail buying a fall: long) (F89). Separating variable: the sign of the price move with retail buying.
30. TS72 high TRF share (fade the move) against TS72 low TRF share (follow) (F86). Separating variable: off-exchange share against its norm.
31. FL41 (buy additions after hours, sell at the open) against EV107 (short additions' opening gap to 11:00) (F158). Separating variable: entry time and the size of the opening gap.
32. EV122 / EV121 (follow rating changes) against EV132 (fade upgrades of popular names at the open) (F142). Separating variable: retail attention on the name and the size of the gap.
33. EV121 (follow an in-session change) against EV134 (fade the push from a late write-up) (F142). Separating variable: whether the stock already moved on the change.
34. EV124 standing-against arm (follow) against EV124 piling-on arm (fade) (F143). Separating variable: direction of the call relative to the prior 5-session move.
35. EV29 (follow FDA moves) against EV30 (sell approvals after a run-up) (F112). Separating variable: prior 20-session run-up and a shelf on file.
36. EV110 and the other purchase rules (follow) against EV119 (fade late-reported purchases after a rise) (F138). Separating variable: return since the transaction date.
37. EV55 hold arm (gap against the surprise holds: follow) against EV55 retrace arm (fade the gap) (F120). Separating variable: whether the first half hour held the gap.
38. EV86 (short charges at healthy firms) against EV86 (buy kitchen-sink charges at depressed firms) (F132). Separating variable: prior 6-month return.
39. EV23 (follow the LLM reading against the tape) against its mirror (follow the tape) (F105). Separating variable: agreement between the reading and the first 10 minutes.
40. EV49 low short interest (fade social-media spikes) against EV49 high short interest (follow) (F102). Separating variable: short interest over float.
41. LL87 / LL88 (HYG leads equities) against EV146 (equities and rates lead HYG) (F151). Separating variable: direction of information flow; both claim the same pair.
42. LL90 / LL93 (commodity leads equities) against LL95 (equities lead the commodity) (F149, F150). Separating variable: direction of information flow.
43. EV136 (fade the statement move at 14:30) against EV137 (follow the 13:59-15:30 move) (F154). Separating variable: window: the first reading against the post-press-conference move.
44. LL78 follow arm against LL78 fade arm (F40). Separating variable: cross-sectional dispersion and average correlation at noon.
45. LL107 (ETF-driven sectors: fade residuals) against its reverse arm on stock-driven days (F41). Separating variable: ETF dollar volume share against members.

## Shared conditioners

Variables that many families condition on. They were not used to merge families, but each is worth building once, with one definition.

- **No-news flag**: about 60 theses condition on 'no story, filing or analyst item since X'. One definition (which Benzinga channels count, lists and recaps or not, EDGAR forms, safety lag, window) should be built once and reused; the latest-version caveat on Benzinga tickers applies.
- **Time-of-day volume and volatility norms**: RVOL and sigma by clock window over 20-60 sessions appear in almost every bars-based family.
- **Residual model and peer group**: SPY beta, sector ETF beta, PCA factors, `tnic3` and other graphs. LL43 (F62) is the horse race that picks the group for every residual rule.
- **Regime variables**: dispersion and average correlation (LL78), ETF share of sector volume (LL107), stock-bond correlation (LL101), VIX and drawdown as a gamma proxy (FL5, FL79, TS11, FL94), recent intraday autocorrelation or variance ratio (TS23, TS66), trend-day score (TS24). These decide follow-versus-fade across many families.
- **Retail share and retail imbalance**: sub-penny retail fields condition attention, close and retail families (F4, F89, F90, F91, EV3, EV132).
- **Opening-auction volume**: used with opposite signs by F2, and by F24 and F1.
- **Point-in-time expected report date**: needed by F127, F128, EV70, the peer exclusions in F67, and the buyback blackout in F99. The calendar has no history of scheduled dates, so it must be built from past release dates or preview articles.
- **Link graphs**: `tnic3`, customer and supplier, competitor, co-mention, common ownership, R&D text and return-correlation graphs feed most lead-lag families; each with its own `known` lag.
- **ETF membership and weights**: no holdings data; members and weights are estimated from SIC, market cap and the S&P 500 membership estimate in F57, F55, F58, F126, F162, F93, F166.
- **Short interest**: from 2018 only; earlier years use the short-volume ratio as a proxy (F42, F43, FL17, EV30, EV49).
- **Attention load**: news counts, crowded earnings days, macro days and Fridays condition F48, F122, F104.
- **Macro release calendar**: F147, F148, F154, F155, F150, F151, EV140, EV142, EV149, EV158; the EIA petroleum report is not in it.

## Before implementation

- **Contradictions to settle empirically**: (1) FL5 follows index moves when VIX is high and SPY is in drawdown; TS11 fades them when VIX is high (F22). (2) The no-news gap fade has three incompatible auction-volume conditions: LL58 above 1.5x, TS26 below 1.5x, TS28 follows above 4x (F2). (3) EV6 fades no-news shocks at RVOL of 3 or more while TS45 follows them at 8x (F34). (4) EV16 follows aggressive flow that has not moved the price; TS68 follows the passive side against it (F88). (5) FL18 and TS86 short heavy retail buying into the close; TS77 buys it (F90). (6) LL87 says HYG leads equities, EV146 and TS17 say HYG lags (F151); LL95 tests the same question for oil and gold (F149). Each is cheap to resolve because both sides use the same inputs.
- **Data we do not have**: TS81 and FL83 need 1-minute signed flow; the build being made is 5-minute (FL84's seconds-0-1 volume is in it). The EIA petroleum calendar (LL91, EV144) is not in the macro table and must be built by rule. No option data: FL5, FL79 and TS11 proxy dealer gamma, FL76, FL77 and TS63 assume strikes from price, EV48 uses option-flow articles, and TS80 relies on an unconfirmed condition code for contingent trades. No ETF holdings, no Nasdaq-100 or S&P 400/600 change lists (FL48 predicts, FL95 and FL96 infer), no halt flags (pauses are inferred from missing minutes), no consensus history (EV55, EV56, EV71 use SEC first-reported surprises).
- **Quote builds**: F56, F94, F96 and EV159 need NBBO; TS64 and TS102 have bars-only fallbacks. A single targeted build (event windows plus tick-constrained names) would cover most of them.
- **Thin or short samples**: EV109 (Form 144) has one year (2023). EV43's TV channels end in 2018; EV49's social-media channel covers 2020-2023; EV50's exclusives start 2014; EV5 needs article bodies, dense from 2019; FL73 and TS73 start 2014; `merger_terms` (LL47, EV105) covers 2012-2021 and the old top 1,000. Red-flag filings (EV84, EV87, EV102, EV103), lockups (FL65) and gold miners (LL93) have few events in the universe.
- **Timing rules to watch**: Several theses use closing-auction fields on the day from 16:01 (FL13, TS89, FL99, FL91, EV60), which the data card allows; the implementation must not touch other whole-session fields before the next session. FL37 assumes a split's execution date is known the session before. List-based news theses (EV44, EV45, EV46) rely on tickers that may have been edited after publication.
- **Where one engine tests many theses**: F101, F34, F138, F130 and F67 each hold 6-9 theses that share a trigger and differ by conditioners; they are natural first builds. Many calendar and overnight families trade only in auctions and need no new data (F16, F17, F15, F155).
- **LLM cost**: Families that need an LLM read: F105, F71, F68, F73, F106, F107, F125, plus optional LLM classes in many event families. Scoring first stories only and caching per article keeps the count manageable.

## Families

Each family lists its members (role, lens, priority, horizon as written by the agent), the mechanism, what differs between members, data tags, execution type, the highest member priority and the main horizons.

## Auctions and overnight

### F1 · Opening gap that under-reflects the sector or cross-asset move

Members:
- LL8 (core, PA): opening gaps that under-reflect the sector's overnight move [30-90 min (H)]
- LL22 (variant, PB): pre-market discovery in liquid names, opening drift in the rest [30-60 min (H)]
- LL100 (variant, PA): the overnight macro move, finished after the open [30-90 min (H)]
- EV139 (duplicate, PB): stocks at the open after an 08:30 release [intraday (09:35 to 10:30 or close)]

Mechanism. Index, sector and cross-asset ETFs trade before the open and price the overnight news; most single stocks open through one thin auction print set by overnight orders. A no-news stock whose opening gap is smaller than its beta times the ETF (or TLT, USO, GLD, HYG) move has an expected gap it has not yet reached, and closes the shortfall in the first hour. The trade is long the shortfall, short the excess, 09:35 to 10:30.

What differs. The fair-gap model differs: LL8 uses the sector ETF gap, LL22 the pre-market moves of the industry's liquid names, LL100 and EV139 multi-factor betas to TLT, USO, GLD, HYG and SPY after 08:30 releases (EV139 is the same rule as LL100 restricted to headline release days). All four trade the residual gap at 09:35. Overlaps heavily with the no-news gap fade (F2): the same residual, conditioned here on a large ETF move rather than a large own gap.

Data: `bars`, `session_tick`, `news`, `edgar`, `daily`, `macro_cal`.  
Execution: `continuous`.  
Highest priority: PA.  
Main horizons: 30-90 min (H); 30-60 min (H); intraday (09:35 to 10:30 or close).

### F2 · Opening gap: fade it without news, follow it with news or heavy volume

Members:
- TS26 (core, PA): gaps without news fill [hours]
- LL58 (duplicate, PA): no-news opening prints out of line with the sector [30-90 min (H)]
- FL29 (variant, PB): thin-volume gaps fade, heavy-volume gaps go [09:35 to 10:30 (fade) or to close (go)]
- EV13 (duplicate, PA): overnight gaps with and without a reason [intraday (open to close)]
- TS32 (variant, PB): a gap that cannot hold keeps failing [hours]
- TS36 (variant, PB): after-hours moves hold, pre-market moves fade [hours]
- TS103 (variant, PC): Monday's gap is noisier [hours]
- TS28 (opposite, PB): a crowded opening auction marks real information [hours]

Mechanism. A gap without a public reason is overnight price pressure cleared in a thin auction; liquidity providers who absorb it are paid as it fills in the first hours. A gap with news, heavy pre-market volume or a heavy auction carries information the auction only partly absorbed and continues. One implementation computes the residual gap (to SPY or the sector), the news flag and pre-market and auction volume at 09:35 and runs both arms.

What differs. TS26 and LL58 are the same no-news residual-gap fade (LL58 to the sector, TS26 to SPY). FL29 and EV13 run both arms (fade no-news, follow news) and are near-identical to each other. TS32 waits for the gap to fail (price below the open and the early low); TS36 fades only the pre-market part of the overnight move; TS103 runs TS26 on Mondays only. TS28 is the opposite: follow the gap when the opening auction is over 4x normal. The separating variable is opening-auction volume, and the members disagree on it: LL58 fades only when auction volume is above 1.5x, TS26 only when it is below 1.5x, TS28 follows when it is above 4x.

Data: `bars`, `session_tick`, `news`, `edgar`, `daily`.  
Execution: `auction+cont`.  
Highest priority: PA.  
Main horizons: hours; 30-90 min (H); 09:35 to 10:30 (fade) or to close (go); intraday (open to close).

### F3 · Index ETF opening gap and pre-market move: fade small, follow large

Members:
- TS5 (core, PB): which opening gaps fill [hours]
- TS14 (variant, PB): how the pre-market move resolves [minutes]
- EV140 (variant, PC): the index's pre-market reaction and the first half hour [intraday (open to 10:30)]

Mechanism. SPY, QQQ and IWM trade from 04:00. Small overnight gaps and moves made in thin overnight trade are noise that fills after the open; large gaps, or moves made in the last pre-market hour on rising volume, carry news and extend. Release-day pre-market reactions (08:30 data) are partly undone when cash trading opens.

What differs. TS5 sizes the gap in volatility units (fade 0.3-1 sigma, follow above 2). TS14 splits the overnight move into before and after 08:30 and follows the later part. EV140 fades the 08:29-09:29 move on headline release days (MOO to 10:30) and adds a 15:30 follow leg that belongs to F20.

Data: `bars`, `macro_cal`.  
Execution: `auction+cont`.  
Highest priority: PB.  
Main horizons: hours; minutes; intraday (open to 10:30).

### F4 · Attention stocks open rich and fade

Members:
- FL26 (core, PA): attention stocks open too high and fade through the day [open to close (or to 11:00)]
- EV21 (duplicate, PA): yesterday's attention makes today's open too high [intraday (open to close)]
- TS29 (duplicate, PB): yesterday's attention inflates today's open [to close]
- FL27 (variant, PB): yesterday's retail buying predicts a rich open [open to midday or close]
- EV43 (variant, PC): television picks [days (next open to close, up to 5 sessions)]
- EV44 (variant, PA): names on the pre-market gainers list [intraday (open to 11:00 or close)]

Mechanism. Retail investors queue buy orders overnight for names that caught their eye the day before or that morning (extreme return, volume, news count, retail buying, a TV mention, a pre-market movers list). The orders execute at the open and lift the opening print above where institutions will pay; the price falls back through the day. Short at the open auction, cover at the close or late morning.

What differs. FL26, EV21 and TS29 are the same attention-score rule from three lenses (score components differ slightly: article count, abnormal volume, retail share). FL27 uses yesterday's retail order imbalance alone. EV43 uses TV-show mentions (2012-2018 channels only). EV44 uses names on Benzinga pre-market movers lists, signed by their pre-market return, and also buys listed losers. Exits vary: MOC (FL26, EV21, TS29, EV43) or 11:00 (FL27, EV44).

Data: `bars`, `session_tick`, `news`, `daily`.  
Execution: `auction`, `auction+cont`.  
Highest priority: PA.  
Main horizons: open to close (or to 11:00); intraday (open to close); to close; open to midday or close; days (next open to close, up to 5 sessions); intraday (open to 11:00 or close).

### F5 · Limit-on-open orders away from fair value

Members:
- FL28 (core, PB): resting limit-on-open orders away from the pre-market price [open to 10:00-10:30]
- TS27 (duplicate, PA): provide liquidity in the opening auction [hours]

Mechanism. The opening auction clears accumulated market orders with little price-sensitive interest. A limit-on-open buy below and sell above a fair opening price fills only when the auction clears at an extreme, which is when the imbalance needs a counterparty; the fill costs no spread and earns the first-hour reversion.

What differs. Near-identical. FL28 anchors on the last pre-market trade before 09:27 with an offset of about 40-60 bp; TS27 anchors on the previous close plus beta times SPY's indicative gap at +/-2 sigma. Both need the fill rule (auction price through the limit) and exit at 10:00-10:30.

Data: `bars`, `session_tick`, `news`, `edgar`.  
Execution: `passive_limit`, `auction+cont`.  
Highest priority: PA.  
Main horizons: open to 10:00-10:30; hours.

### F6 · Late NYSE opening print fades

Members:
- FL30 (core, PC): a late opening print signals an imbalance that overshoots [5-30 minutes after the print]
- TS34 (duplicate, PC): a late opening print signals a strained auction [minutes]

Mechanism. An NYSE stock that prints its opening auction minutes after 09:30 had an imbalance the DMM struggled to match. The opening price is set to attract the other side and tends to be an extreme that partly reverts over the next 30 minutes.

What differs. Same trigger (`open_auction_time` after 09:32, no news). FL30 nets the gap against the sector ETF move up to the print; TS34 also compares the auction price with trades on other venues before the print. Both enter the minute after the print and exit 30 minutes later.

Data: `session_tick`, `bars`, `news`, `daily`.  
Execution: `continuous`.  
Highest priority: PC.  
Main horizons: 5-30 minutes after the print; minutes.

### F7 · Sector ETFs mispriced before their stocks open

Members:
- FL97 (core, PB): sector ETFs are mispriced in the first minutes, before their stocks have opened [2-15 minutes]

Mechanism. ETFs open at 09:30:00 but their constituents open over the following seconds and minutes; until then market makers quote the ETF wide and early prints can sit away from fair value. The gap to beta times SPY closes by 09:45.

What differs. Single thesis.

Data: `bars`, `session_tick`.  
Execution: `continuous`.  
Highest priority: PB.  
Main horizons: 2-15 minutes.

### F8 · Special opening quotation on expiry Fridays

Members:
- FL33 (core, PB): the special opening on monthly and quarterly expiries distorts single-stock opens [open to 10:00]

Mechanism. Index options and futures settle on the third Friday's opening prices. Arbitrageurs unwind baskets at the open, pushing estimated S&P 500 members' opening prices together; the push reverts in the first half hour.

What differs. Single thesis. Uses the estimated S&P 500 membership.

Data: `bars`, `session_tick`, `index_cal`, `daily`.  
Execution: `continuous`.  
Highest priority: PB.  
Main horizons: open to 10:00.

### F9 · Price jump at closing-imbalance publication continues

Members:
- FL9 (core, PB): the price jump when closing imbalances are published continues to the close [5-10 minutes]

Mechanism. Exchanges publish closing-auction imbalances at fixed times (NYSE 15:45 then 15:50, Nasdaq 15:50 then 15:55). Without the feed, the first minute's price and volume reaction reveals the side, and the imbalance is absorbed over the remaining minutes.

What differs. Single thesis. Needs `listing_exchange` and the publication-time history by date.

Data: `bars`, `daily`.  
Execution: `continuous`.  
Highest priority: PB.  
Main horizons: 5-10 minutes.

### F10 · Fade the late-day move with a closing-auction order

Members:
- FL11 (core, PA): fade the 15:00-to-cut-off move with a closing-auction order [close to next open]
- FL10 (variant, PB): the last ten minutes' imbalance drift comes back overnight [15:59 to next open or 10:00]
- FL44 (variant, PB): the same on MSCI days, quarterly expiries and S&P quarterly rebalances [close to next open or close]

Mechanism. Sector-relative moves in the last hour before the auction cut-off, with no news, are mostly price pressure from guaranteed-close pre-hedging and rushed orders. A market-on-close order against them buys at the auction with no spread and sells at the next open.

What differs. FL11 uses the 15:00-to-cut-off move; FL10 uses the move between imbalance publication and 15:59 and enters in the last minute; FL44 runs FL11 and the LOC rule (F11) only on MSCI, quarterly-expiry and S&P quarterly-rebalance days. FL43 (Russell day) is in F160.

Data: `bars`, `news`, `edgar`, `session_tick`, `index_cal`.  
Execution: `auction`, `auction+cont`.  
Highest priority: PA.  
Main horizons: close to next open; 15:59 to next open or 10:00; close to next open or close.

### F11 · Limit-on-close orders away from the pre-cut-off price

Members:
- FL12 (core, PA): resting limit-on-close orders away from the market [close to next open]
- TS88 (duplicate, PA): provide liquidity in the closing auction [overnight]

Mechanism. Closing-auction imbalances are absorbed by whoever left price-sensitive orders. Resting LOC buys below and sells above the price just before the cut-off fill only when the auction dislocates, cost no spread, and earn the reversal by the next open.

What differs. Near-identical: FL12 at cut-off minus 2 minutes with k = 2 sigma of 30-minute volatility; TS88 at 15:40 with 2.5 sigma of the 15:40-to-close return. Both judge fills on `close_auction_price` and flag fills on days when SPY moved after the cut-off.

Data: `bars`, `session_tick`, `news`.  
Execution: `passive_limit`, `auction`.  
Highest priority: PA.  
Main horizons: close to next open; overnight.

### F12 · Closing print far from the late VWAP reverts

Members:
- FL13 (core, PB): fade the closing print's gap to late-day VWAP from the next open [next open to next close (or 1-3 days)]
- TS89 (duplicate, PA): the auction price against the last trades [overnight]

Mechanism. When the closing auction price sits far from the last minutes' VWAP on heavy auction volume, the auction absorbed a one-sided order; the dislocation reverts after hours, at the next open and in the next morning.

What differs. Same signal measured after the fact. FL13 compares with `vwap_last30`, enters MOO and exits MOC; TS89 compares with the 15:55-15:59 VWAP and enters after hours (16:05-16:15, L300) or at MOO, exiting at MOO or 10:30. Both depend on using `close_auction_price` from 16:01 on the day, which the data card allows.

Data: `session_tick`, `bars`.  
Execution: `auction+cont`.  
Highest priority: PA.  
Main horizons: next open to next close (or 1-3 days); overnight.

### F13 · Index bought at a weak close, sold at the next open

Members:
- FL20 (core, PB): dealers are paid overnight for inventory taken at a weak close [close to next open]
- TS4 (duplicate, PB): the night after a weak day [overnight]

Mechanism. The equity premium is earned mostly overnight, and more after intraday sell-offs: dealers who end the day long are paid to hold the inventory until buyers return at the open.

What differs. FL20 conditions on the 15:00-to-cut-off move (optionally the 15:00-15:30 flow); TS4 on the open-to-15:39 move. Both MOC in, MOO out, in SPY, QQQ, IWM and sector ETFs.

Data: `bars`, `session_tick`, `daily`.  
Execution: `auction`.  
Highest priority: PB.  
Main horizons: close to next open; overnight.

### F14 · Market move after the cut-off that the auction could not absorb

Members:
- FL99 (core, PC): closing auctions can't fully absorb a market move that comes after the cut-off [close to next open]

Mechanism. After the MOC cut-off no new market orders can enter, so when the index moves sharply in the last ten minutes, stocks with a large auction share close at prices that under-react; they catch up after hours and at the next open.

What differs. Single thesis. The main version uses after-hours limit orders at the closing price; a bars-only variant exists.

Data: `bars`, `session_tick`, `daily`.  
Execution: `passive_limit`.  
Highest priority: PC.  
Main horizons: close to next open.

### F15 · The day's residual traded at the close: reversal without news, continuation with it

Members:
- LL59 (core, PA): the day's residual, traded at the close [overnight to 1 session (O)]
- FL32 (duplicate, PB): the day's sector-relative losers are bought back overnight [close to next open]
- TS90 (duplicate, PA): the night repairs the day [overnight]
- EV8 (duplicate, PA): a 15:30 book: fade no-news movers, ride news movers [overnight (15:30 to next open or close)]
- TS91 (opposite, PB): a close at the high on volume [overnight]

Mechanism. The one-day industry-relative reversal, decided just before the cut-off and executed in the closing auction (no spread), held overnight or one day. Intraday selling pressure is absorbed by liquidity providers who are paid through the overnight return. Splitting by news turns the news half into continuation.

What differs. LL59 and EV8 both split by news (EV8 at 15:30 with exit next MOO); FL32 and TS90 are the no-news reversal alone (TS90 time-series per stock with a 2.5 sigma threshold). TS91 is the opposite on overlapping names: a stock closing at its high on a wide-range up day with heavy volume is bought MOC for a higher open. Separating variable: close location in the day's range and relative volume.

Data: `bars`, `news`, `edgar`, `analyst`, `earnings`, `daily`.  
Execution: `auction`.  
Highest priority: PA.  
Main horizons: overnight to 1 session (O); close to next open; overnight; overnight (15:30 to next open or close).

### F16 · Overnight and intraday return components persist by stock

Members:
- LL62 (core, PB): names that rise at night and fall by day [close-to-open and open-to-close (O)]
- FL23 (duplicate, PA): stocks that earn their returns overnight keep doing so [close to open]
- TS92 (duplicate, PA): stocks with a habit of rising overnight [overnight]
- FL24 (variant, PB): the mirror: past intraday winners keep winning from open to close [open to close]
- TS93 (duplicate, PB): stocks that rise during the day keep rising during the day [to close]

Mechanism. Different clienteles trade at the open and during the day, and their pressure persists for months: stocks whose recent returns came overnight keep earning overnight and giving it back by day, and the reverse. Each leg is traded only in auctions.

What differs. LL62 trades both legs on overnight-minus-intraday sums; FL23 and TS92 are the overnight leg (FL23 21 sessions cross-sectional, TS92 60 sessions per stock with a t-statistic); FL24 and TS93 are the intraday leg (MOO to MOC).

Data: `daily`, `session_tick`.  
Execution: `auction`.  
Highest priority: PA.  
Main horizons: close-to-open and open-to-close (O); close to open; overnight; open to close; to close.

### F17 · High beta earns at night and loses by day

Members:
- LL72 (core, PB): high beta earns at night, low beta by day [close-to-open and open-to-close (O)]
- FL25 (duplicate, PB): high beta is paid overnight and charged during the day [close to open, and open to close]
- TS94 (duplicate, PB): high-beta stocks earn their premium at night [overnight]

Mechanism. The security market line slopes up overnight and down intraday. A beta-sorted long-short that is long high beta from close to open and short from open to close earns both legs and trades only at auctions.

What differs. Three near-identical rules. LL72 adds an ETF expression (IWM, XBI, SMH against XLU, XLP); FL25 notes that the two books net to a flip at each auction.

Data: `daily`.  
Execution: `auction`.  
Highest priority: PB.  
Main horizons: close-to-open and open-to-close (O); close to open, and open to close; overnight.

### F18 · Thin after-hours moves without news revert by the open

Members:
- FL91 (core, PC): thin after-hours prints away from the close revert by the open [after hours to the next open]
- EV46 (variant, PC): names on the after-hours movers list [overnight (after-hours to next open or 10:30)]

Mechanism. After 16:00 a few hundred shares can move a stock's last price by a percent. Without news or filings, a price far from the close is a liquidity artefact that reverts by the next open.

What differs. FL91 rests after-hours limit orders 1% from the close (beta-adjusted), filled on later prints, exit MOO. EV46 fades at the next open the names advertised on after-hours movers lists with no event, using the 09:25 price, exit 10:30.

Data: `bars`, `news`, `edgar`, `session_tick`, `earnings`.  
Execution: `passive_limit`, `auction+cont`.  
Highest priority: PC.  
Main horizons: after hours to the next open; overnight (after-hours to next open or 10:30).

### F19 · Smart money index: first half hour against the last hour

Members:
- FL93 (core, PC): the "smart money" gap between the last hour and the first half hour [days]
- TS20 (duplicate, PC): first half hour against last hour [days]

Mechanism. The first half hour reflects overnight retail orders, the last hour institutions. A run of days with weak opens and strong closes signals accumulation and predicts the index over the next days; the reverse signals distribution.

What differs. Same 10-session sum of last-hour minus first-half-hour returns, held 5 sessions. FL93 adds a cross-sectional stock version.

Data: `bars`.  
Execution: `auction`.  
Highest priority: PC.  
Main horizons: days.

## Intraday continuation and reversal

### F20 · First half hour predicts the last half hour

Members:
- FL4 (core, PA): the first half hour predicts the last half hour [30 minutes]
- TS1 (duplicate, PA): the first half hour predicts the last [to close]
- LL68 (variant, PB): Gao et al. sector by sector [15:30 to close (M)]
- EV142 (variant, PC): first half hour predicts the last, more so on release days [intraday (15:30 to close)]
- LL60 (variant, PB): the first half hour predicts the last, relative to the industry [30 min (M)]
- TS41 (variant, PB): single-stock intraday momentum [to close]

Mechanism. The return from the previous close to 10:00 predicts the 15:30-16:00 return with the same sign: investors who rebalance once a day, late-informed traders, option hedgers and leveraged funds trade in the direction set at the open, near the close where liquidity is best. Enter at 15:30, exit in the closing auction.

What differs. FL4 and TS1 are the index and ETF rule (same signal, slightly different thresholds). LL68 runs it per sector ETF and expects it where hedging products are heavy. EV142 compares macro-release days with other days. LL60 is the cross-sectional stock version relative to the industry (with `ofi_tick_first30` as confirmation); TS41 the per-stock time-series version net of SPY.

Data: `bars`, `session_tick`, `macro_cal`.  
Execution: `auction+cont`.  
Highest priority: PA.  
Main horizons: 30 minutes; to close; 15:30 to close (M); intraday (15:30 to close); 30 min (M).

### F21 · Day-so-far move continues into the close (leveraged ETFs, hedging), then reverses overnight

Members:
- FL1 (core, PA): leveraged-ETF rebalancing pushes the index in the last half hour [15:30 (or 15:00) to the close]
- TS2 (duplicate, PA): the day so far predicts the last half hour [to close]
- FL2 (variant, PA): leveraged sector products push illiquid sector constituents [15:30 to close]
- TS85 (variant, PB): single-stock hedging pressure into the close [to close]
- FL6 (variant, PB): single stocks continue their day's sector-relative move into the close [15:30 to close]
- FL3 (opposite, PB): fade the rebalance push from the close to the next open [close to next open or 10:30]
- TS3 (duplicate, PB): fade the late push overnight [overnight]

Mechanism. Leveraged and inverse ETFs must trade in the direction of the day's move before the close in proportion to assets x L(L-1) x the day's return; short-gamma dealers and funds finishing orders do the same. On big-move days the last half hour extends the day's move. If the push is price pressure, it reverses from the close to the next open.

What differs. FL1 and TS2 are the index rule at 15:30. FL2 trades the sector constituents where index weight is large against liquidity; TS85 and FL6 are the single-stock versions (TS85 on the residual day move in L300; FL6 on the sector-relative open-to-15:30 move with volume above 1.5x). FL3 and TS3 are the opposite leg on the same days: MOC against the push, out at the next open. Separating variable: holding window (15:30-16:00 versus close to next open).

Data: `bars`, `daily`, `news`.  
Execution: `auction+cont`, `auction`.  
Highest priority: PA.  
Main horizons: 15:30 (or 15:00) to the close; to close; 15:30 to close; close to next open or 10:30; overnight.

### F22 · Trend or revert: choosing the intraday rule by regime

Members:
- FL5 (core, PB): hedging regime decides whether intraday moves trend or revert [30-60 minutes]
- FL79 (variant, PC): the index is sticky on expiry afternoons when dealers are long gamma [30 minutes, 12:00-15:30 on expiry days]
- TS23 (variant, PC): let yesterday say whether to follow or fade [hours]
- TS24 (variant, PB): predict the kind of day, then pick the rule [to close]
- TS66 (variant, PC): some stocks trend, some revert [hours]
- TS11 (opposite, PB): liquidity provision pays when VIX is high [hours]

Mechanism. Whether intraday moves trend or revert depends on who dominates: hedgers who chase (short gamma, positive autocorrelation) or liquidity providers with capital (long gamma, negative autocorrelation). The regime is persistent and can be estimated before the move, so one engine picks follow or fade for the next 30-60 minutes.

What differs. The regime estimator differs: FL5 uses VIX against its median and SPY's distance from its 20-day high; FL79 applies the long-gamma fade only on expiry afternoons; TS23 uses the last 5 sessions' 30-minute autocorrelation; TS24 scores trend-day conditions before 10:00 and picks TS6 or a VWAP fade; TS66 classifies single stocks by variance ratio and applies TS42 or TS46. TS11 is the opposite of FL5 on the same days: when VIX is above its 80th percentile it fades 30-minute moves, while FL5 calls high VIX with a drawdown short-gamma and follows them. No stated variable separates them; it is an empirical contradiction.

Data: `bars`, `daily`, `index_cal`, `macro_cal`.  
Execution: `continuous`.  
Highest priority: PB.  
Main horizons: 30-60 minutes; 30 minutes, 12:00-15:30 on expiry days; hours; to close.

### F23 · Index intraday trend beyond a noise band from the open

Members:
- TS6 (core, PA): follow abnormal moves from the open [to close]
- TS10 (variant, PB): a reclaimed morning sell-off trends up [to close]

Mechanism. When an ETF has moved further from its open than is normal for the time of day, a real imbalance (hedging, redemptions, a macro repricing) is at work and continues to the close; small moves are noise. A reclaimed morning sell-off is a special case: sellers are done and the recovery continues.

What differs. TS6 checks every 30 minutes against a 14-session band and trails a stop at the session VWAP. TS10 is a single pattern: low before 11:00 at least 1 sigma below the open, then above VWAP at 13:00.

Data: `bars`.  
Execution: `continuous`.  
Highest priority: PA.  
Main horizons: to close.

### F24 · Opening-range and range breakouts

Members:
- TS30 (core, PA): opening range breakout in stocks that are in play [to close]
- TS7 (variant, PB): the first minutes set the day's direction [to close]
- TS31 (variant, PB): breakouts after quiet days [to close]
- TS54 (variant, PB): a tight midday range resolves in the afternoon [to close]
- TS57 (variant, PC): heavy volume with no progress [minutes]
- FL36 (variant, PC): abnormal opening-auction volume without a gap marks an institutional programme [09:45 to close]
- LL74 (variant, PB): a breakout is real when the peers break too [60 min to close (C)]

Mechanism. The first minutes (or a quiet stretch) define a range; when it breaks on volume, the side with the larger imbalance has won and keeps control for hours, and stops beyond the edge accelerate the move. Abnormal volume marks names where a real imbalance exists.

What differs. TS30 trades stocks in play (opening 5-minute RVOL in the day's top 20) with stop entries; TS7 the ETFs on the first 5-minute direction; TS31 after an NR7 or inside day; TS54 a tight 11:30-14:00 range broken after 14:00; TS57 a churn zone (heavy volume, narrow range) broken within 30 minutes. FL36 follows the first 15 minutes after a 4x opening auction with no gap. LL74 requires at least 30% of the industry to break the same side and buys members that have not yet broken, with an opposite arm that fades lone breakouts without news (separating variable: industry confirmation).

Data: `bars`, `session_tick`, `news`, `daily`.  
Execution: `continuous`.  
Highest priority: PA.  
Main horizons: to close; minutes; 09:45 to close; 60 min to close (C).

### F25 · Morning after a rout: forced selling, then bounce or continuation

Members:
- FL34 (core, PB): forced selling peaks the morning after a multi-day slide [10:30 to close]
- TS18 (duplicate, PB): the morning after a rout [hours]
- TS96 (variant, PB): the forced-selling open and the bounce after it [hours]
- TS9 (opposite, PB): a violent, falling morning keeps falling [hours]

Mechanism. Margin calls and redemptions after a large fall are met the next morning: selling is forced and price-insensitive in the first 30-90 minutes, then stops, and the market or stock recovers in the afternoon.

What differs. FL34 and TS18 are the index rule (FL34 after a 4% three-day slide, long at 10:30; TS18 after a 1.5 sigma down day closing near its low, long at 10:00 if the selling continued); FL34 adds a retail-heavy stock basket. TS96 is the single-stock version after a high-volume collapse. TS9 is the opposite on overlapping days: a violent morning (realised volatility over 2.5x) with a negative return keeps falling through the afternoon as risk limits and volatility targeting sell. Separating variable: whether the forced selling was triggered by the prior days (bounce) or by today's morning volatility (continuation).

Data: `bars`, `daily`, `session_tick`.  
Execution: `continuous`.  
Highest priority: PB.  
Main horizons: 10:30 to close; hours.

### F26 · Midday moves on thin volume revert

Members:
- FL85 (core, PB): midday moves on thin volume come back [30-60 minutes]
- TS58 (duplicate, PC): thin midday moves in single stocks [hours]
- TS8 (variant, PC): midday moves on thin volume revert [hours]

Mechanism. Between about 11:30 and 13:30 volume and depth are at their low, so a modest order moves the price more than usual. Such moves without news or unusual volume are liquidity concessions that revert as volume returns.

What differs. FL85 checks every 15 minutes in single stocks with a resting limit entry; TS58 is the same in stocks at 13:30 with marketable entry; TS8 applies it to the ETFs.

Data: `bars`, `news`, `macro_cal`.  
Execution: `continuous`, `passive_limit`.  
Highest priority: PB.  
Main horizons: 30-60 minutes; hours.

### F27 · One-bar dislocations on thin trading revert

Members:
- TS44 (core, PA): moves made by few trades revert [minutes]
- TS12 (variant, PB): fade one-minute air pockets [minutes]
- TS64 (variant, PB): buy when the market for a stock has dried up [hours]
- LL83 (variant, PA): a jump shared by the sector is information, a lone jump is a liquidity hole [5-30 min (M)]

Mechanism. A move many times the normal size made by few trades and little volume is one impatient order walking through a thin book; no information arrived, the book refills and the price returns within minutes to an hour.

What differs. TS44 uses 5-minute stock buckets with low trade counts; TS12 1-minute moves in the 33 ETFs not explained by SPY; TS64 buys after a 60-minute fall when an Amihud-style illiquidity measure spikes (quoted spreads optional). LL83 fades lone 1-minute jumps and, as its opposite arm, buys industry members that did not move when several members co-jump (separating variable: whether peers jumped too).

Data: `bars`, `news`, `nbbo`.  
Execution: `continuous`, `passive_limit`.  
Highest priority: PA.  
Main horizons: minutes; hours; 5-30 min (M).

### F28 · Morning residual move continues in the afternoon when made on volume or smoothly

Members:
- TS42 (core, PB): does the morning predict the afternoon? [hours]
- TS43 (variant, PA): gradual moves continue, jumps revert [hours]

Mechanism. Large institutional orders take most of a day. A morning residual move made on above-normal volume or in many small steps reflects an order still in progress and extends from early afternoon to the close; a move made in one or two jumps draws attention and overshoots.

What differs. TS42 conditions on RVOL; TS43 on information discreteness and the efficiency ratio, and its jumpy arm fades (opposite sign inside the same rule). FL15 (F81) uses the same efficiency ratio plus signed flow and is close to TS43.

Data: `bars`, `news`.  
Execution: `continuous`.  
Highest priority: PA.  
Main horizons: hours.

### F29 · Range and climax exhaustion fades

Members:
- TS55 (core, PB): a stock that has used up its range [hours]
- TS56 (variant, PB): the day's biggest volume at a new extreme [hours]

Mechanism. A stock that has travelled well beyond its normal range by midday without news, or whose accelerating move ends in the day's largest volume bar at a new extreme, has exhausted the order that drove it; the afternoon retraces part.

What differs. TS55 uses the day range against ATR at 12:30 with fading volume; TS56 a single climax bar after 10:00.

Data: `bars`, `daily`, `news`.  
Execution: `continuous`.  
Highest priority: PB.  
Main horizons: hours.

### F30 · Distance from the session VWAP: revert, unless the stock never revisits it

Members:
- LL63 (core, PC): distance from VWAP, judged against peers [to close (C)]
- FL82 (duplicate, PC): distance from the day's VWAP shapes afternoon flow [14:00 to close]
- TS47 (duplicate, PB): stretched from the day's VWAP [hours]
- TS48 (opposite, PB): a stock that never revisits its VWAP [to close]

Mechanism. Execution algorithms benchmark to the day's VWAP. Far above it, VWAP sellers are ahead of their benchmark and accelerate while buyers wait, so without news the gap closes by the close. A stock that has stayed on one side of a rising VWAP all morning instead marks a persistent buyer.

What differs. LL63 measures the gap peer-relative at 14:30; FL82 sector-relative at 14:00 with normal volume; TS47 per stock in volume-weighted standard deviations between 11:00 and 14:30. TS48 is the opposite on overlapping names: no close below VWAP since 09:45 with RVOL above 1.2 means follow to the close. Separating variable: whether the price has stayed on one side of VWAP all morning, and the day's RVOL.

Data: `bars`, `news`.  
Execution: `continuous`.  
Highest priority: PB.  
Main horizons: to close (C); 14:00 to close; hours; to close.

### F31 · Round-number price levels: stall on first touch, run on a break

Members:
- FL80 (core, PC): whole-dollar and ten-dollar levels hold on first touch [15-60 minutes]
- TS52 (variant, PC): whole-dollar barriers [minutes]

Mechanism. Limit orders and investor anchors cluster at round prices. A first approach without news meets resting supply or demand and stalls; once consumed on volume, stops beyond the level extend the move for minutes.

What differs. FL80 trades the stall with a limit at the level and the break as an arm; TS52 trades the break of $5/$10 multiples with a reversal variant. Both arms sit in each thesis; volume at the touch separates them.

Data: `bars`, `news`.  
Execution: `continuous`, `passive_limit`.  
Highest priority: PC.  
Main horizons: 15-60 minutes; minutes.

### F32 · Prior-day, pre-market and 52-week extremes: stall or break

Members:
- FL81 (core, PC): yesterday's high and low and the 52-week high as stop and limit clusters [15-60 minutes (stall) or to the close (break)]
- TS49 (variant, PB): breaking yesterday's range [hours]
- TS51 (variant, PB): the first touch of a 52-week high [days]
- TS35 (variant, PC): the pre-market high and low as triggers [hours]
- TS53 (variant, PB): a brief break of the day's low that is bought back [hours]
- TS50 (opposite, PB): a break that does not hold is a trap [hours]

Mechanism. Traders anchor on yesterday's high and low, the 52-week high, the pre-market range and the session low. Profit-taking limits sit just inside, stops and breakout orders just beyond: a first touch without news stalls, a break on volume triggers the stops and runs.

What differs. FL81 has both arms on the 52-week high and yesterday's range. TS49 follows breaks of yesterday's range; TS51 follows a 52-week-high break for 5 sessions; TS35 uses the pre-market high and low; TS53 buys a brief flush below a long-standing session low that is reclaimed. TS50 is the opposite of TS49 on overlapping touches: a poke above yesterday's high on weak volume that falls back inside within 15 minutes is shorted. Separating variable: volume on the breaking bucket and whether the level holds.

Data: `bars`, `daily`, `news`.  
Execution: `continuous`.  
Highest priority: PB.  
Main horizons: 15-60 minutes (stall) or to the close (break); hours; days.

### F33 · Reference levels from past days (gap zones, anchored VWAP)

Members:
- TS104 (core, PC): old unfilled gaps pull the price [hours]
- TS105 (variant, PC): the average cost since the event [days]

Mechanism. Levels left by earlier trading shape order books: an unfilled gap zone has few resting orders, so price passes through it quickly; the VWAP since an earnings event is holders' average cost and is defended on the first return.

What differs. TS104 trades through gap zones to the far edge; TS105 buys the first touch of the VWAP anchored at the last earnings release.

Data: `bars`, `daily`, `earnings`.  
Execution: `continuous`, `passive_limit`.  
Highest priority: PC.  
Main horizons: hours; days.

### F34 · Intraday residual shock: fade it without news, follow it with news, volume or an informed footprint

Members:
- LL51 (core, PA): fade a no-news move away from the group [30 min to close (C)]
- TS46 (duplicate, PA): stock-specific moves without news revert [hours]
- EV6 (duplicate, PA): a large move with no information behind it [intraday (30 min to close)]
- LL52 (opposite, PA): follow a residual move that has a reason [30 min to next close (O)]
- LL53 (variant, PB): volume tells whether a residual move is information [60 min to close (C)]
- EV7 (opposite, PB): a no-news move with an institutional footprint [overnight (to the close and next open)]
- TS45 (opposite, PA): a sudden crowd of trades is information [hours]

Mechanism. A stock that departs sharply from its market and sector within the hour, with no story, filing or analyst item, has most likely been pushed by one large order, and liquidity providers are paid by the reversion. The same move with fresh news, a volume burst or an institutional footprint is information and continues. One engine detects residual shocks every 5 minutes and splits them.

What differs. LL51, TS46 and EV6 are the no-news fade (EV6 waits 5 minutes for a late story and also checks linked peers). LL52 follows the same shock when an article or 8-K is in the window. LL53 sorts with volume instead of news (no feed needed). EV7 follows no-news moves built by exchange-signed flow and blocks with retail on the other side. TS45 follows no-news moves with volume over 8x and trades over 5x. The separating variables are news, volume intensity and flow; note that EV6 fades no-news shocks with RVOL of 3 or more, while TS45 follows them at 8x, so the volume threshold is the experiment.

Data: `bars`, `news`, `edgar`, `analyst`, `bucket_tick`.  
Execution: `continuous`, `passive_limit`.  
Highest priority: PA.  
Main horizons: 30 min to close (C); hours; intraday (30 min to close); 30 min to next close (O); 60 min to close (C); overnight (to the close and next open).

### F35 · Continuous residual mean reversion (s-score, PCA)

Members:
- LL54 (core, PB): Avellaneda-Lee at 5 minutes [hours to 2 sessions (H)]
- LL55 (variant, PB): statistical factors from 5-minute returns [60 min to close (C)]

Mechanism. A stock's cumulative residual against its sector ETF or statistical factors behaves like a mean-reverting process with a half-life of hours. Trading the standardised deviation harvests the reversion systematically, not only after large shocks.

What differs. LL54 is Avellaneda-Lee at 5 minutes against the sector ETF (OU fit, refit every 30 minutes); LL55 uses residuals to 15 PCA factors from 10 sessions of 5-minute returns, rebalanced three times a day.

Data: `bars`, `news`.  
Execution: `continuous`.  
Highest priority: PB.  
Main horizons: hours to 2 sessions (H); 60 min to close (C).

### F36 · Relative strength in a market sell-off against beta catch-up

Members:
- TS59 (core, PB): stocks that shrug off a market dip [hours]
- LL69 (variant, PB): who holds up when everything falls [1-3 sessions (D)]
- LL79 (variant, PB): sold with the market, not because of anything [to close and next session (O)]
- LL64 (opposite, PB): who over- and under-shot their beta in a fast market move [30-90 min (H)]

Mechanism. In a fast index fall, stocks that fall much less than beta implies, or that held up on volume, have buyers waiting and lead once the market stabilises; stocks sold only through index and basket trades recover their prior relative strength first.

What differs. TS59 trades after a 30-minute SPY fall, entering when it pauses; LL69 at 15:44 on down days (MOC, 2 sessions), with a mirror on up days; LL79 conditions on a correlation spike and buys pre-shock winners that gave back strength. LL64 is the opposite for illiquid names: after a fast index move, ranks 600-2,000 that moved least relative to beta catch up to it (and liquid overshooters retrace). Separating variable: liquidity tier (and whether the small move reflects buyers or stale prices).

Data: `bars`, `news`, `session_tick`, `daily`.  
Execution: `continuous`, `auction`.  
Highest priority: PB.  
Main horizons: hours; 1-3 sessions (D); to close and next session (O); 30-90 min (H).

### F37 · Promotional gaps and vertical runners in small names deflate

Members:
- TS39 (core, PB): large promotional gaps in small names deflate [to close]
- TS40 (variant, PC): the day after a vertical day [hours]

Mechanism. Small stocks that gap 10% or more on a non-earnings press release, or rose 20% on huge volume yesterday, attract retail momentum buyers while insiders and at-the-market sellers supply them; the open or the next morning push is the high.

What differs. TS39 shorts the open on the gap day (shelf on file helps); TS40 shorts day two after the first close below VWAP.

Data: `bars`, `news`, `edgar`, `earnings`, `daily`.  
Execution: `auction`, `continuous`.  
Highest priority: PB.  
Main horizons: to close; hours.

### F38 · Short-term (5-day) reversal timed with intraday information

Members:
- TS95 (core, PB): when does daily reversal pay: at night or by day? [overnight]
- TS97 (variant, PB): buy the oversold stock only once it turns [days]

Mechanism. The 5-day reversal is compensation for liquidity provision. Knowing whether it pays overnight or intraday halves the holding risk; waiting for an intraday sign that buyers have returned avoids losers that keep falling on news.

What differs. TS95 splits the leg into close-to-open and open-to-close; TS97 enters the bottom 5% only when price reclaims VWAP and yesterday's close after 10:30.

Data: `daily`, `bars`, `earnings`.  
Execution: `auction`, `continuous`.  
Highest priority: PB.  
Main horizons: overnight; days.

### F39 · Recent positive jumps are overdone

Members:
- TS99 (core, PB): yesterday's jumps are overdone [days]

Mechanism. Returns that arrive as intraday jumps draw attention and overshoot. Stocks whose recent variance came from positive 5-minute jumps underperform over the next days.

What differs. Single thesis.

Data: `bars`.  
Execution: `auction`.  
Highest priority: PB.  
Main horizons: days.

### F40 · Dispersion regime decides whether morning residuals continue or revert

Members:
- LL78 (core, PA): stock-picker days follow, macro days fade [to close (C)]

Mechanism. On high-dispersion, low-correlation days residual moves are information and continue; on macro days they are noise around the common factor and revert. One noon measurement selects the afternoon rule.

What differs. Single thesis, with opposite arms inside it (follow versus fade) separated by dispersion and average correlation. A shared conditioner for the other residual families.

Data: `bars`.  
Execution: `continuous`.  
Highest priority: PA.  
Main horizons: to close (C).

### F41 · ETF-driven days: intra-sector residuals revert

Members:
- LL107 (core, PA): when the basket is doing the trading [to close / next close (O)]

Mechanism. When a sector ETF's volume is high relative to its members', members move as a basket through arbitrage and their relative moves are mechanical, so residuals revert; on stock-driven days they are information.

What differs. Single thesis, with an opposite arm at half size on low ETF share. A shared conditioner for the residual families.

Data: `bars`, `news`.  
Execution: `continuous`.  
Highest priority: PA.  
Main horizons: to close / next close (O).

### F42 · Short squeezes: continuation into the close, contagion, then reversal

Members:
- FL71 (core, PB): forced covering continues into the close and peaks the next morning [trigger to close; next day's first half hour fade]
- TS62 (duplicate, PB): a short squeeze feeds on itself during the day [to close]
- LL50 (variant, PB): a squeeze in one heavily shorted name spreads to the others [30 min to close, then 1-3 sessions of reversal (C)]

Mechanism. In a heavily shorted stock, a sharp rise on volume forces covering through risk limits and margin calls; covering continues into the close and tops out the next morning or over the next sessions. Short sellers running books of crowded shorts also cover other names in the sector.

What differs. FL71 and TS62 trade the squeezed name to the close plus a reversal leg (FL71 next morning, TS62 over 3 sessions). LL50 buys other high-short-interest names in the sector that have not moved, then shorts those that ran. Short interest exists from 2018; earlier years use the short-volume ratio as a weak proxy.

Data: `bars`, `daily`, `news`.  
Execution: `continuous`, `auction`.  
Highest priority: PB.  
Main horizons: trigger to close; next day's first half hour fade; to close; 30 min to close, then 1-3 sessions of reversal (C).

### F43 · Short sellers cover before the close and before the weekend

Members:
- FL19 (core, PC): beaten-down, heavily shorted names bounce late as day shorts cover [15:15 to close]
- TS87 (variant, PB): short sellers reduce before the night [to close]
- FL35 (variant, PC): short sellers cover late on Friday and re-short on Monday [Friday 14:00 to close; Monday open to 12:00]

Mechanism. Short positions cost more overnight and over weekends, and intraday shorts who pressed a falling stock buy back before the close (and under Rule 201 new shorts cannot hit bids). Heavily shorted names get net buying late in the session and late on Fridays, and are re-shorted on Monday morning.

What differs. FL19 needs a stock down over 6% at 15:15 with a high short-volume ratio; TS87 any top-decile short-interest name down on the day at 15:30; FL35 is the calendar version (long heavily shorted names Friday 14:00 to close, short Monday morning).

Data: `daily`, `bars`.  
Execution: `continuous`.  
Highest priority: PB.  
Main horizons: 15:15 to close; to close; Friday 14:00 to close; Monday open to 12:00.

### F44 · Rule 201 short-sale restriction: bounce at the trigger and the day after

Members:
- FL66 (core, PB): the run to the short-sale trigger, and the relief after it [minutes to the close]
- TS60 (duplicate, PA): the short-sale price test switches on [to close]
- EV27 (variant, PC): short-sale restriction triggered by bad news [overnight (trigger to next close; then day 3)]
- FL67 (variant, PB): the restricted day, and what happens when shorts may return [close of the trigger day to close of day +1; then close of +1 to 11:00 on +2]

Mechanism. At a 10% fall from the previous close, Rule 201 bans shorting at the bid until the next day's close. Aggressive shorting stops when the stock is most oversold, so it bounces; on the restricted next day it drifts up, and delayed shorting arrives when the rule lifts.

What differs. FL66 and TS60 buy minutes after the trigger (FL66 adds a magnet leg near -8.5%); EV27 only on news-driven triggers and holds to the next close; FL67 trades the restricted day (MOC to MOC) and the lift (short MOC day +1 to 11:00 day +2). The trigger is derived from minute lows and adjusted previous closes.

Data: `bars`, `daily`, `news`, `earnings`.  
Execution: `continuous`, `auction`.  
Highest priority: PA.  
Main horizons: minutes to the close; to close; overnight (trigger to next close; then day 3); close of the trigger day to close of day +1; then close of +1 to 11:00 on +2.

### F45 · Trading pauses and halts: reopening overshoot

Members:
- FL68 (core, PC): volatility pauses reopen at stretched prices [5-30 minutes after the reopen]
- TS61 (duplicate, PC): after a trading pause [minutes]
- EV28 (duplicate, PC): reopening after a news halt [minutes (5-30 min after reopening)]
- LL115 (variant, PC): peers price a paused stock [5-30 min after reopening (M)]

Mechanism. A LULD pause or news halt reopens through a thin auction that often overshoots; without news the price retraces in the next 10-30 minutes, with news it continues. Peers and the sector ETF keep trading during the pause and give a fair reopening level.

What differs. FL68, TS61 and EV28 infer pauses from 5 or more missing minutes after a large move in a normally continuous name (no halt flags exist) and fade without news, follow with news (EV28 fades news halts too). LL115 uses peers' and the ETF's move during the gap as the fair value.

Data: `bars`, `news`, `edgar`.  
Execution: `continuous`, `passive_limit`.  
Highest priority: PC.  
Main horizons: 5-30 minutes after the reopen; minutes; minutes (5-30 min after reopening); 5-30 min after reopening (M).

### F46 · Near a LULD band: pinned or pulled back

Members:
- FL69 (core, PC): prices near the band are pinned or pulled [1-10 minutes]

Mechanism. Near a limit-up/limit-down band liquidity providers pull back; a fast move that has covered most of the band either runs to it or snaps back. Band widths change at 09:45 and 15:35.

What differs. Single thesis. The band is approximated from a 5-minute reference price and rank-based tiers.

Data: `bars`, `daily`, `news`.  
Execution: `continuous`.  
Highest priority: PC.  
Main horizons: 1-10 minutes.

### F47 · Crossing below five dollars forces some holders out

Members:
- FL98 (core, PC): crossing below five dollars forces some holders out [trigger to the close; 1-3 sessions]

Mechanism. Below $5 a stock loses margin eligibility and mandate fit; a first cross brings forced selling for a day or two and then a relief bounce.

What differs. Single thesis, with placebos at $6 and $4.

Data: `bars`.  
Execution: `continuous`, `auction`.  
Highest priority: PC.  
Main horizons: trigger to the close; 1-3 sessions.

## Lead-lag and relative value

### F48 · Industry leader's intraday shock: followers catch up

Members:
- LL1 (core, PA): small names follow a sector leader's sharp move [15-90 min (H)]
- LL6 (variant, PB): the lag is longest where attention is lowest today [30 min to close (C)]
- LL44 (variant, PB): today's cluster and today's leader [15-60 min (H)]
- LL20 (variant, PA): leader shocks near the close finish overnight [close to next open (O)]
- LL84 (opposite, PB): when the leader's move fails, followers give back more [15-60 min (H)]

Mechanism. When one of an industry's largest firms makes a sharp idiosyncratic move, part of it is industry news. The leader reprices in seconds; smaller, less watched members reprice over minutes to an hour. Trade the followers that have moved less than their beta to the leader implies, hedged with the sector ETF.

What differs. LL1 is the base rule (5 largest caps per SIC2, 15-minute residual z of 4). LL6 trades only the low-attention tercile of followers (trade count, news count, earnings-day crowding). LL44 replaces SIC with clusters from recent 5-minute correlations and picks today's leader by volume and news. LL20 handles shocks after 15:15 with MOC entry and MOO exit. LL84 is the opposite second stage: when the leader retraces 60% of its shock within 90 minutes, fade followers that still hold their move. Separating variable: whether the leader's move holds.

Data: `bars`, `news`, `earnings`, `daily`.  
Execution: `continuous`, `auction`.  
Highest priority: PA.  
Main horizons: 15-90 min (H); 30 min to close (C); 15-60 min (H); close to next open (O).

### F49 · Sector ETF jump: slow members follow

Members:
- LL13 (core, PA): a sector ETF jumps, slow members follow [5-45 min (H)]
- LL17 (variant, PB): small-cap members lag their own ETF [15-60 min (H)]
- LL113 (variant, PB): sector moves in the last half hour, small members next morning [close to next open (O)]

Mechanism. Sector views are increasingly expressed through the ETF first. An ETF jump on volume is passed to members by arbitrage, heaviest and most liquid first; small or lightly weighted members follow last.

What differs. LL13 uses the 22 sector and industry ETFs with ranks 300-2,000 as followers; LL17 the least liquid members of IWM, KRE and XBI; LL113 late ETF moves (15:15-15:44) with members bought MOC and sold MOO.

Data: `bars`, `daily`.  
Execution: `continuous`, `auction`.  
Highest priority: PA.  
Main horizons: 5-45 min (H); 15-60 min (H); close to next open (O).

### F50 · Large-cap tier leads the small-cap tier within an industry

Members:
- LL3 (core, PB): large-cap industry return predicts the small-cap tier [30 min (M)]
- LL5 (variant, PB): high-turnover names lead low-turnover names of the same size [30-60 min (H)]
- LL117 (variant, PC): trade followers only with the leader's intraday trend [to close (C)]
- LL114 (variant, PA): the big-to-small daily lag, split into night and day [overnight, and next open to close (O)]

Mechanism. Small, low-turnover names incorporate common industry information more slowly. At fixed times, the recent return of an industry's large-cap (or high-turnover) tier predicts its small tier's next return; the documented daily version of the lag must accrue either overnight or during the next day.

What differs. LL3 uses 30-minute tier returns every half hour; LL5 sorts by turnover within size buckets every 90 minutes; LL117 uses the leaders' VWAP trend state at 13:00; LL114 trades the daily version at 15:44 and splits it into a night leg and a next-day leg.

Data: `bars`, `daily`.  
Execution: `continuous`, `auction`.  
Highest priority: PA.  
Main horizons: 30 min (M); 30-60 min (H); to close (C); overnight, and next open to close (O).

### F51 · Estimated lead-lag coefficients at 5 minutes (lag betas, asymmetry graph)

Members:
- LL10 (core, PB): a slow-moving graph of who leads whom at 5 minutes [15-60 min (H)]
- LL4 (variant, PA): trade only the names that are measurably slow [30-60 min (H)]
- LL11 (variant, PC): global leaders versus global followers [30 min (M)]

Mechanism. Some stocks are persistently slow and some pairs have stable leader-follower structure. Estimate lag coefficients from trailing 5-minute returns and trade followers on their leaders' last moves.

What differs. LL10 builds a pairwise asymmetry graph restricted to economically linked pairs; LL4 estimates each stock's delay against its sector ETF and trades only the slowest tercile; LL11 aggregates leadingness into a leader basket that times a follower basket against SPY.

Data: `bars`, `daily`.  
Execution: `continuous`.  
Highest priority: PA.  
Main horizons: 15-60 min (H); 30-60 min (H); 30 min (M).

### F52 · Rolling LASSO of 1-minute returns finds today's leaders

Members:
- LL9 (core, PC): a rolling sparse regression finds today's leaders [1-5 min (M)]

Mechanism. Which stocks lead changes hour by hour. A LASSO of each target's 1-minute return on every other stock's lagged returns over the last 30 minutes picks short-lived predictors without naming them.

What differs. Single thesis. Needs bar VWAP to handle bid-ask bounce (available for ranks 1-1,000 in 2012-2021).

Data: `bars`.  
Execution: `continuous`, `passive_limit`.  
Highest priority: PC.  
Main horizons: 1-5 min (M).

### F53 · ETFs predicting one another (index ETFs, sparse VAR)

Members:
- LL102 (core, PB): all 33 ETFs predicting one another [5-30 min (M)]
- LL16 (variant, PB): SPY, QQQ, IWM, DIA and MDY against each other [5-30 min (M)]

Mechanism. Common shocks reach SPY and QQQ first; IWM, MDY and the less liquid ETFs complete the move over minutes. A sparse VAR on the 33 ETFs' 5-minute returns estimates who leads whom and trades forecasts that exceed costs.

What differs. LL102 is the full 33-ETF model by time of day; LL16 is the specific SPY/QQQ to IWM/MDY gap rule.

Data: `bars`.  
Execution: `continuous`.  
Highest priority: PB.  
Main horizons: 5-30 min (M).

### F54 · Morning industry move persists to the close, owned through laggard members

Members:
- LL67 (core, PA): sector rotation persists through the day [to close (C)]
- LL12 (variant, PA): the morning's winning industries, bought through their laggards [noon to close (C)]
- LL75 (variant, PC): the day's strongest sector and its stragglers at 15:30 [30 min (M)]
- LL109 (variant, PB): the industry is busy, this stock is not yet [to close (C)]
- EV149 (variant, PC): which sectors the data favoured [intraday (10:30 to close, next close)]

Mechanism. Rotation between sectors is executed by allocators over hours, so an industry's residual to SPY by late morning tends to continue to the close; members that lagged their industry are bought as substitutes.

What differs. LL67 trades sector ETFs at 11:30; LL12 the laggard half of the top and bottom industries at noon; LL75 laggard members of the day's extreme sectors at 15:30 (citing leveraged sector products); LL109 quiet members of industries with abnormal volume at 11:30; EV149 the ETF ranking at 10:30 on release days with a large TLT move.

Data: `bars`, `news`, `macro_cal`.  
Execution: `continuous`.  
Highest priority: PA.  
Main horizons: to close (C); noon to close (C); 30 min (M); intraday (10:30 to close, next close).

### F55 · A heavyweight's own news: unrelated members dragged (fade), true peers lag (follow)

Members:
- LL14 (core, PA): unrelated members dragged by a heavyweight's own news [hours to next close (O)]
- EV153 (duplicate, PC): a large member's event and the ETF's other members [intraday (T+15 to close)]
- LL81 (variant, PB): from a few heavy members to the index, then to everyone else [30 min to close (C)]
- LL15 (opposite, PB): the same event, for real peers [to close (C)]

Mechanism. When a top holding of a sector ETF or the index moves on its own news, ETF arbitrage and basket hedging push every member the same way. For unrelated members the push is non-fundamental and reverses; for true economic peers the first reaction is too uniform and the excess move arrives later.

What differs. LL14 and EV153 fade low-link members of the heavyweight's sector (LL14 held to the next close, EV153 to the close). LL81 is the index version (the 10 largest names move SPY; fade the high-beta non-peer basket). LL15 is the opposite on the same events: buy the heavyweight's 10 closest `tnic3` peers if they have not moved. Separating variable: economic link strength to the heavyweight.

Data: `bars`, `news`, `earnings`, `daily`.  
Execution: `continuous`, `auction+cont`.  
Highest priority: PA.  
Main horizons: hours to next close (O); intraday (T+15 to close); 30 min to close (C); to close (C).

### F56 · Stale prices and quotes after a fast leader or index move

Members:
- LL7 (core, PB): names that have not traded through an index shock [1-10 min (M)]
- LL110 (variant, PB): the follower's quote, not its last trade [10 seconds to 5 min (M)]

Mechanism. After a fast index or leader move, a follower that has not traded still shows its old price. The return is capturable only if its quote is stale too, which measuring NBBO quotes around triggers would reveal; this also maps where the other lead-lag theses are tradable.

What differs. LL7 uses minutes without bars plus a limit order (needs quotes for a sample of triggers); LL110 builds 1-second NBBO around the 2,000 largest LL1/LL13/LL90 triggers and lifts stale asks.

Data: `nbbo`, `bars`.  
Execution: `continuous`, `passive_limit`.  
Highest priority: PB.  
Main horizons: 1-10 min (M); 10 seconds to 5 min (M).

### F57 · ETF against a synthetic basket of its members

Members:
- LL65 (core, PB): a sector ETF against a synthetic basket of its members [5-30 min (M)]
- FL51 (duplicate, PC): an ETF away from its own basket is pulled back by the close [30 minutes to close]

Mechanism. ETF and basket are tied by arbitrage, but intraday either side can lead. The deviation between the ETF and a basket of estimated members predicts which side moves next.

What differs. LL65 trades the ETF toward the basket when the basket moved (heavy members with news) and members toward the ETF when the ETF moved; FL51 fades the residual at 14:30 to the close. No holdings data: members and weights are estimated.

Data: `bars`, `daily`.  
Execution: `continuous`.  
Highest priority: PB.  
Main horizons: 5-30 min (M); 30 minutes to close.

### F58 · Breadth against the cap-weighted index or sector ETF

Members:
- LL80 (core, PB): the index says up, most stocks say down [60 min to close (C)]
- TS21 (duplicate, PB): the index against its own members [hours]
- LL82 (variant, PC): cap-weighted sector up, most members down [to close (C)]

Mechanism. SPY or a sector ETF can be carried by a few heavyweights while most members disagree. Breadth is information about the common factor that the cap-weighted price has not yet shown.

What differs. LL80 trades SPY (or IWM/SPY) on breadth minus its expected value; TS21 shorts SPY at a new session high when the share of stocks above VWAP is falling; LL82 trades a sector's equal-weighted small members toward the ETF when the heavyweights have no news.

Data: `bars`, `news`.  
Execution: `continuous`.  
Highest priority: PB.  
Main horizons: 60 min to close (C); hours; to close (C).

### F59 · Near-duplicate ETF pairs

Members:
- LL66 (core, PB): near-duplicate ETFs against each other [15 min to close (C)]

Mechanism. Overlapping ETFs (KBE/KRE/XLF, XBI/IBB, XOP/XLE/OIH, SMH/XLK, ITB/XHB, HYG/LQD) receive flows one at a time; arbitrage closes the spread.

What differs. Single thesis.

Data: `bars`.  
Execution: `continuous`.  
Highest priority: PB.  
Main horizons: 15 min to close (C).

### F60 · Style factors trend within the day

Members:
- LL70 (core, PB): style factors trend within the day [midday to close (C)]

Mechanism. Style rotations are executed as baskets over hours; a factor's return by midday predicts its return to the close.

What differs. Single thesis.

Data: `bars`, `daily`.  
Execution: `continuous`.  
Highest priority: PB.  
Main horizons: midday to close (C).

### F61 · Detecting a quant deleveraging day by 11:00

Members:
- LL71 (core, PC): detect a deleveraging by 11:00 [same day, then 2-5 sessions (D)]

Mechanism. When quantitative long-short books are cut, standard factors lose together in the morning with high cross-factor correlation; selling continues through the day and the next, then reverses.

What differs. Single thesis with two legs: with the unwind first, against it after the first positive day.

Data: `bars`, `daily`.  
Execution: `continuous`, `auction`.  
Highest priority: PC.  
Main horizons: same day, then 2-5 sessions (D).

### F62 · Residuals against alternative peer definitions

Members:
- LL43 (core, PA): which group definition makes the best residual [60 min to close (C)]
- LL38 (variant, PC): peers defined by who covers them [to next close (O)]
- LL41 (variant, PB): multi-industry firms update last [to next close (O)]
- LL76 (variant, PC): statistical twins outside the industry [overnight to 2 sessions (O)]

Mechanism. Every relative-value rule needs a group. Residuals to the group that best captures common information revert most cleanly; groups that industry codes miss (shared analyst coverage, multi-industry mixes, statistical twins in other industries) leave residuals that other rules cannot see.

What differs. LL43 is a horse race of seven group definitions with the same no-news fade at 11:00 and 14:00. LL38 (shared broker coverage graph from Benzinga items), LL41 (pseudo-conglomerate weights) and LL76 (fundamental twins outside the industry) each trade one definition at 15:44 into the close.

Data: `bars`, `daily`, `analyst`, `news`.  
Execution: `auction`, `auction+cont`.  
Highest priority: PA.  
Main horizons: 60 min to close (C); to next close (O); overnight to 2 sessions (O).

### F63 · Statistical pairs that diverge inside the day

Members:
- LL57 (core, PB): daily pairs, intraday divergence [hours to 3 sessions (H)]
- LL73 (variant, PB): a tight pair that stops co-moving today [to close or next close (O)]

Mechanism. Pairs that co-move on daily closes or minute by minute diverge and converge within the day more often than across days; with no news on either leg the divergence is one-sided flow.

What differs. LL57 uses daily Engle-Granger pairs and an intraday spread change of 2 daily sigmas; LL73 uses 5-minute correlation pairs and trades only the leg with abnormal volume.

Data: `bars`, `daily`, `news`.  
Execution: `continuous`.  
Highest priority: PB.  
Main horizons: hours to 3 sessions (H); to close or next close (O).

### F64 · Two share classes of one company

Members:
- LL56 (core, PA): two share classes of one company [minutes to hours (H)]

Mechanism. Two classes of the same company have near-identical cash flows; their intraday spread moves on liquidity and reverts within minutes to hours.

What differs. Single thesis.

Data: `bars`.  
Execution: `passive_limit`, `continuous`.  
Highest priority: PA.  
Main horizons: minutes to hours (H).

### F65 · Listed parents and their listed stakes

Members:
- LL46 (core, PB): listed parents and their listed stakes [30 min to 2 sessions (H)]

Mechanism. When one listed company owns a large stake in another, their prices are tied by arithmetic; intraday the liquid leg moves first and the stub reverts.

What differs. Single thesis. Pairs come from 13D/13G filings by universe companies and other link sources.

Data: `bars`, `daily`, `edgar`.  
Execution: `passive_limit`, `continuous`.  
Highest priority: PB.  
Main horizons: 30 min to 2 sessions (H).

### F66 · Stock-merger arbitrage inside the day and in the first days

Members:
- LL47 (core, PC): target versus acquirer × exchange ratio inside the day [5-60 min (H)]
- EV105 (variant, PC): the target's first hours after a deal [days (entry T+30 or open + 30 min, exit 3-10 sessions)]

Mechanism. In an announced deal the target should track the deal terms. Intraday the target lags fast acquirer moves; in the first hours after announcement the spread is widest because index and quant holders sell to arbitrageurs who have not sized the risk.

What differs. LL47 trades the target toward ratio x acquirer on 5-minute deviations; EV105 buys all-cash targets 30 minutes after the first session with a 2-8% spread and holds days (stock deals as pairs). `merger_terms` covers 2012-2021 and the old top 1,000 only; EV105 extends it with LLM reads.

Data: `bars`, `edgar`, `filing_text`, `llm`, `news`.  
Execution: `passive_limit`, `continuous`.  
Highest priority: PC.  
Main horizons: 5-60 min (H); days (entry T+30 or open + 30 min, exit 3-10 sessions).

### F67 · Peers' opening reaction to a linked firm's news: follow if it under-reacted, fade if it over-reacted

Members:
- LL25 (core, PA): after-close reporters, peers traded from the next open [open to close (C)]
- LL23 (variant, PA): peers of a pre-open reporter drift through the day [09:45 to close (C)]
- EV64 (duplicate, PA): early reporters move peers that have not reported [intraday (open or 10:00 to close)]
- LL21 (variant, PA): large after-hours moves of big names and their peers' next day [open to close (C)]
- LL24 (variant, PB): releases during the session, traded through peers within minutes [2-60 min (H)]
- LL26 (opposite, PA): peers that gap too much on someone else's firm-specific news [09:35 to close (C)]
- EV79 (duplicate, PC): weak-link peers that moved too much [intraday (open or 10:00 to close)]

Mechanism. A reporter's or big mover's news is information about its peers. Peers that barely trade outside the session absorb it in one opening print: if overnight orders under-react, peers drift in the mover's direction through the day; if retail and momentum traders over-buy sympathy plays, peers fade. One engine computes each peer's expected gap from its beta to the mover and compares the actual gap.

What differs. LL25 handles after-close reporters (MOO, or 09:35 where the gap is under half expected); LL23 and EV64 pre-open reporters at 09:45-10:00 (near-identical); LL21 any after-hours move of an L300 name; LL24 releases during the session, traded within minutes. LL26 and EV79 are the opposite: fade peers whose gap is more than twice expected or whose link is weak (EV79 earnings only). Separating variable: actual gap over expected gap, and link strength.

Data: `bars`, `earnings`, `edgar`, `news`, `daily`, `llm`.  
Execution: `auction+cont`, `continuous`.  
Highest priority: PA.  
Main horizons: open to close (C); 09:45 to close (C); intraday (open or 10:00 to close); 2-60 min (H); 09:35 to close (C).

### F68 · Sign of the read-across: contagion or competitive gain

Members:
- LL32 (core, PA): learn each pair's sign from its own history [15 min to close (C)]
- LL2 (variant, PA): follow industry news, fade firm-specific sympathy [30 min to close (C)]
- EV152 (variant, PB): one firm's trouble, its rival's gain [days (T+10 entry, exit close to 3 sessions)]

Mechanism. A firm's shock helps or hurts its rivals depending on the cause: shared demand or regulation moves the group together; a recall, outage or lost share hands business to rivals. Traders reacting in the first minutes cannot tell, so peers move the same way in both cases. The sign can be learnt from each pair's history or read from the text.

What differs. LL32 learns each pair's sign from past co-movement on the event firm's news days; LL2 asks an LLM whether a leader's shock is firm-specific or shared and trades peers with or against the move; EV152 asks the same about negative events and buys rivals on firm-specific trouble. LL2 and EV152 contain opposite arms separated by the LLM's cause class.

Data: `bars`, `news`, `llm`, `daily`.  
Execution: `continuous`.  
Highest priority: PA.  
Main horizons: 15 min to close (C); 30 min to close (C); days (T+10 entry, exit close to 3 sessions).

### F69 · Customer and supplier shocks reach linked firms late

Members:
- LL29 (core, PA): a customer's shock reaches its suppliers late [same day to 5 sessions (D)]
- LL30 (variant, PB): supply news flows downstream too [same day to 3 sessions (D)]
- LL31 (variant, PB): co-suppliers and co-customers [close to 3 sessions (D)]
- EV66 (duplicate, PB): a customer's or supplier's earnings day [days (10:00 entry, exit close to 3 sessions)]

Mechanism. Customer-supplier links are less visible than industry membership; suppliers respond to customers' news with a lag. Intraday timestamps allow entry minutes after the customer's news instead of at month end.

What differs. LL29 trades suppliers on customer events (earnings or news shocks) sized by revenue share; EV66 is the same on earnings days at 10:00; LL30 reverses the direction (suppliers to customers); LL31 trades co-suppliers and co-customers in other industries at 15:44.

Data: `bars`, `daily`, `earnings`, `edgar`, `news`.  
Execution: `continuous`, `auction`.  
Highest priority: PA.  
Main horizons: same day to 5 sessions (D); same day to 3 sessions (D); close to 3 sessions (D); days (10:00 entry, exit close to 3 sessions).

### F70 · Strong events pushed through other link graphs (co-mention, technology, all graphs)

Members:
- EV150 (core, PA): any strong event, pushed through every link graph [intraday (T+10 to close, next close)]
- EV151 (variant, PB): two tickers in one story, one has moved [intraday (T+10 to close)]
- LL37 (variant, PB): news about one firm, drift in the firms the press pairs it with [30 min to next close (O)]
- LL42 (variant, PC): firms sharing technology, not products [close to 3 sessions (D)]

Mechanism. A strong signed event at one firm is information for firms linked in ways investors do not track: press co-mentions, shared technology, common owners. Each link type transmits with its own sign and speed; the less obvious the link, the slower.

What differs. EV150 runs every event type through every graph and reports by link type; EV151 uses two-ticker stories where only one ticker moved; LL37 uses the 12-month co-mention graph (neighbours not tagged today); LL42 R&D-text technology neighbours outside the industry at 15:44.

Data: `bars`, `news`, `daily`.  
Execution: `continuous`, `auction`.  
Highest priority: PA.  
Main horizons: intraday (T+10 to close, next close); intraday (T+10 to close); 30 min to next close (O); close to 3 sessions (D).

### F71 · Firms affected by a story but not tagged in it

Members:
- LL116 (core, PA): the article names one company; a model names the others [15 min to 2 sessions (D)]
- EV26 (duplicate, PA): firms named in the text but not tagged [intraday (30 min to close, next open)]
- EV154 (variant, PB): the other party to a material agreement [intraday (T+5 to close, next close)]

Mechanism. An article or filing about one company names, or implies, other listed companies that are not tagged. Traders who follow by ticker never see it; an LLM or name dictionary lists them within seconds and their prices react late.

What differs. LL116 asks an LLM for unnamed beneficiaries and losers of a story that moved its tagged ticker; EV26 extracts companies named in the body but not tagged; EV154 extracts counterparties named in 8-K item 1.01/1.02/2.01 text.

Data: `news`, `llm`, `filing_text`, `edgar`, `bars`.  
Execution: `continuous`.  
Highest priority: PA.  
Main horizons: 15 min to 2 sessions (D); intraday (30 min to close, next open); intraday (T+5 to close, next close).

### F72 · A takeover bid re-rates the remaining targets

Members:
- LL35 (core, PB): a bid re-rates the remaining targets [same day to 5 sessions (D)]
- EV37 (duplicate, PB): a bid for one firm reprices its rivals [intraday (open or T+5 to close, next close)]

Mechanism. A bid at a large premium marks similar small peers as possible next targets and reveals a buyer's valuation of the niche; rivals rise with a lag of minutes to hours.

What differs. LL35 buys up to 10 `tnic3` peers of similar or smaller size and holds 5 sessions; EV37 buys the 3-5 closest rivals to the close.

Data: `news`, `edgar`, `bars`, `daily`.  
Execution: `continuous`.  
Highest priority: PB.  
Main horizons: same day to 5 sessions (D); intraday (open or T+5 to close, next close).

### F73 · Trial and FDA outcomes read through to drugs in the same class

Members:
- LL36 (core, PB): trial and FDA news for one drug, traded in its competitors [hours to 3 sessions (D)]
- EV155 (duplicate, PB): a trial result or decision and the firms working on the same thing [days (T+15 entry, exit close to 3 sessions)]

Mechanism. A clinical or regulatory outcome is evidence about a mechanism or drug class; same-mechanism firms should move with it, and direct competitors may gain from a drug-specific failure. Mapping the class takes expertise, so the read-through takes hours.

What differs. LL36 is long-short (same mechanism against competing mechanism) using an LLM read of peers' 10-K business sections; EV155 follows the source's sign in text-similar names, with an LLM variant that flips the sign for drug-specific failures.

Data: `news`, `llm`, `filing_text`, `bars`.  
Execution: `continuous`.  
Highest priority: PB.  
Main horizons: hours to 3 sessions (D); days (T+15 entry, exit close to 3 sessions).

### F74 · A crash spills into the crashed stock's holders' other positions

Members:
- LL39 (core, PB): a holder's wounded position spills into its other positions [close to 3 sessions (D)]

Mechanism. Concentrated active holders of a stock that collapses cut risk the same day and sell their other positions, which dip for non-fundamental reasons and recover over the next days.

What differs. Single thesis (13F holdings with their lag).

Data: `daily`, `bars`, `news`.  
Execution: `auction`, `continuous`.  
Highest priority: PB.  
Main horizons: close to 3 sessions (D).

### F75 · The wrong ticker moves

Members:
- LL48 (core, PC): the wrong ticker moves [30 min to next close (O)]

Mechanism. Big news on a famous company sometimes moves a small company with a similar ticker or name; the move has no information and reverses within hours.

What differs. Single thesis.

Data: `bars`, `daily`, `news`.  
Execution: `continuous`, `passive_limit`.  
Highest priority: PC.  
Main horizons: 30 min to next close (O).

### F76 · One firm's equity offering warns of its peers'

Members:
- LL49 (core, PC): one firm's offering warns of the neighbours' [1-5 sessions (D)]

Mechanism. In capital-hungry industries an offering after a sector rally signals that the window is open; peers with short cash runways are likely to follow and weaken in anticipation.

What differs. Single thesis.

Data: `edgar`, `daily`, `bars`.  
Execution: `auction`.  
Highest priority: PC.  
Main horizons: 1-5 sessions (D).

### F77 · Retail theme spillover from the attention leader

Members:
- LL45 (core, PB): the attention leader of a retail theme pulls its cluster [15 min to close, then overnight reversal (C)]
- LL108 (variant, PB): retail buying spreads across related tickers [overnight to 3 sessions (D)]

Mechanism. In retail-driven themes, buying spreads from the name in the headlines to related tickers within hours, then reverses by the next day.

What differs. LL45 buys followers that lag a leader up 8% on 5x volume, then shorts those that ran at MOC; LL108 ranks names at 15:44 on their co-mention peers' retail order imbalance (`retail_oib_1530`) and holds 2 sessions.

Data: `bars`, `session_tick`, `news`, `bucket_tick`.  
Execution: `continuous`, `auction`.  
Highest priority: PB.  
Main horizons: 15 min to close, then overnight reversal (C); overnight to 3 sessions (D).

### F78 · Cyclical sectors lead the index

Members:
- LL103 (core, PC): which sectors lead SPY inside the day [60 min to next open (O)]
- LL97 (variant, PC): when banks break, the market follows [60 min to next close (O)]
- LL98 (variant, PB): semiconductors as the fast end of technology [30 min to close (C)]

Mechanism. Financials, semiconductors, retail, industrials and homebuilders carry information about the cycle before the index shows it; their SPY-residual moves predict SPY's (or tech's) subsequent move.

What differs. LL103 uses a fixed-sign cyclical-minus-defensive composite at 12:00 and 15:44; LL97 shorts SPY when KRE and KBE break down without the index; LL98 uses SMH to lead XLK, QQQ and hardware names.

Data: `bars`.  
Execution: `continuous`, `auction`.  
Highest priority: PB.  
Main horizons: 60 min to next open (O); 60 min to next close (O); 30 min to close (C).

## Flow and order-book footprints

### F79 · First-half-hour signed flow continues; an exhausted price drive fades

Members:
- FL31 (core, PB): one-sided opening flow keeps coming [10:00 to 13:00 or close]
- TS37 (duplicate, PA): the first half hour's signed flow keeps going [to close]
- TS33 (opposite, PB): the opening drive ends around 10:00 [hours]

Mechanism. Institutions start the day's orders at the open. A strongly one-sided first half hour of tick-rule flow is the start of an order that keeps working for hours. A large first-half-hour price move with no news and fading volume is the opening backlog that has finished, and it retraces.

What differs. FL31 ranks `ofi_tick_first30` net of the price move cross-sectionally (to 13:00 or the close); TS37 uses its own-history z per stock to the close. TS33 is the opposite reading of the same window: fade the 09:30-10:00 residual price move to 11:30 when volume is fading. Separating variable: flow versus price, and whether volume is fading.

Data: `session_tick`, `bars`, `news`.  
Execution: `continuous`.  
Highest priority: PA.  
Main horizons: 10:00 to 13:00 or close; to close; hours.

### F80 · The day's signed flow continues into the close

Members:
- FL14 (core, PB): the day's signed flow predicts the direction of closing demand [15:30 to close]
- TS78 (variant, PA): the 15:00-15:30 signed flow carries into the close [to close]

Mechanism. A stock bought persistently all day, or aggressively after 15:00, has an order with more to do; the last half hour and the auction see the same sign.

What differs. FL14 ranks `ofi_tick_1530` within sector; TS78 uses `ofi_tick_1500_1530` against its own history with RVOL above 1.3.

Data: `session_tick`, `bars`.  
Execution: `auction+cont`.  
Highest priority: PA.  
Main horizons: 15:30 to close; to close.

### F81 · Metaorder footprint: join while it runs, fade when it stops

Members:
- TS67 (core, PA): detect a working institutional order and join it [hours]
- FL15 (duplicate, PB): a smooth, volume-heavy drift marks a working order [13:00 to close, then 1-2 days the other way]
- FL16 (variant, PB): persistent multi-day flow continues, and its first break marks the reversal [10:00 to close; exhaustion leg 1-5 days]
- TS69 (opposite, PB): when the big order stops, part of its impact decays [hours]

Mechanism. A large sliced order leaves a footprint: same-signed flow in most 5-minute buckets, volume above normal and a steady drift. While the footprint continues the drift continues; when the flow stops abruptly, the temporary part of the impact decays.

What differs. TS67 and FL15 detect the live order (FL15 at 13:00 with an efficiency ratio and a reversal leg after the close); FL16 uses three sessions of same-signed `ofi_tick` plus today's first-30 flow, with an exhaustion arm when the morning flow flips. TS69 is the opposite on the same runs: once the run ends (imbalance near zero, volume below 0.7x the run pace), fade it. Separating variable: whether the flow is still running.

Data: `bucket_tick`, `session_tick`, `bars`, `news`.  
Execution: `continuous`, `auction`.  
Highest priority: PA.  
Main horizons: hours; 13:00 to close, then 1-2 days the other way; 10:00 to close; exhaustion leg 1-5 days.

### F82 · Detectors for new parent orders (round-time starts, clockwork slicing, trade-size jumps)

Members:
- FL83 (core, PB): a new algorithmic order starts on the hour or half hour [25-55 minutes]
- FL84 (variant, PC): second-level periodicity reveals a time-sliced order and when it will stop [15-60 minutes]
- TS74 (variant, PC): an institution arrives [hours]

Mechanism. Execution algorithms start at round clock times, slice at fixed intervals, or move to bigger clips; each pattern marks a parent order that will keep trading for the next half hour or more in the direction of its prints.

What differs. FL83 compares volume and signed flow in the first minutes after :00 and :30 with the minutes before (needs per-minute signed flow, finer than the 5-minute build); FL84 uses the share of volume in seconds 0-1 of each minute; TS74 uses a jump in mean lit trade size.

Data: `bucket_tick`, `bars`, `news`, `missing` (missing: per-minute signed volume for FL83; the bucket build is 5-minute).  
Execution: `continuous`.  
Highest priority: PB.  
Main horizons: 25-55 minutes; 15-60 minutes; hours.

### F83 · Block prints: sales revert, purchases persist

Members:
- FL72 (core, PB): sell blocks leave a temporary dent, buy blocks a permanent mark [15-60 minutes]
- TS71 (duplicate, PB): block sales are pressure, block buys are information [hours]
- LL111 (variant, PC): large prints in the leaders foreshadow the sector [to close and 2 sessions (D)]

Mechanism. Blocks demand liquidity. Prices recover after seller-initiated blocks (a liquidity concession) and hold or rise after buyer-initiated ones (buyers choose their stocks). Clusters of buyer-initiated blocks across an industry's leaders foreshadow buying in its smaller names.

What differs. FL72 and TS71 trade single-name blocks (signed by tick rule, late-reported TRF prints excluded); LL111 aggregates signed block flow by industry at 13:00 and trades the smaller half for 2 sessions.

Data: `bucket_tick`.  
Execution: `continuous`.  
Highest priority: PB.  
Main horizons: 15-60 minutes; hours; to close and 2 sessions (D).

### F84 · Odd-lot imbalance as the footprint of informed algorithms

Members:
- FL73 (core, PC): informed algorithms hide in odd lots [30-120 minutes]
- TS73 (duplicate, PC): odd lots as the footprint of algorithms [hours]

Mechanism. Informed traders slice orders into odd lots, which were off the tape before December 2013 and still do not set the quote. One-signed odd-lot flow carries more information per share than round-lot flow.

What differs. FL73 ranks odd-lot minus round-lot imbalance cross-sectionally every half hour; TS73 requires a high odd-lot share and an imbalance z per stock. Both 2014 on, high-priced names.

Data: `bucket_tick`.  
Execution: `continuous`.  
Highest priority: PC.  
Main horizons: 30-120 minutes; hours.

### F85 · Intermarket sweeps mark urgent traders

Members:
- TS70 (core, PB): intermarket sweeps mark urgent, informed traders [hours]

Mechanism. Sweep orders pay for immediacy across exchanges; a burst of signed sweep volume predicts the next minutes to hours better than ordinary signed flow.

What differs. Single thesis.

Data: `bucket_tick`.  
Execution: `continuous`.  
Highest priority: PB.  
Main horizons: hours.

### F86 · Off-exchange share tells who made the move

Members:
- TS72 (core, PB): who made the move: retail venues or lit markets? [hours]
- FL75 (variant, PC): a rising off-exchange share with a flat price hides an institution [15:30 to 1-3 days]

Mechanism. Off-exchange volume is mostly retail and uninformed flow; urgent institutional orders go to lit venues. A move made on unusually high TRF share is noise that reverts; one made on lit volume continues. A jump in non-retail dark share with a flat price hides an institution whose direction leaks on the lit tape.

What differs. TS72 uses 30-minute TRF share at 5-minute resolution with opposite arms by the sign of the TRF-share deviation; FL75 uses the 15:30 fields (`trf_volume_share_1530` minus retail share) and follows the lit `ofi_tick_1530` for 2 sessions.

Data: `bucket_tick`, `session_tick`.  
Execution: `continuous`, `auction`.  
Highest priority: PB.  
Main horizons: hours; 15:30 to 1-3 days.

### F87 · Qualified contingent trades as a tell on option positioning

Members:
- TS80 (core, PC): option-linked stock prints as a tell [days]

Mechanism. Qualified contingent trades are stock legs of option packages; a surge shows large option positions opened with stock hedges, and the hedge's sign reveals the option buyer's lean.

What differs. Single thesis. The condition code needs confirming in the trade files.

Data: `bucket_tick`.  
Execution: `auction`.  
Highest priority: PC.  
Main horizons: days.

### F88 · Signed flow that the price does not follow

Members:
- TS68 (core, PA): aggressive buying that cannot lift the price [hours]
- TS79 (variant, PB): the day's flow that the price has not followed [overnight]
- TS65 (variant, PC): which way does the stock move more easily? [hours]
- EV16 (opposite, PC): heavy trading on news, little price change [intraday (30 min to close)]

Mechanism. When aggressive buyers dominate but the price does not rise, a larger patient seller is supplying them; the price follows the passive side. Asymmetric price impact by side reveals where patient size sits.

What differs. TS68 uses 90-minute 5-minute signed flow against the residual return; TS79 the day version at 15:30 with a per-stock flow-return regression, MOC to MOO; TS65 compares price impact per dollar of up and down minutes. EV16 is the opposite after news: heavy volume with little price change is followed in the direction of the aggressive flow. Separating variable: a news event at the start of the window.

Data: `bucket_tick`, `session_tick`, `bars`, `news`, `edgar`.  
Execution: `continuous`, `auction`.  
Highest priority: PA.  
Main horizons: hours; overnight; intraday (30 min to close).

### F89 · Retail flow: contrarian retail buying is right, herding retail buying is wrong

Members:
- FL74 (core, PB): retail buying of falling stocks marks the end of a liquidity-driven fall [15:30 to close, overnight and next day]
- TS75 (duplicate, PB): retail buying of dips is mildly right [days]
- TS76 (variant, PA): a retail buying frenzy marks a local top [days]
- TS38 (variant, PB): retail orders at the open [to close]
- TS22 (variant, PC): market-wide retail and signed flow extremes [hours]

Mechanism. Retail investors are contrarian within the day: when they buy a stock that is falling on no news they are supplying liquidity to an institutional seller and are paid for it. When retail buying explodes while the price spikes, attention-driven buyers are herding and returns are negative afterwards.

What differs. FL74 and TS75 buy fallers with heavy retail buying at 15:30 (FL74 shorts fallers retail also sells). TS76 shorts a retail buying frenzy on a spike for 5 sessions. TS38 applies both cases to the first half hour (new 09:30-10:00 retail cut). TS22 is the market-wide version: aggregate retail selling extremes predict an SPY bounce.

Data: `session_tick`, `bucket_tick`, `bars`, `news`.  
Execution: `auction`, `continuous`.  
Highest priority: PA.  
Main horizons: 15:30 to close, overnight and next day; days; to close; hours.

### F90 · Retail inventory into the close: day traders flatten, or wholesalers cover

Members:
- FL18 (core, PB): retail favourites that ran intraday sag into the close [15:30 to close]
- TS86 (duplicate, PB): day traders must be flat by the close [to close]
- TS77 (opposite, PB): retail flow and the last half hour [to close]

Mechanism. Day traders do not hold overnight, so an intraday surge on heavy retail buying carries inventory sold in the last half hour. The opposite reading: wholesalers that internalised heavy retail buying are short and cover late in the session and at the auction.

What differs. FL18 and TS86 short strong intraday winners with an abnormally high retail share at 15:30. TS77 goes long when net retail dollar buying to 15:30 is in its top 2%. Separating variable: retail share of volume (day-trading intensity) versus net retail dollar imbalance; the two theses disagree on the sign of the last half hour after heavy retail buying.

Data: `session_tick`, `bars`.  
Execution: `continuous`.  
Highest priority: PB.  
Main horizons: 15:30 to close; to close.

### F91 · After an event, side with the non-retail flow

Members:
- EV18 (core, PB): after news, side with the non-retail flow [overnight (to the close and next close)]
- EV72 (variant, PB): who is buying the earnings gap [days (10:00 entry, exit close or 1-3 sessions)]

Mechanism. After news, retail traders tend to fade bad news and chase good news while institutions trade on the content. When retail and exchange flow disagree, the non-retail side predicts the rest of the day; a gap retail fades heavily has more drift left.

What differs. EV18 compares 5-minute retail and exchange imbalances in the 30 minutes after any story or 8-K; EV72 measures retail imbalance against the earnings gap in 09:30-10:00.

Data: `bucket_tick`, `news`, `edgar`, `earnings`.  
Execution: `continuous`.  
Highest priority: PB.  
Main horizons: overnight (to the close and next close); days (10:00 entry, exit close or 1-3 sessions).

### F92 · Peers' order flow predicts the stock

Members:
- LL104 (core, PA): the industry's opening order flow, excluding your own [to close (C)]
- LL105 (variant, PB): peers' order flow in the last minutes moves you next [15-30 min (M)]

Mechanism. Institutions rotating into an industry, and basket and pairs traders, hit many of its names at once, the liquid ones first. The signed flow of a stock's peers reveals the programme before the stock's own price responds.

What differs. LL104 uses peers' `ofi_tick_first30` at 10:00 (industry timing and within-industry laggards); LL105 uses 15-minute peer flow from the new 5-minute build every 30 minutes.

Data: `session_tick`, `bucket_tick`.  
Execution: `continuous`.  
Highest priority: PA.  
Main horizons: to close (C); 15-30 min (M).

### F93 · ETF signed flow transmitted to members

Members:
- LL106 (core, PB): signed flow in 33 ETFs as a market-wide sensor [30 min to close (C)]
- FL50 (variant, PB): heavy one-way ETF trading lands on the least liquid constituents at the close [15:30 to close; reversal next day]

Mechanism. Aggressive one-way trading in a sector ETF precedes transmission to members through creation baskets and hedging; in equal-weighted ETFs the small constituents take the most pressure relative to their liquidity.

What differs. LL106 needs 5-minute flow for the 33 ETFs only (cheap) and trades ETFs and laggard members at 11:00 and 14:00; FL50 uses the ETF's `ofi_tick_1530` and trades least-liquid against most-liquid constituents into the close.

Data: `bucket_tick`, `session_tick`, `bars`.  
Execution: `continuous`.  
Highest priority: PB.  
Main horizons: 30 min to close (C); 15:30 to close; reversal next day.

### F94 · Passive spread capture where the tick or the opening spread is wide

Members:
- FL90 (core, PB): earn the spread where one cent is wide [minutes]
- TS100 (duplicate, PB): earn the spread where the tick is large [minutes]
- TS82 (variant, PB): the quote's size imbalance predicts the next tick [minutes]
- TS102 (variant, PC): sell immediacy when it is dearest [minutes]

Mechanism. For low-priced liquid stocks the one-cent tick is a large spread in basis points, and opening spreads are two to three times the midday level. Patient limit orders earn it where adverse selection is low (neutral queue imbalance, no news, no gap).

What differs. FL90 and TS100 market-make tick-constrained names under about $15-20 (need 1-second NBBO and a queue-position fill rule); TS82 trades the queue-size imbalance at the best quotes; TS102 posts inside the first two minutes' range at 09:32 (a bars-only proxy exists).

Data: `nbbo`, `bars`.  
Execution: `passive_limit`.  
Highest priority: PB.  
Main horizons: minutes.

### F95 · Next-minute return from the last minutes' signed flow

Members:
- TS81 (core, PC): next-minute prediction from signed flow [minutes]

Mechanism. Signed order flow is autocorrelated over minutes and prices respond to it, so the last three minutes' imbalance predicts the next minute. The effect is small, below the spread for marketable orders.

What differs. Single thesis. Needs 1-minute signed flow, finer than the 5-minute build.

Data: `bucket_tick`, `missing` (missing: 1-minute signed flow; the bucket build is 5-minute).  
Execution: `passive_limit`.  
Highest priority: PC.  
Main horizons: minutes.

### F96 · Market makers widen before a move

Members:
- TS83 (core, PC): market makers step back before a move [hours]

Mechanism. Market makers widen quotes and cut size when they sense informed flow. Abnormal widening without news predicts a volatility burst, and the side whose depth disappears shows the direction.

What differs. Single thesis. Needs per-minute NBBO spreads and depths.

Data: `nbbo`, `news`.  
Execution: `passive_limit`.  
Highest priority: PC.  
Main horizons: hours.

### F97 · A morning volume shock without a price move earns a visibility premium

Members:
- TS84 (core, PB): a volume shock without a price move [days]

Mechanism. A stock trading several times its normal first-hour volume without a large price change becomes visible to more potential buyers than sellers, and rises over the following days.

What differs. Single thesis.

Data: `bars`, `earnings`, `index_cal`.  
Execution: `continuous`.  
Highest priority: PB.  
Main horizons: days.

### F98 · Resting limit orders far from a sector- or VWAP-anchored fair value

Members:
- LL77 (core, PA): be the liquidity provider, with the sector as the fair-value anchor [30 min to close (C)]
- TS101 (duplicate, PB): resting bids below a calm stock [hours]
- TS25 (variant, PB): stand ready far below the market [minutes]
- LL112 (variant, PB): a leader's volatility burst as a "stand aside" and "get ready" signal [5-30 min (M)]

Mechanism. Instead of fading a completed move by crossing the spread, rest limit orders in no-news names at prices reached only when the stock diverges from its anchor. Fills happen exactly when someone pays for immediacy; the market or sector anchor protects against common moves.

What differs. LL77 anchors on a 30-minute VWAP moved by beta times the sector ETF at +/-2.5 sigma; TS101 is the same with SPY and 3 sigma; TS25 keeps very deep bids (1.5% or 8 sigma) for rare air pockets; LL112 pulls and widens LL77's orders when a leader's volatility bursts.

Data: `bars`, `news`.  
Execution: `passive_limit`.  
Highest priority: PA.  
Main horizons: 30 min to close (C); hours; minutes; 5-30 min (M).

### F99 · Issuer buybacks support the stock intraday (Rule 10b-18)

Members:
- FL62 (core, PB): companies buying back stock lean against intraday weakness [11:00 to 15:45]
- FL63 (variant, PC): the issuer's bid is absent at the open and in the last ten minutes [15:50 to close; overnight rebound]

Mechanism. Active repurchasers buy more on weak days, but the safe harbour keeps them out of the opening trade and the last minutes. Weak stocks of active repurchasers outside their blackout are supported mid-session and unsupported in the closing minutes.

What differs. FL62 buys weak repurchasers at 11:00 and sells at 15:45; FL63 buys the unsupported close and sells after the issuer returns at 10:30 next day. Blackouts are approximated from earnings dates.

Data: `daily`, `edgar`, `earnings`, `bars`.  
Execution: `continuous`, `auction`.  
Highest priority: PB.  
Main horizons: 11:00 to 15:45; 15:50 to close; overnight rebound.

### F100 · Arbitrageurs retreat before the close: overpriced stocks rise late, give it back overnight

Members:
- FL17 (core, PB): mispriced stocks get more mispriced into the close [15:30 to close, then close to open]

Mechanism. Arbitrageurs trim positions before the close, covering shorts in overpriced, hard-to-arbitrage stocks; those stocks outperform in the last half hour and give it back overnight.

What differs. Single thesis with two legs.

Data: `daily`.  
Execution: `auction+cont`, `auction`.  
Highest priority: PB.  
Main horizons: 15:30 to close, then close to open.

## News

### F101 · Fresh story confirmed by price and volume drifts; a move nobody traded fades

Members:
- EV1 (core, PA): fresh story, confirmed by price and volume, drifts to the close [intraday (15 min to close)]
- EV2 (variant, PB): a story the price has not noticed yet [intraday (30 min to close)]
- EV4 (variant, PB): several stories in half an hour [overnight (to the close and next open)]
- EV9 (variant, PB): news at lunch is priced slowly [intraday (to the close)]
- EV15 (variant, PB): the first story in a long time [days (entry intraday, exit in 1-3 sessions)]
- EV50 (variant, PB): the newsroom's own scoops [intraday (2 min to close)]
- EV159 (variant, PB): enter when the spread says the uncertainty is over [intraday (spread-normal time to close)]
- EV17 (opposite, PC): a move on news nobody traded [intraday (30-60 min)]

Mechanism. Firm news is absorbed over tens of minutes, not seconds: many holders are not watching and institutions work orders over time. A first story whose first minutes show an abnormal move on abnormal volume keeps going to the close. One engine timestamps first stories, measures the early reaction and applies conditioners.

What differs. EV1 is the base rule (T+5, z of 2, RVOL of 3). Conditioners: EV2 waits for an untouched story's first sustained push; EV4 three articles in 30 minutes; EV9 stories at lunch (lower bar); EV15 the first story in 30 days in small names, held to the next close; EV50 Benzinga exclusives, the only stories whose timestamp is the first public time; EV159 enters when the quoted spread normalises (needs NBBO around events). EV17 is the opposite on the same stories: a move on volume under 1.2x RVOL fades. Separating variable: volume in the reaction window. LL52 (F34) is the price-triggered twin of EV1.

Data: `news`, `edgar`, `bars`, `nbbo`.  
Execution: `continuous`.  
Highest priority: PA.  
Main horizons: intraday (15 min to close); intraday (30 min to close); overnight (to the close and next open); intraday (to the close); days (entry intraday, exit in 1-3 sessions); intraday (2 min to close); intraday (spread-normal time to close); intraday (30-60 min).

### F102 · Stories that bring attention, not information, fade

Members:
- EV3 (core, PB): the story arrives after the move [intraday (30 min to close)]
- EV5 (variant, PB): textually stale story, price reacts anyway [overnight (to the close and next day)]
- EV45 (variant, PB): mid-session movers lists [intraday (list time + 20 min to close)]
- EV47 (variant, PC): published trade ideas [intraday (15 min to close)]
- EV49 (variant, PC): retail crowd stories [intraday (to the close; variant days)]

Mechanism. Many items are written because a stock is already moving, repeat earlier stories, list movers or pitch ideas. They bring late retail buyers rather than information, and the last push reverses within the day.

What differs. EV3 fades the chase after a story that follows a 90-minute move; EV5 fades reactions to textually stale stories (needs article bodies, dense from 2019); EV45 fades listed mid-session movers with no event; EV47 fades reactions to idea and technicals articles in small names; EV49 fades social-media attention stories (2020-2023) except in heavily shorted names, where the variant follows.

Data: `news`, `bars`, `session_tick`, `daily`.  
Execution: `continuous`.  
Highest priority: PB.  
Main horizons: intraday (30 min to close); overnight (to the close and next day); intraday (list time + 20 min to close); intraday (15 min to close); intraday (to the close; variant days).

### F103 · News after the close, before the open or over the weekend: drift from the open

Members:
- EV11 (core, PB): after-hours stories and the next morning [intraday (next open to 10:30 or close)]
- EV12 (variant, PA): pre-open news that the pre-market did not trade [intraday (open to 10:30)]
- EV14 (variant, PB): weekend and Friday-evening news [intraday (Monday open to close)]

Mechanism. Price discovery outside the session is thin. For news after the close, before the open with little pre-market trading, or over a weekend, the opening price under-states the full reaction and the rest arrives from the open to mid-morning.

What differs. EV11 uses after-hours stories with an agreeing gap (MOO to 10:30); EV12 pre-open stories with low pre-market participation (09:45 to 10:30-11:30); EV14 Friday-evening to Monday-morning stories (MOO to MOC).

Data: `news`, `edgar`, `bars`.  
Execution: `auction+cont`.  
Highest priority: PA.  
Main horizons: intraday (next open to 10:30 or close); intraday (open to 10:30); intraday (Monday open to close).

### F104 · A news day's move held overnight into the next morning

Members:
- EV19 (core, PA): the second-day reaction [overnight (MOC day 1 to 10:30 day 2)]
- EV10 (variant, PB): news in the last hour, priced overnight [overnight (MOC to next open or 10:30)]
- EV20 (variant, PB): front-run the next morning's analyst notes [overnight (MOC to next 10:00)]
- EV148 (variant, PB): company events on big macro days [days (15:30 decision, MOC entry, exit 1-3 sessions)]
- EV156 (variant, PA): one 15:30 book over all of the day's events [overnight (MOC to next MOO or MOC)]

Mechanism. A news day ends with unfinished business: overnight readers, next-morning analyst notes, funds that trade with a lag. The news-driven move continues from the close into the first hour of the next day, and the closing auction is the cheapest entry.

What differs. EV19 ranks event names by news-window return at 15:30 (MOC to 10:30); EV10 takes news arriving 15:00-15:40 that the day cannot absorb; EV20 holds large news moves overnight for the next morning's analyst echo; EV148 restricts to company events on big macro days (distracted attention); EV156 pools every event type into one 15:30 book with type weights.

Data: `news`, `edgar`, `analyst`, `earnings`, `insider`, `macro_cal`, `bars`.  
Execution: `auction`, `auction+cont`.  
Highest priority: PA.  
Main horizons: overnight (MOC day 1 to 10:30 day 2); overnight (MOC to next open or 10:30); overnight (MOC to next 10:00); days (15:30 decision, MOC entry, exit 1-3 sessions); overnight (MOC to next MOO or MOC).

### F105 · An LLM reads the story: direction, materiality, novelty, complexity

Members:
- EV22 (core, PA): a language model reads the story [intraday (5 min to close)]
- EV23 (variant, PB): when the reader and the tape disagree [intraday (15 min to close)]
- EV24 (variant, PB): news that is hard to read [days (entry intraday, 1-3 sessions)]
- EV25 (variant, PA): is this the first telling? [intraday (5 min to close)]

Mechanism. Most stories are immaterial; a few change firm value. A model that scores direction, materiality and whether the news is new can act before the slow part of the market and ignore the noise that dilutes count-based signals.

What differs. EV22 trades strong, material, new stories at T+1. EV23 tests what happens when the reading and the first 10 minutes of price disagree (follow the reader, with a mirror that follows the tape: opposite arms inside one thesis). EV24 holds hard-to-value news for 1-3 sessions. EV25 labels stories original, lagged or recap and routes them to EV1, EV19 or EV3.

Data: `news`, `llm`, `bars`.  
Execution: `continuous`.  
Highest priority: PA.  
Main horizons: intraday (5 min to close); intraday (15 min to close); days (entry intraday, 1-3 sessions).

### F106 · Policy and political news mapped to sectors by an LLM

Members:
- EV52 (core, PC): policy and political news mapped to sectors [intraday (10 min to close)]

Mechanism. A policy headline moves the obvious large names in seconds and the rest of the exposed group over the next hour; an LLM maps it to industries and a sign.

What differs. Single thesis.

Data: `news`, `llm`, `bars`.  
Execution: `continuous`.  
Highest priority: PC.  
Main horizons: intraday (10 min to close).

### F107 · Litigation and investigations, separated from solicitation noise

Members:
- EV53 (core, PC): litigation and investigations [days (entry intraday, exit 1-3 sessions)]

Mechanism. The legal channel is mostly law-firm solicitations around a few material items; the noise hides the material ones, which are priced slowly.

What differs. Single thesis.

Data: `news`, `llm`, `bars`.  
Execution: `continuous`.  
Highest priority: PC.  
Main horizons: days (entry intraday, exit 1-3 sessions).

### F108 · Reported unusual option activity as a stand-in for option flow

Members:
- EV48 (core, PB): reported option activity as a stand-in for option flow [days (entry intraday, exit 1-3 sessions)]

Mechanism. We lack option data, but the newsroom reports large call and put trades with timestamps; if informed traders use options first, the stock follows the reported direction.

What differs. Single thesis.

Data: `news`, `llm`, `earnings`.  
Execution: `continuous`.  
Highest priority: PB.  
Main horizons: days (entry intraday, exit 1-3 sessions).

### F109 · Takeover rumours fade without confirmation

Members:
- EV36 (core, PB): takeover chatter [days (entry intraday, exit 1-5 sessions)]

Mechanism. Most takeover rumours never become bids; the spike is bought by momentum and retail traders and decays without a confirming filing.

What differs. Single thesis.

Data: `news`, `llm`, `edgar`, `bars`.  
Execution: `continuous`.  
Highest priority: PB.  
Main horizons: days (entry intraday, exit 1-5 sessions).

### F110 · Activist short-seller reports

Members:
- EV41 (core, PB): activist short reports [days (entry intraday, exit 1-5 sessions)]

Mechanism. Holders cannot verify a short report's claims quickly, so selling continues for days; convincing rebuttals bounce.

What differs. Single thesis.

Data: `news`, `llm`, `bars`.  
Execution: `continuous`.  
Highest priority: PB.  
Main horizons: days (entry intraday, exit 1-5 sessions).

### F111 · Abrupt executive departures

Members:
- EV42 (core, PB): sudden executive departures [days (entry intraday or open, exit 1-5 sessions)]
- EV83 (duplicate, PB): officer and director changes [days (entry T+5 or open, exit 1-5 sessions)]

Mechanism. An abrupt CEO or CFO exit with no successor signals trouble that has not surfaced; the first drop is followed by more.

What differs. EV42 is triggered by a `management` story or 8-K 5.02 with an LLM class; EV83 by the 8-K 5.02 alone (without LLM: filed alone with a negative first reaction). Same rule, different trigger source. EV42 adds an opposite case (activist-driven ousters at under-performers: long).

Data: `news`, `edgar`, `filing_text`, `llm`, `bars`.  
Execution: `continuous`, `auction+cont`.  
Highest priority: PB.  
Main horizons: days (entry intraday or open, exit 1-5 sessions); days (entry T+5 or open, exit 1-5 sessions).

### F112 · FDA and trial outcomes: drift, or sell the news

Members:
- EV29 (core, PB): regulatory decisions for drug and device makers [overnight (to the close and next close)]
- EV30 (opposite, PC): approvals in small biotechs fade [days (entry intraday, exit in 1-5 sessions)]

Mechanism. An approval, rejection or read-out changes a small biotech's value by tens of percent; specialist funds re-underwrite over hours and generalists over days, so the move drifts.

What differs. EV29 follows a 5% move with 5x volume. EV30 is the opposite on positive events: an approval after a 15% run-up with a shelf on file is sold by event traders and followed by an equity raise. Separating variable: prior run-up and shelf registration.

Data: `news`, `llm`, `edgar`, `daily`, `bars`.  
Execution: `continuous`.  
Highest priority: PB.  
Main horizons: overnight (to the close and next close); days (entry intraday, exit in 1-5 sessions).

### F113 · Buyback and self-tender announcements

Members:
- EV33 (core, PB): repurchase announcements [days (entry intraday, exit 1-5 sessions)]
- EV104 (variant, PC): issuer tender offers [days (entry T+2 or next open, exit 1-10 sessions)]

Mechanism. A new or enlarged repurchase authorisation, or a tender at a premium, signals undervaluation and is priced only partly on the day.

What differs. EV33 uses `buybacks` stories with the size as a share of market cap; EV104 first SC TO-I filings, buying below the tender price.

Data: `news`, `edgar`, `llm`, `daily`, `bars`.  
Execution: `continuous`, `auction+cont`.  
Highest priority: PB.  
Main horizons: days (entry intraday, exit 1-5 sessions); days (entry T+2 or next open, exit 1-10 sessions).

### F114 · Dividend raises, cuts, initiations and specials

Members:
- EV34 (core, PB): dividend raises, cuts, initiations and specials [days (entry intraday, exit 1-5 sessions)]

Mechanism. Dividend changes carry management's view of durable cash flow; cuts are priced fast but not fully, initiations and large raises drift up as income funds can buy.

What differs. Single thesis.

Data: `news`, `llm`, `daily`, `bars`.  
Execution: `continuous`.  
Highest priority: PB.  
Main horizons: days (entry intraday, exit 1-5 sessions).

### F115 · Stock split announcements

Members:
- EV35 (core, PC): split announcements draw buyers [days (entry intraday or next open, exit 1-5 sessions)]

Mechanism. A forward split draws retail attention and signals confidence and the pop continues for days; reverse splits signal distress and drift down.

What differs. Single thesis. The splits table has no announcement date, so news is the only source. FL37 (F182) trades the execution day instead.

Data: `news`, `llm`, `bars`.  
Execution: `continuous`, `auction+cont`.  
Highest priority: PC.  
Main horizons: days (entry intraday or next open, exit 1-5 sessions).

### F116 · Acquirers keep falling on stock-financed deals

Members:
- EV38 (core, PB): acquirers keep falling on stock deals [days (entry at open or T+10, exit 1-5 sessions)]

Mechanism. Acquirers paying with stock fall on announcement, and merger arbitrageurs short them steadily while building the spread trade.

What differs. Single thesis.

Data: `edgar`, `news`, `llm`, `daily`, `bars`.  
Execution: `continuous`, `auction+cont`.  
Highest priority: PB.  
Main horizons: days (entry at open or T+10, exit 1-5 sessions).

### F117 · Contracts and material agreements, and their terminations

Members:
- EV40 (core, PB): contracts that are large for the winner [days (entry intraday or next open, exit 1-3 sessions)]
- EV85 (variant, PB): material agreements at small firms [days (entry T+15 or open, exit 1-3 sessions)]
- EV88 (variant, PC): a material agreement ends [days (entry T+10 or open, exit 1-3 sessions)]

Mechanism. A contract or agreement that is large for the winner is material but announced without fanfare; a termination is a lost relationship. Both are priced over a day or more in small names.

What differs. EV40 uses `contracts` stories sized against revenue; EV85 silent 8-K 1.01 filings (LLM class and counterparty size); EV88 8-K 1.02 terminations, following the first reaction (failed deals have their own sign rules).

Data: `news`, `edgar`, `filing_text`, `llm`, `daily`, `bars`.  
Execution: `continuous`.  
Highest priority: PB.  
Main horizons: days (entry intraday or next open, exit 1-3 sessions); days (entry T+15 or open, exit 1-3 sessions); days (entry T+10 or open, exit 1-3 sessions).

### F118 · Resting limits in the first minutes after an event

Members:
- EV160 (core, PC): providing liquidity in the first minutes of a shock [minutes (fill to +5-15 min)]
- EV60 (variant, PC): extreme after-hours prints on little volume [overnight (after-hours to next open)]

Mechanism. In the first minutes after unscheduled news or an after-hours earnings release, order books are thin and marketable orders sweep prices beyond where they settle; limit orders placed away from the market are filled only on sweeps and earn the snap-back.

What differs. EV160 covers in-session first stories and 8-Ks (exit 5 minutes after the fill); EV60 covers the first 15 after-hours minutes after an earnings release (exit next MOO, small size).

Data: `news`, `edgar`, `earnings`, `bars`.  
Execution: `passive_limit`.  
Highest priority: PC.  
Main horizons: minutes (fill to +5-15 min); overnight (after-hours to next open).

## Earnings

### F119 · Earnings day: the first half hour sets the direction

Members:
- EV54 (core, PA): the first half hour sets the earnings day [intraday (10:00 to close)]
- EV57 (variant, PB): earnings-day range break [intraday (break to close)]

Mechanism. After a pre-open release, institutions that read the release and heard the call set their orders in the first 30 minutes and work them all day; the first half hour's direction, or the break of its range, continues to the close.

What differs. EV54 follows the 09:30-10:00 move when `ofi_tick_first30` agrees; EV57 follows the first break of the 30-minute range on volume between 10:00 and 14:00.

Data: `earnings`, `edgar`, `bars`, `session_tick`.  
Execution: `continuous`.  
Highest priority: PA.  
Main horizons: intraday (10:00 to close); intraday (break to close).

### F120 · Opening gap against the reported surprise

Members:
- EV56 (core, PB): big surprise, small gap [intraday (open to close)]
- EV55 (variant, PA): the gap and the numbers disagree [days (10:00 entry, exit close or 1-3 sessions)]
- EV71 (variant, PB): consensus beat, revenue miss, and other mixed signals [intraday (open or 10:00 to close, next close)]

Mechanism. The opening gap should line up with the surprise. Where it does not (a small gap for a big surprise, a gap against the sign of the beat, a gap that follows EPS when revenue disagrees), the thin pre-market has mispriced it and the day corrects.

What differs. EV56 ranks the gap residual on surprise across the morning's reporters; EV55 handles sign disagreements and decides at 10:00 whether to follow or fade (opposite arms inside it, separated by whether the first half hour held the gap); EV71 trades in the direction of the revenue surprise when the gap followed EPS. Surprises are against SEC first-reported numbers; the consensus is not point in time.

Data: `earnings`, `daily`, `bars`.  
Execution: `auction+cont`, `continuous`.  
Highest priority: PA.  
Main horizons: intraday (open to close); days (10:00 entry, exit close or 1-3 sessions); intraday (open or 10:00 to close, next close).

### F121 · Earnings: where the stock opens relative to its extended-hours path

Members:
- EV58 (core, PB): where the stock opens relative to its pre-market trading [intraday (open to 11:00 or close)]
- EV59 (variant, PA): the after-hours path and the next session [intraday (next open to close)]

Mechanism. Extended-hours trading after a release contains a headline reaction and a later conference-call reaction, read by fewer and better-informed traders. When the late move reverses the first one, the late direction is the better predictor of the next session.

What differs. EV58 uses the pre-market path for pre-open releases (MOO to 11:00); EV59 the after-hours path for after-close releases (MOO to MOC).

Data: `earnings`, `edgar`, `bars`.  
Execution: `auction+cont`.  
Highest priority: PA.  
Main horizons: intraday (open to 11:00 or close); intraday (next open to close).

### F122 · Post-earnings drift joined at the reaction-day close, with attention conditioners

Members:
- EV61 (core, PA): the first days of post-earnings drift, entered at the close [days (MOC day 1, exit 1-5 sessions)]
- EV78 (variant, PB): the earnings day's last half hour and the night after [overnight (15:30 to close and next open)]
- EV68 (variant, PB): releases on crowded days [days (10:00 or MOC entry, exit 1-5 sessions)]
- EV69 (variant, PC): Friday and pre-holiday releases [days (Friday MOC or Monday MOO entry, exit 1-5 sessions)]

Mechanism. Post-earnings drift is strongest in its first days, and the earnings-day close is the cheapest point to join it; a reaction that held through the day is more likely to continue. Drift is larger when attention is scarce: busy release days and Fridays.

What differs. EV61 ranks reporters at 15:30 on reactions confirmed by the day's shape (MOC, 2 sessions); EV78 enters at 15:30 and exits half MOC, half next MOO; EV68 restricts to crowded release mornings (10:00 entry, control on quiet days); EV69 to Friday and pre-holiday releases.

Data: `earnings`, `edgar`, `bars`, `session_tick`.  
Execution: `auction`, `auction+cont`.  
Highest priority: PA.  
Main horizons: days (MOC day 1, exit 1-5 sessions); overnight (15:30 to close and next open); days (10:00 or MOC entry, exit 1-5 sessions); days (Friday MOC or Monday MOO entry, exit 1-5 sessions).

### F123 · The rare earnings release during the session

Members:
- EV62 (core, PB): the rare release during the session [intraday (5 min to close)]

Mechanism. A release during trading hours has no extended session for price discovery; algorithms react to the numbers and humans to the text, and the second wave continues the first.

What differs. Single thesis. The market's own burst time is used because the press release usually precedes the 8-K. LL24 (F67) trades the same events through peers.

Data: `earnings`, `edgar`, `news`, `bars`.  
Execution: `continuous`.  
Highest priority: PB.  
Main horizons: intraday (5 min to close).

### F124 · Guidance changes and pre-announcements outside the scheduled release

Members:
- EV39 (core, PA): guidance changes outside the earnings release [days (entry intraday or open, exit 1-3 sessions)]
- EV63 (variant, PB): results disclosed early [days (entry intraday or open, exit 1-5 sessions)]
- LL34 (variant, PB): off-season guidance changes hit peers unprepared [minutes to 2 sessions (D)]

Mechanism. An unscheduled guidance change arrives when few investors are prepared, so the reaction is slower than on a release date; analysts revise for days. It is also the least anticipated kind of news for peers.

What differs. EV39 trades the firm on `guidance` stories (raised, lowered, withdrawn); EV63 on early item 2.02 8-Ks (pre-announcements, mostly bad news); LL34 trades the firm's peers in the same direction, held to the next close.

Data: `news`, `edgar`, `earnings`, `llm`, `bars`.  
Execution: `continuous`, `auction+cont`.  
Highest priority: PA.  
Main horizons: days (entry intraday or open, exit 1-3 sessions); days (entry intraday or open, exit 1-5 sessions); minutes to 2 sessions (D).

### F125 · An LLM compares the new guidance range with the previous one

Members:
- EV73 (core, PA): a model reads the press release for guidance [intraday (open or T+5 to close, next close)]

Mechanism. Numbers are machine-read in milliseconds; the guidance paragraph is not standardised. A model that compares the new range with the previous release scores what headline bots miss.

What differs. Single thesis. EX-99 text is on disk for the old top 1,000; acceptance time can lag the wire.

Data: `earnings`, `edgar`, `filing_text`, `llm`.  
Execution: `auction+cont`, `continuous`.  
Highest priority: PA.  
Main horizons: intraday (open or T+5 to close, next close).

### F126 · Reporters' read-through to the sector ETF

Members:
- LL28 (core, PB): the morning's reporters move their sector ETF all day [09:45 to close (C)]
- EV67 (duplicate, PB): a bellwether's report and its sector ETF [intraday (open or 10:00 to close)]

Mechanism. When sector members report before the open, the ETF at the open mainly reflects the reporters' own weights; the read-through to non-reporting members is priced during the day.

What differs. LL28 scores all of a sector's morning reporters at 09:45; EV67 uses one bellwether's reaction at 10:00 when the ETF has not moved beyond the direct weight effect. Both trade the ETF against SPY to the close.

Data: `earnings`, `edgar`, `bars`, `daily`.  
Execution: `continuous`.  
Highest priority: PB.  
Main horizons: 09:45 to close (C); intraday (open or 10:00 to close).

### F127 · Firms yet to report, priced from peers that have: under- or over-reaction

Members:
- LL27 (core, PB): firms yet to report, priced off those that have [1-5 sessions (D)]
- EV77 (duplicate, PB): positioning in late reporters from peers' reactions [overnight (MOC before release to next MOC)]
- LL118 (variant, PB): within a day's reporters in one industry, the later ones are forecastable [hours, through the second release (O)]
- EV65 (opposite, PB): peers over-react to others' earnings and correct at their own [overnight (MOC before own release to next open or close)]

Mechanism. Before a firm reports, its already-reported peers' reactions are the best public forecast of its surprise. If the market under-uses them, the firm drifts toward them into and through its release; if it over-uses them, the firm's own release reverses the borrowed move.

What differs. LL27 has both versions (U and O) at 15:44. EV77 is the U version at 15:30 the session before the release; LL118 applies it to same-day second movers. EV65 is the O version (short firms that moved most on peers' days, through their own release). Separating variable: the move already borrowed from peers (high borrowed move: fade; high peer signal not yet priced: follow). All need a point-in-time expected report date, which must be built (last year's date + 364 days, or news previews).

Data: `earnings`, `edgar`, `daily`, `bars`.  
Execution: `auction`.  
Highest priority: PB.  
Main horizons: 1-5 sessions (D); overnight (MOC before release to next MOC); hours, through the second release (O); overnight (MOC before own release to next open or close).

### F128 · Holding scheduled reporters through the release (announcement premium)

Members:
- EV76 (core, PB): holding scheduled reporters through the release [overnight (MOC before release to next MOC)]

Mechanism. Stocks earn a premium around scheduled releases (attention buying and announcement risk), mostly from the close before to the close after.

What differs. Single thesis. Needs the point-in-time release schedule built from past dates or preview articles.

Data: `earnings`, `news`, `llm`, `daily`.  
Execution: `auction`.  
Highest priority: PB.  
Main horizons: overnight (MOC before release to next MOC).

### F129 · The 10-Q or 10-K as the event

Members:
- EV74 (core, PB): the 10-Q or 10-K lands during the session [days (entry at T+5 or next open, exit 3-10 sessions)]
- EV75 (variant, PB): results that arrive only in the 10-Q or 10-K [days (entry T+15 or next open, exit 1-5 sessions)]

Mechanism. The periodic report is assumed to hold nothing new and few read it promptly. Large text changes from the previous report, or results that appear first in the report because the firm issued no release, are priced over days.

What differs. EV74 shorts top-decile text change with rising negative words; EV75 trades XBRL surprises for firms with no earnings release.

Data: `edgar`, `filing_text`, `earnings`, `daily`.  
Execution: `continuous`, `auction+cont`.  
Highest priority: PB.  
Main horizons: days (entry at T+5 or next open, exit 3-10 sessions); days (entry T+15 or next open, exit 1-5 sessions).

## Filings and insider

### F130 · Silent 8-Ks: follow a confirmed move (all items, 7.01, bursts, pre-filing flow, LLM read)

Members:
- EV81 (core, PA): an 8-K nobody wrote about [intraday (15 min to close, next close)]
- EV108 (variant, PB): every other 8-K item, one rule [intraday (15 min to close, next close)]
- EV90 (variant, PB): Regulation FD disclosures in session [intraday (15 min to close, next close)]
- EV94 (variant, PB): the minutes before the filing tell its sign [intraday (T+2 to close)]
- EV95 (variant, PC): several filings from one company within hours [overnight (entry at the 2nd or 3rd filing, exit close or next close)]
- EV82 (variant, PA): a model reads the 8-K at acceptance [intraday (2 min to close, next close)]

Mechanism. Thousands of non-earnings 8-Ks reach EDGAR in session with no story; machines parse the item numbers but the content needs a reader. Those that move the price keep moving as holders find them. One engine timestamps acceptance, checks for silence and measures the first reaction.

What differs. EV81 is the base rule (T+15, z of 2, RVOL of 2); EV108 runs it per item; EV90 on item 7.01 (Reg FD); EV95 on bursts of several form families within 6 hours; EV94 signs the filing from the hour before acceptance (needs 5-minute signed flow); EV82 replaces the price confirmation with an LLM read at T+2.

Data: `edgar`, `filing_text`, `llm`, `news`, `bars`, `bucket_tick`.  
Execution: `continuous`.  
Highest priority: PA.  
Main horizons: intraday (15 min to close, next close); intraday (T+2 to close); overnight (entry at the 2nd or 3rd filing, exit close or next close); intraday (2 min to close, next close).

### F131 · Accounting and listing red flags

Members:
- EV84 (core, PB): auditor changes and non-reliance on past financials [days (entry T+5 or open, exit 3-10 sessions)]
- EV87 (variant, PC): listing-standard notices [days (entry T+10 or open, exit 1-5 sessions)]
- EV102 (variant, PB): notices of late periodic reports [days (entry T+5 or next open, exit 3-10 sessions)]
- EV103 (variant, PC): amended 10-Ks and 10-Qs [days (entry T+10 or next open, exit 3-10 sessions)]

Mechanism. Restatement notices, auditor resignations, listing deficiency notices, late-filing notices and quiet restatements attack trust in reported numbers; institutions with mandate limits sell over days and more bad news often follows.

What differs. EV84 trades 8-K 4.02 and 4.01; EV87 3.01 deficiency notices; EV102 NT 10-K/10-Q; EV103 non-Part-III 10-K/A and 10-Q/A. All short, 3-10 sessions, with first-reaction or LLM filters. Event counts are small on universe members.

Data: `edgar`, `filing_text`, `llm`, `bars`.  
Execution: `continuous`, `auction+cont`.  
Highest priority: PB.  
Main horizons: days (entry T+5 or open, exit 3-10 sessions); days (entry T+10 or open, exit 1-5 sessions); days (entry T+5 or next open, exit 3-10 sessions); days (entry T+10 or next open, exit 3-10 sessions).

### F132 · Restructuring charges and impairments, signed by prior performance

Members:
- EV86 (core, PC): exit costs and impairments [days (entry T+10 or open, exit 1-5 sessions)]

Mechanism. Charges confirm a business is worth less than carried, yet kitchen-sink charges at depressed firms are read as a turning point.

What differs. Single thesis with opposite arms separated by the prior 6-month return.

Data: `edgar`, `daily`, `bars`.  
Execution: `continuous`.  
Highest priority: PC.  
Main horizons: days (entry T+10 or open, exit 1-5 sessions).

### F133 · Timing of disclosure as a signal (Friday evening, late evening, late 8-Ks, changed release slot)

Members:
- EV92 (core, PB): filings slipped in after Friday's close [days (Monday MOO entry, exit close to 3 sessions)]
- EV93 (variant, PC): the 17:30-22:00 slot on any day [intraday (next open to close)]
- EV91 (variant, PB): events reported late [days (entry T+10 or open, exit 1-5 sessions)]
- EV70 (variant, PB): a firm changes when it reports [days (entry at first tradeable point, exit 1-3 sessions)]

Mechanism. Bad news is filed when attention is lowest or as late as allowed, and firms that change their habitual release slot more often have bad news. The market reacts partly at the next open and the rest as holders return.

What differs. EV92 shorts Friday-evening filings at Monday's open; EV93 trades 17:30-22:00 acceptances from 09:45 the next day; EV91 shorts 8-Ks filed late against the firm's own usual lag; EV70 shorts negative reactions to earnings released at an unaccustomed slot or date.

Data: `edgar`, `earnings`, `bars`.  
Execution: `auction+cont`, `continuous`.  
Highest priority: PB.  
Main horizons: days (Monday MOO entry, exit close to 3 sessions); intraday (next open to close); days (entry T+10 or open, exit 1-5 sessions); days (entry at first tradeable point, exit 1-3 sessions).

### F134 · Overnight follow-ons and secondaries: open pressure, then rebound

Members:
- EV31 (core, PA): follow-on offerings priced overnight [intraday (open to close, next days)]
- FL64 (duplicate, PB): follow-on shares sold by flippers in the first hour [first day 10:30 to close, and 1-5 days]
- EV98 (variant, PB): selling holders' offerings [intraday (open to close; variant days)]
- EV32 (variant, PB): an offering or shelf announced during the session [overnight (to the close and next open)]

Mechanism. An overnight follow-on is priced at a discount; flippers and covering shorts press the stock at the open and in the first hour, then the supply is absorbed and part of the discount recovers. An offering announced in session drops the price as the deal is marketed, until it prices overnight.

What differs. EV31 buys MOO after a 424B pricing with a 3% drop; FL64 buys at 10:30 if the stock is below its open; EV98 the same for 424B7 resale offerings (first and repeat sell-downs compared); EV32 shorts in-session announcements until pricing, then flips to EV31. Offer prices need parsing or an LLM.

Data: `edgar`, `news`, `llm`, `bars`.  
Execution: `auction+cont`, `continuous`.  
Highest priority: PA.  
Main horizons: intraday (open to close, next days); first day 10:30 to close, and 1-5 days; intraday (open to close; variant days); overnight (to the close and next open).

### F135 · Shelf, at-the-market and PIPE supply overhang

Members:
- EV96 (core, PC): a shelf goes effective [days (entry T+10 or next open, exit 5-20 sessions or at the offering)]
- EV97 (variant, PB): a prospectus supplement accepted during trading [days (entry T+15, exit 3-10 sessions)]
- EV89 (variant, PC): private placements [days (entry T+10 or open, exit 3-10 sessions)]

Mechanism. A firm that can sell stock at any moment (an effective shelf, an at-the-market programme, a discounted private placement with warrants) caps its price until the supply is sold.

What differs. EV96 shorts cash-burning firms after a run-up when a shelf goes effective; EV97 shorts in-session 424B5s with no price drop (ATM programmes); EV89 trades 8-K 3.02 placements (short discounted ones, long premium strategic ones, via LLM).

Data: `edgar`, `daily`, `filing_text`, `llm`, `bars`.  
Execution: `continuous`.  
Highest priority: PB.  
Main horizons: days (entry T+10 or next open, exit 5-20 sessions or at the offering); days (entry T+15, exit 3-10 sessions); days (entry T+10 or open, exit 3-10 sessions).

### F136 · Activist and blockholder filings

Members:
- EV99 (core, PA): a new activist stake [days (entry T+2 or next open, exit 1-10 sessions)]
- EV100 (variant, PB): a holder turns active, or escalates [days (entry T+2 or next open, exit 1-10 sessions)]
- EV106 (variant, PC): a contest becomes public [days (entry T+2 or next open, exit 1-10 sessions)]
- LL40 (variant, PC): a new 13D lifts the activist's other holdings [same day to 5 sessions (D)]
- EV101 (variant, PC): a large holder leaves [days (entry T+2 or next open, exit 1-5 sessions)]

Mechanism. A first 13D reveals someone with more than 5% intending to influence the company; the jump is followed by drift as the campaign is assessed, and escalations, switches from 13G and proxy contests restart the clock. The activist's other holdings get attention too; a blockholder's exit removes the catalyst.

What differs. EV99 buys new 13Ds; EV100 switches from 13G and new demands in 13D/As; EV106 first contested-proxy filings; LL40 buys the activist's other live 5% blocks when a new stake jumps; EV101 shorts 13D/As reporting a fall below 5%.

Data: `edgar`, `filing_text`, `daily`, `bars`.  
Execution: `continuous`, `auction+cont`.  
Highest priority: PA.  
Main horizons: days (entry T+2 or next open, exit 1-10 sessions); same day to 5 sessions (D); days (entry T+2 or next open, exit 1-5 sessions).

### F137 · The story about a filing that is already public

Members:
- EV51 (core, PB): the story about a filing that is already public [intraday (5 min to close)]

Mechanism. An insider purchase or 13D is public at acceptance, but most investors learn of it when a story is written hours or a day later; the price moves a second time at the story.

What differs. Single thesis.

Data: `news`, `edgar`, `insider`, `bars`.  
Execution: `continuous`.  
Highest priority: PB.  
Main horizons: intraday (5 min to close).

### F138 · Insider purchases (Form 4), timed by acceptance

Members:
- EV110 (core, PA): an insider purchase filed during trading [days (entry T+1, exit close to 5 sessions)]
- EV111 (variant, PA): purchases filed after the close [days (next MOO, exit close to 5 sessions)]
- EV112 (variant, PA): the second and third insider [days (entry T+1 or next MOO, exit 3-10 sessions)]
- EV113 (variant, PA): insiders buying into a fall [days (entry T+1 or next MOO, exit 3-10 sessions)]
- EV114 (variant, PB): opportunistic buyers and top officers [days (entry T+1 or next MOO, exit 3-10 sessions)]
- EV115 (variant, PB): the insider is buying right now [overnight (T+1 to close, next close)]
- EV116 (variant, PB): a large holder keeps buying [days (entry T+1 or next MOO, exit when filings stop or 10 sessions)]
- EV118 (variant, PB): the market offers a better price than the insider paid [days (entry T+1 or next MOO, exit 1-5 sessions)]
- EV119 (opposite, PC): purchases reported late [days (entry T+15 or next MOO, exit 1-5 sessions)]

Mechanism. Insider purchases predict returns for months; fast traders react within seconds but most of the abnormal return accrues over the following days. Entering a minute after acceptance (or at the next open for evening filings) catches most of it. Conditioners pick the most informative purchases.

What differs. EV110 in-session filings at T+1; EV111 after-close filings at the next MOO; EV112 the second or third distinct buyer; EV113 purchases after a sharp drop; EV114 non-routine purchases by a CEO or CFO; EV115 same-day reports in thin names (the insider may still be buying); EV116 strings of 10%-holder purchases; EV118 when the stock trades below the insider's price. EV119 is the opposite on overlapping filings: a purchase reported weeks late, after the stock has risen 10%, is shorted on its pop. Separating variable: return since the transaction date.

Data: `insider`, `edgar`, `bars`, `daily`.  
Execution: `continuous`, `auction+cont`.  
Highest priority: PA.  
Main horizons: days (entry T+1, exit close to 5 sessions); days (next MOO, exit close to 5 sessions); days (entry T+1 or next MOO, exit 3-10 sessions); overnight (T+1 to close, next close); days (entry T+1 or next MOO, exit when filings stop or 10 sessions); days (entry T+1 or next MOO, exit 1-5 sessions); days (entry T+15 or next MOO, exit 1-5 sessions).

### F139 · Large discretionary insider sales and Form 144 notices

Members:
- EV117 (core, PC): large discretionary sales [days (entry T+1 or next MOO, exit 3-10 sessions)]
- EV109 (variant, PC): notices of proposed insider sales (2023 only) [days (entry T+2 or next open, exit 1-5 sessions)]

Mechanism. Most sales are liquidity or plan driven, but large non-plan sales by several officers, or a cluster of notices of proposed sales, are under-weighted negative signals.

What differs. EV117 uses Form 4 clusters; EV109 Form 144 notices (2023 only, one year of history).

Data: `insider`, `edgar`.  
Execution: `continuous`.  
Highest priority: PC.  
Main horizons: days (entry T+1 or next MOO, exit 3-10 sessions); days (entry T+2 or next open, exit 1-5 sessions).

### F140 · Insiders buying across an industry

Members:
- EV120 (core, PC): insiders buying across an industry [days (15:30 decision, MOC entry, exit 5-10 sessions)]

Mechanism. When insiders at many firms in one industry buy in the same week, the signal is about the industry; peers without insider buying share the news but not the attention.

What differs. Single thesis.

Data: `insider`, `daily`.  
Execution: `auction`.  
Highest priority: PC.  
Main horizons: days (15:30 decision, MOC entry, exit 5-10 sessions).

### F141 · IPO lock-up expiry supply

Members:
- FL65 (core, PC): insiders' shares arrive at the open of the unlock day [close of day −3 to the unlock-day close; intraday leg open to 11:00]

Mechanism. At the end of an IPO lock-up insiders can sell; prices fall into and on the unlock day, with selling concentrated at the open.

What differs. Single thesis. Few cases reach the top 2,000; exact dates need an LLM read of the prospectus.

Data: `edgar`, `filing_text`, `llm`, `daily`.  
Execution: `auction`, `auction+cont`.  
Highest priority: PC.  
Main horizons: close of day −3 to the unlock-day close; intraday leg open to 11:00.

## Analyst

### F142 · Rating changes: follow the change, unless it is a recap or a popular open

Members:
- EV122 (core, PA): pre-open changes, from the open onward [intraday (open or 09:45 to close)]
- EV121 (variant, PB): rating changes published during trading [intraday (5 min to close, next close)]
- EV123 (variant, PB): a rating change the open ignored [intraday (open to close)]
- EV131 (variant, PB): rating changes, held for days from the first close [days (MOC day 0, exit 3-10 sessions)]
- EV132 (opposite, PB): upgrades of popular names open too high [intraday (open to 11:00)]
- EV134 (opposite, PC): the report of a call the market already traded [intraday (T+10 to close)]

Mechanism. A rating change keeps working after the first print: non-clients react through the day and recommendation drift lasts days to weeks. Where the open has under-priced the change, the day does the rest.

What differs. EV122 follows pre-open changes from the open when the gap agrees; EV121 in-session changes from T+5; EV123 changes whose gap is small for the broker and target change; EV131 holds agreeing changes 5 sessions from the first close. Two opposites on overlapping items: EV132 shorts the open on upgrades of popular, retail-heavy names (the auction overshoots), separated by retail attention; EV134 fades the extra push when an in-session item is a late write-up of a change the stock already gapped on, separated by staleness.

Data: `analyst`, `bars`, `session_tick`, `news`.  
Execution: `auction+cont`, `continuous`, `auction`.  
Highest priority: PA.  
Main horizons: intraday (open or 09:45 to close); intraday (5 min to close, next close); intraday (open to close); days (MOC day 0, exit 3-10 sessions); intraday (open to 11:00); intraday (T+10 to close).

### F143 · Calls against the recent move are informative; calls piling on fade

Members:
- EV124 (core, PA): piling on, and standing against [days (open or T+5 entry, exit close to 3 sessions)]
- EV80 (variant, PB): the analyst notes after the release [days (entry at T+5 or open, exit 1-5 sessions)]

Mechanism. A downgrade after a big fall is a confession, not news, and its extra move bounces; an upgrade into a fall, or a downgrade into a rally, takes conviction. After earnings, a call against the reaction comes from someone who just spoke to management.

What differs. EV124 uses the prior 5-session return (opposite arms by direction relative to the move); EV80 uses calls within 24 hours of an earnings release against the reaction.

Data: `analyst`, `earnings`, `daily`, `bars`.  
Execution: `continuous`, `auction+cont`.  
Highest priority: PA.  
Main horizons: days (open or T+5 entry, exit close to 3 sessions); days (entry at T+5 or open, exit 1-5 sessions).

### F144 · Which calls matter: clusters, influential brokers, initiations, sell ratings

Members:
- EV126 (core, PB): brokers whose calls have moved prices before [days (open or T+5 entry, exit close to 3 sessions)]
- EV125 (variant, PB): several brokers act the same morning [days (open or trigger + 5 min, exit close to 3 sessions)]
- EV129 (variant, PB): coverage begins [days (open or T+5 entry, exit close to 5 sessions)]
- EV133 (variant, PB): rare negative ratings [days (open or T+5 entry, exit 3-10 sessions)]

Mechanism. Analyst items differ in content. A broker's past impact and stickiness, three brokers acting the same morning, a new broker on a thinly covered name, or a rare sell rating carry more information than the usual shuffle.

What differs. EV126 conditions on each broker's record (broker keys are approximate); EV125 on three same-direction brokers in one morning outside earnings; EV129 on initiations of names with three or fewer brokers; EV133 on moves to sell. All hold 1-5 sessions.

Data: `analyst`, `daily`.  
Execution: `auction+cont`.  
Highest priority: PB.  
Main horizons: days (open or T+5 entry, exit close to 3 sessions); days (open or trigger + 5 min, exit close to 3 sessions); days (open or T+5 entry, exit close to 5 sessions); days (open or T+5 entry, exit 3-10 sessions).

### F145 · Price-target changes

Members:
- EV127 (core, PB): the day's price-target changes, ranked [days (09:35 or MOC entry, exit close to 3 sessions)]
- EV128 (variant, PB): a "buy" with a target below the price [days (open or T+5 entry, exit close to 3 sessions)]

Mechanism. Target changes are the most frequent analyst item. Each is small, but a daily cross-section of the largest raises against the largest cuts is a broad revision signal; a target that crosses the price is a rating change in all but name.

What differs. EV127 ranks target changes daily (09:35 and a 15:30 book); EV128 trades hidden upgrades and downgrades.

Data: `analyst`, `bars`.  
Execution: `auction+cont`, `auction`.  
Highest priority: PB.  
Main horizons: days (09:35 or MOC entry, exit close to 3 sessions); days (open or T+5 entry, exit close to 3 sessions).

### F146 · A rating change on one firm moves its peers next

Members:
- LL33 (core, PB): a rating change moves the industry next [09:45 to close, and 2 sessions (C)]
- EV130 (duplicate, PB): a call on one name moves its closest peers [intraday (open or T+10 to close)]

Mechanism. When a broker changes a rating, the reasoning is often about the industry; peers under-react because the note is about someone else.

What differs. LL33 trades `tnic3` peers of any rated firm; EV130 only peers of top-3-by-cap leaders. Both from 09:35-09:45 or T+10-15 to the close.

Data: `analyst`, `bars`, `daily`.  
Execution: `continuous`.  
Highest priority: PB.  
Main horizons: 09:45 to close, and 2 sessions (C); intraday (open or T+10 to close).

## Macro and cross-asset

### F147 · Scheduled releases reach the matched sectors and stocks late

Members:
- LL18 (core, PB): 10:00 releases reach single stocks after the index [5-60 min (H)]
- EV143 (duplicate, PB): 10:00 releases and the sectors they speak to [intraday (10:05 to 11:00 or close)]

Mechanism. At a scheduled release the index and rate ETFs react within seconds; stocks most exposed to that kind of news complete their relative move over 5-60 minutes because the mapping takes analysis.

What differs. LL18 estimates each stock's release beta to TLT and sector ETF reactions at 10:00; EV143 maps each release to a sector ETF (housing to ITB/XHB, sentiment to XRT) and buys members that lag it.

Data: `macro_cal`, `bars`, `daily`.  
Execution: `continuous`.  
Highest priority: PB.  
Main horizons: 5-60 min (H); intraday (10:05 to 11:00 or close).

### F148 · TLT moves reach rate-sensitive equities late (including FOMC days)

Members:
- LL85 (core, PA): a bond move reaches rate-sensitive stocks late [15-60 min (H)]
- LL86 (variant, PB): yields and bank stocks [15-90 min (H)]
- LL99 (variant, PC): ITB and XHB against TLT, with scheduled inputs [30 min to close (C)]
- LL19 (variant, PC): after 14:00, the cross-section sorts itself slowly [15:00 to next close (O)]
- EV138 (duplicate, PB): rate-sensitive stocks catch up with the bond move [intraday (14:10 to close)]

Mechanism. Treasuries (proxied by TLT) lead on rates news; utilities, real estate, homebuilders, banks (opposite sign) and long-duration growth reprice relative to SPY over 15-60 minutes and into the next day.

What differs. LL85 trades rate-sensitive ETFs and stocks on 15-minute TLT shocks; LL86 banks (KRE versus SPY, then regional banks versus KRE); LL99 homebuilders and building products; LL19 and EV138 FOMC statement days (LL19 at 15:00 into the next close, EV138 at 14:10 to the close).

Data: `bars`, `daily`, `macro_cal`.  
Execution: `continuous`, `auction`.  
Highest priority: PA.  
Main horizons: 15-60 min (H); 15-90 min (H); 30 min to close (C); 15:00 to next close (O); intraday (14:10 to close).

### F149 · Oil moves reach energy equities late (including the weekly EIA report)

Members:
- LL90 (core, PA): crude moves, energy equities follow in order of size [10-60 min (H)]
- LL92 (variant, PB): the losers from higher oil react last [30 min to close (C)]
- LL91 (variant, PB): Wednesday 10:30, a scheduled oil shock [2-45 min (H)]
- EV144 (duplicate, PB): the weekly petroleum report [intraday (10:35 to 12:00 or close)]
- LL95 (opposite, PC): do energy stocks know before oil? [overnight to next close (O)]

Mechanism. USO leads; integrated majors react in seconds, explorers, service firms and small producers later; the cost-side losers (airlines, chemicals) later still. The Wednesday 10:30 EIA report is a scheduled, repeated oil shock.

What differs. LL90 trades positive-oil-beta names with a shortfall; LL92 negative-beta names; LL91 and EV144 the EIA report (the release calendar is not in our data and must be built by rule). LL95 tests the reverse direction (XOP's divergence from USO predicts USO, or the reverse, for oil and gold): it contradicts the others if equities lead. Separating variable: direction of information flow, measured.

Data: `bars`, `daily`, `missing` (missing: EIA petroleum report calendar (buildable by rule)).  
Execution: `continuous`, `auction`.  
Highest priority: PA.  
Main horizons: 10-60 min (H); 30 min to close (C); 2-45 min (H); intraday (10:35 to 12:00 or close); overnight to next close (O).

### F150 · Gold moves reach miners late

Members:
- LL93 (core, PB): bullion to miners [10-60 min (H)]
- EV145 (variant, PC): miners behind gold on data and Fed days [intraday (5 min after the release to close)]

Mechanism. GLD leads, GDX follows with operating leverage, individual miners follow GDX; on days when SPY and GLD diverge, miners misprice more.

What differs. LL93 has a shock form and a spread form; EV145 restricts to 08:30 releases and FOMC. Few US-listed miners remain in the universe.

Data: `bars`, `macro_cal`, `daily`.  
Execution: `continuous`.  
Highest priority: PB.  
Main horizons: 10-60 min (H); intraday (5 min after the release to close).

### F151 · Credit ETFs priced stale: HYG against equities, in both directions

Members:
- LL87 (core, PB): credit moves first on the way down [30 min to next close (O)]
- LL88 (variant, PC): a soft credit close warns of the next morning [overnight (O)]
- LL89 (variant, PB): a credit move sorts stocks by leverage [60 min to next close (O)]
- TS17 (variant, PB): HYG and LQD digest news slowly [to close]
- EV146 (opposite, PC): credit ETFs after an equity shock on data days [intraday (5-60 min after the release)]

Mechanism. HYG and LQD hold bonds that trade rarely, and market makers price off stale quotes. Either informed selling appears in credit first and leads small caps, or credit ETFs lag equity and rate moves and keep adjusting; leverage sorts which stocks are exposed.

What differs. LL87 trades IWM against SPY on HYG's residual; LL88 trades SPY or IWM overnight on HYG's late-day weakness; LL89 sorts stocks by leverage on a HYG-LQD move; TS17 follows HYG's own morning move to the close. EV146 is the opposite direction: equity and rate moves after a release predict HYG's next hour. Separating variable: which side moved first; the two directions are both empirical claims about the same pair.

Data: `bars`, `daily`, `macro_cal`.  
Execution: `continuous`, `auction`.  
Highest priority: PB.  
Main horizons: 30 min to next close (O); overnight (O); 60 min to next close (O); to close; intraday (5-60 min after the release).

### F152 · Rates regime decides the style rotation

Members:
- LL94 (core, PB): bonds and gold together signal a real-rate move; growth and value follow [60 min to close (C)]
- LL101 (variant, PB): which way do stocks and bonds co-move this week? [to close (C)]

Mechanism. When TLT and GLD rise together without a risk-off move, real yields have fallen and long-duration growth should beat value and financials. Whether stocks and bonds currently co-move positively or negatively decides which playbook applies to a TLT move.

What differs. LL94 uses a TLT plus GLD real-rate proxy and trades a duration score; LL101 uses the trailing SPY-TLT correlation as a conditioner (flight to quality versus rate shock) for defensives against cyclicals. LL101 is a shared conditioner for the rates families.

Data: `bars`, `daily`.  
Execution: `continuous`.  
Highest priority: PB.  
Main horizons: 60 min to close (C); to close (C).

### F153 · Cross-asset risk-appetite composite traded through the beta spread

Members:
- LL96 (core, PB): a midday risk-on/off reading, traded through the beta spread [midday to close (C)]

Mechanism. A composite of credit, rates, gold, oil and equity internals measures risk appetite more robustly than SPY; when it is strong but the high-minus-low beta spread has not moved, the spread follows.

What differs. Single thesis.

Data: `bars`, `daily`.  
Execution: `continuous`.  
Highest priority: PB.  
Main horizons: midday to close (C).

### F154 · FOMC day path: statement, press conference, minutes

Members:
- EV136 (core, PC): the statement move and the press conference [intraday (14:30 to close)]
- EV137 (variant, PC): the last half hour and the day after [overnight (15:30 to close, next open, next close)]
- EV147 (variant, PC): minutes days [intraday (14:10 to close)]

Mechanism. The first move after the statement comes from text-parsing algorithms; the press conference often undoes it. Slower money then acts on the decision into the close and overnight. Minutes days, with less attention, show continuation.

What differs. EV136 fades the 14:00-14:28 move at 14:30; EV137 follows the 13:59-15:30 move at 15:30 to the next close; EV147 follows the 14:00-14:10 move on minutes days. EV136 and EV137 use different windows on the same days and can point in opposite directions, so they form one experiment on the statement-day path.

Data: `macro_cal`, `bars`.  
Execution: `continuous`, `auction`.  
Highest priority: PC.  
Main horizons: intraday (14:30 to close); overnight (15:30 to close, next open, next close); intraday (14:10 to close).

### F155 · The pre-FOMC drift

Members:
- FL87 (core, PB): stocks rise in the 24 hours before the FOMC statement [14:00 the day before to 13:55 on the day]
- EV135 (duplicate, PB): the hours before the FOMC statement [overnight (previous MOC to 13:55 on the statement day)]
- TS19 (duplicate, PC): the 24 hours before the FOMC [overnight]

Mechanism. Equities have earned a large part of their premium in the 24 hours before scheduled FOMC statements, without a later reversal.

What differs. Three near-identical rules from three lenses; entry at 14:00 the day before (FL87, TS19) or at that day's MOC (EV135), exit minutes before the statement. Scheduled meetings only.

Data: `macro_cal`, `bars`.  
Execution: `continuous`, `auction+cont`.  
Highest priority: PB.  
Main horizons: 14:00 the day before to 13:55 on the day; overnight (previous MOC to 13:55 on the statement day); overnight.

### F156 · High beta earns on macro announcement days

Members:
- EV141 (core, PB): high-beta stocks on announcement days [overnight (previous MOC to announcement-day MOC)]

Mechanism. On scheduled macro announcement days the market premium is high and beta is priced; high-beta stocks beat low-beta ones, unlike on ordinary days.

What differs. Single thesis.

Data: `macro_cal`, `daily`.  
Execution: `auction`.  
Highest priority: PB.  
Main horizons: overnight (previous MOC to announcement-day MOC).

## Calendar and index mechanics

### F157 · Same half hour, day after day

Members:
- LL61 (core, PC): yesterday's winners at 13:00 win again at 13:00 [30 min (M)]
- FL7 (duplicate, PA): a stock's return in a half hour repeats at the same half hour on later days [30 minutes]
- TS98 (duplicate, PB): the same half hour, day after day [hours]
- FL8 (variant, PB): yesterday's signed flow in a slot predicts today's flow and return in that slot [30 minutes]
- TS13 (variant, PC): yesterday's same half hour [hours]

Mechanism. Institutions trade the same names at the same clock times on successive days, so a stock's relative return in a given half hour predicts its return in that half hour today, for up to 40 days. The first and last half hours carry most of it and can be traded through the auctions.

What differs. LL61, FL7 and TS98 are the cross-sectional stock rule (lookbacks of 1-40 sessions; TS98 trades the first and last half hours only). FL8 replaces returns with signed flow per half-hour slot (existing first-30 and last-30 fields, other slots need the new build). TS13 applies it to the ETFs.

Data: `bars`, `session_tick`, `bucket_tick`.  
Execution: `auction+cont`, `continuous`.  
Highest priority: PA.  
Main horizons: 30 min (M); 30 minutes; hours.

### F158 · S&P 500 changes: announcement to effective date, and the after-hours path

Members:
- FL39 (core, PB): buy additions at the first open, sell to index funds at the effective close [days (median 6 calendar days)]
- FL40 (variant, PB): the intraday path on the index trade day, and the reversal after [13:00 to close on `last_before`; then close to +1 to +5 days]
- FL41 (variant, PB): trade the announcement in the after-hours session [minutes after the announcement to the next open]
- EV107 (opposite, PC): index additions, from the 17:15 announcement to the next close [intraday (next open to 11:00; then days)]

Mechanism. S&P announces changes after the close (about 17:15); index funds buy at the close before the effective date. Additions drift up between the two dates, peak at the effective close and fall afterwards; deletions mirror it.

What differs. FL39 holds from the first open to the effective close; FL40 trades the afternoon of the last day and the reversal after; FL41 buys additions in the after-hours session minutes after the announcement and sells at the next open. EV107 is the opposite for the next morning: shorts the opening gap of additions to 11:00 (the after-hours jump overshot), then goes long to the effective date. Separating variable: entry time (after hours versus the next open) and the size of the opening gap.

Data: `index_cal`, `bars`, `news`.  
Execution: `auction`, `auction+cont`, `passive_limit`.  
Highest priority: PB.  
Main horizons: days (median 6 calendar days); 13:00 to close on `last_before`; then close to +1 to +5 days; minutes after the announcement to the next open; intraday (next open to 11:00; then days).

### F159 · Index events we cannot see, inferred from the tape

Members:
- FL95 (core, PB): a closing-auction spike we can't explain marks an index trade we can't see [next open to 3-5 sessions]
- FL96 (variant, PB): find index announcements from the evening tape [next open to 3-5 sessions (the effective date is unknown: usually 3-7 sessions later)]

Mechanism. We lack S&P 400/600, MSCI, FTSE and ETF-specific change lists, but their trades show up as single-name closing-auction volume spikes and as evening volume jumps around 17:15 without earnings; the price pressure drifts and reverts like the S&P 500 case.

What differs. FL95 fades unexplained closing-auction spikes over 3-5 sessions; FL96 detects after-hours announcement jumps and follows them for 3 sessions (an LLM classifies the evening's articles).

Data: `session_tick`, `bars`, `news`, `llm`, `earnings`.  
Execution: `auction+cont`.  
Highest priority: PB.  
Main horizons: next open to 3-5 sessions; next open to 3-5 sessions (the effective date is unknown: usually 3-7 sessions later).

### F160 · Russell reconstitution

Members:
- FL42 (core, PB): predicted movers between the Russell 1000 and 2000 [rank day to effective close (weeks), plus the effective day's afternoon]
- FL43 (variant, PB): reconstitution-day closing dislocations revert on Monday [Friday 15:59 to Monday open or close]

Mechanism. Stocks moving between the Russell 1000 and 2000 face predictable index demand executed at the reconstitution Friday close, the heaviest auction of the year; closing dislocations that day revert on Monday.

What differs. FL42 holds predicted migrants from the rank day to the effective close, plus an afternoon leg; FL43 runs the LOC and post-publication rules on the reconstitution day with wider offsets.

Data: `index_cal`, `daily`, `session_tick`, `bars`.  
Execution: `auction`, `passive_limit`.  
Highest priority: PB.  
Main horizons: rank day to effective close (weeks), plus the effective day's afternoon; Friday 15:59 to Monday open or close.

### F161 · Quarterly share-count updates at the index rebalance

Members:
- FL45 (core, PB): index funds trade buybacks and issuance at the quarterly rebalance [days before the rebalance to its close; reversal after]

Mechanism. Index providers update share counts quarterly: net repurchasers get index-fund selling at that close, issuers get buying; the direction is predictable from filings.

What differs. Single thesis. Shares outstanding come from 10-Q/10-K cover pages by acceptance.

Data: `edgar`, `daily`, `index_cal`.  
Execution: `auction`.  
Highest priority: PB.  
Main horizons: days before the rebalance to its close; reversal after.

### F162 · Equal-weight index rebalancing

Members:
- FL46 (core, PB): equal-weight funds sell the quarter's winners and buy its losers at one close [days to the rebalance close, reversal after]

Mechanism. Equal-weight indices (S&P 500 EW, the Select Industry indices behind XBI, KRE, XOP, XRT, XHB, KBE) sell the quarter's winners and buy its losers at one close, in amounts large for small constituents.

What differs. Single thesis. Fund assets and memberships are estimated.

Data: `index_cal`, `daily`.  
Execution: `auction`.  
Highest priority: PB.  
Main horizons: days to the rebalance close, reversal after.

### F163 · Rule-based index changes predicted from their formulas

Members:
- FL47 (core, PB): predict low-volatility and momentum index changes from their own rules [days to the rebalance close]

Mechanism. Low-volatility and momentum indices publish their rules and rebalance on schedules; changes can be predicted days ahead and the funds trade them at one close.

What differs. Single thesis.

Data: `index_cal`, `daily`.  
Execution: `auction`.  
Highest priority: PB.  
Main horizons: days to the rebalance close.

### F164 · Predicted Nasdaq-100 reconstitution

Members:
- FL48 (core, PC): predict the annual Nasdaq-100 changes [weeks]

Mechanism. The Nasdaq-100 reconstitutes once a year by market cap among Nasdaq-listed non-financials; QQQ's size makes the changes matter.

What differs. Single thesis. Nasdaq-100 changes are not in our calendar, so this is a prediction tested against returns only.

Data: `daily`.  
Execution: `auction`.  
Highest priority: PC.  
Main horizons: weeks.

### F165 · Index funds buy new shares after stock-financed deals and large offerings

Members:
- FL49 (core, PC): index funds must buy new shares after stock-financed deals and big offerings [1-5 days, plus the implementation day's afternoon]

Mechanism. Index funds must buy their share of newly issued shares at a set close (merger completion or the weekly share update).

What differs. Single thesis.

Data: `edgar`, `daily`, `index_cal`.  
Execution: `continuous`, `auction`.  
Highest priority: PC.  
Main horizons: 1-5 days, plus the implementation day's afternoon.

### F166 · Index members overshoot on big index-flow days

Members:
- FL92 (core, PB): index members overshoot on big index-flow days [`T_cut` to the next open or close]

Mechanism. When the index is driven by futures and ETF flow, arbitrage pushes member stocks in proportion to index weight; members move more than matched non-members and the excess reverts.

What differs. Single thesis. The membership estimate is least reliable exactly at ranks 300-500 where the test sits.

Data: `daily`, `session_tick`, `bars`.  
Execution: `auction`.  
Highest priority: PB.  
Main horizons: `T_cut` to the next open or close.

### F167 · Expiry-day strike pinning, and its release

Members:
- FL76 (core, PB): optionable stocks are pulled to strikes on expiry Fridays [13:00 to close on expiry Fridays]
- TS63 (duplicate, PB): pinned to the strike on expiry Friday [to close]
- FL77 (variant, PC): pinned stocks resume their earlier trend after expiry [Friday close to the next 1-3 sessions]

Mechanism. On option expiry days, hedging by holders of long options pulls optionable stocks toward the nearest heavily traded strike in the afternoon; after expiry the suppressed move happens.

What differs. FL76 (13:00) and TS63 (14:00) trade toward the nearest $5 strike; FL77 trades the pinned stock in its prior trend from Friday's close for 2 sessions. No option data: strikes and open interest are assumed from price.

Data: `index_cal`, `bars`, `news`.  
Execution: `continuous`, `auction`.  
Highest priority: PB.  
Main horizons: 13:00 to close on expiry Fridays; to close; Friday close to the next 1-3 sessions.

### F168 · Large caps in expiry week, by leg

Members:
- FL78 (core, PC): large caps drift up in expiry week; find the leg [Monday open to Friday open of expiry week, by leg]

Mechanism. Returns of large, heavily optioned stocks are higher in the week of the third Friday; if hedging drives it, it should sit in specific legs of the day.

What differs. Single thesis.

Data: `index_cal`, `bars`.  
Execution: `auction+cont`.  
Highest priority: PC.  
Main horizons: Monday open to Friday open of expiry week, by leg.

### F169 · Futures settlement and fix windows (oil, gold, Treasuries)

Members:
- FL89 (core, PC): flows into the 14:30 crude settlement reverse after it [14:30 to 15:15]
- TS15 (variant, PC): pressure into futures settlements [minutes]
- FL88 (variant, PC): gold is pressed into the London afternoon fix and recovers after [09:45 to 10:45]

Mechanism. USO, GLD and TLT track futures with fixed settlement windows (crude 14:28-14:30, gold 13:25-13:30 and the London PM fix at 10:00, Treasuries 15:00). Funds that must trade at settlement push the price into the window and the push reverts after.

What differs. FL89 fades USO after 14:30; TS15 adds a continuation leg into the window and the gold and Treasury windows; FL88 trades the London gold fix (with daylight-saving mismatch weeks as a natural experiment).

Data: `bars`.  
Execution: `continuous`.  
Highest priority: PC.  
Main horizons: 14:30 to 15:15; minutes; 09:45 to 10:45.

### F170 · The morning trend ends at the European close

Members:
- FL38 (core, PC): the morning trend loses its sponsor when Europe closes [11:30 to 13:00]
- TS16 (duplicate, PC): the morning trend ends at 11:30 [hours]

Mechanism. European investors trade US stocks until their close at 11:30 New York time; morning trends partly driven by them stall or reverse after it. Daylight-saving mismatch weeks move it to 12:30.

What differs. Near-identical; FL38 uses the 10:00-11:30 move, TS16 the open-to-11:30 move, both exit 13:00.

Data: `bars`.  
Execution: `continuous`.  
Highest priority: PC.  
Main horizons: 11:30 to 13:00; hours.

### F171 · Balanced-fund rebalancing between stocks and bonds

Members:
- FL52 (core, PB): rebalancers sell the month's winner between stocks and bonds [last 1-3 sessions of the month, concentrated 15:00 to close; reversal over 1-3 days]
- FL56 (variant, PC): balanced funds trade against large market moves over the following days [the last hour on the 1-5 sessions after a large relative move]

Mechanism. Pension, balanced and target-date funds hold fixed stock-bond mixes and trade against relative moves, heavily at the close.

What differs. FL52 trades SPY against TLT on the last session of the month by month-to-date relative return, with a reversal leg; FL56 after any 5-session relative move of 4%, on the next 3 sessions' last hour.

Data: `bars`, `daily`.  
Execution: `continuous`, `auction`.  
Highest priority: PB.  
Main horizons: last 1-3 sessions of the month, concentrated 15:00 to close; reversal over 1-3 days; the last hour on the 1-5 sessions after a large relative move.

### F172 · Where in the day the turn-of-month return is earned

Members:
- FL53 (core, PB): where in the day the turn-of-month return is earned [overnight and intraday legs on sessions −1 to +3]

Mechanism. Stocks earn most of their return from the last day of the month to the third day of the next; if inflows are invested at the close or the open, the premium sits in specific legs.

What differs. Single thesis.

Data: `bars`.  
Execution: `auction`, `auction+cont`.  
Highest priority: PB.  
Main horizons: overnight and intraday legs on sessions −1 to +3.

### F173 · Month's best sectors sold into month end

Members:
- FL54 (core, PC): the month's best sectors are sold into month end [last session 15:00 to close; reversal 1-2 days]

Mechanism. Model portfolios and sector-rotation funds reset weights at month end; the month's outperforming sectors face selling into the last close and bounce after.

What differs. Single thesis.

Data: `bars`.  
Execution: `continuous`, `auction`.  
Highest priority: PC.  
Main horizons: last session 15:00 to close; reversal 1-2 days.

### F174 · Bond index duration extension at month end

Members:
- FL55 (core, PC): bond index funds buy duration at the month-end close [last session 13:00 to close]

Mechanism. Bond indices extend duration at month end and index funds buy long bonds into the last close; TLT drifts up in the last hours.

What differs. Single thesis.

Data: `bars`.  
Execution: `continuous`.  
Highest priority: PC.  
Main horizons: last session 13:00 to close.

### F175 · Quarter-end marking and window dressing

Members:
- FL21 (core, PB): funds' big holdings are pushed in the last minutes of a quarter [last 30 minutes of the quarter, then overnight to next close]
- FL57 (variant, PC): quarter-end losers are dumped before the holdings date and bounce after [last 3 sessions and first 3 of the quarter]

Mechanism. At quarter ends some funds push the closing prices of their large holdings and dress their books (buy winners, dump losers); the effects reverse in the first sessions of the new quarter.

What differs. FL21 trades the last 30 minutes of the quarter in concentrated winners and the reversal; FL57 shorts quarter-to-date losers in the last 3 sessions and buys them back after.

Data: `daily`, `bars`.  
Execution: `continuous`, `auction`.  
Highest priority: PB.  
Main horizons: last 30 minutes of the quarter, then overnight to next close; last 3 sessions and first 3 of the quarter.

### F176 · Tax-loss selling ends at year end

Members:
- FL58 (core, PC): year-to-date losers stop being sold in the last sessions of December [last 5 sessions of the year (and of October) into the first 5 of the next period]

Mechanism. Year-to-date losers are sold through December (and October for funds); they rebound once the selling stops, and intraday retail selling recovers overnight.

What differs. Single thesis.

Data: `daily`, `session_tick`.  
Execution: `auction`.  
Highest priority: PC.  
Main horizons: last 5 sessions of the year (and of October) into the first 5 of the next period.

### F177 · Dividend pay-date reinvestment

Members:
- FL59 (core, PA): dividend reinvestment buys the stock on the pay date [previous close (or the open) to the pay-date close; reversal 1-3 days]
- FL60 (variant, PB): market-wide dividend cash lifts the index [the pay day (previous close to close), with intraday legs tested]

Mechanism. On the pay date, reinvestment plans buy the stock with the cash paid, whatever the price; the buying is predictable in day and rough size.

What differs. FL59 is the single-stock version (yield x non-institutional ownership); FL60 the index version on high aggregate payment days.

Data: `daily`, `session_tick`.  
Execution: `auction`.  
Highest priority: PA.  
Main horizons: previous close (or the open) to the pay-date close; reversal 1-3 days; the pay day (previous close to close), with intraday legs tested.

### F178 · Dividend capture around the ex-date

Members:
- FL61 (core, PB): dividend seekers buy before the ex-date and leave at the ex-day open [cum-day 14:00 to close; ex-day open to close]

Mechanism. Dividend seekers buy into the last cum-dividend close and sell from the ex-day open; the ex-day open is weak beyond the dividend and recovers.

What differs. Single thesis.

Data: `daily`.  
Execution: `continuous`, `auction`.  
Highest priority: PB.  
Main horizons: cum-day 14:00 to close; ex-day open to close.

### F179 · Pre-holiday and early-close sessions

Members:
- FL86 (core, PC): thin half days and the session before a holiday [the pre-holiday session by legs; on early closes 12:30 to 13:00]
- TS106 (variant, PC): half days with no one home [to close]

Mechanism. Returns before holidays have been high, and on 13:00-close days the usual close mechanics are compressed into a thin market where the first hour's direction persists.

What differs. FL86 holds two sessions before a holiday by legs and runs the first-half-hour rule on early closes; TS106 follows the 10:30 direction to the 13:00 close and tests the unconditional long.

Data: `bars`.  
Execution: `auction`, `continuous`.  
Highest priority: PC.  
Main horizons: the pre-holiday session by legs; on early closes 12:30 to 13:00; to close.

### F180 · Friday-afternoon de-risking in stressed markets

Members:
- FL94 (core, PC): risk is cut before weekends in stressed markets [Friday 14:00 to close; close to Monday open]

Mechanism. In stressed periods dealers and leveraged funds cut risk before the weekend; Friday afternoons are sold and the selling is given back at Monday's open.

What differs. Single thesis.

Data: `daily`, `bars`.  
Execution: `continuous`, `auction`.  
Highest priority: PC.  
Main horizons: Friday 14:00 to close; close to Monday open.

### F181 · Volatility-control funds sell the close the day after a shock

Members:
- FL22 (core, PC): volatility-targeting funds sell at the close the day after a shock [15:00 to close on day t+1]

Mechanism. Volatility-targeting and risk-parity funds cut exposure after realised volatility jumps, with a one-day lag and mostly at the close.

What differs. Single thesis.

Data: `daily`.  
Execution: `continuous`.  
Highest priority: PC.  
Main horizons: 15:00 to close on day t+1.

### F182 · Execution day of a forward split

Members:
- FL37 (core, PC): the first day at a lower price draws retail buying at the open [open to close on the execution day]

Mechanism. Retail investors who wanted a lower price buy at the open on the first day after a forward split; the stock opens rich and fades.

What differs. Single thesis. The split is treated as known from the prior session (an assumption to flag). EV35 (F115) trades the announcement.

Data: `daily`.  
Execution: `auction`.  
Highest priority: PC.  
Main horizons: open to close on the execution day.

### F183 · Reg SHO threshold list: forced buy-ins at the open

Members:
- FL70 (core, PC): close-outs of delivery failures are bought at the open [previous close to 09:45-10:00]

Mechanism. Brokers must close out persistent delivery failures by the start of regular trading on the deadline day; names long on the threshold list get forced buying at the open.

What differs. Single thesis.

Data: `daily`.  
Execution: `auction+cont`.  
Highest priority: PC.  
Main horizons: previous close to 09:45-10:00.

## Other

### F184 · Independent events that agree, or contradict

Members:
- EV157 (core, PB): independent events that agree, or contradict [days (entry at the second event's T+2 or next MOO, exit 3-10 sessions)]

Mechanism. Two different kinds of informed party saying the same thing within days are stronger than either; the company or insiders acting against a recent positive event is informative too.

What differs. Single thesis. Depends on the signed event tables built for the other event families.

Data: `news`, `edgar`, `insider`, `analyst`.  
Execution: `continuous`.  
Highest priority: PB.  
Main horizons: days (entry at the second event's T+2 or next MOO, exit 3-10 sessions).

### F185 · A scheduled event passes with no surprise

Members:
- EV158 (core, PC): the event passes and nothing happened [intraday (confirmation time to close, next close)]

Mechanism. Before a scheduled event some holders stay out and hedgers hold protection; if it passes with no move, sidelined demand returns and hedges are unwound.

What differs. Single thesis, for earnings days and macro releases.

Data: `earnings`, `macro_cal`, `bars`.  
Execution: `continuous`.  
Highest priority: PC.  
Main horizons: intraday (confirmation time to close, next close).
