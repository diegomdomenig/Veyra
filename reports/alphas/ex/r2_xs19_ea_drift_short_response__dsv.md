# r2_xs19_ea_drift_short_response__dsv

Catalogue (b): as main with AS from SH26's de-retailed short ratio dsv (Z_63 of dsv) over a .. a+2.

Family XS, catalogue idea XS19; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.44** |
| Sharpe, gross, unsmoothed | 0.02 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.16 / -0.31 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.52 / 0.12 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -121% / 15% / 5% |
| rank IC (1 session ahead), mean | 0.0024 |
| IC information ratio, annualised | 1.18 |
| IC t-stat (Newey-West, 10 lags) | 3.34 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0038 / 2.85 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.07 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.44 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.22 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.22 |
| Sharpe, net, traded one session later | 0.23 |
| Sharpe, net of the cost model ($100M) | 0.04 |
| annual return, net of 5 bps | 0.65% |
| daily turnover | 2.9% |
| cost-model cost a year | 0.90% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.36% / -0.11% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.44 | 0.28 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.02 | -0.02 |
| residual Sharpe after momentum and reversal | 0.16 | 0.26 |
| Sharpe, gross, returns clipped at ±30% | 0.52 | 0.34 |
| rank IC x 100 | 0.24 | 0.30 |
| IC t-stat | 3.34 | 3.70 |
| P&L t-stat, gross, unsmoothed | 0.07 | -0.08 |
| Sharpe, gross, best-net half-life | 0.44 | 0.28 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.22 | 0.11 |
| best-net half-life | 60 | 60 |
| style R² | 0.74 | 0.75 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.44 | **0.16** | 0.51 | 0.04 | 0.63 |
| unsmoothed (h0) | 0.02 | -0.31 | 0.45 | 0.03 | 0.39 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.10 | -0.19 | 0.16 | 0.03 | -0.03 | 0.05 | 0.71 | -0.07 | 0.44 | 0.14 | -0.41 | -0.41 | -0.22 | -0.29 | 0.52 | 0.74 | -0.20 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.91 | 0.02 | -2.97% | 2.79% | 22.2% |
| 2 | -0.44 | 0.19 | -1.40% | 1.77% | 14.0% |
| 5 | -0.22 | 0.27 | -0.63% | 1.18% | 9.3% |
| 10 | -0.04 | 0.32 | -0.11% | 0.77% | 6.1% |
| 20 | 0.09 | 0.37 | 0.26% | 0.54% | 4.2% |
| 40 | 0.19 | 0.41 | 0.54% | 0.41% | 3.3% |
| 60 | 0.22 | 0.44 | 0.65% | 0.36% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.24 | 0.25 | 0.26 | 0.28 | 0.29 | 0.31 | 0.29 | 0.33 | 0.31 | 0.30 | 0.27 | 0.24 | 0.25 | 0.25 | 0.26 | 0.27 | 0.26 | 0.26 | 0.28 | 0.29 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.18 | 0.47 | 0.15 | -0.48 | -1.88 | 0.47 | 0.15 |
| 2013 | 0.07 | -0.61 | -1.03 | -1.45 | -2.95 | -0.61 | -1.03 |
| 2014 | 0.29 | 1.28 | 0.84 | 0.18 | -1.39 | 1.28 | 0.84 |
| 2015 | 0.63 | 1.52 | 1.28 | 1.06 | 0.00 | 1.52 | 1.28 |
| 2016 | 0.01 | -1.34 | -1.55 | -1.50 | -2.58 | -1.34 | -1.55 |
| 2017 | 0.58 | 1.14 | 0.87 | 0.94 | -0.11 | 1.14 | 0.87 |
| 2018 | 0.30 | 1.21 | 0.92 | 0.79 | -0.50 | 1.21 | 0.92 |
| 2019 | 0.21 | -0.43 | -0.66 | -0.31 | -1.31 | -0.43 | -0.66 |
| 2020 | 0.01 | 0.70 | 0.58 | 0.28 | -0.22 | 0.70 | 0.58 |
| 2021 | 0.50 | 0.84 | 0.64 | 0.03 | -0.73 | 0.84 | 0.64 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.44

- Top 1% of name-days: -121% of the gross P&L (15% of the absolute contributions); top 10 names: 5%.
- Returns clipped at ±30%: gross Sharpe 0.52 (return a year 1.49% against 1.27%).
- Against the market: long side 1.36% a year (Sharpe 0.71), short side -0.11% (Sharpe -0.07; positive = its names lagged the market); long share 108%. Raw: long 9.23%, short -7.96%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 22% | 0.28% | 0.27 | 0.31 |
| mid | 49% | 0.62% | 0.47 | 0.34 |
| high | 29% | 0.36% | 0.23 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.086% | -6.8% | 2256 |
| DXCM@2005-04-14 | DXCM | 0.063% | 5.0% | 2429 |
| NVAX@2004-01-02 | NVAX | -0.061% | -4.8% | 916 |
| STRP@2013-08-01 |  | -0.054% | -4.3% | 555 |
| DVAX@2004-02-19 | DVAX | 0.053% | 4.2% | 982 |
| SGMS@2004-01-02 | SGMS | -0.051% | -4.0% | 2517 |
| Z@2011-07-20 | Z | 0.050% | 4.0% | 2362 |
| EPAM@2012-02-08 | EPAM | 0.048% | 3.8% | 2047 |
| TRUP@2014-07-18 | TRUP | 0.048% | 3.8% | 921 |
| EXPI@2018-05-21 | EXPI | 0.047% | 3.7% | 285 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00186 | 151.2% | -0.2806% | -2.2% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00088 | 295.4% | -0.2589% | -2.0% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00191 | 134.8% | -0.2571% | -2.0% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00227 | 108.0% | -0.2454% | -1.9% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.00297 | 68.6% | -0.2035% | -1.6% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00229 | 87.7% | -0.2012% | -1.6% |  |
| 2014-06-10 | RCPT@2013-05-09 | RCPT | 0.00487 | 36.8% | 0.1793% | 1.4% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00146 | 121.7% | -0.1781% | -1.4% |  |
| 2021-04-22 | OCGN@2019-09-30 | OCGN | -0.00415 | 42.9% | -0.1781% | -1.4% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00191 | 92.7% | -0.1768% | -1.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.02

- Top 1% of name-days: -2347% of the gross P&L (23% of the absolute contributions); top 10 names: -937%.
- Returns clipped at ±30%: gross Sharpe 0.12 (return a year 0.38% against 0.07%).
- Against the market: long side 0.98% a year (Sharpe 0.37), short side -0.96% (Sharpe -0.36; positive = its names lagged the market); long share 5513%. Raw: long 8.86%, short -8.79%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -84% | -0.06% | -0.04 | 0.30 |
| mid | -116% | -0.08% | -0.05 | 0.32 |
| high | 299% | 0.21% | 0.11 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STRP@2013-08-01 | STRP | -0.184% | -261.6% | 200 |
| GME@2004-01-02 | GME | -0.181% | -256.9% | 976 |
| MU@2004-01-02 | MU | -0.165% | -234.5% | 1202 |
| RECN@2004-01-02 | RGP | -0.131% | -186.4% | 1110 |
| ADBE@2004-01-02 | ADBE | 0.127% | 180.2% | 1201 |
| APPY@2007-08-28 | RIOT | -0.109% | -155.1% | 167 |
| PRGS@2004-01-02 | PRGS | -0.109% | -154.9% | 1200 |
| THO@2004-01-02 | THO | 0.096% | 135.7% | 1183 |
| DBRN@2004-01-02 | ASNA | -0.095% | -135.2% | 597 |
| JOYG@2004-01-02 |  | 0.093% | 131.4% | 652 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00860 | 151.2% | -1.3002% | -184.8% |  |
| 2020-01-13 | CVM@2004-01-02 | CVM | 0.03505 | 20.1% | 0.7028% | 99.9% |  |
| 2020-01-21 | CVM@2004-01-02 | CVM | 0.03014 | 22.9% | 0.6911% | 98.2% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00743 | 92.7% | -0.6885% | -97.9% |  |
| 2021-01-27 | CVM@2004-01-02 | CVM | -0.00942 | 72.5% | -0.6833% | -97.1% |  |
| 2013-10-09 | MW@2004-01-02 | MW | -0.02371 | 27.8% | -0.6586% | -93.6% |  |
| 2021-10-19 | RIMM@2004-01-02 | BB | -0.04441 | 14.1% | -0.6244% | -88.8% |  |
| 2014-09-29 | TIBX@2004-01-02 | TIBX | -0.02667 | 21.2% | -0.5659% | -80.4% |  |
| 2019-10-10 | BBBY@2004-01-02 | BBBY | -0.02619 | 21.6% | -0.5653% | -80.4% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00412 | 134.8% | -0.5558% | -79.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.16 | 0.21 | 0.39 |

## Trials

Trials in this window, every evaluation counted: **34,512**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
