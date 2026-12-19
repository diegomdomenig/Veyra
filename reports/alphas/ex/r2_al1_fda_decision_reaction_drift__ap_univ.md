# r2_al1_fda_decision_reaction_drift__ap_univ

AL1: FDA material approvals and complete response letters, signed by the two-day industry-adjusted reaction RZ (ar[k-1] + ar[k] over sqrt 2 sigma63), from the session after; E_drug (approval or trial sponsor in the trailing 1,008 sessions) scores 0 without a live event; approvals only, the whole universe as the zero-score control group instead of E_drug, decayed over 20.

Family AL, catalogue idea AL1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.36** |
| Sharpe, gross, unsmoothed | -0.43 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.31 / -0.51 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.37 / -0.43 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 70% / 58% / 145% |
| rank IC (1 session ahead), mean | -0.0071 |
| IC information ratio, annualised | -0.82 |
| IC t-stat (Newey-West, 10 lags) | -1.49 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 100% |
| event IC (scored names only), mean / t-stat | n/a / n/a |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.31 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.36 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.23 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.23 |
| Sharpe, net, traded one session later | 0.27 |
| Sharpe, net of the cost model ($100M) | 0.02 |
| annual return, net of 5 bps | 1.35% |
| daily turnover | 4.2% |
| cost-model cost a year | 1.77% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.91% / 1.19% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 36% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.82.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.36 | 0.25 |
| best-gross half-life | 40 | 60 |
| Sharpe, gross, unsmoothed | -0.43 | -0.19 |
| residual Sharpe after momentum and reversal | 0.31 | 0.20 |
| Sharpe, gross, returns clipped at ±30% | 0.37 | 0.25 |
| rank IC x 100 | -0.71 | -0.75 |
| IC t-stat | -1.49 | -2.39 |
| P&L t-stat, gross, unsmoothed | -1.31 | -0.62 |
| Sharpe, gross, best-net half-life | 0.36 | 0.25 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.23 | 0.17 |
| best-net half-life | 40 | 60 |
| style R² | 0.02 | 0.03 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.36 | **0.31** | 0.08 | 0.05 | 0.00 |
| unsmoothed (h0) | -0.43 | -0.51 | 0.05 | 0.08 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.00 | 0.01 | -0.08 | 0.06 | -0.01 | -0.06 | 0.05 | -0.03 | 0.06 | 0.03 | -0.02 | -0.03 | 0.02 | -0.02 | 0.03 | 0.02 | 0.17 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.71 | -0.43 | -3.15% | 1.14% | 9.1% |
| 2 | -0.71 | -0.49 | -3.48% | 0.94% | 7.5% |
| 5 | -0.82 | -0.63 | -4.25% | 0.82% | 6.5% |
| 10 | -0.60 | -0.43 | -3.26% | 0.72% | 5.7% |
| 20 | -0.03 | 0.12 | -0.15% | 0.60% | 4.7% |
| 40 | 0.23 | 0.36 | 1.35% | 0.53% | 4.2% |
| 60 | 0.21 | 0.33 | 1.12% | 0.45% | 3.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.71 | -0.40 | -0.42 | -0.60 | -0.14 | -0.17 | 0.08 | 0.18 | -0.06 | -0.28 | 0.23 | 0.20 | 0.09 | 0.22 | 0.48 | 0.62 | 0.46 | 0.98 | 0.95 | 0.46 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 6.54 | 1.74 | 1.62 | 1.46 | 1.27 | 1.74 | 1.62 |
| 2013 | -2.01 | -0.10 | -0.28 | -0.76 | -1.06 | -0.10 | -0.28 |
| 2014 | -2.35 | 0.00 | -0.13 | -1.30 | -1.63 | 0.00 | -0.13 |
| 2015 | -0.41 | 0.42 | 0.27 | 0.62 | 0.27 | 0.42 | 0.27 |
| 2016 | 1.40 | 0.89 | 0.77 | 1.55 | 1.32 | 0.89 | 0.77 |
| 2017 | -2.38 | -0.12 | -0.28 | -1.76 | -2.07 | -0.12 | -0.28 |
| 2018 | 0.16 | -1.77 | -1.92 | -0.38 | -0.72 | -1.77 | -1.92 |
| 2019 | 1.59 | -0.06 | -0.18 | 1.74 | 1.27 | -0.06 | -0.18 |
| 2020 | -3.16 | 1.52 | 1.39 | -1.04 | -1.26 | 1.52 | 1.39 |
| 2021 | -0.70 | 0.41 | 0.28 | -1.69 | -2.01 | 0.41 | 0.28 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.36

- Top 1% of name-days: 70% of the gross P&L (58% of the absolute contributions); top 10 names: 145%.
- Returns clipped at ±30%: gross Sharpe 0.37 (return a year 2.10% against 2.11%).
- Against the market: long side 0.91% a year (Sharpe 0.14), short side 1.19% (Sharpe 0.21; positive = its names lagged the market); long share 43%. Raw: long 7.73%, short -5.62%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 9% | 0.18% | 0.07 | 0.16 |
| mid | 40% | 0.84% | 0.22 | 0.19 |
| high | 52% | 1.09% | 0.24 | 0.57 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ABBVw@2012-12-10 | ABBV | 0.618% | 29.3% | 2006 |
| EXEL@2004-01-02 | EXEL | 0.610% | 28.9% | 1604 |
| EOLS@2018-02-08 | EOLS | -0.590% | -28.0% | 274 |
| VRTX@2004-01-02 | VRTX | 0.515% | 24.4% | 2338 |
| REGN@2004-01-02 | REGN | 0.497% | 23.5% | 2338 |
| SGEN@2004-01-02 | SGEN | 0.471% | 22.3% | 2338 |
| LLY@2004-01-02 | LLY | 0.469% | 22.2% | 2338 |
| KERX@2004-01-02 | KERX | 0.462% | 21.9% | 872 |
| GILD@2004-01-02 | GILD | 0.431% | 20.4% | 2338 |
| BMRN@2004-01-02 | BMRN | -0.430% | -20.4% | 2338 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-05-07 | VRTX@2004-01-02 | VRTX | 0.06604 | 55.4% | 3.6557% | 17.3% |  |
| 2015-07-01 | BAX@2004-01-02 | BAX | 0.06534 | -44.4% | -2.9029% | -13.8% |  |
| 2021-12-08 | RDUS@2014-06-06 | RDUS | -0.05302 | -44.3% | 2.3486% | 11.1% |  |
| 2016-08-04 | EXEL@2004-01-02 | EXEL | 0.10893 | 17.9% | 1.9489% | 9.2% |  |
| 2019-03-25 | EOLS@2018-02-08 | EOLS | 0.16239 | -12.0% | -1.9411% | -9.2% |  |
| 2019-03-19 | EOLS@2018-02-08 | EOLS | 0.16079 | 11.4% | 1.8337% | 8.7% |  |
| 2019-05-16 | EOLS@2018-02-08 | EOLS | 0.10516 | -17.4% | -1.8322% | -8.7% |  |
| 2019-06-05 | EOLS@2018-02-08 | EOLS | 0.10146 | 16.2% | 1.6442% | 7.8% |  |
| 2016-06-06 | EXEL@2004-01-02 | EXEL | 0.14175 | 11.2% | 1.5917% | 7.6% |  |
| 2016-09-28 | EXEL@2004-01-02 | EXEL | 0.11461 | -13.8% | -1.5770% | -7.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.43

- Top 1% of name-days: 37% of the gross P&L (47% of the absolute contributions); top 10 names: 25%.
- Returns clipped at ±30%: gross Sharpe -0.43 (return a year -1.88% against -1.92%).
- Against the market: long side -1.04% a year (Sharpe -0.27), short side -0.87% (Sharpe -0.23; positive = its names lagged the market); long share 54%. Raw: long 2.36%, short -4.27%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 31% | -0.60% | -0.21 | 0.08 |
| mid | 39% | -0.75% | -0.26 | 0.08 |
| high | 30% | -0.57% | -0.16 | 0.21 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RDUS@2014-06-06 | RDUS | -0.615% | 32.1% | 765 |
| BIIB@2004-01-02 | BIIB | -0.412% | 21.5% | 917 |
| VRX@2004-01-02 | BHC | -0.380% | 19.8% | 917 |
| PFE@2004-01-02 | PFE | 0.345% | -18.0% | 917 |
| VRTX@2004-01-02 | VRTX | 0.342% | -17.9% | 917 |
| INSM@2004-01-02 | INSM | 0.232% | -12.1% | 865 |
| ESPR@2013-06-26 | ESPR | 0.231% | -12.1% | 784 |
| LLY@2004-01-02 | LLY | -0.228% | 11.9% | 917 |
| APLS@2017-11-09 | APLS | 0.227% | -11.8% | 414 |
| REGN@2004-01-02 | REGN | -0.226% | 11.8% | 917 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-02-24 | EPZM@2013-05-31 | EPZM | -0.20669 | -13.0% | 2.6916% | -14.1% |  |
| 2018-11-07 | JAZZ@2007-06-01 | JAZZ | 0.15258 | -14.6% | -2.2273% | 11.6% |  |
| 2016-06-28 | ICPT@2012-10-11 | ICPT | 0.15003 | 14.3% | 2.1470% | -11.2% |  |
| 2017-11-07 | VRX@2004-01-02 | VRX | -0.12234 | 17.1% | -2.0932% | 10.9% |  |
| 2020-02-14 | EPZM@2013-05-31 | EPZM | -0.20467 | 9.1% | -1.8690% | 9.8% |  |
| 2018-10-30 | INSM@2004-01-02 | INSM | -0.22452 | -8.1% | 1.8120% | -9.5% |  |
| 2020-08-05 | JAZZ@2007-06-01 | JAZZ | 0.16990 | 10.6% | 1.8085% | -9.4% |  |
| 2018-10-25 | INSM@2004-01-02 | INSM | -0.22400 | 7.6% | -1.6981% | 8.9% |  |
| 2021-11-05 | MRK@2004-01-02 | MRK | -0.16956 | -9.9% | 1.6723% | -8.7% |  |
| 2021-10-20 | RDUS@2014-06-06 | RDUS | -0.10039 | 16.4% | -1.6428% | 8.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.55 | -0.66 | -0.62 |

## Trials

Trials in this window, every evaluation counted: **75,826**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
