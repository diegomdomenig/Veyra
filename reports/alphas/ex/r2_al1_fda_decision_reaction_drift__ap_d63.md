# r2_al1_fda_decision_reaction_drift__ap_d63

AL1: FDA material approvals and complete response letters, signed by the two-day industry-adjusted reaction RZ (ar[k-1] + ar[k] over sqrt 2 sigma63), from the session after; E_drug (approval or trial sponsor in the trailing 1,008 sessions) scores 0 without a live event; approvals only, decayed over 63 sessions.

Family AL, catalogue idea AL1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.35** |
| Sharpe, gross, unsmoothed | 0.01 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.34 / -0.03 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.29 / 0.04 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 67% / 29% / 133% |
| rank IC (1 session ahead), mean | 0.0061 |
| IC information ratio, annualised | 0.64 |
| IC t-stat (Newey-West, 10 lags) | 2.04 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 97% |
| event IC (scored names only), mean / t-stat | -0.0251 / -1.08 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.04 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.35 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.24 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.24 |
| Sharpe, net, traded one session later | 0.29 |
| Sharpe, net of the cost model ($100M) | 0.02 |
| annual return, net of 5 bps | 1.68% |
| daily turnover | 4.0% |
| cost-model cost a year | 2.05% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.08% / 1.35% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 9% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.82.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.35 | 0.18 |
| best-gross half-life | 40 | 20 |
| Sharpe, gross, unsmoothed | 0.01 | -0.12 |
| residual Sharpe after momentum and reversal | 0.34 | 0.15 |
| Sharpe, gross, returns clipped at ±30% | 0.29 | 0.16 |
| rank IC x 100 | 0.61 | 0.76 |
| IC t-stat | 2.04 | 1.96 |
| P&L t-stat, gross, unsmoothed | 0.04 | -0.38 |
| Sharpe, gross, best-net half-life | 0.35 | 0.18 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.24 | 0.12 |
| best-net half-life | 40 | 20 |
| style R² | 0.01 | 0.01 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.35 | **0.34** | 0.04 | 0.01 | 0.00 |
| unsmoothed (h0) | 0.01 | -0.03 | 0.06 | 0.06 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.00 | -0.00 | -0.07 | 0.06 | -0.02 | -0.04 | 0.01 | 0.00 | -0.01 | 0.04 | -0.00 | -0.01 | 0.04 | 0.02 | -0.00 | 0.01 | 0.22 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.17 | 0.01 | -1.20% | 1.08% | 8.5% |
| 2 | 0.05 | 0.19 | 0.41% | 0.85% | 6.7% |
| 5 | 0.12 | 0.24 | 0.91% | 0.73% | 5.8% |
| 10 | 0.14 | 0.26 | 1.10% | 0.66% | 5.2% |
| 20 | 0.21 | 0.33 | 1.58% | 0.57% | 4.6% |
| 40 | 0.24 | 0.35 | 1.68% | 0.51% | 4.0% |
| 60 | 0.22 | 0.33 | 1.48% | 0.48% | 3.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.61 | 0.67 | 0.57 | 0.57 | 0.57 | 0.55 | 0.65 | 0.73 | 0.71 | 0.75 | 0.91 | 0.84 | 0.81 | 0.74 | 0.69 | 0.57 | 0.63 | 0.77 | 0.72 | 0.74 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 2.78 | 0.69 | 0.60 | -0.03 | -0.18 | 0.69 | 0.60 |
| 2013 | 0.92 | -0.71 | -0.83 | -0.33 | -0.51 | -0.71 | -0.83 |
| 2014 | -1.67 | 0.37 | 0.24 | -0.66 | -0.88 | 0.37 | 0.24 |
| 2015 | 0.71 | 0.29 | 0.16 | 0.05 | -0.13 | 0.29 | 0.16 |
| 2016 | 2.12 | 0.43 | 0.32 | 0.97 | 0.79 | 0.43 | 0.32 |
| 2017 | 0.30 | 0.56 | 0.42 | -0.37 | -0.58 | 0.56 | 0.42 |
| 2018 | -0.48 | -0.99 | -1.11 | -1.65 | -1.84 | -0.99 | -1.11 |
| 2019 | 0.52 | -0.47 | -0.56 | 1.87 | 1.62 | -0.47 | -0.56 |
| 2020 | 0.50 | 1.83 | 1.72 | 0.13 | -0.04 | 1.83 | 1.72 |
| 2021 | 0.96 | 1.09 | 0.99 | 0.17 | 0.01 | 1.09 | 0.99 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.35

- Top 1% of name-days: 67% of the gross P&L (29% of the absolute contributions); top 10 names: 133%.
- Returns clipped at ±30%: gross Sharpe 0.29 (return a year 1.87% against 2.44%).
- Against the market: long side 1.08% a year (Sharpe 0.13), short side 1.35% (Sharpe 0.17; positive = its names lagged the market); long share 44%. Raw: long 8.96%, short -6.52%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 18% | 0.45% | 0.15 | 0.13 |
| mid | 1% | 0.03% | 0.01 | 0.20 |
| high | 80% | 1.96% | 0.35 | 0.67 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| LLY@2004-01-02 | LLY | 1.041% | 42.7% | 2517 |
| ABBVw@2012-12-10 | ABBV | 0.803% | 32.9% | 2029 |
| REGN@2004-01-02 | REGN | 0.740% | 30.3% | 2517 |
| VRTX@2004-01-02 | VRTX | 0.680% | 27.8% | 2517 |
| EGRX@2014-02-12 | EGRX | -0.590% | -24.2% | 1680 |
| EXEL@2004-01-02 | EXEL | 0.584% | 23.9% | 1659 |
| EOLS@2018-02-08 | EOLS | -0.575% | -23.6% | 274 |
| RDUS@2014-06-06 | RDUS | 0.564% | 23.1% | 1660 |
| INSM@2004-01-02 | INSM | -0.478% | -19.6% | 2029 |
| IMMU@2004-01-02 |  | 0.473% | 19.4% | 451 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-05-07 | VRTX@2004-01-02 | VRTX | 0.11935 | 55.4% | 6.6069% | 27.1% |  |
| 2019-01-07 | INSM@2004-01-02 | INSM | -0.08818 | 43.2% | -3.8120% | -15.6% |  |
| 2015-07-01 | BAX@2004-01-02 | BAX | 0.08449 | -44.4% | -3.7538% | -15.4% |  |
| 2021-12-08 | RDUS@2014-06-06 | RDUS | -0.06834 | -44.3% | 3.0273% | 12.4% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.03079 | 98.0% | 3.0168% | 12.4% |  |
| 2019-05-16 | EOLS@2018-02-08 | EOLS | 0.12715 | -17.4% | -2.2153% | -9.1% |  |
| 2013-07-01 | ONXX@2004-01-02 | ONXX | 0.03768 | 51.3% | 1.9316% | 7.9% |  |
| 2021-09-10 | APLS@2017-11-09 | APLS | 0.04636 | -37.2% | -1.7241% | -7.1% |  |
| 2016-08-25 | VNDA@2006-04-12 | VNDA | 0.08250 | 20.6% | 1.6991% | 7.0% |  |
| 2016-03-18 | EGRX@2014-02-12 | EGRX | 0.08940 | -19.0% | -1.6955% | -7.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.01

- Top 1% of name-days: 107% of the gross P&L (35% of the absolute contributions); top 10 names: 102%.
- Returns clipped at ±30%: gross Sharpe 0.04 (return a year 0.29% against 0.10%).
- Against the market: long side 0.11% a year (Sharpe 0.01), short side -0.03% (Sharpe -0.00; positive = its names lagged the market); long share 136%. Raw: long 8.02%, short -7.92%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 408% | 0.41% | 0.12 | 0.12 |
| mid | 260% | 0.26% | 0.05 | 0.16 |
| high | -568% | -0.57% | -0.10 | 0.63 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | -1.102% | -1089.8% | 2173 |
| REGN@2004-01-02 | REGN | 0.799% | 790.0% | 2306 |
| VNDA@2006-04-12 | VNDA | 0.654% | 646.6% | 2038 |
| ABBVw@2012-12-10 | ABBV | 0.591% | 584.5% | 1999 |
| PGNX@2004-01-02 | PGNX | -0.453% | -448.1% | 688 |
| CBST@2004-01-02 |  | -0.381% | -377.2% | 566 |
| BAX@2004-01-02 | BAX | -0.379% | -374.7% | 2306 |
| EXEL@2004-01-02 | EXEL | 0.376% | 372.0% | 1629 |
| AMGN@2004-01-02 | AMGN | -0.363% | -358.9% | 2306 |
| IPXL@2004-01-02 |  | 0.361% | 357.2% | 1403 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-07-01 | BAX@2004-01-02 | BAX | 0.10132 | -44.4% | -4.5016% | -445.9% |  |
| 2021-12-08 | RDUS@2014-06-06 | RDUS | -0.08356 | -44.3% | 3.7013% | 366.6% |  |
| 2012-11-12 | GILD@2004-01-02 | GILD | -0.21355 | 13.7% | -2.9295% | -290.2% |  |
| 2016-08-25 | VNDA@2006-04-12 | VNDA | 0.11964 | 20.6% | 2.4642% | 244.1% |  |
| 2017-09-19 | SUPN@2012-05-01 | SUPN | -0.09462 | -23.4% | 2.2108% | 219.0% |  |
| 2018-09-13 | PGNX@2004-01-02 | PGNX | 0.10957 | -17.9% | -1.9588% | -194.0% |  |
| 2017-01-20 | BMY@2004-01-02 | BMY | -0.14974 | -11.3% | 1.6892% | 167.3% |  |
| 2012-01-10 | REGN@2004-01-02 | REGN | 0.11805 | 13.7% | 1.6154% | 160.0% |  |
| 2013-06-12 | BIIB@2004-01-02 | BIIB | 0.21369 | -7.4% | -1.5790% | -156.4% |  |
| 2015-01-30 | BIIB@2004-01-02 | BIIB | 0.15231 | 10.2% | 1.5484% | 153.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.67 | 0.37 | 0.57 |

## Trials

Trials in this window, every evaluation counted: **18,146**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
