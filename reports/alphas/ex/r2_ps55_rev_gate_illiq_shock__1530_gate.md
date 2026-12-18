# r2_ps55_rev_gate_illiq_shock__1530_gate

The gate term alone on the 15:30 panel.

Family PS, catalogue idea PS55; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.54** |
| Sharpe, gross, unsmoothed | 1.54 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.68 / 1.68 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.51 / 1.51 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 42% / 11% / 16% |
| rank IC (1 session ahead), mean | 0.0028 |
| IC information ratio, annualised | 1.85 |
| IC t-stat (Newey-West, 10 lags) | 6.06 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0028 / 6.06 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 4.63 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.88 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.22 |
| Sharpe, net of 5 bps/side, best-gross half-life | -9.23 |
| Sharpe, net, traded one session later | -0.38 |
| Sharpe, net of the cost model ($100M) | -1.90 |
| annual return, net of 5 bps | -0.36% |
| daily turnover | 12.2% |
| cost-model cost a year | 4.28% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.78% / 0.68% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.54 | 1.39 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.54 | 1.39 |
| residual Sharpe after momentum and reversal | 1.68 | 1.54 |
| Sharpe, gross, returns clipped at ±30% | 1.51 | 1.36 |
| rank IC x 100 | 0.28 | 0.28 |
| IC t-stat | 6.06 | 5.48 |
| P&L t-stat, gross, unsmoothed | 4.63 | 4.26 |
| Sharpe, gross, best-net half-life | 0.88 | 0.77 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.22 | -0.24 |
| best-net half-life | 60 | 60 |
| style R² | 0.16 | 0.21 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.54 | **1.68** | -0.01 | -0.04 | 0.02 |
| unsmoothed (h0) | 1.54 | 1.68 | -0.01 | -0.04 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.09 | -0.12 | 0.13 | -0.04 | -0.00 | -0.03 | 0.30 | 0.15 | 0.04 | 0.18 | -0.11 | -0.11 | -0.09 | -0.10 | 0.07 | 0.16 | -0.13 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -9.23 | 1.54 | -9.80% | 11.18% | 88.7% |
| 2 | -4.48 | 1.39 | -5.25% | 6.63% | 52.6% |
| 5 | -2.85 | 1.10 | -3.47% | 4.55% | 36.1% |
| 10 | -1.89 | 0.93 | -2.40% | 3.33% | 26.4% |
| 20 | -1.08 | 0.89 | -1.47% | 2.43% | 19.3% |
| 40 | -0.48 | 0.89 | -0.72% | 1.80% | 14.3% |
| 60 | -0.22 | 0.88 | -0.36% | 1.54% | 12.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.28 | 0.19 | 0.07 | 0.05 | 0.01 | -0.01 | -0.00 | -0.02 | -0.03 | -0.09 | -0.01 | -0.03 | -0.02 | -0.07 | -0.05 | 0.04 | 0.06 | 0.02 | 0.01 | 0.00 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.23 | 0.57 | -12.16 | 0.57 | -12.16 | 0.62 | -0.35 |
| 2013 | 0.25 | 1.43 | -12.07 | 1.43 | -12.07 | 0.32 | -1.20 |
| 2014 | 0.14 | 1.44 | -12.37 | 1.44 | -12.37 | 1.42 | 0.51 |
| 2015 | 0.17 | 0.91 | -10.87 | 0.91 | -10.87 | -0.39 | -1.66 |
| 2016 | 0.38 | 1.89 | -8.38 | 1.89 | -8.38 | 2.10 | 0.67 |
| 2017 | 0.27 | 2.44 | -11.33 | 2.44 | -11.33 | 1.15 | -0.19 |
| 2018 | 0.18 | 0.85 | -11.75 | 0.85 | -11.75 | 2.17 | 0.86 |
| 2019 | 0.38 | 1.52 | -9.87 | 1.52 | -9.87 | -0.05 | -1.25 |
| 2020 | 0.47 | 2.98 | -4.21 | 2.98 | -4.21 | 0.55 | -0.36 |
| 2021 | 0.29 | 0.96 | -7.66 | 0.96 | -7.66 | 1.22 | 0.33 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.54

- Top 1% of name-days: 42% of the gross P&L (11% of the absolute contributions); top 10 names: 16%.
- Returns clipped at ±30%: gross Sharpe 1.51 (return a year 1.55% against 1.63%).
- Against the market: long side 0.84% a year (Sharpe 1.35), short side 0.79% (Sharpe 1.22; positive = its names lagged the market); long share 52%. Raw: long 8.73%, short -7.10%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 68% | 1.11% | 1.59 | 0.33 |
| mid | 15% | 0.25% | 0.38 | 0.34 |
| high | 17% | 0.27% | 0.43 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| OSTK@2004-01-02 | OSTK | 0.032% | 1.9% | 2180 |
| WRLD@2004-01-02 | WRLD | 0.028% | 1.7% | 2480 |
| ICPT@2012-10-11 | ICPT | 0.028% | 1.7% | 2009 |
| CVEw@2009-11-17 | CVE | 0.027% | 1.7% | 2307 |
| CLVS@2011-11-16 | CLVS | 0.027% | 1.7% | 1913 |
| UCO@2004-01-02 | AROC | 0.026% | 1.6% | 2011 |
| MBI@2004-01-02 | MBI | 0.025% | 1.5% | 2517 |
| MDCO@2004-01-02 |  | 0.025% | 1.5% | 2005 |
| VVI@2004-01-02 | VVI | 0.025% | 1.5% | 2517 |
| SGMS@2004-01-02 | SGMS | 0.025% | 1.5% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00092 | 281.1% | 0.2594% | 1.6% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00098 | 193.5% | -0.1902% | -1.2% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00110 | 124.5% | 0.1366% | 0.8% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00091 | 130.4% | -0.1192% | -0.7% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00071 | 151.2% | 0.1066% | 0.7% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00073 | 145.0% | -0.1057% | -0.6% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00088 | 119.6% | 0.1051% | 0.6% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.00096 | 98.0% | -0.0941% | -0.6% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.00097 | 92.6% | -0.0899% | -0.6% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00083 | 108.0% | -0.0896% | -0.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.48 | 0.25 | 0.11 |

## Trials

Trials in this window, every evaluation counted: **57,962**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
