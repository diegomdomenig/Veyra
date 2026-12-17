# r2_ps3_rev_open_to_open__loud

Catalogue main only where today's 09:30-15:30 dollar volume is at or above the median of its own norm (mirror of __quiet).

Family PS, catalogue idea PS3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.91** |
| Sharpe, gross, unsmoothed | 0.71 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.54 / 0.29 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.93 / 0.71 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 63% / 15% / 4% |
| rank IC (1 session ahead), mean | 0.0015 |
| IC information ratio, annualised | 0.55 |
| IC t-stat (Newey-West, 10 lags) | 1.56 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0023 / 1.67 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.91 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.47 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.13 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.83 |
| Sharpe, net, traded one session later | -0.22 |
| Sharpe, net of the cost model ($100M) | -0.87 |
| annual return, net of 5 bps | -0.44% |
| daily turnover | 14.7% |
| cost-model cost a year | 4.47% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.03% / 0.64% |
| beta to the equal-weighted market | 0.05 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.91 | 0.65 |
| best-gross half-life | 2 | 5 |
| Sharpe, gross, unsmoothed | 0.71 | 0.34 |
| residual Sharpe after momentum and reversal | 0.54 | 0.17 |
| Sharpe, gross, returns clipped at ±30% | 0.93 | 0.69 |
| rank IC x 100 | 0.15 | 0.17 |
| IC t-stat | 1.56 | 1.42 |
| P&L t-stat, gross, unsmoothed | 1.91 | 1.10 |
| Sharpe, gross, best-net half-life | 0.47 | 0.39 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.13 | -0.08 |
| best-net half-life | 40 | 40 |
| style R² | 0.71 | 0.69 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.91 | **0.54** | -0.02 | 0.79 | 0.79 |
| unsmoothed (h0) | 0.71 | 0.29 | 0.03 | 0.51 | 0.38 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.26 | 0.33 | -0.06 | -0.08 | 0.05 | 0.16 | -0.64 | -0.43 | -0.24 | -0.27 | 0.25 | 0.36 | 0.28 | 0.13 | -0.18 | 0.71 | -0.88 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -5.50 | 0.71 | -16.96% | 18.89% | 150.0% |
| 2 | -1.83 | 0.91 | -6.08% | 8.86% | 70.3% |
| 5 | -0.82 | 0.90 | -2.73% | 5.47% | 43.4% |
| 10 | -0.35 | 0.88 | -1.14% | 3.77% | 29.9% |
| 20 | -0.15 | 0.72 | -0.49% | 2.61% | 20.8% |
| 40 | -0.13 | 0.47 | -0.44% | 1.86% | 14.7% |
| 60 | -0.15 | 0.33 | -0.56% | 1.54% | 12.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.15 | 0.03 | 0.17 | -0.02 | -0.06 | 0.04 | -0.06 | 0.02 | -0.16 | 0.06 | 0.11 | 0.04 | 0.14 | -0.01 | -0.10 | 0.05 | 0.02 | -0.01 | -0.05 | 0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.55 | 2.83 | -2.37 | 3.19 | -6.87 | 2.25 | 1.35 |
| 2013 | 0.12 | 0.63 | -5.61 | 0.28 | -12.02 | -0.51 | -1.53 |
| 2014 | 0.26 | 0.10 | -3.78 | -1.04 | -10.13 | -0.53 | -1.29 |
| 2015 | 0.35 | 0.89 | -2.93 | 0.72 | -6.80 | -0.77 | -1.32 |
| 2016 | -0.09 | 0.77 | -3.47 | 0.52 | -7.57 | 1.81 | 0.93 |
| 2017 | 0.32 | 0.68 | -4.17 | 1.33 | -8.00 | -0.00 | -0.77 |
| 2018 | 0.41 | 1.89 | -2.49 | 1.97 | -6.93 | -0.25 | -0.99 |
| 2019 | -0.41 | -0.78 | -4.75 | -1.61 | -10.21 | 1.28 | 0.60 |
| 2020 | 0.25 | 2.07 | 0.84 | 1.62 | -1.42 | 0.80 | 0.49 |
| 2021 | -0.28 | 0.30 | -1.80 | 0.20 | -4.30 | 0.94 | 0.32 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.91

- Top 1% of name-days: 63% of the gross P&L (15% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 0.93 (return a year 3.01% against 3.02%).
- Against the market: long side 1.50% a year (Sharpe 0.92), short side 1.53% (Sharpe 0.76; positive = its names lagged the market); long share 50%. Raw: long 9.35%, short -6.32%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 23% | 0.68% | 0.55 | 0.33 |
| mid | 42% | 1.27% | 0.90 | 0.34 |
| high | 35% | 1.07% | 0.72 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PCR@2004-01-02 | TPC | 0.037% | 1.2% | 2517 |
| ARVN@2018-09-27 | ARVN | -0.035% | -1.2% | 437 |
| SAVE@2011-05-26 | SAVE | -0.034% | -1.1% | 2377 |
| AIMT@2015-08-06 |  | 0.032% | 1.1% | 909 |
| VECO@2004-01-02 | VECO | 0.032% | 1.0% | 2517 |
| ROLL@2005-08-10 | ROLL | 0.031% | 1.0% | 2517 |
| SUPN@2012-05-01 | SUPN | 0.031% | 1.0% | 1595 |
| CNC@2004-01-02 | CNC | 0.031% | 1.0% | 2517 |
| CLF@2004-01-02 | CLF | -0.031% | -1.0% | 2163 |
| CHRS@2014-11-06 | CHRS | 0.031% | 1.0% | 1456 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00193 | 171.6% | 0.3304% | 1.1% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00112 | 295.4% | 0.3302% | 1.1% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00211 | 99.8% | 0.2101% | 0.7% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00213 | 95.2% | -0.2031% | -0.7% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00202 | 95.1% | -0.1916% | -0.6% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | 0.00220 | 84.4% | 0.1853% | 0.6% |  |
| 2017-12-18 | BETR@2015-08-05 | BETR | -0.00241 | 71.6% | -0.1724% | -0.6% |  |
| 2016-12-20 | FRED@2004-01-02 | FRED | -0.00201 | 81.1% | -0.1632% | -0.5% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00190 | -84.5% | 0.1610% | 0.5% | yes |
| 2015-07-29 | RJET@2004-05-27 | RJET | 0.00292 | 52.9% | 0.1545% | 0.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.71

- Top 1% of name-days: 42% of the gross P&L (12% of the absolute contributions); top 10 names: 11%.
- Returns clipped at ±30%: gross Sharpe 0.71 (return a year 2.10% against 2.18%).
- Against the market: long side 0.99% a year (Sharpe 0.59), short side 1.19% (Sharpe 0.55; positive = its names lagged the market); long share 45%. Raw: long 8.85%, short -6.67%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 31% | 0.67% | 0.50 | 0.33 |
| mid | 43% | 0.94% | 0.66 | 0.34 |
| high | 26% | 0.56% | 0.40 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| WATT@2014-03-28 | WATT | 0.061% | 2.8% | 241 |
| SGEN@2004-01-02 | SGEN | -0.049% | -2.2% | 1267 |
| ACHC@2011-11-01 | ACHC | 0.043% | 2.0% | 1107 |
| LCI@2004-01-02 | LCI | 0.041% | 1.9% | 653 |
| AG@2010-12-15 | AG | 0.040% | 1.8% | 1076 |
| ROLL@2005-08-10 | ROLL | 0.039% | 1.8% | 1355 |
| LACO@2004-01-02 | GDEN | 0.039% | 1.8% | 243 |
| AMD@2004-01-02 | AMD | -0.039% | -1.8% | 849 |
| FLXN@2014-02-12 |  | 0.038% | 1.7% | 575 |
| PCR@2004-01-02 | TPC | 0.036% | 1.7% | 1237 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00189 | 168.1% | 0.3178% | 1.5% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00163 | 193.5% | 0.3153% | 1.4% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00171 | 171.6% | 0.2928% | 1.3% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00190 | 130.4% | -0.2476% | -1.1% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00213 | 99.8% | 0.2129% | 1.0% |  |
| 2020-03-19 | PCR@2004-01-02 | TPC | 0.00297 | 65.2% | 0.1934% | 0.9% |  |
| 2020-03-13 | EXTN@2015-11-04 | EXTN | -0.00342 | 55.7% | -0.1906% | -0.9% |  |
| 2021-12-27 | BBIO@2019-06-27 | BBIO | 0.00251 | -72.0% | -0.1810% | -0.8% |  |
| 2012-08-03 | NITE@2004-01-02 | KCG | 0.00314 | 57.0% | 0.1791% | 0.8% |  |
| 2017-03-20 | ESPR@2004-01-02 | ESPR | 0.00241 | 74.1% | 0.1789% | 0.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.05 | 0.13 | 0.28 |

## Trials

Trials in this window, every evaluation counted: **968**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
