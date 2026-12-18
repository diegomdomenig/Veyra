# r2_ps31_ats_signed_move__1530_perp_k1_smallats

__1530_perp_k1 within names usually traded in small lots (PSC17).

Family PS, catalogue idea PS31; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.51** |
| Sharpe, gross, unsmoothed | -0.60 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.52 / -0.60 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.51 / -0.61 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 119% / 13% / -77% |
| rank IC (1 session ahead), mean | -0.0007 |
| IC information ratio, annualised | -0.47 |
| IC t-stat (Newey-West, 10 lags) | -0.67 |
| years with positive IC | 0% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0012 / -0.81 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.82 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -1.20 |
| Sharpe, net of 5 bps/side, best-net half-life | -2.20 |
| Sharpe, net of 5 bps/side, best-gross half-life | -4.24 |
| Sharpe, net, traded one session later | -2.12 |
| Sharpe, net of the cost model ($100M) | -4.65 |
| annual return, net of 5 bps | -4.96% |
| daily turnover | 15.8% |
| cost-model cost a year | 7.50% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -1.79% / -0.87% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.85.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.51 | 0.48 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | -0.60 | -0.56 |
| residual Sharpe after momentum and reversal | 0.52 | 0.26 |
| Sharpe, gross, returns clipped at ±30% | 0.51 | 0.46 |
| rank IC x 100 | -0.07 | -0.08 |
| IC t-stat | -0.67 | -0.73 |
| P&L t-stat, gross, unsmoothed | -0.82 | -0.81 |
| Sharpe, gross, best-net half-life | -1.20 | -0.76 |
| Sharpe, net of 5 bps/side, best-net half-life | -2.20 | -1.34 |
| best-net half-life | 60 | 60 |
| style R² | 0.38 | 0.76 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.51 | **0.52** | -0.06 | 0.14 | 0.10 |
| unsmoothed (h0) | -0.60 | -0.60 | -0.04 | 0.05 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.31 | 0.36 | 0.22 | 0.04 | 0.03 | 0.42 | -0.32 | -0.17 | 0.15 | -0.31 | 0.10 | -0.08 | -0.33 | -0.18 | 0.17 | 0.38 | -2.50 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -8.82 | -0.60 | -18.16% | 16.67% | 132.3% |
| 2 | -4.24 | 0.51 | -9.12% | 9.97% | 79.1% |
| 5 | -3.33 | 0.03 | -6.91% | 6.73% | 53.4% |
| 10 | -2.87 | -0.43 | -5.98% | 4.84% | 38.4% |
| 20 | -2.53 | -0.79 | -5.33% | 3.42% | 27.2% |
| 40 | -2.25 | -1.04 | -4.94% | 2.42% | 19.2% |
| 60 | -2.20 | -1.20 | -4.96% | 2.00% | 15.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.07 | 0.04 | 0.13 | -0.14 | -0.06 | 0.05 | -0.06 | 0.04 | 0.03 | -0.11 | -0.02 | 0.08 | -0.06 | -0.16 | -0.06 | -0.11 | 0.04 | -0.21 | 0.17 | -0.18 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -0.10 | -0.29 | -4.81 | -0.83 | -8.89 | -2.22 | -3.12 |
| 2023 | -0.03 | 1.41 | -3.61 | -0.36 | -8.74 | 0.11 | -1.04 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.51

- Top 1% of name-days: 119% of the gross P&L (13% of the absolute contributions); top 10 names: -77%.
- Returns clipped at ±30%: gross Sharpe 0.51 (return a year 1.03% against 1.10%).
- Against the market: long side 0.24% a year (Sharpe 0.09), short side 0.86% (Sharpe 0.37; positive = its names lagged the market); long share 22%. Raw: long 1.17%, short -0.07%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -24% | -0.27% | -0.16 | 0.56 |
| mid | 109% | 1.19% | 0.95 | 0.37 |
| high | 15% | 0.17% | 0.22 | 0.06 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CVAC@2020-08-14 | CVAC | -0.234% | -21.4% | 501 |
| VRX@2004-01-02 | BHC | -0.218% | -19.8% | 478 |
| HMST@2012-02-10 | HMST | -0.202% | -18.4% | 461 |
| SILK@2019-04-04 | SILK | -0.202% | -18.4% | 501 |
| RXDX@2021-03-12 |  | 0.198% | 18.1% | 152 |
| VTYX@2021-10-21 | VTYX | -0.194% | -17.7% | 195 |
| PTEN@2004-01-02 | PTEN | 0.181% | 16.5% | 487 |
| BBIO@2019-06-27 | BBIO | -0.171% | -15.5% | 501 |
| SWTX@2019-09-13 | SWTX | -0.160% | -14.5% | 465 |
| FGEN@2014-11-14 | FGEN | 0.154% | 14.0% | 376 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-12-07 | RXDX@2021-03-12 | RXDX | 0.00239 | 165.7% | 0.3955% | 18.1% |  |
| 2023-05-05 | FCBP@2004-01-02 | PACW | 0.00350 | 81.7% | 0.2858% | 13.1% |  |
| 2023-11-07 | VTYX@2021-10-21 | VTYX | 0.00337 | -80.6% | -0.2719% | -12.5% | yes |
| 2022-10-17 | NGM@2019-04-04 | NGM | 0.00290 | -70.5% | -0.2045% | -9.4% |  |
| 2023-06-26 | FGEN@2014-11-14 | FGEN | -0.00239 | -83.1% | 0.1985% | 9.1% | yes |
| 2023-03-13 | PRVB@2018-07-24 | PRVB | 0.00066 | 259.7% | 0.1705% | 7.8% |  |
| 2023-03-24 | SI@2019-11-07 | SI | 0.00317 | 52.2% | 0.1655% | 7.6% |  |
| 2023-08-28 | HE@2004-01-02 | HE | 0.00367 | 44.6% | 0.1637% | 7.5% |  |
| 2023-10-10 | AKRO@2019-06-20 | AKRO | 0.00250 | -62.6% | -0.1562% | -7.2% |  |
| 2022-02-23 | TEN@2004-01-02 | TEN | -0.00163 | 93.9% | -0.1529% | -7.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.60

- Top 1% of name-days: 6% of the gross P&L (10% of the absolute contributions); top 10 names: 7%.
- Returns clipped at ±30%: gross Sharpe -0.61 (return a year -1.19% against -1.23%).
- Against the market: long side -0.40% a year (Sharpe -0.15), short side -0.83% (Sharpe -0.33; positive = its names lagged the market); long share 33%. Raw: long 0.53%, short -1.76%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 98% | -1.21% | -0.75 | 0.57 |
| mid | -2% | 0.02% | 0.02 | 0.37 |
| high | 3% | -0.04% | -0.06 | 0.06 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ARCT@2017-11-16 | ARCT | -0.211% | 17.1% | 501 |
| PRVB@2018-07-24 |  | 0.187% | -15.1% | 44 |
| CVAC@2020-08-14 | CVAC | -0.184% | 14.9% | 501 |
| SILK@2019-04-04 | SILK | -0.169% | 13.7% | 501 |
| PRTA@2012-12-21 | PRTA | 0.164% | -13.3% | 501 |
| KCAC@2020-08-17 | QS | -0.164% | 13.3% | 487 |
| SWTX@2019-09-13 | SWTX | -0.158% | 12.8% | 465 |
| XMTR@2021-06-30 | XMTR | 0.154% | -12.5% | 341 |
| UPLD@2014-11-06 | UPLD | 0.145% | -11.8% | 314 |
| SPT@2019-12-13 | SPT | 0.144% | -11.6% | 441 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-01 | RETA@2016-05-26 | RETA | -0.00207 | 198.9% | -0.4117% | 16.8% |  |
| 2023-03-13 | PRVB@2018-07-24 | PRVB | 0.00136 | 259.7% | 0.3532% | -14.4% |  |
| 2023-05-05 | FCBP@2004-01-02 | PACW | 0.00225 | 81.7% | 0.1838% | -7.5% |  |
| 2022-12-07 | RXDX@2021-03-12 | RXDX | 0.00110 | 165.7% | 0.1827% | -7.4% |  |
| 2022-02-23 | KOD@2018-10-04 | KOD | 0.00217 | -80.4% | -0.1746% | 7.1% | yes |
| 2022-06-03 | TPTX@2019-04-17 | TPTX | -0.00140 | 118.4% | -0.1661% | 6.8% |  |
| 2022-10-17 | NGM@2019-04-04 | NGM | 0.00217 | -70.5% | -0.1530% | 6.2% |  |
| 2023-11-07 | VTYX@2021-10-21 | VTYX | 0.00181 | -80.6% | -0.1461% | 6.0% | yes |
| 2022-02-09 | ECOL@2004-01-02 | ECOL | 0.00215 | 67.7% | 0.1459% | -5.9% |  |
| 2023-07-17 | BBIO@2019-06-27 | BBIO | 0.00190 | 75.9% | 0.1441% | -5.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.17 | 0.12 | -0.25 |

## Trials

Trials in this window, every evaluation counted: **3,144**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
