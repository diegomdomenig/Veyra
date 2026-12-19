# r2_fq90_profit_threshold_cross__fcf_n4_h21

Free-cash-flow crossing, streak 4, decay h = 21 sessions (held 63).

Family FU-Q, catalogue idea FQ90; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.07** |
| Sharpe, gross, unsmoothed | 1.07 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.99 / 0.99 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.02 / 1.02 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 19% / 46% / 9% |
| rank IC (1 session ahead), mean | 0.0011 |
| IC information ratio, annualised | 0.22 |
| IC t-stat (Newey-West, 10 lags) | 0.71 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 97% |
| event IC (scored names only), mean / t-stat | 0.0094 / 3.16 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.62 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 1.07 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.69 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.69 |
| Sharpe, net, traded one session later | 0.31 |
| Sharpe, net of the cost model ($100M) | -0.62 |
| annual return, net of 5 bps | 2.22% |
| daily turnover | 8.0% |
| cost-model cost a year | 5.27% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.14% / 2.34% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.07 | 0.82 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.07 | 0.82 |
| residual Sharpe after momentum and reversal | 0.99 | 0.82 |
| Sharpe, gross, returns clipped at ±30% | 1.02 | 0.78 |
| rank IC x 100 | 0.11 | 0.09 |
| IC t-stat | 0.71 | 0.61 |
| P&L t-stat, gross, unsmoothed | 3.62 | 2.81 |
| Sharpe, gross, best-net half-life | 1.07 | 0.82 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.69 | 0.51 |
| best-net half-life | 0 | 0 |
| style R² | 0.14 | 0.19 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.07 | **0.99** | 0.24 | 0.01 | 0.11 |
| unsmoothed (h0) | 1.07 | 0.99 | 0.24 | 0.01 | 0.11 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.14 | 0.09 | -0.02 | 0.00 | -0.03 | 0.30 | -0.04 | 0.02 | 0.08 | -0.13 | -0.13 | -0.07 | -0.11 | 0.19 | 0.14 | 0.71 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.69 | 1.07 | 2.22% | 1.00% | 8.0% |
| 2 | 0.49 | 0.79 | 1.59% | 0.75% | 5.9% |
| 5 | 0.41 | 0.68 | 1.32% | 0.62% | 4.9% |
| 10 | 0.32 | 0.58 | 1.03% | 0.55% | 4.4% |
| 20 | 0.28 | 0.52 | 0.83% | 0.48% | 3.8% |
| 40 | 0.19 | 0.44 | 0.52% | 0.41% | 3.3% |
| 60 | 0.12 | 0.37 | 0.30% | 0.38% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.11 | 0.08 | 0.05 | 0.05 | 0.04 | 0.07 | 0.05 | 0.02 | 0.02 | -0.04 | -0.09 | -0.09 | -0.08 | -0.09 | -0.06 | -0.10 | -0.06 | -0.06 | -0.02 | 0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.53 | 1.75 | 1.33 | 1.75 | 1.33 | 1.75 | 1.33 |
| 2013 | -0.05 | 3.13 | 2.66 | 3.13 | 2.66 | 3.13 | 2.66 |
| 2014 | -0.25 | 2.01 | 1.55 | 2.01 | 1.55 | 2.01 | 1.55 |
| 2015 | 0.15 | 1.34 | 0.91 | 1.34 | 0.91 | 1.34 | 0.91 |
| 2016 | 0.68 | 0.36 | -0.05 | 0.36 | -0.05 | 0.36 | -0.05 |
| 2017 | -0.00 | 1.20 | 0.77 | 1.20 | 0.77 | 1.20 | 0.77 |
| 2018 | -0.37 | 2.15 | 1.73 | 2.15 | 1.73 | 2.15 | 1.73 |
| 2019 | 0.26 | 0.57 | 0.24 | 0.57 | 0.24 | 0.57 | 0.24 |
| 2020 | -0.12 | -0.77 | -1.04 | -0.77 | -1.04 | -0.77 | -1.04 |
| 2021 | 1.35 | 1.17 | 0.75 | 1.17 | 0.75 | 1.17 | 0.75 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.07

- Top 1% of name-days: 19% of the gross P&L (46% of the absolute contributions); top 10 names: 9%.
- Returns clipped at ±30%: gross Sharpe 1.02 (return a year 3.24% against 3.47%).
- Against the market: long side 1.14% a year (Sharpe 0.49), short side 2.34% (Sharpe 0.81; positive = its names lagged the market); long share 33%. Raw: long 8.04%, short -4.57%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 74% | 2.57% | 1.16 | 0.37 |
| mid | 24% | 0.84% | 0.40 | 0.32 |
| high | 2% | 0.06% | 0.04 | 0.29 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CWEI@2004-01-02 |  | 0.179% | 5.2% | 1302 |
| X@2004-01-02 | X | 0.138% | 4.0% | 2460 |
| OII@2004-01-02 | OII | -0.132% | -3.8% | 2024 |
| CCw@2015-06-19 | CC | 0.131% | 3.8% | 1357 |
| ATW@2004-01-02 |  | -0.130% | -3.8% | 1431 |
| LPSN@2004-01-02 | LPSN | 0.123% | 3.5% | 2460 |
| CLDR@2017-04-28 |  | -0.122% | -3.5% | 871 |
| EDMC@2009-10-02 | EDMC | 0.117% | 3.4% | 136 |
| AR@2013-10-10 | AR | 0.116% | 3.4% | 1434 |
| YELL@2004-01-02 | YRCW | -0.112% | -3.2% | 1355 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00948 | -87.3% | 0.8276% | 2.4% | yes |
| 2019-08-15 | PVTL@2018-04-20 | PVTL | 0.00990 | 68.7% | 0.6799% | 2.0% |  |
| 2020-03-19 | ANK@2004-01-02 | ATNI | 0.01080 | 62.9% | 0.6795% | 2.0% |  |
| 2012-05-07 | VRTX@2004-01-02 | VRTX | 0.01184 | 55.4% | 0.6555% | 1.9% |  |
| 2012-07-30 | SGR@2004-01-02 | SHAW | -0.01173 | 55.5% | -0.6507% | -1.9% |  |
| 2020-03-16 | GCA@2005-09-23 | EVRI | -0.01016 | -60.5% | 0.6150% | 1.8% |  |
| 2017-11-07 | TRUE@2014-05-16 | TRUE | 0.01740 | -35.3% | -0.6134% | -1.8% |  |
| 2019-11-07 | VSTO@2015-02-10 | VSTO | -0.01909 | 31.2% | -0.5947% | -1.7% |  |
| 2018-02-09 | WAIR@2011-07-28 | WAIR | -0.02144 | 27.5% | -0.5892% | -1.7% |  |
| 2020-01-31 | ADNT@2016-10-31 | ADNT | -0.01745 | 33.1% | -0.5772% | -1.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.19 | 0.22 | 0.01 |

## Trials

Trials in this window, every evaluation counted: **91,569**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
