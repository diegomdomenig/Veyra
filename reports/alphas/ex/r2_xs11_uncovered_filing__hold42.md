# r2_xs11_uncovered_filing__hold42

As main, held flat 42 sessions.

Family XS, catalogue idea XS11; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.28** |
| Sharpe, gross, unsmoothed | 0.25 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.36 / 0.37 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.25 / 0.27 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 38% / 24% / 10% |
| rank IC (1 session ahead), mean | 0.0006 |
| IC information ratio, annualised | 0.42 |
| IC t-stat (Newey-West, 10 lags) | 1.32 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0011 / 1.30 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.69 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.16 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.31 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.40 |
| Sharpe, net, traded one session later | -0.29 |
| Sharpe, net of the cost model ($100M) | -0.81 |
| annual return, net of 5 bps | -0.43% |
| daily turnover | 3.2% |
| cost-model cost a year | 1.10% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.12% / 0.11% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.28 | 0.27 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.25 | 0.18 |
| residual Sharpe after momentum and reversal | 0.36 | 0.42 |
| Sharpe, gross, returns clipped at ±30% | 0.25 | 0.24 |
| rank IC x 100 | 0.06 | 0.07 |
| IC t-stat | 1.32 | 1.44 |
| P&L t-stat, gross, unsmoothed | 0.69 | 0.52 |
| Sharpe, gross, best-net half-life | 0.16 | 0.23 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.31 | -0.19 |
| best-net half-life | 60 | 60 |
| style R² | 0.13 | 0.18 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.28 | **0.36** | 0.05 | -0.07 | 0.03 |
| unsmoothed (h0) | 0.25 | 0.37 | 0.04 | -0.10 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.07 | 0.03 | 0.01 | 0.02 | -0.05 | 0.31 | -0.04 | 0.05 | 0.16 | -0.10 | -0.07 | -0.05 | -0.09 | 0.09 | 0.13 | -0.47 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.61 | 0.25 | -1.20% | 1.43% | 11.4% |
| 2 | -0.40 | 0.28 | -0.76% | 1.04% | 8.3% |
| 5 | -0.39 | 0.23 | -0.71% | 0.87% | 6.9% |
| 10 | -0.37 | 0.21 | -0.63% | 0.73% | 5.8% |
| 20 | -0.35 | 0.19 | -0.54% | 0.58% | 4.6% |
| 40 | -0.34 | 0.15 | -0.49% | 0.45% | 3.6% |
| 60 | -0.31 | 0.16 | -0.43% | 0.40% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.06 | 0.07 | 0.03 | 0.02 | 0.02 | 0.03 | -0.01 | 0.00 | 0.01 | 0.01 | 0.02 | 0.00 | 0.02 | -0.00 | -0.00 | -0.01 | -0.02 | -0.01 | -0.02 | -0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.10 | -1.55 | -2.42 | -1.68 | -2.75 | 0.30 | -0.27 |
| 2013 | 0.04 | 0.69 | -0.15 | 0.43 | -0.64 | 0.31 | -0.27 |
| 2014 | -0.24 | 0.21 | -0.62 | 0.35 | -0.71 | -1.02 | -1.48 |
| 2015 | 0.36 | 2.35 | 1.64 | 2.33 | 1.44 | 0.70 | 0.23 |
| 2016 | 0.17 | 0.06 | -0.65 | 0.57 | -0.34 | -0.95 | -1.47 |
| 2017 | 0.25 | 0.63 | -0.09 | 0.34 | -0.53 | 0.54 | 0.05 |
| 2018 | -0.02 | 0.63 | -0.10 | 0.53 | -0.39 | 0.52 | 0.05 |
| 2019 | 0.10 | 0.33 | -0.37 | 0.28 | -0.61 | -0.66 | -1.15 |
| 2020 | 0.15 | 0.34 | -0.16 | 0.51 | -0.12 | 0.51 | 0.09 |
| 2021 | -0.13 | -0.87 | -1.45 | -1.24 | -1.98 | 1.06 | 0.66 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.28

- Top 1% of name-days: 38% of the gross P&L (24% of the absolute contributions); top 10 names: 10%.
- Returns clipped at ±30%: gross Sharpe 0.25 (return a year 0.46% against 0.54%).
- Against the market: long side -0.21% a year (Sharpe -0.16), short side 0.74% (Sharpe 0.50; positive = its names lagged the market); long share -41%. Raw: long 7.64%, short -7.11%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 11% | 0.06% | 0.05 | 0.34 |
| mid | 44% | 0.24% | 0.19 | 0.35 |
| high | 45% | 0.24% | 0.24 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RETA@2016-05-26 | RETA | 0.090% | 16.7% | 641 |
| MARA@2014-07-28 | MARA | -0.072% | -13.4% | 251 |
| LPSN@2004-01-02 | LPSN | 0.071% | 13.2% | 2037 |
| BCEI@2011-12-15 |  | 0.069% | 12.9% | 1525 |
| NVAX@2004-01-02 | NVAX | 0.066% | 12.3% | 920 |
| TMSTw@2014-06-19 | TMST | -0.058% | -10.9% | 1109 |
| ABH@2010-12-20 | RFP | -0.057% | -10.6% | 1175 |
| NXST@2004-01-02 | NXST | -0.055% | -10.3% | 2162 |
| RVNC@2014-02-06 | RVNC | -0.053% | -9.9% | 1479 |
| VOG@2011-03-01 | EOX | 0.052% | 9.8% | 98 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00158 | 281.1% | 0.4435% | 8.3% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00469 | 87.7% | -0.4117% | -7.7% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00134 | 295.4% | 0.3944% | 7.4% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00223 | 172.2% | -0.3844% | -7.2% |  |
| 2017-08-07 | ZYNE@2015-08-05 | ZYNE | -0.00627 | -55.7% | 0.3495% | 6.5% |  |
| 2019-10-15 | RETA@2016-05-26 | RETA | 0.00610 | 57.0% | 0.3476% | 6.5% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00290 | 112.4% | 0.3258% | 6.1% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | 0.00366 | 84.4% | 0.3085% | 5.8% |  |
| 2020-03-19 | DSW@2005-06-29 | DBI | 0.00345 | 85.2% | 0.2937% | 5.5% |  |
| 2020-03-13 | EXTN@2015-11-04 | EXTN | 0.00510 | 55.7% | 0.2840% | 5.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.25

- Top 1% of name-days: -36% of the gross P&L (13% of the absolute contributions); top 10 names: -21%.
- Returns clipped at ±30%: gross Sharpe 0.27 (return a year 0.50% against 0.49%).
- Against the market: long side -0.26% a year (Sharpe -0.18), short side 0.72% (Sharpe 0.47; positive = its names lagged the market); long share -57%. Raw: long 7.60%, short -7.11%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 17% | 0.08% | 0.06 | 0.34 |
| mid | 41% | 0.20% | 0.16 | 0.35 |
| high | 42% | 0.20% | 0.20 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RETA@2016-05-26 | RETA | 0.089% | 18.4% | 441 |
| MARA@2014-07-28 | MARA | -0.080% | -16.6% | 164 |
| BCEI@2011-12-15 | BCEI | 0.077% | 15.8% | 811 |
| ZGNX@2010-11-23 | ZGNX | -0.076% | -15.7% | 584 |
| LPSN@2004-01-02 | LPSN | 0.069% | 14.2% | 402 |
| NABI@2004-01-02 | VXRT | -0.065% | -13.5% | 206 |
| NVAX@2004-01-02 | NVAX | 0.065% | 13.5% | 276 |
| ABH@2010-12-20 | RFP | -0.062% | -12.7% | 573 |
| RVNC@2014-02-06 | RVNC | -0.060% | -12.3% | 673 |
| TMSTw@2014-06-19 | TMST | -0.057% | -11.8% | 375 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00443 | 172.2% | -0.7634% | -15.7% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00485 | 87.7% | -0.4258% | -8.8% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00148 | 281.1% | 0.4148% | 8.6% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00135 | 295.4% | 0.3989% | 8.2% |  |
| 2021-02-03 | NABI@2004-01-02 | VXRT | 0.00673 | -57.8% | -0.3886% | -8.0% |  |
| 2017-08-07 | ZYNE@2015-08-05 | ZYNE | -0.00645 | -55.7% | 0.3592% | 7.4% |  |
| 2019-10-15 | RETA@2016-05-26 | RETA | 0.00606 | 57.0% | 0.3453% | 7.1% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00290 | 112.4% | 0.3256% | 6.7% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | 0.00361 | 84.4% | 0.3043% | 6.3% |  |
| 2020-03-13 | EXTN@2015-11-04 | EXTN | 0.00534 | 55.7% | 0.2975% | 6.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.03 | 0.10 | 0.04 |

## Trials

Trials in this window, every evaluation counted: **17,852**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
