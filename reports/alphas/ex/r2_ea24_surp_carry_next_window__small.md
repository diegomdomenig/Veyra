# r2_ea24_surp_carry_next_window__small

EA24: the latest release's surprise held only in the expected window of the next release, from X - k to X + 10 sessions until a release is known (X: the next fiscal quarter's release date a year earlier + 364 days); own-history scales only; EA1's SZ in W(3), less liquid half of the universe (63-session dollar volume rank through t-1).

Family EA, catalogue idea EA24; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.67** |
| Sharpe, gross, unsmoothed | 0.48 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.66 / 0.48 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.63 / 0.42 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 19% / 18% / 35% |
| rank IC (1 session ahead), mean | 0.0007 |
| IC information ratio, annualised | 0.42 |
| IC t-stat (Newey-West, 10 lags) | 0.95 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 8% |
| event IC (scored names only), mean / t-stat | 0.0033 / 0.69 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.47 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.67 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.36 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.36 |
| Sharpe, net, traded one session later | 0.34 |
| Sharpe, net of the cost model ($100M) | -0.36 |
| annual return, net of 5 bps | 0.75% |
| daily turnover | 3.3% |
| cost-model cost a year | 1.91% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.83% / -0.46% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 53% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.67 | 0.61 |
| best-gross half-life | 60 | 0 |
| Sharpe, gross, unsmoothed | 0.48 | 0.61 |
| residual Sharpe after momentum and reversal | 0.66 | 0.63 |
| Sharpe, gross, returns clipped at ±30% | 0.63 | 0.57 |
| rank IC x 100 | 0.07 | 0.09 |
| IC t-stat | 0.95 | 1.39 |
| P&L t-stat, gross, unsmoothed | 1.47 | 1.98 |
| Sharpe, gross, best-net half-life | 0.67 | 0.58 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.36 | 0.32 |
| best-net half-life | 60 | 60 |
| style R² | 0.08 | 0.18 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.67 | **0.66** | 0.10 | -0.04 | 0.06 |
| unsmoothed (h0) | 0.48 | 0.48 | 0.02 | 0.00 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.09 | -0.07 | 0.05 | -0.02 | -0.05 | 0.19 | 0.07 | 0.09 | 0.07 | -0.12 | -0.14 | 0.02 | -0.12 | 0.06 | 0.08 | 0.36 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.00 | 0.48 | 0.04% | 4.05% | 32.1% |
| 2 | 0.05 | 0.37 | 0.38% | 2.38% | 18.9% |
| 5 | -0.34 | 0.12 | -1.28% | 1.56% | 12.4% |
| 10 | -0.06 | 0.42 | -0.15% | 1.06% | 8.4% |
| 20 | 0.19 | 0.56 | 0.41% | 0.60% | 4.8% |
| 40 | 0.31 | 0.63 | 0.64% | 0.46% | 3.7% |
| 60 | 0.36 | 0.67 | 0.75% | 0.42% | 3.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.07 | 0.11 | 0.12 | 0.07 | -0.02 | 0.04 | 0.00 | -0.01 | 0.02 | 0.03 | 0.04 | 0.09 | 0.08 | 0.06 | 0.14 | 0.07 | 0.06 | 0.07 | 0.04 | -0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | 0.54 | 0.54 | 0.38 | 0.32 | 0.03 | 0.54 | 0.38 |
| 2014 | 0.12 | 0.64 | 0.24 | 0.77 | 0.29 | 0.64 | 0.24 |
| 2015 | -0.06 | 1.53 | 1.15 | -0.66 | -1.26 | 1.53 | 1.15 |
| 2016 | 0.05 | -0.74 | -1.08 | -0.64 | -1.15 | -0.74 | -1.08 |
| 2017 | 0.15 | 1.28 | 0.95 | 0.36 | -0.19 | 1.28 | 0.95 |
| 2018 | -0.04 | 0.93 | 0.56 | 0.98 | 0.40 | 0.93 | 0.56 |
| 2019 | -0.19 | -0.68 | -1.03 | -0.08 | -0.51 | -0.68 | -1.03 |
| 2020 | 0.44 | 1.02 | 0.72 | 2.14 | 1.64 | 1.02 | 0.72 |
| 2021 | -0.08 | 1.87 | 1.56 | 1.60 | 0.92 | 1.87 | 1.56 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.67

- Top 1% of name-days: 19% of the gross P&L (18% of the absolute contributions); top 10 names: 35%.
- Returns clipped at ±30%: gross Sharpe 0.63 (return a year 1.24% against 1.37%).
- Against the market: long side 1.83% a year (Sharpe 0.90), short side -0.46% (Sharpe -0.23; positive = its names lagged the market); long share 133%. Raw: long 7.56%, short -6.19%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 132% | 1.81% | 0.97 | 0.53 |
| mid | -28% | -0.39% | -0.32 | 0.28 |
| high | -4% | -0.05% | -0.34 | 0.01 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| LPSN@2004-01-02 | LPSN | -0.114% | -8.3% | 2056 |
| OSUR@2004-01-02 | OSUR | 0.110% | 8.0% | 1176 |
| PTCT@2013-06-20 | PTCT | 0.099% | 7.2% | 1476 |
| FLDM@2011-02-10 | FLDM | -0.085% | -6.2% | 761 |
| MED@2004-01-02 | MED | 0.082% | 6.0% | 2057 |
| ITCI@2014-01-31 | ITCI | 0.081% | 5.9% | 971 |
| AGS@2018-01-26 | AGS | 0.080% | 5.8% | 234 |
| LJPC@2004-01-02 | LJPC | 0.079% | 5.7% | 450 |
| AF@2004-01-02 |  | 0.078% | 5.6% | 1021 |
| HNI@2004-01-02 | HNI | 0.077% | 5.6% | 2069 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00367 | 193.5% | 0.7109% | 5.2% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00304 | 230.9% | 0.7015% | 5.1% |  |
| 2013-10-23 | USNA@2004-01-02 | USNA | 0.03767 | -13.7% | -0.5168% | -3.8% |  |
| 2020-03-18 | ACMR@2017-11-03 | ACMR | 0.01820 | -28.2% | -0.5131% | -3.7% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00463 | 108.0% | -0.5004% | -3.7% |  |
| 2013-10-17 | HNI@2004-01-02 | HNI | 0.06589 | 7.4% | 0.4890% | 3.6% |  |
| 2013-10-17 | AF@2004-01-02 | AF | 0.15891 | 2.9% | 0.4592% | 3.4% |  |
| 2017-05-04 | OSUR@2004-01-02 | OSUR | 0.02407 | 18.4% | 0.4429% | 3.2% |  |
| 2018-08-07 | TCMD@2016-07-28 | TCMD | 0.02081 | 18.2% | 0.3788% | 2.8% |  |
| 2013-10-25 | AMHC@2004-01-02 | HWAY | -0.01207 | -31.0% | 0.3744% | 2.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.48

- Top 1% of name-days: 104% of the gross P&L (26% of the absolute contributions); top 10 names: 52%.
- Returns clipped at ±30%: gross Sharpe 0.42 (return a year 3.51% against 4.18%).
- Against the market: long side 0.77% a year (Sharpe 0.11), short side 3.42% (Sharpe 0.51; positive = its names lagged the market); long share 18%. Raw: long 3.99%, short 0.19%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 76% | 3.17% | 0.43 | 0.27 |
| mid | 24% | 1.01% | 0.22 | 0.13 |
| high | 0% | 0.00% | n/a | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| LE@2014-04-07 | LE | 0.833% | 19.9% | 28 |
| FRAN@2011-07-22 | FRAN | 0.793% | 19.0% | 12 |
| ZAGG@2009-11-10 | ZAGG | -0.739% | -17.7% | 61 |
| IRF@2004-01-02 | IRF | 0.508% | 12.1% | 18 |
| KRNT@2015-04-02 | KRNT | -0.448% | -10.7% | 48 |
| VREX@2017-01-30 | VREX | 0.430% | 10.3% | 44 |
| BGG@2004-01-02 | BGG | 0.416% | 9.9% | 101 |
| SCSC@2004-01-02 | SCSC | 0.413% | 9.9% | 134 |
| ASPS@2009-08-10 | ASPS | -0.396% | -9.5% | 115 |
| TRMR@2013-06-27 | TLRA | 0.347% | 8.3% | 14 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-12 | ZAGG@2009-11-10 | ZAGG | 0.13880 | -54.4% | -7.5518% | -18.1% |  |
| 2014-08-20 | IRF@2004-01-02 | IRF | 0.11085 | 47.2% | 5.2339% | 12.5% |  |
| 2014-12-05 | FRAN@2011-07-22 | FRAN | 0.12498 | 30.5% | 3.8165% | 9.1% |  |
| 2019-12-05 | DLTH@2015-11-20 | DLTH | -0.15509 | 24.6% | -3.8126% | -9.1% |  |
| 2020-03-12 | OSTK@2004-01-02 | OSTK | -0.13880 | -24.9% | 3.4546% | 8.3% |  |
| 2017-12-06 | AVAV@2007-01-23 | AVAV | 0.12299 | 25.9% | 3.1907% | 7.6% |  |
| 2016-08-18 | BGG@2004-01-02 | BGG | -0.22720 | -13.4% | 3.0431% | 7.3% |  |
| 2020-03-13 | AAVL@2014-07-31 | ADVM | 0.10051 | 29.4% | 2.9599% | 7.1% |  |
| 2015-03-04 | BV@2012-02-24 | BV | 0.08992 | -29.4% | -2.6442% | -6.3% |  |
| 2020-05-13 | VREX@2017-01-30 | VREX | -0.08034 | -32.6% | 2.6198% | 6.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.09 | 0.06 | nan |

## Trials

Trials in this window, every evaluation counted: **61,952**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
