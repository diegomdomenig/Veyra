# Alpha ideas: news (NW)

*Ideation agent NW, 2026-12-16. Written before any data was seen, with no knowledge from 2024 on. First pass: 159 ideas. Second pass: 96 theses and 18 conditioners survive; the 45 removed or merged are listed at the end. No headline or article text is quoted anywhere: word rules are lists of ordinary English and finance words fixed here in advance.*

## Counts of surviving theses

| Type | Days | Weeks | 1-3 months | 3-12 months | Total |
|---|---|---|---|---|---|
| Momentum and drift | 11 | 18 | 12 | 0 | 41 |
| Reversal and overreaction | 11 | 11 | 3 | 1 | 26 |
| Event-driven | 2 | 9 | 7 | 0 | 18 |
| Relative value and pairs | 1 | 2 | 0 | 0 | 3 |
| Risk premia and quality | 0 | 0 | 1 | 7 | 8 |
| **Total** | **25** | **40** | **23** | **8** | **96** |

Conditioners (18) are listed separately after the theses. Priorities: 13 A, 54 B, 29 C. Six theses (NW91-NW96) and two conditioners use Massive news and are marked *short history*. Theses that read the `author` field (NW36, NW89, NW90) run from 2018 only.

## Shared definitions

Every thesis below refers to these. An implementer should build them once.

**N0. Row convention.** The score in row *t* is traded at the close of session *t*. It may use daily bars through *t*−1 and any article whose `known` session is ≤ *t*. A quantity that contains the return of session *k* is first usable in row *k*+1. Where a thesis uses the open of session *t* (the overnight return `r_on[t]`, known by 15:30), it says so. Unless a thesis is marked *Massive*, the source is Benzinga.

**N1. Article-ticker table `AT`.** `news_tickers` rows with `security_id` not null, joined to `news` on `id` for `channels`, `title`, `teaser`, `author`, `body_len`, `published`, `last_updated`, `known`, `n_tickers`. Drop articles with `id_lag_days` > 7. Keep universe members of the month. An article about one share class counts for every class of the same `cik`; scores are for the `primary` class.
- `FOC` (focused): `n_tickers` = 1. `NARROW`: `n_tickers` ≤ 2.
- `LIST`: `n_tickers` ≥ 6, or the article carries a WRAP channel (N3). A list says little about any one stock.
- `known_safe`: `known`, except that an article whose `last_updated` is after the 15:30 cut-off of its `known` session gets the first session whose 15:30 cut-off is at or after `last_updated`. **Every rule that reads `title` or `teaser` uses `known_safe`** (the row is the latest version; an edited title could leak). Rules on counts, channels and tickers use `known` as the main version and `known_safe` as a robustness variant.

**N2. Two alignments.**
- *K-window* of session *k*: articles with `known` = *k* (published from 15:30 of *k*−1 up to 15:30 of *k*). Usable in row *k*.
- *R-window* of session *k*: articles with New York `published` time in (16:00 of session *k*−1, 16:00 of session *k*]. This matches the close-to-close return `ret[k]`. Usable from row *k*+1. Every "news day" or "no-news day" label attached to a return uses the R-window.
- Slots inside an R-window: `AH` (after 16:00 on the calendar day of *k*−1), `OFF` (a non-session calendar day), `PRE` (calendar day of *k*, before 09:30), `DAY` (09:30-16:00 of *k*). `OVN` = `AH` ∪ `OFF` ∪ `PRE`. Slot `LATE` = 15:30-16:00 (inside the R-window of its own day but known only the next session).

**N3. Channel groups.** Fixed here; match Benzinga's labels exactly, case-insensitive, as they are spelled on the data card.
- `ANA`: analyst ratings, price target, upgrades, downgrades, initiation, reiteration, analyst color. Used only as counts.
- `ERNG`: earnings, guidance.
- `MNA`: m&a. `RUM`: rumors. `ASSET`: asset sales.
- `CAP`: offerings, financing. `PAY`: buybacks, dividends. `SPLIT`: stock split.
- `MGT`: management. `CON`: contracts. `FDA`: fda. `LEG`: legal.
- `SHORT`: short sellers, short ideas. `INS`: insider trades. `HF`: hedge funds. `IPO`: ipos.
- `PROMO`: trading ideas, long ideas, penny stocks, small cap, options.
- `WRAP`: markets, movers, pre-market outlook, after-hours center.
- `CORP` (hard corporate events) = `ERNG` ∪ `MNA` ∪ `ASSET` ∪ `CAP` ∪ `PAY` ∪ `SPLIT` ∪ `MGT` ∪ `CON` ∪ `FDA` ∪ `LEG`.
- Because channel use drifts, any count of one channel is divided by that channel's own trailing 63-session universe total (N8), and any channel flag is compared within a date.

**N4. Daily flags per security and session *k*** (R-window, known from row *k*+1):
- `nx[k]`: non-LIST articles. `nf[k]`: FOC articles. `nl[k]`: LIST articles. `n_g[k]`: non-LIST articles in group *g*.
- `NEWS[k]`: `nx` ≥ 1. `NONEWS[k]`: `nx` = 0 and `nl` = 0. `LISTONLY[k]`: `nx` = 0, `nl` ≥ 1.
- `HARD[k]`: a non-LIST article in `CORP`. `HARDF[k]`: a FOC article in `CORP`.
- `SOFTONLY[k]`: `NEWS`, no article in `CORP`, none in `ANA`. `ANAONLY[k]`: `NEWS`, every non-LIST article is in `ANA`.
- `ERNX[k]`: a NARROW article in the `earnings` channel in the R-window of *k* or *k*−1. "Non-earnings" means `ERNX[k]` = 0. This keeps news theses from being post-earnings drift.
- `EVG[k]`: the set of channel groups among the non-LIST articles. One *event* = security × session × group.

**N5. Returns and volume.**
- `ar[t]` = `ret[t]` minus the equal-weighted mean `ret[t]` of universe members in the same `sic2` (at least 8 names; else all members). `ar_on`, `ar_id`: the same for `r_on`, `r_id`.
- `σ63[t]` = std of `ar` over *t*−63 … *t*−1; `σon`, `σid` likewise for `ar_on`, `ar_id`.
- `z[k]` = `ar[k]` / `σ63[k]`, clipped to ±6. `g[k]` = `ar_on[k]` / `σon[k]`, `zi[k]` = `ar_id[k]` / `σid[k]`, both clipped to ±6.
- `CAR(a, b)` = sum of `ar` over sessions *a* … *b*. `z2[k]` = `CAR(k, k+1)` / (`σ63[k]`·√2), usable from row *k*+2.
- `av[k]` = `dv[k]` / median `dv` over *k*−63 … *k*−1. `dv63` = mean dollar volume over the trailing 63 sessions.
- Drop days with `ret_suspect`. "Size half" = universe rank ≤ 1,000 (large) or > 1,000 (small).

**N6. From an event to a daily score.** A value *x* is placed at a start row *s* (default *s* = *k*+1 for an R-window event on *k*).
- `HOLD(x, s, H)`: the score is *x* in rows *s* … *s*+*H*−1. `DECAY(x, s, H)`: *x*·(1 − (*t*−*s*)/*H*) in the same rows.
- A newer event of the same thesis for the same security replaces the older one unless the thesis says "stack" (sum).
- Names with no live event have score 0. Scores are standardised across names with a live event that day; on days with fewer than 30 live names the score is 0 for all. "Within size half" means standardise separately in each half.

**N7. Fixed text rules.** Tokens: lower-case, strip HTML, split on non-alphanumerics. Applied to `title` + `teaser` unless stated; all use `known_safe`.
- Title features: `tlen` (token count), `has_num` (a digit), `has_q` (a question mark), `W_AMT` (a dollar amount: `$`, a number, and optionally million/billion/m/b/mm/bn; converted to dollars, largest match).
- Dictionaries: Loughran-McDonald word lists **as published with the 2011 paper** (negative, positive, uncertainty, litigious, weak modal; built on 10-K filings of 1994-2008, so no look-ahead for 2012+; later revisions must not be used). Alternative: the Harvard General Inquirer IV-4 negative and positive categories (older). `DIR(article)` = (pos − neg) / (pos + neg + 1), a positive word within three tokens after a negator (no, not, never, without, fails) counting as negative.
- Small word lists fixed here (stems match inflections):
  - `W_HEDGE`: may, might, could, reportedly, said, sources, familiar, speculation, chatter, unconfirmed, considering, exploring, weighing, mulling, potential, possible.
  - `W_DENY`: denies, denied, deny, refutes, dismisses, "no plans", "not in talks", declines.
  - `W_DEAL`: "to acquire", "to be acquired", "definitive agreement", "merger agreement", agrees, agreed, completes, completed, confirms.
  - `W_PRICED`: prices, priced, pricing. `W_CONV`: convertible, notes.
  - `W_CEO`: ceo, "chief executive". `W_CFO`: cfo, "chief financial". `W_DEPART`: resigns, resignation, "steps down", departs, departure, terminated, fired, ousted, leaves. `W_RETIRE`: retire, retires, retirement.
  - `W_UP`: raises, raised, increases, hikes, boosts, lifts, initiates, special. `W_CUT`: cuts, reduces, suspends, eliminates, slashes, lowers, withdraws, warns, below.
  - `W_APPROVE`: approves, approval, approved, clearance, cleared. `W_REJECT`: "complete response", crl, rejects, refuse, "clinical hold", fails, failed, misses, discontinues.
  - `W_GOV`: investigation, probe, subpoena, doj, sec, ftc, indicted, charges, fraud. `W_CLASS`: "class action", shareholders, investors, reminder, deadline, "law firm", "law offices". `W_SETTLE`: settles, settlement, resolved.
  - `W_BUY`: buys, bought, purchases, purchased. `W_SELL`: sells, sold, unloads.
  - `W_STAKE`: stake, activist, 13d, urges, nominates, "letter to". `W_LOCKUP`: lockup, "lock-up", "quiet period".
  - `W_RSPLIT`: reverse. `W_SPIN`: "spin-off", spinoff, divest, divestiture.
  - `W_HALT`: halt, halted, resumes. `W_EXCL`: exclusive. `W_UPD`: update, updated, correction.
  - `W_CALL`: call, calls, bullish. `W_PUT`: put, puts, bearish.
  - `W_MOVE`: moving, higher, lower, surging, soaring, jumping, plunging, falling, sliding, tumbling, rallying.
  - `W_PARTNER`: partnership, collaboration, agreement, selects, selected, supplier, customer, contract.
- *Explainer*: a FOC article whose title starts with why, what or how and which carries the `movers` channel or a `W_MOVE` word. It is written after a price move to explain it.

**N8. Attention counts, comparable over time.**
- `G[k]` = trailing 63-session mean of the universe's total non-LIST articles per session (per channel where a single channel is counted). `c[k]` = `nx[k]` × `G_ref` / `G[k]`, with `G_ref` any fixed constant (it only sets the scale), so `c` does not trend with Benzinga's output.
- `C_L[t]` = Σ `c` over *t*−*L* … *t*−1. Expected `μ_L[t]` = *L* × mean of `c` over *t*−*L*−252 … *t*−*L*−1.
- Abnormal attention `AN_L[t]` = (`C_L` − `μ_L`) / √(`μ_L` + 1).
- Coverage residual `COVR[t]` = residual of log(1 + `C_252`) in a cross-sectional regression (per date) on log market cap, log `dv63`, `σ63` and a size-half dummy. Positive = more covered than its size and liquidity explain.

**N9. Co-mention graphs, point in time, built from `AT` directly.**
- `G12`: at each month end *m*, take articles with 2-5 mapped tickers, not LIST, with `known` in the 252 sessions to *m*. Each article adds 1/(`n_tickers` − 1) to each pair. Keep pairs with at least 2 articles; for each security keep its 20 heaviest partners; normalise its weights `w_AB` to sum to 1. Used from the first session after *m* until the next rebuild.
- `G2`: the same from two-ticker articles only, excluding `ANA` and `WRAP` articles, at least 3 articles per pair.
- A thesis that uses the article itself as the link (event time) says so and needs no graph.

---

## A. Price moves with and without news

#### NW1 · `nonews_reversal` — one-day moves with no article revert
- **Thesis:** A move on a day with no article is mostly liquidity or noise trading and reverts; public news days carry information and revert less. The absence of news is itself the signal.
- **Origin:** Tetlock (2010), *checked*; Chan (2003), *checked*.
- **Type · horizon:** reversal and overreaction · days
- **Inputs:** `NONEWS` (N4), `z` (N5); both known in row *k*+1.
- **Construction:** In row *t*: *x* = −`z[t−1]` if `NONEWS[t−1]`, else no position. Also require no non-LIST article in the K-window of *t* (fresh news would explain the move after the fact). Standardise across live names.
- **Variants:** (a) as stated; (b) only |`z`| ≥ 1; (c) three-day: −Σ`z` over *t*−3 … *t*−1 with all three days `NONEWS`; (d) full spread −`z`·(1 − 2·`NEWS`), which adds NW2's leg; (e) within size half. Expect (b) in the small half to be strongest.
- **Predictions:** positive; stronger in the small half, in low dollar volume, and when `av[t−1]` is high (volume without news). Doubt it if reversal after no-news days is no larger than after news days.
- **Closest known factor / old idea:** short-term reversal; old `dx_jev_mat_reversal` (LLM materiality) and `rx_news_rev1_nonews` (move relative to co-mentioned peers). Here the mask is plain article presence, on the stock's own industry-adjusted move, in the top 2,000.
- **Priority:** A. Published, structural, and the small half has many no-news days.

#### NW2 · `news_day_continuation` — hard-news moves keep going
- **Thesis:** Investors under-react to firm news: the return on a day with a hard corporate article continues for several days without reversing.
- **Origin:** Jiang, Li and Wang (2021), *checked*; they split returns intraday, we split by day.
- **Type · horizon:** momentum and drift · weeks
- **Inputs:** `HARD`, `HARDF`, `ERNX` (N4), `z`; known in row *k*+1.
- **Construction:** Event: `HARDF[k]` and not `ERNX[k]` and |`z[k]`| ≥ 0.5. *x* = `z[k]`. `DECAY(x, k+1, 5)`.
- **Variants:** (a) as stated; (b) any `NEWS` day; (c) `HARD` but not focused; (d) earnings days included; (e) *H* = 3, 5, 10. Expect (a) with *H* = 5.
- **Predictions:** positive; stronger in the small half, on low-coverage names (`COVR` < 0) and on busy days (NW71). Doubt it if hard-news moves revert as much as no-news moves.
- **Closest known factor / old idea:** post-earnings drift, but earnings days are excluded; old `dx_jev_news_drift` needed LLM direction, this uses the price reaction as direction.
- **Priority:** A. The natural partner of NW1 and the base case for most event theses below.

#### NW3 · `bad_news_drift_asymmetry` — bad news drifts, good news overshoots
- **Thesis:** Bad news travels slowly (holders are reluctant to sell, short-selling is costly), while good news attracts attention-driven buying that overshoots. So negative news-day moves continue and positive ones partly reverse.
- **Origin:** Frank and Sanati (2018), *checked*; Chan (2003), *checked*; Hong, Lim and Stein (2000), *from memory*.
- **Type · horizon:** momentum and drift · weeks
- **Inputs:** as NW2.
- **Construction:** Event: `HARD[k]`, not `ERNX[k]`, |`z[k]`| ≥ 1. If `z[k]` < 0: *x* = `z[k]`. If `z[k]` > 0: *x* = −λ·`z[k]` with λ = 0.5. `HOLD(x, k+1, 10)`.
- **Variants:** (a) λ = 0.5; (b) negative leg only (λ = 0, positive events dropped); (c) λ = 1; (d) *H* = 5, 10, 21; (e) small half only. Expect (b) to be the most robust and the positive-leg reversal to live in the small half.
- **Predictions:** negative leg positive in both halves; positive-leg reversal stronger where retail attention is high (`PROMO` history, NW33) and in 2020-2021. Doubt it if negative news-day moves revert.
- **Closest known factor / old idea:** NW2 with an asymmetry; old `dx_jev_news_drift_short` (LLM, short side first).
- **Priority:** A. A sharp, falsifiable sign pattern.

#### NW4 · `overnight_news_gap_drift` — gaps on overnight news continue
- **Thesis:** Most identified news arrives outside trading hours. A gap that opens on a hard article is information and is completed over the next days, especially when negative.
- **Origin:** adapted from Boudoukh, Feldman, Kogan and Richardson (2019), *checked*, who show that identified news explains overnight moves; the drift test is new.
- **Type · horizon:** event-driven · days
- **Inputs:** K-window articles in slot `OVN` (known by 15:30 of *t*); `g[t]` (uses the open of *t*).
- **Construction:** In row *t*: event if a FOC `CORP` article is in the K-window of *t* in slot `OVN`, no NARROW `earnings` article is known for the security in the K-windows of *t*−1 and *t*, and |`g[t]`| ≥ 1. *x* = `g[t]`. `HOLD(x, t, 3)`. The move from the open to 15:30 is not seen; the 15:30-price version should replace `g` with the return from the previous close to 15:30.
- **Variants:** (a) as stated; (b) negative gaps only; (c) `AH` only (after-close releases, where firms place bad news); (d) lagged one day on daily bars only: *x* = `z[t]` in row *t*+1; (e) *H* = 1, 3, 5. Expect (b).
- **Predictions:** positive; stronger for negative gaps, the small half, Friday-evening and weekend items. Doubt it if news gaps fade like the no-news gaps of NW5.
- **Closest known factor / old idea:** overnight momentum or reversal in the price cluster; the article and its slot are what is added.
- **Priority:** A. Uses the timestamp, which daily data alone cannot.

#### NW5 · `nonews_gap_fade` — gaps with no article fade
- **Thesis:** An opening gap with no article behind it is order imbalance or attention at the open and is given back.
- **Origin:** adapted from Berkman, Koch, Tuttle and Zhang (2012), *from memory*; the news filter is new.
- **Type · horizon:** reversal and overreaction · days
- **Inputs:** K-window of *t*; `g[t]` (open of *t*).
- **Construction:** In row *t*: if the K-window of *t* holds no non-LIST article and |`g[t]`| ≥ 1.5: *x* = −`g[t]`. `HOLD(x, t, 1)`.
- **Variants:** (a) as stated; (b) threshold 1 or 2; (c) `LISTONLY` gaps (the stock made a pre-market movers list but has no story); (d) positive gaps only; (e) *H* = 3. Expect (c) and (d).
- **Predictions:** positive; stronger for positive gaps and the small half. Doubt it if the fade is the same with and without news.
- **Closest known factor / old idea:** overnight reversal (price cluster). Adds the news mask; NW4 is the opposite leg.
- **Priority:** B. Much of the fade may happen before 15:30.

#### NW6 · `intraday_news_late_absorb` — news late in the session is absorbed less
- **Thesis:** An article at 14:30 leaves the market 90 minutes to price it; one at 09:45 leaves a full day. The later the article, the more of the reaction is left for the following days.
- **Origin:** new.
- **Type · horizon:** momentum and drift · days
- **Inputs:** `published` time of FOC `CORP` articles in slot `DAY` or `LATE`; `zi[k]`; row *k*+1.
- **Construction:** Event: first FOC `CORP` article of session *k* is published at time τ in 09:30-16:00, with no `OVN` article for *k*, not `ERNX`. `late` = (τ − 09:30) / 6.5h in [0, 1]. *x* = `zi[k]` × `late`. `DECAY(x, k+1, 3)`.
- **Variants:** (a) as stated; (b) three buckets (before 12:00, 12:00-14:00, after 14:00) as separate alphas; (c) 15:30-16:00 only; (d) `z[k]` in place of `zi[k]`; (e) *H* = 1, 3, 5. Expect the after-14:00 bucket.
- **Predictions:** positive, increasing in `late`. Doubt it if morning and afternoon news drift alike.
- **Closest known factor / old idea:** NW2; adds time of day. No old idea used the timestamp within the session.
- **Priority:** B. Cheap to test and specific to timestamped data.

#### NW7 · `large_move_no_news_reversal` — big shocks with no story revert over weeks
- **Thesis:** A shock above 2.5 standard deviations with no article before, on or after it is not information; it reverses over two to four weeks. If the only coverage is a movers list, the list adds attention to a move with no cause, and the reversal is larger.
- **Origin:** Savor (2012), *checked* (he used analyst reports as the information proxy); Kumar, Ruenzi and Ungeheuer, *checked*.
- **Type · horizon:** reversal and overreaction · weeks
- **Inputs:** `z[k]`; `nx` in the R-windows of *k*−1 and *k* and the K-window of *k*+1; row *k*+1.
- **Construction:** Event: |`z[k]`| ≥ 2.5; `nx[k−1]` = `nx[k]` = 0; no non-LIST article in the K-window of *k*+1. *x* = −`z[k]`. `DECAY(x, k+1, 10)`. If a non-LIST article appears later, keep the position (the event was defined point in time).
- **Variants:** (a) as stated; (b) `LISTONLY[k]` only; (c) threshold 2 or 3; (d) *H* = 5, 10, 21; (e) the contrast leg: +`z[k]` when `HARDF[k]` (drift), as a separate alpha. Expect (b) in the small half.
- **Predictions:** positive; stronger for up-moves (attention buying) and the small half. Doubt it if large no-news moves continue.
- **Closest known factor / old idea:** short-term reversal in the tail; NW1 is the one-day, all-moves version. Old `dx_jev_mat_reversal` used LLM materiality.
- **Priority:** A. Tail events with a clean information proxy.

#### NW8 · `soft_news_reversal` — moves on commentary-only days revert
- **Thesis:** Trading ideas, option alerts and general commentary draw attention but contain no new fact. A move on a day whose only articles are of this kind is attention-driven and reverts, perhaps more than a no-news move.
- **Origin:** new; the channel version of the old LLM idea "many articles, nothing material".
- **Type · horizon:** reversal and overreaction · days
- **Inputs:** `SOFTONLY` (N4), `z`; row *k*+1.
- **Construction:** Event: `SOFTONLY[k]` and |`z[k]`| ≥ 1. *x* = −`z[k]`. `DECAY(x, k+1, 5)`.
- **Variants:** (a) as stated; (b) every non-LIST article carries a `PROMO` channel; (c) `ANAONLY` days as a separate alpha (sign unclear: Savor's result predicts drift there, see NW69); (d) *H* = 3, 5, 10; (e) weight by `nx[k]` (more chatter, more overshoot). Expect (b) in the small half.
- **Predictions:** positive; stronger for up-moves and in 2020-2023, when retail-oriented output grew. Doubt it if soft-only days revert less than `NONEWS` days.
- **Closest known factor / old idea:** short-term reversal; old `dx_attention_no_materiality` (LLM, 1.22 best). Channels replace the LLM.
- **Priority:** A. Recovers a strong old idea without the LLM.

#### NW9 · `news_volume_momentum` — heavy volume continues on news days, reverts on quiet days
- **Thesis:** High volume on a news day is informed trading being revealed, and the return continues; high volume without news is a liquidity shock, and the return reverts.
- **Origin:** Tetlock (2010), *checked*.
- **Type · horizon:** momentum and drift · weeks
- **Inputs:** `z`, `av`, `NEWS`, `NONEWS`, `ERNX`; row *k*+1.
- **Construction:** *v* = clip(log `av[k]`, 0, 2). If `NEWS[k]` and not `ERNX[k]`: *x* = `z[k]`·*v*. If `NONEWS[k]`: *x* = −`z[k]`·*v*. `DECAY(x, k+1, 10)`.
- **Variants:** (a) both legs; (b) news leg only; (c) no-news leg only; (d) *H* = 5, 10; (e) `HARD` in place of `NEWS`. Expect (a) in the small half.
- **Predictions:** positive; stronger in small and illiquid names, as in the paper. Doubt it if the news leg is negative (then NW10 is the right reading).
- **Closest known factor / old idea:** volume-conditioned reversal (price cluster); the news split is added.
- **Priority:** B. Competes directly with NW10; the pair is informative either way.

#### NW10 · `quiet_news_low_volume_drift` — news that few traded on
- **Thesis:** A hard article with a price reaction but below-normal volume was noticed by few. The rest of the market catches up later.
- **Origin:** adapted from Hou, Peng and Xiong (2009), *from memory* (low volume as inattention, for earnings).
- **Type · horizon:** momentum and drift · weeks
- **Inputs:** `HARDF`, `z`, `av`; row *k*+1.
- **Construction:** Event: `HARDF[k]`, not `ERNX[k]`, |`z[k]`| ≥ 0.5, `av[k]` < 1. *x* = `z[k]`. `DECAY(x, k+1, 10)`.
- **Variants:** (a) as stated; (b) `av` < 0.8; (c) `av` < 1.2; (d) *H* = 5, 21; (e) single-article days only (`nx[k]` = 1). Expect (e).
- **Predictions:** positive; stronger in the small half and for low `COVR`. Doubt it if drift rises with volume (NW9).
- **Closest known factor / old idea:** NW2 with an inattention filter.
- **Priority:** B. Opposite prediction to NW9 on the same events.

#### NW11 · `pre_news_runup_fade` — the market moved before the article
- **Thesis:** When the price runs in the direction of the news before the first article, part of the market already knew. The announcement brings in late buyers and the pre-news run-up is partly given back ("buy the rumour, sell the news").
- **Origin:** new.
- **Type · horizon:** reversal and overreaction · weeks
- **Inputs:** `HARDF[k]`; `nx` over *k*−10 … *k*−1; `CAR(k−5, k−1)`; `z[k]`; row *k*+1.
- **Construction:** Event: `HARDF[k]`, not `ERNX[k]`, no non-LIST article in *k*−10 … *k*−1. `pre` = `CAR(k−5, k−1)` / (`σ63`·√5). If |`pre`| ≥ 1, |`z[k]`| ≥ 0.5 and sign(`pre`) = sign(`z[k]`): *x* = −`pre`. `HOLD(x, k+1, 10)`.
- **Variants:** (a) as stated; (b) run-up window 3 or 10 sessions; (c) the opposite-sign case: *x* = `z[k]` (news that contradicts the run-up is a true surprise); (d) same-day version: |`g[k]`| ≥ 1.5 with no `OVN` article and the first article in slot `DAY`: *x* = −`g[k]`; (e) *H* = 5, 21. Expect (a).
- **Predictions:** positive for (a). The competing story is that the run-up was informed trading and the confirmed news drifts on, which flips the sign; either result is usable. Stronger in the small half and for `MNA`, `CON`, `FDA` events.
- **Closest known factor / old idea:** short-term reversal conditioned on a news arrival; no old idea.
- **Priority:** B. A real question from the brief with a clear construction.

#### NW12 · `ignored_news_dictionary` — a directional article the price ignored
- **Thesis:** A hard article with clear positive or negative wording that produces no price move has not been processed; the move comes later.
- **Origin:** new construction of the old LLM idea `dx_news_price_divergence`; dictionary from Loughran and McDonald (2011), *from memory*.
- **Type · horizon:** momentum and drift · weeks
- **Inputs:** `DIR` of FOC `CORP` articles (N7, `known_safe`); `z[k]`; row *k*+1.
- **Construction:** `D[k]` = mean `DIR` over the FOC `CORP` articles of session *k*. Event: |`D[k]`| ≥ 0.3, |`z[k]`| < 0.5, not `ERNX[k]`. *x* = sign(`D`)·min(|`D`|, 1). `HOLD(x, k+1, 10)`.
- **Variants:** (a) as stated; (b) direction from a fixed channel prior in place of the dictionary: +1 for `CON`, buybacks, dividends with `W_UP`; −1 for `offerings`, `LEG`, dividends with `W_CUT`; (c) |`z`| < 0.75; (d) *H* = 5, 21; (e) small half only. Expect (b), since channel priors are less noisy than word counts on short titles.
- **Predictions:** positive; stronger in the small half and at low `av[k]`. Doubt it if `D` does not agree in sign with `z` on days when the price did react (agreement under 55% means the dictionary does not measure direction).
- **Closest known factor / old idea:** old `dx_news_price_divergence` (1.13 with LLM). The direction source is new.
- **Priority:** B. Depends on a dictionary working on headlines.

#### NW13 · `focused_vs_shared_move` — the story is about this stock alone
- **Thesis:** A move on an article that names only this stock is firm-specific and persists. A move on a story shared with two to five tickers is partly category co-movement and partly belongs to the other names; it reverts.
- **Origin:** new.
- **Type · horizon:** reversal and overreaction · days
- **Inputs:** `n_tickers` of the day's non-LIST articles; `z`; row *k*+1.
- **Construction:** Event: `NEWS[k]`, |`z[k]`| ≥ 1, not `ERNX[k]`. *s* = +1 if every non-LIST article is FOC; −1 if none is FOC; 0 otherwise. *x* = *s*·`z[k]`. `DECAY(x, k+1, 3)`.
- **Variants:** (a) as stated; (b) shared leg only; (c) focused leg only; (d) *H* = 1, 5; (e) shared leg split by same or different `sic2` of the co-tagged names. Expect (b) to carry the reversal.
- **Predictions:** positive. Doubt it if shared-story moves continue as much as focused ones.
- **Closest known factor / old idea:** NW1 and NW2; `n_tickers` as an information-specificity measure is new.
- **Priority:** B. One field, clear contrast.

#### NW14 · `thin_coverage_news_drift` — one article versus a pile
- **Thesis:** A hard event covered by a single item is disseminated narrowly and priced slowly. An event with many articles is priced the same day, or overshot.
- **Origin:** adapted from Peress (2008), *from memory* (more coverage, less earnings drift).
- **Type · horizon:** momentum and drift · weeks
- **Inputs:** `nx[k]`, `HARD`, `z`; row *k*+1.
- **Construction:** Event: `HARD[k]`, not `ERNX[k]`, |`z[k]`| ≥ 0.5. *c* = +1 if `nx[k]` = 1; 0 if 2-5; −1 if ≥ 6. *x* = *c*·`z[k]`. `DECAY(x, k+1, 10)`.
- **Variants:** (a) as stated; (b) count relative to the security's own median `nx` on its news days over the trailing 252 sessions; (c) total `body_len` in place of the count (2019 on); (d) *H* = 5, 21; (e) thin leg only. Expect (e).
- **Predictions:** positive; stronger in the small half. Doubt it if drift rises with the article count (materiality dominating attention).
- **Closest known factor / old idea:** NW2; old `dx_attention_no_materiality` is related to the heavy leg.
- **Priority:** B. Tests attention against materiality directly.

#### NW15 · `multi_type_news_day` — several kinds of news at once
- **Thesis:** A day with two or more different hard event types (say results, a management change and a financing) is complex to value, and the reaction is completed slowly.
- **Origin:** adapted from Boudoukh et al. (2019), *checked* (days with multiple news types carry a large share of volatility); the drift claim is new.
- **Type · horizon:** momentum and drift · weeks
- **Inputs:** `EVG[k]`, `z`; row *k*+1.
- **Construction:** Event: `EVG[k]` holds at least two groups from `CORP`; |`z[k]`| ≥ 0.5. Earnings days are allowed here. *x* = `z[k]`. `DECAY(x, k+1, 10)`.
- **Variants:** (a) two or more; (b) three or more; (c) earnings days excluded; (d) *H* = 5, 21. Expect (a).
- **Predictions:** positive and larger than the single-type drift of NW2. Doubt it if multi-type days simply behave like heavy-coverage days (NW14's negative leg).
- **Closest known factor / old idea:** post-earnings drift on bundled announcements.
- **Priority:** C. Overlaps earnings days; the incremental part may be small.

#### NW16 · `brief_only_news` — a flash with no story
- **Thesis:** A headline-only item is a raw flash with no interpretation; fewer readers act on it, so its move continues. A full story means the newsroom judged it important and explained it.
- **Origin:** new.
- **Type · horizon:** momentum and drift · days
- **Inputs:** `body_len` of FOC `CORP` articles; `z`; row *k*+1.
- **Construction:** Event: `HARDF[k]`, not `ERNX[k]`, |`z[k]`| ≥ 0.5. *b* = +1 if every FOC `CORP` article has `body_len` = 0; −1 if any has `body_len` above that calendar quarter's median positive body length (computed on earlier quarters only); else 0. *x* = *b*·`z[k]`. `DECAY(x, k+1, 3)`. Report by year: the no-body share swings from 12% to 57%.
- **Variants:** (a) as stated; (b) brief leg only; (c) 2019-2023 only; (d) *H* = 5. Expect (b).
- **Predictions:** positive. Doubt it if the sign changes between years with high and low no-body shares, which would mean the field reflects editorial practice only.
- **Closest known factor / old idea:** NW14; body length as depth of coverage.
- **Priority:** C. The field is uneven before 2019.

#### NW17 · `gap_fade_intraday_sign` — the session disagreed with the gap
- **Thesis:** On overnight news, the open is set by the first, least-informed reaction. If the stock then trades the other way all session, the intraday direction is the considered view and persists.
- **Origin:** adapted from Lou, Polk and Skouras (2019), *from memory* (overnight and intraday clienteles differ).
- **Type · horizon:** momentum and drift · days
- **Inputs:** `OVN` FOC `CORP` article for *k*; `g[k]`, `zi[k]`; row *k*+1.
- **Construction:** Event: FOC `CORP` article in slot `OVN` of *k*, |`g[k]`| ≥ 1, |`zi[k]`| ≥ 0.5, sign(`zi`) ≠ sign(`g`). *x* = `zi[k]`. `DECAY(x, k+1, 3)`.
- **Variants:** (a) as stated; (b) the gap-and-go case (same signs): *x* = `z[k]`; (c) earnings days included; (d) *H* = 1, 5. Expect (a).
- **Predictions:** positive. Doubt it if the day after continues the gap instead.
- **Closest known factor / old idea:** overnight-intraday tug of war (price cluster), restricted to news events.
- **Priority:** B. Simple and specific.

#### NW18 · `monthly_news_nonews` — a month of news versus a month of silence
- **Thesis:** Over a month, losers with headlines keep falling, while extreme movers with no headline reverse.
- **Origin:** Chan (2003), *checked*.
- **Type · horizon:** momentum and drift · 1-3 months
- **Inputs:** `nf`, `nl`, `nx` over *t*−21 … *t*−1; `CAR(t−21, t−1)`.
- **Construction:** `P` = `CAR(t−21, t−1)` / (`σ63`·√21). `NM` = 1 if any FOC non-`ANA` article in the window; `QM` = 1 if no article of any kind. If `NM` and `P` < −1: *x* = `P`. If `QM` and |`P`| > 1: *x* = −`P`. Else 0. Recomputed daily; standardise within size half.
- **Variants:** (a) as stated; (b) formation 42 sessions; (c) news leg for both signs; (d) the no-news leg only; (e) month-end formation, held one month, as in the paper. Expect (d) in the small half.
- **Predictions:** positive; concentrated in small, illiquid names, as in the paper. Doubt it if no-news extreme months continue.
- **Closest known factor / old idea:** one-month reversal and momentum; the news split is added. Not in the old library at this horizon.
- **Priority:** B. Old, well-known result; the small half suits it.

#### NW19 · `news_day_momentum` — momentum earned on news days
- **Thesis:** The part of a stock's past-year return that came on news days reflects information that is still being absorbed; the part that came on no-news days reflects price pressure. The first continues, the second does not.
- **Origin:** new; extends Jiang, Li and Wang (2021), *checked*, to the 12-month formation window.
- **Type · horizon:** momentum and drift · 1-3 months
- **Inputs:** `ar`, `NEWS`, `NONEWS`, `ERNX` over *t*−252 … *t*−22.
- **Construction:** `NMOM` = Σ `ar[j]` over days with `NEWS[j]` and not `ERNX[j]`; `QMOM` = Σ `ar[j]` over days with `NONEWS[j]`. Score = zscore(`NMOM`) − zscore(`QMOM`), cross-sectional, within size half. Needs at least 10 news days.
- **Variants:** (a) as stated; (b) `NMOM` alone; (c) −`QMOM` alone; (d) window 126; (e) `HARD` days only, or earnings days added to `NMOM`. Expect (a).
- **Predictions:** positive; stronger for names with 10-40% news days. Doubt it if `QMOM` predicts returns as positively as `NMOM`.
- **Closest known factor / old idea:** 12-1 momentum. The score is roughly momentum-neutral by construction, which is the point.
- **Priority:** A. Novel, slow, and orthogonal to plain momentum.

#### NW20 · `news_day_sign_balance` — a run of good or bad news days
- **Thesis:** News comes in runs: after two bad-news days in a quarter, more follow, and investors price each one singly. The count of signed news days predicts drift better than the size of any one.
- **Origin:** adapted from Da, Gurun and Warachka (2014), *from memory* (continuous information and momentum).
- **Type · horizon:** momentum and drift · 1-3 months
- **Inputs:** `HARD`, `z` over *t*−63 … *t*−1.
- **Construction:** `up` = number of `HARD` days with `z` ≥ 0.5; `dn` = number with `z` ≤ −0.5. Score = (`up` − `dn`) / √(`up` + `dn` + 1).
- **Variants:** (a) as stated; (b) window 126; (c) `dn` ≥ 2 only, score −`dn`; (d) sign(`CAR(t−252, t−22)`) × (share of news days with the same sign), the "frog in the pan" form; (e) `NEWS` in place of `HARD`. Expect (c).
- **Predictions:** positive; the bad-news side stronger. Doubt it if a single large news day predicts better than the count.
- **Closest known factor / old idea:** momentum and information discreteness; news days replace all days.
- **Priority:** B. Simple and slow.

#### NW21 · `movers_list_fade` — on the movers list
- **Thesis:** Stocks in a movers list draw retail attention whichever way they moved. Attention buying leaves both winners and losers overpriced.
- **Origin:** Kumar, Ruenzi and Ungeheuer, *checked* (working paper); they rank by return, we use the published lists.
- **Type · horizon:** reversal and overreaction · weeks
- **Inputs:** `AT` rows with the `movers` channel and `n_tickers` ≥ 6; R-window; row *k*+1.
- **Construction:** `ML[k]` = 1 if the security is in such an article. Score in row *t* = −(number of sessions in *t*−21 … *t*−1 with `ML` = 1), stacked, within size half.
- **Variants:** (a) as stated; (b) signed fade: −`z[k]`, `DECAY` 5; (c) only when `HARD[k]` = 0; (d) winners only; (e) window 5. Expect (c).
- **Predictions:** positive; stronger in the small half and for winners. Doubt it if the result vanishes after volatility neutralisation (list names are volatile).
- **Closest known factor / old idea:** maximum daily return and idiosyncratic volatility; the list is the attention channel itself.
- **Priority:** B. Benzinga's lists are what retail traders read.

#### NW22 · `explainer_only_fade` — an article written to explain the move
- **Thesis:** An explainer is produced because the stock moved. If no hard article exists around it, the explanation is weak and the move is attention; it fades.
- **Origin:** new; specific to how this newsroom works.
- **Type · horizon:** reversal and overreaction · days
- **Inputs:** explainer flag (N7), `HARD` over *k*−1 … *k*, `z`; row *k*+1.
- **Construction:** Event: every non-LIST article of *k* is an explainer, `HARD[k−1]` = `HARD[k]` = 0, |`z[k]`| ≥ 1.5. *x* = −`z[k]`. `DECAY(x, k+1, 5)`.
- **Variants:** (a) as stated; (b) threshold 1; (c) the contrast: explainer plus a hard article, *x* = +`z[k]`; (d) *H* = 3, 10. Expect (a).
- **Predictions:** positive. Mostly 2018 on. Doubt it if explainer-only moves continue.
- **Closest known factor / old idea:** NW7 and NW8; a narrower mask.
- **Priority:** C. Depends on a title rule and a short history.

#### NW23 · `news_volume_no_price` — heavy trading on news, no price change
- **Thesis:** High volume on a hard article with a flat price means investors disagree. With short-selling constraints the optimists set the price, and it drifts down as views converge.
- **Origin:** adapted from Bali, Bodnaruk, Scherbina and Tang (2018), *checked*.
- **Type · horizon:** event-driven · weeks
- **Inputs:** `HARDF`, `z`, `av`; row *k*+1.
- **Construction:** Event: `HARDF[k]`, `av[k]` ≥ 2, |`z[k]`| < 0.5. *x* = −1. `HOLD(x, k+1, 21)`.
- **Variants:** (a) as stated; (b) `av` ≥ 3; (c) small half only; (d) *H* = 10. The competing sign (+1, the high-volume premium of Gervais, Kaniel and Mingelgrin, *from memory*) is read from the same test.
- **Predictions:** positive (the names underperform); stronger in the small half. Doubt it if they outperform, which would support the visibility story.
- **Closest known factor / old idea:** high-volume premium, disagreement.
- **Priority:** C. Two published stories with opposite signs.

#### NW24 · `edited_article_developing` — the article was revised later
- **Thesis:** An article edited more than an hour after publication marks a developing story. The direction since publication continues while the story develops.
- **Origin:** new; uses how the data is produced.
- **Type · horizon:** momentum and drift · days
- **Inputs:** `last_updated` − `published` of FOC non-LIST articles. The edit is known from the session *e* whose 15:30 cut-off first follows `last_updated`. Only the fact and time of the edit are used, not the edited text.
- **Construction:** Event: edit gap between 1 hour and 3 sessions, *e* > *k*. *x* = sign(`CAR(k, e−1)`). `HOLD(x, e, 5)`.
- **Variants:** (a) as stated; (b) `CORP` articles only; (c) unsigned, as a volatility conditioner; (d) *H* = 3. Expect (b).
- **Predictions:** positive. Too sparse in 2017-2020 (under 0.2% of articles). Doubt it if edits are mostly typo fixes with no relation to returns.
- **Closest known factor / old idea:** none.
- **Priority:** C. Sparse, but unique to this table.

## B. Attention and coverage

#### NW25 · `no_media_premium` — less covered than size explains
- **Thesis:** Stocks with little coverage are held by fewer investors, who demand a premium for holding an unrecognised name.
- **Origin:** Fang and Peress (2009), *checked*.
- **Type · horizon:** risk premia and quality · 3-12 months
- **Inputs:** `COVR` (N8), from articles known through *t*−1 and market cap, dollar volume and volatility through *t*−1.
- **Construction:** Score = −`COVR[t]`, standardised within size half. Monthly refresh is enough.
- **Variants:** (a) as stated; (b) coverage counted without `ANA` and `ERNG` articles (editorial choice only); (c) window 126; (d) a zero-coverage dummy within the small half; (e) FOC articles only. Expect (b).
- **Predictions:** positive; stronger in the small half and for low institutional ownership (cross-source). Doubt it if the sign is negative in both 2012-2019 and 2020-2023 (coverage then proxies for quality or momentum).
- **Closest known factor / old idea:** size and illiquidity, which the residual removes; analyst-coverage neglect. Not in the old library.
- **Priority:** B. Classic result, later evidence mixed; the small half is where it should live.

#### NW26 · `attention_spike_fade` — a burst of coverage
- **Thesis:** An unusual burst of articles pulls in attention-driven buyers; individuals buy what catches their eye and rarely short. The price is pushed up and comes back.
- **Origin:** Barber and Odean (2008), *from memory*; Bali et al. (2018), *checked*.
- **Type · horizon:** reversal and overreaction · weeks
- **Inputs:** `AN_5` (N8) from non-LIST articles outside `ANA` and `ERNG`.
- **Construction:** Score = −`AN_5[t]`, standardised within size half; names with fewer than 5 articles in the baseline year get 0.
- **Variants:** (a) as stated; (b) `AN_1` (yesterday only) and `AN_21`; (c) only `SOFTONLY`-type articles counted; (d) −`AN_21` × 1[`σ21`/`σ252` > 1.5], the unusual-news-flow form of Bali et al.; (e) only when `CAR(t−5, t−1)` > 0. Expect (c) and (e).
- **Predictions:** positive; stronger in the small half, for up-moves, in 2020-2021. Doubt it if high-`AN` names outperform.
- **Closest known factor / old idea:** old `dx_wiki_abn_attention` (−1.03 as written, sign convention not shown in the brief) and `dx_short_news_day` (0.36). Here attention is measured from the news flow itself and earnings and analyst items are excluded.
- **Priority:** B. The old result in this area was strongly signed one way; worth re-measuring cleanly.

#### NW27 · `attention_fade_quiet` — in the news, then silent
- **Thesis:** After a hot spell ends and coverage stops, attention-driven holders drift away and the name returns to being neglected, so the neglect premium restarts from a price that has already corrected.
- **Origin:** new.
- **Type · horizon:** reversal and overreaction · 1-3 months
- **Inputs:** `c` over *t*−63 … *t*−1; `CAR` over the hot window.
- **Construction:** `HOT` = abnormal attention over *t*−63 … *t*−22 (as `AN`, with a baseline of the 252 sessions before). Event state: `HOT` ≥ 2 and no non-LIST article in *t*−21 … *t*−1. Score = −sign(`CAR(t−63, t−22)`) × min(`HOT`, 5) / 5: fade whatever the hot spell did to the price.
- **Variants:** (a) as stated; (b) unsigned +`HOT` (long the newly quiet); (c) windows 42/10 and 126/42; (d) hot spells of `PROMO` and soft articles only. Expect (d).
- **Predictions:** positive. Doubt it if the hot-spell return continues after coverage stops (that would be plain momentum).
- **Closest known factor / old idea:** intermediate reversal; the attention path selects the names.
- **Priority:** C. Plausible; few events per day.

#### NW28 · `news_drought_silence` — quieter than its own habit
- **Thesis:** Managers release good news promptly and sit on bad news. A firm that normally produces news and has gone unusually silent is more likely to be holding something back.
- **Origin:** adapted from Kothari, Shu and Wysocki (2009), *from memory*; Giglio and Shue (2014), *from memory* (the absence of news is information).
- **Type · horizon:** event-driven · 1-3 months
- **Inputs:** dates of the security's FOC non-`ANA` articles in the trailing 504 sessions.
- **Construction:** `gap[t]` = sessions since the last such article. `med` = median gap between consecutive such articles in the 504 sessions before that article (at least 8 articles). `D` = log(`gap` / `med`) if `gap` > 2·`med`, else 0, capped at 3. Score = −`D`. Earnings articles count as firm news, so a gap is normally silence between two results dates.
- **Variants:** (a) as stated; (b) firm-originated groups only (`CON`, `PAY`, `MGT`, guidance); (c) names with `med` ≤ 15 sessions only; (d) threshold 3·`med`. The competing sign (+`D`, neglect premium as in NW25) is read from the same test.
- **Predictions:** positive (silent names underperform); stronger for firms with regular news habits. Doubt it if silent names outperform; then it is NW25 at a shorter horizon.
- **Closest known factor / old idea:** none in the old library.
- **Priority:** B. A clean test of "no news is bad news".

#### NW29 · `share_of_voice_catchup` — neglected names follow their industry
- **Thesis:** Within an industry, the names that take the headlines are priced first. Names with little share of voice for their size react to the same information with a lag.
- **Origin:** adapted from Hou (2007), *from memory* (lead-lag within industries by size); the lead-lag variable is new.
- **Type · horizon:** relative value and pairs · weeks
- **Inputs:** `c` over *t*−63 … *t*−1; `dv63`; `ret` over *t*−5 … *t*−1; `sic2`.
- **Construction:** For industries with at least 8 members: `V` = the stock's share of the industry's `C_63`; `M` = its share of the industry's `dv63`. `NEG` = cross-sectional rank within the industry of (`M` − `V`), scaled to [0, 1]. `LEAD` = `C_63`-weighted mean of the industry's 5-session returns. Score = `NEG` × (`LEAD` − own 5-session return) / (`σ63`·√5).
- **Variants:** (a) as stated; (b) leaders' returns on their `HARD` days only; (c) 1-, 10- and 21-session windows; (d) leaders = the three highest-`V` names; (e) small half followers only. Expect (b) with (e).
- **Predictions:** positive; stronger in the small half. Doubt it if high-`NEG` names do not lag (cross-autocorrelation near zero).
- **Closest known factor / old idea:** industry lead-lag and industry-relative reversal; old `rx_news_peer1` used co-mention edges, this uses attention share.
- **Priority:** B. Uses coverage to choose leader and follower.

#### NW30 · `attention_share_shift` — taking attention from peers
- **Thesis:** A stock whose share of its industry's coverage has risen a lot over a year has been bid up by attention; over the following year it gives ground to its peers.
- **Origin:** adapted from Hillert, Jacobs and Müller (2014), *checked* (coverage and long-run reversal).
- **Type · horizon:** reversal and overreaction · 3-12 months
- **Inputs:** industry shares of `c` over two windows.
- **Construction:** `V1` = share of the industry's count over *t*−126 … *t*−1; `V0` = the same over *t*−378 … *t*−127. Score = −(`V1` − `V0`) / (`V0` + 1/(2·industry size)), winsorised, ranked within industry.
- **Variants:** (a) as stated; (b) 252 against the prior 252; (c) only when `CAR(t−126, t−1)` > 0; (d) soft and `PROMO` articles only. Expect (c).
- **Predictions:** positive. Doubt it if attention gainers keep outperforming for a year.
- **Closest known factor / old idea:** long-term reversal; coverage picks the over-attended names.
- **Priority:** C. Slow and noisy.

#### NW31 · `coverage_reawakening` — the first article in half a year
- **Thesis:** When an uncovered name gets a focused article after a long silence, its investor base widens over the following weeks.
- **Origin:** adapted from Merton (1987), *from memory* (investor recognition).
- **Type · horizon:** momentum and drift · 1-3 months
- **Inputs:** dates of non-LIST articles; row *k*+2.
- **Construction:** Event: a FOC non-`ANA` article on *k* after at least 126 sessions with `nx` = 0. *x* = +1. `HOLD(x, k+2, 42)` (the first reaction day is skipped).
- **Variants:** (a) as stated; (b) *x* = sign(`z[k]`); (c) silence of 63 or 252 sessions; (d) *H* = 21, 63; (e) start at *k*+1. Expect (b).
- **Predictions:** positive; almost all events are in the small half. Doubt it if the first-day pop reverses.
- **Closest known factor / old idea:** NW25 is the level; this is the change.
- **Priority:** C. Few events, but each is clean.

#### NW32 · `media_momentum` — momentum where coverage is heavy
- **Thesis:** Coverage amplifies investors' overreaction to past performance, so momentum is stronger among heavily covered names and reverses later.
- **Origin:** Hillert, Jacobs and Müller (2014), *checked*.
- **Type · horizon:** momentum and drift · 1-3 months
- **Inputs:** `COVR`; `CAR(t−252, t−22)`.
- **Construction:** `MOM` = cross-sectional z-score of `CAR(t−252, t−22)`. `R` = rank of `COVR` in [0, 1] within size half. Score = `MOM` × `R`.
- **Variants:** (a) as stated; (b) `MOM` × (`R` − 0.5), which is momentum-neutral on average; (c) 126-session momentum; (d) long-run reversal leg: −`CAR(t−756, t−253)` × `R`. Expect (b) to be the informative one.
- **Predictions:** positive. Doubt it if momentum is stronger among low-coverage names (the slow-diffusion view of Hong, Lim and Stein).
- **Closest known factor / old idea:** 12-1 momentum; coverage is the interaction.
- **Priority:** B. Published, and it settles which way coverage conditions momentum.

#### NW33 · `promo_coverage_chronic` — a retail favourite
- **Thesis:** A stock that is constantly in trading-idea pieces, option alerts and movers lists, relative to its size, is a retail favourite with lottery-like demand. Such stocks are overpriced on average.
- **Origin:** new; related to Barber and Odean (2008), *from memory*.
- **Type · horizon:** risk premia and quality · 3-12 months
- **Inputs:** counts of `PROMO` articles (non-LIST) and movers-list appearances (weight 1/`n_tickers`) over *t*−126 … *t*−1, each divided by its channel's trailing universe total (N8).
- **Construction:** `PS` = normalised sum. Score = −residual of log(1 + `PS`) on log market cap, log `dv63`, `σ63` (per date, within size half).
- **Variants:** (a) as stated; (b) window 63 or 252; (c) `PROMO` share of all the stock's articles; (d) `options` excluded; (e) movers lists only. Expect (a).
- **Predictions:** positive; stronger in the small half and 2020-2023. Doubt it if the result disappears once volatility is neutralised.
- **Closest known factor / old idea:** idiosyncratic volatility, maximum return, lottery demand. Adds a direct measure of retail-oriented media.
- **Priority:** B. A slow, structural use of channels.

#### NW34 · `promo_event_reversal` — a promotional piece after a rise
- **Thesis:** A focused long-idea or trading-idea piece published after the stock has risen brings in the last buyers.
- **Origin:** adapted from Engelberg, Sasseville and Williams (2012), *from memory* (television recommendations spike and reverse).
- **Type · horizon:** reversal and overreaction · weeks
- **Inputs:** FOC articles in trading ideas, long ideas, penny stocks, small cap; `HARD` over *k*−1 … *k*; `CAR(k−2, k)`; row *k*+1.
- **Construction:** Event: such an article on *k*, `HARD[k−1]` = `HARD[k]` = 0, `CAR(k−2, k)` > 0. *x* = −min(`CAR(k−2, k)` / (`σ63`·√3), 4). `HOLD(x, k+1, 10)`.
- **Variants:** (a) as stated; (b) unsigned −1 whatever the prior return; (c) each channel separately (penny stocks and small cap exist only from 2021); (d) articles whose title or `tags` contain the word cramer or the phrase "mad money" (a television stock-picking show); (e) *H* = 5, 21. Expect (a) for trading ideas.
- **Predictions:** positive; stronger in the small half. Doubt it if promoted names keep rising for two weeks.
- **Closest known factor / old idea:** short-term reversal; NW8 is the any-move version.
- **Priority:** B. The brief asks for it; channels make it easy.

#### NW35 · `options_alert_direction` — a published option-flow alert
- **Thesis:** Unusual option buying is partly informed. An alert that names call or put activity carries that direction for a few days, before the crowd that reads it has finished trading.
- **Origin:** adapted from Pan and Poteshman (2006), *from memory*.
- **Type · horizon:** event-driven · days
- **Inputs:** FOC articles in the `options` channel, K-window; `W_CALL`, `W_PUT` (N7).
- **Construction:** *o* = +1 if the title + teaser has a `W_CALL` word and no `W_PUT` word; −1 for the reverse; else no event. `HOLD(o, k, 3)`, starting in the row of the `known_safe` session.
- **Variants:** (a) as stated; (b) fade afterwards: −*o* in rows *k*+3 … *k*+12; (c) only when |`z[k−1]`| < 1; (d) unsigned attention (−1). Expect (c).
- **Predictions:** positive for (a); doubt it if the direction has no relation to the next three days (then the alerts are stale by publication).
- **Closest known factor / old idea:** option-volume signals, which we lack as data; the article is the only window onto them.
- **Priority:** C. Two-word rule on noisy articles.

#### NW36 · `robo_only_day_fade` — only automated items covered the move
- **Thesis:** Template-written items react to price and volume and add no information. A move covered only by them is as uninformed as a no-news move but more visible, so it reverts.
- **Origin:** adapted from Blankespoor, deHaan and Zhu (2018), *from memory* (automated articles raise trading, not information).
- **Type · horizon:** reversal and overreaction · days
- **Inputs:** `author` (2018 on); author statistics over the trailing 63 sessions, known through *k*−1.
- **Construction:** An author is `ROBO` at *k* if, over *k*−63 … *k*−1, the byline averaged at least 30 articles per session. Event: every non-LIST article of *k* is by a `ROBO` author, |`z[k]`| ≥ 1. *x* = −`z[k]`. `DECAY(x, k+1, 5)`.
- **Variants:** (a) as stated; (b) threshold 15 or 50; (c) `ROBO` by content: at least 80% of the byline's trailing articles are LIST or explainers; (d) contrast: a human-bylined `CORP` article, *x* = +`z[k]`. Expect (a).
- **Predictions:** positive. Doubt it if high-volume bylines turn out to be desks that carry real news (check: their share of `CORP` articles).
- **Closest known factor / old idea:** NW8; the author field is the classifier.
- **Priority:** B. From 2018 only, but the automated share is large in 2021-2023.

#### NW37 · `news_jump_sensitivity` — prices that jump on news
- **Thesis:** Stocks whose variance is concentrated on news days offer lottery-like payoffs around events; lottery payoffs are overpriced.
- **Origin:** new; related to Jeon, McCurdy and Zhao (2022), *from memory* (news as the source of jumps).
- **Type · horizon:** risk premia and quality · 3-12 months
- **Inputs:** `ar`, `NEWS` over *t*−252 … *t*−1.
- **Construction:** `VS` = Σ `ar`² on `NEWS` days / Σ `ar`² on all days; `FR` = fraction of days with `NEWS`. Score = −residual of `VS` on `FR` and `FR`² (per date). Needs at least 10 news days.
- **Variants:** (a) as stated; (b) earnings days excluded; (c) ratio of mean `ar`² on news days to no-news days; (d) window 504. The competing sign (jump risk earns a premium) is read from the same test.
- **Predictions:** positive (jumpy names underperform). Doubt it if the sign flips between subperiods.
- **Closest known factor / old idea:** idiosyncratic volatility and maximum return; the news split separates information jumps from noise.
- **Priority:** C. More useful as a conditioner (see NWC4).

#### NW38 · `event_mix_quality` — what kind of news a firm makes
- **Thesis:** Over a year, a firm whose news is contracts, buybacks and dividend rises is in a different state from one whose news is offerings, lawsuits and departures. The mix is a slow quality score that the market prices event by event, not as a pattern.
- **Origin:** new.
- **Type · horizon:** risk premia and quality · 3-12 months
- **Inputs:** FOC articles by group over *t*−252 … *t*−1, with title rules from N7.
- **Construction:** Each event (security × session × group) gets a fixed sign: +1 for `contracts`, `buybacks`, `dividends` without a `W_CUT` word, `insider trades` with `W_BUY`; −1 for `offerings`, `legal` without `W_SETTLE`, `short sellers`, `management` with `W_DEPART`, `dividends` with `W_CUT`, `stock split` with `W_RSPLIT`. `EQ` = Σ sign × exp(−age/126). Score = `EQ` / √(1 + number of signed events).
- **Variants:** (a) as stated; (b) negative events only; (c) positive only; (d) events from the last 21 sessions excluded, to separate the slow part from event drift; (e) window 126. Expect (b) and (d).
- **Predictions:** positive; stronger in the small half. Doubt it if the score only repeats issuance and payout factors (check its correlation with the fundamentals cluster's versions).
- **Closest known factor / old idea:** net issuance, payout yield, quality. News dates arrive months before the statements show them.
- **Priority:** B. A slow composite that only channels can build.

## C. Event types from channels

#### NW39 · `channel_reaction_drift` — which event types drift
- **Thesis:** Event types differ in how hard they are to value. Reactions to legal, management, guidance and contract news are completed slowly; reactions to rumours and short theses overshoot.
- **Origin:** adapted from Neuhierl, Scherbina and Schlusche (2013), *checked* (reactions by press-release type); the drift ordering is new.
- **Type · horizon:** event-driven · weeks
- **Inputs:** FOC articles by group (N3), `z[k]`; row *k*+1.
- **Construction:** One alpha per group *g* in {`MNA`, `RUM`, `CAP`, `PAY`, `MGT`, `CON`, `FDA`, `LEG`, guidance outside `ERNX`, `INS`, `SHORT`, `ASSET`}: event = FOC article in *g* on *k* with |`z[k]`| ≥ 0.5; *x* = `z[k]`; `DECAY(x, k+1, 10)`. Then one composite with signs fixed now: +`z` for `LEG`, `MGT`, `CON`, `FDA`, guidance, `CAP`; −`z` for `RUM`, `SHORT`; 0 for the rest.
- **Variants:** (a) per group, *H* = 10; (b) the composite; (c) *H* = 5, 21; (d) two-day reaction `z2`, from row *k*+2; (e) small half only. Expect the composite and the `LEG`, guidance and `CON` singles.
- **Predictions:** drift ranks guidance > `LEG` ≈ `MGT` > `CON` > `FDA` > `PAY` > `MNA` ≈ 0 > `SHORT` > `RUM`. Doubt the composite if fewer than half of the fixed signs match.
- **Closest known factor / old idea:** NW2 split by type; old LLM `category` reads did this job.
- **Priority:** A. Answers the brief's main channel question with signs written in advance.

#### NW40 · `novel_channel_event` — a kind of news this firm never had
- **Thesis:** Investors have a template for a firm's routine news and none for its first lawsuit, first contract or first financing in years. Unfamiliar event types are priced more slowly.
- **Origin:** new.
- **Type · horizon:** momentum and drift · weeks
- **Inputs:** the security's article history by group over the trailing 504 sessions; `z[k]`.
- **Construction:** Event: a FOC `CORP` article in group *g* on *k*; no non-LIST article of group *g* for the security in *k*−504 … *k*−1; at least 10 articles of any kind in that span; not `ERNX`. *x* = `z[k]`. `DECAY(x, k+1, 10)`.
- **Variants:** (a) as stated; (b) look-back 252; (c) contrast: routine events (at least 4 of group *g* in the past 252), *x* = −0.5·`z[k]`; (d) *H* = 5, 21. Expect (a).
- **Predictions:** positive and larger than NW2 on the same days. Doubt it if routine and novel events drift alike.
- **Closest known factor / old idea:** NW2; novelty from structure, where the old library used an LLM novelty score.
- **Priority:** B. Novelty without reading text.

#### NW41 · `rumor_unconfirmed_fade` — a takeover rumour nobody confirms
- **Thesis:** Most takeover rumours come to nothing. The pop is given back over the following weeks unless a deal article arrives.
- **Origin:** Ahern and Sosyura (2015), *checked*; old `dx_rumor_fade`.
- **Type · horizon:** reversal and overreaction · weeks
- **Inputs:** NARROW articles in `rumors`; later `m&a` articles with a `W_DEAL` word (`known_safe`); `CAR(k−1, k)`.
- **Construction:** Event: NARROW `rumors` article on *k* with `CAR(k−1, k)` ≥ +2%. `zr` = `CAR(k−1, k)` / (`σ63`·√2), capped at 6. Score = −`zr` in rows *k*+1 … *k*+15, set to 0 from the first row in which a confirming article is known.
- **Variants:** (a) as stated; (b) window 10 or 30; (c) start at *k*+2; (d) threshold 5%; (e) negative-reaction rumours, faded upward. Expect (a) with a 5% threshold.
- **Predictions:** positive in both halves; stronger for larger pops. Doubt it if rumoured targets keep their gains over a month.
- **Closest known factor / old idea:** old `dx_rumor_fade` (1.49), which confirmed through SEC filings. Here confirmation comes from the news itself, so the idea stays inside this cluster, and the universe is wider.
- **Priority:** A. A strong old result, rebuilt with one source.

#### NW42 · `rumor_hedge_language` — how the rumour is worded
- **Thesis:** Rumours that are hedged, name no bidder and give no price are less often true; those with a named bidder and a price are more often true.
- **Origin:** Ahern and Sosyura (2015), *checked*.
- **Type · horizon:** reversal and overreaction · weeks
- **Inputs:** NW41's events; `W_HEDGE`, `W_DENY`, `W_AMT`; `n_tickers`.
- **Construction:** *q* = 1 if the title has a dollar amount or the article has two mapped tickers; *h* = 1 if title + teaser has at least two `W_HEDGE` words or any `W_DENY` word. `cr` = *q* − *h* in {−1, 0, 1}. Score = −`zr` × (1 − `cr`) / 2 for `cr` ≤ 0, and +0.5 for `cr` = 1, on NW41's rows and exit rule.
- **Variants:** (a) as stated; (b) *h* only; (c) *q* only; (d) add the `W_EXCL` flag as a credibility term of either sign. Expect (b).
- **Predictions:** positive and above NW41 on its low-credibility half. Doubt it if credibility does not sort the fade.
- **Closest known factor / old idea:** NW41.
- **Priority:** B. A direct, published refinement.

#### NW43 · `rumor_repeat_stale` — the same rumour again
- **Thesis:** A second or third rumour article on the same target within two months is mostly a repeat; its pop fades faster than the first.
- **Origin:** adapted from Tetlock (2011), *checked*.
- **Type · horizon:** reversal and overreaction · days
- **Inputs:** dates of the security's `rumors` articles; `z[k]`.
- **Construction:** Event: NARROW `rumors` article on *k*, with another on a session in *k*−60 … *k*−5, no confirmation, `z[k]` ≥ 1. *x* = −`z[k]`. `DECAY(x, k+1, 5)`.
- **Variants:** (a) as stated; (b) gap 2-20 sessions; (c) the competing sign (persistent chatter marks a real process, see NW44). Expect (a).
- **Predictions:** positive. Doubt it if repeat rumours are confirmed more often than first ones.
- **Closest known factor / old idea:** NW41 and NW73.
- **Priority:** C. Few events.

#### NW44 · `takeover_chatter_premium` — a name the market keeps putting in play
- **Thesis:** Firms with a high chance of being acquired earn a premium, because takeovers cluster in good times and the exposure is not diversifiable. Past rumour and deal chatter marks such firms.
- **Origin:** adapted from Cremers, Nair and John (2009), *from memory*; the news-based likelihood is new.
- **Type · horizon:** risk premia and quality · 3-12 months
- **Inputs:** non-LIST `RUM` and `MNA` articles over *t*−252 … *t*−22; `ar`.
- **Construction:** `TC` = Σ over sessions with such an article and `ar` > 0 of exp(−age/126). Exclude names with a pending deal: any session in the last 252 with `ar` ≥ +15% and an `m&a` article with `W_DEAL`. Score = z-score of log(1 + `TC`) within size half.
- **Variants:** (a) as stated; (b) `rumors` only; (c) window 126; (d) all article days regardless of the sign of `ar`; (e) small half only. Expect (b).
- **Predictions:** positive; stronger in the small half (likelier targets). Doubt it if high-`TC` names underperform (then NW41's fade dominates at long horizons too).
- **Closest known factor / old idea:** takeover factor; none in the old library.
- **Priority:** B. A slow use of the rumour channel that does not collide with NW41 (different window).

#### NW45 · `mna_target_spread` — holding announced targets
- **Thesis:** After a deal is announced the target trades below the offer, and holders are paid for bearing the risk that the deal breaks.
- **Origin:** Mitchell and Pulvino (2001), *from memory*.
- **Type · horizon:** risk premia and quality · 1-3 months
- **Inputs:** `m&a` articles with `W_DEAL`; `ar[k]`.
- **Construction:** Event: non-LIST `m&a` article with a `W_DEAL` word on *k* and `ar[k]` ≥ +10%. *x* = +1. `HOLD(x, k+1, 63)`; set to 0 from the row after any session with `ar` ≤ −10% (a break).
- **Variants:** (a) as stated; (b) *H* = 42, 126; (c) threshold 15%; (d) small half only. Expect (a).
- **Predictions:** small positive with low volatility. Doubt it if the return is negative after breaks are counted.
- **Closest known factor / old idea:** merger arbitrage. Deal terms are not in this data, so the spread is unobserved.
- **Priority:** C. Known premium, measured crudely here; better as a cross-source idea with filings.

#### NW46 · `mna_acquirer_drift` — the buyer's reaction continues
- **Thesis:** When the market marks an acquirer down on a deal, the under-performance continues for months, most of all for large deals.
- **Origin:** Loughran and Vijh (1997), *from memory*.
- **Type · horizon:** momentum and drift · 1-3 months
- **Inputs:** two-ticker `m&a` articles with `W_DEAL`; `ar[k]` and point-in-time market cap of both names.
- **Construction:** Event: both tickers mapped; one (`T`) has `ar[k]` ≥ +10%; the other (`A`) has |`ar[k]`| < `ar_T[k]` and a larger market cap. For `A`: *x* = `z_A[k]` × min(1, 5·cap(`T`)/cap(`A`)). `HOLD(x, k+1, 42)`.
- **Variants:** (a) as stated; (b) negative reactions only; (c) no size weight; (d) *H* = 21, 63; (e) single-ticker acquisition articles where `z[k]` < −1. Expect (b).
- **Predictions:** positive (follow the reaction). Doubt it if acquirers' reactions revert.
- **Closest known factor / old idea:** investment and issuance effects; the news date is earlier and exact.
- **Priority:** B. Clean event, long history.

#### NW47 · `mna_rival_candidates` — the next target
- **Thesis:** A takeover raises the chance that the target's closest rivals are bought too. Rivals re-rate slowly.
- **Origin:** Song and Walkling (2000), *from memory*.
- **Type · horizon:** event-driven · weeks
- **Inputs:** NW45's target events; `G12` (N9); `sic2`; market cap.
- **Construction:** For a target `T` on *k*: rivals = up to 10 securities in `T`'s `sic2` that are among `T`'s `G12` partners; if fewer than 3, add the nearest names by market cap in the `sic2` up to 5. Each rival gets *x* = +1. `HOLD(x, k+1, 10)`; stack across targets.
- **Variants:** (a) as stated; (b) rivals smaller than `T` only; (c) the fade: −`z_R[k]` if the rival already jumped; (d) *H* = 5, 21. Expect (b).
- **Predictions:** positive. Doubt it if rivals give back their day-*k* gain.
- **Closest known factor / old idea:** old `rx_event_shock_newsbz_1` (event-conditioned propagation, 0.54) is the generic form; this is specific to deals.
- **Priority:** B. A specific, economically clear spillover.

#### NW48 · `offering_pressure_rebound` — after the deal is priced
- **Thesis:** An equity offering is sold at a discount and hedged with short sales; the price is pressed down into the pricing and recovers once the supply is placed.
- **Origin:** Corwin (2003), *from memory*; Henry and Koski (2010), *from memory*.
- **Type · horizon:** reversal and overreaction · weeks
- **Inputs:** FOC `offerings` articles; `W_PRICED`, `W_CONV` (`known_safe`); `ar`.
- **Construction:** Event: FOC `offerings` article on *k* with `ar[k]` ≤ −4%. Pricing session *p* = *k* if that article has a `W_PRICED` word, else the session of the first `offerings` article with one in *k*+1 … *k*+3 (if none, *p* = *k*+1). *x* = min(|`z[k]`|, 6). `DECAY(x, p+1, 10)`.
- **Variants:** (a) as stated; (b) start at *k*+1 always; (c) between announcement and pricing: −1 in rows *k*+1 … *p*; (d) convertible deals (`W_CONV`) alone; (e) *H* = 5, 21. Expect (a) in the small half.
- **Predictions:** positive. Doubt it if post-pricing returns stay negative (then information, not pressure; see NW49).
- **Closest known factor / old idea:** none in the old library.
- **Priority:** B. Flow-driven, with a clear clock.

#### NW49 · `serial_issuer` — firms that keep selling stock
- **Thesis:** Managers issue when the stock is dear. Firms that issue repeatedly under-perform for a year or more.
- **Origin:** Loughran and Ritter (1995), *from memory*.
- **Type · horizon:** risk premia and quality · 3-12 months
- **Inputs:** FOC `offerings` articles over *t*−504 … *t*−1.
- **Construction:** Group article sessions less than 10 sessions apart into one offering. `OC` = Σ over offerings of exp(−age/252). Score = −`OC`, within size half.
- **Variants:** (a) as stated; (b) window 252 or 756; (c) `financing` articles added; (d) the 21 sessions after each offering excluded; (e) count 0/1/2/3+ without decay. Expect (a).
- **Predictions:** positive; stronger in the small half and in SIC 28 and 73. Doubt it if it adds nothing once the fundamentals cluster's net-issuance factor is controlled for.
- **Closest known factor / old idea:** net share issuance. The article gives the date months before the share count shows it, and catches shelf take-downs.
- **Priority:** B. Known effect, earlier timing.

#### NW50 · `buyback_news_drawdown` — a new buyback after a fall
- **Thesis:** A newly authorised buyback after a large fall signals that managers think the stock is cheap. Small firms' announcements are noticed least.
- **Origin:** Ikenberry, Lakonishok and Vermaelen (1995), *from memory*.
- **Type · horizon:** event-driven · 1-3 months
- **Inputs:** FOC `buybacks` articles; `CAR(k−126, k−1)`; universe rank.
- **Construction:** Event: FOC `buybacks` article on *k*, none in the previous 252 sessions. *x* = 1 + 1[`CAR(k−126, k−1)` < −15%]. `HOLD(x, k+1, 63)`.
- **Variants:** (a) as stated; (b) small half only; (c) drawdown cases only; (d) title has a dollar amount ≥ 5% of market cap (`W_AMT`); (e) *H* = 21, 126. Expect (b) with (d).
- **Predictions:** positive, mainly in the small half. Doubt it if the small half is as flat as the old top-1,000 result.
- **Closest known factor / old idea:** old `dx_buyback_announce_cond` (0.28 best, −0.15 median). New here: the small half, the first-in-a-year filter and the size of the programme.
- **Priority:** C. The old result was weak; kept for the new half.

#### NW51 · `dividend_change_words` — dividend rises and cuts
- **Thesis:** Dividend changes are a commitment about future cash flow, and prices drift after them, most after cuts and initiations.
- **Origin:** Michaely, Thaler and Womack (1995), *from memory*.
- **Type · horizon:** momentum and drift · 1-3 months
- **Inputs:** FOC `dividends` articles; `W_UP`, `W_CUT` (`known_safe`); `z[k]`.
- **Construction:** *d* = +1 if the title has a `W_UP` word and no `W_CUT` word; −1 for the reverse; else no event (routine declarations are dropped). *x* = *d* × (1 + 0.5·1[sign(`z[k]`) = *d*]). `HOLD(x, k+1, 42)`.
- **Variants:** (a) as stated; (b) cuts only; (c) the words initiates or special only; (d) *H* = 21, 63; (e) keep only events that the price panel's `div` series later agrees with, as a check on the word rule (diagnostic, not tradable). Expect (b).
- **Predictions:** positive; cuts stronger than rises. Doubt it if the word rule mislabels many routine items.
- **Closest known factor / old idea:** dividend-change drift; not in the old library from news.
- **Priority:** B. Simple rule, long history.

#### NW52 · `management_departure` — the CFO leaves suddenly
- **Thesis:** An abrupt departure of a chief executive or finance chief is often the first visible sign of a problem that is disclosed later.
- **Origin:** new as a news signal; the governance literature on forced turnover, *from memory*.
- **Type · horizon:** event-driven · 1-3 months
- **Inputs:** FOC `management` articles; `W_CEO`, `W_CFO`, `W_DEPART`, `W_RETIRE`; `z[k]`.
- **Construction:** Event: title + teaser has (`W_CEO` or `W_CFO`) and a `W_DEPART` word and no `W_RETIRE` word. *x* = −(1 + 1[`z[k]` < −1]). `HOLD(x, k+1, 42)`.
- **Variants:** (a) as stated; (b) CFO only; (c) with the word immediately or effective; (d) two or more departure events in 252 sessions, held 126; (e) *H* = 21, 63. Expect (b).
- **Predictions:** positive (the names underperform); stronger when the reaction was negative and the firm is small. Doubt it if departures with positive reactions (a welcome change) dominate.
- **Closest known factor / old idea:** none in the old library.
- **Priority:** B. A specific event with a slow-disclosure story.

#### NW53 · `contract_value_to_cap` — a contract that is large for the firm
- **Thesis:** The headline gives the contract's value; investors do not scale it by the firm's size. Awards that are large against market cap are under-reacted to, most of all for small firms.
- **Origin:** new.
- **Type · horizon:** event-driven · weeks
- **Inputs:** NARROW `contracts` articles; `W_AMT` from the title, else the teaser (`known_safe`); point-in-time market cap.
- **Construction:** *v* = amount / market cap, capped at 0.5; if no amount is found, *v* = 0. Event: *v* ≥ 0.005. *x* = √*v*. `HOLD(x, k+1, 21)`.
- **Variants:** (a) as stated; (b) *x* reduced by the reaction already seen: √*v* − 0.1·max(`z[k]`, 0); (c) threshold 2%; (d) *H* = 10, 63; (e) every contract article, *x* = 1. Expect (a) in the small half.
- **Predictions:** positive, rising in *v*. Doubt it if large-*v* awards show no more drift than (e).
- **Closest known factor / old idea:** none. The regex is fixed in advance and point in time.
- **Priority:** B. A measurable magnitude from a headline, without an LLM.

#### NW54 · `contract_flow_growth` — contract news is speeding up
- **Thesis:** A rise in the rate of contract announcements leads revenue growth by a few quarters, and analysts update slowly.
- **Origin:** new.
- **Type · horizon:** momentum and drift · 1-3 months
- **Inputs:** sessions with a NARROW `contracts` article over *t*−504 … *t*−1, each count normalised by the channel's universe total (N8).
- **Construction:** `F1` = normalised count over *t*−126 … *t*−1; `F0` = the count over *t*−504 … *t*−127, divided by 3. Score = (`F1` − `F0`) / √(`F0` + 1), for names with at least 3 contract sessions in the 504.
- **Variants:** (a) as stated; (b) value-weighted with `W_AMT` amounts over market cap; (c) window 63 or 252; (d) the level `F1` ranked within `sic2`. Expect (b).
- **Predictions:** positive; stronger in SIC 35-38 and 73 and defence-related names. Doubt it if contract frequency reflects only the firm's press habits (no link to later revenue; cross-source check).
- **Closest known factor / old idea:** revenue momentum; this leads it.
- **Priority:** B. Slow, fundamental, and only news can give it.

#### NW55 · `fda_approval_sell_news` — approval after a run-up
- **Thesis:** Approval decisions are scheduled and anticipated; holders who bought for the event sell into it, and attention buyers who arrive on the headline overpay.
- **Origin:** new; practitioner lore on "sell the news".
- **Type · horizon:** reversal and overreaction · weeks
- **Inputs:** FOC `fda` articles; `W_APPROVE`, `W_REJECT`; `CAR(k−21, k−1)`; `z[k]`.
- **Construction:** Event: a `W_APPROVE` word and no `W_REJECT` word, and (`CAR(k−21, k−1)` ≥ +10% or `z[k]` ≥ 2). *x* = −1. `HOLD(x, k+1, 10)`.
- **Variants:** (a) as stated; (b) every approval; (c) small half only; (d) *x* = −`z[k]`; (e) *H* = 5, 21. Expect (c).
- **Predictions:** positive (approved names give back). Doubt it if approvals drift up, as under-reaction would predict.
- **Closest known factor / old idea:** short-term reversal after an anticipated event.
- **Priority:** B. Clear event, competing stories.

#### NW56 · `fda_negative_drift` — a rejection or failed trial
- **Thesis:** After a regulatory setback, holders constrained by mandate sell over days, and financing needs follow; the fall continues.
- **Origin:** new.
- **Type · horizon:** momentum and drift · weeks
- **Inputs:** FOC `fda` articles; `W_REJECT`; `z[k]`, `ar[k]`.
- **Construction:** Event: a `W_REJECT` word, `z[k]` ≤ −2, and `ar[k]` > −40% (deeper crashes often leave the $5 universe). *x* = −1. `HOLD(x, k+1, 21)`.
- **Variants:** (a) as stated; (b) crashes below −40% as a separate alpha with *x* = +1 (capitulation rebound); (c) *H* = 10, 42; (d) followed by an `offerings` article within 21 sessions: extend 21. Expect (a).
- **Predictions:** positive (continued under-performance). Doubt it if setbacks rebound within two weeks.
- **Closest known factor / old idea:** old `dx_trial_quiet_termination` used trial registries; this is the announced case.
- **Priority:** B. Bad news in a sector with constrained holders.

#### NW57 · `legal_probe_vs_classaction` — a probe is news, a solicitation is not
- **Thesis:** A government investigation is new and hard to value, and the stock drifts down. Class-action solicitations appear after a fall, add nothing, and mark the selling as largely done.
- **Origin:** new; Gande and Lewis (2009), *from memory*, for lawsuit effects.
- **Type · horizon:** event-driven · 1-3 months
- **Inputs:** FOC `legal` articles; `W_GOV`, `W_CLASS`, `W_SETTLE`; `z[k]`; `CAR(k−10, k−1)`.
- **Construction:** Probe: a `W_GOV` word, no `W_CLASS` word: *x* = −(1 + 1[`z[k]` < −1]), `HOLD(x, k+1, 42)`. Solicitation: `W_CLASS` words only and `CAR(k−10, k−1)` ≤ −10%: *x* = +0.5, `HOLD(x, k+1, 10)`. A probe replaces a solicitation.
- **Variants:** (a) both legs; (b) probe leg only; (c) solicitation leg only; (d) `W_SETTLE` articles, *x* = +1, held 21 (the overhang is removed); (e) *H* = 21, 63 for the probe leg. Expect (b).
- **Predictions:** positive. Doubt the probe leg if probes with flat reactions drift up.
- **Closest known factor / old idea:** old `dx_legal_shock_drift` (LLM, 0.43). The split between probes and solicitations is new and needs no LLM.
- **Priority:** B. Separates information from noise inside one channel.

#### NW58 · `offcycle_guidance` — guidance changed between earnings dates
- **Thesis:** A firm that changes guidance outside its earnings date does so because it must. Off-cycle warnings are followed by further cuts and by drift.
- **Origin:** adapted from the pre-announcement literature (Skinner 1994, *from memory*).
- **Type · horizon:** momentum and drift · 1-3 months
- **Inputs:** FOC `guidance` articles; `earnings`-channel articles in *k*−2 … *k*; `W_UP`, `W_CUT`; `z[k]`.
- **Construction:** Event: FOC `guidance` article on *k* with no NARROW `earnings` article in the R-windows *k*−2 … *k*. *d* = +1 for a `W_UP` word only, −1 for a `W_CUT` word only; otherwise *d* = sign(`z[k]`) if |`z[k]`| ≥ 1, else no event. *x* = *d* × (1 + 0.5·1[sign(`z[k]`) = *d*]). `HOLD(x, k+1, 42)`.
- **Variants:** (a) as stated; (b) negative only; (c) on-cycle guidance for contrast; (d) *H* = 21, 63. Expect (b).
- **Predictions:** positive; negative side stronger. Doubt it if off-cycle changes drift less than on-cycle ones.
- **Closest known factor / old idea:** old `dx_guide_own_drift` (LLM, 0.62); earnings drift. The Earnings cluster may hold a guidance table with numbers; this thesis uses only the channel and its timing.
- **Priority:** B. Timing identifies the unscheduled cases.

#### NW59 · `short_report_followthrough` — does the short campaign have legs
- **Thesis:** A short report that is followed within a week by more coverage (a response, a second report, a probe) is a live campaign and the stock keeps falling. One that meets silence fizzles and the stock recovers.
- **Origin:** adapted from Ljungqvist and Qian (2016), *from memory*.
- **Type · horizon:** event-driven · weeks
- **Inputs:** FOC `short sellers` articles; non-LIST `SHORT` or `LEG` articles in *k*+1 … *k*+5; `z[k]`, `av[k]`; `ROBO` flag (NW36) from 2018.
- **Construction:** Event: FOC `short sellers` article on *k*, not by a `ROBO` author, `z[k]` ≤ −2, `av[k]` ≥ 2. At row *k*+6: *x* = −1 if a follow-up exists, else +0.5. `HOLD(x, k+6, 21)`.
- **Variants:** (a) as stated; (b) −1 from row *k*+1 for 5 rows, then the rule; (c) thresholds −1.5 and 1.5; (d) the follow-up leg only. Expect (d).
- **Predictions:** positive. Doubt it if the two legs do not differ.
- **Closest known factor / old idea:** old `dx_short_report_drift` (0.46 best, −0.11 median), which followed every report. The follow-up split is new. From 2021 the channel fills with automated short-interest items, hence the `ROBO` filter.
- **Priority:** C. Old result weak; few clean events.

#### NW60 · `long_short_ideas` — published opinions
- **Thesis:** A published negative view is costly to voice and rarer, so it carries more information than a positive one, which is often promotion.
- **Origin:** new.
- **Type · horizon:** event-driven · weeks
- **Inputs:** FOC articles in `short ideas` and `long ideas`.
- **Construction:** *x* = −1 for a `short ideas` article, −0.5 for a `long ideas` article. `HOLD(x, k+1, 21)`.
- **Variants:** (a) as stated; (b) each channel alone; (c) long ideas followed (+0.5); (d) *H* = 5, 10. Expect the `short ideas` leg.
- **Predictions:** positive. Doubt it if long ideas outperform.
- **Closest known factor / old idea:** NW34 covers the promotional side by reversal; this is the unconditional version.
- **Priority:** C. Small channels.

#### NW61 · `insider_news_dissemination` — the insider purchase made the news
- **Thesis:** An insider purchase is public when filed, but it reaches most investors only when written up. Coverage adds a second leg to the drift.
- **Origin:** Rogers, Skinner and Zechman (2016), *from memory*.
- **Type · horizon:** momentum and drift · weeks
- **Inputs:** FOC `insider trades` articles, K-window; `W_BUY`, `W_SELL` (`known_safe`).
- **Construction:** *d* = +1 for a `W_BUY` word only; −0.3 for a `W_SELL` word only; else no event. `HOLD(d, k, 21)`, starting in the row of the `known_safe` session.
- **Variants:** (a) as stated; (b) purchases only; (c) only when `av` on the session before is below 1.5; (d) *H* = 10, 63; (e) small half only. Expect (b) with (e).
- **Predictions:** positive. Doubt it if covered purchases drift no more than uncovered ones (cross-source test with Form 4).
- **Closest known factor / old idea:** insider-purchase drift (Insider trades cluster). The coverage event is what is added.
- **Priority:** B. Dissemination is a distinct, published mechanism.

#### NW62 · `activist_stake_news` — an activist arrives
- **Thesis:** An activist stake is followed by months of pressure for change, and the first reaction understates the eventual effect.
- **Origin:** Brav, Jiang, Partnoy and Thomas (2008), *from memory*.
- **Type · horizon:** event-driven · 1-3 months
- **Inputs:** FOC articles in `hedge funds`, `m&a` or `rumors` with a `W_STAKE` word.
- **Construction:** Event: such an article, none in the previous 126 sessions. *x* = +1. `HOLD(x, k+1, 63)`.
- **Variants:** (a) as stated; (b) only if `z[k]` > 0; (c) small half only; (d) *H* = 21, 126. Expect (b).
- **Predictions:** positive. Doubt it if the first-day gain reverses.
- **Closest known factor / old idea:** 13D drift (filings cluster); the article is an alternative timestamp.
- **Priority:** C. Better done with the filing itself.

#### NW63 · `lockup_news` — supply is about to arrive
- **Thesis:** When a lock-up ends, insiders can sell; the price falls into and through the date although the date is known.
- **Origin:** Field and Hanka (2001), *from memory*.
- **Type · horizon:** event-driven · weeks
- **Inputs:** articles with a `W_LOCKUP` word in the `ipos` channel or in the title, K-window.
- **Construction:** *x* = −1 for the word lockup or lock-up; +1 for "quiet period" (analysts initiate when it ends). `HOLD(x, k, 10)`.
- **Variants:** (a) as stated; (b) lock-up leg only; (c) *H* = 5, 21.
- **Predictions:** positive on the lock-up leg. Few universe members are recent listings; expect a thin signal.
- **Closest known factor / old idea:** none in the old library.
- **Priority:** C. Narrow, but the mechanism is forced supply.

#### NW64 · `split_pop_reversal` — the split announcement pop
- **Thesis:** A forward split changes nothing but draws retail attention; the announcement pop is given back. A reverse split marks distress and is followed by further falls.
- **Origin:** new mechanism for an old idea; Ikenberry, Rankine and Stice (1996), *from memory*, found drift.
- **Type · horizon:** reversal and overreaction · 1-3 months
- **Inputs:** FOC `stock split` articles; `W_RSPLIT`; `z2[k]`.
- **Construction:** Forward (no `W_RSPLIT` word): *x* = −max(`z2[k]`, 0), `HOLD(x, k+2, 21)`. Reverse: *x* = −1, `HOLD(x, k+1, 42)`.
- **Variants:** (a) both; (b) forward only; (c) reverse only; (d) *H* = 10, 42.
- **Predictions:** positive. The old `dx_split_announce_drift` scored −0.65 as written (it appears to have followed the drift). This thesis states the reversal as a mechanism in advance; it should still be read with that history in mind. Doubt it if the pop persists in the small half.
- **Closest known factor / old idea:** old `dx_split_announce_drift`.
- **Priority:** C. Motivated by an old negative result.

#### NW65 · `asset_sale_focus` — selling a division
- **Thesis:** Divestitures and spin-offs raise focus and the gains arrive over quarters.
- **Origin:** Cusatis, Miles and Woolridge (1993), *from memory*.
- **Type · horizon:** event-driven · 1-3 months
- **Inputs:** FOC `asset sales` articles, or any FOC article with a `W_SPIN` word; `z[k]`.
- **Construction:** Event with `z[k]` > 0. *x* = +1. `HOLD(x, k+1, 63)`.
- **Variants:** (a) as stated; (b) unconditional; (c) `W_SPIN` only; (d) *H* = 21, 126.
- **Predictions:** positive. Doubt it if the result is zero in both halves.
- **Closest known factor / old idea:** none in the old library.
- **Priority:** C. Small channel, slow effect.

#### NW66 · `exclusive_flag_drift` — the newsroom's own scoop
- **Thesis:** An item the newsroom reports first has not yet passed through the wires and terminals; its price reaction spreads over the next days.
- **Origin:** new.
- **Type · horizon:** momentum and drift · days
- **Inputs:** FOC articles with the `exclusives` channel or a `W_EXCL` word in the title (`known_safe`); `z[k]`.
- **Construction:** Event with |`z[k]`| ≥ 0.5. *x* = `z[k]`. `DECAY(x, k+1, 3)`.
- **Variants:** (a) as stated; (b) slot `DAY` only, with `zi[k]`; (c) the competing sign (interviews and soft exclusives fade); (d) *H* = 1, 5. Expect (b).
- **Predictions:** positive. Doubt it if exclusives fade like soft news (NW8).
- **Closest known factor / old idea:** NW2 and NW95 (single-source news).
- **Priority:** B. A dissemination test with a ready flag.

#### NW67 · `halt_reopen_reversal` — after a trading halt
- **Thesis:** Prices at the reopening after a halt overshoot, because the order book is thin and attention is extreme.
- **Origin:** Lee, Ready and Seguin (1994), *from memory*.
- **Type · horizon:** reversal and overreaction · days
- **Inputs:** articles with a `W_HALT` word; `z[k]`; `HARD[k]`.
- **Construction:** Event: such an article in the R-window of *k* and |`z[k]`| ≥ 3. *x* = −0.5·`z[k]` if `HARD[k]` = 0 (a volatility halt with no hard news), +0.5·`z[k]` if `HARDF[k]`. `DECAY(x, k+1, 3)`.
- **Variants:** (a) as stated; (b) no-news leg only; (c) threshold 2; (d) *H* = 5.
- **Predictions:** positive. Doubt it if no-news halts continue.
- **Closest known factor / old idea:** NW7 on a subset with a visible trigger.
- **Priority:** C. Few events; overlaps NW7.

#### NW68 · `earnings_coverage_intensity` — results that got less coverage than usual
- **Thesis:** When a firm's results get fewer articles than its own past results did, fewer investors process them and the drift is larger.
- **Origin:** Peress (2008), *from memory*.
- **Type · horizon:** momentum and drift · 1-3 months
- **Inputs:** earnings days from the `earnings` channel (NARROW article); `nx[k]` + `nx[k+1]`, normalised (N8); `z2[k]`; row *k*+2.
- **Construction:** `ec` = normalised non-LIST articles on *k* and *k*+1. `ex` = median `ec` over the security's previous 8 earnings days (at least 3). `AC` = log((`ec` + 1) / (`ex` + 1)), clipped to ±1. *x* = `z2[k]` × (1 − `AC`). `HOLD(x, k+2, 42)`.
- **Variants:** (a) as stated; (b) `ANA` articles only in the count (analyst response); (c) non-`ANA` only; (d) *x* = `z2[k]` for `AC` < 0 only; (e) *H* = 21, 63. Expect (c).
- **Predictions:** positive and above plain `z2` drift. Doubt it if `AC` does not change the drift.
- **Closest known factor / old idea:** post-earnings drift (Earnings cluster). Only the coverage term is new, so judge it against the plain drift.
- **Priority:** B. A conditioner turned into a signal.

#### NW69 · `analyst_cluster_info_day` — several analysts wrote that day
- **Thesis:** A move on a day when two or more analyst items appear and no corporate news does is a move analysts judged worth explaining; such moves are information and drift.
- **Origin:** Savor (2012), *checked*.
- **Type · horizon:** momentum and drift · weeks
- **Inputs:** `n_ANA[k]` (count only, nothing parsed), `HARD`, `ERNX`, `z[k]`.
- **Construction:** Event: `n_ANA[k]` ≥ 2, `HARD[k−1]` = `HARD[k]` = 0, not `ERNX[k]`, |`z[k]`| ≥ 1. *x* = `z[k]`. `DECAY(x, k+1, 10)`.
- **Variants:** (a) as stated; (b) one or more; (c) three or more; (d) *H* = 5, 21. Expect (a).
- **Predictions:** positive. Doubt it if analyst-only days revert like soft-news days (NW8, variant c).
- **Closest known factor / old idea:** recommendation-change drift (Analyst actions cluster, which parses the ratings). Counts only here.
- **Priority:** B. Published information proxy, built from counts.

## D. Timing and the news cycle

#### NW70 · `friday_weekend_news` — news when nobody is looking
- **Thesis:** News released on Friday, after Friday's close or over the weekend meets less attention, and the reaction is completed later. Firms also choose these slots for bad news.
- **Origin:** DellaVigna and Pollet (2009), *from memory* (Friday earnings); Niessner (2015), *from memory* (strategic timing of disclosures).
- **Type · horizon:** momentum and drift · weeks
- **Inputs:** `published` weekday and slot of FOC `CORP` articles; `z[k]`; row *k*+1.
- **Construction:** Event: `HARDF[k]`, not `ERNX[k]`, |`z[k]`| ≥ 0.5, where the first FOC `CORP` article of the R-window was published (i) on a Friday session, or (ii) after Friday's 16:00 and before Monday's 09:30 (so *k* is the Monday, or the next session). *x* = `z[k]`. `DECAY(x, k+1, 10)`. Build the same alpha for Tuesday-Thursday events as the benchmark; the thesis is the difference.
- **Variants:** (a) (i) and (ii) together; (b) (ii) only; (c) negative reactions only; (d) the session before a market holiday in place of Friday; (e) K-aligned for (ii): *x* = `g` of the Monday, in the Monday row. Expect (b) with (c).
- **Predictions:** positive and above the mid-week benchmark; stronger for negative news. Doubt it if Friday and mid-week events drift alike (as later work on Friday earnings found).
- **Closest known factor / old idea:** NW2 with a calendar filter; none in the old library.
- **Priority:** B. A direct question from the brief; evidence in the literature is mixed.

#### NW71 · `busy_day_distraction` — news on a crowded day
- **Thesis:** When many firms report on the same day, each firm's news gets less attention and its reaction is completed more slowly.
- **Origin:** Hirshleifer, Lim and Teoh (2009), *checked* (for earnings); here applied to non-earnings news.
- **Type · horizon:** momentum and drift · weeks
- **Inputs:** the number of universe securities with a NARROW `earnings` article in the R-window of *k*; `HARDF`, `z[k]`.
- **Construction:** `B[k]` = percentile of that number within the trailing 252 sessions, in [0, 1]. Event: `HARDF[k]`, not `ERNX[k]`, |`z[k]`| ≥ 0.5. *x* = `z[k]` × `B[k]`. `DECAY(x, k+1, 10)`.
- **Variants:** (a) as stated; (b) `B` from the total of non-LIST articles relative to `G[k]`; (c) competing news counted only outside the stock's `sic2` (the paper finds unrelated news distracts more), or only inside it; (d) `B` ≥ 0.8 as a dummy; (e) the opposite kind of inattention: universe dollar volume in the bottom decile of the trailing 252 sessions (holiday-thinned days). Expect (c, outside) and (d).
- **Predictions:** positive, rising in `B`. Doubt it if drift is no larger on busy days.
- **Closest known factor / old idea:** NW2; none in the old library.
- **Priority:** A. Published mechanism, new application, costless to build.

#### NW72 · `market_stress_day_news` — firm news on a big market day
- **Thesis:** On days when the whole market moves sharply, traders attend to the market, and firm-specific news is processed late.
- **Origin:** new; the opposite is argued by Hirshleifer and Sheng (2022), *from memory* (macro news raises attention to firm news).
- **Type · horizon:** momentum and drift · weeks
- **Inputs:** equal-weighted universe return on *k*; `HARDF`, `z[k]` (industry-adjusted, so the market move is removed).
- **Construction:** `STRESS[k]` = 1 if the absolute universe return on *k* is in the top decile of the trailing 252 sessions. Event: `HARDF[k]`, `STRESS[k]`, not `ERNX[k]`, |`z[k]`| ≥ 0.5. *x* = `z[k]`. `DECAY(x, k+1, 10)`.
- **Variants:** (a) as stated; (b) down days only; (c) top 5%; (d) *H* = 5, 21. Expect (b).
- **Predictions:** positive and above NW2's average. Doubt it if drift is smaller on stress days, which would support the complementarity view.
- **Closest known factor / old idea:** NW71 with a different source of distraction.
- **Priority:** B. Two published views with opposite signs.

#### NW73 · `stale_news_fade` — reacting to old news
- **Thesis:** Some investors trade on an article without checking that it repeats what is already known. The reaction to a stale article is an overreaction and reverses within a week.
- **Origin:** Tetlock (2011), *checked*.
- **Type · horizon:** reversal and overreaction · days
- **Inputs:** `title` + `teaser` of the security's non-LIST articles (`known_safe`); `z[k]`; row *k*+1.
- **Construction:** For article *a*: `T(a)` = its unique tokens, less a fixed English stop-word list and the company's own ticker. `stale(a)` = max over the security's previous 10 non-LIST articles within 30 calendar days of |`T(a)` ∩ `T(b)`| / |`T(a)`|. `ST[k]` = mean `stale` over the day's non-LIST articles (needs at least one earlier article). Event: |`z[k]`| ≥ 0.75, not `ERNX[k]`. *x* = −`z[k]` × `ST[k]`. `DECAY(x, k+1, 5)`.
- **Variants:** (a) as stated; (b) a dummy for `ST` ≥ 0.6; (c) structural staleness with no text: an earlier non-LIST article in the same channel group with the same ticker set in the previous 1-5 sessions, or a `W_UPD` word in the title; (d) the contrast leg: +`z[k]` when `ST` ≤ 0.2; (e) body text where `body_len` > 0. Expect (c) to be the most robust and (b) the strongest.
- **Predictions:** positive; stronger in the small half and where retail interest is high (NWC7). Doubt it if stale-news moves continue.
- **Closest known factor / old idea:** old `dx_jev_stale_fade` (LLM novelty, 0.45 best, 0.18 median). Token overlap is the measure the paper itself used, and it needs no model.
- **Priority:** A. Published, point in time by construction, and specific to text data.

#### NW74 · `roundup_recombination_fade` — yesterday's news in today's round-up
- **Thesis:** Investors recognise a plain reprint but are fooled when old news is recombined with other firms' news in a round-up. The extra move on the round-up day reverses.
- **Origin:** Fedyk and Hodson (2023), *checked*.
- **Type · horizon:** reversal and overreaction · days
- **Inputs:** `nl[k]`, `nf[k]`, `HARDF` over *k*−3 … *k*−1; `z[k]`.
- **Construction:** Event: `nl[k]` ≥ 1, `nf[k]` = 0, `HARDF` on at least one of *k*−3 … *k*−1, |`z[k]`| ≥ 0.5. *x* = −`z[k]`. `DECAY(x, k+1, 3)`.
- **Variants:** (a) as stated; (b) lists of 6-10 tickers only (more salient than long lists); (c) round-ups published on a non-session day; (d) window *k*−5 … *k*−1; (e) only when sign(`z[k]`) equals the sign of the original reaction. Expect (e).
- **Predictions:** positive. Doubt it if round-up-day moves continue as much as original-day moves.
- **Closest known factor / old idea:** NW73; the mechanism differs (recombination, not repetition).
- **Priority:** B. Recent paper; the list structure is exactly what is needed.

#### NW75 · `story_with_legs` — the story keeps producing new articles
- **Thesis:** When a hard event is followed by fresh, non-repeating articles on the next days, information is still arriving and the direction continues.
- **Origin:** new.
- **Type · horizon:** momentum and drift · weeks
- **Inputs:** FOC articles by group on *k*, *k*+1, *k*+2; `stale` (NW73); `CAR(k, k+2)`; row *k*+3.
- **Construction:** Event: `HARDF[k]`; on at least one of *k*+1, *k*+2 a new FOC article in the same channel group with `stale` ≤ 0.5. *x* = `CAR(k, k+2)` / (`σ63`·√3). `DECAY(x, k+3, 10)`.
- **Variants:** (a) as stated; (b) any group on the follow-up days; (c) require the daily returns to share a sign; (d) *H* = 5. Expect (a).
- **Predictions:** positive. Doubt it if stories with follow-ups revert (then follow-ups are just NW73's stale news).
- **Closest known factor / old idea:** NW2 and NW73 predict opposite things for follow-ups; the staleness filter separates them.
- **Priority:** C. Depends on the staleness measure working.

#### NW76 · `expected_news_window` — a firm event that recurs each year
- **Thesis:** Predictable attention events earn a premium, as earnings dates do. Firms with an annual event (an investor day, a product launch, an annual outlook) show a news cluster at the same time each year.
- **Origin:** adapted from Frazzini and Lamont (2007), *from memory* (the earnings announcement premium).
- **Type · horizon:** event-driven · weeks
- **Inputs:** the security's non-`ERNG` FOC `CORP` articles in the two previous years.
- **Construction:** A *cluster* is at least 2 such articles within 3 sessions, outside `ERNX` windows. If each of the two previous years has a cluster centred within ±5 sessions of the same calendar date, the expected date `X` is that date this year (mean of the two centres + 1 or 2 years, moved to a session). *x* = +1 in rows `X`−5 … `X`−1.
- **Variants:** (a) as stated; (b) one previous year only; (c) clusters in the `events` or `previews` channels; (d) fade after: −1 in rows `X`+1 … `X`+5. Expect (a).
- **Predictions:** small positive. Doubt it if expected windows show no excess volume (then the dates are not events).
- **Closest known factor / old idea:** earnings announcement premium (Earnings cluster), extended to other recurring news.
- **Priority:** C. Speculative; few names qualify.

## E. Co-mentions and spillovers

#### NW77 · `event_comention_spillover` — a partner's news day
- **Thesis:** When a stock's news partner has a hard-news move, the stock itself is affected but has no headline of its own, so nobody is prompted to reprice it that day. It follows over the next days.
- **Origin:** Scherbina and Schlusche (2016), *checked*; the event conditioning is new.
- **Type · horizon:** momentum and drift · days
- **Inputs:** `G12` (N9), rebuilt monthly from articles known by the month end; `z_A[k]`, `HARDF_A[k]`; `NEWS_B[k]`; row *k*+1.
- **Construction:** For stock `B`: `S_B[k]` = Σ over partners `A` of `w_AB` × `z_A[k]` × 1[`HARDF_A[k]`]. Event: |`S_B`| > 0 and `NEWS_B[k]` = 0. *x* = `S_B[k]`. `DECAY(x, k+1, 3)`.
- **Variants:** (a) as stated; (b) receivers with or without own news; (c) cross-industry edges only (`sic2` differ), or same-industry only; (d) sources of rank ≤ 500 only; (e) *H* = 1, 5, or less the stock's own move: `S_B` − 0.3·`z_B[k]`. Expect (a) and (c, cross-industry).
- **Predictions:** positive; stronger for small receivers and cross-industry links. Doubt it if partners' no-news moves predict as well as their news moves.
- **Closest known factor / old idea:** old `rx_news_peer1` (1.0) and `rx_event_shock_newsbz_1` (0.54), on the prebuilt edges. New: only news events are sources and only stocks without their own news are receivers.
- **Priority:** A. The old library's best non-LLM family, sharpened by the event filter.

#### NW78 · `same_article_laggard` — two names in one story, one moved
- **Thesis:** A two-company story concerns both firms. When one moves and the other does not, the laggard has not been priced yet.
- **Origin:** new.
- **Type · horizon:** relative value and pairs · days
- **Inputs:** articles with exactly two mapped universe tickers, not LIST, not `ANA`, not `m&a` (target and acquirer diverge by design); `z` of both on *k*. The article is the link; no graph is needed.
- **Construction:** `d` = `z_A[k]` − `z_B[k]`. Event: |`d`| ≥ 1.5 and max(|`z_A`|, |`z_B`|) ≥ 1.5. The laggard (smaller |`z`|) gets *x* = sign(`z` of the leader) × |`d`| / 2; the leader gets 0. `DECAY(x, k+1, 3)`.
- **Variants:** (a) as stated; (b) three-ticker articles, leader = largest |`z`|; (c) by channel (`contracts`, `legal`, `fda` separately); (d) the mirror: fade the leader, −0.5·`z`; (e) *H* = 1, 5. Expect (a) for `contracts`.
- **Predictions:** positive; stronger when the laggard is the smaller firm. Doubt it if laggards do not follow (the story concerned one firm and merely named the other).
- **Closest known factor / old idea:** old `rx_news_rev1` family (1.5-1.9) faded a stock against its rolling co-mention peers. This is event time, on the article that creates the link, and trades the laggard forward.
- **Priority:** A. Uses the article-level link, which the prebuilt edges average away.

#### NW79 · `big_small_spillover` — a large firm's news and the small firms beside it
- **Thesis:** News about a large firm reaches the small firms named with it slowly, because fewer investors follow the small ones. The paper found flow from small to large as well, so both directions are tested.
- **Origin:** Scherbina and Schlusche (2016), *checked*.
- **Type · horizon:** momentum and drift · days
- **Inputs:** non-LIST articles with 2-5 tickers on *k*; universe ranks; `z`.
- **Construction:** For each such article with a member `A` of rank ≤ 300 and |`z_A[k]`| ≥ 1, and a member `B` of rank > 1,000: `B` gets *x* = `z_A[k]` / (`n_tickers` − 1); sum over articles. `DECAY(x, k+1, 3)`.
- **Variants:** (a) as stated; (b) the mirror: `A` gets `z_B[k]` when `B` has `HARDF`; (c) cross-industry pairs only; (d) `B` with `NEWS` from no other article that day; (e) *H* = 1, 5. Expect (d).
- **Predictions:** positive. Doubt it if the small firms move fully on day *k*.
- **Closest known factor / old idea:** old `rx_news_peer1_big` (1.08) on rolling edges; this is article-level and conditioned on the size gap.
- **Priority:** B. Direct question from the brief.

#### NW80 · `attention_spillover_comention` — named next to a hot stock
- **Thesis:** Readers of a story about a hot stock notice the other names in it. The attention spills over, pushes those names up, and they underperform the next month.
- **Origin:** Guo, Peng, Tao and Tu (working paper), *checked*.
- **Type · horizon:** reversal and overreaction · 1-3 months
- **Inputs:** non-LIST articles with 2-5 tickers over *t*−21 … *t*−1; `AN_5` of the co-tagged names at the article's session.
- **Construction:** `SP_B` = Σ over such articles co-tagging `B` with `A` of max(`AN_5` of `A`, 0) / (`n_tickers` − 1), for `A` with higher `dv63` than `B`. Score = −z-score of `SP_B` within size half.
- **Variants:** (a) as stated; (b) window 5 or 63; (c) the plain count of co-mentions with top-100 names; (d) `B` with no `HARDF` of its own in the window; (e) small half only. Expect (d).
- **Predictions:** positive (spillover names underperform); stronger where arbitrage is limited (small half). Doubt it if they outperform over the month (then it is NW77's information flow at a longer horizon).
- **Closest known factor / old idea:** old `rx_news_rev1_attn`; the published mechanism is overvaluation from spilled attention.
- **Priority:** B. A clear, published, opposite-signed counterpart to NW77.

#### NW81 · `new_link_formation` — first time named with a large partner
- **Thesis:** A small firm's first co-mention with a large firm often marks a new commercial tie. The market prices the announcement day but not the change in the firm's prospects.
- **Origin:** new.
- **Type · horizon:** event-driven · 1-3 months
- **Inputs:** non-LIST, non-`ANA` articles with 2-3 mapped tickers; the pair's co-mention history over the previous 504 sessions (articles known before *k*); ranks and market cap; `W_PARTNER`.
- **Construction:** Event for `B` on *k*: co-tagged with `A`; the pair had no co-mention in *k*−504 … *k*−1; each had at least 5 articles in that span; rank of `A` ≤ 500; cap(`B`) < 0.2·cap(`A`); the article is not in `LEG`, `MNA`, `RUM`. *x* = 1 + 1[`contracts` channel or a `W_PARTNER` word]. `HOLD(x, k+2, 21)`.
- **Variants:** (a) as stated; (b) start at *k*+1; (c) any `A`; (d) *x* = sign(`z_B[k]`); (e) *H* = 10, 63. Expect (a).
- **Predictions:** positive. Doubt it if the day-*k* pop reverses.
- **Closest known factor / old idea:** none; the Company links cluster uses edge levels, not edge births.
- **Priority:** B. A new-information event that only the raw ticker table shows.

#### NW82 · `channel_peer_contagion_competition` — does a rival's news help or hurt
- **Thesis:** Some news is about the whole industry (a lawsuit, a short report, a warning) and spreads to rivals with the same sign. Other news is a rival's gain at your expense (a contract won, a drug approved). Rivals price both slowly.
- **Origin:** Gande and Lewis (2009), *from memory*, for lawsuit spillovers; the two-sided rule is new.
- **Type · horizon:** event-driven · weeks
- **Inputs:** source events (FOC, group *g*, |`z_A[k]`| ≥ 2); peers = `A`'s `G12` partners in the same `sic2`, up to 10.
- **Construction:** Each peer gets *x* = +`z_A[k]`/2 for *g* in {`LEG`, `SHORT`, guidance}, and *x* = −`z_A[k]`/2 for *g* in {`CON`, `FDA`}. Sum over sources. `DECAY(x, k+1, 5)`.
- **Variants:** (a) as stated; (b) each group alone; (c) all `sic2` members as peers; (d) peers with `NEWS` = 0 on *k* only; (e) *H* = 3, 10. Expect (b) for guidance and `LEG`.
- **Predictions:** positive. Doubt a group if its peers move the wrong way on day *k* itself.
- **Closest known factor / old idea:** old `rx_event_guide_combo3_63` and the earnings spillover composites (Company links and Earnings clusters). The channel-specific sign is new.
- **Priority:** B. Economic sign fixed in advance per event type.

#### NW83 · `two_ticker_pair_reversion` — pairs the newsroom writes about together
- **Thesis:** Two firms repeatedly covered in the same two-company stories are close substitutes. A gap that opens between them with no news on either side closes.
- **Origin:** new construction of the old co-mention reversal.
- **Type · horizon:** relative value and pairs · weeks
- **Inputs:** `G2` (N9); `CAR(t−5, t−1)` of the stock and its partners; `HARDF` over the window.
- **Construction:** `PR_B` = (Σ_A `w_AB` × `CAR_A(t−5, t−1)` − `CAR_B(t−5, t−1)`) / (`σ63`·√5). Score = `PR_B` if `B` has no `HARDF` in *t*−5 … *t*−1, else 0.
- **Variants:** (a) as stated; (b) windows 1, 10, 21; (c) `G12` in place of `G2`; (d) no news filter; (e) also require no `HARDF` for partners holding more than half the weight. Expect (e).
- **Predictions:** positive. Doubt it if the news filter does not improve on (d).
- **Closest known factor / old idea:** old `rx_news_rev1_nonews` (1.91, one day) and `rx_news_peerrev21` (0.53-0.73). This is close to them; what is new is the two-ticker graph built here, the 5-10 day window and the filter on both legs.
- **Priority:** B. Close to a strong old family; value lies in the top-2,000 rebuild and the cleaner graph.

## F. Text rules without a language model

#### NW84 · `dictionary_tone_fast` — negative words in the day's headlines
- **Thesis:** The share of negative words in firm-specific stories predicts the next days' returns beyond the first reaction.
- **Origin:** Tetlock, Saar-Tsechansky and Macskassy (2008), *from memory*; Loughran and McDonald (2011), *from memory*.
- **Type · horizon:** momentum and drift · days
- **Inputs:** `DIR` of FOC non-`ANA` articles (N7, `known_safe`); `z[k]`.
- **Construction:** `TONE[k]` = mean `DIR` over the day's FOC non-`ANA` articles. Score = residual of `TONE[k]` on `z[k]` in that day's cross-section (tone the price has not expressed). `DECAY(x, k+1, 3)`.
- **Variants:** (a) as stated; (b) raw `TONE`; (c) negative words only; (d) General Inquirer lists; (e) the first 200 body tokens added where `body_len` > 0. Expect (c).
- **Predictions:** positive, small. Doubt it if tone and `z[k]` are uncorrelated on the event day (the dictionary then measures nothing on headlines).
- **Closest known factor / old idea:** old `dx_news_sent_mom` (LLM, slow, weak). This is fast and uses a fixed published dictionary.
- **Priority:** B. The standard non-LLM benchmark; cheap.

#### NW85 · `question_headline_fade` — a headline that asks
- **Thesis:** A headline phrased as a question reports no fact. A move on such a day is speculation and fades.
- **Origin:** new.
- **Type · horizon:** reversal and overreaction · days
- **Inputs:** `has_q` of FOC articles (`known_safe`); `HARD`, `z[k]`.
- **Construction:** Event: at least one FOC article with `has_q`, `HARD[k]` = 0, |`z[k]`| ≥ 1. *x* = −`z[k]`. `DECAY(x, k+1, 3)`.
- **Variants:** (a) as stated; (b) `HARD` allowed; (c) unsigned −1; (d) *H* = 5.
- **Predictions:** positive. Doubt it if it adds nothing to NW8 on the same days.
- **Closest known factor / old idea:** NW8 with a title rule.
- **Priority:** C. Narrow refinement.

#### NW86 · `quantitative_headline` — a number in the headline
- **Thesis:** A number is salient and easy to act on, so quantified news is priced at once. Qualitative hard news (a probe, a departure, a partnership without terms) is harder to value and drifts.
- **Origin:** adapted from Huang, Nekrasov and Teoh (2018), *from memory* (headline salience).
- **Type · horizon:** momentum and drift · weeks
- **Inputs:** `has_num` of FOC `CORP` titles (`known_safe`); `z[k]`.
- **Construction:** Event: `HARDF[k]`, not `ERNX[k]`, |`z[k]`| ≥ 0.5. *q* = +1 if no FOC `CORP` title has a digit; −1 if all do; else 0. *x* = *q*·`z[k]`. `DECAY(x, k+1, 10)`.
- **Variants:** (a) as stated; (b) qualitative leg only; (c) `W_AMT` in place of any digit; (d) *H* = 5.
- **Predictions:** positive. The competing story is that numbers mark material news that drifts more. Doubt it if the quantified leg drifts more.
- **Closest known factor / old idea:** NW2 with a salience split.
- **Priority:** C. Either sign is informative.

#### NW87 · `headline_complexity_drift` — long, dense items
- **Thesis:** Long headlines and long stories take more effort to process; their reactions are completed more slowly.
- **Origin:** adapted from You and Zhang (2009), *from memory* (complex filings).
- **Type · horizon:** momentum and drift · weeks
- **Inputs:** `tlen` and `body_len` of FOC `CORP` articles, each as a percentile within the previous 252 sessions' articles; `z[k]`.
- **Construction:** `CX[k]` = mean of the two percentiles over the day's FOC `CORP` articles, minus 0.5. Event: `HARDF[k]`, not `ERNX[k]`, |`z[k]`| ≥ 0.5. *x* = `z[k]` × 2·`CX[k]`. `DECAY(x, k+1, 10)`.
- **Variants:** (a) as stated; (b) title only; (c) body only, 2019 on; (d) *H* = 5.
- **Predictions:** positive. Doubt it if length merely tracks importance and heavy coverage (NW14's negative leg).
- **Closest known factor / old idea:** NW14 and NW16.
- **Priority:** C. Weak prior.

#### NW88 · `litigious_tone_shift` — the vocabulary around a firm turns legal
- **Thesis:** Legal and negative vocabulary creeps into a firm's coverage before the problem becomes a headline event.
- **Origin:** new; dictionary from Loughran and McDonald (2011), *from memory*.
- **Type · horizon:** momentum and drift · 1-3 months
- **Inputs:** tokens of title + teaser of the security's FOC articles in two windows (`known_safe`).
- **Construction:** `L1` = share of tokens in the litigious or negative lists over *t*−63 … *t*−1; `L0` = the same over *t*−315 … *t*−64; each needs at least 5 articles. Score = −(`L1` − `L0`), z-scored.
- **Variants:** (a) as stated; (b) litigious only; (c) uncertainty list; (d) window 126; (e) the growth in the count of `legal`-channel articles in place of words.
- **Predictions:** positive. Doubt it if the shift only follows price falls and adds nothing after controlling for `CAR(t−63, t−1)`.
- **Closest known factor / old idea:** old `dx_news_sent_mom` (level of LLM sentiment, weak). This is a change in a narrow vocabulary.
- **Priority:** C. Slow text signals did poorly before.

#### NW89 · `specialist_author` — written by someone who covers the sector
- **Thesis:** A writer who mostly covers one industry knows what is new; a generalist or a desk byline reports what is already visible. Moves on specialist articles are information.
- **Origin:** adapted from Ahern and Sosyura (2015), *checked* (specialised reporters are more accurate).
- **Type · horizon:** momentum and drift · days
- **Inputs:** `author` (2018 on); each author's articles over the trailing 252 sessions, known before *k*; `z[k]`.
- **Construction:** `SPEC` = 1 if the author has at least 50 non-LIST articles in the trailing 252 sessions and at least 30% of them are tagged to the stock's `sic2`. `GEN` = 1 if the author has at least 200 and no `sic2` exceeds 10%. Event: a FOC article on *k*, |`z[k]`| ≥ 0.5. *x* = `z[k]` × (`SPEC` − 0.5·`GEN`). `DECAY(x, k+1, 3)`.
- **Variants:** (a) as stated; (b) specialist leg only; (c) thresholds 20% and 40%; (d) *H* = 5.
- **Predictions:** positive. Doubt it if the two legs do not differ.
- **Closest known factor / old idea:** none; bylines were not used before.
- **Priority:** C. Only 2018 on.

#### NW90 · `author_track_record` — writers whose stories have had follow-through
- **Thesis:** Some writers consistently report what the market has not finished pricing; others consistently write after the fact. Past follow-through of a writer's articles predicts the next one's.
- **Origin:** new.
- **Type · horizon:** momentum and drift · days
- **Inputs:** `author` (2018 on; usable from 2019 after a year of warm-up); for each past FOC article of the author with R-session *j* ≤ *k*−6: `z[j]` and `CAR(j+1, j+5)`.
- **Construction:** `Q_u` = mean over the author's FOC articles with *j* in *k*−504 … *k*−6 of sign(`z[j]`) × `CAR(j+1, j+5)` / (`σ63`·√5). Shrink: `Q̃` = `Q` × *n* / (*n* + 100), *n* ≥ 50. Standardise `Q̃` across authors active in the window. Event: a FOC article by *u* on *k*, |`z[k]`| ≥ 0.5. *x* = `z[k]` × clip(`Q̃_u`, −2, 2). `DECAY(x, k+1, 5)`. All inputs to `Q` end at least 6 sessions before *k*.
- **Variants:** (a) as stated; (b) `Q` per author and channel group; (c) an unsigned record: mean `CAR(j+1, j+5)` after the author's articles, used as *x* directly; (d) window 252; (e) `ROBO` authors excluded.
- **Predictions:** positive if skill persists. Doubt it if `Q` has no persistence from one year to the next.
- **Closest known factor / old idea:** none. A small learned model, point in time by construction.
- **Priority:** C. Frontier idea; history is short and bylines change.

## G. Massive news (*short history*: 2021-04 to 2023-12)

All theses in this section use `massive_articles` and `massive_article_tickers` with their `known` (built on `available_utc`, rolled to a session). R-windows use `published_utc`, and are usable from row *k*+1, by which time the hourly batch has landed. `insights` and `sentiment` are never read. Results rest on under three years and should be read as indicative.

#### NW91 · `press_release_intensity` — firms that issue many press releases
- **Thesis:** Firms that promote themselves heavily relative to the editorial coverage they earn are managing their stock price; the promoted price is too high.
- **Origin:** adapted from Solomon (2012), *from memory* (selective publicity).
- **Type · horizon:** risk premia and quality · 3-12 months
- **Inputs:** Massive articles by `publisher` over *t*−126 … *t*−1: GlobeNewswire (press releases) and editorial publishers (all others except Zacks, whose output is largely automatic).
- **Construction:** `PRC`, `EDC` = the two counts (NARROW articles). Universe: securities with at least one GlobeNewswire article in the trailing 504 sessions (other firms use wires we do not see). Score = −residual of log(1 + `PRC`) on log(1 + `EDC`), log market cap and `sic2` dummies, per date.
- **Variants:** (a) as stated; (b) window 63 or 252; (c) the change: `PRC` over 63 sessions against the previous 189, scaled (a burst before a financing); (d) small half only; (e) titles with `W_CLASS` words dropped (law-firm notices are not the firm's own releases). Expect (e) with (c).
- **Predictions:** positive (heavy issuers underperform); stronger in the small half and in SIC 28. Doubt it if the wire choice, not behaviour, drives the count.
- **Closest known factor / old idea:** NW33 (promotion by others); this is promotion by the firm.
- **Priority:** B. *Short history.* A slow signal from a field Benzinga lacks.

#### NW92 · `uncovered_press_release` — a release no newsroom picked up
- **Thesis:** A press release that moves the price but is not written up by any newsroom reaches few investors, and the reaction is completed slowly.
- **Origin:** adapted from Bushee, Core, Guay and Hamm (2010), *from memory* (the press as an intermediary).
- **Type · horizon:** momentum and drift · weeks
- **Inputs:** GlobeNewswire articles (NARROW, no `W_CLASS` word) in the R-window of *k*; Benzinga non-LIST articles for the security in the R-window of *k*; `z[k]`.
- **Construction:** Event: such a release on *k*, |`z[k]`| ≥ 0.75, and `nx[k]` = 0 in Benzinga. *x* = `z[k]`. `DECAY(x, k+1, 10)`. Contrast alpha: releases with `nx[k]` ≥ 1, same construction.
- **Variants:** (a) as stated; (b) also no article from any other Massive publisher; (c) small half only; (d) *H* = 5, 21; (e) releases with `OVN` slot only. Expect (b).
- **Predictions:** positive and above the covered contrast. Doubt it if uncovered releases are uncovered because they are empty (no drift, no reaction).
- **Closest known factor / old idea:** NW14 across two sources.
- **Priority:** B. *Short history.* The two sources together identify dissemination.

#### NW93 · `publisher_breadth_spike` — suddenly everyone writes about it
- **Thesis:** A jump in the number of different outlets covering a stock, most of them retail-facing, marks a peak in attention.
- **Origin:** adapted from Barber and Odean (2008), *from memory*.
- **Type · horizon:** reversal and overreaction · weeks
- **Inputs:** distinct `publisher` values with a NARROW article on the security over *t*−5 … *t*−1 and over each earlier 5-session block.
- **Construction:** `PB` = distinct publishers in *t*−5 … *t*−1; `PB0` = mean of the same count over the 25 non-overlapping blocks in *t*−130 … *t*−6. Score = −(`PB` − `PB0`) / √(`PB0` + 0.5), within size half. Restrict to publishers present in the data for the whole trailing year (Quartz and Invezz stop in 2022).
- **Variants:** (a) as stated; (b) 21-session blocks; (c) `ERNX` sessions excluded; (d) only when `CAR(t−5, t−1)` > 0.
- **Predictions:** positive. Doubt it if breadth spikes are followed by continuation.
- **Closest known factor / old idea:** NW26, with breadth in place of volume.
- **Priority:** B. *Short history.*

#### NW94 · `retail_outlet_coverage` — featured by a retail-advice outlet
- **Thesis:** Stock-picking articles aimed at individuals bring a short burst of buying with no information.
- **Origin:** adapted from Engelberg, Sasseville and Williams (2012), *from memory*.
- **Type · horizon:** reversal and overreaction · weeks
- **Inputs:** Massive articles from The Motley Fool with `n_tickers` ≤ 3, weight 1/`n_tickers`, over *t*−5 … *t*−1 and a 126-session baseline.
- **Construction:** Abnormal count as in N8 (`AN_5`, with the publisher's own total as `G`). Score = −`AN_5`, within size half.
- **Variants:** (a) as stated; (b) Investing.com or PennyStocks in place of The Motley Fool; (c) Zacks, with the opposite sign (its items follow estimate revisions, so they proxy for a momentum-type signal); (d) the first article in 63 sessions as an event, *x* = −1, held 10. Expect (d).
- **Predictions:** positive for (a). Doubt it if featured names outperform.
- **Closest known factor / old idea:** NW34 from another source.
- **Priority:** B. *Short history.*

#### NW95 · `single_source_news` — only one newsroom has it
- **Thesis:** A hard item carried by Benzinga alone has reached a narrow audience; the same item carried by several outlets is known to all.
- **Origin:** new.
- **Type · horizon:** momentum and drift · days
- **Inputs:** `HARDF[k]` from Benzinga; the number `nb` of other Massive publishers (Benzinga's own copy excluded) with an article on the security in the R-window of *k*; `z[k]`.
- **Construction:** Event: `HARDF[k]`, not `ERNX[k]`, |`z[k]`| ≥ 0.5. *m* = 1 if `nb` = 0; 0.3 if `nb` = 1 or 2; −0.3 if `nb` ≥ 3. *x* = *m*·`z[k]`. `DECAY(x, k+1, 5)`.
- **Variants:** (a) as stated; (b) single-source leg only; (c) GlobeNewswire not counted in `nb`; (d) *H* = 3, 10.
- **Predictions:** positive. Doubt it if drift rises with `nb`.
- **Closest known factor / old idea:** NW14 and NW66.
- **Priority:** B. *Short history.*

#### NW96 · `crowd_opinion_tone` — the tone of crowd-written analysis
- **Thesis:** Opinion pieces by investors contain views that are not yet in the price; their negative-word share predicts returns over the following weeks.
- **Origin:** Chen, De, Hu and Hwang (2014), *from memory*.
- **Type · horizon:** momentum and drift · 1-3 months
- **Inputs:** Massive articles from Seeking Alpha with `n_tickers` ≤ 2; `DIR` on `title` + `description` (N7).
- **Construction:** `ST` = Σ `DIR` over *t*−21 … *t*−1. Score = z-score of `ST` among names with at least one such article; others 0.
- **Variants:** (a) as stated; (b) negative words only; (c) window 63; (d) the count alone, with a negative sign (attention).
- **Predictions:** positive. Doubt it if tone on titles and summaries is too sparse to rank names.
- **Closest known factor / old idea:** NW84 on a different author population.
- **Priority:** C. *Short history*, and only titles and summaries.

---

## Conditioners

These are not expected to predict returns alone. They describe the information environment and should change how strongly other signals work. Each is a daily value per stock unless marked market-wide. All are known in row *t* from articles known through *t*−1 (and bars through *t*−1).

#### NWC1 · `coverage_level` — how covered the stock is for its size
- **Thesis:** Information reaches the price faster for well-covered names; coverage also amplifies crowd behaviour.
- **Origin:** Fang and Peress (2009), *checked*; Hillert, Jacobs and Müller (2014), *checked*.
- **Inputs:** `COVR` (N8).
- **Construction:** `COVR[t]`, ranked within size half. Variants: without `ANA` and `ERNG` articles; 126-session window.
- **Strengthens / weakens:** low coverage should strengthen reversal (NW1, price-cluster reversal), lead-lag and spillovers (NW77, NW79), post-event drift (NW2, earnings drift). High coverage should strengthen momentum (NW32) and attention-reversal signals (NW26).

#### NWC2 · `abnormal_attention` — more news than usual, whatever the reason
- **Thesis:** A stock under unusual attention is priced by a different crowd for a few weeks.
- **Origin:** Barber and Odean (2008), *from memory*.
- **Inputs:** `AN_5`, `AN_21` (N8), all non-LIST articles including earnings and analyst items; total `body_len` as an alternative weight.
- **Construction:** max(`AN_5`, 0) and max(`AN_21`, 0), unsigned.
- **Strengthens / weakens:** should strengthen short-horizon reversal of up-moves and weaken slow value and quality signals while attention is high; should raise expected volatility (for risk scaling).

#### NWC3 · `days_since_news` — how fresh the last article is
- **Thesis:** Prices just after news contain information; prices long after news contain accumulated noise.
- **Origin:** Tetlock (2010), *checked*.
- **Inputs:** sessions since the last non-LIST article; a flag for an article in the K-window of *t*.
- **Construction:** min(sessions since last article, 63) / 63, and the today flag. Variant: since the last `HARD` article.
- **Strengthens / weakens:** long gaps should strengthen reversal and pairs signals; the today flag should weaken reversal and switch on event signals.

#### NWC4 · `news_variance_share` — is this stock moved by news or by flow
- **Thesis:** For some stocks most variance arrives on news days; for others it arrives on quiet days. The first group's price path is information.
- **Origin:** Boudoukh et al. (2019), *checked*.
- **Inputs:** `ar`, `NEWS` over the trailing 252 sessions.
- **Construction:** `VS` of NW37, residualised on the fraction of news days.
- **Strengthens / weakens:** high share should strengthen momentum and drift signals and weaken reversal; low share the opposite.

#### NWC5 · `news_type_entropy` — how varied the firm's news is
- **Thesis:** A firm with many kinds of news is complex and harder to value.
- **Origin:** new; related to Cohen and Lou (2012), *from memory* (complicated firms).
- **Inputs:** counts of non-LIST articles by channel group over the trailing 252 sessions.
- **Construction:** Shannon entropy of the group shares (at least 10 articles), residualised on log article count.
- **Strengthens / weakens:** high entropy should strengthen drift after events (NW2, NW15, NW39) and fundamental under-reaction signals.

#### NWC6 · `busy_day_index` — competition for attention today (market-wide)
- **Thesis:** On crowded days every firm's news gets less attention.
- **Origin:** Hirshleifer, Lim and Teoh (2009), *checked*.
- **Inputs:** `B[k]` of NW71; the share of the universe inside an `ERNX` window.
- **Construction:** one number per session, applied to every event dated that session.
- **Strengthens / weakens:** should strengthen every event-drift signal dated on a busy day, in this and other clusters (earnings, analyst actions, insider filings).

#### NWC7 · `retail_media_share` — who writes about the stock
- **Thesis:** A stock whose coverage is mostly trading ideas, option alerts and lists is followed by short-horizon individual traders.
- **Origin:** new.
- **Inputs:** `PROMO` articles and movers-list appearances over the trailing 126 sessions, as a share of all the stock's articles (channel-normalised, N8).
- **Construction:** the share, ranked within size half; 0.5 for names with fewer than 5 articles.
- **Strengthens / weakens:** should strengthen reversal, stale-news fade (NW73), attention fades (NW26, NW34) and lottery-type signals; should weaken slow drift signals.

#### NWC8 · `analyst_item_share` — institutional attention, from counts
- **Thesis:** A stock whose news is mostly analyst items is watched by institutions, and events are priced quickly.
- **Origin:** new.
- **Inputs:** `ANA` articles as a share of the stock's non-LIST articles over the trailing 252 sessions; distinct sessions with an `ANA` article.
- **Construction:** the share, and the session count residualised on log market cap. Compare within a date only: the analyst channels' volumes swing over the years.
- **Strengthens / weakens:** high values should weaken event drift and lead-lag; low values strengthen them.

#### NWC9 · `movers_list_rate` — how often the stock makes the lists
- **Thesis:** Frequent list members are the names attention traders rotate through.
- **Origin:** Kumar, Ruenzi and Ungeheuer, *checked*.
- **Inputs:** sessions with a movers-list appearance over the trailing 63 sessions.
- **Construction:** the count, ranked within size half.
- **Strengthens / weakens:** should strengthen short-term reversal and volatility-type shorts; a useful control for NW21 and NW33.

#### NWC10 · `comention_centrality` — position in the news graph
- **Thesis:** A stock with many, evenly weighted news partners is a hub whose price aggregates many influences; a stock with one dominant partner follows it.
- **Origin:** adapted from Schwenkler and Zheng (2019), *from memory* (the news-implied network).
- **Inputs:** `G12` (N9).
- **Construction:** degree (number of partners before the top-20 cut) and the Herfindahl index of the weights.
- **Strengthens / weakens:** high concentration should strengthen NW77, NW78 and NW83 for that stock; high degree should strengthen attention-spillover (NW80) and weaken single-partner lead-lag.

#### NWC11 · `news_timing_profile` — when the firm's news arrives
- **Thesis:** Firms whose news comes outside trading hours have gap-driven prices; firms whose news comes intraday are repriced continuously.
- **Origin:** new.
- **Inputs:** slots (N2) of the security's FOC `CORP` articles over the trailing 252 sessions.
- **Construction:** share in `OVN`; share after 16:00; share on Fridays and non-session days.
- **Strengthens / weakens:** high `OVN` share should strengthen overnight-gap signals (NW4, NW5, NW17); a high Friday or after-close share may mark firms that time bad news (strengthens NW3 and NW70).

#### NWC12 · `uncertainty_word_share` — hedged language in the coverage
- **Thesis:** When information is ambiguous, investors under-react to it more.
- **Origin:** Zhang (2006), *from memory* (information uncertainty); Loughran and McDonald (2011), *from memory*.
- **Inputs:** uncertainty and weak-modal words (N7) in title + teaser of the stock's FOC articles over the trailing 63 sessions.
- **Construction:** share of tokens, z-scored across names with at least 5 articles.
- **Strengthens / weakens:** should strengthen momentum and event drift; should strengthen rumour fades (NW41).

#### NWC13 · `staleness_level` — how repetitive the stock's news is
- **Thesis:** Some names receive a steady stream of repeats and updates; their news days carry less information on average.
- **Origin:** Tetlock (2011), *checked*.
- **Inputs:** `stale` (NW73) of the stock's articles over the trailing 63 sessions.
- **Construction:** the mean, for names with at least 5 articles.
- **Strengthens / weakens:** high staleness should weaken news-day drift (NW2) and strengthen reversal on that stock's news days.

#### NWC14 · `expected_news_hazard` — the chance of news tomorrow
- **Thesis:** Mispricing is corrected when news arrives, so signals pay off on news days. Knowing when news is likely tells when other signals will pay.
- **Origin:** Engelberg, McLean and Pontiff (2018), *from memory* (anomaly returns are several times higher on news days).
- **Inputs:** the security's own history of `HARD` days: weekday, sessions since the last one, the `ERNX` calendar a year back, the count in the last 5 and 21 sessions.
- **Construction:** a logistic model of `HARD[t+1]` on those inputs, refitted each January on all earlier years only; the fitted probability.
- **Strengthens / weakens:** high hazard should strengthen every mispricing signal over the next days and raise expected volatility; low hazard favours reversal and pairs.

#### NWC15 · `market_news_intensity` — the news regime (market-wide)
- **Thesis:** The balance between information-driven and flow-driven markets changes over time.
- **Origin:** Savor (2012), *checked* (the ratio of no-information to information shocks forecasts momentum returns).
- **Inputs:** each session, the universe's |`z`| ≥ 2.5 moves split by `NEWS` and `NONEWS`; the universe's total non-LIST articles against its trailing 252-session trend.
- **Construction:** the trailing 21-session ratio of no-news to news large moves; the detrended article total.
- **Strengthens / weakens:** a high no-news ratio should strengthen reversal families and weaken momentum; a high article total (earnings season, crises) should strengthen event drift.

#### NWC16 · `share_of_voice_gap` — less attention than its weight in the industry
- **Thesis:** Names that get less than their share of an industry's coverage learn from the others with a lag.
- **Origin:** new.
- **Inputs:** `NEG` of NW29.
- **Construction:** as there.
- **Strengthens / weakens:** should strengthen industry lead-lag, analyst-revision spillovers and peer-earnings signals for high-`NEG` names.

#### NWC17 · `publisher_breadth` — how many outlets follow the stock (*short history*)
- **Thesis:** Breadth of outlets is breadth of audience.
- **Origin:** new.
- **Inputs:** distinct Massive publishers with a NARROW article over the trailing 126 sessions (publishers present all year).
- **Construction:** the count, residualised on log market cap.
- **Strengthens / weakens:** as NWC1, with more weight on retail audiences; low breadth should strengthen NW92 and NW95.

#### NWC18 · `press_release_share` — how much of the news the firm writes itself (*short history*)
- **Thesis:** When most of what is published about a firm is its own releases, the information is one-sided.
- **Origin:** Solomon (2012), *from memory*.
- **Inputs:** `PRC` / (`PRC` + `EDC`) of NW91 over the trailing 252 sessions.
- **Construction:** the share, for names with at least 5 Massive articles.
- **Strengthens / weakens:** high share should strengthen negative-news drift (bad news is held back, then lands hard) and weaken the informativeness of positive news days.

---

## Cross-source ideas

Each needs data outside this card. Listed briefly for the cross-source agent.

1. **A filing nobody wrote about** (news × SEC filings). An 8-K with a material item and no Benzinga article in its R-window is unattended; follow its reaction. The mirror: an article with no filing behind it is soft. Probably the strongest cross-source use of this table.
2. **Rumour confirmation from filings** (news × SEC filings). The old `dx_rumor_fade` design: exit NW41 on a 13D, tender-offer or merger filing; also time-to-confirmation as a credibility score per rumour type.
3. **Covered versus uncovered insider purchases** (news × insider trades). Form 4 purchases with and without an `insider trades` article; the lag between filing and article; drift after the article conditional on dollar value.
4. **Short sellers into news** (news × short selling). Short interest or daily short volume rising before a negative news day (informed) versus after it (late); days-to-cover as an amplifier of NW3's negative leg; the old `dx_short_news_day`.
5. **Who holds the stock** (news × institutional holdings). News drift by 13F ownership breadth and by retail share; NW8, NW26 and NW34 should live in low-institutional names.
6. **Scheduled versus unscheduled** (news × earnings calendar). Use expected earnings dates to label every news day as scheduled or not; a results date with no article at all (silent earnings) in the small half; pre-announcements dated exactly.
7. **Contract value against revenue** (news × fundamentals). Replace market cap in NW53 with trailing revenue; test whether NW54's contract flow predicts the next revenue surprise.
8. **Shelf, then deal** (news × SEC filings). An effective shelf registration followed by an `offerings` article; at-the-market programmes; the gap between filing and deal as supply overhang.
9. **Analyst change with or without a trigger** (news × analyst actions). A rating change on a `HARD` day versus a quiet day; Savor's rule that drift exists only when the price move and the recommendation change agree.
10. **Attention not explained by news** (news × alternative data). Wikipedia views residualised on the article count: interest with no news behind it.
11. **Firm news on macro days** (news × macro and ETF). Hard news dated on scheduled macro releases; firm news on days of heavy sector-ETF flow.
12. **Which graph carries news** (news × company links). Propagate news-day returns (NW77's sources) along customer-supplier, product-similarity and common-ownership edges, and compare with `G12`.
13. **Awards and decisions from the source** (news × government and trial data). Government contract awards and trial registry changes with and without an article; regulatory decision dates for a scheduled-event version of NW55.
14. **Announced versus executed** (news × fundamentals). Buyback articles against shares actually retired; dividend articles against the `div` series.
15. **The first half hour** (news × intraday bars). Measure the share of the reaction completed in the 30 minutes after `published`, and trade the remainder; this would replace the daily proxies in NW4, NW6 and NW17.
16. **News links for pair selection** (news × price stat-arb). Use `G2` pairs as candidates for cointegration pairs, and suspend a pair when either leg has a `HARD` day.

## For other agents

- **Analyst actions.** Coverage-initiation waves from the `initiation` channel; the analyst channels' volumes swing with labelling (price-target items fall from 35k to 4k and rise to 64k a year), so counts need within-date normalisation; rating changes split by NWC3 (news today or not).
- **Company links.** NW77, NW78 and NW81 can be rebuilt on the prebuilt edges; edge births (NW81) and the article-level link (NW78) are not in the edge tables; old peer-earnings composites stay with that cluster.
- **Earnings.** NW68's coverage term and NWC6's busy-day index are conditioners for post-earnings drift; `previews` articles as a point-in-time source of expected dates; off-cycle guidance (NW58) overlaps any guidance table.
- **Price and volume.** The `NONEWS` mask (NW1) and the `OVN` article flag (NW4, NW5) are general conditioners for every reversal and gap signal there.
- **Filings and events.** Activist stakes (NW62), lock-ups (NW63) and deal targets (NW45) are better dated and described by filings.

## Open questions and data we lack

1. **The full channel list.** The card names about 45 of the 123 labels. A table of every label with its first and last year and yearly counts would let the groups in N3 be checked, and would show what `general`, `previews`, `events`, `top stories` and `exclusives` contain.
2. **Ticker order.** If the first entry of `tickers` is the main subject, multi-ticker stories could be split into subject and bystanders. This would sharpen NW13, NW78 and NW79.
3. **First versions.** Only the latest version of each article is kept. First-version titles and an edit log would remove the need for `known_safe` and would turn NW24 into a proper signal.
4. **LLM reads for the new names and for 2022-2023.** Materiality, direction, novelty and event type were the strongest old family (2.41, 1.30, 1.22, 1.13). Every thesis in sections A and C would take them as a better mask. A model with a training cut-off before the article date is needed to keep them point in time.
5. **Embeddings for staleness.** NW73 and NW74 use token overlap; an embedding model fixed before 2012, or refitted on past data only, would measure repetition better.
6. **Press releases before 2021.** NW91 and NW92 need a wire feed with history; the Benzinga `press releases` channel is populated in 2015 only.
7. **Massive before 2021-04.** Everything in section G rests on under three years.
8. **Intraday prices at the article's timestamp.** The daily proxies for absorption (NW4, NW6, NW17) would be replaced by direct measurement.
9. **`tags`.** Empty for most articles; what they hold when present is not described.
10. **Readership.** Page views or alert counts per article would measure attention directly.
11. **Trading halts.** A halt feed would replace the word rule in NW67.
12. **Old results' sign conventions.** The brief gives −1.03 for abnormal Wikipedia views and −0.65 for split announcements without saying which direction each was written in; NW26 and NW64 assume the old ideas were long attention and long the split.
13. **Use of the open in row *t*.** NW4, NW5 and the K-aligned variants assume `r_on[t]` may be used at 15:30 of *t*, as the price card implies. If not, use their lagged variants.
14. **Dictionary files.** Confirm that the 2011 version of the Loughran-McDonald lists is the one on disk; later versions add words chosen with later data.
15. **Analyst items in this cluster.** NW68 and NW69 count `ANA` articles. If the Analyst actions cluster de-duplicates these into actions, its counts would be cleaner than article counts.

## Removed or merged in the second pass (45)

**Merged into a surviving thesis (26):**
1. News-minus-no-news reversal spread → NW1 variant (d).
2. After-hours bad news as its own thesis → NW4 variants (b), (c).
3. Articles in the last half hour alone → NW6 variant (c).
4. Unusual news flow with a volatility shock → NW26 variant (d).
5. Unsigned "in the news yesterday" effect → NW26 variant (b).
6. Continuous information and momentum → NW20 variant (d).
7. Update and correction flags → NW73 variant (c).
8. Rumour denials → NW42.
9. Debt financing versus equity → NW49 variant (c).
10. Press-release bursts against the firm's own baseline → NW91 variant (c).
11. Zacks coverage events → NW94 variant (c).
12. Television stock-picker mentions → NW34 variant (d).
13. Weekend news alone → NW70 variant (b).
14. Same-industry versus unrelated distraction → NW71 variant (c).
15. Holiday-thinned days → NW71 variant (e).
16. Cross-industry co-mention lead-lag → NW77 variant (c).
17. Peer news when the stock has none → NW77's main form.
18. Customer-supplier-like two-ticker contract stories → NW78 variant (c).
19. Repeated management departures → NW52 variant (d).
20. Tone not yet in the return → NW84's main form.
21. Press releases timed after hours or on Fridays → NW70 and NW92 variant (e).
22. A late explanation of an overnight move → NW11 variant (d).
23. Titles that describe the move itself → the explainer rule of NW22.
24. Settlements as removal of an overhang → NW57 variant (d).
25. Capitulation rebound after regulatory crashes → NW56 variant (b).
26. Reverse splits → NW64.

**Removed (19):**
27. Co-mention reversal on the prebuilt edges (old `rx_news_rev1*`): exact repeat, owned by Company links.
28. Peer earnings news composites (old `rx_event_comp_news*`, `rx_event_eanews*`): Company links and Earnings.
29. Reversal masked by LLM materiality: needs LLM scores.
30. LLM direction times materiality: needs LLM scores.
31. LLM novelty and surprise: needs LLM scores.
32. Run-up into regulatory decision dates parsed from text: no reliable fixed rule for the date; see cross-source 13.
33. Dividend-month premium from predicted dividend news: belongs with dividend data.
34. Pre-earnings premium from preview articles: the Earnings cluster owns expected dates.
35. Coverage-initiation waves: Analyst actions.
36. Coverage of 52-week-high lists: a price signal with a news label.
37. Return seasonality on news days: price cluster.
38. Massive `keywords` as topics: about two per article and no stable taxonomy.
39. Massive `insights` and `sentiment`: null throughout the research window.
40. Author-level signals before 2018: bylines are house names.
41. Industry news waves on market-adjusted returns: industry neutralisation removes them; replaced by NW77 and NW82.
42. Reversal of co-movement among list members: duplicate of NW21 and NW74.
43. Event types from `tags`: empty for most articles and free-form.
44. Regularity of a firm's news timing as a signal: no mechanism.
45. Where the stock closed in the day's range on a news day: price cluster.
