# r2_ps56_rev_gate_ac_lag__shrink

PS56 main with rho shrunk halfway to its industry median that day.

Family PS, catalogue idea PS56; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.43** |
| Sharpe, gross, unsmoothed | 0.29 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.44 / 0.35 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.45 / 0.31 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 49% / 13% / 17% |
| rank IC (1 session ahead), mean | 0.0006 |
| IC information ratio, annualised | 0.31 |
| IC t-stat (Newey-West, 10 lags) | 0.86 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0006 / 0.86 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.83 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.13 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.28 |
| Sharpe, net of 5 bps/side, best-gross half-life | -5.31 |
| Sharpe, net, traded one session later | -1.36 |
| Sharpe, net of the cost model ($100M) | -3.80 |
| annual return, net of 5 bps | -2.36% |
| daily turnover | 18.7% |
| cost-model cost a year | 7.05% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.17% / 0.08% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.43 | 0.21 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.29 | 0.09 |
| residual Sharpe after momentum and reversal | 0.44 | 0.26 |
| Sharpe, gross, returns clipped at ±30% | 0.45 | 0.24 |
| rank IC x 100 | 0.06 | 0.06 |
| IC t-stat | 0.86 | 0.65 |
| P&L t-stat, gross, unsmoothed | 0.83 | 0.29 |
| Sharpe, gross, best-net half-life | 0.13 | -0.07 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.28 | -1.25 |
| best-net half-life | 60 | 60 |
| style R² | 0.34 | 0.32 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.43 | **0.44** | -0.04 | 0.02 | 0.01 |
| unsmoothed (h0) | 0.29 | 0.35 | -0.01 | -0.03 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | 0.07 | -0.09 | 0.02 | 0.04 | 0.04 | -0.54 | -0.04 | -0.20 | -0.18 | 0.21 | 0.20 | 0.11 | 0.13 | -0.16 | 0.34 | -1.37 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -10.10 | 0.29 | -15.69% | 15.88% | 126.1% |
| 2 | -5.31 | 0.43 | -9.84% | 10.39% | 82.4% |
| 5 | -3.80 | 0.34 | -6.83% | 7.18% | 57.0% |
| 10 | -2.85 | 0.36 | -4.88% | 5.24% | 41.6% |
| 20 | -2.10 | 0.29 | -3.56% | 3.79% | 30.1% |
| 40 | -1.52 | 0.19 | -2.70% | 2.78% | 22.1% |
| 60 | -1.28 | 0.13 | -2.36% | 2.36% | 18.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.06 | 0.10 | 0.06 | -0.08 | -0.19 | -0.07 | -0.06 | -0.02 | -0.08 | -0.04 | 0.06 | 0.08 | 0.10 | 0.03 | -0.07 | 0.01 | -0.15 | 0.04 | 0.07 | 0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.38 | 3.27 | -7.28 | 2.36 | -15.47 | 1.85 | 0.21 |
| 2013 | 0.27 | 0.90 | -10.50 | 1.97 | -18.09 | 0.35 | -1.75 |
| 2014 | -0.07 | -0.63 | -10.11 | -1.20 | -18.40 | -0.20 | -2.10 |
| 2015 | -0.12 | 0.64 | -8.28 | -0.20 | -14.56 | -0.40 | -2.00 |
| 2016 | 0.10 | -0.48 | -8.71 | 0.42 | -13.02 | 0.29 | -1.56 |
| 2017 | -0.21 | -1.55 | -11.71 | -0.66 | -17.16 | -1.38 | -3.12 |
| 2018 | 0.27 | 1.81 | -7.52 | 2.75 | -13.65 | -0.65 | -2.43 |
| 2019 | -0.16 | -0.22 | -9.52 | -0.47 | -17.47 | 0.36 | -1.33 |
| 2020 | 0.28 | 0.56 | -1.91 | -0.02 | -4.49 | 0.12 | -0.68 |
| 2021 | -0.13 | 0.77 | -3.73 | 0.05 | -9.05 | 0.69 | -0.39 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.43

- Top 1% of name-days: 49% of the gross P&L (13% of the absolute contributions); top 10 names: 17%.
- Returns clipped at ±30%: gross Sharpe 0.45 (return a year 0.79% against 0.80%).
- Against the market: long side 0.56% a year (Sharpe 0.57), short side 0.25% (Sharpe 0.23; positive = its names lagged the market); long share 69%. Raw: long 8.43%, short -7.63%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 70% | 0.56% | 0.65 | 0.33 |
| mid | 18% | 0.14% | 0.15 | 0.33 |
| high | 11% | 0.09% | 0.11 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| VSTO@2015-02-10 | VSTO | 0.035% | 4.5% | 1491 |
| SLCA@2012-02-01 | SLCA | 0.033% | 4.2% | 1740 |
| GME@2004-01-02 | GME | 0.033% | 4.2% | 2285 |
| AIMT@2015-08-06 |  | -0.031% | -3.9% | 937 |
| CVNA@2017-04-28 | CVNA | 0.031% | 3.9% | 903 |
| ARIA@2004-01-02 |  | 0.030% | 3.8% | 1255 |
| NLNK@2011-11-11 | NLNK | 0.030% | 3.7% | 1049 |
| CTRN@2005-05-18 | CTRN | -0.027% | -3.4% | 2517 |
| EHTH@2006-10-13 | EHTH | -0.027% | -3.4% | 1824 |
| VRX@2004-01-02 | BHC | 0.027% | 3.4% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | 0.00236 | 134.8% | 0.3177% | 4.0% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00120 | 171.6% | -0.2052% | -2.6% |  |
| 2021-01-26 | GME@2004-01-02 | GME | 0.00220 | 92.7% | 0.2043% | 2.6% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00134 | 146.0% | -0.1960% | -2.5% |  |
| 2021-01-29 | GME@2004-01-02 | GME | 0.00253 | 67.9% | 0.1714% | 2.2% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00107 | 145.0% | 0.1548% | 1.9% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | -0.00175 | 84.4% | -0.1474% | -1.9% |  |
| 2015-10-29 | ZONA@2004-01-02 | RPRX | -0.00238 | -55.6% | 0.1320% | 1.7% |  |
| 2021-02-02 | GME@2004-01-02 | GME | 0.00214 | -60.0% | -0.1285% | -1.6% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00134 | 95.2% | 0.1279% | 1.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.29

- Top 1% of name-days: 17% of the gross P&L (11% of the absolute contributions); top 10 names: 16%.
- Returns clipped at ±30%: gross Sharpe 0.31 (return a year 0.45% against 0.45%).
- Against the market: long side 0.15% a year (Sharpe 0.18), short side 0.30% (Sharpe 0.34; positive = its names lagged the market); long share 33%. Raw: long 8.03%, short -7.58%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 79% | 0.35% | 0.47 | 0.33 |
| mid | 0% | 0.00% | 0.00 | 0.33 |
| high | 21% | 0.09% | 0.13 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.032% | 7.1% | 2285 |
| SLCA@2012-02-01 | SLCA | 0.031% | 7.0% | 1740 |
| ARIA@2004-01-02 |  | 0.030% | 6.7% | 1251 |
| CVNA@2017-04-28 | CVNA | 0.030% | 6.7% | 903 |
| STMP@2004-01-02 |  | -0.028% | -6.3% | 2458 |
| ZGNX@2010-11-23 | ZGNX | 0.027% | 6.0% | 1574 |
| DCPH@2017-09-28 | DCPH | -0.026% | -5.8% | 756 |
| TRGP@2010-12-07 | TRGP | -0.026% | -5.7% | 2517 |
| EGO@2004-01-02 | EGO | -0.025% | -5.6% | 1407 |
| LPI@2011-12-15 | LPI | 0.024% | 5.4% | 1597 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00084 | 230.9% | -0.1944% | -4.4% |  |
| 2021-01-26 | GME@2004-01-02 | GME | 0.00167 | 92.7% | 0.1550% | 3.5% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00114 | 134.8% | 0.1542% | 3.5% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00080 | 193.5% | -0.1538% | -3.4% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00093 | 145.0% | 0.1350% | 3.0% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00080 | 168.1% | 0.1345% | 3.0% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00083 | 146.0% | -0.1209% | -2.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00067 | 171.6% | -0.1152% | -2.6% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00066 | 172.2% | 0.1140% | 2.6% |  |
| 2021-02-02 | GME@2004-01-02 | GME | 0.00190 | -60.0% | -0.1138% | -2.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.05 | 0.01 | 0.09 |

## Trials

Trials in this window, every evaluation counted: **66,089**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
