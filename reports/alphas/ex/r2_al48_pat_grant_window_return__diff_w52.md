# r2_al48_pat_grant_window_return__diff_w52

AL48: market verdict on grant days, r_g = 3-day industry-adjusted return from the grant Tuesday / (sqrt 3 * sigma63), clipped +-4, usable from g+3; E_pat (5+ patents in 3 years); names in E without a grant week score 0; grant weeks against the company's own non-grant Tuesdays over 52 weeks, (mean_g - mean_p) / sqrt(1/n_g + 1/n_p).

Family AL, catalogue idea AL48; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.12** |
| Sharpe, gross, unsmoothed | -0.12 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.05 / -0.05 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.06 / -0.06 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 219% / 11% / 1% |
| rank IC (1 session ahead), mean | -0.0002 |
| IC information ratio, annualised | -0.07 |
| IC t-stat (Newey-West, 10 lags) | -0.20 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 10% |
| event IC (scored names only), mean / t-stat | -0.0003 / -0.34 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.37 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.21 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.51 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.67 |
| Sharpe, net, traded one session later | -0.53 |
| Sharpe, net of the cost model ($100M) | -0.81 |
| annual return, net of 5 bps | -0.91% |
| daily turnover | 2.3% |
| cost-model cost a year | 0.81% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.16% / -1.52% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 35% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.12 | -0.03 |
| best-gross half-life | 0 | 2 |
| Sharpe, gross, unsmoothed | -0.12 | -0.03 |
| residual Sharpe after momentum and reversal | -0.05 | -0.01 |
| Sharpe, gross, returns clipped at ±30% | -0.06 | 0.01 |
| rank IC x 100 | -0.02 | 0.01 |
| IC t-stat | -0.20 | 0.13 |
| P&L t-stat, gross, unsmoothed | -0.37 | -0.11 |
| Sharpe, gross, best-net half-life | -0.21 | -0.09 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.51 | -0.37 |
| best-net half-life | 60 | 60 |
| style R² | 0.04 | 0.07 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.12 | **-0.05** | -0.05 | -0.01 | 0.02 |
| unsmoothed (h0) | -0.12 | -0.05 | -0.05 | -0.01 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.02 | -0.05 | -0.02 | 0.01 | -0.03 | -0.15 | 0.05 | -0.13 | 0.02 | 0.06 | 0.08 | 0.04 | 0.08 | -0.06 | 0.04 | -0.46 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.67 | -0.12 | -1.10% | 0.65% | 5.1% |
| 2 | -0.57 | -0.13 | -0.93% | 0.46% | 3.7% |
| 5 | -0.57 | -0.18 | -0.94% | 0.39% | 3.1% |
| 10 | -0.58 | -0.22 | -0.96% | 0.35% | 2.7% |
| 20 | -0.59 | -0.26 | -1.00% | 0.32% | 2.5% |
| 40 | -0.55 | -0.23 | -0.95% | 0.30% | 2.3% |
| 60 | -0.51 | -0.21 | -0.91% | 0.29% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.02 | -0.03 | -0.03 | -0.03 | -0.03 | -0.03 | -0.03 | -0.05 | -0.03 | -0.03 | -0.03 | -0.02 | -0.03 | -0.04 | -0.04 | -0.04 | -0.03 | -0.02 | -0.03 | -0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.24 | -0.26 | -0.79 | -0.26 | -0.79 | -0.70 | -0.99 |
| 2013 | 0.54 | 0.78 | 0.16 | 0.78 | 0.16 | 0.21 | -0.13 |
| 2014 | -0.19 | -0.43 | -0.99 | -0.43 | -0.99 | -1.14 | -1.43 |
| 2015 | -0.09 | 0.38 | -0.25 | 0.38 | -0.25 | -1.47 | -1.83 |
| 2016 | 0.22 | 0.69 | 0.11 | 0.69 | 0.11 | 1.85 | 1.52 |
| 2017 | -0.04 | -1.32 | -1.89 | -1.32 | -1.89 | -0.60 | -0.91 |
| 2018 | -0.02 | 0.21 | -0.38 | 0.21 | -0.38 | -0.30 | -0.63 |
| 2019 | 0.32 | -0.09 | -0.64 | -0.09 | -0.64 | 0.08 | -0.23 |
| 2020 | -0.15 | -0.39 | -0.87 | -0.39 | -0.87 | -0.43 | -0.72 |
| 2021 | -0.52 | -0.51 | -0.99 | -0.51 | -0.99 | 0.25 | 0.00 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.12

- Top 1% of name-days: 219% of the gross P&L (11% of the absolute contributions); top 10 names: 1%.
- Returns clipped at ±30%: gross Sharpe -0.06 (return a year -0.10% against -0.20%).
- Against the market: long side 1.34% a year (Sharpe 0.56), short side -1.53% (Sharpe -0.60; positive = its names lagged the market); long share -690%. Raw: long 9.19%, short -9.39%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -41% | 0.08% | 0.08 | 0.26 |
| mid | 81% | -0.16% | -0.14 | 0.32 |
| high | 60% | -0.12% | -0.13 | 0.42 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | 0.103% | -51.9% | 2517 |
| AVII@2004-01-02 | SRPT | -0.079% | 39.6% | 2328 |
| TEX@2004-01-02 | TEX | -0.076% | 38.1% | 2517 |
| ICPT@2012-10-11 | ICPT | -0.073% | 37.0% | 2014 |
| HTI@2004-11-01 | HALO | -0.072% | 36.3% | 2517 |
| SGMS@2004-01-02 | SGMS | -0.069% | 34.6% | 2517 |
| EXAS@2004-01-02 | EXAS | 0.068% | -34.5% | 2511 |
| MRNA@2018-12-07 | MRNA | 0.067% | -33.9% | 525 |
| MODI@2004-01-02 | MOD | 0.064% | -32.4% | 2075 |
| ZONA@2004-01-02 | RPRX | 0.063% | -31.6% | 668 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00348 | 199.7% | -0.6942% | 35.0% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00235 | 295.4% | 0.6933% | -35.0% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00251 | 168.1% | -0.4227% | 21.3% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00148 | 281.1% | -0.4165% | 21.0% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00274 | 119.6% | -0.3272% | 16.5% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00114 | 230.9% | -0.2630% | 13.3% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00226 | 112.2% | -0.2540% | 12.8% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00265 | 95.1% | -0.2521% | 12.7% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00291 | -84.5% | 0.2458% | -12.4% | yes |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00165 | 145.0% | -0.2395% | 12.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.08 | -0.11 | 0.08 |

## Trials

Trials in this window, every evaluation counted: **43,990**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
