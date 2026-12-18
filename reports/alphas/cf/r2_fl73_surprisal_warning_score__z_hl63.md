# r2_fl73_surprisal_warning_score__z_hl63

FL73 surprisal warning score: minus the sum over the firm's warning events (8-K items 4.02, 4.01, 2.04, 2.06, 3.01, 5.04, 5.05; NT 10-K/10-Q; 10-Q/A; late 8-Ks; 5.02 bursts; known by 15:30, member on the known day, same kind within 5 sessions counted once) of w_k x 0.5^((t - t0)/h), w_k = -ln(share of member firm-years with an event of kind k over the prior four years), kernel cut at 1,003 sessions (952 for bursts); others 0; half-life 63 sessions; z transform (the weights size the bets).

Family FL, catalogue idea FL73; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **1.68** |
| Sharpe, gross, unsmoothed | 1.57 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 1.68 / 1.54 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 1.66 / 1.61 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 19% / 14% / 43% |
| rank IC (1 session ahead), mean | -0.0028 |
| IC information ratio, annualised | -0.91 |
| IC t-stat (Newey-West, 10 lags) | -1.42 |
| years with positive IC | 0% |
| share of names scored exactly 0 (sparse above 50%) | 29% |
| event IC (scored names only), mean / t-stat | 0.0011 / 0.78 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.29 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 1.68 |
| Sharpe, net of 5 bps/side, best-net half-life | 1.26 |
| Sharpe, net of 5 bps/side, best-gross half-life | 1.26 |
| Sharpe, net, traded one session later | 1.26 |
| Sharpe, net of the cost model ($100M) | 0.82 |
| annual return, net of 5 bps | 1.74% |
| daily turnover | 2.6% |
| cost-model cost a year | 0.93% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.07% / 2.18% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.77.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.68 | 1.50 |
| best-gross half-life | 60 | 0 |
| Sharpe, gross, unsmoothed | 1.57 | 1.50 |
| residual Sharpe after momentum and reversal | 1.68 | 1.83 |
| Sharpe, gross, returns clipped at ±30% | 1.66 | 1.55 |
| rank IC x 100 | -0.28 | 0.20 |
| IC t-stat | -1.42 | 1.47 |
| P&L t-stat, gross, unsmoothed | 2.29 | 2.29 |
| Sharpe, gross, best-net half-life | 1.68 | 1.46 |
| Sharpe, net of 5 bps/side, best-net half-life | 1.26 | 1.18 |
| best-net half-life | 60 | 60 |
| style R² | 0.12 | 0.57 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 1.68 | **1.68** | 0.06 | -0.01 | 0.05 |
| unsmoothed (h0) | 1.57 | 1.54 | 0.06 | 0.02 | 0.05 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.07 | -0.06 | 0.04 | -0.05 | -0.15 | 0.19 | 0.05 | -0.01 | 0.11 | -0.06 | -0.12 | 0.12 | -0.09 | 0.06 | 0.12 | 1.25 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 1.04 | 1.57 | 1.54% | 0.53% | 4.2% |
| 2 | 0.92 | 1.39 | 1.36% | 0.44% | 3.5% |
| 5 | 0.86 | 1.31 | 1.26% | 0.41% | 3.2% |
| 10 | 0.80 | 1.24 | 1.16% | 0.38% | 3.0% |
| 20 | 0.87 | 1.31 | 1.23% | 0.36% | 2.8% |
| 40 | 1.11 | 1.54 | 1.54% | 0.34% | 2.7% |
| 60 | 1.26 | 1.68 | 1.74% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.28 | -0.25 | -0.25 | -0.26 | -0.22 | -0.22 | -0.21 | -0.16 | -0.16 | -0.14 | -0.13 | -0.13 | -0.14 | -0.13 | -0.12 | -0.13 | -0.09 | -0.09 | -0.13 | -0.15 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -0.48 | 0.55 | 0.12 | 0.30 | -0.23 | 0.55 | 0.12 |
| 2023 | -0.08 | 2.88 | 2.48 | 2.91 | 2.39 | 2.88 | 2.48 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 1.68

- Top 1% of name-days: 19% of the gross P&L (14% of the absolute contributions); top 10 names: 43%.
- Returns clipped at ±30%: gross Sharpe 1.66 (return a year 2.20% against 2.32%).
- Against the market: long side 0.07% a year (Sharpe 0.08), short side 2.18% (Sharpe 1.60; positive = its names lagged the market); long share 3%. Raw: long 1.00%, short 1.32%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 84% | 1.94% | 2.07 | 0.35 |
| mid | 9% | 0.22% | 0.24 | 0.33 |
| high | 7% | 0.16% | 0.18 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CUTR@2004-03-31 | CUTR | 0.248% | 10.7% | 461 |
| VRX@2004-01-02 | BHC | 0.175% | 7.5% | 478 |
| SPWRA@2008-09-30 | SPWR | 0.160% | 6.9% | 461 |
| MOTV@2021-02-01 | FRGE | 0.138% | 6.0% | 64 |
| NVAX@2004-01-02 | NVAX | 0.134% | 5.8% | 501 |
| EGRX@2014-02-12 | EGRX | 0.131% | 5.7% | 501 |
| BLNK@2018-02-14 | BLNK | 0.131% | 5.7% | 419 |
| CELH@2017-05-24 | CELH | -0.121% | -5.2% | 501 |
| CCC@2018-11-02 | CLVT | 0.114% | 4.9% | 501 |
| ARRY@2020-10-15 | ARRY | -0.114% | -4.9% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-01-10 | SHC@2020-11-20 | SHC | -0.00149 | 99.7% | -0.1487% | -3.2% |  |
| 2023-07-21 | DWAC@2021-09-30 | DWAC | -0.00294 | 50.3% | -0.1478% | -3.2% |  |
| 2022-12-19 | SNTA@2007-02-06 | MDGL | 0.00055 | 268.1% | 0.1462% | 3.2% |  |
| 2022-10-17 | NGM@2019-04-04 | NGM | -0.00195 | -70.5% | 0.1376% | 3.0% |  |
| 2023-01-09 | DCT@2020-08-14 | DCT | -0.00269 | 46.5% | -0.1249% | -2.7% |  |
| 2022-05-10 | BHVN@2017-05-04 | BHVN | -0.00179 | 68.4% | -0.1228% | -2.7% |  |
| 2022-11-10 | MNDL@2013-06-12 | APPS | -0.00199 | 60.9% | -0.1211% | -2.6% |  |
| 2022-07-28 | VRX@2004-01-02 | BHC | -0.00291 | -41.2% | 0.1199% | 2.6% |  |
| 2023-03-13 | PRVB@2018-07-24 | PRVB | 0.00046 | 259.7% | 0.1184% | 2.6% |  |
| 2022-08-12 | OLO@2021-03-17 | OLO | -0.00274 | -36.4% | 0.0997% | 2.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.57

- Top 1% of name-days: -12% of the gross P&L (15% of the absolute contributions); top 10 names: 45%.
- Returns clipped at ±30%: gross Sharpe 1.61 (return a year 2.27% against 2.32%).
- Against the market: long side -0.48% a year (Sharpe -0.53), short side 2.60% (Sharpe 1.68; positive = its names lagged the market); long share -23%. Raw: long 0.45%, short 1.87%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 90% | 2.09% | 2.18 | 0.35 |
| mid | 14% | 0.32% | 0.36 | 0.33 |
| high | -4% | -0.10% | -0.12 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CUTR@2004-03-31 | CUTR | 0.279% | 12.0% | 461 |
| SI@2019-11-07 | SI | 0.178% | 7.7% | 314 |
| EGRX@2014-02-12 | EGRX | 0.166% | 7.2% | 501 |
| MOTV@2021-02-01 | FRGE | 0.161% | 6.9% | 64 |
| VRX@2004-01-02 | BHC | 0.146% | 6.3% | 478 |
| MCAC@2020-08-31 | PLBY | 0.123% | 5.3% | 168 |
| SGFY@2021-02-11 |  | -0.123% | -5.3% | 231 |
| BLNK@2018-02-14 | BLNK | 0.122% | 5.3% | 419 |
| ARRY@2020-10-15 | ARRY | -0.120% | -5.2% | 501 |
| ARQT@2020-01-31 | ARQT | 0.117% | 5.0% | 251 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-08-04 | CCXI@2012-02-08 | CCXI | -0.00245 | 109.2% | -0.2678% | -5.8% |  |
| 2023-11-15 | EBIX@2004-01-02 | EBIX | -0.00291 | 57.7% | -0.1678% | -3.6% |  |
| 2023-03-02 | SI@2019-11-07 | SI | -0.00239 | -57.7% | 0.1381% | 3.0% |  |
| 2023-03-24 | SI@2019-11-07 | SI | -0.00258 | 52.2% | -0.1349% | -2.9% |  |
| 2023-03-16 | LPSN@2004-01-02 | LPSN | -0.00234 | -57.7% | 0.1349% | 2.9% |  |
| 2023-07-21 | DWAC@2021-09-30 | DWAC | -0.00259 | 50.3% | -0.1300% | -2.8% |  |
| 2022-12-19 | SNTA@2007-02-06 | MDGL | 0.00048 | 268.1% | 0.1290% | 2.8% |  |
| 2023-01-10 | SHC@2020-11-20 | SHC | -0.00123 | 99.7% | -0.1225% | -2.7% |  |
| 2022-11-10 | MNDL@2013-06-12 | APPS | -0.00201 | 60.9% | -0.1221% | -2.7% |  |
| 2022-07-21 | ONEM@2020-01-31 | ONEM | -0.00156 | 69.4% | -0.1082% | -2.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.16 | -0.28 | -0.55 |

## Trials

Trials in this window, every evaluation counted: **4,614**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
