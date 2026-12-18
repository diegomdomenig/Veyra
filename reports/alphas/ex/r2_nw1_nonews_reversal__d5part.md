# r2_nw1_nonews_reversal__d5part

Minus the sum over t-5 .. t-1 of z on NONEWS sessions only (news-day moves left out of the sum); no non-LIST article known by 15:30 of t.

Family NW, catalogue idea NW1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.89** |
| Sharpe, gross, unsmoothed | 0.89 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.43 / 0.43 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.91 / 0.91 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 63% / 13% / 1% |
| rank IC (1 session ahead), mean | 0.0001 |
| IC information ratio, annualised | 0.02 |
| IC t-stat (Newey-West, 10 lags) | 0.07 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0002 / 0.13 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.19 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.61 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.06 |
| Sharpe, net of 5 bps/side, best-gross half-life | -2.05 |
| Sharpe, net, traded one session later | -0.05 |
| Sharpe, net of the cost model ($100M) | -0.68 |
| annual return, net of 5 bps | 0.20% |
| daily turnover | 12.7% |
| cost-model cost a year | 4.11% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.16% / 0.90% |
| beta to the equal-weighted market | 0.05 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.89 | 0.73 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.89 | 0.73 |
| residual Sharpe after momentum and reversal | 0.43 | 0.34 |
| Sharpe, gross, returns clipped at ±30% | 0.91 | 0.75 |
| rank IC x 100 | 0.01 | 0.13 |
| IC t-stat | 0.07 | 0.70 |
| P&L t-stat, gross, unsmoothed | 2.19 | 1.88 |
| Sharpe, gross, best-net half-life | 0.61 | 0.44 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.06 | 0.05 |
| best-net half-life | 20 | 20 |
| style R² | 0.54 | 0.52 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.89 | **0.43** | 0.03 | 0.83 | 0.91 |
| unsmoothed (h0) | 0.89 | 0.43 | 0.03 | 0.83 | 0.91 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.31 | 0.33 | 0.02 | -0.12 | 0.06 | 0.24 | -0.38 | -0.49 | -0.13 | -0.30 | 0.21 | 0.30 | 0.23 | 0.22 | -0.06 | 0.54 | -0.69 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.05 | 0.89 | -6.68% | 9.34% | 74.2% |
| 2 | -0.67 | 0.81 | -2.15% | 4.48% | 35.5% |
| 5 | -0.24 | 0.78 | -0.76% | 3.01% | 23.9% |
| 10 | 0.01 | 0.77 | 0.04% | 2.19% | 17.4% |
| 20 | 0.06 | 0.61 | 0.20% | 1.60% | 12.7% |
| 40 | -0.02 | 0.38 | -0.09% | 1.21% | 9.6% |
| 60 | -0.10 | 0.24 | -0.39% | 1.04% | 8.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.01 | 0.01 | 0.02 | -0.08 | -0.10 | -0.07 | -0.04 | 0.03 | 0.07 | 0.12 | 0.07 | 0.07 | 0.06 | -0.00 | 0.04 | 0.05 | -0.07 | -0.07 | -0.08 | -0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.30 | 2.49 | -3.17 | 2.49 | -3.17 | 1.90 | 1.07 |
| 2013 | 0.27 | 2.58 | -3.96 | 2.58 | -3.96 | 0.23 | -0.73 |
| 2014 | -0.30 | -0.74 | -4.73 | -0.74 | -4.73 | -0.57 | -1.17 |
| 2015 | -0.17 | 0.47 | -3.14 | 0.47 | -3.14 | -0.79 | -1.31 |
| 2016 | -0.52 | -0.74 | -4.55 | -0.74 | -4.55 | 1.03 | 0.33 |
| 2017 | 0.21 | 1.00 | -3.58 | 1.00 | -3.58 | 1.41 | 0.64 |
| 2018 | 0.23 | 1.49 | -3.03 | 1.49 | -3.03 | -0.18 | -0.87 |
| 2019 | -0.59 | -0.74 | -4.72 | -0.74 | -4.72 | 1.83 | 1.14 |
| 2020 | 0.46 | 2.10 | 0.71 | 2.10 | 0.71 | 0.64 | 0.35 |
| 2021 | 0.21 | 1.26 | -1.13 | 1.26 | -1.13 | 1.54 | 1.00 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.89

- Top 1% of name-days: 63% of the gross P&L (13% of the absolute contributions); top 10 names: 1%.
- Returns clipped at ±30%: gross Sharpe 0.91 (return a year 2.94% against 2.91%).
- Against the market: long side 1.67% a year (Sharpe 0.96), short side 1.25% (Sharpe 0.72; positive = its names lagged the market); long share 57%. Raw: long 9.55%, short -6.63%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 13% | 0.37% | 0.26 | 0.37 |
| mid | 47% | 1.37% | 0.93 | 0.35 |
| high | 40% | 1.18% | 1.05 | 0.29 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CWEI@2004-01-02 |  | -0.040% | -1.4% | 1246 |
| ICPT@2012-10-11 | ICPT | -0.037% | -1.3% | 1749 |
| UNFI@2004-01-02 | UNFI | -0.033% | -1.1% | 2298 |
| BMRN@2004-01-02 | BMRN | 0.031% | 1.1% | 2152 |
| CHRS@2014-11-06 | CHRS | 0.031% | 1.1% | 1379 |
| ACHC@2011-11-01 | ACHC | 0.030% | 1.0% | 2116 |
| TGI@2004-01-02 | TGI | 0.030% | 1.0% | 2304 |
| CVI@2007-10-23 | CVI | -0.028% | -1.0% | 2373 |
| HHCw@2010-11-05 | HHC | 0.028% | 1.0% | 2400 |
| HOLI@2008-08-01 | HOLI | 0.028% | 1.0% | 2303 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00083 | 281.1% | -0.2323% | -0.8% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00096 | 230.9% | 0.2221% | 0.8% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00211 | 95.1% | -0.2004% | -0.7% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | 0.00195 | 84.4% | 0.1647% | 0.6% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00128 | 119.6% | 0.1536% | 0.5% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | 0.00144 | 95.9% | 0.1384% | 0.5% |  |
| 2012-10-22 | OSG@2004-01-02 | OSG | 0.00211 | -62.2% | -0.1309% | -0.4% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00088 | 145.0% | 0.1276% | 0.4% |  |
| 2020-02-20 | STMP@2004-01-02 | STMP | -0.00188 | 65.5% | -0.1233% | -0.4% |  |
| 2016-09-29 | ITCI@2014-01-31 | ITCI | 0.00193 | -63.6% | -0.1226% | -0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.26 | 0.02 | 0.29 |

## Trials

Trials in this window, every evaluation counted: **16,186**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
