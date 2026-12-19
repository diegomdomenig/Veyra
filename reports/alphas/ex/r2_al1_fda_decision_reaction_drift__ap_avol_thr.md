# r2_al1_fda_decision_reaction_drift__ap_avol_thr

AL1: FDA material approvals and complete response letters, signed by the two-day industry-adjusted reaction RZ (ar[k-1] + ar[k] over sqrt 2 sigma63), from the session after; E_drug (approval or trial sponsor in the trailing 1,008 sessions) scores 0 without a live event; approvals only, volume-confirmed reactions (2x) with |RZ| >= 1, x = clip(RZ, +-4), decayed over 20.

Family AL, catalogue idea AL1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.11** |
| Sharpe, gross, unsmoothed | -0.23 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.04 / -0.22 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.16 / -0.26 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 234% / 36% / 359% |
| rank IC (1 session ahead), mean | 0.0181 |
| IC information ratio, annualised | 1.50 |
| IC t-stat (Newey-West, 10 lags) | 1.10 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | n/a / n/a |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.63 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.11 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.06 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.06 |
| Sharpe, net, traded one session later | 0.09 |
| Sharpe, net of the cost model ($100M) | -0.13 |
| annual return, net of 5 bps | 0.43% |
| daily turnover | 2.0% |
| cost-model cost a year | 1.61% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -1.19% / 1.96% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 1% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.11 | 0.11 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.23 | -0.28 |
| residual Sharpe after momentum and reversal | 0.04 | 0.03 |
| Sharpe, gross, returns clipped at ±30% | 0.16 | 0.14 |
| rank IC x 100 | 1.81 | 1.64 |
| IC t-stat | 1.10 | 0.76 |
| P&L t-stat, gross, unsmoothed | -0.63 | -0.93 |
| Sharpe, gross, best-net half-life | 0.11 | 0.11 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.06 | 0.08 |
| best-net half-life | 60 | 60 |
| style R² | 0.03 | 0.04 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.11 | **0.04** | 0.15 | 0.09 | 0.01 |
| unsmoothed (h0) | -0.23 | -0.22 | -0.01 | -0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.00 | 0.02 | -0.08 | 0.07 | -0.00 | 0.00 | 0.07 | -0.03 | 0.05 | 0.08 | -0.03 | 0.00 | 0.04 | 0.00 | 0.04 | 0.03 | -0.08 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.31 | -0.23 | -0.70% | 0.17% | 1.3% |
| 2 | -0.13 | -0.06 | -0.34% | 0.16% | 1.3% |
| 5 | -0.29 | -0.23 | -0.99% | 0.18% | 1.4% |
| 10 | 0.03 | 0.08 | 0.12% | 0.20% | 1.6% |
| 20 | -0.19 | -0.14 | -0.98% | 0.20% | 1.6% |
| 40 | -0.10 | -0.05 | -0.61% | 0.24% | 1.9% |
| 60 | 0.06 | 0.11 | 0.43% | 0.25% | 2.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 1.81 | 3.11 | 3.52 | 2.74 | 2.96 | 2.67 | 1.75 | 2.20 | 1.40 | 0.63 | 1.56 | 0.27 | 0.02 | 0.61 | -1.11 | -0.69 | -0.57 | 0.13 | 0.71 | 1.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | 0.15 | 0.10 | n/a | n/a | 0.15 | 0.10 |
| 2013 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2014 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2015 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2016 | 10.84 | 1.73 | 1.67 | 2.61 | 2.58 | 1.73 | 1.67 |
| 2017 | -3.22 | -0.24 | -0.40 | -0.23 | -0.39 | -0.24 | -0.40 |
| 2018 | 1.41 | -1.43 | -1.53 | -0.50 | -0.62 | -1.43 | -1.53 |
| 2019 | 1.62 | -1.33 | -1.37 | -0.48 | -0.53 | -1.33 | -1.37 |
| 2020 | 2.30 | 0.50 | 0.43 | -1.86 | -1.97 | 0.50 | 0.43 |
| 2021 | -2.07 | 0.47 | 0.39 | -1.53 | -1.68 | 0.47 | 0.39 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.11

- Top 1% of name-days: 234% of the gross P&L (36% of the absolute contributions); top 10 names: 359%.
- Returns clipped at ±30%: gross Sharpe 0.16 (return a year 1.06% against 0.79%).
- Against the market: long side -1.19% a year (Sharpe -0.15), short side 1.96% (Sharpe 0.30; positive = its names lagged the market); long share -155%. Raw: long 2.47%, short -1.68%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 94% | 0.74% | 0.20 | 0.10 |
| mid | 96% | 0.76% | 0.18 | 0.10 |
| high | -91% | -0.72% | -0.13 | 0.22 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| REGN@2004-01-02 | REGN | 1.144% | 144.8% | 1048 |
| EXEL@2004-01-02 | EXEL | 1.007% | 127.5% | 996 |
| VNDA@2006-04-12 | VNDA | 0.854% | 108.1% | 934 |
| EPZM@2013-05-31 | EPZM | 0.735% | 93.1% | 892 |
| LJPC@2004-01-02 | LJPC | -0.603% | -76.4% | 280 |
| ESPR@2013-06-26 | ESPR | 0.396% | 50.2% | 934 |
| ICPT@2012-10-11 | ICPT | -0.372% | -47.1% | 934 |
| PGNX@2004-01-02 | PGNX | -0.359% | -45.4% | 255 |
| AUPH@2014-09-02 | AUPH | 0.344% | 43.6% | 483 |
| ABBVw@2012-12-10 | ABBV | -0.310% | -39.2% | 934 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-11-04 | BIIB@2004-01-02 | BIIB | 0.10677 | 44.0% | 4.6951% | 59.5% |  |
| 2016-08-25 | VNDA@2006-04-12 | VNDA | 0.15361 | 20.6% | 3.1637% | 40.1% |  |
| 2020-03-13 | BIIB@2004-01-02 | BIIB | 0.21672 | 13.5% | 2.9283% | 37.1% |  |
| 2020-03-17 | EPZM@2013-05-31 | EPZM | -0.13839 | 20.6% | -2.8461% | -36.1% |  |
| 2019-01-07 | LJPC@2004-01-02 | LJPC | 0.05242 | -50.2% | -2.6311% | -33.4% |  |
| 2020-11-09 | BIIB@2004-01-02 | BIIB | 0.09056 | -28.2% | -2.5508% | -32.3% |  |
| 2016-11-03 | ICPT@2012-10-11 | ICPT | 0.15436 | -16.5% | -2.5409% | -32.2% |  |
| 2021-06-07 | BIIB@2004-01-02 | BIIB | 0.05992 | 38.3% | 2.2976% | 29.1% |  |
| 2020-03-26 | EPZM@2013-05-31 | EPZM | -0.13694 | 16.7% | -2.2928% | -29.1% |  |
| 2016-11-09 | ICPT@2012-10-11 | ICPT | 0.15354 | 14.8% | 2.2728% | 28.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.23

- Top 1% of name-days: 53% of the gross P&L (45% of the absolute contributions); top 10 names: 95%.
- Returns clipped at ±30%: gross Sharpe -0.26 (return a year -0.57% against -0.52%).
- Against the market: long side -0.22% a year (Sharpe -0.08), short side -0.30% (Sharpe -0.14; positive = its names lagged the market); long share 42%. Raw: long 0.25%, short -0.77%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -98% | 0.51% | 0.36 | 0.01 |
| mid | 64% | -0.33% | -0.21 | 0.01 |
| high | 135% | -0.70% | -0.36 | 0.03 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GILD@2004-01-02 | GILD | -0.417% | 80.3% | 130 |
| EXEL@2004-01-02 | EXEL | 0.218% | -42.0% | 130 |
| KPTI@2013-11-06 | KPTI | -0.199% | 38.3% | 130 |
| CCXI@2012-02-08 | CCXI | -0.197% | 37.9% | 21 |
| APLS@2017-11-09 | APLS | 0.154% | -29.7% | 73 |
| BMRN@2004-01-02 | BMRN | 0.145% | -27.9% | 130 |
| XENT@2014-07-24 | XENT | 0.138% | -26.5% | 130 |
| AUPH@2014-09-02 | AUPH | -0.129% | 24.9% | 72 |
| HRTX@2014-01-23 | HRTX | -0.104% | 20.1% | 130 |
| LJPC@2004-01-02 | LJPC | -0.100% | 19.2% | 38 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-02-24 | EPZM@2013-05-31 | EPZM | -0.22167 | -13.0% | 2.8867% | -55.7% |  |
| 2016-06-28 | ICPT@2012-10-11 | ICPT | 0.17877 | 14.3% | 2.5583% | -49.3% |  |
| 2020-03-02 | GILD@2004-01-02 | GILD | -0.24176 | 8.7% | -2.1053% | 40.6% |  |
| 2020-02-14 | EPZM@2013-05-31 | EPZM | -0.21982 | 9.1% | -2.0073% | 38.7% |  |
| 2021-10-12 | CCXI@2012-02-08 | CCXI | 0.13996 | -11.1% | -1.5551% | 30.0% |  |
| 2020-03-02 | BIIB@2004-01-02 | BIIB | 0.24490 | 6.3% | 1.5485% | -29.9% |  |
| 2016-06-27 | ICPT@2012-10-11 | ICPT | 0.17905 | -8.6% | -1.5347% | 29.6% |  |
| 2020-03-06 | ESPR@2013-06-26 | ESPR | -0.24551 | -6.2% | 1.5242% | -29.4% |  |
| 2016-06-06 | EXEL@2004-01-02 | EXEL | 0.13206 | 11.2% | 1.4829% | -28.6% |  |
| 2016-06-02 | ICPT@2012-10-11 | ICPT | 0.17090 | 8.1% | 1.3803% | -26.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 2.15 | 0.78 | 0.47 |

## Trials

Trials in this window, every evaluation counted: **75,224**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
