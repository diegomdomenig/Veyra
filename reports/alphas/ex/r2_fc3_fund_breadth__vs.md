# r2_fc3_fund_breadth__vs

The main score sized by inverse volatility.

Family FU-C, catalogue idea FC3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.63** |
| Sharpe, gross, unsmoothed | 0.63 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.50 / 0.50 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.65 / 0.65 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -100% / 11% / 9% |
| rank IC (1 session ahead), mean | 0.0079 |
| IC information ratio, annualised | 2.32 |
| IC t-stat (Newey-West, 10 lags) | 6.86 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 8% |
| event IC (scored names only), mean / t-stat | 0.0083 / 6.78 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.95 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.63 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.19 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.19 |
| Sharpe, net, traded one session later | 0.06 |
| Sharpe, net of the cost model ($100M) | -0.23 |
| annual return, net of 5 bps | 0.36% |
| daily turnover | 4.7% |
| cost-model cost a year | 1.39% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.86% / 0.33% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 78% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.63 | 0.52 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.63 | 0.52 |
| residual Sharpe after momentum and reversal | 0.50 | 0.70 |
| Sharpe, gross, returns clipped at ±30% | 0.65 | 0.55 |
| rank IC x 100 | 0.79 | 0.89 |
| IC t-stat | 6.86 | 6.73 |
| P&L t-stat, gross, unsmoothed | 1.95 | 1.60 |
| Sharpe, gross, best-net half-life | 0.63 | 0.52 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.19 | 0.17 |
| best-net half-life | 0 | 0 |
| style R² | 0.59 | 0.64 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.63 | **0.50** | 0.33 | 0.01 | 0.60 |
| unsmoothed (h0) | 0.63 | 0.50 | 0.33 | 0.01 | 0.60 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.20 | 0.07 | 0.01 | -0.01 | -0.05 | 0.67 | -0.05 | 0.22 | 0.22 | -0.30 | -0.28 | -0.15 | -0.17 | 0.39 | 0.59 | -0.18 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.19 | 0.63 | 0.36% | 0.59% | 4.7% |
| 2 | 0.11 | 0.49 | 0.20% | 0.50% | 4.0% |
| 5 | 0.07 | 0.44 | 0.14% | 0.47% | 3.7% |
| 10 | 0.07 | 0.42 | 0.13% | 0.44% | 3.5% |
| 20 | 0.08 | 0.41 | 0.15% | 0.41% | 3.2% |
| 40 | 0.12 | 0.43 | 0.24% | 0.38% | 3.0% |
| 60 | 0.15 | 0.46 | 0.31% | 0.36% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.79 | 0.74 | 0.71 | 0.71 | 0.70 | 0.68 | 0.67 | 0.67 | 0.66 | 0.65 | 0.66 | 0.65 | 0.64 | 0.63 | 0.62 | 0.61 | 0.62 | 0.62 | 0.60 | 0.59 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.96 | 1.61 | 1.03 | 1.61 | 1.03 | 1.61 | 1.03 |
| 2013 | 0.59 | 1.37 | 0.62 | 1.37 | 0.62 | 1.37 | 0.62 |
| 2014 | 0.74 | 1.23 | 0.40 | 1.23 | 0.40 | 1.23 | 0.40 |
| 2015 | 1.44 | 1.83 | 1.37 | 1.83 | 1.37 | 1.83 | 1.37 |
| 2016 | 0.37 | -1.03 | -1.48 | -1.03 | -1.48 | -1.03 | -1.48 |
| 2017 | 1.78 | 2.95 | 2.42 | 2.95 | 2.42 | 2.95 | 2.42 |
| 2018 | 0.66 | 1.02 | 0.40 | 1.02 | 0.40 | 1.02 | 0.40 |
| 2019 | -0.01 | -0.65 | -1.17 | -0.65 | -1.17 | -0.65 | -1.17 |
| 2020 | 0.28 | -0.76 | -1.01 | -0.76 | -1.01 | -0.76 | -1.01 |
| 2021 | 1.11 | 1.93 | 1.50 | 1.93 | 1.50 | 1.93 | 1.50 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.63

- Top 1% of name-days: -100% of the gross P&L (11% of the absolute contributions); top 10 names: 9%.
- Returns clipped at ±30%: gross Sharpe 0.65 (return a year 1.24% against 1.20%).
- Against the market: long side 0.86% a year (Sharpe 0.47), short side 0.33% (Sharpe 0.25; positive = its names lagged the market); long share 73%. Raw: long 8.74%, short -7.54%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 21% | 0.25% | 0.32 | 0.30 |
| mid | 53% | 0.63% | 0.76 | 0.32 |
| high | 27% | 0.32% | 0.33 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVCR@2015-10-02 | NVCR | 0.027% | 2.3% | 1113 |
| FIZ@2004-01-02 | FIZZ | 0.026% | 2.2% | 1471 |
| POOL@2004-01-02 | POOL | 0.025% | 2.1% | 2517 |
| GCI@2004-01-02 | TGNA | 0.024% | 2.0% | 2517 |
| DXCM@2005-04-14 | DXCM | 0.024% | 2.0% | 2517 |
| PLXS@2004-01-02 | PLXS | -0.024% | -2.0% | 2517 |
| VRSN@2004-01-02 | VRSN | 0.024% | 2.0% | 2517 |
| PETS@2004-01-23 | PETS | -0.024% | -2.0% | 2517 |
| BECN@2004-09-23 | BECN | 0.023% | 1.9% | 2517 |
| MAN@2004-01-02 | MAN | -0.023% | -1.9% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00061 | 230.9% | 0.1400% | 1.2% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00053 | 172.2% | 0.0911% | 0.8% |  |
| 2015-07-01 | BAX@2004-01-02 | BAX | -0.00202 | -44.4% | 0.0898% | 0.7% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00078 | 112.4% | -0.0872% | -0.7% |  |
| 2019-02-22 | STMP@2004-01-02 | STMP | -0.00144 | -57.8% | 0.0833% | 0.7% |  |
| 2020-08-19 | MNTA@2004-06-22 | MNTA | 0.00115 | 69.2% | 0.0797% | 0.7% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00081 | 95.1% | -0.0771% | -0.6% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00060 | 124.5% | 0.0752% | 0.6% |  |
| 2015-02-06 | XLS@2011-11-01 | XLS | -0.00204 | 36.3% | -0.0739% | -0.6% |  |
| 2021-06-07 | BIIB@2004-01-02 | BIIB | -0.00191 | 38.3% | -0.0732% | -0.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.69 | 0.80 | 0.91 |

## Trials

Trials in this window, every evaluation counted: **20,512**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
