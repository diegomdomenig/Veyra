# r2_in25_sell_abnormal_breadth__raw_w21

IN25: more, or fewer, sellers than this firm usually has at this time of year. NS = distinct officers and directors (people) with a discretionary sale owner-day of at least $10,000 (XS21's EV_SELL: code S, no 10b5-1 flag, not exercise- or withholding-linked, priced within 20% of the close) known in the last W sessions; b = SEAS(NS), the mean NS of the same windows ending 252, 504 and 756 sessions before that the issuer's Form 4 history covers (at least two); control for the doubt clause: the raw count, -NS, on the same names (those with a baseline); W = 21 sessions.

Family IN, catalogue idea IN25; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **1.17** |
| Sharpe, gross, unsmoothed | 0.70 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 1.36 / 0.84 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.86 / 0.61 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 63% / 13% / 1% |
| rank IC (1 session ahead), mean | -0.0024 |
| IC information ratio, annualised | -0.49 |
| IC t-stat (Newey-West, 10 lags) | -0.78 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 85% |
| event IC (scored names only), mean / t-stat | 0.0045 / 1.04 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.01 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 1.17 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.76 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.76 |
| Sharpe, net, traded one session later | 0.76 |
| Sharpe, net of the cost model ($100M) | 0.40 |
| annual return, net of 5 bps | 1.21% |
| daily turnover | 3.2% |
| cost-model cost a year | 0.98% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.74% / 1.17% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 89% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.17 | 1.11 |
| best-gross half-life | 60 | 10 |
| Sharpe, gross, unsmoothed | 0.70 | 0.76 |
| residual Sharpe after momentum and reversal | 1.36 | 1.49 |
| Sharpe, gross, returns clipped at ±30% | 0.86 | 0.88 |
| rank IC x 100 | -0.24 | -0.38 |
| IC t-stat | -0.78 | -1.49 |
| P&L t-stat, gross, unsmoothed | 1.01 | 1.19 |
| Sharpe, gross, best-net half-life | 1.17 | 1.00 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.76 | 0.67 |
| best-net half-life | 60 | 60 |
| style R² | 0.34 | 0.52 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 1.17 | **1.36** | -0.11 | -0.03 | 0.13 |
| unsmoothed (h0) | 0.70 | 0.84 | -0.11 | -0.01 | 0.11 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.00 | -0.08 | -0.14 | -0.12 | 0.02 | 0.05 | -0.30 | 0.03 | -0.24 | -0.07 | 0.29 | 0.34 | 0.08 | 0.28 | -0.26 | 0.34 | 0.53 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.42 | 0.70 | -0.69% | 1.60% | 12.7% |
| 2 | -0.02 | 0.82 | -0.04% | 1.16% | 9.2% |
| 5 | 0.25 | 0.97 | 0.41% | 0.92% | 7.3% |
| 10 | 0.47 | 1.09 | 0.72% | 0.72% | 5.7% |
| 20 | 0.59 | 1.12 | 0.90% | 0.56% | 4.5% |
| 40 | 0.68 | 1.13 | 1.07% | 0.45% | 3.6% |
| 60 | 0.76 | 1.17 | 1.21% | 0.41% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.24 | -0.29 | -0.27 | -0.27 | -0.40 | -0.39 | -0.42 | -0.45 | -0.48 | -0.31 | -0.38 | -0.39 | -0.42 | -0.45 | -0.34 | -0.21 | -0.19 | -0.14 | -0.08 | -0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -0.53 | 3.07 | 2.67 | 2.18 | 1.11 | 3.07 | 2.67 |
| 2023 | 0.07 | -1.03 | -1.47 | -0.93 | -2.12 | -1.03 | -1.47 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 1.17

- Top 1% of name-days: 63% of the gross P&L (13% of the absolute contributions); top 10 names: 1%.
- Returns clipped at ±30%: gross Sharpe 0.86 (return a year 1.33% against 1.87%).
- Against the market: long side 0.74% a year (Sharpe 1.14), short side 1.17% (Sharpe 0.84; positive = its names lagged the market); long share 39%. Raw: long 1.62%, short 0.25%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 46% | 0.87% | 0.93 | 0.31 |
| mid | 40% | 0.75% | 0.78 | 0.32 |
| high | 13% | 0.25% | 0.26 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| EGHT@2004-01-02 | EGHT | 0.195% | 10.4% | 145 |
| QTRX@2017-12-07 | QTRX | 0.162% | 8.6% | 501 |
| MYOV@2016-10-27 |  | -0.156% | -8.4% | 314 |
| LPG@2014-05-08 | LPG | -0.153% | -8.2% | 501 |
| HSAC@2019-06-21 | IMVT | -0.143% | -7.6% | 249 |
| REAL@2019-06-28 | REAL | 0.115% | 6.1% | 104 |
| TRHC@2016-09-29 | TRHC | 0.113% | 6.1% | 83 |
| ELF@2016-09-22 | ELF | -0.110% | -5.9% | 501 |
| STPK@2020-10-08 | STEM | 0.106% | 5.7% | 239 |
| MPWR@2004-11-19 | MPWR | -0.104% | -5.6% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-08-09 | QTRX@2017-12-07 | QTRX | -0.00434 | -54.8% | 0.2379% | 6.4% |  |
| 2023-09-26 | HSAC@2019-06-21 | IMVT | -0.00240 | 97.0% | -0.2333% | -6.3% |  |
| 2022-02-04 | SNAP@2017-03-02 | SNAP | -0.00375 | 58.8% | -0.2203% | -5.9% |  |
| 2022-05-24 | SNAP@2017-03-02 | SNAP | -0.00395 | -43.1% | 0.1703% | 4.6% |  |
| 2023-06-26 | FGEN@2014-11-14 | FGEN | -0.00203 | -83.1% | 0.1691% | 4.6% | yes |
| 2022-07-22 | SNAP@2017-03-02 | SNAP | -0.00389 | -39.1% | 0.1522% | 4.1% |  |
| 2022-12-19 | SNTA@2007-02-06 | MDGL | 0.00042 | 268.1% | 0.1127% | 3.0% |  |
| 2022-10-21 | SNAP@2017-03-02 | SNAP | -0.00399 | -28.1% | 0.1119% | 3.0% |  |
| 2022-03-14 | NKTR@2004-01-02 | NKTR | -0.00183 | -60.9% | 0.1115% | 3.0% |  |
| 2023-03-13 | PRVB@2018-07-24 | PRVB | 0.00042 | 259.7% | 0.1084% | 2.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.70

- Top 1% of name-days: -127% of the gross P&L (17% of the absolute contributions); top 10 names: 35%.
- Returns clipped at ±30%: gross Sharpe 0.61 (return a year 0.98% against 1.16%).
- Against the market: long side -0.44% a year (Sharpe -0.37), short side 1.62% (Sharpe 0.78; positive = its names lagged the market); long share -37%. Raw: long 0.46%, short 0.70%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -27% | -0.32% | -0.33 | 0.29 |
| mid | 52% | 0.61% | 0.61 | 0.31 |
| high | 75% | 0.87% | 0.87 | 0.40 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RUN@2015-08-05 | RUN | 0.208% | 17.9% | 501 |
| SMTC@2004-01-02 | SMTC | 0.186% | 15.9% | 501 |
| W@2014-10-02 | W | 0.183% | 15.7% | 501 |
| LPG@2014-05-08 | LPG | -0.181% | -15.6% | 501 |
| TRHC@2016-09-29 | TRHC | 0.163% | 14.0% | 83 |
| RARE@2014-01-31 | RARE | 0.162% | 13.9% | 501 |
| HSAC@2019-06-21 | IMVT | -0.162% | -13.9% | 249 |
| MPWR@2004-11-19 | MPWR | -0.152% | -13.1% | 501 |
| MYOV@2016-10-27 |  | -0.152% | -13.0% | 314 |
| LOVE@2018-06-27 | LOVE | 0.148% | 12.7% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-02-04 | SNAP@2017-03-02 | SNAP | -0.00474 | 58.8% | -0.2790% | -12.1% |  |
| 2022-07-22 | SNAP@2017-03-02 | SNAP | -0.00590 | -39.1% | 0.2307% | 10.0% |  |
| 2023-11-02 | SBGI@2004-01-02 | SBGI | -0.00633 | 34.3% | -0.2172% | -9.4% |  |
| 2023-09-26 | HSAC@2019-06-21 | IMVT | -0.00200 | 97.0% | -0.1936% | -8.4% |  |
| 2022-01-27 | TGTX@2013-05-30 | TGTX | -0.00474 | -40.5% | 0.1920% | 8.3% |  |
| 2022-10-21 | SNAP@2017-03-02 | SNAP | -0.00641 | -28.1% | 0.1801% | 7.8% |  |
| 2022-10-21 | SIVB@2004-01-02 | SIVB | -0.00680 | -23.9% | 0.1629% | 7.0% |  |
| 2023-10-26 | BPMC@2015-04-30 | BPMC | -0.00606 | 25.6% | -0.1551% | -6.7% |  |
| 2023-06-26 | FGEN@2014-11-14 | FGEN | -0.00185 | -83.1% | 0.1539% | 6.7% | yes |
| 2023-10-11 | SILK@2019-04-04 | SILK | -0.00306 | -49.0% | 0.1503% | 6.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.49 | -0.58 | 0.03 |

## Trials

Trials in this window, every evaluation counted: **4,082**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
