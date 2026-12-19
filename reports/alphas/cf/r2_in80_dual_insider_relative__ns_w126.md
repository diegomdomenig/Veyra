# r2_in80_dual_insider_relative__ns_w126

IN80: one person, several companies: which one do they favour? Officers and directors (people, same reporting-owner CIK) on the roster of 2 or more universe companies at t; a(o, i) = (discretionary purchases - discretionary sales by the owner at i with K in the last W sessions) / max(STAKEV(o, i), $50,000), clipped to +-1, 0 where the owner did not trade there; rel(o, i) = a(o, i) - the mean of a(o, j) over the owner's other companies, for owners with a trade at one of them in the window, W = 126; the not-traded leg: on companies where the owner did not trade, rel = -(the mean a of their other companies); score = its sum over owners.

Family IN, catalogue idea IN80; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.38** |
| Sharpe, gross, unsmoothed | 0.38 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.43 / 0.43 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.46 / 0.46 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 180% / 16% / -16% |
| rank IC (1 session ahead), mean | 0.0023 |
| IC information ratio, annualised | 0.68 |
| IC t-stat (Newey-West, 10 lags) | 1.02 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 77% |
| event IC (scored names only), mean / t-stat | -0.0015 / -0.80 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.60 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.38 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.10 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.25 |
| Sharpe, net, traded one session later | -0.09 |
| Sharpe, net of the cost model ($100M) | -0.46 |
| annual return, net of 5 bps | -0.12% |
| daily turnover | 2.7% |
| cost-model cost a year | 0.79% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.40% / 0.04% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.81.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.38 | 0.62 |
| best-gross half-life | 0 | 2 |
| Sharpe, gross, unsmoothed | 0.38 | 0.59 |
| residual Sharpe after momentum and reversal | 0.43 | 0.88 |
| Sharpe, gross, returns clipped at ±30% | 0.46 | 0.70 |
| rank IC x 100 | 0.23 | 0.22 |
| IC t-stat | 1.02 | 1.13 |
| P&L t-stat, gross, unsmoothed | 0.60 | 0.99 |
| Sharpe, gross, best-net half-life | 0.38 | 0.61 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.10 | 0.18 |
| best-net half-life | 40 | 5 |
| style R² | 0.11 | 0.23 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.38 | **0.43** | -0.05 | 0.01 | 0.03 |
| unsmoothed (h0) | 0.38 | 0.43 | -0.05 | 0.01 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.10 | 0.16 | 0.15 | 0.18 | -0.03 | 0.09 | -0.12 | -0.03 | 0.05 | -0.05 | -0.11 | -0.16 | -0.01 | -0.19 | 0.09 | 0.11 | -0.09 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.25 | 0.38 | -0.33% | 0.60% | 4.8% |
| 2 | -0.17 | 0.38 | -0.23% | 0.48% | 3.8% |
| 5 | -0.14 | 0.38 | -0.18% | 0.44% | 3.5% |
| 10 | -0.11 | 0.38 | -0.15% | 0.40% | 3.2% |
| 20 | -0.13 | 0.35 | -0.17% | 0.37% | 2.9% |
| 40 | -0.10 | 0.38 | -0.12% | 0.34% | 2.7% |
| 60 | -0.11 | 0.36 | -0.13% | 0.32% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.23 | 0.19 | 0.24 | 0.21 | 0.19 | 0.19 | 0.22 | 0.16 | 0.13 | 0.09 | 0.11 | 0.12 | 0.11 | 0.15 | 0.19 | 0.16 | 0.18 | 0.18 | 0.19 | 0.22 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.63 | 0.24 | -0.39 | 0.24 | -0.39 | 0.50 | -0.01 |
| 2023 | -0.18 | 0.56 | -0.09 | 0.56 | -0.09 | 0.26 | -0.18 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.38

- Top 1% of name-days: 180% of the gross P&L (16% of the absolute contributions); top 10 names: -16%.
- Returns clipped at ±30%: gross Sharpe 0.46 (return a year 0.61% against 0.52%).
- Against the market: long side -0.03% a year (Sharpe -0.03), short side 0.53% (Sharpe 0.54; positive = its names lagged the market); long share -6%. Raw: long 0.90%, short -0.38%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -57% | -0.30% | -0.34 | 0.26 |
| mid | 129% | 0.67% | 0.79 | 0.31 |
| high | 28% | 0.15% | 0.17 | 0.44 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| QTRX@2017-12-07 | QTRX | -0.157% | -30.4% | 501 |
| EVA@2015-04-29 | EVA | 0.153% | 29.6% | 378 |
| GTLB@2021-10-14 | GTLB | -0.147% | -28.5% | 312 |
| SCSS@2004-01-02 | SNBR | -0.135% | -26.0% | 501 |
| INGN@2014-02-14 | INGN | -0.134% | -25.9% | 461 |
| IMGN@2004-01-02 | IMGN | 0.119% | 23.1% | 210 |
| FGEN@2014-11-14 | FGEN | -0.112% | -21.8% | 376 |
| PEGA@2004-01-02 | PEGA | 0.111% | 21.4% | 501 |
| BIGC@2020-08-05 | BIGC | 0.111% | 21.4% | 501 |
| TWP@2004-01-02 | TREX | 0.108% | 20.9% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-05-03 | IMGN@2004-01-02 | IMGN | 0.00152 | 135.8% | 0.2063% | 20.1% |  |
| 2023-06-26 | FGEN@2014-11-14 | FGEN | 0.00195 | -83.1% | -0.1624% | -15.8% | yes |
| 2022-02-23 | KOD@2018-10-04 | KOD | -0.00180 | -80.4% | 0.1448% | 14.1% | yes |
| 2022-08-08 | KRTX@2019-06-28 | KRTX | -0.00197 | 71.8% | -0.1417% | -13.8% |  |
| 2023-12-08 | MBI@2004-01-02 | MBI | 0.00159 | 81.8% | 0.1300% | 12.6% |  |
| 2022-10-31 | YMAB@2018-09-21 | YMAB | 0.00172 | -59.6% | -0.1023% | -9.9% |  |
| 2022-10-17 | RICE@2020-12-14 | LFG | 0.00185 | 54.1% | 0.1004% | 9.8% |  |
| 2022-11-02 | ROG@2004-01-02 | ROG | 0.00208 | -44.3% | -0.0920% | -8.9% |  |
| 2023-03-27 | FCNCA@2004-01-02 | FCNCA | -0.00169 | 53.7% | -0.0908% | -8.8% |  |
| 2023-01-09 | DCT@2020-08-14 | DCT | 0.00193 | 46.5% | 0.0897% | 8.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.38 | 0.53 | 0.07 |

## Trials

Trials in this window, every evaluation counted: **6,910**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
