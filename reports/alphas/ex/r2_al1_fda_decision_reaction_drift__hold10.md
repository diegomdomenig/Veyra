# r2_al1_fda_decision_reaction_drift__hold10

AL1: FDA material approvals and complete response letters, signed by the two-day industry-adjusted reaction RZ (ar[k-1] + ar[k] over sqrt 2 sigma63), from the session after; E_drug (approval or trial sponsor in the trailing 1,008 sessions) scores 0 without a live event; x held 10 sessions (variant b).

Family AL, catalogue idea AL1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **-0.02** |
| Sharpe, gross, unsmoothed | -0.15 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | -0.02 / -0.13 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | -0.05 / -0.16 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 1185% / 29% / 808% |
| rank IC (1 session ahead), mean | -0.0156 |
| IC information ratio, annualised | -1.51 |
| IC t-stat (Newey-West, 10 lags) | -1.73 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | n/a / n/a |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.50 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | -0.02 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.12 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.12 |
| Sharpe, net, traded one session later | -0.08 |
| Sharpe, net of the cost model ($100M) | -0.40 |
| annual return, net of 5 bps | -0.79% |
| daily turnover | 3.6% |
| cost-model cost a year | 2.26% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.55% / -0.69% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 1% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.84.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.02 | 0.10 |
| best-gross half-life | 40 | 0 |
| Sharpe, gross, unsmoothed | -0.15 | 0.10 |
| residual Sharpe after momentum and reversal | -0.02 | 0.16 |
| Sharpe, gross, returns clipped at ±30% | -0.05 | 0.10 |
| rank IC x 100 | -1.56 | -0.54 |
| IC t-stat | -1.73 | -0.55 |
| P&L t-stat, gross, unsmoothed | -0.50 | 0.26 |
| Sharpe, gross, best-net half-life | -0.02 | 0.09 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.12 | 0.02 |
| best-net half-life | 40 | 40 |
| style R² | 0.01 | 0.02 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | -0.02 | **-0.02** | 0.05 | -0.04 | 0.00 |
| unsmoothed (h0) | -0.15 | -0.13 | -0.02 | -0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | 0.01 | -0.06 | 0.03 | 0.01 | -0.07 | 0.03 | 0.01 | 0.00 | 0.06 | 0.01 | 0.00 | 0.02 | 0.02 | 0.00 | 0.01 | -0.15 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.40 | -0.15 | -1.16% | 0.70% | 5.6% |
| 2 | -0.75 | -0.57 | -2.75% | 0.60% | 4.8% |
| 5 | -0.56 | -0.42 | -2.55% | 0.57% | 4.5% |
| 10 | -0.59 | -0.46 | -3.10% | 0.56% | 4.5% |
| 20 | -0.23 | -0.12 | -1.45% | 0.55% | 4.4% |
| 40 | -0.12 | -0.02 | -0.79% | 0.46% | 3.6% |
| 60 | -0.29 | -0.18 | -1.87% | 0.45% | 3.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -1.56 | -1.56 | -1.51 | -1.61 | -0.54 | 0.70 | 0.74 | 0.82 | 0.94 | 1.77 | 0.97 | 1.24 | 2.06 | 1.15 | 0.27 | 0.90 | 0.53 | 0.57 | 1.26 | -0.33 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 1.03 | 0.87 | 0.81 | 0.07 | -0.13 | 0.87 | 0.81 |
| 2013 | -2.30 | -0.56 | -0.68 | -0.61 | -0.85 | -0.56 | -0.68 |
| 2014 | -4.52 | -0.83 | -0.92 | 0.20 | -0.04 | -0.83 | -0.92 |
| 2015 | -3.11 | -0.53 | -0.62 | -0.69 | -1.21 | -0.53 | -0.62 |
| 2016 | 4.47 | 1.89 | 1.78 | 1.09 | 0.90 | 1.89 | 1.78 |
| 2017 | -1.09 | -1.19 | -1.31 | -0.26 | -0.59 | -1.19 | -1.31 |
| 2018 | -0.32 | -1.91 | -2.04 | -1.17 | -1.40 | -1.91 | -2.04 |
| 2019 | -4.52 | 0.50 | 0.39 | 1.98 | 1.61 | 0.50 | 0.39 |
| 2020 | -5.91 | 1.17 | 1.06 | 0.89 | 0.55 | 1.17 | 1.06 |
| 2021 | 0.70 | 0.15 | 0.05 | -1.28 | -1.58 | 0.15 | 0.05 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe -0.02

- Top 1% of name-days: 1185% of the gross P&L (29% of the absolute contributions); top 10 names: 808%.
- Returns clipped at ±30%: gross Sharpe -0.05 (return a year -0.30% against -0.14%).
- Against the market: long side 0.55% a year (Sharpe 0.07), short side -0.69% (Sharpe -0.10; positive = its names lagged the market); long share -397%. Raw: long 6.04%, short -6.18%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -77% | 0.10% | 0.03 | 0.16 |
| mid | -783% | 1.07% | 0.32 | 0.14 |
| high | 960% | -1.32% | -0.27 | 0.51 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SGEN@2004-01-02 | SGEN | 0.830% | -605.6% | 2025 |
| VNDA@2006-04-12 | VNDA | 0.774% | -564.2% | 1824 |
| ABBVw@2012-12-10 | ABBV | -0.665% | 485.1% | 1824 |
| BMRN@2004-01-02 | BMRN | -0.633% | 461.3% | 2025 |
| VRTX@2004-01-02 | VRTX | 0.563% | -410.9% | 2025 |
| BAX@2004-01-02 | BAX | -0.494% | 360.3% | 2025 |
| OCUL@2014-07-25 | OCUL | -0.379% | 276.1% | 192 |
| PGNX@2004-01-02 | PGNX | -0.378% | 275.7% | 660 |
| AVII@2004-01-02 | SRPT | -0.370% | 269.9% | 1913 |
| AMPH@2014-06-25 | AMPH | -0.357% | 260.2% | 1249 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-07-01 | BAX@2004-01-02 | BAX | 0.12638 | -44.4% | -5.6153% | 410.0% |  |
| 2012-05-07 | VRTX@2004-01-02 | VRTX | 0.08421 | 55.4% | 4.6620% | -340.4% |  |
| 2016-08-25 | VNDA@2006-04-12 | VNDA | 0.13917 | 20.6% | 2.8663% | -209.3% |  |
| 2017-03-14 | AMPH@2014-06-25 | AMPH | -0.16197 | -17.2% | 2.7910% | -203.8% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | 0.02299 | 92.5% | 2.1258% | -155.2% |  |
| 2019-12-13 | AVII@2004-01-02 | SRPT | -0.06294 | 31.4% | -1.9785% | 144.5% |  |
| 2017-08-03 | OCUL@2014-07-25 | OCUL | 0.12977 | -14.4% | -1.8643% | 136.1% |  |
| 2016-06-28 | ICPT@2012-10-11 | ICPT | 0.12714 | 14.3% | 1.8194% | -132.9% |  |
| 2021-01-26 | RYTM@2017-10-05 | RYTM | 0.12723 | -13.2% | -1.6751% | 122.3% |  |
| 2021-01-08 | AVII@2004-01-02 | SRPT | -0.03224 | -51.3% | 1.6538% | -120.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.15

- Top 1% of name-days: -78% of the gross P&L (37% of the absolute contributions); top 10 names: -128%.
- Returns clipped at ±30%: gross Sharpe -0.16 (return a year -0.46% against -0.42%).
- Against the market: long side -0.83% a year (Sharpe -0.26), short side 0.40% (Sharpe 0.14; positive = its names lagged the market); long share 195%. Raw: long 0.21%, short -0.63%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 105% | -0.44% | -0.25 | 0.02 |
| mid | 23% | -0.10% | -0.05 | 0.02 |
| high | -28% | 0.12% | 0.05 | 0.08 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ESPR@2013-06-26 | ESPR | 0.431% | -101.8% | 269 |
| PBYI@2012-10-19 | PBYI | 0.379% | -89.6% | 273 |
| KERX@2004-01-02 | KERX | 0.215% | -50.8% | 80 |
| AVII@2004-01-02 | SRPT | 0.201% | -47.4% | 304 |
| ICPT@2012-10-11 | ICPT | -0.199% | 47.0% | 295 |
| EXEL@2004-01-02 | EXEL | 0.191% | -45.0% | 268 |
| LJPC@2004-01-02 | LJPC | -0.178% | 42.1% | 129 |
| BMY@2004-01-02 | BMY | -0.170% | 40.2% | 311 |
| PFE@2004-01-02 | PFE | -0.164% | 38.7% | 311 |
| APLS@2017-11-09 | APLS | -0.162% | 38.3% | 128 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-11-07 | JAZZ@2007-06-01 | JAZZ | 0.16586 | -14.6% | -2.4211% | 57.2% |  |
| 2021-10-12 | CCXI@2012-02-08 | CCXI | 0.19683 | -11.1% | -2.1870% | 51.7% |  |
| 2020-03-12 | PBYI@2012-10-19 | PBYI | -0.10362 | -20.3% | 2.1014% | -49.7% |  |
| 2020-03-12 | ESPR@2013-06-26 | ESPR | -0.11049 | -18.5% | 2.0460% | -48.4% |  |
| 2018-10-16 | INSM@2004-01-02 | INSM | -0.23312 | 6.6% | -1.5475% | 36.6% |  |
| 2020-03-04 | PBYI@2012-10-19 | PBYI | -0.13762 | 10.1% | -1.3841% | 32.7% |  |
| 2020-07-01 | HRTX@2014-01-23 | HRTX | -0.14952 | 9.0% | -1.3519% | 32.0% |  |
| 2020-03-09 | ESPR@2013-06-26 | ESPR | -0.11251 | -11.1% | 1.2509% | -29.6% |  |
| 2018-08-03 | PGNX@2004-01-02 | PGNX | 0.13987 | 8.9% | 1.2444% | -29.4% |  |
| 2020-03-13 | PFE@2004-01-02 | PFE | 0.13883 | 9.0% | 1.2440% | -29.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.65 | -1.89 | -1.82 |

## Trials

Trials in this window, every evaluation counted: **17,208**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
