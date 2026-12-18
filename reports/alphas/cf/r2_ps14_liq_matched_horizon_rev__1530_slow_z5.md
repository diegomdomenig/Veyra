# r2_ps14_liq_matched_horizon_rev__1530_slow_z5

-Z_5 ending at 15:30 only in the slowest third.

Family PS, catalogue idea PS14; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **1.16** |
| Sharpe, gross, unsmoothed | -0.08 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 2.01 / -0.32 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 1.15 / -0.11 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 114% / 13% / -13% |
| rank IC (1 session ahead), mean | 0.0006 |
| IC information ratio, annualised | 0.25 |
| IC t-stat (Newey-West, 10 lags) | 0.35 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0023 / 0.59 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.11 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 1.16 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.74 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.74 |
| Sharpe, net, traded one session later | 0.74 |
| Sharpe, net of the cost model ($100M) | 0.49 |
| annual return, net of 5 bps | 2.07% |
| daily turnover | 7.5% |
| cost-model cost a year | 1.63% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.44% / 0.85% |
| beta to the equal-weighted market | 0.05 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.16 | 1.35 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.08 | -0.01 |
| residual Sharpe after momentum and reversal | 2.01 | 1.91 |
| Sharpe, gross, returns clipped at ±30% | 1.15 | 1.34 |
| rank IC x 100 | 0.06 | 0.15 |
| IC t-stat | 0.35 | 0.75 |
| P&L t-stat, gross, unsmoothed | -0.11 | -0.02 |
| Sharpe, gross, best-net half-life | 1.16 | 1.35 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.74 | 0.98 |
| best-net half-life | 60 | 60 |
| style R² | 0.59 | 0.63 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 1.16 | **2.01** | -0.38 | 0.21 | 0.60 |
| unsmoothed (h0) | -0.08 | -0.32 | 0.03 | 0.47 | 0.51 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.41 | 0.31 | -0.10 | -0.08 | 0.03 | 0.26 | -0.64 | -0.31 | -0.03 | -0.34 | 0.17 | 0.13 | 0.00 | 0.07 | -0.05 | 0.59 | 0.82 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.22 | -0.08 | -8.65% | 8.18% | 64.9% |
| 2 | -1.69 | -0.02 | -4.65% | 4.34% | 34.4% |
| 5 | -0.93 | 0.23 | -2.61% | 3.00% | 23.8% |
| 10 | -0.31 | 0.56 | -0.87% | 2.18% | 17.3% |
| 20 | 0.25 | 0.89 | 0.69% | 1.56% | 12.4% |
| 40 | 0.62 | 1.10 | 1.75% | 1.13% | 8.9% |
| 60 | 0.74 | 1.16 | 2.07% | 0.94% | 7.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.06 | -0.17 | -0.05 | -0.10 | 0.00 | 0.01 | 0.06 | -0.00 | -0.04 | 0.02 | 0.04 | -0.04 | -0.00 | 0.01 | 0.14 | -0.04 | -0.02 | 0.04 | 0.09 | 0.20 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.00 | 1.47 | 1.07 | -0.32 | -3.27 | 1.47 | 1.07 |
| 2023 | 0.12 | 0.81 | 0.37 | 0.20 | -3.16 | 0.81 | 0.37 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 1.16

- Top 1% of name-days: 114% of the gross P&L (13% of the absolute contributions); top 10 names: -13%.
- Returns clipped at ±30%: gross Sharpe 1.15 (return a year 3.24% against 3.26%).
- Against the market: long side 2.44% a year (Sharpe 0.65), short side 0.85% (Sharpe 0.18; positive = its names lagged the market); long share 74%. Raw: long 3.35%, short -0.09%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 39% | 1.27% | 0.84 | 0.36 |
| mid | 32% | 1.03% | 0.98 | 0.28 |
| high | 30% | 0.97% | 0.76 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| UBNT@2011-10-14 | UI | -0.125% | -3.8% | 501 |
| SMTC@2004-01-02 | SMTC | -0.114% | -3.5% | 501 |
| FARO@2004-01-02 | FARO | -0.111% | -3.4% | 501 |
| TBK@2014-11-07 | TFIN | 0.099% | 3.0% | 501 |
| AGII@2007-09-05 |  | -0.095% | -2.9% | 482 |
| MWD@2004-01-02 | MS | 0.085% | 2.6% | 501 |
| RMBS@2004-01-02 | RMBS | -0.083% | -2.5% | 501 |
| NEU@2004-06-21 | NEU | -0.079% | -2.4% | 501 |
| CNS@2004-08-13 | CNS | 0.077% | 2.3% | 501 |
| MTH@2004-01-02 | MTH | -0.074% | -2.3% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-05-09 | EDR@2021-04-29 | EDR | 0.01610 | -8.7% | -0.1404% | -2.2% |  |
| 2023-03-27 | FCNCA@2004-01-02 | FCNCA | 0.00260 | 53.7% | 0.1395% | 2.2% |  |
| 2023-10-27 | B@2004-01-02 | B | 0.00360 | -32.8% | -0.1182% | -1.8% |  |
| 2023-03-13 | VBTX@2014-10-09 | VBTX | 0.00484 | -22.1% | -0.1067% | -1.6% |  |
| 2022-05-05 | EDR@2021-04-29 | EDR | 0.01267 | -8.4% | -0.1062% | -1.6% |  |
| 2022-11-08 | RCM@2017-03-15 | RCM | 0.00181 | -49.8% | -0.0899% | -1.4% |  |
| 2022-08-09 | AGII@2007-09-05 | ARGO | 0.00499 | -17.7% | -0.0884% | -1.4% |  |
| 2022-05-13 | EDR@2021-04-29 | EDR | 0.01567 | 5.2% | 0.0820% | 1.3% |  |
| 2022-05-13 | FYBR@2021-05-04 | FYBR | 0.01338 | 6.0% | 0.0808% | 1.2% |  |
| 2022-05-25 | FYBR@2021-05-04 | FYBR | 0.01157 | 6.9% | 0.0798% | 1.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.08

- Top 1% of name-days: 669% of the gross P&L (9% of the absolute contributions); top 10 names: 420%.
- Returns clipped at ±30%: gross Sharpe -0.11 (return a year -0.30% against -0.22%).
- Against the market: long side 1.35% a year (Sharpe 0.30), short side -1.57% (Sharpe -0.31; positive = its names lagged the market); long share -623%. Raw: long 2.28%, short -2.50%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -33% | 0.07% | 0.05 | 0.37 |
| mid | -112% | 0.24% | 0.21 | 0.27 |
| high | 245% | -0.53% | -0.40 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SNV@2004-01-02 | SNV | -0.128% | 58.6% | 285 |
| PPC@2009-12-29 | PPC | -0.127% | 58.5% | 471 |
| B@2004-01-02 | B | -0.122% | 55.9% | 459 |
| LNTH@2015-06-25 | LNTH | -0.114% | 52.6% | 10 |
| BLK@2004-01-02 | BLK | -0.110% | 50.3% | 501 |
| CADE@2017-04-13 | CADE | 0.110% | -50.3% | 404 |
| LASR@2018-04-26 | LASR | -0.107% | 49.2% | 19 |
| INDB@2004-01-02 | INDB | -0.107% | 49.2% | 501 |
| BAC@2004-01-02 | BAC | -0.104% | 47.7% | 451 |
| PGTI@2006-06-28 | PGTI | -0.104% | 47.7% | 180 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-11-01 | ABMD@2004-01-02 | ABMD | 0.00430 | 49.9% | 0.2144% | -49.5% |  |
| 2022-02-24 | LNTH@2015-06-25 | LNTH | -0.00393 | 39.1% | -0.1538% | 35.5% |  |
| 2022-02-15 | TSEM@2004-01-02 | TSEM | 0.00351 | 42.1% | 0.1477% | -34.1% |  |
| 2023-11-09 | WOW@2017-05-25 | WOW | -0.00245 | -56.9% | 0.1392% | -32.1% |  |
| 2023-10-27 | B@2004-01-02 | B | 0.00408 | -32.8% | -0.1340% | 30.9% |  |
| 2022-11-02 | KAMNA@2004-01-02 | KAMN | 0.00391 | -32.8% | -0.1283% | 29.6% |  |
| 2023-10-23 | TGH@2007-10-10 | TGH | 0.00263 | 44.7% | 0.1177% | -27.2% |  |
| 2023-12-07 | CXM@2021-06-23 | CXM | -0.00322 | -33.5% | 0.1078% | -24.9% |  |
| 2023-08-15 | HE@2004-01-02 | HE | 0.00339 | -31.1% | -0.1053% | 24.3% |  |
| 2023-03-13 | BOH@2004-01-02 | BOH | 0.00550 | -18.3% | -0.1008% | 23.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.03 | 0.19 | 0.11 |

## Trials

Trials in this window, every evaluation counted: **694**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
