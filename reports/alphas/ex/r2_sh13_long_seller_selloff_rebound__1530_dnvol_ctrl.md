# r2_sh13_long_seller_selloff_rebound__1530_dnvol_ctrl

SH13: a fall that short sellers did not join reverses; raw = dn * max(-A, 0), dn = max(-RR_w / (sigma_63 sqrt w), 0) with RR_w the industry-relative (leave-one-out SIC2) log return over w sessions, A = mean over the same w sessions of the abnormal FINRA short ratio a = Z_63(q*) (as SH12); 0 where RR_w >= 0 or A >= 0; FINRA files and bars through t-1; Control: max(-z1530, 0) alone where today's volume is at least 1.5 times normal (today's high-volume fall, no short flow), same names as __1530_vol.

Family SH, catalogue idea SH13; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.32** |
| Sharpe, gross, unsmoothed | -0.08 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | -0.19 / -0.38 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.37 / -0.08 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 237% / 16% / -2% |
| rank IC (1 session ahead), mean | 0.0006 |
| IC information ratio, annualised | 0.13 |
| IC t-stat (Newey-West, 10 lags) | 0.42 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 91% |
| event IC (scored names only), mean / t-stat | -0.0050 / -2.15 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.22 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.19 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.31 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.53 |
| Sharpe, net, traded one session later | -0.29 |
| Sharpe, net of the cost model ($100M) | -1.03 |
| annual return, net of 5 bps | -0.92% |
| daily turnover | 9.8% |
| cost-model cost a year | 3.36% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.50% / 0.09% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 97% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.32 | 0.21 |
| best-gross half-life | 10 | 10 |
| Sharpe, gross, unsmoothed | -0.08 | -0.18 |
| residual Sharpe after momentum and reversal | -0.19 | -0.28 |
| Sharpe, gross, returns clipped at ±30% | 0.37 | 0.22 |
| rank IC x 100 | 0.06 | 0.06 |
| IC t-stat | 0.42 | 0.47 |
| P&L t-stat, gross, unsmoothed | -0.22 | -0.57 |
| Sharpe, gross, best-net half-life | 0.19 | 0.06 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.31 | -0.26 |
| best-net half-life | 40 | 60 |
| style R² | 0.53 | 0.59 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.32 | **-0.19** | -0.06 | 0.52 | 0.42 |
| unsmoothed (h0) | -0.08 | -0.38 | 0.05 | 0.34 | 0.11 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.22 | 0.26 | -0.04 | -0.02 | -0.01 | 0.23 | -0.41 | -0.50 | -0.05 | -0.00 | 0.15 | 0.26 | 0.23 | 0.24 | 0.00 | 0.53 | -1.49 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -4.26 | -0.08 | -16.23% | 15.69% | 124.5% |
| 2 | -1.66 | 0.18 | -5.50% | 5.86% | 46.5% |
| 5 | -0.89 | 0.28 | -2.76% | 3.38% | 26.8% |
| 10 | -0.53 | 0.32 | -1.59% | 2.30% | 18.3% |
| 20 | -0.34 | 0.30 | -1.01% | 1.65% | 13.1% |
| 40 | -0.31 | 0.19 | -0.92% | 1.23% | 9.8% |
| 60 | -0.32 | 0.13 | -0.95% | 1.06% | 8.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.06 | -0.02 | -0.25 | -0.18 | -0.02 | 0.13 | 0.23 | 0.09 | 0.00 | 0.10 | 0.15 | 0.07 | 0.16 | -0.06 | 0.15 | 0.31 | 0.18 | 0.19 | 0.04 | 0.18 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.89 | 0.70 | -0.91 | -1.12 | -6.83 | 1.16 | 0.24 |
| 2013 | 0.56 | -0.78 | -2.43 | -0.99 | -7.34 | -1.32 | -2.18 |
| 2014 | 0.70 | -1.31 | -2.24 | -0.85 | -6.52 | -1.49 | -1.96 |
| 2015 | 0.44 | -0.39 | -1.52 | -0.94 | -5.62 | -0.92 | -1.43 |
| 2016 | -0.65 | 0.77 | -0.52 | 0.63 | -3.80 | 1.30 | 0.58 |
| 2017 | -0.55 | 0.09 | -1.47 | -0.80 | -6.07 | 0.14 | -0.70 |
| 2018 | -0.71 | 1.89 | 0.16 | 2.10 | -3.34 | 0.70 | -0.20 |
| 2019 | 0.48 | 1.13 | -0.26 | 0.75 | -4.32 | 1.34 | 0.52 |
| 2020 | -0.30 | 0.32 | -0.04 | -0.86 | -3.04 | 0.38 | 0.14 |
| 2021 | -0.22 | 1.98 | 1.06 | 1.50 | -2.41 | 1.73 | 1.15 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.32

- Top 1% of name-days: 237% of the gross P&L (16% of the absolute contributions); top 10 names: -2%.
- Returns clipped at ±30%: gross Sharpe 0.37 (return a year 1.04% against 0.97%).
- Against the market: long side 0.75% a year (Sharpe 0.32), short side 0.24% (Sharpe 0.23; positive = its names lagged the market); long share 75%. Raw: long 8.59%, short -7.62%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 12% | 0.12% | 0.10 | 0.33 |
| mid | 50% | 0.48% | 0.32 | 0.34 |
| high | 38% | 0.37% | 0.27 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BTE@2006-03-27 | BTE | -0.066% | -6.9% | 984 |
| RUBI@2014-04-02 | MGNI | 0.048% | 5.0% | 824 |
| CIR@2004-01-02 | CIR | 0.048% | 5.0% | 2454 |
| ZONA@2004-01-02 | RPRX | -0.047% | -4.8% | 674 |
| ICPT@2012-10-11 | ICPT | -0.044% | -4.5% | 2014 |
| YELL@2004-01-02 | YRCW | 0.042% | 4.3% | 1386 |
| MWK@2019-06-12 | ATER | 0.041% | 4.2% | 153 |
| CLVS@2011-11-16 | CLVS | -0.040% | -4.2% | 1913 |
| OSTK@2004-01-02 | OSTK | -0.040% | -4.1% | 2181 |
| TLRY@2018-07-19 | TLRY | 0.039% | 4.1% | 588 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00134 | 281.1% | -0.3772% | -3.9% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00215 | 121.7% | 0.2618% | 2.7% |  |
| 2012-10-22 | OSG@2004-01-02 | OSG | 0.00415 | -62.2% | -0.2579% | -2.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00138 | 171.6% | 0.2366% | 2.4% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | 0.00303 | 74.6% | 0.2263% | 2.3% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00163 | 130.4% | 0.2122% | 2.2% |  |
| 2015-12-01 | TERP@2014-07-18 | TERP | 0.00628 | 32.6% | 0.2049% | 2.1% |  |
| 2015-12-17 | TK@2004-01-02 | TK | 0.00350 | -58.4% | -0.2045% | -2.1% |  |
| 2015-10-29 | ZONA@2004-01-02 | RPRX | 0.00359 | -55.6% | -0.1994% | -2.1% |  |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | 0.00264 | 74.1% | 0.1957% | 2.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.08

- Top 1% of name-days: -720% of the gross P&L (30% of the absolute contributions); top 10 names: 253%.
- Returns clipped at ±30%: gross Sharpe -0.08 (return a year -0.29% against -0.29%).
- Against the market: long side -0.84% a year (Sharpe -0.21), short side 0.55% (Sharpe 0.45; positive = its names lagged the market); long share 294%. Raw: long 7.05%, short -7.33%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -259% | 0.75% | 0.39 | 0.34 |
| mid | 124% | -0.36% | -0.17 | 0.34 |
| high | 235% | -0.68% | -0.41 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| OLG@2004-01-02 | BRS | -0.082% | 28.6% | 1739 |
| DPII@2004-01-02 | INFI | -0.079% | 27.5% | 962 |
| CYTK@2004-04-29 | CYTK | -0.079% | 27.3% | 1155 |
| HRTX@2014-01-23 | HRTX | -0.077% | 26.9% | 1616 |
| MBI@2004-01-02 | MBI | -0.073% | 25.4% | 2517 |
| ASPS@2009-08-10 | ASPS | -0.071% | 24.6% | 2153 |
| Z@2011-07-20 | Z | -0.068% | 23.8% | 2391 |
| VIVO@2004-01-02 | VIVO | -0.067% | 23.2% | 2517 |
| CLVS@2011-11-16 | CLVS | -0.066% | 23.0% | 1913 |
| EVH@2015-06-05 | EVH | -0.066% | 22.8% | 1300 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-12-23 | ALLK@2018-07-19 | ALLK | 0.02849 | 22.2% | 0.6331% | -22.0% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00485 | 121.7% | 0.5897% | -20.5% |  |
| 2020-12-09 | ITEK@2015-02-18 | RCKT | 0.00695 | 83.4% | 0.5792% | -20.2% |  |
| 2012-05-31 | END@2004-06-15 | END | 0.00789 | 70.5% | 0.5561% | -19.3% |  |
| 2018-11-26 | OLG@2004-01-02 | BRS | 0.07805 | -6.6% | -0.5118% | 17.8% |  |
| 2021-12-13 | ARNA@2004-01-02 | ARNA | 0.00618 | 80.4% | 0.4969% | -17.3% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00470 | 99.8% | 0.4695% | -16.3% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00413 | 108.0% | 0.4465% | -15.5% |  |
| 2012-08-02 | NITE@2004-01-02 | KCG | 0.00656 | -62.8% | -0.4124% | 14.3% |  |
| 2020-05-26 | VVI@2004-01-02 | VVI | 0.02000 | 20.2% | 0.4038% | -14.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.17 | 0.03 | -0.10 |

## Trials

Trials in this window, every evaluation counted: **43,290**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
