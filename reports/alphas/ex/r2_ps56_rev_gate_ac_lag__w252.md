# r2_ps56_rev_gate_ac_lag__w252

PS56 main with a 252-session window for rho.

Family PS, catalogue idea PS56; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.21** |
| Sharpe, gross, unsmoothed | 0.21 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.31 / 0.31 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.24 / 0.24 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -63% / 11% / 38% |
| rank IC (1 session ahead), mean | 0.0010 |
| IC information ratio, annualised | 0.58 |
| IC t-stat (Newey-West, 10 lags) | 1.76 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0010 / 1.76 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.59 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.37 |
| Sharpe, net of 5 bps/side, best-net half-life | -2.00 |
| Sharpe, net of 5 bps/side, best-gross half-life | -12.23 |
| Sharpe, net, traded one session later | -1.93 |
| Sharpe, net of the cost model ($100M) | -4.90 |
| annual return, net of 5 bps | -3.17% |
| daily turnover | 18.6% |
| cost-model cost a year | 7.03% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.12% / -0.45% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.21 | 0.13 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.21 | 0.13 |
| residual Sharpe after momentum and reversal | 0.31 | 0.29 |
| Sharpe, gross, returns clipped at ±30% | 0.24 | 0.15 |
| rank IC x 100 | 0.10 | 0.11 |
| IC t-stat | 1.76 | 1.57 |
| P&L t-stat, gross, unsmoothed | 0.59 | 0.39 |
| Sharpe, gross, best-net half-life | -0.37 | -0.40 |
| Sharpe, net of 5 bps/side, best-net half-life | -2.00 | -1.79 |
| best-net half-life | 60 | 60 |
| style R² | 0.10 | 0.17 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.21 | **0.31** | 0.00 | -0.05 | 0.02 |
| unsmoothed (h0) | 0.21 | 0.31 | 0.00 | -0.05 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.04 | -0.09 | 0.03 | 0.06 | -0.04 | -0.26 | 0.02 | -0.10 | -0.07 | 0.12 | 0.07 | 0.03 | 0.09 | -0.09 | 0.10 | -1.92 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -12.23 | 0.21 | -15.79% | 15.80% | 125.4% |
| 2 | -6.86 | -0.06 | -10.72% | 10.38% | 82.4% |
| 5 | -5.18 | -0.23 | -7.77% | 7.17% | 56.9% |
| 10 | -4.12 | -0.27 | -5.87% | 5.24% | 41.6% |
| 20 | -3.18 | -0.33 | -4.51% | 3.79% | 30.1% |
| 40 | -2.38 | -0.36 | -3.55% | 2.77% | 21.9% |
| 60 | -2.00 | -0.37 | -3.17% | 2.34% | 18.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.10 | 0.04 | -0.02 | -0.02 | -0.13 | 0.00 | -0.05 | -0.01 | -0.06 | -0.01 | -0.03 | 0.03 | 0.07 | -0.01 | -0.12 | 0.04 | -0.12 | 0.02 | 0.08 | 0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.18 | 1.62 | -17.97 | 1.62 | -17.97 | 1.56 | 0.21 |
| 2013 | 0.22 | 1.72 | -20.29 | 1.72 | -20.29 | -1.20 | -3.27 |
| 2014 | 0.22 | 0.66 | -17.70 | 0.66 | -17.70 | 0.39 | -1.02 |
| 2015 | 0.02 | 0.51 | -15.49 | 0.51 | -15.49 | -0.02 | -2.07 |
| 2016 | 0.16 | 0.68 | -14.95 | 0.68 | -14.95 | 0.20 | -2.18 |
| 2017 | 0.04 | 0.38 | -16.60 | 0.38 | -16.60 | -1.32 | -3.51 |
| 2018 | 0.13 | 0.91 | -15.43 | 0.91 | -15.43 | -1.99 | -3.99 |
| 2019 | -0.09 | -1.29 | -17.69 | -1.29 | -17.69 | -1.04 | -3.05 |
| 2020 | 0.16 | -0.20 | -6.12 | -0.20 | -6.12 | -0.29 | -1.58 |
| 2021 | -0.08 | -0.73 | -10.89 | -0.73 | -10.89 | -0.99 | -2.13 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.21

- Top 1% of name-days: -63% of the gross P&L (11% of the absolute contributions); top 10 names: 38%.
- Returns clipped at ±30%: gross Sharpe 0.24 (return a year 0.28% against 0.27%).
- Against the market: long side -0.00% a year (Sharpe -0.01), short side 0.27% (Sharpe 0.35; positive = its names lagged the market); long share -2%. Raw: long 7.88%, short -7.61%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 103% | 0.27% | 0.39 | 0.33 |
| mid | -24% | -0.06% | -0.08 | 0.33 |
| high | 21% | 0.06% | 0.09 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TRGP@2010-12-07 | TRGP | -0.033% | -12.5% | 2517 |
| SLCA@2012-02-01 | SLCA | 0.031% | 11.5% | 1740 |
| CVNA@2017-04-28 | CVNA | 0.027% | 10.3% | 903 |
| PRTA@2012-12-21 | PRTA | 0.026% | 9.7% | 1911 |
| BECN@2004-09-23 | BECN | 0.025% | 9.5% | 2517 |
| ZGNX@2010-11-23 | ZGNX | 0.025% | 9.4% | 1574 |
| GCO@2004-01-02 | GCO | 0.024% | 9.1% | 2517 |
| SNTA@2007-02-06 | MDGL | -0.023% | -8.7% | 1319 |
| DERM@2014-10-03 |  | -0.023% | -8.6% | 750 |
| WDAY@2012-10-12 | WDAY | 0.023% | 8.5% | 2078 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00093 | 281.1% | 0.2613% | 9.8% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00100 | 193.5% | -0.1938% | -7.3% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00106 | 172.2% | 0.1826% | 6.9% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00070 | 230.9% | -0.1619% | -6.1% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00077 | 168.1% | 0.1288% | 4.9% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00081 | 146.0% | -0.1188% | -4.5% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00077 | 130.0% | -0.1003% | -3.8% |  |
| 2021-01-29 | GME@2004-01-02 | GME | 0.00148 | 67.9% | 0.1002% | 3.8% |  |
| 2021-02-02 | GME@2004-01-02 | GME | 0.00167 | -60.0% | -0.1002% | -3.8% |  |
| 2020-03-19 | GES@2004-01-02 | GES | -0.00073 | 124.5% | -0.0911% | -3.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.13 | 0.05 | 0.09 |

## Trials

Trials in this window, every evaluation counted: **65,690**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
