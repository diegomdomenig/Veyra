# r2_pa3_voltime_resid_s__tri_lo

The same over light-volume days only (dv at or below its 10-session mean): do light moves revert?.

Family PX-A, catalogue idea PA3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **1.08** |
| Sharpe, gross, unsmoothed | 1.00 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.94 / 0.80 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 1.17 / 1.06 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 40% / 12% / -2% |
| rank IC (1 session ahead), mean | 0.0002 |
| IC information ratio, annualised | 0.12 |
| IC t-stat (Newey-West, 10 lags) | 0.35 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0002 / 0.35 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.69 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.80 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.17 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.19 |
| Sharpe, net, traded one session later | 0.14 |
| Sharpe, net of the cost model ($100M) | -0.57 |
| annual return, net of 5 bps | 0.26% |
| daily turnover | 6.0% |
| cost-model cost a year | 1.93% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.61% / 0.68% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.08 | 1.25 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 1.00 | 1.09 |
| residual Sharpe after momentum and reversal | 0.94 | 1.24 |
| Sharpe, gross, returns clipped at ±30% | 1.17 | 1.34 |
| rank IC x 100 | 0.02 | 0.04 |
| IC t-stat | 0.35 | 0.57 |
| P&L t-stat, gross, unsmoothed | 2.69 | 3.06 |
| Sharpe, gross, best-net half-life | 0.80 | 0.94 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.17 | 0.29 |
| best-net half-life | 60 | 40 |
| style R² | 0.28 | 0.26 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 1.08 | **0.94** | -0.04 | 0.12 | 0.15 |
| unsmoothed (h0) | 1.00 | 0.80 | -0.02 | 0.14 | 0.15 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.17 | 0.23 | -0.09 | -0.05 | 0.05 | 0.01 | -0.43 | -0.18 | -0.16 | -0.19 | 0.14 | 0.24 | 0.21 | 0.10 | -0.17 | 0.28 | 0.10 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.22 | 1.00 | -2.93% | 4.00% | 31.7% |
| 2 | -0.61 | 1.07 | -0.78% | 1.89% | 15.0% |
| 5 | -0.19 | 1.08 | -0.24% | 1.37% | 10.9% |
| 10 | -0.03 | 1.02 | -0.04% | 1.13% | 9.0% |
| 20 | 0.09 | 0.97 | 0.12% | 0.96% | 7.6% |
| 40 | 0.16 | 0.89 | 0.24% | 0.83% | 6.6% |
| 60 | 0.17 | 0.80 | 0.26% | 0.76% | 6.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.02 | 0.07 | 0.11 | 0.12 | 0.12 | 0.10 | 0.10 | 0.09 | 0.09 | 0.11 | 0.11 | 0.08 | 0.09 | 0.05 | 0.08 | 0.07 | 0.05 | 0.01 | 0.02 | 0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.24 | 1.26 | -0.35 | 0.34 | -4.02 | 1.76 | 0.98 |
| 2013 | 0.37 | 2.00 | -0.02 | 2.52 | -2.80 | -0.65 | -1.60 |
| 2014 | 0.22 | 1.00 | -0.66 | 1.81 | -2.96 | -0.55 | -1.24 |
| 2015 | 0.07 | 0.29 | -1.40 | 0.93 | -3.57 | -1.03 | -1.74 |
| 2016 | -0.22 | 0.62 | -0.80 | -0.73 | -4.48 | 2.32 | 1.56 |
| 2017 | 0.08 | 2.96 | 1.13 | 2.85 | -2.51 | 2.87 | 1.99 |
| 2018 | 0.13 | 1.29 | -0.23 | 2.12 | -1.76 | -0.72 | -1.48 |
| 2019 | -0.25 | -0.02 | -1.53 | -0.31 | -4.47 | 0.35 | -0.35 |
| 2020 | 0.02 | 0.85 | 0.19 | 0.58 | -0.96 | 1.64 | 1.27 |
| 2021 | 0.04 | 1.98 | 0.86 | 2.23 | -0.67 | 1.61 | 1.02 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 1.08

- Top 1% of name-days: 40% of the gross P&L (12% of the absolute contributions); top 10 names: -2%.
- Returns clipped at ±30%: gross Sharpe 1.17 (return a year 1.44% against 1.38%).
- Against the market: long side 0.78% a year (Sharpe 1.08), short side 0.60% (Sharpe 0.87; positive = its names lagged the market); long share 57%. Raw: long 8.63%, short -7.25%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 55% | 0.75% | 1.00 | 0.34 |
| mid | 38% | 0.52% | 0.71 | 0.33 |
| high | 8% | 0.10% | 0.16 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PRTA@2012-12-21 | PRTA | -0.039% | -2.8% | 1932 |
| ICPT@2004-01-02 | ICPT | -0.036% | -2.6% | 2014 |
| MUR@2004-01-02 | MUR | 0.036% | 2.6% | 2517 |
| MGNX@2013-10-10 | MGNX | -0.032% | -2.4% | 1513 |
| WATT@2014-03-28 | WATT | 0.029% | 2.1% | 669 |
| STRP@2013-08-01 |  | -0.027% | -2.0% | 565 |
| GEB@2004-01-02 | INO | -0.026% | -1.9% | 1305 |
| SMTC@2004-01-02 | SMTC | 0.025% | 1.8% | 2517 |
| LEAP@2005-06-29 |  | 0.024% | 1.7% | 564 |
| CSIQ@2006-11-09 | CSIQ | 0.024% | 1.7% | 2142 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00117 | 171.6% | 0.2007% | 1.5% |  |
| 2014-01-09 | ICPT@2004-01-02 | ICPT | -0.00070 | 281.1% | -0.1976% | -1.4% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00083 | 230.9% | -0.1919% | -1.4% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00098 | 168.1% | 0.1652% | 1.2% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00111 | 146.0% | 0.1614% | 1.2% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00082 | 193.5% | -0.1595% | -1.2% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00095 | 151.2% | -0.1437% | -1.0% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00114 | 112.4% | 0.1278% | 0.9% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00123 | 96.0% | -0.1185% | -0.9% |  |
| 2021-08-23 | TRIL@2014-12-19 | TRIL | 0.00061 | 188.8% | 0.1143% | 0.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.00

- Top 1% of name-days: 52% of the gross P&L (11% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe 1.06 (return a year 1.35% against 1.32%).
- Against the market: long side 0.74% a year (Sharpe 0.96), short side 0.58% (Sharpe 0.86; positive = its names lagged the market); long share 56%. Raw: long 8.59%, short -7.27%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 45% | 0.60% | 0.80 | 0.34 |
| mid | 42% | 0.55% | 0.76 | 0.33 |
| high | 13% | 0.17% | 0.25 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PRTA@2012-12-21 | PRTA | -0.034% | -2.5% | 1932 |
| GEB@2004-01-02 | INO | -0.033% | -2.5% | 1305 |
| SM@2004-01-02 | SM | -0.029% | -2.2% | 2307 |
| CSIQ@2006-11-09 | CSIQ | 0.029% | 2.2% | 2142 |
| ICPT@2004-01-02 | ICPT | -0.028% | -2.2% | 2009 |
| PBYI@2012-10-19 | PBYI | 0.027% | 2.1% | 1972 |
| BZH@2004-01-02 | BZH | 0.026% | 2.0% | 2307 |
| W@2014-10-02 | W | -0.025% | -1.9% | 1574 |
| WRLD@2004-01-02 | WRLD | 0.025% | 1.9% | 2475 |
| MUR@2004-01-02 | MUR | 0.023% | 1.7% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2004-01-02 | ICPT | -0.00060 | 281.1% | -0.1684% | -1.3% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00112 | 146.0% | 0.1635% | 1.2% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00055 | 295.4% | 0.1628% | 1.2% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00088 | 171.6% | 0.1517% | 1.2% |  |
| 2021-08-23 | TRIL@2014-12-19 | TRIL | 0.00079 | 188.8% | 0.1487% | 1.1% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00086 | 168.1% | 0.1453% | 1.1% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00096 | 151.2% | -0.1452% | -1.1% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00062 | 193.5% | -0.1193% | -0.9% |  |
| 2020-03-19 | PLAY@2014-10-10 | PLAY | 0.00137 | 76.6% | 0.1049% | 0.8% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00106 | 96.0% | -0.1013% | -0.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.00 | 0.07 | -0.03 |

## Trials

Trials in this window, every evaluation counted: **2,872**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
