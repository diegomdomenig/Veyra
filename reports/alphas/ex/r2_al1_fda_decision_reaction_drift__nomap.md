# r2_al1_fda_decision_reaction_drift__nomap

AL1: FDA material approvals and complete response letters, signed by the two-day industry-adjusted reaction RZ (ar[k-1] + ar[k] over sqrt 2 sigma63), from the session after; E_drug (approval or trial sponsor in the trailing 1,008 sessions) scores 0 without a live event; catalogue main on the clean table's mapping only (no abbreviation re-mapping).

Family AL, catalogue idea AL1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.01** |
| Sharpe, gross, unsmoothed | -0.21 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | -0.00 / -0.22 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | -0.02 / -0.20 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -1447% / 30% / 3884% |
| rank IC (1 session ahead), mean | -0.0023 |
| IC information ratio, annualised | -0.23 |
| IC t-stat (Newey-West, 10 lags) | -0.45 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | n/a / n/a |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.66 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.01 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.10 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.10 |
| Sharpe, net, traded one session later | -0.07 |
| Sharpe, net of the cost model ($100M) | -0.38 |
| annual return, net of 5 bps | -0.67% |
| daily turnover | 4.0% |
| cost-model cost a year | 2.25% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.74% / -0.71% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 4% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.85.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.01 | -0.06 |
| best-gross half-life | 40 | 40 |
| Sharpe, gross, unsmoothed | -0.21 | -0.14 |
| residual Sharpe after momentum and reversal | -0.00 | -0.07 |
| Sharpe, gross, returns clipped at ±30% | -0.02 | -0.09 |
| rank IC x 100 | -0.23 | -1.14 |
| IC t-stat | -0.45 | -1.91 |
| P&L t-stat, gross, unsmoothed | -0.66 | -0.47 |
| Sharpe, gross, best-net half-life | 0.01 | -0.06 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.10 | -0.13 |
| best-net half-life | 40 | 40 |
| style R² | 0.02 | 0.02 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.01 | **-0.00** | 0.08 | -0.02 | 0.00 |
| unsmoothed (h0) | -0.21 | -0.22 | 0.05 | -0.00 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | 0.02 | -0.06 | 0.05 | 0.00 | -0.05 | 0.05 | 0.02 | 0.00 | 0.03 | -0.01 | -0.01 | 0.03 | 0.02 | 0.01 | 0.02 | -0.13 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.45 | -0.21 | -2.37% | 1.17% | 9.3% |
| 2 | -0.61 | -0.42 | -3.52% | 0.95% | 7.5% |
| 5 | -0.61 | -0.45 | -3.69% | 0.80% | 6.3% |
| 10 | -0.50 | -0.36 | -3.05% | 0.68% | 5.4% |
| 20 | -0.23 | -0.11 | -1.49% | 0.58% | 4.6% |
| 40 | -0.10 | 0.01 | -0.67% | 0.50% | 4.0% |
| 60 | -0.19 | -0.08 | -1.22% | 0.47% | 3.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.23 | 0.04 | -0.08 | -0.44 | -0.35 | 0.13 | 0.21 | 0.02 | -0.21 | -0.14 | 0.05 | 0.20 | 0.47 | 0.61 | 1.22 | 0.90 | 0.78 | 1.17 | 0.99 | 0.70 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 7.63 | 0.84 | 0.78 | 1.57 | 1.43 | 0.84 | 0.78 |
| 2013 | -1.66 | -0.93 | -1.06 | 0.06 | -0.20 | -0.93 | -1.06 |
| 2014 | -2.59 | -0.97 | -1.09 | -0.30 | -0.57 | -0.97 | -1.09 |
| 2015 | 0.26 | -0.33 | -0.45 | 0.34 | 0.02 | -0.33 | -0.45 |
| 2016 | 3.54 | 1.35 | 1.23 | 2.34 | 2.14 | 1.35 | 1.23 |
| 2017 | -0.69 | -0.78 | -0.90 | 0.22 | -0.02 | -0.78 | -0.90 |
| 2018 | 1.15 | -0.94 | -1.07 | -0.91 | -1.22 | -0.94 | -1.07 |
| 2019 | -0.89 | -0.33 | -0.44 | 1.66 | 1.32 | -0.33 | -0.44 |
| 2020 | -2.00 | 0.91 | 0.80 | -1.29 | -1.51 | 0.91 | 0.80 |
| 2021 | 0.02 | 0.52 | 0.40 | -1.77 | -2.05 | 0.52 | 0.40 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.01

- Top 1% of name-days: -1447% of the gross P&L (30% of the absolute contributions); top 10 names: 3884%.
- Returns clipped at ±30%: gross Sharpe -0.02 (return a year -0.14% against 0.04%).
- Against the market: long side 0.74% a year (Sharpe 0.10), short side -0.71% (Sharpe -0.10; positive = its names lagged the market); long share 2044%. Raw: long 7.06%, short -7.02%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -35% | -0.01% | -0.00 | 0.13 |
| mid | -701% | -0.30% | -0.08 | 0.16 |
| high | 836% | 0.36% | 0.07 | 0.57 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ABBVw@2012-12-10 | ABBV | 0.737% | 1734.8% | 1923 |
| BMRN@2004-01-02 | BMRN | -0.671% | -1577.8% | 2161 |
| VRTX@2004-01-02 | VRTX | 0.620% | 1459.1% | 2161 |
| REGN@2004-01-02 | REGN | 0.600% | 1410.3% | 2161 |
| EXEL@2004-01-02 | EXEL | 0.559% | 1315.9% | 1581 |
| SGEN@2004-01-02 | SGEN | 0.520% | 1223.1% | 2161 |
| VNDA@2006-04-12 | VNDA | 0.406% | 955.4% | 1923 |
| PGNX@2004-01-02 | PGNX | -0.386% | -907.7% | 664 |
| EGRX@2014-02-12 | EGRX | -0.385% | -904.8% | 1667 |
| VRX@2004-01-02 | BHC | -0.351% | -824.6% | 2161 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-05-07 | VRTX@2004-01-02 | VRTX | 0.07761 | 55.4% | 4.2967% | 1011.9% |  |
| 2015-07-01 | BAX@2004-01-02 | BAX | 0.09442 | -44.4% | -4.1950% | -988.0% |  |
| 2017-03-14 | AMPH@2014-06-25 | AMPH | -0.17014 | -17.2% | 2.9319% | 690.5% |  |
| 2019-03-25 | EOLS@2018-02-08 | EOLS | 0.18372 | -12.0% | -2.1961% | -517.2% |  |
| 2019-03-19 | EOLS@2018-02-08 | EOLS | 0.18315 | 11.4% | 2.0887% | 491.9% |  |
| 2019-06-25 | ABBVw@2012-12-10 | ABBV | -0.12569 | -16.3% | 2.0427% | 481.1% |  |
| 2021-12-08 | RDUS@2014-06-06 | RDUS | -0.04333 | -44.3% | 1.9192% | 452.0% |  |
| 2020-06-16 | LLY@2004-01-02 | LLY | 0.12009 | 15.7% | 1.8830% | 443.5% |  |
| 2016-08-04 | EXEL@2004-01-02 | EXEL | 0.10161 | 17.9% | 1.8179% | 428.1% |  |
| 2017-03-15 | AMPH@2014-06-25 | AMPH | -0.17365 | 10.1% | -1.7508% | -412.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.21

- Top 1% of name-days: -58% of the gross P&L (39% of the absolute contributions); top 10 names: 88%.
- Returns clipped at ±30%: gross Sharpe -0.20 (return a year -1.05% against -1.10%).
- Against the market: long side -0.04% a year (Sharpe -0.01), short side -1.06% (Sharpe -0.19; positive = its names lagged the market); long share 4%. Raw: long 2.68%, short -3.78%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 24% | -0.26% | -0.09 | 0.06 |
| mid | 60% | -0.67% | -0.20 | 0.07 |
| high | 16% | -0.18% | -0.04 | 0.25 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SUPN@2012-05-01 | SUPN | 0.657% | -59.5% | 813 |
| OMER@2009-10-08 | OMER | -0.575% | 52.1% | 832 |
| VRX@2004-01-02 | BHC | -0.527% | 47.8% | 941 |
| BIIB@2004-01-02 | BIIB | -0.513% | 46.4% | 941 |
| VRTX@2004-01-02 | VRTX | 0.468% | -42.4% | 941 |
| RDUS@2014-06-06 | RDUS | -0.461% | 41.8% | 813 |
| JNJ@2004-01-02 | JNJ | -0.337% | 30.5% | 941 |
| PTLA@2013-05-22 |  | 0.301% | -27.3% | 638 |
| INSM@2004-01-02 | INSM | 0.279% | -25.3% | 894 |
| SGEN@2004-01-02 | SGEN | -0.261% | 23.7% | 941 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-19 | SUPN@2012-05-01 | SUPN | -0.14159 | -23.4% | 3.3081% | -30.0% |  |
| 2020-02-24 | EPZM@2013-05-31 | EPZM | -0.22182 | -13.0% | 2.8886% | -26.2% |  |
| 2017-11-07 | VRX@2004-01-02 | VRX | -0.15100 | 17.1% | -2.5836% | 23.4% |  |
| 2016-06-28 | ICPT@2012-10-11 | ICPT | 0.17868 | 14.3% | 2.5571% | -23.2% |  |
| 2018-11-07 | JAZZ@2007-06-01 | JAZZ | 0.16467 | -14.6% | -2.4037% | 21.8% |  |
| 2021-11-01 | OMER@2009-10-08 | OMER | -0.22704 | 9.7% | -2.2089% | 20.0% |  |
| 2020-08-05 | JAZZ@2007-06-01 | JAZZ | 0.19819 | 10.6% | 2.1097% | -19.1% |  |
| 2017-03-14 | AMPH@2014-06-25 | AMPH | -0.12159 | -17.2% | 2.0952% | -19.0% |  |
| 2020-02-14 | EPZM@2013-05-31 | EPZM | -0.21993 | 9.1% | -2.0083% | 18.2% |  |
| 2021-11-05 | MRK@2004-01-02 | MRK | -0.20098 | -9.9% | 1.9822% | -18.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.53 | -0.83 | -0.69 |

## Trials

Trials in this window, every evaluation counted: **17,698**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
