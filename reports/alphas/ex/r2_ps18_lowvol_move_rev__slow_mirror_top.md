# r2_ps18_lowvol_move_rev__slow_mirror_top

Mirror, slowest third, more liquid half.

Family PS, catalogue idea PS18; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **1.41** |
| Sharpe, gross, unsmoothed | 1.13 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 1.27 / 0.84 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 1.41 / 1.14 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 46% / 16% / 18% |
| rank IC (1 session ahead), mean | 0.0012 |
| IC information ratio, annualised | 0.88 |
| IC t-stat (Newey-West, 10 lags) | 2.57 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0039 / 2.34 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.16 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 1.03 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.05 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.19 |
| Sharpe, net, traded one session later | -0.10 |
| Sharpe, net of the cost model ($100M) | 0.10 |
| annual return, net of 5 bps | 0.12% |
| daily turnover | 15.7% |
| cost-model cost a year | 1.88% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.38% / 1.01% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.41 | 1.19 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 1.13 | 1.04 |
| residual Sharpe after momentum and reversal | 1.27 | 1.10 |
| Sharpe, gross, returns clipped at ±30% | 1.41 | 1.19 |
| rank IC x 100 | 0.12 | 0.16 |
| IC t-stat | 2.57 | 2.74 |
| P&L t-stat, gross, unsmoothed | 3.16 | 3.03 |
| Sharpe, gross, best-net half-life | 1.03 | 0.67 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.05 | 0.13 |
| best-net half-life | 20 | 40 |
| style R² | 0.45 | 0.54 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 1.41 | **1.27** | -0.03 | 0.46 | 0.55 |
| unsmoothed (h0) | 1.13 | 0.84 | -0.02 | 0.39 | 0.42 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.24 | 0.27 | -0.10 | -0.12 | 0.08 | 0.18 | -0.39 | -0.43 | -0.14 | -0.22 | 0.23 | 0.26 | 0.21 | 0.20 | -0.12 | 0.45 | -0.59 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.47 | 1.13 | -7.87% | 10.18% | 80.8% |
| 2 | -1.19 | 1.41 | -2.77% | 5.79% | 45.9% |
| 5 | -0.43 | 1.37 | -1.00% | 3.94% | 31.3% |
| 10 | -0.07 | 1.27 | -0.16% | 2.83% | 22.4% |
| 20 | 0.05 | 1.03 | 0.12% | 1.98% | 15.7% |
| 40 | -0.01 | 0.69 | -0.03% | 1.38% | 11.0% |
| 60 | -0.09 | 0.49 | -0.21% | 1.13% | 8.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.12 | 0.10 | 0.08 | 0.05 | 0.07 | 0.13 | 0.06 | 0.01 | 0.04 | 0.07 | 0.03 | 0.01 | -0.05 | 0.01 | 0.03 | 0.06 | -0.01 | 0.03 | -0.02 | 0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.32 | 2.04 | -2.40 | 2.05 | -5.19 | 2.81 | 1.26 |
| 2013 | 0.20 | 3.75 | -1.31 | 2.94 | -6.22 | 1.78 | 0.10 |
| 2014 | 0.28 | 1.38 | -3.03 | 0.86 | -6.97 | 0.55 | -1.05 |
| 2015 | 0.06 | 1.47 | -2.74 | 1.28 | -6.12 | -0.44 | -1.77 |
| 2016 | 0.03 | 0.54 | -2.89 | 0.07 | -5.64 | 2.04 | 0.56 |
| 2017 | 0.04 | -0.05 | -4.02 | -0.02 | -7.49 | -0.07 | -1.47 |
| 2018 | 0.11 | 2.33 | -0.98 | 1.43 | -4.52 | 1.61 | 0.40 |
| 2019 | 0.09 | 1.23 | -2.34 | 0.90 | -5.90 | 1.50 | 0.26 |
| 2020 | 0.18 | 2.15 | 0.99 | 2.09 | 0.06 | 1.09 | 0.64 |
| 2021 | -0.06 | 1.05 | -1.20 | 0.61 | -3.49 | 1.12 | 0.24 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 1.41

- Top 1% of name-days: 46% of the gross P&L (16% of the absolute contributions); top 10 names: 18%.
- Returns clipped at ±30%: gross Sharpe 1.41 (return a year 3.27% against 3.27%).
- Against the market: long side 1.90% a year (Sharpe 0.49), short side 1.38% (Sharpe 0.31; positive = its names lagged the market); long share 58%. Raw: long 9.78%, short -6.51%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -0% | -0.00% | -0.45 | 0.00 |
| mid | 31% | 1.02% | 1.05 | 0.29 |
| high | 69% | 2.25% | 1.18 | 0.71 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MA@2006-05-25 | MA | 0.103% | 3.2% | 2517 |
| CEY@2004-01-02 | FIS | 0.097% | 3.0% | 2517 |
| CME@2004-01-02 | CME | -0.082% | -2.5% | 2517 |
| ALV@2004-01-02 | ALV | 0.070% | 2.1% | 2517 |
| DOV@2004-01-02 | DOV | 0.070% | 2.1% | 2436 |
| UNP@2004-01-02 | UNP | 0.069% | 2.1% | 2517 |
| SC@2014-01-23 | SC | 0.066% | 2.0% | 1388 |
| MDT@2004-01-02 | MDT | 0.066% | 2.0% | 2517 |
| UNH@2004-01-02 | UNH | 0.064% | 2.0% | 2517 |
| VMW@2007-08-14 | VMW | 0.062% | 1.9% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-05-25 | CSC@2004-01-02 | CSC | -0.00598 | 42.1% | -0.2517% | -0.8% |  |
| 2020-03-30 | SRCL@2004-01-02 | SRCL | 0.01566 | 15.6% | 0.2446% | 0.7% |  |
| 2020-12-21 | RP@2010-08-12 | RP | 0.00760 | 28.7% | 0.2185% | 0.7% |  |
| 2017-01-19 | CSX@2004-01-02 | CSX | -0.00921 | 23.4% | -0.2154% | -0.7% |  |
| 2015-08-24 | ATG@2004-01-02 | GAS | 0.00756 | 28.3% | 0.2140% | 0.7% |  |
| 2020-03-16 | MPWR@2004-11-19 | MPWR | -0.00980 | -20.3% | 0.1987% | 0.6% |  |
| 2021-06-09 | CCC@2018-11-02 | CLVT | -0.00955 | -19.6% | 0.1871% | 0.6% |  |
| 2019-10-01 | AMTD@2004-01-02 | AMTD | 0.00722 | -25.8% | -0.1860% | -0.6% |  |
| 2013-06-07 | IRM@2004-01-02 | IRM | 0.01159 | -15.8% | -0.1836% | -0.6% |  |
| 2012-11-27 | RAH@2004-01-02 | RAH | 0.00681 | 26.4% | 0.1799% | 0.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.13

- Top 1% of name-days: 39% of the gross P&L (10% of the absolute contributions); top 10 names: 15%.
- Returns clipped at ±30%: gross Sharpe 1.14 (return a year 2.57% against 2.57%).
- Against the market: long side 1.25% a year (Sharpe 0.31), short side 1.33% (Sharpe 0.30; positive = its names lagged the market); long share 48%. Raw: long 9.13%, short -6.56%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 0% | 0.00% | n/a | 0.00 |
| mid | 26% | 0.66% | 0.66 | 0.29 |
| high | 74% | 1.90% | 1.02 | 0.71 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CME@2004-01-02 | CME | -0.090% | -3.5% | 2185 |
| ROP@2004-01-02 | ROP | 0.076% | 3.0% | 2478 |
| MA@2006-05-25 | MA | 0.075% | 2.9% | 2323 |
| MDT@2004-01-02 | MDT | 0.073% | 2.9% | 2331 |
| GIS@2004-01-02 | GIS | 0.071% | 2.8% | 2209 |
| CEY@2004-01-02 | FIS | 0.068% | 2.6% | 2002 |
| ZMH@2004-01-02 | ZBH | -0.067% | -2.6% | 1839 |
| TMO@2004-01-02 | TMO | 0.064% | 2.5% | 2425 |
| LUK@2004-01-02 | JEF | 0.063% | 2.4% | 1318 |
| XRAY@2004-01-02 | XRAY | 0.062% | 2.4% | 1470 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-11-09 | MTB@2004-01-02 | MTB | 0.01287 | 25.1% | 0.3229% | 1.3% |  |
| 2018-05-01 | COMM@2013-10-25 | COMM | 0.01005 | -27.8% | -0.2795% | -1.1% |  |
| 2016-05-25 | CSC@2004-01-02 | CSC | -0.00557 | 42.1% | -0.2342% | -0.9% |  |
| 2012-11-27 | RAH@2004-01-02 | RAH | 0.00873 | 26.4% | 0.2308% | 0.9% |  |
| 2015-08-24 | ATG@2004-01-02 | GAS | 0.00792 | 28.3% | 0.2241% | 0.9% |  |
| 2020-08-13 | AZPN@2004-01-02 | AZPN | 0.00742 | 29.1% | 0.2157% | 0.8% |  |
| 2020-11-09 | HBAN@2004-01-02 | HBAN | 0.01121 | 17.7% | 0.1988% | 0.8% |  |
| 2021-03-18 | HIG@2004-01-02 | HIG | -0.01035 | 18.7% | -0.1937% | -0.8% |  |
| 2020-03-30 | SRCL@2004-01-02 | SRCL | 0.01176 | 15.6% | 0.1836% | 0.7% |  |
| 2020-03-24 | MGA@2004-01-02 | MGA | 0.00873 | 20.3% | 0.1774% | 0.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| nan | 0.15 | 0.15 |

## Trials

Trials in this window, every evaluation counted: **20,694**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
