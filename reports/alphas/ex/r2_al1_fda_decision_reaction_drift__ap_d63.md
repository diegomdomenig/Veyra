# r2_al1_fda_decision_reaction_drift__ap_d63

AL1: FDA material approvals and complete response letters, signed by the two-day industry-adjusted reaction RZ (ar[k-1] + ar[k] over sqrt 2 sigma63), from the session after; E_drug (approval or trial sponsor in the trailing 1,008 sessions) scores 0 without a live event; approvals only, decayed over 63 sessions.

Family AL, catalogue idea AL1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.34** |
| Sharpe, gross, unsmoothed | -0.08 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.33 / -0.12 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.29 / -0.04 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 70% / 29% / 179% |
| rank IC (1 session ahead), mean | 0.0056 |
| IC information ratio, annualised | 0.58 |
| IC t-stat (Newey-West, 10 lags) | 1.88 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 97% |
| event IC (scored names only), mean / t-stat | -0.0066 / -0.33 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.25 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.34 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.23 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.23 |
| Sharpe, net, traded one session later | 0.29 |
| Sharpe, net of the cost model ($100M) | -0.00 |
| annual return, net of 5 bps | 1.55% |
| daily turnover | 4.0% |
| cost-model cost a year | 2.08% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.88% / 1.42% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 9% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.34 | 0.14 |
| best-gross half-life | 40 | 60 |
| Sharpe, gross, unsmoothed | -0.08 | -0.19 |
| residual Sharpe after momentum and reversal | 0.33 | 0.11 |
| Sharpe, gross, returns clipped at ±30% | 0.29 | 0.11 |
| rank IC x 100 | 0.56 | 0.75 |
| IC t-stat | 1.88 | 1.95 |
| P&L t-stat, gross, unsmoothed | -0.25 | -0.61 |
| Sharpe, gross, best-net half-life | 0.34 | 0.14 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.23 | 0.07 |
| best-net half-life | 40 | 60 |
| style R² | 0.01 | 0.02 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.34 | **0.33** | 0.03 | 0.01 | 0.00 |
| unsmoothed (h0) | -0.08 | -0.12 | 0.04 | 0.07 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.01 | -0.07 | 0.06 | -0.02 | -0.04 | 0.01 | 0.00 | -0.01 | 0.04 | -0.00 | -0.01 | 0.05 | 0.02 | 0.00 | 0.01 | 0.20 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.26 | -0.08 | -1.87% | 1.07% | 8.5% |
| 2 | -0.04 | 0.10 | -0.28% | 0.85% | 6.7% |
| 5 | 0.04 | 0.16 | 0.29% | 0.74% | 5.8% |
| 10 | 0.10 | 0.21 | 0.75% | 0.65% | 5.2% |
| 20 | 0.16 | 0.27 | 1.20% | 0.58% | 4.6% |
| 40 | 0.23 | 0.34 | 1.55% | 0.51% | 4.0% |
| 60 | 0.22 | 0.32 | 1.45% | 0.48% | 3.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.56 | 0.63 | 0.53 | 0.53 | 0.55 | 0.55 | 0.67 | 0.73 | 0.72 | 0.75 | 0.91 | 0.86 | 0.81 | 0.71 | 0.67 | 0.57 | 0.60 | 0.73 | 0.70 | 0.75 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 2.78 | 0.69 | 0.60 | -0.03 | -0.18 | 0.69 | 0.60 |
| 2013 | 0.91 | -0.71 | -0.83 | -0.32 | -0.51 | -0.71 | -0.83 |
| 2014 | -1.55 | 0.34 | 0.20 | -0.78 | -0.99 | 0.34 | 0.20 |
| 2015 | 0.61 | 0.00 | -0.12 | -0.25 | -0.43 | 0.00 | -0.12 |
| 2016 | 2.12 | 0.43 | 0.32 | 0.96 | 0.78 | 0.43 | 0.32 |
| 2017 | 0.28 | 0.41 | 0.27 | -0.67 | -0.88 | 0.41 | 0.27 |
| 2018 | -0.68 | -0.92 | -1.04 | -1.50 | -1.68 | -0.92 | -1.04 |
| 2019 | 0.59 | -0.57 | -0.67 | 1.73 | 1.49 | -0.57 | -0.67 |
| 2020 | 0.54 | 2.05 | 1.95 | 0.14 | -0.02 | 2.05 | 1.95 |
| 2021 | 0.73 | 1.16 | 1.05 | -0.00 | -0.17 | 1.16 | 1.05 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.34

- Top 1% of name-days: 70% of the gross P&L (29% of the absolute contributions); top 10 names: 179%.
- Returns clipped at ±30%: gross Sharpe 0.29 (return a year 1.83% against 2.31%).
- Against the market: long side 0.88% a year (Sharpe 0.10), short side 1.42% (Sharpe 0.18; positive = its names lagged the market); long share 38%. Raw: long 8.77%, short -6.45%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 7% | 0.17% | 0.06 | 0.13 |
| mid | 8% | 0.20% | 0.04 | 0.20 |
| high | 84% | 1.95% | 0.36 | 0.67 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| LLY@2004-01-02 | LLY | 0.994% | 43.0% | 2517 |
| ABBVw@2012-12-10 | ABBV | 0.772% | 33.4% | 2029 |
| REGN@2004-01-02 | REGN | 0.733% | 31.7% | 2517 |
| VRTX@2004-01-02 | VRTX | 0.667% | 28.9% | 2517 |
| EXEL@2004-01-02 | EXEL | 0.597% | 25.8% | 1659 |
| EGRX@2014-02-12 | EGRX | -0.572% | -24.8% | 1680 |
| EOLS@2018-02-08 | EOLS | -0.556% | -24.1% | 274 |
| RDUS@2014-06-06 | RDUS | 0.547% | 23.7% | 1660 |
| IMMU@2004-01-02 |  | 0.475% | 20.5% | 451 |
| VNDA@2006-04-12 | VNDA | 0.473% | 20.5% | 2098 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-05-07 | VRTX@2004-01-02 | VRTX | 0.11935 | 55.4% | 6.6070% | 28.6% |  |
| 2015-07-01 | BAX@2004-01-02 | BAX | 0.08449 | -44.4% | -3.7537% | -16.3% |  |
| 2019-01-07 | INSM@2004-01-02 | INSM | -0.08143 | 43.2% | -3.5206% | -15.2% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.03072 | 98.0% | 3.0104% | 13.0% |  |
| 2021-12-08 | RDUS@2014-06-06 | RDUS | -0.06690 | -44.3% | 2.9637% | 12.8% |  |
| 2019-05-16 | EOLS@2018-02-08 | EOLS | 0.12509 | -17.4% | -2.1794% | -9.4% |  |
| 2013-07-01 | ONXX@2004-01-02 | ONXX | 0.03768 | 51.3% | 1.9317% | 8.4% |  |
| 2016-03-18 | EGRX@2014-02-12 | EGRX | 0.08962 | -19.0% | -1.6995% | -7.4% |  |
| 2016-08-25 | VNDA@2006-04-12 | VNDA | 0.08244 | 20.6% | 1.6978% | 7.4% |  |
| 2020-11-04 | LLY@2004-01-02 | LLY | 0.12495 | 13.4% | 1.6799% | 7.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.08

- Top 1% of name-days: 19% of the gross P&L (35% of the absolute contributions); top 10 names: -25%.
- Returns clipped at ±30%: gross Sharpe -0.04 (return a year -0.25% against -0.57%).
- Against the market: long side -0.77% a year (Sharpe -0.10), short side 0.19% (Sharpe 0.02; positive = its names lagged the market); long share 132%. Raw: long 6.95%, short -7.52%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -20% | 0.11% | 0.03 | 0.12 |
| mid | -41% | 0.23% | 0.05 | 0.17 |
| high | 161% | -0.91% | -0.16 | 0.63 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | -1.132% | 199.2% | 2186 |
| REGN@2004-01-02 | REGN | 0.798% | -140.4% | 2319 |
| VNDA@2006-04-12 | VNDA | 0.646% | -113.6% | 2051 |
| ABBVw@2012-12-10 | ABBV | 0.552% | -97.2% | 2012 |
| PGNX@2004-01-02 | PGNX | -0.388% | 68.3% | 688 |
| EXEL@2004-01-02 | EXEL | 0.385% | -67.8% | 1639 |
| BAX@2004-01-02 | BAX | -0.383% | 67.3% | 2319 |
| AMGN@2004-01-02 | AMGN | -0.361% | 63.6% | 2319 |
| IPXL@2004-01-02 |  | 0.360% | -63.3% | 1416 |
| CBST@2004-01-02 |  | -0.333% | 58.5% | 579 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-07-01 | BAX@2004-01-02 | BAX | 0.10132 | -44.4% | -4.5016% | 79.3% |  |
| 2021-12-08 | RDUS@2014-06-06 | RDUS | -0.08356 | -44.3% | 3.7013% | -65.2% |  |
| 2012-11-12 | GILD@2004-01-02 | GILD | -0.21354 | 13.7% | -2.9293% | 51.6% |  |
| 2016-08-25 | VNDA@2006-04-12 | VNDA | 0.11964 | 20.6% | 2.4642% | -43.4% |  |
| 2017-09-19 | SUPN@2012-05-01 | SUPN | -0.08523 | -23.4% | 1.9912% | -35.1% |  |
| 2018-09-13 | PGNX@2004-01-02 | PGNX | 0.09585 | -17.9% | -1.7136% | 30.2% |  |
| 2017-01-20 | BMY@2004-01-02 | BMY | -0.14974 | -11.3% | 1.6892% | -29.7% |  |
| 2012-01-10 | REGN@2004-01-02 | REGN | 0.11805 | 13.7% | 1.6154% | -28.4% |  |
| 2013-06-12 | BIIB@2004-01-02 | BIIB | 0.21369 | -7.4% | -1.5790% | 27.8% |  |
| 2015-01-30 | BIIB@2004-01-02 | BIIB | 0.15231 | 10.2% | 1.5484% | -27.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.57 | 0.40 | 0.53 |

## Trials

Trials in this window, every evaluation counted: **75,420**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
