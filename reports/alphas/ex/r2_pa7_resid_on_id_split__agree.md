# r2_pa7_resid_on_id_split__agree

The intraday leg alone (5 sessions) only where the 5-session intraday and overnight residual sums have the same sign (gated).

Family PX-A, catalogue idea PA7; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.99** |
| Sharpe, gross, unsmoothed | 0.87 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.78 / 0.40 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 1.04 / 0.92 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 79% / 14% / -2% |
| rank IC (1 session ahead), mean | -0.0003 |
| IC information ratio, annualised | -0.11 |
| IC t-stat (Newey-West, 10 lags) | -0.28 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0005 / -0.37 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.01 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.71 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.10 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.30 |
| Sharpe, net, traded one session later | 0.01 |
| Sharpe, net of the cost model ($100M) | -0.67 |
| annual return, net of 5 bps | 0.27% |
| daily turnover | 11.6% |
| cost-model cost a year | 3.58% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.16% / 0.82% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.99 | 0.85 |
| best-gross half-life | 5 | 2 |
| Sharpe, gross, unsmoothed | 0.87 | 0.81 |
| residual Sharpe after momentum and reversal | 0.78 | 0.58 |
| Sharpe, gross, returns clipped at ±30% | 1.04 | 0.88 |
| rank IC x 100 | -0.03 | -0.03 |
| IC t-stat | -0.28 | -0.29 |
| P&L t-stat, gross, unsmoothed | 2.01 | 1.80 |
| Sharpe, gross, best-net half-life | 0.71 | 0.59 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.10 | 0.12 |
| best-net half-life | 20 | 20 |
| style R² | 0.59 | 0.65 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.99 | **0.78** | -0.13 | 0.51 | 0.57 |
| unsmoothed (h0) | 0.87 | 0.40 | -0.01 | 0.71 | 0.71 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.29 | 0.32 | -0.05 | -0.09 | 0.07 | 0.24 | -0.50 | -0.43 | -0.14 | -0.33 | 0.22 | 0.30 | 0.20 | 0.22 | -0.10 | 0.59 | -0.56 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.07 | 0.87 | -9.59% | 12.07% | 95.8% |
| 2 | -1.02 | 0.98 | -2.76% | 5.17% | 41.0% |
| 5 | -0.30 | 0.99 | -0.79% | 3.16% | 25.1% |
| 10 | 0.03 | 0.93 | 0.08% | 2.14% | 17.0% |
| 20 | 0.10 | 0.71 | 0.27% | 1.46% | 11.6% |
| 40 | 0.03 | 0.46 | 0.09% | 1.03% | 8.2% |
| 60 | -0.02 | 0.33 | -0.07% | 0.86% | 6.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.03 | 0.05 | 0.01 | -0.05 | -0.03 | -0.06 | 0.02 | -0.02 | 0.03 | 0.02 | 0.03 | -0.01 | -0.06 | -0.09 | -0.05 | -0.06 | -0.10 | -0.17 | -0.11 | -0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.25 | 1.94 | -0.18 | 2.56 | -4.37 | 2.15 | 1.30 |
| 2013 | 0.11 | -0.60 | -2.93 | 0.97 | -6.64 | -0.78 | -1.76 |
| 2014 | -0.11 | 1.70 | -0.22 | 0.27 | -5.60 | 1.27 | 0.30 |
| 2015 | -0.01 | 0.60 | -1.14 | 1.32 | -4.49 | -0.23 | -0.97 |
| 2016 | -0.34 | 1.62 | -0.29 | -0.09 | -5.46 | 2.04 | 1.17 |
| 2017 | 0.16 | 0.49 | -1.87 | 0.46 | -6.72 | 0.29 | -0.64 |
| 2018 | 0.14 | 0.86 | -1.06 | 1.70 | -4.50 | -0.38 | -1.15 |
| 2019 | -0.43 | 0.33 | -1.52 | -0.85 | -7.00 | 1.00 | 0.24 |
| 2020 | 0.10 | 1.49 | 0.92 | 1.67 | -0.05 | 0.96 | 0.66 |
| 2021 | -0.14 | 1.67 | 0.51 | 0.92 | -2.63 | 1.11 | 0.54 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.99

- Top 1% of name-days: 79% of the gross P&L (14% of the absolute contributions); top 10 names: -2%.
- Returns clipped at ±30%: gross Sharpe 1.04 (return a year 2.71% against 2.63%).
- Against the market: long side 1.51% a year (Sharpe 1.09), short side 1.11% (Sharpe 0.76; positive = its names lagged the market); long share 58%. Raw: long 9.39%, short -6.76%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 3% | 0.08% | 0.08 | 0.33 |
| mid | 48% | 1.26% | 1.09 | 0.34 |
| high | 49% | 1.28% | 0.99 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MED@2004-01-02 | MED | -0.035% | -1.3% | 2517 |
| INSM@2004-01-02 | INSM | 0.033% | 1.3% | 1992 |
| AIMT@2015-08-06 |  | 0.032% | 1.2% | 900 |
| INSP@2004-01-02 | BCOR | -0.032% | -1.2% | 2517 |
| GBX@2004-01-02 | GBX | 0.032% | 1.2% | 2517 |
| REGI@2012-01-19 | REGI | -0.030% | -1.1% | 2054 |
| MXWL@2004-01-02 | MXWL | -0.030% | -1.1% | 901 |
| ITCI@2014-01-31 | ITCI | -0.029% | -1.1% | 1553 |
| GLNG@2004-01-02 | GLNG | 0.029% | 1.1% | 2517 |
| TRGP@2010-12-07 | TRGP | -0.026% | -1.0% | 2475 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00196 | 171.6% | 0.3370% | 1.3% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00140 | 193.5% | -0.2706% | -1.0% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00233 | 112.4% | -0.2618% | -1.0% |  |
| 2020-09-08 | CRBP@2015-04-16 | CRBP | -0.00321 | -75.9% | 0.2434% | 0.9% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00116 | 168.1% | -0.1942% | -0.7% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00063 | 295.4% | -0.1852% | -0.7% |  |
| 2016-12-12 | OPHT@2013-09-25 | OPHT | -0.00207 | -86.4% | 0.1789% | 0.7% | yes |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00133 | 130.4% | 0.1740% | 0.7% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00157 | 108.0% | -0.1696% | -0.6% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | 0.00191 | 87.0% | 0.1662% | 0.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.87

- Top 1% of name-days: 68% of the gross P&L (12% of the absolute contributions); top 10 names: -6%.
- Returns clipped at ±30%: gross Sharpe 0.92 (return a year 2.80% against 2.73%).
- Against the market: long side 1.56% a year (Sharpe 0.92), short side 1.17% (Sharpe 0.67; positive = its names lagged the market); long share 57%. Raw: long 9.44%, short -6.71%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 1% | 0.02% | 0.02 | 0.33 |
| mid | 47% | 1.28% | 0.85 | 0.34 |
| high | 52% | 1.43% | 0.98 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| INSM@2004-01-02 | INSM | 0.059% | 2.2% | 911 |
| SGMS@2004-01-02 | SGMS | -0.048% | -1.8% | 1231 |
| MXWL@2004-01-02 | MXWL | -0.048% | -1.7% | 449 |
| GME@2004-01-02 | GME | -0.046% | -1.7% | 946 |
| CLF@2004-01-02 | CLF | -0.043% | -1.6% | 1000 |
| CJES@2011-07-29 | CJES | 0.041% | 1.5% | 346 |
| PRTA@2012-12-21 | PRTA | -0.039% | -1.4% | 869 |
| BAS@2005-12-09 | BAS | 0.039% | 1.4% | 596 |
| FRED@2004-01-02 | FRED | -0.039% | -1.4% | 646 |
| RRGB@2004-01-02 | RRGB | -0.038% | -1.4% | 1170 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00175 | 171.6% | 0.2995% | 1.1% |  |
| 2016-12-20 | FRED@2004-01-02 | FRED | -0.00345 | 81.1% | -0.2800% | -1.0% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00203 | 134.8% | -0.2733% | -1.0% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00234 | 112.4% | -0.2626% | -1.0% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00164 | 145.0% | 0.2377% | 0.9% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00179 | 119.6% | 0.2141% | 0.8% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00175 | 121.7% | 0.2124% | 0.8% |  |
| 2017-12-18 | BETR@2015-08-05 | BETR | -0.00276 | 71.6% | -0.1975% | -0.7% |  |
| 2013-10-21 | XTXI@2004-01-13 | XTXI | 0.00264 | 71.5% | 0.1883% | 0.7% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00222 | -84.5% | 0.1875% | 0.7% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.15 | -0.11 | 0.21 |

## Trials

Trials in this window, every evaluation counted: **21,800**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
