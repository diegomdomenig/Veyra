# r2_ps31_ats_signed_move__ctrl

Control: plain reversal -sum 2^-j z over the same names and days.

Family PS, catalogue idea PS31; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.92** |
| Sharpe, gross, unsmoothed | 0.77 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.67 / 0.23 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.96 / 0.80 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 72% / 13% / -2% |
| rank IC (1 session ahead), mean | 0.0008 |
| IC information ratio, annualised | 0.19 |
| IC t-stat (Newey-West, 10 lags) | 0.53 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0008 / 0.53 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.97 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.60 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.04 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.86 |
| Sharpe, net, traded one session later | -0.11 |
| Sharpe, net of the cost model ($100M) | -0.96 |
| annual return, net of 5 bps | -0.17% |
| daily turnover | 19.4% |
| cost-model cost a year | 6.30% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.63% / 0.89% |
| beta to the equal-weighted market | 0.07 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.92 | 0.74 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.77 | 0.51 |
| residual Sharpe after momentum and reversal | 0.67 | 0.38 |
| Sharpe, gross, returns clipped at ±30% | 0.96 | 0.77 |
| rank IC x 100 | 0.08 | 0.17 |
| IC t-stat | 0.53 | 0.91 |
| P&L t-stat, gross, unsmoothed | 1.97 | 1.59 |
| Sharpe, gross, best-net half-life | 0.60 | 0.44 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.04 | -0.02 |
| best-net half-life | 20 | 20 |
| style R² | 0.66 | 0.64 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.92 | **0.67** | -0.04 | 0.98 | 0.92 |
| unsmoothed (h0) | 0.77 | 0.23 | -0.01 | 0.72 | 0.66 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.35 | 0.38 | 0.01 | -0.11 | 0.07 | 0.24 | -0.44 | -0.57 | -0.14 | -0.32 | 0.22 | 0.32 | 0.22 | 0.23 | -0.08 | 0.66 | -1.05 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.88 | 0.77 | -9.54% | 11.82% | 93.8% |
| 2 | -0.86 | 0.92 | -3.29% | 6.57% | 52.2% |
| 5 | -0.32 | 0.88 | -1.27% | 4.53% | 35.9% |
| 10 | -0.07 | 0.81 | -0.28% | 3.33% | 26.4% |
| 20 | -0.04 | 0.60 | -0.17% | 2.44% | 19.4% |
| 40 | -0.13 | 0.33 | -0.56% | 1.81% | 14.3% |
| 60 | -0.21 | 0.17 | -0.98% | 1.54% | 12.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.08 | 0.09 | 0.07 | -0.19 | -0.09 | 0.03 | -0.05 | -0.11 | -0.22 | -0.02 | 0.17 | 0.13 | 0.03 | -0.16 | -0.08 | 0.03 | 0.06 | 0.07 | -0.06 | -0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.75 | 2.87 | -1.02 | 3.60 | -4.04 | 2.51 | 1.50 |
| 2013 | 0.16 | 2.05 | -2.45 | 1.67 | -7.24 | 0.30 | -0.95 |
| 2014 | -0.25 | -0.19 | -2.92 | -1.08 | -6.92 | -0.60 | -1.41 |
| 2015 | 0.26 | 0.57 | -1.94 | 0.72 | -4.54 | -0.93 | -1.59 |
| 2016 | -0.38 | -0.14 | -2.88 | 0.29 | -4.96 | 1.21 | 0.29 |
| 2017 | 0.14 | 1.08 | -2.17 | 0.83 | -5.96 | 0.70 | -0.30 |
| 2018 | 0.45 | 1.63 | -1.54 | 2.06 | -3.91 | -0.06 | -1.00 |
| 2019 | -0.69 | -0.36 | -3.10 | -1.14 | -6.70 | 1.77 | 0.85 |
| 2020 | 0.73 | 2.10 | 1.34 | 1.95 | 0.37 | 1.00 | 0.71 |
| 2021 | -0.37 | 0.49 | -0.93 | -0.24 | -3.14 | 0.79 | 0.20 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.92

- Top 1% of name-days: 72% of the gross P&L (13% of the absolute contributions); top 10 names: -2%.
- Returns clipped at ±30%: gross Sharpe 0.96 (return a year 3.55% against 3.53%).
- Against the market: long side 1.98% a year (Sharpe 0.95), short side 1.55% (Sharpe 0.84; positive = its names lagged the market); long share 56%. Raw: long 9.85%, short -6.32%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 22% | 0.77% | 0.56 | 0.34 |
| mid | 42% | 1.50% | 0.98 | 0.34 |
| high | 36% | 1.26% | 0.80 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.051% | -1.4% | 2281 |
| AMC@2013-12-18 | AMC | -0.029% | -0.8% | 1487 |
| INSM@2004-01-02 | INSM | 0.029% | 0.8% | 2053 |
| IPOA@2017-09-29 | SPCE | -0.029% | -0.8% | 543 |
| SLCA@2012-02-01 | SLCA | 0.029% | 0.8% | 1736 |
| BZH@2004-01-02 | BZH | 0.029% | 0.8% | 2305 |
| CVI@2007-10-23 | CVI | -0.028% | -0.8% | 2517 |
| SGMS@2004-01-02 | SGMS | -0.027% | -0.8% | 2517 |
| GCO@2004-01-02 | GCO | 0.026% | 0.8% | 2517 |
| CWEI@2004-01-02 |  | -0.026% | -0.7% | 1340 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.00173 | 134.8% | -0.2329% | -0.7% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00075 | 281.1% | -0.2116% | -0.6% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00067 | 295.4% | 0.1986% | 0.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00105 | 171.6% | 0.1796% | 0.5% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00183 | 95.2% | -0.1743% | -0.5% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00121 | 140.1% | 0.1698% | 0.5% |  |
| 2021-02-02 | GME@2004-01-02 | GME | -0.00249 | -60.0% | 0.1491% | 0.4% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00102 | 145.0% | 0.1481% | 0.4% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00149 | 92.7% | -0.1386% | -0.4% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00119 | 112.4% | -0.1334% | -0.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.77

- Top 1% of name-days: 48% of the gross P&L (12% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 0.80 (return a year 2.55% against 2.53%).
- Against the market: long side 1.24% a year (Sharpe 0.70), short side 1.29% (Sharpe 0.79; positive = its names lagged the market); long share 49%. Raw: long 9.13%, short -6.59%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 37% | 0.94% | 0.75 | 0.34 |
| mid | 36% | 0.92% | 0.65 | 0.34 |
| high | 27% | 0.68% | 0.50 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.078% | -3.1% | 2281 |
| SLCA@2012-02-01 | SLCA | 0.028% | 1.1% | 1736 |
| CSTM@2013-05-23 | CSTM | 0.028% | 1.1% | 1696 |
| WATT@2014-03-28 | WATT | 0.027% | 1.1% | 667 |
| ICPT@2012-10-11 | ICPT | -0.026% | -1.0% | 2011 |
| GCO@2004-01-02 | GCO | 0.026% | 1.0% | 2517 |
| SAH@2004-01-02 | SAH | 0.025% | 1.0% | 2517 |
| QSII@2004-01-02 | NXGN | 0.025% | 1.0% | 2517 |
| HOLI@2008-08-01 | HOLI | 0.025% | 1.0% | 2390 |
| PBYI@2012-10-19 | PBYI | 0.024% | 0.9% | 1949 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00080 | 281.1% | -0.2244% | -0.9% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00090 | 230.9% | -0.2070% | -0.8% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00066 | 295.4% | 0.1962% | 0.8% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00099 | 193.5% | 0.1914% | 0.8% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00123 | 134.8% | -0.1656% | -0.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00094 | 171.6% | 0.1616% | 0.6% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00087 | 168.1% | 0.1463% | 0.6% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00100 | 145.0% | 0.1449% | 0.6% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00136 | 103.9% | -0.1411% | -0.6% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00125 | 95.2% | -0.1188% | -0.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.06 | 0.07 | 0.18 |

## Trials

Trials in this window, every evaluation counted: **27,022**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
