# r2_pm7_tug_resid_z__w63s0

rk(Zi) - rk(Zo) over the last 63 sessions, no skip (catalogue c).

Family PM, catalogue idea PM7; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.27** |
| Sharpe, gross, unsmoothed | -0.43 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.30 / -0.02 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.25 / -0.44 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 10% / 13% / 16% |
| rank IC (1 session ahead), mean | -0.0006 |
| IC information ratio, annualised | -0.24 |
| IC t-stat (Newey-West, 10 lags) | -0.72 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0006 / -0.72 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.20 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.27 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.09 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.09 |
| Sharpe, net, traded one session later | -0.08 |
| Sharpe, net of the cost model ($100M) | -0.43 |
| annual return, net of 5 bps | -0.15% |
| daily turnover | 2.8% |
| cost-model cost a year | 0.90% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.08% / 0.36% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.69.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.27 | -0.18 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.43 | -0.40 |
| residual Sharpe after momentum and reversal | 0.30 | -0.07 |
| Sharpe, gross, returns clipped at ±30% | 0.25 | -0.13 |
| rank IC x 100 | -0.06 | 0.06 |
| IC t-stat | -0.72 | 0.44 |
| P&L t-stat, gross, unsmoothed | -1.20 | -1.26 |
| Sharpe, gross, best-net half-life | 0.27 | -0.18 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.09 | -0.39 |
| best-net half-life | 60 | 60 |
| style R² | 0.19 | 0.60 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.27 | **0.30** | 0.11 | -0.07 | 0.12 |
| unsmoothed (h0) | -0.43 | -0.02 | -0.02 | -0.26 | 0.25 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.10 | -0.11 | -0.06 | 0.06 | -0.05 | -0.22 | 0.28 | 0.18 | 0.05 | 0.16 | -0.13 | -0.15 | -0.09 | -0.11 | -0.02 | 0.19 | 0.15 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.50 | -0.43 | -2.97% | 1.87% | 14.9% |
| 2 | -0.90 | -0.29 | -1.69% | 0.89% | 7.1% |
| 5 | -0.65 | -0.15 | -1.17% | 0.64% | 5.1% |
| 10 | -0.50 | -0.05 | -0.87% | 0.53% | 4.2% |
| 20 | -0.36 | 0.05 | -0.61% | 0.44% | 3.5% |
| 40 | -0.20 | 0.18 | -0.34% | 0.38% | 3.0% |
| 60 | -0.09 | 0.27 | -0.15% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.06 | -0.06 | -0.07 | -0.05 | -0.05 | -0.04 | -0.02 | 0.01 | 0.02 | 0.03 | 0.05 | 0.08 | 0.07 | 0.07 | 0.08 | 0.08 | 0.08 | 0.09 | 0.11 | 0.10 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.22 | 0.71 | 0.32 | -1.49 | -3.04 | 0.71 | 0.32 |
| 2013 | -0.20 | 0.90 | 0.36 | -0.83 | -2.98 | 0.90 | 0.36 |
| 2014 | -0.27 | 1.30 | 0.79 | 0.36 | -1.10 | 1.30 | 0.79 |
| 2015 | -0.07 | 0.47 | 0.04 | -0.41 | -1.94 | 0.47 | 0.04 |
| 2016 | -0.11 | 1.81 | 1.45 | 0.53 | -0.67 | 1.81 | 1.45 |
| 2017 | -0.32 | -0.56 | -1.00 | -1.10 | -2.69 | -0.56 | -1.00 |
| 2018 | 0.82 | 3.31 | 2.97 | 2.39 | 1.06 | 3.31 | 2.97 |
| 2019 | 0.25 | 0.38 | 0.02 | 0.29 | -1.15 | 0.38 | 0.02 |
| 2020 | -0.02 | -1.37 | -1.64 | -0.95 | -1.51 | -1.37 | -1.64 |
| 2021 | -0.48 | -2.65 | -3.02 | -2.33 | -3.34 | -2.65 | -3.02 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.27

- Top 1% of name-days: 10% of the gross P&L (13% of the absolute contributions); top 10 names: 16%.
- Returns clipped at ±30%: gross Sharpe 0.25 (return a year 0.40% against 0.45%).
- Against the market: long side 0.08% a year (Sharpe 0.09), short side 0.36% (Sharpe 0.41; positive = its names lagged the market); long share 19%. Raw: long 7.95%, short -7.50%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 61% | 0.27% | 0.31 | 0.36 |
| mid | 65% | 0.29% | 0.33 | 0.33 |
| high | -26% | -0.12% | -0.14 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TGH@2007-10-10 | TGH | 0.041% | 9.2% | 2517 |
| PBYI@2012-10-19 | PBYI | 0.035% | 7.9% | 1951 |
| FLGT@2016-09-29 | FLGT | -0.034% | -7.7% | 442 |
| RUBI@2014-04-02 | MGNI | -0.031% | -7.0% | 944 |
| UNFI@2004-01-02 | UNFI | 0.031% | 6.9% | 2517 |
| IPOA@2017-09-29 | SPCE | -0.031% | -6.9% | 545 |
| VET@2013-03-12 | VET | 0.030% | 6.8% | 335 |
| W@2014-10-02 | W | 0.030% | 6.8% | 1574 |
| BCEI@2011-12-15 |  | -0.029% | -6.6% | 1590 |
| SVU@2004-01-02 |  | 0.029% | 6.6% | 1220 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00174 | 171.6% | -0.2982% | -6.7% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00181 | 146.0% | -0.2646% | -5.9% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00088 | 295.4% | 0.2606% | 5.9% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | 0.00165 | 85.3% | 0.1404% | 3.2% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | -0.00123 | 109.7% | -0.1349% | -3.0% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00091 | 145.0% | -0.1316% | -3.0% |  |
| 2019-11-12 | SLDB@2018-01-26 | SLDB | 0.00177 | -74.4% | -0.1314% | -3.0% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00107 | 121.7% | -0.1296% | -2.9% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | -0.00139 | 91.1% | -0.1268% | -2.8% |  |
| 2015-08-18 | OMER@2009-10-08 | OMER | -0.00176 | 72.0% | -0.1266% | -2.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.43

- Top 1% of name-days: 60% of the gross P&L (12% of the absolute contributions); top 10 names: 19%.
- Returns clipped at ±30%: gross Sharpe -0.44 (return a year -0.85% against -0.85%).
- Against the market: long side -0.52% a year (Sharpe -0.50), short side -0.34% (Sharpe -0.31; positive = its names lagged the market); long share 61%. Raw: long 7.36%, short -8.20%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 57% | -0.48% | -0.47 | 0.35 |
| mid | 19% | -0.16% | -0.18 | 0.33 |
| high | 24% | -0.20% | -0.23 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PBYI@2012-10-19 | PBYI | 0.050% | -5.9% | 1951 |
| GME@2004-01-02 | GME | -0.039% | 4.6% | 2285 |
| CLB@2004-01-02 | CLB | -0.034% | 4.0% | 2517 |
| MUR@2004-01-02 | MUR | -0.028% | 3.3% | 2517 |
| FLGT@2016-09-29 | FLGT | -0.028% | 3.3% | 442 |
| AXK@2004-01-02 | AXDX | -0.027% | 3.2% | 1302 |
| TDSC@2004-01-02 | DDD | -0.027% | 3.2% | 2434 |
| CHUY@2012-07-24 | CHUY | -0.027% | 3.2% | 2120 |
| BWS@2004-01-02 | CAL | -0.025% | 3.0% | 2517 |
| SAM@2004-01-02 | SAM | 0.024% | -2.9% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00085 | 295.4% | 0.2514% | -3.0% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00127 | 171.6% | -0.2178% | 2.6% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00117 | 172.2% | -0.2016% | 2.4% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00126 | 145.0% | -0.1821% | 2.2% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00137 | 119.6% | -0.1636% | 1.9% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00088 | 170.8% | -0.1508% | 1.8% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00099 | 146.0% | -0.1441% | 1.7% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | 0.00126 | 96.0% | 0.1205% | -1.4% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00099 | 121.7% | -0.1200% | 1.4% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | -0.00139 | 84.4% | -0.1170% | 1.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.01 | -0.13 | -0.06 |

## Trials

Trials in this window, every evaluation counted: **17,474**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
