# r2_fq90_profit_threshold_cross__fcf_n4_mkt

Free-cash-flow crossing, streak 4, neutralised to market and styles.

Family FU-Q, catalogue idea FQ90; neutralisation: market+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.79** |
| Sharpe, gross, unsmoothed | 0.79 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.65 / 0.65 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.76 / 0.76 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -10% / 43% / 4% |
| rank IC (1 session ahead), mean | 0.0046 |
| IC information ratio, annualised | 0.50 |
| IC t-stat (Newey-West, 10 lags) | 1.65 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 95% |
| event IC (scored names only), mean / t-stat | 0.0111 / 5.03 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.66 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.79 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.56 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.56 |
| Sharpe, net, traded one session later | 0.40 |
| Sharpe, net of the cost model ($100M) | -0.06 |
| annual return, net of 5 bps | 2.10% |
| daily turnover | 4.7% |
| cost-model cost a year | 2.91% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.76% / 1.20% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **market+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: market. Correlation of their daily gross P&L: 0.95.

| metric | **market+style** (headline) | market |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.79 | 0.42 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.79 | 0.42 |
| residual Sharpe after momentum and reversal | 0.65 | 0.35 |
| Sharpe, gross, returns clipped at ±30% | 0.76 | 0.38 |
| rank IC x 100 | 0.46 | 0.18 |
| IC t-stat | 1.65 | 2.97 |
| P&L t-stat, gross, unsmoothed | 2.66 | 1.39 |
| Sharpe, gross, best-net half-life | 0.79 | 0.42 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.56 | 0.25 |
| best-net half-life | 0 | 0 |
| style R² | 0.23 | 0.29 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (market+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.79 | **0.65** | 0.27 | 0.01 | 0.16 |
| unsmoothed (h0) | 0.79 | 0.65 | 0.27 | 0.01 | 0.16 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.12 | -0.15 | 0.13 | -0.01 | -0.03 | 0.03 | 0.37 | -0.03 | 0.02 | 0.09 | -0.18 | -0.19 | -0.09 | -0.17 | 0.26 | 0.23 | 0.66 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.56 | 0.79 | 2.10% | 0.60% | 4.7% |
| 2 | 0.41 | 0.61 | 1.51% | 0.48% | 3.8% |
| 5 | 0.31 | 0.50 | 1.11% | 0.44% | 3.5% |
| 10 | 0.20 | 0.39 | 0.72% | 0.41% | 3.3% |
| 20 | 0.10 | 0.28 | 0.33% | 0.38% | 3.0% |
| 40 | -0.03 | 0.17 | -0.08% | 0.35% | 2.8% |
| 60 | -0.10 | 0.10 | -0.29% | 0.33% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.46 | 0.45 | 0.40 | 0.38 | 0.41 | 0.29 | 0.21 | 0.15 | 0.19 | 0.13 | 0.11 | 0.19 | 0.18 | 0.13 | 0.19 | 0.20 | 0.24 | 0.13 | 0.15 | 0.25 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 1.81 | 1.90 | 1.60 | 1.90 | 1.60 | 1.90 | 1.60 |
| 2013 | 0.21 | 3.14 | 2.86 | 3.14 | 2.86 | 3.14 | 2.86 |
| 2014 | -1.04 | 2.11 | 1.77 | 2.11 | 1.77 | 2.11 | 1.77 |
| 2015 | 1.54 | 1.41 | 1.16 | 1.41 | 1.16 | 1.41 | 1.16 |
| 2016 | -0.08 | -0.02 | -0.26 | -0.02 | -0.26 | -0.02 | -0.26 |
| 2017 | 0.29 | 1.40 | 1.15 | 1.40 | 1.15 | 1.40 | 1.15 |
| 2018 | -0.29 | 0.95 | 0.65 | 0.95 | 0.65 | 0.95 | 0.65 |
| 2019 | -0.43 | -0.29 | -0.51 | -0.29 | -0.51 | -0.29 | -0.51 |
| 2020 | 0.73 | -0.42 | -0.57 | -0.42 | -0.57 | -0.42 | -0.57 |
| 2021 | 1.90 | 0.79 | 0.54 | 0.79 | 0.54 | 0.79 | 0.54 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.79

- Top 1% of name-days: -10% of the gross P&L (43% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 0.76 (return a year 2.74% against 2.95%).
- Against the market: long side 1.76% a year (Sharpe 0.74), short side 1.20% (Sharpe 0.39; positive = its names lagged the market); long share 60%. Raw: long 9.62%, short -6.67%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 52% | 1.54% | 0.68 | 0.40 |
| mid | 21% | 0.62% | 0.30 | 0.34 |
| high | 27% | 0.79% | 0.41 | 0.26 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CRC@2014-12-01 | CRC | -0.230% | -7.8% | 943 |
| CDE@2004-01-02 | CDE | 0.147% | 5.0% | 1968 |
| AR@2013-10-10 | AR | 0.126% | 4.3% | 1467 |
| STRP@2013-08-01 |  | -0.126% | -4.3% | 565 |
| YELL@2004-01-02 | YRCW | -0.114% | -3.9% | 1386 |
| HSC@2004-01-02 | HSC | 0.114% | 3.9% | 2367 |
| TDW@2004-01-02 | TDW | -0.110% | -3.7% | 1465 |
| ENDP@2004-01-02 | ENDP | 0.109% | 3.7% | 1948 |
| AMLN@2004-01-02 |  | 0.107% | 3.6% | 170 |
| PCR@2004-01-02 | TPC | 0.102% | 3.5% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-12-20 | FRED@2004-01-02 | FRED | -0.00790 | 81.1% | -0.6404% | -2.2% |  |
| 2020-03-19 | ANK@2004-01-02 | ATNI | 0.00962 | 62.9% | 0.6057% | 2.1% |  |
| 2020-03-16 | GCA@2005-09-23 | EVRI | -0.00961 | -60.5% | 0.5817% | 2.0% |  |
| 2012-03-28 | AMLN@2004-01-02 | AMLN | 0.00990 | 54.5% | 0.5390% | 1.8% |  |
| 2016-11-04 | MDCA@2004-01-02 | MDCA | -0.00884 | -59.5% | 0.5259% | 1.8% |  |
| 2019-11-07 | PRTY@2015-04-16 | PRTY | -0.00771 | -67.2% | 0.5179% | 1.8% |  |
| 2012-07-30 | SGR@2004-01-02 | SHAW | -0.00914 | 55.5% | -0.5069% | -1.7% |  |
| 2014-02-14 | CRAY@2004-01-02 | CRAY | -0.01285 | 39.0% | -0.5013% | -1.7% |  |
| 2012-05-07 | VRTX@2004-01-02 | VRTX | 0.00901 | 55.4% | 0.4989% | 1.7% |  |
| 2020-01-28 | DLPH@2017-12-05 | DLPH | -0.00826 | 59.8% | -0.4937% | -1.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.58 | 0.70 | 0.66 |

## Trials

Trials in this window, every evaluation counted: **91,597**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
