# r2_al1_fda_decision_reaction_drift__hold10

AL1: FDA material approvals and complete response letters, signed by the two-day industry-adjusted reaction RZ (ar[k-1] + ar[k] over sqrt 2 sigma63), from the session after; E_drug (approval or trial sponsor in the trailing 1,008 sessions) scores 0 without a live event; x held 10 sessions (variant b).

Family AL, catalogue idea AL1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.09** |
| Sharpe, gross, unsmoothed | -0.02 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.08 / -0.01 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.07 / -0.03 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -131% / 29% / 136% |
| rank IC (1 session ahead), mean | -0.0113 |
| IC information ratio, annualised | -1.07 |
| IC t-stat (Newey-West, 10 lags) | -1.18 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | n/a / n/a |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.08 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.09 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.02 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.02 |
| Sharpe, net, traded one session later | 0.03 |
| Sharpe, net of the cost model ($100M) | -0.29 |
| annual return, net of 5 bps | -0.10% |
| daily turnover | 3.6% |
| cost-model cost a year | 2.21% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.59% / -0.03% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 1% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.84.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.09 | 0.18 |
| best-gross half-life | 40 | 0 |
| Sharpe, gross, unsmoothed | -0.02 | 0.18 |
| residual Sharpe after momentum and reversal | 0.08 | 0.24 |
| Sharpe, gross, returns clipped at ±30% | 0.07 | 0.18 |
| rank IC x 100 | -1.13 | -0.07 |
| IC t-stat | -1.18 | -0.07 |
| P&L t-stat, gross, unsmoothed | -0.08 | 0.47 |
| Sharpe, gross, best-net half-life | 0.09 | 0.16 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.02 | 0.10 |
| best-net half-life | 40 | 40 |
| style R² | 0.02 | 0.02 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.09 | **0.08** | 0.05 | -0.02 | 0.00 |
| unsmoothed (h0) | -0.02 | -0.01 | -0.02 | -0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.00 | 0.01 | -0.07 | 0.04 | 0.01 | -0.07 | 0.02 | -0.01 | 0.00 | 0.07 | 0.00 | -0.00 | 0.02 | 0.01 | 0.02 | 0.02 | -0.04 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.27 | -0.02 | -0.84% | 0.74% | 5.9% |
| 2 | -0.60 | -0.42 | -2.26% | 0.63% | 5.0% |
| 5 | -0.48 | -0.33 | -2.20% | 0.60% | 4.7% |
| 10 | -0.54 | -0.41 | -2.89% | 0.58% | 4.6% |
| 20 | -0.21 | -0.09 | -1.26% | 0.54% | 4.3% |
| 40 | -0.02 | 0.09 | -0.10% | 0.46% | 3.6% |
| 60 | -0.22 | -0.11 | -1.39% | 0.46% | 3.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -1.13 | -1.06 | -1.15 | -1.30 | -0.50 | 0.64 | 0.58 | 0.88 | 1.13 | 1.81 | 1.18 | 1.42 | 2.19 | 1.33 | 0.42 | 0.89 | 0.52 | 0.39 | 0.86 | -0.54 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 1.03 | 0.87 | 0.81 | 0.07 | -0.13 | 0.87 | 0.81 |
| 2013 | -2.30 | -0.56 | -0.68 | -0.61 | -0.85 | -0.56 | -0.68 |
| 2014 | -4.52 | -0.83 | -0.92 | 0.20 | -0.04 | -0.83 | -0.92 |
| 2015 | -3.11 | -0.53 | -0.62 | -0.69 | -1.21 | -0.53 | -0.62 |
| 2016 | 4.47 | 1.89 | 1.78 | 1.09 | 0.90 | 1.89 | 1.78 |
| 2017 | -0.82 | -0.73 | -0.86 | -0.23 | -0.59 | -0.73 | -0.86 |
| 2018 | -0.45 | -1.57 | -1.70 | -1.12 | -1.37 | -1.57 | -1.70 |
| 2019 | -3.81 | 0.48 | 0.36 | 1.60 | 1.18 | 0.48 | 0.36 |
| 2020 | -5.91 | 1.50 | 1.38 | 0.89 | 0.55 | 1.50 | 1.38 |
| 2021 | 2.23 | 0.10 | -0.00 | -0.40 | -0.70 | 0.10 | -0.00 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.09

- Top 1% of name-days: -131% of the gross P&L (29% of the absolute contributions); top 10 names: 136%.
- Returns clipped at ±30%: gross Sharpe 0.07 (return a year 0.41% against 0.56%).
- Against the market: long side 0.59% a year (Sharpe 0.08), short side -0.03% (Sharpe -0.00; positive = its names lagged the market); long share 105%. Raw: long 6.08%, short -5.52%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 37% | 0.21% | 0.06 | 0.15 |
| mid | 225% | 1.26% | 0.38 | 0.14 |
| high | -161% | -0.91% | -0.18 | 0.51 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SGEN@2004-01-02 | SGEN | 0.779% | 138.9% | 2025 |
| VNDA@2006-04-12 | VNDA | 0.767% | 136.8% | 1824 |
| VRTX@2004-01-02 | VRTX | 0.658% | 117.4% | 2025 |
| BMRN@2004-01-02 | BMRN | -0.647% | -115.4% | 2025 |
| BAX@2004-01-02 | BAX | -0.502% | -89.6% | 2025 |
| UTHR@2004-01-02 | UTHR | 0.412% | 73.4% | 2025 |
| VRX@2004-01-02 | BHC | -0.365% | -65.1% | 2025 |
| PGNX@2004-01-02 | PGNX | -0.353% | -63.0% | 660 |
| EXEL@2004-01-02 | EXEL | 0.338% | 60.3% | 1567 |
| OCUL@2014-07-25 | OCUL | -0.323% | -57.7% | 192 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-07-01 | BAX@2004-01-02 | BAX | 0.12638 | -44.4% | -5.6153% | -100.2% |  |
| 2012-05-07 | VRTX@2004-01-02 | VRTX | 0.08421 | 55.4% | 4.6621% | 83.2% |  |
| 2016-08-25 | VNDA@2006-04-12 | VNDA | 0.13917 | 20.6% | 2.8663% | 51.2% |  |
| 2017-03-14 | AMPH@2014-06-25 | AMPH | -0.16197 | -17.2% | 2.7910% | 49.8% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | 0.02239 | 92.5% | 2.0706% | 37.0% |  |
| 2017-08-03 | OCUL@2014-07-25 | OCUL | 0.12977 | -14.4% | -1.8643% | -33.3% |  |
| 2016-06-28 | ICPT@2012-10-11 | ICPT | 0.12714 | 14.3% | 1.8194% | 32.5% |  |
| 2021-10-12 | CCXI@2012-02-08 | CCXI | 0.15212 | -11.1% | -1.6902% | -30.2% |  |
| 2017-03-15 | AMPH@2014-06-25 | AMPH | -0.16124 | 10.1% | -1.6256% | -29.0% |  |
| 2021-01-26 | RYTM@2017-10-05 | RYTM | 0.12140 | -13.2% | -1.5984% | -28.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.02

- Top 1% of name-days: -890% of the gross P&L (38% of the absolute contributions); top 10 names: -1325%.
- Returns clipped at ±30%: gross Sharpe -0.03 (return a year -0.10% against -0.07%).
- Against the market: long side -0.49% a year (Sharpe -0.15), short side 0.42% (Sharpe 0.15; positive = its names lagged the market); long share 711%. Raw: long 0.66%, short -0.73%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 323% | -0.23% | -0.11 | 0.02 |
| mid | -307% | 0.22% | 0.11 | 0.02 |
| high | 84% | -0.06% | -0.03 | 0.09 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ESPR@2013-06-26 | ESPR | 0.429% | -606.2% | 294 |
| PBYI@2012-10-19 | PBYI | 0.377% | -532.8% | 298 |
| UTHR@2004-01-02 | UTHR | 0.276% | -390.3% | 336 |
| KERX@2004-01-02 | KERX | 0.215% | -304.3% | 87 |
| JAZZ@2007-06-01 | JAZZ | -0.213% | 300.7% | 336 |
| AVII@2004-01-02 | SRPT | 0.201% | -284.4% | 329 |
| ICPT@2012-10-11 | ICPT | -0.199% | 281.3% | 320 |
| EXEL@2004-01-02 | EXEL | 0.191% | -269.8% | 293 |
| LJPC@2004-01-02 | LJPC | -0.173% | 244.0% | 145 |
| PFE@2004-01-02 | PFE | -0.168% | 237.0% | 336 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-04-13 | SUPN@2012-05-01 | SUPN | 0.23915 | 11.9% | 2.8386% | -401.8% |  |
| 2018-11-07 | JAZZ@2007-06-01 | JAZZ | 0.16586 | -14.6% | -2.4211% | 342.7% |  |
| 2021-10-12 | CCXI@2012-02-08 | CCXI | 0.19683 | -11.1% | -2.1870% | 309.6% |  |
| 2020-03-12 | PBYI@2012-10-19 | PBYI | -0.10362 | -20.3% | 2.1014% | -297.5% |  |
| 2020-03-12 | ESPR@2013-06-26 | ESPR | -0.11049 | -18.5% | 2.0460% | -289.6% |  |
| 2018-10-16 | INSM@2004-01-02 | INSM | -0.23312 | 6.6% | -1.5475% | 219.1% |  |
| 2020-03-04 | PBYI@2012-10-19 | PBYI | -0.13762 | 10.1% | -1.3841% | 195.9% |  |
| 2020-07-01 | HRTX@2014-01-23 | HRTX | -0.14952 | 9.0% | -1.3519% | 191.4% |  |
| 2020-03-09 | ESPR@2013-06-26 | ESPR | -0.11251 | -11.1% | 1.2509% | -177.1% |  |
| 2018-08-03 | PGNX@2004-01-02 | PGNX | 0.13987 | 8.9% | 1.2444% | -176.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.56 | -1.10 | -1.47 |

## Trials

Trials in this window, every evaluation counted: **76,274**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
