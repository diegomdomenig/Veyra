# r2_pa15_ou_expected_drift__refit

PA15 with m re-derived under the shrunk slope (OLS intercept at b~), so names whose own b is outside (0, 1) keep a score.

Family PX-A, catalogue idea PA15; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.33** |
| Sharpe, gross, unsmoothed | 1.33 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.23 / 1.23 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.38 / 1.38 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 66% / 11% / 4% |
| rank IC (1 session ahead), mean | 0.0014 |
| IC information ratio, annualised | 0.50 |
| IC t-stat (Newey-West, 10 lags) | 1.26 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0014 / 1.26 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.02 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.97 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.35 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.76 |
| Sharpe, net, traded one session later | 0.27 |
| Sharpe, net of the cost model ($100M) | -0.27 |
| annual return, net of 5 bps | 0.71% |
| daily turnover | 7.7% |
| cost-model cost a year | 2.22% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.13% / 0.80% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 96% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.33 | 1.00 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.33 | 1.00 |
| residual Sharpe after momentum and reversal | 1.23 | 0.83 |
| Sharpe, gross, returns clipped at ±30% | 1.38 | 1.04 |
| rank IC x 100 | 0.14 | 0.10 |
| IC t-stat | 1.26 | 0.89 |
| P&L t-stat, gross, unsmoothed | 3.02 | 2.64 |
| Sharpe, gross, best-net half-life | 0.97 | 0.78 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.35 | 0.32 |
| best-net half-life | 10 | 10 |
| style R² | 0.45 | 0.50 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.33 | **1.23** | -0.09 | 0.37 | 0.51 |
| unsmoothed (h0) | 1.33 | 1.23 | -0.09 | 0.37 | 0.51 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.28 | 0.32 | -0.02 | -0.12 | 0.07 | 0.28 | -0.39 | -0.33 | -0.07 | -0.33 | 0.20 | 0.26 | 0.18 | 0.18 | -0.07 | 0.45 | -0.12 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.76 | 1.33 | -1.53% | 3.95% | 31.3% |
| 2 | 0.18 | 1.26 | 0.35% | 1.81% | 14.4% |
| 5 | 0.34 | 1.12 | 0.65% | 1.26% | 10.0% |
| 10 | 0.35 | 0.97 | 0.71% | 0.98% | 7.7% |
| 20 | 0.23 | 0.70 | 0.49% | 0.77% | 6.1% |
| 40 | 0.08 | 0.44 | 0.19% | 0.63% | 5.0% |
| 60 | -0.02 | 0.29 | -0.06% | 0.57% | 4.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.14 | 0.12 | 0.15 | 0.12 | 0.12 | 0.12 | 0.08 | 0.05 | 0.06 | 0.03 | 0.02 | -0.07 | -0.07 | -0.07 | -0.08 | -0.06 | -0.07 | -0.09 | -0.11 | -0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.57 | 3.41 | 0.35 | 3.41 | 0.35 | 2.69 | 1.95 |
| 2013 | 0.10 | 0.83 | -3.14 | 0.83 | -3.14 | -0.16 | -1.13 |
| 2014 | 0.25 | 0.81 | -2.48 | 0.81 | -2.48 | 0.99 | 0.05 |
| 2015 | -0.27 | -0.28 | -3.29 | -0.28 | -3.29 | -1.40 | -2.26 |
| 2016 | 0.46 | 1.65 | -1.10 | 1.65 | -1.10 | 2.62 | 1.86 |
| 2017 | 0.10 | 0.00 | -3.70 | 0.00 | -3.70 | -0.52 | -1.45 |
| 2018 | -0.20 | 1.02 | -2.22 | 1.02 | -2.22 | -0.85 | -1.64 |
| 2019 | -0.02 | 0.73 | -2.21 | 0.73 | -2.21 | 1.86 | 1.05 |
| 2020 | 0.11 | 2.34 | 1.36 | 2.34 | 1.36 | 1.56 | 1.26 |
| 2021 | 0.28 | 2.13 | 0.36 | 2.13 | 0.36 | 2.04 | 1.39 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.33

- Top 1% of name-days: 66% of the gross P&L (11% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 1.38 (return a year 2.75% against 2.67%).
- Against the market: long side 1.25% a year (Sharpe 1.19), short side 1.43% (Sharpe 1.31; positive = its names lagged the market); long share 47%. Raw: long 9.13%, short -6.46%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 26% | 0.69% | 0.79 | 0.34 |
| mid | 44% | 1.17% | 1.22 | 0.33 |
| high | 30% | 0.81% | 0.86 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TGI@2004-01-02 | TGI | 0.033% | 1.2% | 2508 |
| CAKE@2004-01-02 | CAKE | 0.031% | 1.1% | 2515 |
| CD@2004-01-02 | CAR | 0.027% | 1.0% | 2510 |
| HRTX@2014-01-23 | HRTX | 0.027% | 1.0% | 1565 |
| BLUE@2013-06-19 | BLUE | -0.025% | -0.9% | 1810 |
| TEX@2004-01-02 | TEX | 0.024% | 0.9% | 2509 |
| WLL@2004-01-02 | WLL | -0.024% | -0.9% | 1881 |
| BOOT@2014-10-30 | BOOT | -0.024% | -0.9% | 1394 |
| MUR@2004-01-02 | MUR | 0.023% | 0.9% | 2507 |
| INSM@2004-01-02 | INSM | 0.023% | 0.8% | 1981 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00090 | 170.8% | 0.1536% | 0.6% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00103 | 145.0% | 0.1491% | 0.6% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00071 | 193.5% | -0.1382% | -0.5% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00097 | 130.4% | 0.1270% | 0.5% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00097 | 121.7% | 0.1182% | 0.4% |  |
| 2020-03-19 | UCO@2004-01-02 | AROC | -0.00171 | 66.2% | -0.1134% | -0.4% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00113 | 95.1% | -0.1075% | -0.4% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00082 | 130.0% | 0.1071% | 0.4% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00106 | 99.8% | 0.1058% | 0.4% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00095 | 108.0% | -0.1027% | -0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.03 | 0.21 | 0.15 |

## Trials

Trials in this window, every evaluation counted: **28,114**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
