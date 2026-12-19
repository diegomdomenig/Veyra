# r2_in80_dual_insider_relative__ns_w126_mkt

IN80: one person, several companies: which one do they favour? Officers and directors (people, same reporting-owner CIK) on the roster of 2 or more universe companies at t; a(o, i) = (discretionary purchases - discretionary sales by the owner at i with K in the last W sessions) / max(STAKEV(o, i), $50,000), clipped to +-1, 0 where the owner did not trade there; rel(o, i) = a(o, i) - the mean of a(o, j) over the owner's other companies, for owners with a trade at one of them in the window, W = 126; the not-traded leg: on companies where the owner did not trade, rel = -(the mean a of their other companies); score = its sum over owners; market + style neutral.

Family IN, catalogue idea IN80; neutralisation: market+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **-0.24** |
| Sharpe, gross, unsmoothed | -0.25 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | -0.15 / -0.17 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | -0.16 / -0.21 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -346% / 17% / 82% |
| rank IC (1 session ahead), mean | -0.0010 |
| IC information ratio, annualised | -0.13 |
| IC t-stat (Newey-West, 10 lags) | -0.20 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 77% |
| event IC (scored names only), mean / t-stat | -0.0021 / -1.00 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.40 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | -0.24 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.64 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.64 |
| Sharpe, net, traded one session later | -0.64 |
| Sharpe, net of the cost model ($100M) | -0.95 |
| annual return, net of 5 bps | -1.03% |
| daily turnover | 3.1% |
| cost-model cost a year | 0.90% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.31% / -0.09% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **market+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: market. Correlation of their daily gross P&L: 0.89.

| metric | **market+style** (headline) | market |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.24 | 0.16 |
| best-gross half-life | 10 | 2 |
| Sharpe, gross, unsmoothed | -0.25 | 0.14 |
| residual Sharpe after momentum and reversal | -0.15 | 0.39 |
| Sharpe, gross, returns clipped at ±30% | -0.16 | 0.21 |
| rank IC x 100 | -0.10 | 0.02 |
| IC t-stat | -0.20 | 0.19 |
| P&L t-stat, gross, unsmoothed | -0.40 | 0.24 |
| Sharpe, gross, best-net half-life | -0.24 | 0.15 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.64 | -0.18 |
| best-net half-life | 10 | 5 |
| style R² | 0.18 | 0.32 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (market+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | -0.24 | **-0.15** | -0.05 | 0.04 | 0.06 |
| unsmoothed (h0) | -0.25 | -0.17 | -0.04 | 0.04 | 0.05 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.18 | 0.23 | 0.14 | 0.20 | -0.02 | 0.14 | -0.18 | -0.08 | 0.08 | -0.16 | -0.19 | -0.27 | -0.06 | -0.27 | 0.10 | 0.18 | -0.59 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.73 | -0.25 | -1.19% | 0.53% | 4.2% |
| 2 | -0.67 | -0.24 | -1.09% | 0.45% | 3.6% |
| 5 | -0.66 | -0.24 | -1.06% | 0.42% | 3.4% |
| 10 | -0.64 | -0.24 | -1.03% | 0.40% | 3.1% |
| 20 | -0.67 | -0.27 | -1.04% | 0.36% | 2.9% |
| 40 | -0.71 | -0.31 | -1.04% | 0.33% | 2.7% |
| 60 | -0.77 | -0.38 | -1.11% | 0.32% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.10 | -0.18 | -0.11 | -0.15 | -0.23 | -0.29 | -0.29 | -0.37 | -0.39 | -0.46 | -0.30 | -0.32 | -0.23 | -0.10 | -0.03 | -0.10 | -0.02 | 0.15 | 0.23 | 0.16 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.47 | -0.47 | -0.88 | -0.53 | -1.01 | -0.47 | -0.88 |
| 2023 | -0.67 | 0.01 | -0.38 | 0.07 | -0.41 | 0.01 | -0.38 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe -0.24

- Top 1% of name-days: -346% of the gross P&L (17% of the absolute contributions); top 10 names: 82%.
- Returns clipped at ±30%: gross Sharpe -0.16 (return a year -0.25% against -0.38%).
- Against the market: long side -0.31% a year (Sharpe -0.24), short side -0.09% (Sharpe -0.10; positive = its names lagged the market); long share 77%. Raw: long 0.61%, short -0.99%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 90% | -0.35% | -0.37 | 0.25 |
| mid | -37% | 0.14% | 0.16 | 0.31 |
| high | 46% | -0.18% | -0.18 | 0.44 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| QTRX@2017-12-07 | QTRX | -0.181% | 47.1% | 501 |
| SCSS@2004-01-02 | SNBR | -0.131% | 34.2% | 501 |
| INGN@2014-02-14 | INGN | -0.126% | 32.8% | 461 |
| PEGA@2004-01-02 | PEGA | 0.116% | -30.3% | 501 |
| IMGN@2004-01-02 | IMGN | 0.115% | -30.0% | 210 |
| TWP@2004-01-02 | TREX | 0.111% | -29.0% | 501 |
| VRM@2020-06-09 | VRM | -0.110% | 28.7% | 63 |
| NFLX@2004-01-02 | NFLX | -0.108% | 28.1% | 501 |
| DMYT@2020-04-23 | RSI | -0.108% | 28.1% | 125 |
| PTAC@2020-01-13 | PRCH | 0.107% | -27.8% | 83 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-05-03 | IMGN@2004-01-02 | IMGN | 0.00154 | 135.8% | 0.2088% | -27.4% |  |
| 2023-06-26 | FGEN@2014-11-14 | FGEN | 0.00204 | -83.1% | -0.1696% | 22.3% | yes |
| 2022-08-08 | KRTX@2019-06-28 | KRTX | -0.00212 | 71.8% | -0.1522% | 20.0% |  |
| 2023-12-08 | MBI@2004-01-02 | MBI | 0.00176 | 81.8% | 0.1439% | -18.9% |  |
| 2022-10-17 | RICE@2020-12-14 | LFG | 0.00233 | 54.1% | 0.1261% | -16.5% |  |
| 2022-10-31 | YMAB@2018-09-21 | YMAB | 0.00185 | -59.6% | -0.1104% | 14.5% |  |
| 2022-11-02 | ROG@2004-01-02 | ROG | 0.00223 | -44.3% | -0.0989% | 13.0% |  |
| 2023-01-09 | DCT@2020-08-14 | DCT | 0.00209 | 46.5% | 0.0972% | -12.8% |  |
| 2022-08-09 | QTRX@2017-12-07 | QTRX | 0.00174 | -54.8% | -0.0954% | 12.5% |  |
| 2022-03-01 | VRM@2020-06-09 | VRM | 0.00201 | -46.5% | -0.0934% | 12.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.25

- Top 1% of name-days: -325% of the gross P&L (17% of the absolute contributions); top 10 names: 24%.
- Returns clipped at ±30%: gross Sharpe -0.21 (return a year -0.33% against -0.41%).
- Against the market: long side -0.46% a year (Sharpe -0.35), short side 0.04% (Sharpe 0.03; positive = its names lagged the market); long share 108%. Raw: long 0.47%, short -0.88%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 120% | -0.49% | -0.51 | 0.25 |
| mid | -66% | 0.27% | 0.30 | 0.31 |
| high | 47% | -0.19% | -0.19 | 0.44 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| QTRX@2017-12-07 | QTRX | -0.158% | 38.6% | 501 |
| GTLB@2021-10-14 | GTLB | -0.150% | 36.5% | 312 |
| INGN@2014-02-14 | INGN | -0.142% | 34.6% | 461 |
| SCSS@2004-01-02 | SNBR | -0.137% | 33.4% | 501 |
| EVA@2015-04-29 | EVA | 0.132% | -32.2% | 378 |
| RDFN@2017-07-28 | RDFN | 0.124% | -30.1% | 420 |
| BIGC@2020-08-05 | BIGC | 0.119% | -29.0% | 501 |
| FGEN@2014-11-14 | FGEN | -0.116% | 28.2% | 376 |
| PEGA@2004-01-02 | PEGA | 0.116% | -28.2% | 501 |
| IMGN@2004-01-02 | IMGN | 0.114% | -27.8% | 210 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-05-03 | IMGN@2004-01-02 | IMGN | 0.00150 | 135.8% | 0.2031% | -24.9% |  |
| 2023-06-26 | FGEN@2014-11-14 | FGEN | 0.00203 | -83.1% | -0.1688% | 20.7% | yes |
| 2022-08-08 | KRTX@2019-06-28 | KRTX | -0.00206 | 71.8% | -0.1480% | 18.1% |  |
| 2022-02-23 | KOD@2018-10-04 | KOD | -0.00181 | -80.4% | 0.1459% | -17.9% | yes |
| 2023-12-08 | MBI@2004-01-02 | MBI | 0.00177 | 81.8% | 0.1447% | -17.7% |  |
| 2022-10-17 | RICE@2020-12-14 | LFG | 0.00233 | 54.1% | 0.1261% | -15.4% |  |
| 2022-10-31 | YMAB@2018-09-21 | YMAB | 0.00185 | -59.6% | -0.1100% | 13.5% |  |
| 2022-11-08 | RCM@2017-03-15 | RCM | 0.00207 | -49.8% | -0.1028% | 12.6% |  |
| 2023-03-27 | FCNCA@2004-01-02 | FCNCA | -0.00177 | 53.7% | -0.0949% | 11.6% |  |
| 2022-11-02 | ROG@2004-01-02 | ROG | 0.00214 | -44.3% | -0.0947% | 11.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.14 | 0.16 | -0.25 |

## Trials

Trials in this window, every evaluation counted: **6,896**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
