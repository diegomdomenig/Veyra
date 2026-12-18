# r2_al1_fda_decision_reaction_drift__ap_r2_d40

AL1: FDA material approvals and complete response letters, signed by the two-day industry-adjusted reaction RZ (ar[k-1] + ar[k] over sqrt 2 sigma63), from the session after; E_drug (approval or trial sponsor in the trailing 1,008 sessions) scores 0 without a live event; approvals only, x = clip(RZ, +-4) where |RZ| >= 2 (beyond noise), decayed over 40.

Family AL, catalogue idea AL1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.23** |
| Sharpe, gross, unsmoothed | 0.04 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.24 / 0.01 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.29 / 0.07 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 94% / 35% / 55% |
| rank IC (1 session ahead), mean | -0.0020 |
| IC information ratio, annualised | -0.22 |
| IC t-stat (Newey-West, 10 lags) | -0.30 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | n/a / n/a |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.11 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.23 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.17 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.17 |
| Sharpe, net, traded one session later | 0.22 |
| Sharpe, net of the cost model ($100M) | -0.06 |
| annual return, net of 5 bps | 1.01% |
| daily turnover | 2.0% |
| cost-model cost a year | 1.61% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.10% / 1.48% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 1% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.73.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.23 | 0.22 |
| best-gross half-life | 40 | 60 |
| Sharpe, gross, unsmoothed | 0.04 | 0.05 |
| residual Sharpe after momentum and reversal | 0.24 | 0.18 |
| Sharpe, gross, returns clipped at ±30% | 0.29 | 0.25 |
| rank IC x 100 | -0.20 | 0.54 |
| IC t-stat | -0.30 | 0.63 |
| P&L t-stat, gross, unsmoothed | 0.11 | 0.16 |
| Sharpe, gross, best-net half-life | 0.23 | 0.22 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.17 | 0.18 |
| best-net half-life | 40 | 60 |
| style R² | 0.02 | 0.01 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.23 | **0.24** | 0.03 | -0.05 | 0.00 |
| unsmoothed (h0) | 0.04 | 0.01 | 0.07 | -0.01 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.04 | -0.08 | 0.03 | 0.01 | -0.06 | 0.02 | 0.02 | -0.01 | 0.05 | 0.02 | 0.04 | 0.03 | 0.04 | -0.06 | 0.02 | 0.16 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.04 | 0.04 | -0.17% | 0.29% | 2.3% |
| 2 | -0.24 | -0.17 | -1.08% | 0.26% | 2.1% |
| 5 | -0.08 | -0.01 | -0.38% | 0.26% | 2.1% |
| 10 | -0.10 | -0.04 | -0.54% | 0.25% | 2.0% |
| 20 | 0.09 | 0.15 | 0.51% | 0.24% | 1.9% |
| 40 | 0.17 | 0.23 | 1.01% | 0.25% | 2.0% |
| 60 | 0.16 | 0.21 | 1.06% | 0.27% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.20 | -0.45 | -0.35 | -0.47 | -0.44 | -0.13 | -0.41 | -0.43 | -0.58 | -0.54 | -0.25 | 0.40 | 0.61 | 0.54 | 0.76 | 0.92 | 0.55 | 0.85 | 1.01 | 0.53 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | 0.55 | 0.50 | n/a | n/a | 0.55 | 0.50 |
| 2013 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2014 | -3.91 | 0.71 | 0.66 | 0.74 | 0.63 | 0.71 | 0.66 |
| 2015 | nan | 1.27 | 1.24 | n/a | n/a | 1.27 | 1.24 |
| 2016 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2017 | 1.55 | -0.92 | -1.04 | -1.01 | -1.14 | -0.92 | -1.04 |
| 2018 | -2.48 | -0.38 | -0.47 | 0.72 | 0.62 | -0.38 | -0.47 |
| 2019 | 1.64 | 0.36 | 0.28 | -0.09 | -0.21 | 0.36 | 0.28 |
| 2020 | -1.05 | -0.12 | -0.23 | -0.33 | -0.45 | -0.12 | -0.23 |
| 2021 | 0.46 | 0.26 | 0.18 | 0.12 | 0.01 | 0.26 | 0.18 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.23

- Top 1% of name-days: 94% of the gross P&L (35% of the absolute contributions); top 10 names: 55%.
- Returns clipped at ±30%: gross Sharpe 0.29 (return a year 1.72% against 1.37%).
- Against the market: long side -0.10% a year (Sharpe -0.02), short side 1.48% (Sharpe 0.25; positive = its names lagged the market); long share -8%. Raw: long 4.30%, short -2.93%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -40% | -0.55% | -0.15 | 0.10 |
| mid | 21% | 0.28% | 0.06 | 0.11 |
| high | 120% | 1.64% | 0.46 | 0.22 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| INSM@2004-01-02 | INSM | -0.962% | -70.1% | 1062 |
| KPTI@2013-11-06 | KPTI | 0.906% | 66.0% | 844 |
| PCYC@2004-01-02 | PCYC | 0.517% | 37.7% | 135 |
| APLS@2017-11-09 | APLS | -0.373% | -27.2% | 580 |
| HRTX@2014-01-23 | HRTX | 0.344% | 25.1% | 942 |
| EOLS@2018-02-08 | EOLS | -0.327% | -23.8% | 266 |
| LLY@2004-01-02 | LLY | 0.324% | 23.6% | 1077 |
| ABBVw@2012-12-10 | ABBV | 0.322% | 23.4% | 1062 |
| AMGN@2004-01-02 | AMGN | 0.301% | 22.0% | 1077 |
| JNJ@2004-01-02 | JNJ | -0.296% | -21.6% | 1077 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-01-07 | INSM@2004-01-02 | INSM | -0.13747 | 43.2% | -5.9432% | -43.4% |  |
| 2021-09-10 | APLS@2017-11-09 | APLS | 0.11311 | -37.2% | -4.2064% | -30.7% |  |
| 2014-11-06 | KERX@2004-01-02 | KERX | -0.21988 | 11.9% | -2.6180% | -19.1% |  |
| 2019-05-16 | EOLS@2018-02-08 | EOLS | 0.13981 | -17.4% | -2.4358% | -17.8% |  |
| 2018-08-09 | LJPC@2004-01-02 | LJPC | 0.08974 | -25.4% | -2.2784% | -16.6% |  |
| 2018-08-01 | XENT@2014-07-24 | XENT | 0.11205 | -19.5% | -2.1822% | -15.9% |  |
| 2019-06-05 | EOLS@2018-02-08 | EOLS | 0.13455 | 16.2% | 2.1803% | 15.9% |  |
| 2020-03-16 | GBT@2015-08-12 | GBT | 0.09251 | -23.3% | -2.1524% | -15.7% |  |
| 2021-05-10 | INSM@2004-01-02 | INSM | 0.10536 | -20.2% | -2.1310% | -15.5% |  |
| 2019-06-25 | ABBVw@2012-12-10 | ABBV | -0.12160 | -16.3% | 1.9763% | 14.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.04

- Top 1% of name-days: 581% of the gross P&L (43% of the absolute contributions); top 10 names: 132%.
- Returns clipped at ±30%: gross Sharpe 0.07 (return a year 0.30% against 0.16%).
- Against the market: long side 0.42% a year (Sharpe 0.08), short side -0.26% (Sharpe -0.06; positive = its names lagged the market); long share 259%. Raw: long 3.08%, short -2.92%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -43% | -0.07% | -0.04 | 0.03 |
| mid | -486% | -0.76% | -0.27 | 0.03 |
| high | 629% | 0.98% | 0.35 | 0.08 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| EOLS@2018-02-08 | EOLS | -0.446% | -285.6% | 121 |
| APLS@2017-11-09 | APLS | 0.341% | 217.9% | 264 |
| BCRX@2004-01-02 | BCRX | -0.299% | -191.6% | 113 |
| AUPH@2014-09-02 | AUPH | -0.245% | -156.6% | 207 |
| VRTX@2004-01-02 | VRTX | 0.242% | 154.9% | 349 |
| JNJ@2004-01-02 | JNJ | -0.238% | -152.0% | 349 |
| LJPC@2004-01-02 | LJPC | 0.234% | 149.5% | 110 |
| ABBVw@2012-12-10 | ABBV | 0.218% | 139.6% | 349 |
| GBT@2015-08-12 | GBT | 0.204% | 130.3% | 325 |
| LLY@2004-01-02 | LLY | 0.197% | 126.1% | 349 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-13 | BIIB@2004-01-02 | BIIB | 0.20530 | 13.5% | 2.7739% | 177.7% |  |
| 2021-05-27 | APLS@2017-11-09 | APLS | 0.24061 | 10.1% | 2.4210% | 155.1% |  |
| 2020-04-17 | GILD@2004-01-02 | GILD | -0.19793 | 9.7% | -1.9266% | -123.4% |  |
| 2020-03-13 | PFE@2004-01-02 | PFE | 0.20567 | 9.0% | 1.8430% | 118.0% |  |
| 2020-03-12 | BIIB@2004-01-02 | BIIB | 0.20600 | -8.6% | -1.7761% | -113.8% |  |
| 2021-02-02 | BCRX@2004-01-02 | BCRX | 0.15788 | -11.1% | -1.7587% | -112.6% |  |
| 2019-03-25 | EOLS@2018-02-08 | EOLS | 0.14211 | -12.0% | -1.6987% | -108.8% |  |
| 2021-05-26 | APLS@2017-11-09 | APLS | 0.24106 | 7.0% | 1.6869% | 108.0% |  |
| 2020-03-17 | GILD@2004-01-02 | GILD | -0.20591 | 8.2% | -1.6796% | -107.6% |  |
| 2020-03-17 | BIIB@2004-01-02 | BIIB | 0.19451 | 8.4% | 1.6295% | 104.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.59 | -0.27 | 1.13 |

## Trials

Trials in this window, every evaluation counted: **17,810**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
