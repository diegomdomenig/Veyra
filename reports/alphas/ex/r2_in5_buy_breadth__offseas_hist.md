# r2_in5_buy_breadth__offseas_hist

IN5: how many insiders are buying. NB = distinct officers and directors (people) with a discretionary open-market purchase owner-day of at least $10,000 (IN1's EV_BUY: code P, no 10b5-1 flag, priced within 20% of the close) known in the last W sessions, CEO, CFO, COO, president or chair counted twice; ROSTER = officers and directors with a Form 3/4/5 known in the 400 days up to t; control for the season: -(mean NB of the windows ending 126, 378 and 630 sessions before) where NB = 0, else 0; W = 30 sessions.

Family IN, catalogue idea IN5; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.61** |
| Sharpe, gross, unsmoothed | 0.53 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.57 / 0.48 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.65 / 0.60 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -143% / 16% / -21% |
| rank IC (1 session ahead), mean | -0.0014 |
| IC information ratio, annualised | -0.38 |
| IC t-stat (Newey-West, 10 lags) | -1.29 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 84% |
| event IC (scored names only), mean / t-stat | -0.0017 / -0.83 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.82 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.32 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.14 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.32 |
| Sharpe, net, traded one session later | -0.14 |
| Sharpe, net of the cost model ($100M) | -0.62 |
| annual return, net of 5 bps | -0.19% |
| daily turnover | 2.9% |
| cost-model cost a year | 0.99% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.23% / 0.19% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.64.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.61 | 0.45 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.53 | 0.37 |
| residual Sharpe after momentum and reversal | 0.57 | 0.52 |
| Sharpe, gross, returns clipped at ±30% | 0.65 | 0.50 |
| rank IC x 100 | -0.14 | -0.01 |
| IC t-stat | -1.29 | -0.06 |
| P&L t-stat, gross, unsmoothed | 1.82 | 1.23 |
| Sharpe, gross, best-net half-life | 0.32 | 0.38 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.14 | -0.28 |
| best-net half-life | 60 | 5 |
| style R² | 0.24 | 0.30 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.61 | **0.57** | 0.04 | -0.00 | 0.02 |
| unsmoothed (h0) | 0.53 | 0.48 | 0.05 | 0.00 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.11 | -0.04 | 0.13 | 0.17 | -0.10 | -0.01 | 0.14 | -0.02 | 0.28 | -0.02 | -0.17 | -0.26 | -0.18 | -0.34 | 0.18 | 0.24 | 0.01 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.67 | 0.53 | -0.87% | 1.31% | 10.4% |
| 2 | -0.32 | 0.61 | -0.41% | 0.95% | 7.6% |
| 5 | -0.26 | 0.56 | -0.33% | 0.78% | 6.2% |
| 10 | -0.24 | 0.47 | -0.30% | 0.64% | 5.0% |
| 20 | -0.24 | 0.37 | -0.30% | 0.51% | 4.0% |
| 40 | -0.22 | 0.29 | -0.29% | 0.41% | 3.3% |
| 60 | -0.14 | 0.32 | -0.19% | 0.37% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.14 | -0.17 | -0.23 | -0.21 | -0.22 | -0.20 | -0.16 | -0.17 | -0.15 | -0.19 | -0.19 | -0.22 | -0.23 | -0.19 | -0.16 | -0.13 | -0.13 | -0.16 | -0.16 | -0.18 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.05 | 1.11 | 0.06 | 0.78 | -0.51 | 0.33 | -0.24 |
| 2013 | 0.12 | -1.09 | -2.31 | -0.62 | -2.12 | -1.88 | -2.51 |
| 2014 | 0.26 | 0.42 | -0.73 | 0.77 | -0.78 | 0.72 | 0.13 |
| 2015 | -0.17 | 0.43 | -0.51 | 0.06 | -1.19 | 0.29 | -0.22 |
| 2016 | 0.22 | 1.02 | 0.02 | 0.99 | -0.24 | 0.32 | -0.20 |
| 2017 | -0.98 | 0.73 | -0.35 | 0.93 | -0.42 | 0.14 | -0.44 |
| 2018 | 0.22 | 2.33 | 1.24 | 1.67 | 0.23 | 1.92 | 1.43 |
| 2019 | -0.28 | 1.04 | 0.11 | 0.69 | -0.52 | 0.60 | 0.13 |
| 2020 | -0.63 | 0.93 | 0.25 | 0.86 | -0.01 | 1.31 | 0.93 |
| 2021 | -0.24 | -0.71 | -1.51 | -0.65 | -1.70 | -0.92 | -1.27 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.61

- Top 1% of name-days: -143% of the gross P&L (16% of the absolute contributions); top 10 names: -21%.
- Returns clipped at ±30%: gross Sharpe 0.65 (return a year 0.79% against 0.79%).
- Against the market: long side 0.07% a year (Sharpe 0.08), short side 0.72% (Sharpe 0.50; positive = its names lagged the market); long share 9%. Raw: long 7.94%, short -7.15%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 26% | 0.20% | 0.24 | 0.35 |
| mid | 46% | 0.37% | 0.39 | 0.33 |
| high | 28% | 0.22% | 0.29 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.057% | -7.2% | 2517 |
| VRX@2004-01-02 | BHC | 0.046% | 5.9% | 2517 |
| TCBI@2004-01-02 | TCBI | 0.046% | 5.8% | 2517 |
| ESPR@2013-06-26 | ESPR | -0.044% | -5.6% | 1762 |
| ITCI@2014-01-31 | ITCI | -0.042% | -5.4% | 1595 |
| X@2004-01-02 | X | -0.040% | -5.1% | 2517 |
| TEX@2004-01-02 | TEX | -0.039% | -4.9% | 2517 |
| GFF@2004-01-02 | GFF | -0.038% | -4.8% | 2517 |
| GEVA@2011-11-04 |  | -0.037% | -4.7% | 669 |
| SNTA@2007-02-06 | MDGL | 0.037% | 4.7% | 1319 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00322 | 112.2% | -0.3606% | -4.6% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00251 | 114.4% | -0.2875% | -3.7% |  |
| 2015-08-18 | OMER@2009-10-08 | OMER | -0.00311 | 72.0% | -0.2239% | -2.8% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00069 | 295.4% | 0.2041% | 2.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00118 | 171.6% | -0.2017% | -2.6% |  |
| 2017-08-10 | BW@2015-07-01 | BW | -0.00276 | -72.3% | 0.1997% | 2.5% |  |
| 2017-05-02 | ANGI@2011-11-17 | ANGI | -0.00320 | 61.5% | -0.1967% | -2.5% |  |
| 2019-08-09 | VRAY@2016-03-31 | VRAY | -0.00361 | -54.0% | 0.1949% | 2.5% |  |
| 2016-01-20 | ZFGN@2014-06-19 | ZFGN | -0.00238 | 78.6% | -0.1874% | -2.4% |  |
| 2016-11-04 | MDCA@2004-01-02 | MDCA | -0.00309 | -59.5% | 0.1839% | 2.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.53

- Top 1% of name-days: -219% of the gross P&L (16% of the absolute contributions); top 10 names: -17%.
- Returns clipped at ±30%: gross Sharpe 0.60 (return a year 0.74% against 0.69%).
- Against the market: long side 0.12% a year (Sharpe 0.13), short side 0.57% (Sharpe 0.37; positive = its names lagged the market); long share 18%. Raw: long 7.99%, short -7.30%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 28% | 0.20% | 0.23 | 0.35 |
| mid | 38% | 0.26% | 0.27 | 0.33 |
| high | 34% | 0.23% | 0.30 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AIMT@2015-08-06 |  | -0.055% | -7.9% | 945 |
| TSLA@2010-06-29 | TSLA | -0.052% | -7.6% | 2517 |
| ITCI@2014-01-31 | ITCI | -0.046% | -6.6% | 1595 |
| INOV@2015-02-12 |  | -0.040% | -5.9% | 1470 |
| RDUS@2014-06-06 | RDUS | 0.040% | 5.9% | 1660 |
| GFF@2004-01-02 | GFF | -0.039% | -5.7% | 2517 |
| SNTA@2007-02-06 | MDGL | 0.038% | 5.5% | 1319 |
| VRX@2004-01-02 | BHC | 0.038% | 5.4% | 2517 |
| TCBI@2004-01-02 | TCBI | 0.037% | 5.4% | 2517 |
| SWCH@2017-10-06 | SWCH | -0.036% | -5.3% | 796 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00223 | 171.6% | -0.3828% | -5.6% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00291 | 112.2% | -0.3260% | -4.7% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00247 | 114.4% | -0.2830% | -4.1% |  |
| 2017-05-02 | ANGI@2011-11-17 | ANGI | -0.00353 | 61.5% | -0.2167% | -3.1% |  |
| 2016-01-20 | ZFGN@2014-06-19 | ZFGN | -0.00270 | 78.6% | -0.2125% | -3.1% |  |
| 2015-08-18 | OMER@2009-10-08 | OMER | -0.00287 | 72.0% | -0.2069% | -3.0% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | -0.00252 | -81.2% | 0.2046% | 3.0% | yes |
| 2019-08-09 | VRAY@2016-03-31 | VRAY | -0.00378 | -54.0% | 0.2042% | 3.0% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00068 | 295.4% | 0.2011% | 2.9% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00096 | 193.5% | -0.1854% | -2.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.02 | -0.13 | -0.28 |

## Trials

Trials in this window, every evaluation counted: **32,706**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
