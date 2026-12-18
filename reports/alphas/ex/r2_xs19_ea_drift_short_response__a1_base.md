# r2_xs19_ea_drift_short_response__a1_base

Control for __a1: the plain surprise drift from a+1, decayed over 30 sessions.

Family XS, catalogue idea XS19; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.50** |
| Sharpe, gross, unsmoothed | 0.35 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.28 / 0.12 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.57 / 0.39 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -88% / 15% / 9% |
| rank IC (1 session ahead), mean | 0.0035 |
| IC information ratio, annualised | 1.59 |
| IC t-stat (Newey-West, 10 lags) | 4.66 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0060 / 4.70 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.14 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.50 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.30 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.30 |
| Sharpe, net, traded one session later | 0.30 |
| Sharpe, net of the cost model ($100M) | 0.12 |
| annual return, net of 5 bps | 0.88% |
| daily turnover | 2.8% |
| cost-model cost a year | 0.88% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.50% / -0.03% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.50 | 0.33 |
| best-gross half-life | 60 | 10 |
| Sharpe, gross, unsmoothed | 0.35 | 0.23 |
| residual Sharpe after momentum and reversal | 0.28 | 0.38 |
| Sharpe, gross, returns clipped at ±30% | 0.57 | 0.39 |
| rank IC x 100 | 0.35 | 0.39 |
| IC t-stat | 4.66 | 4.46 |
| P&L t-stat, gross, unsmoothed | 1.14 | 0.73 |
| Sharpe, gross, best-net half-life | 0.50 | 0.32 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.30 | 0.16 |
| best-net half-life | 60 | 60 |
| style R² | 0.73 | 0.74 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.50 | **0.28** | 0.51 | 0.04 | 0.61 |
| unsmoothed (h0) | 0.35 | 0.12 | 0.45 | 0.03 | 0.38 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.17 | 0.18 | 0.04 | -0.04 | 0.06 | 0.70 | -0.07 | 0.46 | 0.11 | -0.42 | -0.41 | -0.23 | -0.30 | 0.53 | 0.73 | -0.04 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.58 | 0.35 | -1.91% | 2.82% | 22.4% |
| 2 | -0.31 | 0.33 | -0.97% | 1.78% | 14.1% |
| 5 | -0.08 | 0.40 | -0.23% | 1.18% | 9.4% |
| 10 | 0.09 | 0.45 | 0.27% | 0.76% | 6.1% |
| 20 | 0.21 | 0.47 | 0.59% | 0.52% | 4.1% |
| 40 | 0.27 | 0.49 | 0.80% | 0.40% | 3.2% |
| 60 | 0.30 | 0.50 | 0.88% | 0.36% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.35 | 0.34 | 0.32 | 0.31 | 0.34 | 0.35 | 0.39 | 0.38 | 0.33 | 0.34 | 0.32 | 0.34 | 0.33 | 0.30 | 0.30 | 0.28 | 0.31 | 0.28 | 0.26 | 0.27 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.00 | 0.56 | 0.25 | 0.55 | -0.85 | 0.56 | 0.25 |
| 2013 | -0.06 | -1.11 | -1.54 | -1.13 | -2.79 | -1.11 | -1.54 |
| 2014 | 0.31 | 1.68 | 1.23 | -0.46 | -2.16 | 1.68 | 1.23 |
| 2015 | 0.55 | 1.67 | 1.44 | 1.11 | 0.09 | 1.67 | 1.44 |
| 2016 | 0.23 | -1.43 | -1.64 | -1.29 | -2.40 | -1.43 | -1.64 |
| 2017 | 0.89 | 1.38 | 1.11 | 1.80 | 0.84 | 1.38 | 1.11 |
| 2018 | 0.58 | 1.59 | 1.31 | 1.61 | 0.16 | 1.59 | 1.31 |
| 2019 | 0.37 | -0.44 | -0.66 | -0.30 | -1.30 | -0.44 | -0.66 |
| 2020 | -0.00 | 0.78 | 0.66 | 0.09 | -0.41 | 0.78 | 0.66 |
| 2021 | 0.60 | 0.81 | 0.63 | 1.18 | 0.39 | 0.81 | 0.63 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.50

- Top 1% of name-days: -88% of the gross P&L (15% of the absolute contributions); top 10 names: 9%.
- Returns clipped at ±30%: gross Sharpe 0.57 (return a year 1.66% against 1.48%).
- Against the market: long side 1.50% a year (Sharpe 0.73), short side -0.03% (Sharpe -0.02; positive = its names lagged the market); long share 102%. Raw: long 9.37%, short -7.89%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 25% | 0.37% | 0.37 | 0.30 |
| mid | 53% | 0.79% | 0.58 | 0.34 |
| high | 22% | 0.32% | 0.20 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.102% | -6.9% | 2258 |
| NVAX@2004-01-02 | NVAX | -0.070% | -4.7% | 922 |
| DXCM@2005-04-14 | DXCM | 0.061% | 4.1% | 2431 |
| STRP@2013-08-01 |  | -0.054% | -3.6% | 557 |
| DVAX@2004-02-19 | DVAX | 0.052% | 3.5% | 990 |
| EPAM@2012-02-08 | EPAM | 0.050% | 3.4% | 2049 |
| FTNT@2009-11-18 | FTNT | 0.048% | 3.2% | 2373 |
| VEEV@2013-10-16 | VEEV | 0.047% | 3.2% | 1785 |
| SQ@2015-11-19 | SQ | 0.047% | 3.2% | 1173 |
| HUBS@2014-10-09 | HUBS | 0.047% | 3.1% | 1548 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.00228 | 134.8% | -0.3077% | -2.1% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00173 | 151.2% | -0.2620% | -1.8% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.00359 | 68.6% | -0.2465% | -1.7% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00224 | 98.0% | 0.2196% | 1.5% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00231 | 92.7% | -0.2142% | -1.4% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00192 | 108.0% | -0.2077% | -1.4% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00242 | -84.5% | 0.2043% | 1.4% | yes |
| 2014-06-10 | RCPT@2013-05-09 | RCPT | 0.00503 | 36.8% | 0.1850% | 1.2% |  |
| 2020-11-06 | VTUS@2010-12-17 | ASMB | 0.00263 | -69.4% | -0.1823% | -1.2% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00174 | 103.9% | -0.1813% | -1.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.35

- Top 1% of name-days: -60% of the gross P&L (22% of the absolute contributions); top 10 names: -39%.
- Returns clipped at ±30%: gross Sharpe 0.39 (return a year 1.25% against 1.16%).
- Against the market: long side 1.28% a year (Sharpe 0.45), short side -0.17% (Sharpe -0.07; positive = its names lagged the market); long share 115%. Raw: long 9.17%, short -8.01%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 53% | 0.61% | 0.38 | 0.30 |
| mid | 1% | 0.01% | 0.00 | 0.33 |
| high | 47% | 0.54% | 0.29 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STRP@2013-08-01 | STRP | -0.206% | -17.8% | 200 |
| ADBE@2004-01-02 | ADBE | 0.118% | 10.2% | 1201 |
| ACIA@2016-05-13 | ACIA | 0.116% | 10.0% | 480 |
| JBL@2004-01-02 | JBL | 0.109% | 9.4% | 1204 |
| ZS@2018-03-16 | ZS | -0.106% | -9.2% | 320 |
| CMTL@2004-01-02 | CMTL | -0.101% | -8.7% | 1200 |
| APPY@2007-08-28 | RIOT | -0.100% | -8.6% | 171 |
| GME@2004-01-02 | GME | -0.097% | -8.4% | 976 |
| ORCL@2004-01-02 | ORCL | -0.090% | -7.8% | 1208 |
| PRGS@2004-01-02 | PRGS | -0.089% | -7.7% | 1200 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00980 | 151.2% | -1.4817% | -12.8% |  |
| 2021-01-14 | ACIA@2016-05-13 | ACIA | 0.03642 | 31.5% | 1.1455% | 9.9% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00494 | 168.1% | 0.8303% | 7.2% |  |
| 2021-10-19 | RIMM@2004-01-02 | BB | -0.04613 | 14.1% | -0.6485% | -5.6% |  |
| 2014-09-29 | TIBX@2004-01-02 | TIBX | -0.02888 | 21.2% | -0.6129% | -5.3% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00547 | 98.0% | 0.5364% | 4.6% |  |
| 2021-01-27 | CVM@2004-01-02 | CVM | -0.00739 | 72.5% | -0.5362% | -4.6% |  |
| 2020-01-13 | CVM@2004-01-02 | CVM | 0.02645 | 20.1% | 0.5304% | 4.6% |  |
| 2015-01-07 | AMBA@2012-10-10 | AMBA | 0.03674 | 13.5% | 0.4946% | 4.3% |  |
| 2019-10-10 | BBBY@2004-01-02 | BBBY | -0.02148 | 21.6% | -0.4635% | -4.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.24 | 0.34 | 0.49 |

## Trials

Trials in this window, every evaluation counted: **34,666**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
