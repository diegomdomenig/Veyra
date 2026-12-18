# r2_fq46_intangible_adj_bp__xbp_init

__xbp with the extrapolated start values (__init).

Family FU-Q, catalogue idea FQ46; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.22** |
| Sharpe, gross, unsmoothed | 1.22 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.34 / 1.34 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.18 / 1.18 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 67% / 12% / 10% |
| rank IC (1 session ahead), mean | -0.0003 |
| IC information ratio, annualised | -0.16 |
| IC t-stat (Newey-West, 10 lags) | -0.48 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0003 / -0.48 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.61 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 1.17 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.78 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.68 |
| Sharpe, net, traded one session later | 0.74 |
| Sharpe, net of the cost model ($100M) | 0.42 |
| annual return, net of 5 bps | 1.11% |
| daily turnover | 2.4% |
| cost-model cost a year | 0.81% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.37% / 0.29% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 91% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.67.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.22 | 0.83 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.22 | 0.83 |
| residual Sharpe after momentum and reversal | 1.34 | 0.78 |
| Sharpe, gross, returns clipped at ±30% | 1.18 | 0.72 |
| rank IC x 100 | -0.03 | -0.26 |
| IC t-stat | -0.48 | -2.41 |
| P&L t-stat, gross, unsmoothed | 3.61 | 2.58 |
| Sharpe, gross, best-net half-life | 1.17 | 0.79 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.78 | 0.53 |
| best-net half-life | 2 | 2 |
| style R² | 0.16 | 0.59 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.22 | **1.34** | -0.01 | -0.05 | 0.02 |
| unsmoothed (h0) | 1.22 | 1.34 | -0.01 | -0.05 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.11 | -0.03 | 0.14 | 0.01 | 0.04 | 0.01 | -0.06 | 0.16 | -0.04 | -0.06 | -0.04 | -0.04 | -0.22 | -0.23 | 0.04 | 0.16 | 1.32 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.68 | 1.22 | 0.97% | 0.51% | 4.1% |
| 2 | 0.78 | 1.17 | 1.11% | 0.31% | 2.4% |
| 5 | 0.76 | 1.13 | 1.08% | 0.27% | 2.1% |
| 10 | 0.73 | 1.08 | 1.03% | 0.25% | 2.0% |
| 20 | 0.71 | 1.06 | 1.00% | 0.24% | 1.9% |
| 40 | 0.71 | 1.06 | 0.99% | 0.24% | 1.9% |
| 60 | 0.72 | 1.07 | 1.00% | 0.24% | 1.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.03 | -0.04 | -0.04 | -0.05 | -0.05 | -0.05 | -0.06 | -0.06 | -0.06 | -0.06 | -0.06 | -0.07 | -0.07 | -0.07 | -0.07 | -0.07 | -0.07 | -0.07 | -0.07 | -0.07 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.21 | 0.37 | -0.34 | 0.37 | -0.34 | 0.35 | -0.14 |
| 2013 | -0.20 | 1.74 | 0.98 | 1.74 | 0.98 | 1.76 | 1.22 |
| 2014 | 0.06 | 1.58 | 0.93 | 1.58 | 0.93 | 1.66 | 1.19 |
| 2015 | -0.38 | 0.62 | -0.06 | 0.62 | -0.06 | 0.46 | -0.02 |
| 2016 | 0.21 | 1.29 | 0.73 | 1.29 | 0.73 | 1.21 | 0.80 |
| 2017 | -0.18 | 0.51 | -0.06 | 0.51 | -0.06 | 0.47 | 0.05 |
| 2018 | 0.40 | 2.53 | 1.95 | 2.53 | 1.95 | 2.47 | 2.04 |
| 2019 | -0.54 | -0.50 | -1.05 | -0.50 | -1.05 | -0.53 | -0.94 |
| 2020 | 0.03 | 1.46 | 1.09 | 1.46 | 1.09 | 1.31 | 1.04 |
| 2021 | 0.48 | 2.64 | 2.14 | 2.64 | 2.14 | 2.67 | 2.30 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.22

- Top 1% of name-days: 67% of the gross P&L (12% of the absolute contributions); top 10 names: 10%.
- Returns clipped at ±30%: gross Sharpe 1.18 (return a year 1.61% against 1.73%).
- Against the market: long side 1.39% a year (Sharpe 1.50), short side 0.34% (Sharpe 0.32; positive = its names lagged the market); long share 80%. Raw: long 9.28%, short -7.54%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 59% | 1.02% | 1.06 | 0.33 |
| mid | 1% | 0.02% | 0.02 | 0.34 |
| high | 40% | 0.70% | 1.03 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | 0.058% | 3.4% | 2327 |
| NFLX@2004-01-02 | NFLX | 0.055% | 3.2% | 2517 |
| BOOT@2014-10-30 | BOOT | -0.042% | -2.4% | 1471 |
| SGMS@2004-01-02 | SGMS | -0.041% | -2.4% | 2517 |
| URI@2004-01-02 | URI | -0.037% | -2.1% | 2517 |
| INSM@2004-01-02 | INSM | 0.036% | 2.1% | 2054 |
| RCAP@2013-06-05 | RCAP | 0.035% | 2.0% | 252 |
| EXAS@2004-01-02 | EXAS | 0.034% | 2.0% | 2516 |
| ALNY@2004-05-28 | ALNY | 0.034% | 2.0% | 2517 |
| MED@2004-01-02 | MED | 0.033% | 1.9% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00107 | 199.7% | 0.2131% | 1.2% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00090 | 230.9% | 0.2073% | 1.2% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00069 | 295.4% | -0.2033% | -1.2% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00101 | 193.5% | 0.1960% | 1.1% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00067 | 281.1% | -0.1887% | -1.1% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00107 | 171.6% | 0.1841% | 1.1% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00099 | 170.8% | 0.1683% | 1.0% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00102 | 145.0% | -0.1476% | -0.9% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00085 | 172.2% | 0.1459% | 0.8% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00163 | -87.3% | 0.1423% | 0.8% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.12 | 0.02 | 0.01 |

## Trials

Trials in this window, every evaluation counted: **49,842**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
