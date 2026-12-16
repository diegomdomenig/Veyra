# Alpha ideas: insider trades (IN)

*Ideation agent IN, 2026-12-16. Written before any data was seen, with no knowledge from 2024 on. First pass: 152 ideas. Second pass: 92 theses and 16 conditioners survive; the 44 removed or merged are listed at the end.*

## Counts of surviving theses

| Type | Days | Weeks | 1-3 months | 3-12 months | Total |
|---|---|---|---|---|---|
| Momentum and drift | 0 | 7 | 26 | 17 | 50 |
| Reversal and overreaction | 2 | 1 | 2 | 0 | 5 |
| Event-driven | 2 | 8 | 18 | 2 | 30 |
| Relative value | 0 | 0 | 2 | 0 | 2 |
| Risk premia and quality | 0 | 0 | 0 | 5 | 5 |
| **Total** | **4** | **16** | **48** | **24** | **92** |

Conditioners (16) are listed separately after the theses. Priorities: 12 A, 53 B, 27 C.

How the catalogue is organised: A purchases (size, manner, context); B who trades; C sales, plans and what is routine; D grants, vesting and options; E gifts, conversions, hedges and the rarer codes; F reporting behaviour; G track records and networks; H holdings and the roster; I industry, peers and price states.

## Shared definitions

Every thesis refers to these. An implementer should build them once.

**I0. Row convention.** The score in row *t* is traded at the close of session *t*. It may use any filing whose `known` session is ≤ *t* and daily bars through *t*−1. **`K`** of a filing is the first session on or after its `known`. A quantity that contains the return of session *k* is first usable in row *k*+1. `trans_date` is used only to describe a trade that is already known, never to place a signal.

**I1. Base tables.**
- `T` = `insider_trades` rows with `in_universe`, `amendment == False`, `form` in {4, 5}, `known` ≤ 2023-12-31, `trans_date` not null, `trans_date` ≤ `filed`, and `trans_date` ≥ `filed` − 1,100 days (older dates are typos). Mapped to securities with `with_security`.
- `TA` = the same with `amendment == True`; used only where a thesis says so.
- `HL` = `insider_holdings`, `OW` = `insider_owners`, same filters.
- **One line per company.** Everything is computed per issuer (`issuer_cik`) and written to each of the issuer's securities in the universe. Cross-sectional ranks and standardisation use the `primary` class only.
- **Lines are not trades.** Nothing below counts lines. Counts are of owners, owner-days (I3) or owner-months (an owner × issuer × calendar month of `trans_date`).

**I2. Prices and scales.**
- `px(d)` = `close_clean` of the primary class on session *d* (as traded). `logp` = log total-return index. Across days use `logp`, never typed prices.
- A line's price is *bad* if null, ≤ 0, or outside [0.5, 2.0] × `px(trans_date)`. `value` = `shares` × `price`, or `shares` × `px(trans_date)` when the price is bad. A line is *off-market* if its price is outside [0.97 × `low`, 1.03 × `high`] of the `trans_date` session.
- Share counts from different dates are put on one basis with the cumulative `split_factor` between the two dates.
- `mcap(t)` = point-in-time market cap at *t*−1. `bps(x)` = 10,000 · x / `mcap(K)`. `dv63(t)` = mean dollar volume over *t*−63 … *t*−1.
- `ar[t]` = `ret[t]` minus the equal-weighted mean `ret[t]` of universe members in the same `sic2` (at least 8 names; else all members). `σ63[t]` = standard deviation of `ar` over *t*−63 … *t*−1. `CAR(a, b)` = sum of `ar` over sessions *a* … *b*. `Z(a, b)` = `CAR(a, b)` / (`σ63[a]` · √(number of sessions)).

**I3. Owner-day events.** Group the lines of `T` by (issuer, `owner_cik`, `K`). For each group:
- `buyV`, `buyS` = value and shares of non-derivative lines with `code` P and `acq_disp` A; `sellV`, `sellS` = the same for `code` S and `acq_disp` D;
- `td_first`, `td_last` = earliest and latest `trans_date` of those lines; `n_days` = distinct `trans_date`s;
- `delay` = business days from `td_last` to `filed`;
- `after` = `shares_after` on the latest such line (by `trans_date`, then `line_sk`) with `ownership` D.
- **Related owners.** When two `owner_cik`s report, for one issuer and `trans_date`, the same set of (`code`, `shares`, `price`) lines, keep one: the natural person (I4) if there is one, else the lower `owner_cik`.

**I4. Who.**
- `ENTITY` = `owner_name` (lower case) matches `\b(llc|lp|l\.p\.|llp|inc|corp|corporation|company|ltd|limited|funds?|partners|partnership|capital|holdings?|management|advisors?|advisers?|associates|ventures?|investments?|investors|trust|foundation|group|gmbh|plc|bank|equity|asset)\b`. Otherwise `PERSON`.
- **Title classes**, from lower-cased `officer_title` (if null or "see remarks", from `other_text`). First delete every match of `(senior |executive |group |assistant |sr\.? |exec\.? )*vice[ -]?president` and `\b[seag]?vp\b`; then test, in this order, and allow several classes per person:
  - `CEO`: `chief executive|\bceo\b|principal executive`
  - `CFO`: `chief financial|\bcfo\b|principal financial`
  - `COO`: `chief operating|\bcoo\b`
  - `PRES`: `president` (what is left after the deletion above)
  - `CHAIR`: `chair`
  - `ACC`: `accounting|controller|comptroller`
  - `LEGAL`: `general counsel|chief legal|legal officer|chief compliance`
  - `SALES`: `revenue|commercial|sales|customer|marketing` (and `\bcmo\b` when `sic2` is not 28, 38 or 80)
  - `SCI`: `medical|scientific|science|technology|\bcto\b|\bcso\b|research|development|clinical|engineering` (and `\bcmo\b` when `sic2` is 28, 38 or 80)
  - `DIV`: `division|segment|region|americas|international|europe|asia|emea|business unit|general manager|group president`
  - Officers matching none are `OTHER_OFF`. The mapping should be spot-checked on the 200 most frequent titles before use.
- **Tiers**, read from each filing (titles change):
  - `TOP` = PERSON, `is_officer`, and CEO, CFO, COO, PRES or CHAIR;
  - `OFF` = PERSON and `is_officer`;
  - `ODIR` = PERSON, `is_director`, not `is_officer` (an outside director);
  - `INSIDE` = OFF ∪ ODIR;
  - `BLOCK` = `is_ten_pct`, not `is_officer`, and (ENTITY or not `is_director`).
- `ROSTER(i, t)` = PERSON INSIDE owners with any Form 3, 4 or 5 line at issuer *i* known in the 400 days before *t*, whose latest filing does not have `not_subject_sec16`. `tenure(o, i, t)` = days since the owner's first filing at the issuer (from 2006).

**I5. What is a choice.**
- `PLAN` line: `plan_fn` or `aff10b5one` is true. (Caveat from the card: `plan_fn` also fires on "not pursuant to a 10b5-1 plan", so some discretionary trades are wrongly excluded. The error makes the discretionary set smaller, not dirtier.)
- `XLINK` sale: an S line whose owner has a non-derivative acquisition line with `code` M or X dated within the 3 calendar days up to the sale.
- `VLINK` sale (sell-to-cover): an S line whose owner has an F line, or an M line of a zero-exercise-price derivative, dated within the previous 5 calendar days, with sale shares ≤ shares acquired.
- **`DS`** (discretionary sale): S, non-derivative, `acq_disp` D, not PLAN, not XLINK, not VLINK, price within ±20% of `px(trans_date)`.
- **`DP`** (discretionary purchase): P, non-derivative, `acq_disp` A, not PLAN, price within ±20% of `px(trans_date)`.
- `dpV`, `dsV`, `dpS`, `dsS` = owner-day sums over DP and DS lines. `EV_BUY` = owner-days of PERSON INSIDE with `dpV` ≥ $10,000. `EV_SELL` = owner-days of PERSON INSIDE with `dsV` ≥ $10,000.

**I6. Stakes.**
- `frac_sold` = `sellS` / (`sellS` + `after`), in [0, 1]. `frac_bought` = `buyS` / `after`, capped at 1.
- `STAKE(o, i, t)` = the owner's common shares in the issuer as known at *t*: for each account (`ownership` × normalised `nature`), the latest `shares_after` on a non-derivative line of `T` or `HL` whose `security_title` matches `common|ordinary|class [a-c]|shares` and not `unit|option|right|preferred|warrant`, with `K` ≤ *t*, split-adjusted to *t*; summed over accounts. Missing if the latest report is more than 400 days old. `STAKEV` = `STAKE` × `px(t−1)`.

**I7. From events to a daily score.** For event values *x* placed at their `K`:
- `BOX(x, H)` at *t* = sum of *x* over events with *t*−*H* < `K` ≤ *t*;
- `DEC(x, H)` at *t* = sum of *x* · (1 − (*t*−`K`)/*H*) over the same events;
- `LAST(x, H)` = the most recent event's *x* if it is within *H* sessions, else 0.
- Names with no live event score 0 (no position), unless a thesis says **carried**, which means the value exists for every stock with the needed history. Before neutralisation, event scores are standardised across the names with a non-zero score; on days with fewer than 20 such names the score is 0 for all.
- `LB(x)` = ln(1 + `bps(x)`), capped at ln(51): the default size scale for a trade.

**I8. Grants.** `GRANTV(o, window)` = the value of equity the issuer gave the owner in the window (lines known by *t*):
- stock awards: non-derivative `code` A lines with `acq_disp` A and a price that is null or below 0.2 × `px`: `shares` × `px(trans_date)`;
- unit awards: derivative `code` A lines with `exercise_price` null or 0: `underlying_shares` × `px(trans_date)`;
- options: derivative `code` A lines with `exercise_price` > 0: 0.35 × `underlying_shares` × `px(trans_date)` (a rough at-the-money value; 0.25 and 0.5 as checks).
- `PAY(o, t)` = `GRANTV` over the 400 days before *t*. Conversions of units at vest (`code` M) are not counted again.

**I9. Vest events.** For an owner and date *d* with non-derivative F lines: `fshares` = F shares; `vested` = shares on the owner's non-derivative acquisition lines (`code` M or A) dated *d* or *d*−1 if that is ≥ `fshares`, else `fshares` / 0.4; `net` = `vested` − `fshares`.

**I10. Options.** Option lines are derivative lines with `exercise_price` > 0 and an `expiration_date`, whose title does not match `forward|swap|collar|put`. At an exercise (`code` M or X on the derivative line): `life_left` = years from `trans_date` to `expiration_date`; `mny` = `px(trans_date)` / `exercise_price` − 1.

**I11. The firm's usual trading window** (a stand-in for the earnings calendar, which is another cluster's data). `q_day` = the session number within the calendar quarter (1 to about 63). For issuer *i* at *t*, take the `trans_date`s of all non-PLAN P and S lines by PERSON INSIDE with `K` < *t* in the previous 12 quarters (at least 20 distinct trade days). `dens(q)` = the share of those trade days with `q_day` within ±3 of *q*; uniform is 7/63.
- `OPEN(q)` = `dens(q)` > 1.5 × uniform. `WINSTART` = the first `q_day` of the longest run of OPEN days; `WINEND` = its last.
- A trade is `OUT_OF_WINDOW` if `dens` at its `q_day` < 0.25 × uniform.
- This works because fiscal quarters end on month ends, so a firm's window recurs at the same place in each calendar quarter whatever its fiscal year.

**I12. Track records.** Collapse an owner's DP and DS owner-days to owner × issuer × month events: sign of the net value, `K` = the last `K` in the month. For horizon *h*: `out` = sign × `CAR(K+1, K+h)` / (`σ63[K]` · √*h*), usable from row `K`+*h*+1. `SKILL_h(o, t)` = Σ `out` / (*n* + 5) over the owner's events usable by *t*, at any issuer; `SKILL_buy` and `SKILL_sell` use purchases or sales only. With no usable event the skill is 0. Records begin in 2006, so in 2012-2013 most are short; read those years apart.

**I13. Seasonal baseline.** For a count or sum *y* measured over the last *w* sessions at *t*, `SEAS(y)` = the mean of the same measure over the windows ending 252, 504 and 756 sessions before *t* (at least two available). It removes each firm's own calendar of vesting and trading windows.

---

## A. Purchases: size, manner and context

#### IN1 · `in_buy_scaled` — purchases scaled to the company, built for the smaller half
- **Thesis:** Insider purchases are the classic small-cap signal, yet a fixed dollar threshold keeps large-cap trades and drops most small-cap ones. Scaling by market cap makes a $60,000 purchase in a $300M company count as much as a $6M purchase in a $30B one.
- **Origin:** adapted from Lakonishok & Lee (2001) and Jeng, Metrick & Zeckhauser (2003), both from memory.
- **Type · horizon:** drift · 1-3 months
- **Inputs:** DP lines (`code`, `shares`, `price`, role flags, `plan_fn`), known at `K`; `mcap`.
- **Construction:** For each EV_BUY event, *x* = `LB(dpV)`. Score = `DEC(x, 40)`, summed over owners.
- **Variants:** (a) *H* = 10, 40, 120; (b) *x* = ln(1 + `dpV`/`dv63`), the trade against a day's trading; (c) *x* = 1 per owner-day (count); (d) TOP only; (e) only events with `bps(dpV)` ≥ 1. Expect (a) with *H* = 40 strongest, in ranks 1,001-2,000.
- **Predictions:** positive; stronger in ranks 1,001-2,000, in low `dv63` names and after a fall; doubt it if the smaller half shows no more drift than the larger half, or if all of it comes in the first two sessions.
- **Closest known factor / old idea:** old `dx_insider_buy_drift` (purchases ≥ $250,000, 0.30). The scale and the new half of the universe are different.
- **Priority:** A. The brief's main open question, with the simplest fix.

#### IN2 · `in_buy_vs_pay` — a purchase measured against the insider's own equity pay
- **Thesis:** What matters is how much of their own money an insider commits. An executive granted $5M of stock a year who buys $50,000 is making a gesture; a director paid $200,000 who buys $400,000 is making a bet. Annual grant value is the one measure of personal means in the data.
- **Origin:** new.
- **Type · horizon:** drift · 1-3 months
- **Inputs:** DP lines; `code` A lines of both tables for `PAY` (I8); all known at their `K`.
- **Construction:** For each EV_BUY event, *r* = `dpV` / max(`PAY(o, K)`, $50,000). If the owner has no grant in 400 days, use the median `PAY` of ROSTER members of the same tier; if none, drop the event. *x* = ln(1 + *r*), capped at ln 6. Score = `DEC(x, 60)`.
- **Variants:** (a) *H* = 20, 60, 120; (b) an indicator *r* ≥ 1 ("bought more than a year of equity pay"); (c) OFF only; (d) *r* × `LB(dpV)`. Expect (b) cleanest.
- **Predictions:** positive; adds most in ranks 1-1,000, where purchases look tiny against market cap; doubt it if *r* adds nothing to IN1 in a double sort.
- **Closest known factor / old idea:** IN1 and the purchase literature, which scale by dollars or shares. The scale is new.
- **Priority:** A. A new, cheap measure of conviction.

#### IN3 · `in_buy_stake_jump` — purchases that sharply raise an existing stake
- **Thesis:** An insider who already holds a meaningful stake and adds a fifth to it in the open market is concentrating wealth further in one stock, against all diversification advice.
- **Origin:** adapted from Scott & Xu (2004, checked): the share of holdings traded is informative for purchases as well as sales.
- **Type · horizon:** drift · 1-3 months
- **Inputs:** DP lines, `shares_after`; `STAKEV`.
- **Construction:** EV_BUY events where the owner's `STAKEV` before the trade (as known at `K`−1) was ≥ $100,000. *x* = min(`frac_bought` / (1 − `frac_bought`), 1), the purchase as a share of the prior stake. Score = `DEC(x, 60)`.
- **Variants:** (a) prior-stake floor $50,000, $100,000, $500,000; (b) indicator for a rise of ≥ 20%; (c) *H* = 40, 60, 120; (d) all accounts through `STAKE` instead of the direct line.
- **Predictions:** positive; stronger for OFF than ODIR (directors top up to meet ownership guidelines); doubt it if small top-ups predict as well as large ones.
- **Closest known factor / old idea:** old sell cluster used the share of holding for sales; nothing did so for purchases.
- **Priority:** B. Sound, but `shares_after` is noisy across accounts.

#### IN4 · `in_buy_first_ever` — the first purchase by a long-serving insider
- **Thesis:** An officer or director who has been paid in stock for years and never bought a share now buys. Something changed in their view, and a first purchase cannot be routine.
- **Origin:** new; in the spirit of Cohen, Malloy & Pomorski (2012).
- **Type · horizon:** event · 1-3 months
- **Inputs:** all P lines of the owner at the issuer since 2006; `tenure`; DP lines.
- **Construction:** EV_BUY events with `dpV` ≥ $25,000, `tenure` ≥ 1,095 days, and no P line by the owner at this issuer with an earlier `K`. *x* = 1 (2 for TOP). Score = `DEC(x, 60)`.
- **Variants:** (a) tenure 2, 3, 5 years; (b) "first in at least 3 years" instead of first ever; (c) *H* = 40, 60, 120; (d) weight by `LB(dpV)`.
- **Predictions:** positive, above IN1 per event; stronger for OFF; doubt it if repeat buyers do as well.
- **Closest known factor / old idea:** old `dx_new_exec_first_buy` (a *new* chief's first purchase, zero) is the opposite population: new arrivals buy for show. "Never bought" means since 2006.
- **Priority:** B. Clean event; few events per year.

#### IN5 · `in_buy_breadth` — how many of the insiders are buying
- **Thesis:** One buyer may have private reasons. Several buying within weeks share a view of the firm, and the share of the roster buying says how widely the view is held.
- **Origin:** Lorie & Niederhoffer (1968) and Jeng, Metrick & Zeckhauser (2003), from memory; Alldredge & Blank (2019, checked) on clustered trades.
- **Type · horizon:** drift · 1-3 months
- **Inputs:** EV_BUY events; `ROSTER`.
- **Construction:** `NB(t)` = distinct owners with an EV_BUY event with `K` in the last 30 sessions, TOP counted twice. Score = `NB` / √(|`ROSTER`| + 1) when `NB` ≥ 2, else 0.
- **Variants:** (a) window 10, 30, 60; (b) `NB` ≥ 3 indicator; (c) tight cluster: buyers' `trans_date`s within 5 sessions of each other; (d) `NB` alone, including 1; (e) excess over `SEAS(NB)`. Expect (a) at 30 with (c) as the sharpest.
- **Predictions:** positive; stronger in the smaller half and when buyers include the CEO or CFO; doubt it if single-buyer events are as strong per name as clusters.
- **Closest known factor / old idea:** the old library clustered sales (0.87-0.96) but never purchases.
- **Priority:** A. The best-known purchase refinement, untested here.

#### IN6 · `in_buy_follow_boss` — colleagues who buy just after the chief
- **Thesis:** When the CEO or CFO buys and others in the firm buy within days, information is passing down the hierarchy; the followers confirm that the chief's trade was not a gesture.
- **Origin:** Alldredge & Blank (2019, checked; the working-paper version reports that clustered trades following the CEO or CFO are the most profitable).
- **Type · horizon:** event · 1-3 months
- **Inputs:** EV_BUY events with roles and `td_first`.
- **Construction:** An event by a non-TOP INSIDE owner whose `td_first` is 0-5 sessions after the `td_first` of an EV_BUY event by a CEO or CFO of the same issuer. *x* = 1 at the later of the two `K`s. Score = `DEC(x, 40)`.
- **Variants:** (a) gap 0-2, 0-5, 0-10 sessions; (b) the reverse order (chief follows subordinates) as a contrast; (c) *H* = 20, 40, 80.
- **Predictions:** positive, above IN5 at the same count; doubt it if the reverse order is equally strong (then it is IN5).
- **Closest known factor / old idea:** IN5; adds order and rank.
- **Priority:** B.

#### IN7 · `in_buy_sequence` — month after month of buying
- **Thesis:** An insider with long-lived information buys repeatedly over months, and the price moves only when the sequence is over. The longer the sequence so far, the more durable the information.
- **Origin:** Biggerstaff, Cicero & Wintoki (2020, checked): sequences of trades carry larger abnormal returns than isolated trades, and they arrive after the sequence ends.
- **Type · horizon:** drift · 3-12 months
- **Inputs:** DP owner-months, known at their `K`.
- **Construction:** For each EV_BUY event, `seq` = the number of consecutive calendar months, ending with this one and allowing one empty month, in which the owner has a DP owner-month at the issuer. *x* = min(`seq`, 6) / 6. Score = `DEC(x, 80)`.
- **Variants:** (a) firm level: distinct months with any EV_BUY in the last 12 months (0-12), carried; (b) *H* = 40, 80, 160; (c) `seq` ≥ 3 indicator; (d) isolated events only (`seq` = 1) with *H* = 20, as the contrast.
- **Predictions:** positive, rising with `seq`; decay slower than IN1; doubt it if isolated purchases drift more than sequenced ones.
- **Closest known factor / old idea:** IN1; adds duration.
- **Priority:** B.

#### IN8 · `in_buy_average_up` — buying again at a higher price
- **Thesis:** An insider who buys more after the stock has already risen since their last purchase is not anchored on their old price: the news they hold is not yet in it. Buying again lower may only be averaging down.
- **Origin:** new.
- **Type · horizon:** drift · 1-3 months
- **Inputs:** DP owner-days and their `trans_date`s; `logp`.
- **Construction:** EV_BUY events whose owner has an earlier EV_BUY at the issuer with `td_last` 5 to 250 sessions before. `chg` = `logp(td_first of this event)` − `logp(td_last of the previous)`. *x* = 1 if `chg` > 0.05, else 0. Score = `DEC(x, 40)`.
- **Variants:** (a) threshold 0, 5%, 10%; (b) the averaging-down sleeve (`chg` < −5%) scored separately; (c) up minus down; (d) *H* = 20, 40, 80.
- **Predictions:** positive for averaging up, and above the averaging-down sleeve; doubt it if the two sleeves are equal, or if the up sleeve is no better than momentum-matched names.
- **Closest known factor / old idea:** momentum (the up sleeve are recent winners); adds the insider's repeat decision.
- **Priority:** B.

#### IN9 · `in_buy_urgency` — purchases that take a large share of the market's volume
- **Thesis:** An insider who buys a tenth of the day's volume, several days running, wants the position before something happens and accepts moving the price to get it.
- **Origin:** new; related to work on how insiders split orders (Lebedeva, Maug & Schneider, from memory).
- **Type · horizon:** drift · weeks
- **Inputs:** DP lines by `trans_date`; `volume` and `vwap` of the same sessions (same-day, as traded).
- **Construction:** For each EV_BUY event and each `trans_date` *d* in it, `part_d` = DP shares on *d* / `volume(d)`. `part` = the mean of `part_d`. *x* = √(min(`part`, 0.25) / 0.25) + 0.25 · min(`n_days` − 1, 4). Score = `DEC(x, 30)`.
- **Variants:** (a) `part` only; (b) `n_days` ≥ 3 indicator; (c) price paid against the day: mean of (`price` − `vwap(d)`) / `vwap(d)`, positive meaning the insider paid up; (d) *H* = 10, 30, 60.
- **Predictions:** positive; stronger in ranks 1,001-2,000; doubt it if returns from `K`+1 reverse (then the insider's own buying had lifted the price and nothing more).
- **Closest known factor / old idea:** IN1 variant (b) scales by average volume; this uses the trade days themselves and the number of days.
- **Priority:** B.

#### IN10 · `in_buy_dip` — a purchase after a sharp fall
- **Thesis:** After a sharp fall nobody knows whether it is news or noise. An insider who buys within days tells us the fall was overdone, and investors who sold are slow to come back.
- **Origin:** adapted from the contrarian-insider literature (Rozeff & Zaman 1998; Jenter 2005; both from memory).
- **Type · horizon:** reversal · weeks
- **Inputs:** EV_BUY events, `td_first`; `ar`, `σ63`.
- **Construction:** EV_BUY events with `dpV` ≥ $25,000 and `Z(td_first − 10, td_first − 1)` ≤ −2. *x* = min(−`Z`, 4) / 2. Score = `DEC(x, 20)`.
- **Variants:** (a) fall window 5, 10, 21 sessions; (b) threshold −1.5, −2, −3; (c) TOP only; (d) *H* = 10, 20, 40. Expect a 10-session fall with *H* = 20.
- **Predictions:** positive; stronger in the smaller half and for larger purchases; doubt it if the rebound is no larger than for equal falls with no insider purchase (compare with matched falls).
- **Closest known factor / old idea:** short-term reversal; the insider trade selects the falls that reverse.
- **Priority:** A. Two independent reasons point the same way.

#### IN11 · `in_buy_strength` — a purchase at or near the high
- **Thesis:** Insiders are contrarians by habit and are reluctant to buy near a 52-week high. One who buys there anyway is acting against habit, which takes stronger information.
- **Origin:** adapted from Lee & Piqueira (2019, checked): insiders anchor on the 52-week high, and their habitual trades around it do not predict returns. The thesis takes the trades that break the habit.
- **Type · horizon:** drift · 1-3 months
- **Inputs:** EV_BUY events; `logp`.
- **Construction:** EV_BUY events with `dpV` ≥ $25,000 and `logp(td_first)` ≥ (maximum of `logp` over the previous 252 sessions) − 0.05. *x* = `LB(dpV)`. Score = `DEC(x, 60)`.
- **Variants:** (a) within 5%, 10% of the high; (b) `Z(td_first − 63, td_first − 1)` ≥ 1.5 instead of the high; (c) *H* = 20, 60, 120.
- **Predictions:** positive, and above ordinary winners with no insider purchase; doubt it if it equals momentum-matched names.
- **Closest known factor / old idea:** 52-week-high momentum (George & Hwang 2004, from memory); adds the insider's decision.
- **Priority:** B.

#### IN12 · `in_below_insider_cost` — the stock now trades below what insiders paid
- **Thesis:** If insiders bought in size and the price has since fallen below their cost with no sign that they changed their minds, an outsider can buy the same view at a discount.
- **Origin:** new (a common practitioner rule).
- **Type · horizon:** reversal · 1-3 months
- **Inputs:** EV_BUY and EV_SELL events; `logp`.
- **Construction:** Over EV_BUY events with `K` in the last 126 sessions, `cost` = the `dpV`-weighted mean of `logp(td_last)`; require total `bps(dpV)` ≥ 1 and no EV_SELL event since the first of them. `disc` = `cost` − `logp(t−1)`. Score = min(max(`disc`, 0), 0.5); 0 when `disc` ≤ 0.
- **Variants:** (a) window 63, 126, 252; (b) `disc` / (`σ63` · √(sessions since the purchase)); (c) a two-sided version that keeps negative `disc`; (d) at least two buyers.
- **Predictions:** positive; stronger when a further purchase follows at the lower price; doubt it if names below insider cost keep falling (then insider purchases mark falling knives, and momentum wins).
- **Closest known factor / old idea:** reversal over one to three months; anchored on the insider's price, not on a fixed lookback.
- **Priority:** B.

#### IN13 · `in_buy_ignored` — purchases the market did not react to
- **Thesis:** If the price does not move on the day the filing becomes public, nobody acted on it, and the whole drift is still ahead.
- **Origin:** new; motivated by Rogers, Skinner & Zechman (2016, checked), who show that the reaction to insider filings depends on how they are disseminated.
- **Type · horizon:** drift · weeks
- **Inputs:** EV_BUY events; `ar[K]` (the first session in which the filing could move the price), usable from row `K`+1.
- **Construction:** EV_BUY events with `bps(dpV)` ≥ 1 or TOP. `react` = `ar[K]` / `σ63[K]`. *x* = 1 if `react` < 0.5, else 0. Score = `DEC(x, 30)` starting at row `K`+1.
- **Variants:** (a) continuous: *x* = `react`, clipped to ±3 (the opposite reading: a strong reaction continues); (b) two-day reaction `ar[K]` + `ar[K+1]`, starting at `K`+2; (c) thresholds 0, 0.5, 1; (d) *H* = 10, 30, 60.
- **Predictions:** positive for ignored purchases, and larger than for reacted ones; doubt it if drift rises with the first-day reaction (then variant (a) is the signal).
- **Closest known factor / old idea:** post-announcement drift conditioned on attention; old `dx_insider_buy_drift` ignored the reaction.
- **Priority:** B.

#### IN14 · `in_buy_prefiling_move` — how far the price moved between the trade and its disclosure
- **Thesis:** Between the trade and the filing the insider's information can leak into the price. A purchase disclosed with the price still where the insider bought has more left.
- **Origin:** new.
- **Type · horizon:** drift · weeks
- **Inputs:** EV_BUY events; `logp(td_last)` and `logp(K−1)`.
- **Construction:** `pre` = (`logp(K−1)` − `logp(td_last)`) / (`σ63[K]` · √max(sessions between, 1)), clipped to ±3. *x* = 1 − `pre`/3, floored at 0. Score = `DEC(x, 30)`.
- **Variants:** (a) only events with `delay` ≤ 2 (timely); (b) price against the price actually paid: ln(`px(K−1)`) − ln(value-weighted `price`), when no split falls between; (c) *H* = 10, 30, 60.
- **Predictions:** positive, falling with `pre`; doubt it if drift is larger after a pre-filing run-up (leak and momentum).
- **Closest known factor / old idea:** IN13 measures the reaction after disclosure; this measures the move before it.
- **Priority:** C. Small window, noisy.

#### IN15 · `in_buy_token` — small purchases for show after bad news
- **Thesis:** After a fall, a chief executive sometimes buys a token amount so that a press release can say "management is buying". A purchase that is trivial against their pay signals a wish to support the price, not a view.
- **Origin:** new.
- **Type · horizon:** event · 1-3 months
- **Inputs:** EV_BUY events by TOP; `PAY`; `ar`.
- **Construction:** EV_BUY events by TOP with `dpV` / max(`PAY`, $50,000) < 0.05 and `Z(td_first − 21, td_first − 1)` ≤ −1.5. *x* = −1. Score = `DEC(x, 40)`.
- **Variants:** (a) ratio cut 0.02, 0.05, 0.10; (b) without the prior-fall condition; (c) `delay` = 0 (filed the same day, to be seen).
- **Predictions:** negative, or at least clearly below IN10; doubt it if token purchases after falls do as well as large ones.
- **Closest known factor / old idea:** IN2 and IN10; this is their low end, with the opposite sign.
- **Priority:** C. A sharp test of whether size relative to pay matters.

#### IN16 · `in_buy_in_offering` — insiders who take part in the company's own share sale
- **Thesis:** Firms that sell shares tend to underperform. When several insiders buy in the offering at the offer price, they are betting with the new investors, which offsets the usual reading of an equity issue.
- **Origin:** new; related to Kahle (2000, from memory) on insider trading around new issues.
- **Type · horizon:** event · 1-3 months
- **Inputs:** non-derivative P lines by INSIDE; `high`, `low` of `trans_date`.
- **Construction:** An event when at least 2 INSIDE owners have P lines with the same `trans_date` and the same price (to the cent), with the price off-market (I2) or the combined value ≥ 3 × `dv63`; price not bad. *x* = ln(1 + number of owners). Score = `DEC(x, 60)` from the latest `K`.
- **Variants:** (a) at least 3 owners; (b) BLOCK owners included or scored apart; (c) *H* = 20, 60, 120.
- **Predictions:** positive against the issuers' usual drift; doubt it if these names underperform like other issuers (which needs the offerings calendar: cross-source).
- **Closest known factor / old idea:** net issuance (negative); this is the subset of issuers where insiders bought.
- **Priority:** C. Rare, and partly identified by price typos.

#### IN17 · `in_short_swing_wait` — trading as soon as the six-month rule allows
- **Thesis:** Section 16(b) makes an insider hand back any profit from a purchase and sale within six months. An insider who buys in the first weeks after their last sale ages past six months has been waiting to buy; one who sells just after a purchase ages past six months is taking a quick profit.
- **Origin:** new. Agrawal & Nasser (2012, checked) attribute the absence of active pre-takeover buying to the short-swing rule.
- **Type · horizon:** event · 1-3 months
- **Inputs:** P and S lines (any plan status, non-derivative) of each owner with `trans_date`s.
- **Construction:** `gap` = calendar days from the owner's latest opposite-direction open-market `trans_date` at the issuer to this trade's `td_first`. Purchase with 183 ≤ `gap` ≤ 215: *x* = +1. Discretionary sale with 183 ≤ `gap` ≤ 215: *x* = −1. Score = `DEC(x, 60)`.
- **Variants:** (a) upper bound 200, 215, 245; (b) the rare `gap` < 183 cases scored apart (the insider accepted the penalty or an exemption applies); (c) buy leg and sell leg separately.
- **Predictions:** positive for the buy leg, negative for the sell leg; doubt it if trades with a `gap` of 250-400 days do as well.
- **Closest known factor / old idea:** old `dx_insider_horizon` (insiders who trade both ways, 0.80); this isolates the timing the law forces on them.
- **Priority:** B. Few events, but a mechanism nobody seems to have used.

#### IN18 · `in_direction_switch` — a habitual seller buys, a habitual buyer sells
- **Thesis:** For an insider who has only ever sold, a purchase is the most unexpected trade possible; for one who has only bought, the first sale is.
- **Origin:** adapted from Akbas, Jiang & Koch (2020, checked): unexpected trades are the informed ones.
- **Type · horizon:** event · 1-3 months
- **Inputs:** P and S owner-months of each owner at the issuer over the previous 3 years.
- **Construction:** (i) EV_BUY with `dpV` ≥ $25,000 by an owner with at least 3 S owner-months (any plan status) and no P in the previous 3 years: *x* = +1. (ii) EV_SELL with `frac_sold` ≥ 0.1 by an owner with at least 2 P owner-months and no S in the previous 3 years: *x* = −1. Score = `DEC(x, 60)`.
- **Variants:** (a) history 2, 3, 5 years; (b) legs separately; (c) *H* = 30, 60, 120; (d) weight by `LB`.
- **Predictions:** positive for (i), negative for (ii), each above the plain purchase or sale signal per event; doubt it if switches are no stronger than same-direction trades.
- **Closest known factor / old idea:** old `dx_insider_horizon` scores every trade by how mixed the owner's past is; this takes the single switch by a one-way trader, the opposite population.
- **Priority:** B.

## B. Who trades

#### IN19 · `in_cfo_accounting_net` — the finance chief and the accountants
- **Thesis:** The CFO and the chief accounting officer see the numbers first and understand how much of this quarter was borrowed from the next. Their trades should say more about coming results than the CEO's, who also trades for show.
- **Origin:** Wang, Shin & Francis (2012), from memory: CFO purchases earn more than CEO purchases.
- **Type · horizon:** drift · 1-3 months
- **Inputs:** EV_BUY, EV_SELL events with title classes CFO and ACC.
- **Construction:** For owner-days of CFO or ACC owners: *x* = +`LB(dpV)` for purchases and −`LB(dsV)` · (0.5 + `frac_sold`) for discretionary sales. Score = `DEC(x, 60)`.
- **Variants:** (a) CFO only, ACC only; (b) the same score for CEO as the contrast; (c) CFO minus CEO when both traded within 63 sessions in opposite directions; (d) purchases only, sales only.
- **Predictions:** positive; above the CEO version, most for sales; doubt it if CEO trades are as informative.
- **Closest known factor / old idea:** the old library filtered on "CEO/CFO" together; it did not separate them or use accounting officers.
- **Priority:** B.

#### IN20 · `in_science_officer` — the people who know the pipeline
- **Thesis:** In research-driven firms the chief medical, scientific or technology officer knows how the trial or the product is going long before a result is announced.
- **Origin:** adapted from Aboody & Lev (2000), from memory: insider gains are larger in R&D-intensive firms.
- **Type · horizon:** drift · 1-3 months
- **Inputs:** EV_BUY, EV_SELL events with class SCI; `sic2`.
- **Construction:** Issuers with `sic2` in {28, 35, 36, 38, 73, 87}. For SCI owners: *x* = +`LB(dpV)` for purchases, −(0.5 + `frac_sold`) for discretionary sales with `frac_sold` ≥ 0.1. Score = `DEC(x, 60)`.
- **Variants:** (a) `sic2` 28 only (drugs); (b) all industries; (c) *H* = 30, 60, 120; (d) sales only.
- **Predictions:** positive; strongest in `sic2` 28 and in the smaller half; doubt it if SCI trades are no better than other officers' in the same firms.
- **Closest known factor / old idea:** none in the old library.
- **Priority:** B.

#### IN21 · `in_sales_division_heads` — the people who see the order book
- **Thesis:** Heads of sales and of divisions see bookings week by week. Their information is short-lived: it is about the current quarter and is public at the next release.
- **Origin:** new.
- **Type · horizon:** drift · weeks
- **Inputs:** EV_BUY, EV_SELL events with classes SALES and DIV.
- **Construction:** For SALES or DIV owners who are not TOP: *x* = +`LB(dpV)` for purchases, −(0.5 + `frac_sold`) for discretionary sales with `frac_sold` ≥ 0.1. Score = `DEC(x, 30)`.
- **Variants:** (a) SALES only, DIV only; (b) *H* = 15, 30, 60; (c) trades in the last third of the usual window only (I11).
- **Predictions:** positive, decaying faster than IN19; doubt it if the decay matches that of top officers' trades.
- **Closest known factor / old idea:** none.
- **Priority:** B. Depends on the title mapping.

#### IN22 · `in_legal_officer_sales` — the general counsel sells
- **Thesis:** The general counsel knows about investigations and lawsuits before they are disclosed, and is the person who clears everyone else's trades. A general counsel who sells a large part of their own stake outside a plan has cleared themselves.
- **Origin:** adapted from Jagolinzer, Larcker & Taylor (2011), from memory: trades are less informed where the general counsel must approve them.
- **Type · horizon:** drift · 3-12 months
- **Inputs:** EV_SELL, EV_BUY events with class LEGAL.
- **Construction:** For LEGAL owners: *x* = −(0.5 + `frac_sold`) for discretionary sales with `frac_sold` ≥ 0.15; +1 for EV_BUY with `dpV` ≥ $25,000. Score = `DEC(x, 120)`.
- **Variants:** (a) *H* = 60, 120, 250; (b) sales only; (c) `frac_sold` floor 0.1, 0.15, 0.3.
- **Predictions:** negative after sales, slow; doubt it if no different from OTHER_OFF sales.
- **Closest known factor / old idea:** none.
- **Priority:** C. Few events; a long horizon.

#### IN23 · `in_outside_director_buys` — outside directors who buy real size
- **Thesis:** Outside directors see the board papers but are not watched like the CEO. Most of their purchases are top-ups to meet ownership guidelines; a purchase worth more than a year's director pay, by someone who sits on several boards and buys only this one, is a choice among the companies they know.
- **Origin:** Ravina & Sapienza (2010), from memory: independent directors earn positive abnormal returns on purchases.
- **Type · horizon:** drift · 1-3 months
- **Inputs:** EV_BUY events by ODIR; `PAY`; `OW` for the director's other boards.
- **Construction:** EV_BUY by ODIR with `dpV` / max(`PAY`, $50,000) ≥ 1. `boards` = distinct in-universe issuers where the owner is in ROSTER. *x* = 1 + 0.5 · min(`boards` − 1, 2), if the owner has no EV_BUY at another issuer in the previous 63 sessions; else 1. Score = `DEC(x, 60)`.
- **Variants:** (a) ratio floor 0.5, 1, 2; (b) without the boards weight; (c) *H* = 30, 60, 120.
- **Predictions:** positive; stronger in the smaller half; doubt it if sub-threshold director purchases do as well.
- **Closest known factor / old idea:** IN2 restricted to directors, plus the choice among boards.
- **Priority:** B.

#### IN24 · `in_block_accumulation` — a 10% holder keeps buying
- **Thesis:** A holder already above 10% who adds in the open market accepts illiquidity and short-swing limits to own more. It can precede a bid for control or a campaign, and their buying supports the price meanwhile.
- **Origin:** new as a signal; Seyhun (1986, from memory) found large shareholders' trades the least informative, so this is a doubtful but testable case.
- **Type · horizon:** drift · 3-12 months
- **Inputs:** non-derivative P lines by BLOCK owners, on-market prices.
- **Construction:** `acc` = Σ value of on-market P lines by BLOCK owners with `K` in the last 126 sessions / `mcap`. Score = min(`acc`, 0.05) / 0.05, when at least 2 distinct owner-months are present.
- **Variants:** (a) window 63, 126, 252; (b) ENTITY only, PERSON only; (c) one owner-month allowed; (d) net of the same owners' S.
- **Predictions:** positive; stronger in the smaller half; doubt it if flat (as Seyhun suggests) or positive only in the purchase months (price pressure).
- **Closest known factor / old idea:** 13D accumulation (institutional-holdings cluster); Form 4 gives the dates and sizes after the 10% line.
- **Priority:** C.

## C. Sales, plans and what is routine

#### IN25 · `in_sell_abnormal_breadth` — more, or fewer, sellers than this firm usually has at this time of year
- **Thesis:** In a firm that pays in stock, insiders sell all the time, and a count of sellers mostly measures pay practice. What carries information is the difference from the firm's own norm for the season: more sellers than usual is bad news, fewer than usual is good news.
- **Origin:** new construction; joins Cohen, Malloy & Pomorski (2012, from memory) and Hong & Li (2019, checked).
- **Type · horizon:** drift · 1-3 months
- **Inputs:** EV_SELL events; `SEAS` (I13).
- **Construction:** `NS(t)` = distinct owners with an EV_SELL event with `K` in the last 63 sessions. `b` = `SEAS(NS)`. Score = −(`NS` − `b`) / √(`b` + 1). **Carried** for every issuer with at least 2 years of Form 4 history.
- **Variants:** (a) window 21, 63, 126; (b) value: Σ `dsV`/`mcap` against its seasonal baseline; (c) the excess side only (max(`NS` − `b`, 0)) and the shortfall side only, separately; (d) TOP only; (e) all S lines except VLINK (plans included).
- **Predictions:** positive (the score is high when sellers are fewer than usual); stronger in industries where selling is routine (`sic2` 73, 36, 28, 38); doubt it if the raw count `NS` does as well as the abnormal count, or if only one side works.
- **Closest known factor / old idea:** old `dx_insider_sell_cluster` (several officers each selling ≥ 20% of a holding, 0.94) and `dx_insider_silence` (calendar-month routine sellers who stop, 0.84). One firm-relative, seasonal baseline covers both without thresholds.
- **Priority:** A. Builds directly on the two strongest old results.

#### IN26 · `in_sell_first_time` — the first sale by someone who never sold
- **Thesis:** An insider who has held everything for years and now sells a real part of it has changed their mind about something.
- **Origin:** new.
- **Type · horizon:** event · 1-3 months
- **Inputs:** all S lines of the owner at the issuer since 2006; `tenure`; EV_SELL.
- **Construction:** EV_SELL events with `frac_sold` ≥ 0.1, `tenure` ≥ 1,095 days, and no earlier S line (any plan status, VLINK excluded) by the owner at the issuer. *x* = −1 (−2 for TOP). Score = `DEC(x, 60)`.
- **Variants:** (a) tenure 2, 3, 5 years; (b) `frac_sold` floor 0.05, 0.1, 0.25; (c) "first in 3 years"; (d) *H* = 30, 60, 120.
- **Predictions:** negative; stronger for OFF; doubt it if repeat sellers' sales are as negative.
- **Closest known factor / old idea:** mirror of IN4.
- **Priority:** B.

#### IN27 · `in_stake_depletion` — how much of their stakes insiders sold over the year
- **Thesis:** No single sale need be dramatic for insiders, as a group, to have sold a third of what they owned in a year. The slow total is invisible in event studies of single filings.
- **Origin:** adapted from Scott & Xu (2004, checked) on sales as a share of holdings; the 12-month, firm-level sum is new.
- **Type · horizon:** drift · 3-12 months
- **Inputs:** S lines except VLINK (plan sales included); `STAKE`.
- **Construction:** For each owner in ROSTER: `sold12` = split-adjusted shares sold with `K` in the last 252 sessions. `DEP` = Σ `sold12` / Σ (`STAKE(o, t)` + `sold12`), sums over ROSTER owners with a valid `STAKE`. Score = −`DEP`. **Carried**; issuers with an empty ROSTER get no score.
- **Variants:** (a) window 126, 252, 504; (b) equal-weighted mean of each owner's ratio; (c) TOP only; (d) non-PLAN sales only; (e) `DEP` minus its own 3-year mean.
- **Predictions:** positive (low depletion outperforms); stronger for TOP and for non-plan sales; doubt it if plan and non-plan depletion predict equally (then it is supply, not information) or if nothing remains after removing the last 63 sessions of sales.
- **Closest known factor / old idea:** old sell cluster (2-month event). This is the slow, cumulative version.
- **Priority:** A. A different horizon on the library's best theme.

#### IN28 · `in_sell_full_exit` — an active officer or director sells almost everything
- **Thesis:** Selling 5% of a stake is housekeeping. Selling nearly all of it while still in office is a statement.
- **Origin:** new; the size effect is Scott & Xu (2004, checked).
- **Type · horizon:** event · 1-3 months
- **Inputs:** S lines except VLINK; `STAKE` before and after; `not_subject_sec16`.
- **Construction:** Owner-days of PERSON INSIDE where `STAKE` after the trade ≤ 20% of `STAKE` before, the stake before was worth ≥ $250,000, and the filing is not flagged `not_subject_sec16`. *x* = −1 (−2 for TOP). Score = `DEC(x, 80)`.
- **Variants:** (a) remaining stake ≤ 10%, 20%, 35%; (b) non-PLAN only; (c) cumulative over 63 sessions instead of one owner-day; (d) *H* = 40, 80, 160.
- **Predictions:** negative; stronger for OFF than ODIR; doubt it if exits under plans are as negative as discretionary ones.
- **Closest known factor / old idea:** old sell cluster needs several sellers above 20%; this needs one, near 100%.
- **Priority:** B.

#### IN29 · `in_net_equity_flow` — do insiders sell more than they are given?
- **Thesis:** An executive paid mostly in stock must sell some. The honest baseline for sales is the stock received: insiders who sell less than their grants are still accumulating, and those who sell more are running their stake down.
- **Origin:** new.
- **Type · horizon:** drift · 3-12 months
- **Inputs:** S and P lines; `GRANTV` (I8).
- **Construction:** Over the last 504 sessions and ROSTER owners: `out` = Σ value of S lines (VLINK excluded) − Σ `buyV`; `in` = Σ `GRANTV`. `NEF` = `out` / (`in` + 0.0005 · `mcap`). Score = −(cross-sectional rank of `NEF`), over issuers with `in` > 0. **Carried.**
- **Variants:** (a) window 252, 504, 756; (b) TOP only; (c) option value factor 0.25, 0.35, 0.5; (d) indicator `NEF` > 1.
- **Predictions:** positive (low `NEF` outperforms); stronger where stock pay is heavy; doubt it if it adds nothing to IN27.
- **Closest known factor / old idea:** net purchase ratio (Lakonishok & Lee 2001), which treats every sale as negative. Here grants set the zero point.
- **Priority:** B.

#### IN30 · `in_sell_off_plan` — a plan seller sells outside the plan
- **Thesis:** An insider with a plan has already arranged their diversification. A further sale outside it is a second decision, taken with current knowledge.
- **Origin:** new; background in Jagolinzer (2009, checked).
- **Type · horizon:** event · 1-3 months
- **Inputs:** S lines with `plan_fn` / `aff10b5one`; owner history.
- **Construction:** EV_SELL events (non-PLAN by definition) by owners with at least 3 PLAN sale owner-months in the previous 24 months, where `dsV` ≥ 0.5 × the owner's median PLAN owner-month value. *x* = −(0.5 + `frac_sold`). Score = `DEC(x, 60)`.
- **Variants:** (a) history 12, 24 months; (b) size ratio 0.25, 0.5, 1; (c) from April 2023 require `aff10b5one` = false as well (a cleaner flag); (d) *H* = 30, 60, 120.
- **Predictions:** negative, above ordinary discretionary sales per event; doubt it if no different from other EV_SELL events.
- **Closest known factor / old idea:** old `dx_insider_plan_redflag` (0.33; median 0.04) looked at patterns inside plans; this looks at stepping outside one.
- **Priority:** B. The `plan_fn` text match is the weak point.

#### IN31 · `in_plan_start` — the first sale of a new plan
- **Thesis:** Plans are adopted when insiders think the price is good, and the first plan sale shows that months of supply are coming.
- **Origin:** Jagolinzer (2009, checked): plan sales follow good performance and precede poor performance.
- **Type · horizon:** drift · 3-12 months
- **Inputs:** PLAN sale lines; owner history; `STAKE`.
- **Construction:** A PLAN sale owner-day whose owner has no PLAN sale at the issuer in the previous 270 days. *x* = −1 (−2 for TOP). Score = `DEC(x, 120)`.
- **Variants:** (a) quiet period 180, 270, 365 days; (b) several owners starting within 63 sessions (count); (c) weight by the first sale's `frac_sold`; (d) *H* = 60, 120, 250.
- **Predictions:** negative, slow; stronger when several insiders start together; doubt it if flat after controlling for the prior 6-month return.
- **Closest known factor / old idea:** long-run reversal after run-ups; adds the adoption decision.
- **Priority:** B.

#### IN32 · `in_plan_stop` — a plan seller stops although the price is still good
- **Thesis:** Stopping or not renewing a plan is the one legal way to act on good news: no trade is made, so nothing is reported. A monthly seller who goes quiet while the price is still above the plan's selling prices is choosing to keep the stock.
- **Origin:** adapted from Hong & Li (2019, checked) and Agrawal & Nasser (2012, checked: insiders profit passively by not selling).
- **Type · horizon:** event · 1-3 months
- **Inputs:** PLAN sale owner-months with their `trans_date`s and `K`s; `STAKE`; `logp`.
- **Construction:** An owner is a *plan runner* at month *m* if they have PLAN sale owner-months in at least 4 of the 5 months before *m*. Check date `D` = the 8th session of month *m*+1. Event at `D` if (i) no S line by the owner with `trans_date` in *m* is known by `D`; (ii) the owner is in ROSTER and `STAKE` ≥ 25% of its level 6 months earlier (the plan did not run out of shares); (iii) `logp(D−1)` ≥ the lowest `logp` on the plan's sale dates in the previous 6 months (a price limit did not pause it). *x* = +1 per owner (TOP 2). Score = `DEC(x, 60)`.
- **Variants:** (a) cadence 3 of 4, 4 of 5, 6 of 6 months; (b) without condition (iii); (c) quarterly cadence (sales in each of the last 4 quarters, then none by the 8th session after the quarter); (d) *H* = 30, 60, 120.
- **Predictions:** positive; stronger with condition (iii) and for TOP; doubt it if stops with the price below the plan's range (failing (iii)) do as well, since those are mechanical.
- **Closest known factor / old idea:** old `dx_insider_silence` defines routine by the same calendar month in three past years. This uses the plan's monthly cadence, reacts within weeks, and screens out exhausted and price-limited plans.
- **Priority:** A. Extends the second-best old result with the screens it lacked.

#### IN33 · `in_plan_size_jump` — a plan sale far larger than the plan's usual clip
- **Thesis:** Plans sell in regular clips. A clip several times the usual size means the plan was replaced by a larger one, or price-triggered tranches fired; the first reflects a decision made a few months earlier with private information.
- **Origin:** adapted from Larcker, Lynch, Quinn, Tayan & Taylor (2021, from memory) on plan red flags.
- **Type · horizon:** event · 1-3 months
- **Inputs:** PLAN sale owner-months (value).
- **Construction:** A PLAN owner-month with value ≥ 3 × the owner's median PLAN owner-month value over the previous 18 months (at least 4 months). *x* = −1 at the month's last `K`. Score = `DEC(x, 60)`.
- **Variants:** (a) multiple 2, 3, 5; (b) only when `logp` is not at a 126-session high (excludes price-triggered tranches); (c) share-based instead of value-based.
- **Predictions:** negative; doubt it if the effect is confined to names at new highs (then it is a limit-price artefact).
- **Closest known factor / old idea:** old `dx_insider_plan_redflag`; one specific, dated pattern.
- **Priority:** C.

#### IN34 · `in_sell_price_context` — selling into weakness against selling into strength
- **Thesis:** Insiders habitually sell after rises, and those sales say little. A discretionary sale after the stock has already fallen goes against the habit and against the wish to wait for a better price.
- **Origin:** adapted from Lee & Piqueira (2019, checked) and Kallunki, Nilsson & Hellström (2009, checked: insiders hold on to losers).
- **Type · horizon:** drift · 1-3 months
- **Inputs:** EV_SELL events; `ar`, `logp`.
- **Construction:** `ctx` = `Z(td_first − 63, td_first − 1)`. *x* = −1.5 if `ctx` < −1; −1 if −1 ≤ `ctx` ≤ 1; −0.5 if `ctx` > 1; each times (0.5 + `frac_sold`). Score = `DEC(x, 60)`.
- **Variants:** (a) the weakness sleeve alone (`ctx` < −1); (b) context = within 15% of the 252-session low of `logp`; (c) lookback 21, 63, 126; (d) the strength sleeve alone as the contrast.
- **Predictions:** negative, most for the weakness sleeve; doubt it if sales after run-ups predict as well as sales after falls.
- **Closest known factor / old idea:** momentum (the weakness sleeve are losers); adds the insider's decision to sell low.
- **Priority:** B.

#### IN35 · `in_no_sell_into_strength` — the price is up, the window is open, and the usual sellers are absent
- **Thesis:** In a firm whose insiders reliably sell into strength, a strong run-up followed by an open window with no sales means they expect more. Investors do not notice the absence of a filing.
- **Origin:** adapted from Hong & Li (2019, checked) and Agrawal & Nasser (2012, checked); the price condition and firm-level form are new.
- **Type · horizon:** event · 1-3 months
- **Inputs:** S lines except VLINK; `SEAS`; I11 window; `ar`.
- **Construction:** At *t*, all of: (i) *habitual*: the issuer had at least 3 distinct selling owners in each of the previous 3 years; (ii) *strength*: `Z(t−63, t−1)` ≥ 1.5; (iii) *opportunity*: the issuer's `WINSTART` for the current quarter fell 10 to 40 sessions before *t* (if I11 is unavailable: at least 30 sessions have passed since (ii) first held); (iv) *silence*: no S line (VLINK excluded) by PERSON INSIDE with `K` in the last 40 sessions. Score = +1 while all hold, for at most 40 sessions, ending at the first sale.
- **Variants:** (a) strength 1, 1.5, 2, or `logp` within 3% of the 252-session high; (b) silence relative: `NS` ≤ 0.25 × `SEAS(NS)`; (c) non-PLAN sales only in (iv); (d) hold 20, 40, 60.
- **Predictions:** positive; stronger in high-selling industries and for names with many roster members; doubt it if equal to momentum-matched names with normal selling.
- **Closest known factor / old idea:** momentum, and old `dx_insider_silence`. The silence is conditioned on the moment when selling would be most expected.
- **Priority:** A. A sharp version of the silence result.

#### IN36 · `in_drought_after_heavy_selling` — heavy selling long ago, none lately
- **Thesis:** Insiders with bad news sell early and then must stop, because trading close to the news is dangerous. Heavy selling some months back followed by a drought can therefore precede a large fall.
- **Origin:** Marin & Olivier (2008, checked): insiders' sales peak many months before a large drop.
- **Type · horizon:** drift · 3-12 months
- **Inputs:** EV_SELL values; `mcap`.
- **Construction:** `far` = Σ `dsV`/`mcap` over events with `K` in *t*−504 … *t*−127; `near` = the same over *t*−126 … *t*. Event state when `far` is in the top quintile of the cross-section and `near` ≤ 0.1 × `far` · (126/378). Score = −1 in that state.
- **Variants:** (a) split point 63, 126, 189 sessions; (b) continuous: −rank(`far`) · 1[`near` = 0]; (c) TOP only.
- **Predictions:** negative, with fat left tails more than a lower mean; **this is the opposite sign to IN25 and IN35 on overlapping names**, so the test decides between two published readings of silence; doubt it if the state outperforms.
- **Closest known factor / old idea:** old `dx_insider_silence` (positive). Kept because the two papers disagree and the data can settle it.
- **Priority:** C.

#### IN37 · `in_sell_sequence` — month after month of discretionary selling
- **Thesis:** As with purchases, an insider with durable bad news sells over several months, and the fall comes when they are done.
- **Origin:** Biggerstaff, Cicero & Wintoki (2020, checked): sale sequences are followed by returns about twice as negative as isolated sales.
- **Type · horizon:** drift · 3-12 months
- **Inputs:** DS owner-months.
- **Construction:** For each EV_SELL event, `seq` = consecutive calendar months (one empty month allowed) with a DS owner-month by the owner at the issuer, ending with this one. *x* = −min(`seq`, 6)/6 · (0.5 + `frac_sold`). Score = `DEC(x, 80)`.
- **Variants:** (a) `seq` ≥ 3 indicator; (b) isolated sales (`seq` = 1) alone, *H* = 20; (c) *H* = 40, 80, 160; (d) a sequence that has just ended: no DS in the month after `seq` ≥ 3, scored −1 from the 8th session of the following month.
- **Predictions:** negative, rising with `seq`; variant (d) tests the paper's timing claim directly; doubt it if isolated sales are as negative.
- **Closest known factor / old idea:** IN27 is the firm-level sum; this is the owner-level pattern.
- **Priority:** B.

#### IN38 · `in_block_exit_overhang` — a large holder is selling down: how much is left?
- **Thesis:** When a fund that owns a large block starts selling, the market expects the rest to follow, and that expectation weighs on the price until the block is gone. The sign depends on what remains: a large remainder is an overhang, a completed exit removes one.
- **Origin:** adapted from Field & Hanka (2001) on lock-up expiries, from memory.
- **Type · horizon:** event · 1-3 months
- **Inputs:** S lines by BLOCK ENTITY owners, `shares_after`; `mcap`, `dv63`.
- **Construction:** BLOCK ENTITY owner-days with `sellV` ≥ max(3 × `dv63`, 0.5% of `mcap`). `rem` = `after` × `px(K−1)` / `mcap`. *x* = −1 if `rem` ≥ 5%; +1 if `rem` < 1% and the owner held ≥ 5% a year earlier; else 0. Score = `DEC(x, 40)`.
- **Variants:** (a) `rem` cuts (3%, 1%), (5%, 1%), (10%, 2%); (b) the pressure reading alone: +1 for every such sale when `CAR(td_first − 5, K − 1)` < 0, *H* = 20; (c) *H* = 20, 40, 80.
- **Predictions:** negative with a large remainder, positive after a completed exit; doubt it if both legs have the same sign.
- **Closest known factor / old idea:** none in the old library (it dropped pure 10% holders).
- **Priority:** B.

#### IN39 · `in_sponsor_distribution` — a fund hands its shares to its own investors
- **Thesis:** When a venture or buyout fund distributes shares in kind, hundreds of recipients who never chose the stock sell it over the following weeks, and funds choose the moment.
- **Origin:** Gompers & Lerner (1998, checked): distributions come after run-ups, trigger an immediate fall, and returns stay negative for months.
- **Type · horizon:** event · weeks
- **Inputs:** non-derivative lines with `code` J, `acq_disp` D, by BLOCK ENTITY owners (or ODIR filing jointly with an ENTITY), `price` null or 0; `mcap`.
- **Construction:** Owner-days where such lines total ≥ 0.5% of `mcap` (`shares` × `px(K−1)`). *x* = −min(that share / 2%, 1). Score = `DEC(x, 40)`.
- **Variants:** (a) floor 0.25%, 0.5%, 1%; (b) *H* = 10, 40, 80; (c) `code` G by ENTITY owners included; (d) only after `Z(K−63, K−1)` ≥ 1.
- **Predictions:** negative; stronger in the smaller half and for firms listed less than 3 years; doubt it if flat from `K` (the fall may be over before the Form 4, which is due two days after the distribution).
- **Closest known factor / old idea:** none.
- **Priority:** B.

#### IN40 · `in_single_name_selling` — an owner of many stakes sells only this one
- **Thesis:** A fund or a multi-board director selling across all their holdings needs cash. One who sells a single name and keeps the rest has made a choice about that company.
- **Origin:** new; related to "Is 'Not Trading' Informative? Evidence from Corporate Insiders' Portfolios" (Financial Analysts Journal 2022; title seen in search, not read).
- **Type · horizon:** relative value · 1-3 months
- **Inputs:** `OW` for each owner's issuers; S and P lines per issuer.
- **Construction:** Owners in ROSTER (or BLOCK with a filing in the last 2 years) at 3 or more in-universe issuers. For an owner selling at issuer *i* (owner-day with `sellV` > 0, VLINK excluded): `breadth` = the share of the owner's other issuers at which they have an S line with `trans_date` within ±30 days, known by *t*. Evaluate at `K` + 10 sessions. *x* = −1 if `breadth` ≤ 1/3; +0.5 if `breadth` ≥ 2/3; else 0. Score = `DEC(x, 60)`.
- **Variants:** (a) evaluate at `K`, `K`+10, `K`+20; (b) ENTITY and PERSON separately; (c) the negative leg alone; (d) mirror for purchases (+1 for a single-name purchase).
- **Predictions:** negative for single-name sales, weakly positive for portfolio-wide ones; doubt it if the two legs are equal.
- **Closest known factor / old idea:** none.
- **Priority:** B.

#### IN41 · `in_sell_small_wealth` — sales by the insiders with the least at stake
- **Thesis:** A founder worth billions sells for many reasons. An insider with a modest stake gains proportionally more from timing a sale well and is watched less.
- **Origin:** Kallunki, Kallunki, Nilsson & Puhakka (2018, checked): less wealthy insiders time their sales before price declines more than wealthy ones.
- **Type · horizon:** drift · 1-3 months
- **Inputs:** EV_SELL events; `STAKEV`; the owner's sale proceeds over 3 years.
- **Construction:** `W(o)` = `STAKEV` before the sale + Σ `sellV` over the previous 756 sessions. EV_SELL events with `frac_sold` ≥ 0.1 by owners whose `W` is below the median `W` of the issuer's ROSTER. *x* = −(0.5 + `frac_sold`). Score = `DEC(x, 60)`.
- **Variants:** (a) the above-median sleeve as the contrast; (b) absolute cut `W` < $2M; (c) *H* = 30, 60, 120.
- **Predictions:** negative, and more so than the above-median sleeve; doubt it if the wealthy sleeve is as negative.
- **Closest known factor / old idea:** old sell cluster; adds who the seller is.
- **Priority:** C. Wealth is poorly measured here.

#### IN42 · `in_sell_token_fraction` — small sales that leave the stake almost intact
- **Thesis:** An insider who needs cash and sells 2% of a large stake has, in effect, decided to keep 98% at this price. Such sales have been found to be followed by good returns.
- **Origin:** Scott & Xu (2004, checked): small sales that are a small percentage of holdings are followed by positive abnormal returns.
- **Type · horizon:** drift · 3-12 months
- **Inputs:** S lines except VLINK; `STAKE`.
- **Construction:** Using `DEP` of IN27 over 126 sessions: score = +1 if 0 < `DEP` ≤ 0.02 with at least 2 selling owners; 0 otherwise.
- **Variants:** (a) cut 1%, 2%, 5%; (b) one seller allowed; (c) window 126, 252.
- **Predictions:** positive, and above firms with no insider sales at all; doubt it if token sellers do no better than non-sellers (then IN27 is simply monotonic).
- **Closest known factor / old idea:** the low end of IN27; a claim that the relation is not monotonic.
- **Priority:** C.

#### IN43 · `in_early_exercise_sell` — exercising options years early and selling at once
- **Thesis:** Exercising an option years before expiry throws away its time value. An insider does it, and sells the shares, when they think the price will not be higher later.
- **Origin:** Carpenter & Remmers (2001) and Brooks, Chance & Cline (2012), both from memory.
- **Type · horizon:** drift · 3-12 months
- **Inputs:** option exercise lines (I10) and the same owner's S lines within 3 days.
- **Construction:** Exercises with `life_left` ≥ 1 year where the owner's S lines within 3 calendar days cover ≥ 80% of the exercised shares. *x* = −(min(`life_left`, 5)/5) · (1 + 1[`mny` < 0.5]). Score = `DEC(x, 80)` from the later `K`.
- **Variants:** (a) `life_left` floor 1, 2, 3 years; (b) `life_left` minus the owner's own mean `life_left` at earlier exercises (earlier than their habit; at least 3 past exercises); (c) OFF only; (d) non-PLAN only.
- **Predictions:** negative; stronger at low moneyness and outside plans; doubt it if exercises close to expiry (`life_left` < 0.5) followed by sale are as negative.
- **Closest known factor / old idea:** old `dx_insider_exercise_hold` (0.63) tested the opposite branch, exercise and keep.
- **Priority:** B.

#### IN44 · `in_forced_sale_control` — sales nobody chose, as a control
- **Thesis:** Sales to cover tax at vesting, and exercise-and-sell of options about to expire, carry no view. If they predict returns as well as discretionary sales, then "insider selling" is a calendar or price-pressure effect and the other sale theses should be doubted.
- **Origin:** new as a test; the brief asks for a control group.
- **Type · horizon:** event · weeks
- **Inputs:** VLINK sales, F lines, XLINK sales with `life_left` < 0.25.
- **Construction:** `forced(t)` = Σ over the last 21 sessions of (VLINK sale value + XLINK sale value with `life_left` < 0.25 + F shares × `px`) / `mcap`. Score A = −`forced` (the same sign convention as the discretionary theses). Score B = (variant (b) of IN25, standardised) − (the same construction on forced sales, standardised).
- **Variants:** (a) window 10, 21, 63; (b) scale by `dv63` (the pressure reading, expected sign positive after the supply has passed); (c) components separately.
- **Predictions:** Score A about zero; Score B positive; doubt the sale theses if Score A is as strong as IN25.
- **Closest known factor / old idea:** none; a placebo.
- **Priority:** B. Cheap, and it disciplines the whole section.

#### IN45 · `in_late_window_trades` — trades late in the firm's trading window
- **Thesis:** Just after results, insiders know little that the market does not. By the last weeks of the window, most of the next quarter has happened. Late trades should be better informed about the coming release.
- **Origin:** adapted from Huddart, Ke & Shi (2007), from memory, on trading around filings.
- **Type · horizon:** drift · weeks
- **Inputs:** EV_BUY, EV_SELL events; I11.
- **Construction:** For events with a valid I11 window: `pos` = (`q_day(td_last)` − `WINSTART`) / max(`WINEND` − `WINSTART`, 5), clipped to [0, 1.5]. *x* = sign · (0.5 + `pos`) · (`LB(dpV)` for purchases; 0.5 + `frac_sold` for sales). Score = `DEC(x, 40)`.
- **Variants:** (a) the last third only (`pos` ≥ 0.67) and the first third only; (b) *H* = 20, 40, 60; (c) purchases and sales separately.
- **Predictions:** same sign as the trade, larger late than early; doubt it if early-window trades are as informative.
- **Closest known factor / old idea:** old `dx_insider_trait` used earnings dates; this needs only Form 4 history (the exact version is under cross-source ideas).
- **Priority:** B.

#### IN46 · `in_out_of_window_trades` — trades when the firm's insiders normally cannot trade
- **Thesis:** A trade on a date when this firm's insiders almost never trade needed special clearance or a special reason. Purchases cleared during a blackout are rare enough to be deliberate.
- **Origin:** adapted from Bettis, Coles & Lemmon (2000), from memory; Franco, Ittner & Urcan (2017, checked) find abnormal returns on directors' equity deferrals, many made in blackout periods.
- **Type · horizon:** event · weeks
- **Inputs:** EV_BUY, EV_SELL events; I11.
- **Construction:** Events flagged `OUT_OF_WINDOW`. *x* = +`LB(dpV)` for purchases; −(0.5 + `frac_sold`) for sales. Score = `DEC(x, 40)`.
- **Variants:** (a) density cut 0.1, 0.25, 0.5 × uniform; (b) purchases only; (c) *H* = 20, 40, 80.
- **Predictions:** positive for purchases, negative for sales, each above in-window trades; doubt it if no different from in-window trades (then the window proxy is too noisy).
- **Closest known factor / old idea:** none.
- **Priority:** B.

#### IN47 · `in_sell_at_loss` — an insider sells below what they paid
- **Thesis:** People hate to realise a loss, insiders included. One who bought in the open market and now sells well below that price has given up on their own thesis.
- **Origin:** adapted from Kallunki, Nilsson & Hellström (2009, checked): insiders show the disposition effect.
- **Type · horizon:** event · 1-3 months
- **Inputs:** EV_SELL events; the same owner's EV_BUY events in the previous 3 years; `logp`.
- **Construction:** EV_SELL events whose owner has EV_BUY events at the issuer in the previous 756 sessions, with `logp(td_first of the sale)` < (`dpV`-weighted mean of `logp(td_last)` of those purchases) − 0.10. *x* = −1. Score = `DEC(x, 60)`.
- **Variants:** (a) loss cut 5%, 10%, 25%; (b) December `trans_date`s scored apart (tax-loss selling, expected weaker); (c) *H* = 30, 60, 120.
- **Predictions:** negative; weaker in December; doubt it if these names rebound (capitulation at the low).
- **Closest known factor / old idea:** none.
- **Priority:** B. Rare.

#### IN48 · `in_lower_rank_selling` — the ranks below the top are selling
- **Thesis:** Chief executives know their sales are headlines and hold back. Vice presidents and division heads know much of the same and are watched by nobody.
- **Origin:** new; the opposite of the usual "follow the CEO" rule (Seyhun 1986, from memory).
- **Type · horizon:** drift · 1-3 months
- **Inputs:** EV_SELL events by OFF not in TOP; `SEAS`.
- **Construction:** `NSL` = distinct non-TOP OFF owners with EV_SELL in the last 63 sessions; score = −(`NSL` − `SEAS(NSL)`) / √(`SEAS(NSL)` + 1), set to 0 unless no TOP owner has an S line (VLINK excluded) in the same 63 sessions.
- **Variants:** (a) without the TOP-silent condition; (b) TOP-only breadth as the contrast; (c) window 21, 63, 126.
- **Predictions:** positive score = fewer lower-rank sellers than usual outperform; lower-rank excess selling is at least as negative as top-rank; doubt it if only TOP sales matter.
- **Closest known factor / old idea:** IN25 split by rank.
- **Priority:** C.

#### IN49 · `in_former_insider_sales` — the last trades of people who have left
- **Thesis:** Someone who has just left knows the firm's next two quarters and is free of trading windows and appearances. A departing insider who sells out at once did not want to wait.
- **Origin:** new.
- **Type · horizon:** event · 1-3 months
- **Inputs:** S lines on filings with `not_subject_sec16`; `frac_sold`.
- **Construction:** Owner-days of PERSON owners flagged `not_subject_sec16` with `frac_sold` ≥ 0.5 and `sellV` ≥ $100,000. *x* = −1 (−2 if the owner's last title was TOP). Score = `DEC(x, 40)`.
- **Variants:** (a) `frac_sold` floor 0.25, 0.5, 0.9; (b) OFF only; (c) *H* = 20, 40, 80.
- **Predictions:** negative; doubt it if flat (their sales may be forced by expiring post-termination option windows, which IN44's logic would absorb).
- **Closest known factor / old idea:** none; the departure itself (8-K item 5.02) is cross-source.
- **Priority:** C.

## D. Grants, vesting and options

#### IN50 · `in_vest_retention` — how much vested stock insiders keep
- **Thesis:** Each vesting date puts fresh, freely saleable shares in an insider's hands. Keeping more of them than they usually do is a decision to hold at this price; selling more than usual is the opposite. Since 2012 stock units have replaced options, so this is where the decisions are.
- **Origin:** new; the stock-unit counterpart of Aboody, Hughes, Liu & Su (2008, from memory) on exercise-and-hold.
- **Type · horizon:** drift · 1-3 months
- **Inputs:** vest events (I9); the owner's S lines (any plan status) in the 30 days after.
- **Construction:** For a vest event at *d* with `net` × `px(d)` ≥ $25,000: `kept` = 1 − (S shares with `trans_date` in *d* … *d*+30, excluding the F lines themselves) / `net`, clipped to [0, 1]. Usable from the first session after *d* + 33 calendar days. `base` = the owner's mean `kept` over their previous vests (at least 3, within 3 years). `dev` = `kept` − `base`. Issuer score = the `net`-value-weighted mean of `dev` over vest events that became usable in the last 126 sessions. **Carried** for 126 sessions after the last event.
- **Variants:** (a) `kept` without the baseline; (b) window after the vest 10, 30, 60 days; (c) TOP only; (d) non-PLAN sales only in the numerator; (e) the firm's change against the same quarter a year earlier.
- **Predictions:** positive; stronger where stock pay is heavy (`sic2` 73, 36, 28); doubt it if the level works but the deviation does not (then it is a firm trait, not news).
- **Closest known factor / old idea:** old `dx_insider_exercise_hold` (options, 0.63). Vests are far more frequent than exercises in 2012-2023.
- **Priority:** A. Many events, a clean decision, and untested.

#### IN51 · `in_cash_exercise_hold_low` — paying cash to exercise, and keeping the shares, when the price is low
- **Thesis:** Exercising with cash and holding starts the capital-gains clock and fixes the taxable gain at today's price. It pays only if the stock then rises, so insiders do it at what they believe is a low.
- **Origin:** Cicero (2009, checked): exercise-and-hold follows negative and precedes positive abnormal returns.
- **Type · horizon:** drift · 1-3 months
- **Inputs:** option exercise lines (I10); the owner's F and S lines around the exercise; `logp`.
- **Construction:** Exercises where the owner has no F line within ±1 day and no S line in the 30 days after. `cost` = exercised shares × `exercise_price`. `low` = 1 if `logp(trans_date)` is in the bottom third of its range over the previous 126 sessions. *x* = `LB(cost)` · (1 + `low`). Usable from the first session after `trans_date` + 33 days. Score = `DEC(x, 60)`.
- **Variants:** (a) without the low-price weight; (b) `life_left` ≥ 1 year only (voluntary); (c) net-settled exercises that are held (an F line but no S) as the contrast; (d) *H* = 30, 60, 120.
- **Predictions:** positive; stronger with the low-price condition and for cash-paid exercises; doubt it if net-settled and cash-paid do equally well.
- **Closest known factor / old idea:** old `dx_insider_exercise_hold` (options with over a year to run, shares still held after 30 days). Adds how the exercise was paid for and where the price stood.
- **Priority:** B.

#### IN52 · `in_unexercised_itm_options` — deep in-the-money options left unexercised
- **Thesis:** A risk-averse executive should exercise vested options that are far in the money. One who does not is either optimistic about the firm or overconfident; the first predicts returns, the second predicts over-investment.
- **Origin:** Malmendier & Tate (2005), from memory.
- **Type · horizon:** drift · 3-12 months
- **Inputs:** option lines of both tables (grants, exercises, holdings) with `exercise_price`, `exercisable_date`, `expiration_date`, `shares_after`; `px`.
- **Construction:** For each TOP owner, the latest reported position per option series (same `exercise_price` and `expiration_date`): `shares_after` of the derivative line, split-adjusted. Keep series with `exercisable_date` ≤ *t*, more than 1 year to expiry, and `px(t−1)` / `exercise_price` (split-adjusted) ≥ 1.67. `ITMV` = Σ shares × (`px` − `exercise_price`). `HOLDER` = `ITMV` / (`ITMV` + `STAKEV`). Issuer score = the mean of `HOLDER` over TOP owners with a position report in the last 400 days. **Carried.**
- **Variants:** (a) moneyness cut 1.3, 1.67, 2; (b) CEO only; (c) an indicator for any TOP owner with `ITMV` ≥ $1M; (d) the change in `HOLDER` over 252 sessions.
- **Predictions:** weakly positive; doubt it if negative (the overconfidence reading), in which case it moves to the conditioners.
- **Closest known factor / old idea:** none. Position tracking from Form 4 lines is rough; expect gaps.
- **Priority:** C.

#### IN53 · `in_option_expiry_supply` — options that must be exercised soon
- **Thesis:** In-the-money options expiring in a few months will be exercised and, mostly, sold. The supply is predictable from the filings, and once it is done the pressure is gone.
- **Origin:** new.
- **Type · horizon:** event · weeks
- **Inputs:** option positions as in IN52; `dv63`.
- **Construction:** `SUP(t)` = Σ over INSIDE owners of shares in option series with `expiration_date` within the next 63 sessions, in the money by at least 10%, not yet exercised (latest `shares_after` > 0) × `px(t−1)` / `dv63`. Score = −min(`SUP`, 5)/5. When an exercise of such a series is filed, the score for that series flips to +0.5 for 10 sessions.
- **Variants:** (a) horizon 21, 63, 126 sessions; (b) the pre-expiry leg only; (c) scale by `mcap`.
- **Predictions:** mildly negative before, mildly positive after; larger in the smaller half; doubt it if nothing: insiders' options are small against volume in most names.
- **Closest known factor / old idea:** none.
- **Priority:** C.

#### IN54 · `in_vest_date_supply` — the day the whole company's stock vests
- **Thesis:** Section 16 officers vest on the same dates as thousands of employees. On those dates shares are sold to cover tax and by employees who want cash. The dates repeat each year or quarter and can be read from past F lines.
- **Origin:** new.
- **Type · horizon:** reversal · days
- **Inputs:** F lines by `trans_date`; `GRANTV`; `dv63`.
- **Construction:** A *company vest date* is a `trans_date` on which at least 3 PERSON INSIDE owners have F lines. For each such date in the previous year, predict the same date this year (the nearest session to the same calendar day; for issuers with 4 such dates a year about 91 days apart, also the next one by adding 91 days). `w` = (F shares × `px` on last year's date) / `dv63`. Score = −`w` (capped at its 99th percentile) on the predicted date and the session before it; +`w` on sessions 2 to 6 after it.
- **Variants:** (a) pre leg only, post leg only; (b) at least 2, 3, 5 owners; (c) weight by IN58's `G12` (how stock-heavy pay is) in place of `w`.
- **Predictions:** negative on the date, positive after; larger where pay is stock-heavy and volume thin; doubt it if no dip on the date.
- **Closest known factor / old idea:** short-term reversal around a predictable flow; none in the old library.
- **Priority:** B. A flow with a known date.

#### IN55 · `in_scheduled_grant_timing` — before and after the annual grant
- **Thesis:** With grant dates now fixed by schedule, a chief executive knows when the strike price of their options will be set, and has every reason to hold back good news until afterwards.
- **Origin:** Daines, McQueen & Schonlau (2018, checked): negative abnormal returns before scheduled CEO option grants and positive after.
- **Type · horizon:** event · weeks
- **Inputs:** `code` A lines of both tables to OFF owners, by `trans_date`, known at `K`.
- **Construction:** For each issuer and past year, the *annual grant date* = the `trans_date` with the most distinct OFF owners receiving `code` A lines (at least 3). The issuer is *scheduled* if the dates of the previous 3 years fall within ±7 calendar days of one another by day of year. `G` = this year's predicted date (the median day of year). `optw` = the share of last year's grant value that was options (I8). Score = −(0.5 + `optw`) in rows `G`−20 … `G`−1; +(0.5 + `optw`) from the `K` of this year's grant filing (or `G`+3 if none yet) for 40 sessions.
- **Variants:** (a) post leg only, pre leg only; (b) option-granting issuers only (`optw` ≥ 0.25); (c) windows 10/20 before and 20/40/60 after; (d) CEO among the recipients.
- **Predictions:** negative before, positive after; stronger with options; doubt it if the post leg is explained by the annual results (grants usually follow the fourth-quarter release; the earnings cluster's drift signal is the control).
- **Closest known factor / old idea:** post-earnings drift overlaps in time; none in the old library.
- **Priority:** B.

#### IN56 · `in_offcycle_grant` — an award outside the schedule
- **Thesis:** The board picks the date of an off-cycle award. It is made before expected good news, or after a fall when the board thinks the stock is cheap and wants to keep people; either way those who chose the date think the price is low.
- **Origin:** Yermack (1997), from memory, on awards timed before good news.
- **Type · horizon:** event · 1-3 months
- **Inputs:** `code` A lines to TOP owners; the schedule of IN55; `PAY`; `tenure`.
- **Construction:** For scheduled issuers: a `code` A owner-day for a TOP owner with `tenure` ≥ 365 days, `trans_date` more than 45 days from `G`, and `GRANTV` of the award ≥ 25% of `PAY`. *x* = 1 + `optw` of the award. Score = `DEC(x, 60)`.
- **Variants:** (a) options only; (b) at least 3 OFF owners on the date; (c) after `Z(td−63, td−1)` ≤ −1.5 only (a retention award at a low); (d) unscheduled issuers: any option award.
- **Predictions:** positive; stronger for options and after falls; doubt it if negative (awards made to stop departures in a failing firm).
- **Closest known factor / old idea:** none.
- **Priority:** B.

#### IN57 · `in_grant_mix_shift` — more options, fewer stock units, in this year's award
- **Thesis:** Options pay only if the price rises. A top team that takes more of its award in options than last year, or a board that grants them, expects the price to rise.
- **Origin:** new.
- **Type · horizon:** drift · 3-12 months
- **Inputs:** annual grant (IN55) by type, for TOP owners.
- **Construction:** `optw` for TOP owners at this year's annual grant minus `optw` at last year's. Score = that change, placed at the grant's `K` and **carried** for 250 sessions; issuers whose `optw` is 0 in both years get 0.
- **Variants:** (a) all OFF; (b) the level of `optw`; (c) hold 120, 250.
- **Predictions:** positive; doubt it if negative (firms short of cash switch to options, and options encourage risk).
- **Closest known factor / old idea:** none.
- **Priority:** C.

#### IN58 · `in_equity_pay_intensity` — how much of the company is handed to its insiders each year
- **Thesis:** Heavy equity pay dilutes shareholders, is commonest when stock is richly valued, and guarantees a stream of selling. Form 4 shows it within two days of each grant, months before the annual report.
- **Origin:** adapted from the net-issuance effect (Pontiff & Woodgate 2008, from memory).
- **Type · horizon:** risk/quality · 3-12 months
- **Inputs:** `GRANTV` of ROSTER owners; `mcap`.
- **Construction:** `G12` = Σ `GRANTV` over the last 252 sessions / `mcap(t)`. Score = −(rank of `G12` within `sic2`). **Carried.**
- **Variants:** (a) window 252, 504; (b) change in `G12` year on year; (c) OFF only; (d) option factor 0.25, 0.35, 0.5.
- **Predictions:** positive (low intensity outperforms); stronger in the smaller half; doubt it if it disappears once the fundamentals cluster's stock-compensation and net-issuance measures are controlled.
- **Closest known factor / old idea:** net issuance and stock-based-compensation ratios; this is the insiders' part, known sooner.
- **Priority:** B.

#### IN59 · `in_director_fee_in_stock` — directors who choose stock over cash fees
- **Thesis:** A director who elects to take quarterly fees in stock is buying shares at market without an open-market trade, and often inside blackout periods. Starting to do so is a purchase decision.
- **Origin:** Franco, Ittner & Urcan (2017, checked): outside directors earn substantial abnormal returns on equity deferrals.
- **Type · horizon:** drift · 3-12 months
- **Inputs:** `code` A lines to ODIR owners with a price near market (or derivative lines titled `deferred|phantom|stock unit`), small and recurring.
- **Construction:** A *fee line* = a `code` A owner-day for an ODIR owner worth $5,000-$100,000, with price within ±5% of `px(trans_date)` or a matching derivative title. A director *elects stock* in a quarter if they have a fee line in it. Event `+1` when a director with `tenure` ≥ 730 days and no fee line in the previous 8 quarters has one; event `−1` when a director with fee lines in each of the previous 4 quarters has none by the 8th session after quarter end and is still in ROSTER. Score = `DEC(x, 120)`.
- **Variants:** (a) the issuer-level share of directors electing stock, and its change; (b) starts only; (c) *H* = 60, 120, 250.
- **Predictions:** positive for starts, negative for stops; doubt it if elections follow the calendar year for everyone at once (a plan change, not a choice).
- **Closest known factor / old idea:** none.
- **Priority:** C. Identification from prices and titles is rough.

#### IN60 · `in_award_forfeiture` — performance awards that are cancelled
- **Thesis:** When several serving officers return shares or units to the company on one date at no price, a performance condition was missed. The size of the shortfall is shown before the proxy statement explains it.
- **Origin:** new.
- **Type · horizon:** drift · 1-3 months
- **Inputs:** lines with `code` D (or J), `acq_disp` D, price null or 0, by OFF owners still in ROSTER; both tables.
- **Construction:** A date on which at least 3 OFF owners have such lines, none flagged `not_subject_sec16`, and the issuer has no `code` U lines within 30 days (not a takeover). *x* = −1. Score = `DEC(x, 60)` from the latest `K`.
- **Variants:** (a) at least 2, 3, 5 owners; (b) the mirror: annual awards certified above the previous year's (`code` A at price 0 on the certification date, shares up ≥ 25% year on year) as +1; (c) *H* = 30, 60, 120.
- **Predictions:** negative for forfeitures; doubt it if flat (the results that caused the forfeiture are already public).
- **Closest known factor / old idea:** none.
- **Priority:** C. Probably stale news; cheap to test.

## E. Gifts, conversions, hedges and the rarer codes

#### IN61 · `in_gift_family_transfer` — stock moved to the family when it is cheap
- **Thesis:** Estate planning rewards transferring stock just before it appreciates: gift tax is set on today's value, and a grantor trust pays off only if the stock rises afterwards. An insider who moves a large block to family trusts is acting on a view that the price is low.
- **Origin:** new. The tax logic is standard; the old library treated every large gift as bearish and lost.
- **Type · horizon:** drift · 3-12 months
- **Inputs:** `code` G lines (`acq_disp`, `ownership`, `nature`, `shares`), by PERSON INSIDE; `STAKE`; `px`.
- **Construction:** A *family transfer* = a G disposal (`acq_disp` D) for which the same owner has, within ±3 days, a G acquisition (`acq_disp` A) with `ownership` I and `nature` matching `trust|grat|annuity|family|spouse|wife|husband|child|son|daughter|llc|partnership|l\.?p\.?`; or whose own `nature` matches `grat|annuity`. Keep those worth ≥ $500,000 (`shares` × `px(trans_date)`) or ≥ 5% of the owner's `STAKE`. *x* = 1. Score = `DEC(x, 120)` from `K`.
- **Variants:** (a) *H* = 60, 120, 250; (b) owners with `STAKEV` ≥ 1% of `mcap` only (founders); (c) value floor $250,000, $500,000, $2M; (d) reported within 5 business days only.
- **Predictions:** positive, slow; stronger for founders and for prompt reports; doubt it if no different from the charitable gifts of IN62.
- **Closest known factor / old idea:** old `dx_insider_gift_timing` (all large gifts as a short, −0.24). The recipient decides the sign.
- **Priority:** A. A clear mechanism that would explain the old negative result.

#### IN62 · `in_gift_charity_offseason` — charitable gifts made outside the year-end season
- **Thesis:** The tax deduction for a gift to charity is the price on the gift date, so donors give at what they think is a high. Year-end gifts follow the tax calendar; a large gift in another month has a chosen date.
- **Origin:** Yermack (2009, checked): large gifts by chief executives come at price peaks, just before declines, most of all gifts to their own foundations. Avci, Schipani, Seyhun & Verstein (2021), from memory.
- **Type · horizon:** drift · 1-3 months
- **Inputs:** `code` G disposals by PERSON INSIDE that are not family transfers (IN61); `trans_date`, `K`.
- **Construction:** G disposals worth ≥ $250,000 with no matching family acquisition, `trans_date` outside 15 November-31 December, and `K` within 10 sessions of `trans_date` (a prompt report; late ones go to IN63). *x* = −1 (−2 for TOP). Score = `DEC(x, 60)`.
- **Variants:** (a) the year-end sleeve as the contrast (expected about zero); (b) recipient named as a foundation in a matching line's `nature` (`foundation|charit`); (c) *H* = 30, 60, 120; (d) late reports included.
- **Predictions:** negative; doubt it if positive again (the old result), which would say gifts simply mark firms whose insiders are rich because the stock is strong.
- **Closest known factor / old idea:** old `dx_insider_gift_timing`. Split by recipient, season and promptness.
- **Priority:** B.

#### IN63 · `in_gift_timing_trait` — firms whose insiders' late-reported gifts always precede falls
- **Thesis:** Until 2023 a gift could be reported up to a year later. Where late-reported gifts repeatedly sit just before price falls, the dates were probably chosen with hindsight. That is a trait of the people, and it should colour everything else they do.
- **Origin:** Yermack (2009, checked) on backdated gifts; Ali & Hirshleifer (2017, checked) on opportunism as a trait.
- **Type · horizon:** risk/quality · 3-12 months
- **Inputs:** G disposals with `K` more than 30 days after `trans_date`; `logp`.
- **Construction:** For each such gift, `fall` = `logp(trans_date + 20 sessions)` − `logp(trans_date)`, measured only when `K` is later than those 20 sessions. Issuer trait at *t* = the mean of `fall` over such gifts known in the previous 5 years (at least 3). Score = −1 if the trait < −0.05, else 0. **Carried.**
- **Variants:** (a) at least 2, 3, 5 gifts; (b) the trait as a multiplier on the issuer's EV_SELL-based scores instead of a score; (c) owner-level trait.
- **Predictions:** negative, weak alone; doubt it if flat. Its better use is as a conditioner (INC11).
- **Closest known factor / old idea:** old `dx_insider_trait` (pre-earnings skill).
- **Priority:** C.

#### IN64 · `in_conversion_precursor` — converting into common stock before selling it
- **Thesis:** Holders of super-voting shares, preferred stock or partnership units give up votes or tax deferral when they convert to ordinary shares. They convert because they mean to sell.
- **Origin:** new.
- **Type · horizon:** event · weeks
- **Inputs:** `code` C (and M, J) lines: a derivative-table disposal with `underlying_title` common, paired with a non-derivative acquisition on the same date; S lines of the owner.
- **Construction:** Owner-days where non-derivative common shares acquired with `code` C are worth ≥ 0.1% of `mcap`, the owner has no S line in the same filing or by `K`, and the issuer has been in the bars for at least 252 sessions (not an IPO conversion). *x* = −min(share of `mcap` / 1%, 1). Score = `DEC(x, 40)`, ended early at the `K` of the owner's next S line.
- **Variants:** (a) PERSON and ENTITY owners separately; (b) floor 0.05%, 0.1%, 0.5%; (c) *H* = 20, 40, 80; (d) conversions filed together with a sale, as the contrast (nothing left to anticipate).
- **Predictions:** negative until the sale appears; doubt it if most conversions are followed by no sale within 60 sessions.
- **Closest known factor / old idea:** none.
- **Priority:** B.

#### IN65 · `in_hedge_titles` — collars, forwards, puts and written calls, found by title
- **Thesis:** An insider who collars a stake or sells it forward has sold the downside without a sale appearing in the usual screens. Writing calls gives away the upside for income. Both say the insider sees little more to gain.
- **Origin:** Bettis, Bizjak & Kalpathy (2015, checked): forwards and collars look like strategic timing. Jagolinzer, Matsunaga & Yeung (2007), from memory.
- **Type · horizon:** drift · 3-12 months
- **Inputs:** derivative lines: `security_title`, `underlying_title`, `code`, `acq_disp`, `equity_swap`; by PERSON INSIDE.
- **Construction:** *Protective* = a derivative line with `equity_swap`, or a title matching `forward|collar|prepaid|variable|swap|exchange fund`, or a put acquired (`put` in the title with `code` P or `acq_disp` A, not `code` A from the issuer). *Call written* = a title matching `call` with `code` S, or matching `obligation to sell`. Exclude titles matching `employee|stock option \(right to buy\)`. *x* = −1 for protective, −0.5 for calls written, at the first such line per owner in 126 sessions. Score = `DEC(x, 120)`.
- **Variants:** (a) protective only; (b) weight by `underlying_shares` × `px` / `STAKEV` (the share of the stake hedged); (c) *H* = 60, 120, 250.
- **Predictions:** negative; stronger when a large share of the stake is hedged; doubt it if flat as before.
- **Closest known factor / old idea:** old `dx_insider_hedge` (0.24) used only the `equity_swap` flag, 0.1% of lines. Titles should find several times more.
- **Priority:** B.

#### IN66 · `in_buy_senior_or_levered` — insiders buying the company's bonds, preferred or warrants
- **Thesis:** An insider who buys the firm's notes or preferred stock believes it will pay its debts; one who buys warrants or calls wants more exposure than shares give.
- **Origin:** new.
- **Type · horizon:** event · 1-3 months
- **Inputs:** `code` P lines: non-derivative with `security_title` matching `preferred|note|debenture|bond|depositary`, or derivative with a title matching `warrant|call option|convertible`; by INSIDE.
- **Construction:** Owner-days with such P lines worth ≥ $25,000 (`shares` × `price`, or `underlying_shares` × `px` × 0.35 for warrants and calls without a price). *x* = 1. Score = `DEC(x, 60)`.
- **Variants:** (a) senior (notes, preferred) and levered (warrants, calls) separately; (b) only after `Z(td−63, td−1)` ≤ −1 (distress); (c) *H* = 30, 60, 120.
- **Predictions:** positive; the senior leg strongest in falling, small names; doubt it if too few events to read.
- **Closest known factor / old idea:** none.
- **Priority:** C. Rare.

#### IN67 · `in_sale_to_issuer` — an officer sells shares back to the company
- **Thesis:** A sale to the issuer has no market impact, is coded D instead of S, and escapes screens for insider sales. An officer who can choose the route and the date uses it when the price is high.
- **Origin:** Cicero (2009, checked) on exercises where the company is the only counterparty.
- **Type · horizon:** event · 1-3 months
- **Inputs:** non-derivative lines with `code` D, `acq_disp` D, a price within ±10% of `px(trans_date)`, by OFF owners in ROSTER.
- **Construction:** Owner-days with such lines worth ≥ $250,000, with no vest event (I9) or option exercise by the owner within ±1 day, and fewer than 5 owners with `code` D or U lines on the date (not a merger closing). *x* = −(0.5 + `frac_sold`). Score = `DEC(x, 60)`.
- **Variants:** (a) value floor $100,000, $250,000, $1M; (b) exercises settled by delivering shares included (an option exercise within ±1 day); (c) *H* = 30, 60, 120.
- **Predictions:** negative; doubt it if flat (most D lines may be tax or exercise settlements that the filter misses).
- **Closest known factor / old idea:** none. (A 2026 paper on this topic appeared in a search result; it was not read or used.)
- **Priority:** C.

#### IN68 · `in_benefit_plan_move` — moving retirement money into or out of company stock
- **Thesis:** Code I marks a discretionary transfer inside an employee benefit plan. It is a real allocation decision by the insider, made out of sight of the usual screens.
- **Origin:** new.
- **Type · horizon:** drift · 1-3 months
- **Inputs:** lines with `code` I by PERSON INSIDE; `acq_disp`, `shares`, `price`.
- **Construction:** Owner-days with `code` I lines worth ≥ $10,000. *x* = +1 for acquisitions, −1 for disposals. Score = `DEC(x, 60)`.
- **Variants:** (a) value floor $10,000, $50,000; (b) derivative-table "phantom stock" or "stock fund" units with `code` I included; (c) sides separately.
- **Predictions:** same sign as the transfer; doubt it if too few events (the card calls the count small).
- **Closest known factor / old idea:** none.
- **Priority:** C.

## F. Reporting behaviour

#### IN69 · `in_late_reported_trades` — trades reported after the deadline
- **Thesis:** A late report keeps the trade out of the price while the insider or colleagues finish trading. When it arrives, its old date makes it look stale, and the market discounts it.
- **Origin:** adapted from Cheng, Nagar & Rajan (2007), from memory, on delayed-disclosure trades; a paper titled "Insider Filing Violations and Illegal Information Delay" (JFQA) appeared in search results and was not read.
- **Type · horizon:** drift · 1-3 months
- **Inputs:** owner-day events with `delay`; `trans_date`, `filed`; Form 5 lines with `timeliness` = L.
- **Construction:** Owner-days with P or S open-market lines (non-PLAN) and `delay` ≥ 5 business days, `td_last` within 400 days of `filed`. *x* = +`LB(buyV)` for purchases, −(0.5 + `frac_sold`) for sales, each times (1 + min(`delay`, 60)/60). Score = `DEC(x, 40)`.
- **Variants:** (a) lateness floor 3, 5, 10, 30 business days; (b) sales only; (c) Form 5 lines flagged L only; (d) the same score for timely trades (`delay` ≤ 2) as the contrast.
- **Predictions:** same sign as the trade, and larger than for timely trades, most for sales; doubt it if late trades show no drift from `K` (the information came out in the meantime).
- **Closest known factor / old idea:** none in the old library.
- **Priority:** B.

#### IN70 · `in_late_filer_trait` — firms whose insiders habitually file late or amend
- **Thesis:** Most officers' Form 4s are prepared by the company. A firm that keeps missing a two-day deadline, or keeps correcting its filings, has weak controls, and weak controls show up elsewhere later.
- **Origin:** new; related to Ali & Hirshleifer (2017, checked) on opportunism as a firm trait.
- **Type · horizon:** risk/quality · 3-12 months
- **Inputs:** all Form 4 filings (original and amended) of OFF and ODIR owners over 504 sessions: `filed`, `trans_date`, `amendment`.
- **Construction:** `late` = the share of the issuer's original Form 4 filings (PERSON INSIDE, lines with `code` in P, S, A, M, F) with `delay` ≥ 5 business days. `amend` = Form 4/A filings / original Form 4 filings. Score = −(rank(`late`) + rank(`amend`))/2, over issuers with at least 20 filings in the window. **Carried.**
- **Variants:** (a) window 252, 504, 756; (b) components separately; (c) P and S lines only; (d) change against the previous window.
- **Predictions:** positive (clean filers outperform); stronger in the smaller half; doubt it if it is only a size effect (small firms file late), which the size neutralisation should show.
- **Closest known factor / old idea:** quality and governance factors; a new, free proxy.
- **Priority:** B.

#### IN71 · `in_quiet_filing_time` — sales filed when nobody is looking
- **Thesis:** A filer has two days and chooses the minute. Sales sent in on a Friday evening or before a holiday get less attention, so their information enters the price more slowly.
- **Origin:** adapted from DellaVigna & Pollet (2009), from memory; Biggerstaff, Cicero & Wintoki (2020, checked) find that insiders who report after business hours trade more and have larger abnormal returns.
- **Type · horizon:** drift · weeks
- **Inputs:** `accepted` (time and weekday), `K`; EV_SELL, EV_BUY events.
- **Construction:** `quiet` = accepted after 16:00 New York time on a Friday or on the session before a market holiday, or after 20:00 on any day. For EV_SELL events with `frac_sold` ≥ 0.1: *x* = −(1 + `quiet`) · (0.5 + `frac_sold`). Score = `DEC(x, 20)`.
- **Variants:** (a) the quiet sleeve alone against the rest; (b) purchases: +`LB` · (1 + 1[accepted 09:30-15:30]) (filed in the session, to be seen); (c) filed on the last permitted day against earlier; (d) *H* = 10, 20, 40.
- **Predictions:** negative, larger for quiet filings; doubt it if quiet and ordinary filings drift equally.
- **Closest known factor / old idea:** none.
- **Priority:** B.

#### IN72 · `in_quiet_accumulator` — purchases reported at the deadline against purchases reported at once
- **Thesis:** A buyer who files the same day wants the market to see it. One who buys over several days and files each on the last permitted day is trying to finish before the price moves.
- **Origin:** new.
- **Type · horizon:** drift · weeks
- **Inputs:** EV_BUY events: `delay`, `n_days`.
- **Construction:** *x* = `LB(dpV)` · (1.5 if `delay` ≥ 2 and `n_days` ≥ 2; 0.5 if `delay` = 0; 1 otherwise). Score = `DEC(x, 30)`.
- **Variants:** (a) the deadline sleeve alone, the same-day sleeve alone; (b) more purchases by the same owner within 10 sessions after `K` as confirmation; (c) *H* = 10, 30, 60.
- **Predictions:** positive, larger for the deadline sleeve; doubt it if same-day filers do better (they are also the most timely information).
- **Closest known factor / old idea:** IN9 (urgency in the market); this is urgency in the reporting.
- **Priority:** C.

#### IN73 · `in_amendment_new_trades` — trades that first appear in an amendment
- **Thesis:** An amended form that adds a sale or purchase missing from the original discloses a trade for the first time, weeks late and in a filing nobody screens.
- **Origin:** new.
- **Type · horizon:** event · weeks
- **Inputs:** `TA` lines with `code` P or S; the same owner's original lines; `orig_filed`.
- **Construction:** A `TA` line is *new* if no line in `T` by the same owner and issuer with `K` earlier than the amendment has the same `trans_date`, `code` and `shares` (within 1%). Sum new lines per owner-day of the amendment's `K`: *x* = +`LB(value)` for purchases, −`LB(value)` for sales, when the value ≥ $50,000. Score = `DEC(x, 40)`.
- **Variants:** (a) amendments that raise the shares of an existing line by ≥ 25%; (b) value floor $25,000, $50,000, $250,000; (c) *H* = 20, 40, 80.
- **Predictions:** same sign as the trade; doubt it if too few events.
- **Closest known factor / old idea:** IN69; a special case found in a table everyone filters out.
- **Priority:** C.

#### IN74 · `in_buy_first_days` — the first days after a purchase becomes public
- **Thesis:** A Form 4 reaches investors in stages: EDGAR, then data vendors, then the press. In small names the later stages move the price again, days after the filing.
- **Origin:** Rogers, Skinner & Zechman (2016, checked): prices respond again when the news wire carries the filing. Chang & Suk (1998), from memory, on the newspaper column.
- **Type · horizon:** event · days
- **Inputs:** EV_BUY events; `accepted`.
- **Construction:** EV_BUY events with `bps(dpV)` ≥ 2, or `dpV` ≥ $100,000 by TOP. *x* = `LB(dpV)`. Score = `BOX(x, 5)` (rows `K` … `K`+4).
- **Variants:** (a) hold 2, 5, 10; (b) filings accepted in the session (before 15:30) against after the close: for the first we trade within hours, for the second after a full session; (c) ranks 1,001-2,000 only; (d) first purchase at the issuer in 126 sessions only.
- **Predictions:** positive; stronger in the smaller half and for in-session filings; doubt it if nothing is left after `K` in the larger half (expected) *and* the smaller half.
- **Closest known factor / old idea:** old `dx_insider_buy_drift` at its shortest variant (20 sessions). A days-long window is new.
- **Priority:** B.

#### IN75 · `in_sell_first_days` — the first days after a large sale becomes public
- **Thesis:** The same staged dissemination applies to a large sale by a top officer, which is rarer and more newsworthy than a routine one.
- **Origin:** as IN74.
- **Type · horizon:** event · days
- **Inputs:** EV_SELL events; `accepted`.
- **Construction:** EV_SELL events by TOP with `frac_sold` ≥ 0.2 or `bps(dsV)` ≥ 5. *x* = −(0.5 + `frac_sold`). Score = `BOX(x, 5)`.
- **Variants:** (a) hold 2, 5, 10; (b) the second seller's filing within 5 sessions of the first (a cluster forming); (c) quiet filings (IN71) only.
- **Predictions:** negative; stronger in the smaller half; doubt it if flat (sales are discounted as routine on day one).
- **Closest known factor / old idea:** old sell cluster at a 2-month horizon.
- **Priority:** B.

## G. Track records and networks

#### IN76 · `in_owner_skill` — follow the insiders whose past trades worked
- **Thesis:** Some insiders trade on what they know and some trade for liquidity, and the habit persists. An insider whose past purchases and sales were followed by returns in the right direction deserves more weight today.
- **Origin:** Cline, Gokkaya & Liu (2017, checked for existence: insider trading behaviour persists); Hillier, Korczak & Korczak (2015), from memory, on personal fixed effects.
- **Type · horizon:** drift · 1-3 months
- **Inputs:** `SKILL_63` (I12), from the owner's trades at any issuer; EV_BUY, EV_SELL events.
- **Construction:** Each day, `SZ(o)` = the cross-sectional z-score of `SKILL_63` over owners with at least 3 usable events. For each event: *x* = sign · max(`SZ`, 0) · (`LB(dpV)` for purchases; 0.5 + `frac_sold` for sales); owners with fewer than 3 events get *x* = 0. Score = `DEC(x, 60)`.
- **Variants:** (a) horizon of the record 21, 63, 126; (b) `SKILL_buy` for purchases and `SKILL_sell` for sales; (c) unknown owners at the average weight instead of 0; (d) the negative-skill sleeve as the contrast (expected zero or reversed).
- **Predictions:** positive; larger than the unweighted version per unit of turnover; weaker in 2012-2013 (short records); doubt it if the negative-skill sleeve does as well.
- **Closest known factor / old idea:** old `dx_insider_trait` (0.41) scored only trades before earnings dates. This uses every past trade and every firm, so far more people have a record.
- **Priority:** A.

#### IN77 · `in_firm_informativeness` — firms where insider trades have predicted returns before
- **Thesis:** Whether insiders may trade on what they know depends on the firm: its counsel, its windows, its culture. Where past trades by anyone at the firm predicted returns, today's will too.
- **Origin:** Ali & Hirshleifer (2017, checked), who note that opportunism may be a firm-level trait.
- **Type · horizon:** drift · 1-3 months
- **Inputs:** `out` (I12, *h* = 63) of every PERSON INSIDE event at the issuer in the previous 5 years.
- **Construction:** `FSK(i, t)` = Σ `out` / (*n* + 10). `FZ` = its cross-sectional z-score over issuers with *n* ≥ 5. For each EV_BUY or EV_SELL event: *x* = sign · max(`FZ`, 0) · size (as IN76), excluding the event's own owner from `FSK` in variant (b). Score = `DEC(x, 60)`.
- **Variants:** (a) record window 3, 5, 8 years; (b) leave-own-owner-out; (c) purchases and sales separately.
- **Predictions:** positive; survives leaving out the owner (a firm effect); doubt it if it vanishes in variant (b).
- **Closest known factor / old idea:** IN76 at the firm level.
- **Priority:** B.

#### IN78 · `in_jump_anticipation` — insiders whose past trades came before price jumps
- **Thesis:** The clearest sign of informed trading is a trade shortly before a discrete piece of news. Large one-day abnormal moves mark news days without needing a news or earnings calendar.
- **Origin:** adapted from Ali & Hirshleifer (2017, checked), who use trades before earnings announcements; the jump-day proxy is new.
- **Type · horizon:** event · weeks
- **Inputs:** owner events (I12); `ar`, `σ63`.
- **Construction:** A *jump day* = |`ar`| > 4 · `σ63`. For each past event of an owner, look at sessions `K`+1 … `K`+21: `hit` = +1 if the first jump day in that span has the sign of the trade, −1 if the opposite, 0 if none. `JSK(o, t)` = Σ `hit` / (*n* + 3) over events whose 21 sessions are complete. For each current event: *x* = sign · max(`JSK`, 0) · size. Score = `DEC(x, 30)`.
- **Variants:** (a) jump threshold 3, 4, 5; (b) span 10, 21, 42 sessions; (c) measured from `trans_date` instead of `K` (what the insider gained, still known in time); (d) issuer-level `JSK`.
- **Predictions:** positive, short-lived, with returns concentrated in a few jump days; doubt it if no better than IN76.
- **Closest known factor / old idea:** old `dx_insider_trait`; no earnings calendar needed, and any news counts.
- **Priority:** B.

#### IN79 · `in_cross_firm_skill` — a record earned at other companies
- **Thesis:** If informed trading is a personal habit, a director's record at one company should predict the value of their trades at another, where they have no history.
- **Origin:** Ali & Hirshleifer (2017, checked): opportunism is a domain-general trait.
- **Type · horizon:** drift · 1-3 months
- **Inputs:** `SKILL_63` computed only from the owner's events at *other* issuers.
- **Construction:** As IN76, with the skill of an event's owner computed from their events at issuers other than this one, and only for events where the owner has fewer than 3 usable events at this issuer.
- **Variants:** (a) at least 2, 3, 5 events elsewhere; (b) ODIR only, OFF only; (c) other issuers in a different `sic2` only (rules out industry knowledge).
- **Predictions:** positive; doubt it if zero while IN76 works (then skill is knowledge of one firm, not a habit).
- **Closest known factor / old idea:** IN76; a test of what the record measures.
- **Priority:** B.

#### IN80 · `in_dual_insider_relative` — one person, several companies: which one do they favour?
- **Thesis:** A person who is an insider at two companies knows both. If they sell one and hold or buy the other, the difference is a ranking by someone with inside knowledge of each; what they do *not* sell is information too.
- **Origin:** new construction; related to "Is 'Not Trading' Informative? Evidence from Corporate Insiders' Portfolios" (Financial Analysts Journal 2022; title seen in search, not read).
- **Type · horizon:** relative value · 1-3 months
- **Inputs:** `OW` (each person's issuers); `dpV`, `dsV` and `STAKEV` per owner and issuer.
- **Construction:** PERSON owners in ROSTER at 2 or more in-universe issuers. Over the last 63 sessions, `a(o, i)` = (Σ `dpV` − Σ `dsV`) / max(`STAKEV(o, i)`, $50,000), clipped to ±1; 0 where the owner did not trade. For issuer *i*: `rel(o, i)` = `a(o, i)` − the mean of `a(o, j)` over the owner's other issuers. Score = Σ over such owners of `rel(o, i)`, only where at least one of the owner's `a` is non-zero. **Carried** for 63 sessions.
- **Variants:** (a) window 63, 126; (b) sign-only `a`; (c) pairs in the same `sic2` only, in different `sic2` only; (d) OFF-at-one, ODIR-at-other cases only.
- **Predictions:** positive; the "not sold" leg (issuers with `a` = 0 while the owner sells elsewhere) contributes; doubt it if the score is driven only by the traded leg.
- **Closest known factor / old idea:** none.
- **Priority:** A. A within-person comparison removes the insider's personal reasons for trading.

#### IN81 · `in_interlock_spillover` — what our directors are doing at their other company
- **Thesis:** A director of B who also sits at A in the same industry, and buys A's stock, is positive about conditions both companies share.
- **Origin:** new; related to Mehta, Reeb & Zhao (2021), from memory, on trading in economically linked firms.
- **Type · horizon:** drift · 1-3 months
- **Inputs:** `OW`; EV_BUY, EV_SELL events at the other issuers; `sic2`.
- **Construction:** For issuer B with no EV_BUY or EV_SELL of its own in the last 63 sessions: over ROSTER members of B who are also in ROSTER at an issuer A with the same `sic2`, sum over their events at A with `K` in the last 63 sessions of sign · (`LB(dpV)` or 0.5 + `frac_sold`). Score = that sum.
- **Variants:** (a) any `sic2`; (b) purchases only; (c) window 63, 126.
- **Predictions:** positive, weak; doubt it if zero (people trade each firm on that firm's news).
- **Closest known factor / old idea:** industry momentum through people, not prices.
- **Priority:** C.

#### IN82 · `in_trade_against_habit` — a contrarian who trades with the trend
- **Thesis:** Most insiders buy after falls and sell after rises. For one with that habit, buying after a rise or selling after a fall is the unexpected trade, and unexpected trades are the informed ones.
- **Origin:** adapted from Akbas, Jiang & Koch (2020, checked).
- **Type · horizon:** drift · 1-3 months
- **Inputs:** each owner's past events with `Z(td_first − 63, td_first − 1)`.
- **Construction:** An owner is a *contrarian* if at least 75% of their past events (at least 6 owner-months) had a sign opposite to that prior return. For a current event by a contrarian: `w` = 2 if its sign equals the sign of the prior return, 0.5 otherwise. *x* = sign · `w` · size. Score = `DEC(x, 60)`.
- **Variants:** (a) share 67%, 75%, 90%; (b) lookback of the prior return 21, 63, 126; (c) the against-habit sleeve alone.
- **Predictions:** same sign as the trade, larger for against-habit trades; doubt it if habit-consistent trades do as well.
- **Closest known factor / old idea:** IN11 and IN34 use a fixed rule; this uses each person's own habit.
- **Priority:** C.

## H. Holdings and the roster

#### IN83 · `in_ownership_change` — do continuing insiders own more or less than a year ago?
- **Thesis:** Purchases, sales, gifts, exercises and retained vests all end in one number: the shares each insider holds. Whether those who stayed in office hold more or less than a year ago sums every decision, including ones the transaction codes hide.
- **Origin:** new construction; in the line of Seyhun (1986) and Lakonishok & Lee (2001), both from memory.
- **Type · horizon:** drift · 3-12 months
- **Inputs:** `STAKE(o, i, t)` and `STAKE(o, i, t−252)`; `code` A acquisitions in between.
- **Construction:** Continuing set = owners in ROSTER at both *t* and *t*−252 with a valid `STAKE` at both. `OC` = Σ (`STAKE(t)` − `STAKE(t−252)` − split-adjusted shares received through `code` A lines in between) / Σ `STAKE(t−252)`. Score = `OC`, winsorised at the 1st and 99th percentiles. **Carried.**
- **Variants:** (a) without removing grants; (b) breadth: (owners up by ≥ 5% − owners down by ≥ 5%) / owners; (c) TOP only; (d) window 126, 252, 504.
- **Predictions:** positive; stronger in the smaller half; doubt it if it is driven by one founder's account transfers (check with the median owner, variant (b)).
- **Closest known factor / old idea:** net purchase ratio; this is built from holdings, not from trades.
- **Priority:** B. Good idea; `shares_after` across accounts will need cleaning.

#### IN84 · `in_net_purchase_abnormal` — the net purchase ratio against the firm's own history
- **Thesis:** The plain ratio of buyers to sellers ranks firms by how they pay people. Its change against the firm's own past ranks them by news.
- **Origin:** adapted from Lakonishok & Lee (2001), from memory.
- **Type · horizon:** drift · 3-12 months
- **Inputs:** EV_BUY, EV_SELL owner-months.
- **Construction:** Over the last 126 sessions: `nb`, `ns` = distinct owner-months with EV_BUY, EV_SELL. `NPR` = (`nb` − `ns`) / (`nb` + `ns` + 1). Score = `NPR` − the mean of `NPR` over the windows ending 252, 504 and 756 sessions earlier. **Carried**; issuers with no trades in all four windows get 0.
- **Variants:** (a) window 126, 252; (b) value-weighted; (c) TOP only; (d) the plain `NPR` as the contrast.
- **Predictions:** positive, and above the plain ratio; doubt it if the plain ratio does as well.
- **Closest known factor / old idea:** the classic insider factor; the old library's `dx_insider_opportunistic` (0.51). The own-history baseline is the change.
- **Priority:** B.

#### IN85 · `in_insider_turnover` — churn in the executive ranks
- **Thesis:** New Form 3s for officers and final filings for departing ones measure management turnover as it happens. Heavy churn marks a firm in trouble or in a change of course, and a new finance chief often precedes accounting clean-ups.
- **Origin:** new.
- **Type · horizon:** risk/quality · 3-12 months
- **Inputs:** `HL` rows with `form` = 3 and `is_officer`; filings flagged `not_subject_sec16`; ROSTER.
- **Construction:** Over the last 252 sessions: `in` = PERSON officers with a first Form 3 at the issuer; `out` = PERSON officers with a filing flagged `not_subject_sec16`. `TURN` = (`in` + `out`) / (number of OFF in ROSTER + 1). Score = −`TURN`. **Carried**, for issuers in the bars for at least 504 sessions.
- **Variants:** (a) a new owner with class CFO: −1, `DEC` over 120; (b) TOP only; (c) window 126, 252, 504; (d) arrivals and departures separately.
- **Predictions:** positive (stable teams outperform); the new-CFO event negative; doubt it if arrivals are good news (a turnaround hire), which the separate legs will show.
- **Closest known factor / old idea:** none here; 8-K item 5.02 in the filings cluster dates the same events.
- **Priority:** B.

#### IN86 · `in_new_insider_stake` — a newcomer who arrives already owning stock
- **Thesis:** Most Form 3s show no holdings. A new director or officer who already owns a large position bought it before joining, with their own money and no obligation.
- **Origin:** new.
- **Type · horizon:** event · 3-12 months
- **Inputs:** `HL` rows with `form` = 3: `shares_after`, `security_title`, role flags; `px`.
- **Construction:** First Form 3 of a PERSON owner at the issuer, issuer in the bars for at least 252 sessions (not an IPO), with non-derivative common holdings worth ≥ $500,000 at `px(K−1)`, the owner not BLOCK. *x* = 1. Score = `DEC(x, 120)`.
- **Variants:** (a) floor $250,000, $500,000, $2M; (b) ODIR only; (c) *H* = 60, 120, 250.
- **Predictions:** positive; doubt it if flat (the holdings may come from a merger or a previous role).
- **Closest known factor / old idea:** old `dx_new_exec_first_buy` (zero) looked at purchases after arrival; this looks at what was bought before.
- **Priority:** C.

#### IN87 · `in_holder_takes_board_seat` — a large shareholder's person joins the board
- **Thesis:** When a 10% holder, or a director filing jointly with a fund, first appears as a director, an investor has won a seat. Board seats for large outside holders are followed by change.
- **Origin:** adapted from the activism literature (Brav, Jiang, Partnoy & Thomas 2008, from memory).
- **Type · horizon:** event · 3-12 months
- **Inputs:** `HL` and `OW`: Form 3 filings with `is_director`, `is_ten_pct`, `n_owners`, `other_text`.
- **Construction:** A Form 3 (issuer in the bars at least 504 sessions) where `is_director` is true and either `is_ten_pct` is true, or the filing has an ENTITY co-owner, or `other_text` matches `deputiz`; and no owner on the filing was a director of the issuer before. *x* = 1. Score = `DEC(x, 120)`.
- **Variants:** (a) ENTITY co-owner only; (b) *H* = 60, 120, 250; (c) only when the group's stake is below 20% (not a controlling sponsor).
- **Predictions:** positive; stronger in the smaller half; doubt it if flat (the 13D that preceded it took the return).
- **Closest known factor / old idea:** 13D events (institutional-holdings cluster); the board seat is a later, separate date.
- **Priority:** B.

#### IN88 · `in_roster_growth` — a growing or shrinking list of Section 16 officers
- **Thesis:** The number of executive officers a firm names grows when it builds new layers and shrinks in a restructuring. Like asset growth, expansion of the top ranks tends to precede weaker returns.
- **Origin:** new; by analogy with the asset-growth effect (Cooper, Gulen & Schill 2008, from memory).
- **Type · horizon:** risk/quality · 3-12 months
- **Inputs:** ROSTER (OFF members) at *t* and *t*−504.
- **Construction:** `RG` = (OFF in ROSTER at *t*) / (OFF in ROSTER at *t*−504) − 1, for issuers with at least 4 officers at both dates. Score = −`RG`. **Carried.**
- **Variants:** (a) window 252, 504; (b) the shrink side only (expected positive: restructuring); (c) directors' count.
- **Predictions:** positive (shrinking rosters outperform), weak; doubt it if growth is good news in the smaller half (young firms scaling up).
- **Closest known factor / old idea:** asset growth and investment; a headcount of the top.
- **Priority:** C.

## I. Industry, peers and price states

#### IN89 · `in_industry_buy_laggard` — when an industry's insiders buy together, buy its laggards
- **Thesis:** Many insiders across an industry buying at once say the industry's fall is overdone. The portfolio is industry-neutral, so the tradable part is within the industry: the stocks that fell most have the most to recover.
- **Origin:** adapted from Seyhun (1988), from memory, on aggregate insider trading.
- **Type · horizon:** reversal · 1-3 months
- **Inputs:** EV_BUY and EV_SELL events of all issuers in a `sic2`; `ret`.
- **Construction:** `IB(g, t)` = the share of universe issuers in `sic2` *g* (at least 15) with an EV_BUY event of `dpV` ≥ $25,000 in the last 42 sessions. `IBZ` = (`IB` − its mean over the previous 756 sessions) / its standard deviation over them. `lag(i)` = −(the z-score within *g* of the stock's 42-session return). Score = max(`IBZ`, 0) · `lag(i)`.
- **Variants:** (a) window 21, 42, 63; (b) the mirror: abnormal selling breadth × leaders, negative; (c) only stocks without their own EV_BUY; (d) `IBZ` > 1.5 as a switch.
- **Predictions:** positive; stronger after industry drawdowns; doubt it if no better than within-industry reversal with `IBZ` ignored.
- **Closest known factor / old idea:** industry-relative reversal; the insiders' breadth chooses when to apply it.
- **Priority:** B.

#### IN90 · `in_peer_spillover` — silent firms inherit their closest peers' insider signal
- **Thesis:** A firm with no insider trades is not a firm without informed insiders: they may be in a blackout or already own enough. Their closest peers' insiders face the same market and are free to act.
- **Origin:** new.
- **Type · horizon:** drift · 1-3 months
- **Inputs:** IN1 scores and EV_SELL breadth of peers; `sic2`, `mcap`.
- **Construction:** For issuer *i* with no EV_BUY or EV_SELL in the last 126 sessions: peers = the 10 issuers in the same `sic2` nearest in ln `mcap`. `ps` = the mean over peers of (IN1 score, standardised) − (variant (c, excess side) of IN25, standardised). Score = `ps` − the mean of `ps` over all issuers in the `sic2`.
- **Variants:** (a) 5, 10, 20 peers; (b) purchases only; (c) all issuers, not only silent ones.
- **Predictions:** positive, weak; doubt it if zero or if it is only industry momentum.
- **Closest known factor / old idea:** peer momentum; the links cluster can supply better peers (cross-source).
- **Priority:** C.

#### IN91 · `in_drop_with_insider_state` — a sharp fall, read by what insiders did before it
- **Thesis:** After a sharp fall, a stock whose insiders had recently bought is more likely oversold; one whose insiders had been selling abnormally is more likely to have fallen for a reason.
- **Origin:** new; the brief's conditioner turned into a signal.
- **Type · horizon:** reversal · days
- **Inputs:** `ar`, `σ63`; EV_BUY events; IN25's excess selling.
- **Construction:** Trigger at *t*: `Z(t−5, t−1)` ≤ −2. `SB` = an EV_BUY event with `dpV` ≥ $50,000 and `K` in *t*−126 … *t*−6. `SS` = IN25's score ≤ −1 standard deviation (abnormal selling) as of *t*−6. Score = +1 if trigger and `SB` and not `SS`; −1 if trigger and `SS` and not `SB`; else 0. Hold 10 sessions (`LAST`).
- **Variants:** (a) fall window 3, 5, 10; (b) threshold −1.5, −2, −3; (c) legs separately; (d) hold 5, 10, 20.
- **Predictions:** positive (rebound after insider buying, continuation after insider selling); doubt it if both legs rebound equally (plain reversal).
- **Closest known factor / old idea:** short-term reversal; the old library's best result (`dx_rev_pending_mask`, 1.64) was also a reversal conditioned on other data.
- **Priority:** B.

#### IN92 · `in_dip_without_response` — the insiders who used to buy the dips do not buy this one
- **Thesis:** Some firms' insiders have a record of buying after sharp falls. When such a firm falls again, the window opens, and nobody buys, the people who know the firm best are saying this fall is different.
- **Origin:** new; an absent-event idea in the spirit of Hong & Li (2019, checked).
- **Type · horizon:** drift · 1-3 months
- **Inputs:** EV_BUY history; `ar`; I11.
- **Construction:** A *dip* = the first session at which `Z(t−21, t−1)` ≤ −2, with at least 63 sessions between dips. An issuer is a *dip buyer* if, in the previous 8 years, at least 2 of its dips were followed within 30 sessions by an EV_BUY event with `dpV` ≥ $25,000. For a new dip at a dip-buying issuer: if no EV_BUY is known by the later of (dip + 30 sessions) and (the issuer's next `WINSTART` + 10 sessions), *x* = −1 from that date. Score = `DEC(x, 40)`.
- **Variants:** (a) at least 2, 3 past responses; (b) wait 20, 30, 45 sessions; (c) the mirror: the response did come (+1), which is IN10 restricted to dip-buying firms.
- **Predictions:** negative; doubt it if these names rebound like other dips.
- **Closest known factor / old idea:** momentum (they are losers); adds the firm's own past behaviour as the benchmark.
- **Priority:** B.

## Conditioners

These are not expected to predict returns alone. Each is a daily value per stock (or per day, where stated) for a later model to interact with other signals. All use the shared definitions.

#### INC1 · `c_insider_activity` — how actively this firm's insiders trade
- **Idea:** Firms whose insiders trade often by choice are firms where insiders know more than the market and are allowed to act on it: a measure of information asymmetry.
- **Origin:** adapted from Aboody & Lev (2000) and Frankel & Li (2004), both from memory.
- **Inputs:** EV_BUY, EV_SELL owner-months; ROSTER.
- **Construction:** `ACTV` = (distinct owner-months with EV_BUY or EV_SELL in the last 252 sessions) / (|ROSTER| + 1). Also the value version: Σ (`dpV` + `dsV`) / `mcap`.
- **Variants:** window 126, 252, 504; purchases only; relative to the `sic2` median.
- **Strengthens / weakens:** strengthens signals built on private information reaching prices slowly (earnings drift, analyst revisions, news drift); weakens short-term reversal (moves are more likely informed); strengthens every insider thesis above.
- **Priority:** A.

#### INC2 · `c_plan_share` — the share of insider selling done under plans
- **Idea:** Where most selling is pre-arranged, a sale says little and a non-plan sale says a lot; the firm also shows care about appearances.
- **Origin:** the brief; Jagolinzer (2009, checked).
- **Inputs:** S lines with PLAN flag.
- **Construction:** `PS` = PLAN sale value / all S value (VLINK excluded) over the last 504 sessions; missing below $1M of sales. From April 2023 also the share with `aff10b5one` true.
- **Variants:** by owner count instead of value; TOP only; the change in `PS`.
- **Strengthens / weakens:** strengthens IN30 and IN32, weakens IN25 and IN27 in high-`PS` firms; high `PS` should weaken any signal that reads insider selling as news.
- **Priority:** B.

#### INC3 · `c_recent_insider_buying` — insiders bought recently
- **Idea:** A recent purchase is a floor of informed demand under the stock.
- **Origin:** the brief.
- **Inputs:** EV_BUY events; IN12's `disc`.
- **Construction:** `RB` = Σ `LB(dpV)` over EV_BUY events in the last 126 sessions; and `disc` (price against insider cost).
- **Variants:** window 63, 126, 252; an indicator; TOP only.
- **Strengthens / weakens:** strengthens short-term reversal after falls and bad-news overreaction signals; weakens downward momentum, negative earnings drift and short-interest signals on the same names.
- **Priority:** A.

#### INC4 · `c_abnormal_selling_state` — insiders have been selling more than usual
- **Idea:** The mirror of INC3: informed supply above the stock.
- **Origin:** new.
- **Inputs:** IN25's score; IN27's `DEP`.
- **Construction:** The excess side of IN25, and `DEP` over 126 sessions, as states.
- **Variants:** TOP only; non-plan only.
- **Strengthens / weakens:** weakens reversal after falls (the fall is more likely informed) and upward momentum (crash risk in crowded winners); strengthens negative-news drift and short-side signals.
- **Priority:** A.

#### INC5 · `c_insider_ownership` — how much of the company its insiders own
- **Idea:** High ownership aligns managers with shareholders but entrenches them and thins the float; founder-controlled firms respond differently to news, activism and takeover signals.
- **Origin:** Morck, Shleifer & Vishny (1988), from memory.
- **Inputs:** `STAKEV` of ROSTER and BLOCK owners; `mcap`.
- **Construction:** `IO` = Σ `STAKEV` over PERSON INSIDE / `mcap`, capped at 1. `FOUNDER` = 1 if a PERSON owner who is an officer or director holds ≥ 5% of `mcap`. `BLK` = Σ `STAKEV` over BLOCK ENTITY owners / `mcap`.
- **Variants:** TOP only; ln `IO`; the CEO's stake in dollars.
- **Strengthens / weakens:** high `IO` strengthens quality and payout signals (managers eat their own cooking) and weakens takeover and activism signals; low float strengthens price-pressure and reversal signals; insider trade signals are rarer but stronger per event in high-`IO` firms.
- **Priority:** B.

#### INC6 · `c_market_insider_sentiment` — insiders across the market are buying (one value per day)
- **Idea:** Aggregate insider buying peaks at market lows; it marks times when prices are far from insiders' view of value everywhere.
- **Origin:** Seyhun (1988) and Lakonishok & Lee (2001), both from memory.
- **Inputs:** EV_BUY and EV_SELL events across the universe.
- **Construction:** `MB(t)` = the share of universe issuers with an EV_BUY event in the last 21 sessions; `MS` = the same for EV_SELL. `MSENT` = z-score of (`MB` − its mean over 756 sessions); also z of `MB`/(`MB` + `MS`).
- **Variants:** window 10, 21, 63; value-weighted; smaller half only.
- **Strengthens / weakens:** high `MSENT` strengthens reversal and value-like signals and weakens momentum (rebounds after sell-offs); low `MSENT` with high `MS` weakens reversal. A stock-level score cannot use it directly, because the portfolio is neutral to market, beta and size.
- **Priority:** B.

#### INC7 · `c_industry_insider_sentiment` — insiders across the industry are buying
- **Idea:** As INC6 by `sic2`: separates firm-specific insider signals from an industry-wide view.
- **Origin:** new.
- **Inputs:** `IB` and `IBZ` of IN89, and the selling mirror.
- **Construction:** `IBZ(g, t)` assigned to every stock in *g*; and `OWNREL` = the stock's own IN1 score minus the `sic2` mean of IN1.
- **Variants:** window 21, 42, 63.
- **Strengthens / weakens:** a purchase when the whole industry buys is less firm-specific (weaker stock-level drift, stronger within-industry reversal, IN89); a purchase when peers are not buying, or are selling, is firm news (stronger IN1, IN5).
- **Priority:** B.

#### INC8 · `c_window_state` — is the firm's trading window open?
- **Idea:** Inside the usual window, the absence of insider trades is informative; outside it, it is not. Signals that read silence need to know which state they are in.
- **Origin:** new; Bettis, Coles & Lemmon (2000), from memory.
- **Inputs:** I11.
- **Construction:** `OPENNOW` = `OPEN(q_day(t))`; `DSW` = sessions since `WINSTART` (negative before it); `DSL` = sessions since the last P or S by any ROSTER member.
- **Variants:** with the earnings calendar (cross-source), days since the last release in place of `DSW`.
- **Strengthens / weakens:** strengthens IN25 (shortfall side), IN35 and IN92 when open; also a proxy for "just after results" for price signals (drift stronger, reversal weaker).
- **Priority:** B.

#### INC9 · `c_form4_busy_day` — how many insider filings compete for attention (one value per day, and per filing)
- **Idea:** On days when thousands of Form 4s arrive (after results seasons, mid-February, early March), each gets less attention.
- **Origin:** Hirshleifer, Lim & Teoh (2009), from memory.
- **Inputs:** counts of Form 4 filings with P or S lines by `K`, universe-wide.
- **Construction:** `BUSY(t)` = the number of in-universe issuers with a P or S filing at `K` = *t*, as a percentile of the previous 252 sessions. Per event: `BUSY(K)`.
- **Variants:** purchases only; all Form 4s.
- **Strengthens / weakens:** high `BUSY(K)` should lengthen the drift of IN1, IN5, IN74, IN75 and weaken the first-day reaction (IN13).
- **Priority:** B.

#### INC10 · `c_acceptance_time` — when in the day the filing arrived
- **Idea:** A filing accepted before 15:30 is traded within hours of release; one accepted after the close has a full session of reaction before our first trade.
- **Origin:** the card (73% of Form 4s arrive after 16:00); Rogers, Skinner & Zechman (2016, checked).
- **Inputs:** `accepted`.
- **Construction:** Bucket: before 09:30; 09:30-15:30; 15:30-16:00; 16:00-18:00; after 18:00; Friday or pre-holiday evening (IN71's `quiet`). Also hours from `accepted` to the close of `K`.
- **Variants:** two buckets (in-session, after close).
- **Strengthens / weakens:** in-session filings should carry more of the first reaction into our returns (stronger short-horizon event signals); also the natural hand-off to the intraday track.
- **Priority:** B.

#### INC11 · `c_firm_opportunism` — is this a firm whose insiders trade on what they know?
- **Idea:** The traits of section G, as a state of the firm, not as a weight on single trades.
- **Origin:** Ali & Hirshleifer (2017, checked).
- **Inputs:** `FZ` (IN77); the gift trait (IN63); `late` and `amend` (IN70).
- **Construction:** The three measures, separately and as a mean of ranks.
- **Variants:** leave-one-owner-out `FZ`.
- **Strengthens / weakens:** strengthens every insider trade thesis; the paper links the trait to earnings management and restatements, so it should also strengthen accrual and earnings-quality signals from the fundamentals cluster.
- **Priority:** B.

#### INC12 · `c_insider_dissent` — insiders trading in opposite directions
- **Idea:** When some insiders buy while others sell (outside plans), the people who know the firm disagree: uncertainty is high and neither signal is clean.
- **Origin:** new.
- **Inputs:** EV_BUY, EV_SELL owners in the last 126 sessions.
- **Construction:** `DIS` = min(buyers, sellers) / max(buyers + sellers, 1), using distinct owners.
- **Variants:** TOP against the rest (who is on which side); value-weighted.
- **Strengthens / weakens:** weakens IN5 and IN25; marks high-uncertainty states for volatility-related signals. A model may learn to follow one role (IN19 variant (c)).
- **Priority:** C.

#### INC13 · `c_holder_ceo` — a chief who sits on deep in-the-money options
- **Idea:** Late exercisers are overconfident: they over-invest when cash is plentiful and make more acquisitions.
- **Origin:** Malmendier & Tate (2005), from memory.
- **Inputs:** `HOLDER` of IN52 for the CEO.
- **Construction:** An indicator that the CEO held a qualifying position in each of the last 2 years.
- **Variants:** TOP mean; moneyness cut 1.3, 1.67, 2.
- **Strengthens / weakens:** should strengthen the negative reading of investment, asset growth, acquisitions and equity issuance from the fundamentals and filings clusters.
- **Priority:** C. Rough position tracking.

#### INC14 · `c_sponsor_overhang` — a fund still holds a large block and has begun to sell
- **Idea:** While a sponsor is selling down, rallies meet supply.
- **Origin:** Field & Hanka (2001), from memory.
- **Inputs:** `BLK` (INC5); S lines and `code` J distributions by BLOCK ENTITY owners.
- **Construction:** `OVH` = `BLK` × 1[a BLOCK ENTITY owner sold or distributed in the last 252 sessions].
- **Variants:** `BLK` alone; years since the issuer entered the bars (seasoning).
- **Strengthens / weakens:** weakens upward momentum and positive event drift (supply caps the move); strengthens reversal after secondary-offering dips once `OVH` falls to zero (IN38).
- **Priority:** B.

#### INC15 · `c_vest_calendar` — how close the next company-wide vest date is
- **Idea:** Predictable supply days change short-horizon price behaviour.
- **Origin:** new (IN54).
- **Inputs:** predicted company vest dates; `w` of IN54.
- **Construction:** sessions to the next predicted vest date, capped at ±20, and `w`.
- **Variants:** annual-grant date (IN55's `G`) in the same form.
- **Strengthens / weakens:** strengthens reversal around the date; weakens the reading of sales known just after it (they are forced: IN44).
- **Priority:** C.

#### INC16 · `c_roster_tenure` — how long the current team has been in place
- **Idea:** A long-serving team's trades and silences can be measured against a long personal history; a new team's cannot.
- **Origin:** new.
- **Inputs:** `tenure` of ROSTER members.
- **Construction:** the median `tenure` of TOP owners, capped at 10 years; and the share of ROSTER with at least 3 years of filings.
- **Variants:** CEO tenure alone.
- **Strengthens / weakens:** strengthens every thesis that uses a personal or seasonal baseline (IN25, IN32, IN35, IN50, IN76); short tenure marks change (see IN85).
- **Priority:** C.

## Cross-source ideas

These need data from another card. One line each, for the cross-source agent.

1. **Earnings calendar: the true window.** Replace I11 with days since the last release and days to the next expected one in IN35, IN45, IN46 and IN92; a purchase in the first two days of the window after a miss, or a sale after a beat, measured against the surprise (Kolasinski & Li 2010, from memory).
2. **Earnings: trades before releases.** The old `dx_insider_trait` with the new skill definitions (IN76, IN78): a record of trading in the 30 days before releases, by role (IN19-IN21).
3. **Earnings: drift conditioned on insiders.** Positive surprise with abnormal selling (IN25 excess side) fades; negative surprise with recent buying (INC3) reverses.
4. **Buybacks and offerings (filings, fundamentals).** A buyback authorisation with insider buying against one with heavy selling (Bonaimé & Ryngaert 2013; Cziraki, Lyandres & Michaely 2021; both from memory); an equity offering with insider participation (IN16) or with pre-offering insider sales. The old `dx_buyback_with_insider_selling` was flat; the abnormal-selling measure may sharpen it.
5. **8-K item 5.02.** Sales in the 90 days before a departure is announced; the departing officer's last trades (IN49) dated from the 8-K instead of the final Form 4; a new finance chief (IN85) dated exactly.
6. **8-K gap.** Insider trades dated between an event and its 8-K (Cohen, Jackson & Mitts 2015, from memory).
7. **Form 144 (2023 only).** A notice of proposed sale that is not followed by a Form 4 sale within 90 days: the insider changed their mind (the absent-sale logic of IN32).
8. **13D/13G and 13F.** A 13D followed by Form 4 purchases (IN24) and a board seat (IN87); insiders buying while institutions sell, and the reverse (Sias & Whidbee 2010, from memory); a sponsor's 13F-reported exit against its Form 4 sales (IN38).
9. **Short selling.** Insiders and short sellers agreeing (abnormal selling with rising short interest) against disagreeing (insider buying into high short interest: a squeeze set-up); Massa, Qian, Xu & Zhang (2015), from memory, on insiders selling faster when shorts arrive.
10. **Analyst actions.** Insider buying after a downgrade, selling after an upgrade: who is right? (Hsieh, Ng & Wang 2005, from memory.)
11. **Fundamentals.** Abnormal selling with high accruals (Beneish & Vargus 2002, from memory); insider buying in cheap stocks against expensive ones (Rozeff & Zaman 1998; Piotroski & Roulstone 2005; from memory); IN58 against reported stock compensation and net issuance; R&D intensity as the place where IN20 should work.
12. **Company links.** Insiders trading after news at a customer or supplier (Alldredge & Cicero 2015, from memory); IN81 and IN90 with economic links in place of `sic2`.
13. **News.** A filing with no news item in the following three days (IN13, IN74 with a direct attention measure); insider purchases after negative-sentiment news days.
14. **Filing text.** A 10-K or 10-Q that discloses a new investigation or a late filing notice, after abnormal selling by the legal and accounting officers (IN19, IN22); Dechow, Lawrence & Ryans (2016, from memory) on insider sales before comment letters are released.
15. **Alternative data.** Science officers' trades (IN20) against the trial and FDA calendars; insider purchases together with congressional purchases.
16. **Macro and ETFs.** INC6 as a market-state variable beside volatility and credit spreads.
17. **Intraday track.** The first hour after an in-session Form 4 (INC10); the 15:30-16:00 move on days when a filing is accepted in that half-hour (known only the next day under the 15:30 rule).
18. **Universe events.** Sponsor distributions and exits (IN38, IN39) dated against IPO lock-up expiries, if listing dates and lock-up terms are added.

## Open questions and data we lack

**Unclear or possibly wrong on the card and brief**
- **`plan_fn` and "not pursuant to".** The card says the text match also fires on denials. A second flag for the negation (`not\s+(made\s+)?pursuant|not\s+under`) near the match would repair IN30-IN33 and INC2. The card does not say how common the denial is.
- **Footnote text is not in the clean tables.** Only the plan match survives. The footnotes also hold: plan adoption dates (the cooling-off period), "sale to cover taxes", weighted-average price ranges, gift recipients, distributions to partners, and pledges. Keeping the text would unlock several ideas removed below and sharpen I5.
- **`shares_after` across accounts.** The card does not say whether it is per security title and per account (direct, each trust), as on the form. I6 assumes it is. It is as typed and not split-adjusted; the direction of `split_factor` should be stated.
- **Holdings table dates.** The card gives the holdings table "the same keys", but not whether Form 3's event date (`period`) is filled. IN85-IN87 use `K` and do not depend on it.
- **Derivative lines.** Whether `shares_after` on a derivative line is the count of that option series or of all derivatives is unclear; IN52 and IN53 assume the series. The meaning of the ~7,000 derivative S and ~11,000 derivative P lines (exchange-traded options? private contracts?) should be checked by reading titles before IN65 and IN66 are built.
- **Sell-to-cover.** The card does not say how often sales to cover tax are coded S with a plan footnote instead of F. If common, VLINK matters a great deal and should be validated on a sample.
- **Related owners.** The brief warns that a fund and its sponsor can each file for the same shares. I3's rule (identical line sets) is a guess; a count of how often it fires would help.
- **Old results.** The brief gives the old ideas' names and scores but not their constructions. I read `src/veyra/research/alphas/dx/_ev_insider.py` for them (allowed by the instructions). The old purchase test used a $250,000 floor, which is why IN1 and IN2 rescale; the old gift test did not separate recipients (IN61, IN62).
- **Old plan red flags.** `dx_insider_plan_redflag` is listed without its definition in the brief; IN30-IN33 may overlap it in part.
- **Search results.** One search returned the title of a 2026 paper on insider sales to the issuer. I did not open it and took nothing from it; IN67 rests on Cicero (2009) only.

**Data that would make this cluster much stronger**
- Footnote and remarks text (above).
- The earnings calendar inside this cluster's tests (windows, blackouts), which the cross-source round can supply.
- Plan adoption, modification and termination dates before 2023 (some firms disclosed them in 8-Ks).
- Executive pay from proxy statements (salary, bonus, ownership guidelines) to replace the grant-based `PAY`.
- Departure dates and reasons (8-K item 5.02, in the filings cluster).
- Board committees (audit committee members) and director independence.
- Form 144 before 2023 (paper filings; not available).
- Pledged shares.
- Listing dates and lock-up terms for recently listed firms.
- EDGAR's real-time acceptance feed for live trading (the card notes the quarterly data sets lag).

## Removed or merged in the second pass

**Merged into a surviving thesis as a variant (22)**
1. Purchases above $1M; CEO-only purchases → IN1 (d), (e).
2. Tight clusters (buyers within five sessions) → IN5 (c).
3. Firm-level count of buying months in the last year → IN7 (a).
4. Price paid against the day's VWAP or range → IN9 (c).
5. Purchases after a three-month fall (slow dip) → IN10 (a).
6. Two-day filing reaction → IN13 (b).
7. Insiders' stake breadth (share of insiders whose stake rose) → IN83 (b).
8. CEO stake trajectory → IN83 (c).
9. Sales near the 52-week high as uninformative → IN34 (d).
10. A sale sequence that has just ended → IN37 (d).
11. Large sales by persons against daily volume (price pressure) → IN38 (b).
12. Fund life-cycle selling by 10% owners → IN38, IN39.
13. Exercising earlier than the owner's own habit → IN43 (b).
14. Tax-loss selling in December → IN47 (b).
15. Options granted at a 126-session low → IN56 (c).
16. Performance awards certified above last year's → IN60 (b).
17. Covered-call writing as its own thesis → IN65.
18. Deferred-compensation "phantom stock" moves → IN68 (b).
19. Form 5 trades marked late → IN69 (c).
20. Amendments per filing as a firm trait → IN70.
21. Filing on the last permitted day → IN71 (c).
22. Mirror of single-name selling for purchases → IN40 (d).

**Moved to the conditioners (6)**
23. Market-wide insider sentiment × beta or size as a stock score (the portfolio is neutral to both) → INC6.
24. Industry net insider buying as an industry bet (neutralised away) → INC7; the within-industry form survives as IN89.
25. Insider ownership level as an alpha (a known weak relation) → INC5.
26. Opposite-direction trades within a firm → INC12.
27. Busy filing days; time of acceptance → INC9, INC10.
28. Tenure as a weight on each trade → INC16.

**Removed (16)**
29. Trades "just before a long gap" in an insider's trading: the gap is known only afterwards (look-ahead).
30. Plan cooling-off length and single-trade plans: adoption dates are not in the tables before 2023.
31. The 2023 checkbox (`aff10b5one`) as the basis of a signal: nine months of data; kept as a variant of IN30 and in INC2.
32. Form 144 intent against execution: 2023 only and another cluster's table → cross-source 7.
33. Pledged shares: only in footnotes.
34. Gender and age of insiders: not in the data; guessing from names is unreliable.
35. Audit-committee directors: committee membership is not in the data.
36. Trade size against cash salary: no pay data; replaced by the grant-based `PAY` (IN2).
37. Plain net purchase ratio: a known factor; the abnormal version survives (IN84).
38. Routine against opportunistic traders by calendar month, unchanged: an old idea (`dx_insider_opportunistic`); its logic is used inside IN25 and IN32.
39. Several officers each selling ≥ 20% of a holding, unchanged: the old sell cluster; replaced by IN25 and IN27.
40. A new chief's first purchase, unchanged: old, flat; IN4 and IN86 take the opposite populations.
41. Trades through family and trust accounts as a signed signal: old, negative, and no new mechanism (indirect accounts are used only inside `STAKE` and IN61).
42. Weekday or month-of-year of the trade as a signal: no story beyond the tax calendar already in IN47 and IN62.
43. Buyback while insiders sell; sales before departures; trades before earnings: need other sources → cross-source 2, 4, 5.
44. Expired out-of-the-money options (codes H, E, O) as a signal of past optimism: too few lines, and stale by construction.
