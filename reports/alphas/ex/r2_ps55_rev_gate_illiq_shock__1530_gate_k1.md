# r2_ps55_rev_gate_illiq_shock__1530_gate_k1

The gate term alone at 15:30 with k = 1.

Family PS, catalogue idea PS55; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **1.59** |
| Sharpe, gross, unsmoothed | 1.44 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 1.71 / 1.56 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 1.52 / 1.48 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 23% / 13% / 7% |
| rank IC (1 session ahead), mean | 0.0031 |
| IC information ratio, annualised | 2.07 |
| IC t-stat (Newey-West, 10 lags) | 6.37 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0031 / 6.37 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 4.24 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.80 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.90 |
| Sharpe, net of 5 bps/side, best-gross half-life | -7.05 |
| Sharpe, net, traded one session later | -0.79 |
| Sharpe, net of the cost model ($100M) | -3.83 |
| annual return, net of 5 bps | -1.33% |
| daily turnover | 18.0% |
| cost-model cost a year | 6.72% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.62% / 0.57% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.59 | 1.44 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 1.44 | 1.35 |
| residual Sharpe after momentum and reversal | 1.71 | 1.62 |
| Sharpe, gross, returns clipped at ±30% | 1.52 | 1.37 |
| rank IC x 100 | 0.31 | 0.32 |
| IC t-stat | 6.37 | 5.98 |
| P&L t-stat, gross, unsmoothed | 4.24 | 3.87 |
| Sharpe, gross, best-net half-life | 0.80 | 0.62 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.90 | -0.93 |
| best-net half-life | 60 | 60 |
| style R² | 0.06 | 0.09 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 1.59 | **1.71** | -0.01 | -0.04 | 0.02 |
| unsmoothed (h0) | 1.44 | 1.56 | -0.01 | -0.03 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.07 | 0.08 | -0.06 | 0.00 | -0.03 | 0.15 | 0.11 | 0.02 | 0.10 | -0.04 | -0.05 | -0.06 | -0.05 | 0.04 | 0.06 | -0.83 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -13.89 | 1.44 | -14.76% | 16.04% | 127.3% |
| 2 | -7.05 | 1.59 | -8.34% | 9.97% | 79.2% |
| 5 | -4.46 | 1.36 | -5.39% | 6.79% | 53.9% |
| 10 | -3.03 | 1.14 | -3.77% | 4.93% | 39.2% |
| 20 | -1.97 | 0.99 | -2.55% | 3.58% | 28.4% |
| 40 | -1.25 | 0.84 | -1.73% | 2.65% | 21.0% |
| 60 | -0.90 | 0.80 | -1.33% | 2.26% | 18.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.31 | 0.18 | 0.04 | 0.05 | 0.04 | -0.08 | 0.01 | 0.00 | 0.02 | -0.05 | -0.04 | 0.01 | 0.01 | -0.05 | -0.06 | -0.02 | 0.02 | 0.03 | 0.01 | 0.00 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.28 | 2.70 | -7.62 | 1.69 | -16.10 | 0.41 | -1.53 |
| 2013 | 0.20 | 2.65 | -7.89 | 1.75 | -18.79 | -0.24 | -2.40 |
| 2014 | 0.42 | 3.80 | -6.70 | 3.55 | -15.53 | 2.26 | 0.85 |
| 2015 | 0.54 | 0.65 | -8.49 | 1.77 | -13.88 | -0.48 | -2.50 |
| 2016 | 0.09 | 1.09 | -7.12 | 0.25 | -14.69 | 2.67 | 0.58 |
| 2017 | 0.43 | 2.54 | -8.81 | 2.21 | -16.88 | 1.22 | -0.76 |
| 2018 | 0.19 | 2.03 | -7.62 | 0.59 | -16.01 | 1.25 | -0.76 |
| 2019 | 0.25 | 1.29 | -9.52 | 0.46 | -17.86 | -0.10 | -1.70 |
| 2020 | 0.36 | 0.90 | -4.69 | 1.81 | -8.14 | 0.11 | -1.35 |
| 2021 | 0.39 | 0.31 | -6.70 | 1.09 | -11.68 | 0.89 | -0.35 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 1.59

- Top 1% of name-days: 23% of the gross P&L (13% of the absolute contributions); top 10 names: 7%.
- Returns clipped at ±30%: gross Sharpe 1.52 (return a year 1.73% against 1.88%).
- Against the market: long side 0.81% a year (Sharpe 1.06), short side 1.08% (Sharpe 1.49; positive = its names lagged the market); long share 43%. Raw: long 8.68%, short -6.80%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 66% | 1.24% | 1.57 | 0.33 |
| mid | 23% | 0.44% | 0.60 | 0.34 |
| high | 11% | 0.20% | 0.30 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| OSTK@2004-01-02 | OSTK | 0.037% | 2.0% | 2181 |
| SGMS@2004-01-02 | SGMS | 0.034% | 1.8% | 2517 |
| CVEw@2009-11-17 | CVE | 0.033% | 1.8% | 2307 |
| ICPT@2012-10-11 | ICPT | 0.031% | 1.6% | 2013 |
| IIVI@2004-01-02 | IIVI | 0.030% | 1.6% | 2517 |
| ZONA@2004-01-02 | RPRX | 0.030% | 1.6% | 674 |
| TMSTw@2014-06-19 | TMST | -0.028% | -1.5% | 1174 |
| UNT@2004-01-02 | UNT | -0.028% | -1.5% | 1929 |
| SIG@2004-11-16 | SIG | -0.028% | -1.5% | 2517 |
| WPXw@2011-12-12 |  | 0.028% | 1.5% | 1957 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00126 | 281.1% | 0.3554% | 1.9% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00177 | 124.5% | 0.2199% | 1.2% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00117 | 151.2% | 0.1770% | 0.9% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00099 | 146.0% | 0.1450% | 0.8% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00111 | 130.4% | -0.1443% | -0.8% |  |
| 2015-10-29 | ZONA@2004-01-02 | RPRX | -0.00258 | -55.6% | 0.1432% | 0.8% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00065 | 199.7% | -0.1294% | -0.7% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00104 | 119.6% | 0.1246% | 0.7% |  |
| 2020-03-19 | GIII@2004-01-02 | GIII | 0.00173 | 69.1% | 0.1192% | 0.6% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00100 | 110.5% | 0.1106% | 0.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.44

- Top 1% of name-days: 30% of the gross P&L (11% of the absolute contributions); top 10 names: 7%.
- Returns clipped at ±30%: gross Sharpe 1.48 (return a year 1.51% against 1.53%).
- Against the market: long side 0.74% a year (Sharpe 1.17), short side 0.79% (Sharpe 1.25; positive = its names lagged the market); long share 48%. Raw: long 8.62%, short -7.09%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 90% | 1.37% | 1.93 | 0.33 |
| mid | 7% | 0.10% | 0.16 | 0.34 |
| high | 4% | 0.06% | 0.09 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| WPXw@2011-12-12 |  | 0.032% | 2.1% | 1953 |
| GDOT@2010-07-22 | GDOT | -0.030% | -2.0% | 2517 |
| UNT@2004-01-02 | UNT | -0.028% | -1.8% | 1929 |
| CARA@2014-01-31 | CARA | 0.027% | 1.8% | 1382 |
| THO@2004-01-02 | THO | 0.026% | 1.7% | 2517 |
| AIMT@2015-08-06 |  | -0.026% | -1.7% | 926 |
| OMER@2009-10-08 | OMER | 0.026% | 1.7% | 1742 |
| NTLA@2016-05-06 | NTLA | 0.025% | 1.6% | 1048 |
| SGMS@2004-01-02 | SGMS | 0.024% | 1.6% | 2517 |
| SCHN@2004-01-02 | SCHN | 0.024% | 1.6% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00080 | 281.1% | 0.2245% | 1.5% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00095 | 199.7% | -0.1895% | -1.2% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00098 | 171.6% | -0.1684% | -1.1% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00123 | 124.5% | 0.1533% | 1.0% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00096 | 151.2% | 0.1445% | 0.9% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00080 | 168.1% | -0.1342% | -0.9% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00052 | 230.9% | 0.1207% | 0.8% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00094 | 114.4% | 0.1070% | 0.7% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00079 | 130.4% | -0.1035% | -0.7% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00092 | 108.0% | -0.0994% | -0.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.63 | 0.26 | 0.09 |

## Trials

Trials in this window, every evaluation counted: **59,432**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
