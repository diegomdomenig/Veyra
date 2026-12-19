# r2_an35_pt_breadth__xown_small

As xown, ranks 1,001-2,000 only.

Family AN, catalogue idea AN35; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.76** |
| Sharpe, gross, unsmoothed | 0.76 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.53 / 0.53 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.77 / 0.77 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 37% / 14% / -7% |
| rank IC (1 session ahead), mean | 0.0013 |
| IC information ratio, annualised | 0.69 |
| IC t-stat (Newey-West, 10 lags) | 2.23 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0030 / 2.65 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.52 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.40 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.16 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.06 |
| Sharpe, net, traded one session later | 0.15 |
| Sharpe, net of the cost model ($100M) | -0.32 |
| annual return, net of 5 bps | 0.51% |
| daily turnover | 3.8% |
| cost-model cost a year | 1.99% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.87% / 0.36% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.76 | 0.77 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.76 | 0.77 |
| residual Sharpe after momentum and reversal | 0.53 | 0.63 |
| Sharpe, gross, returns clipped at ±30% | 0.77 | 0.80 |
| rank IC x 100 | 0.13 | 0.21 |
| IC t-stat | 2.23 | 3.24 |
| P&L t-stat, gross, unsmoothed | 2.52 | 2.49 |
| Sharpe, gross, best-net half-life | 0.40 | 0.52 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.16 | 0.30 |
| best-net half-life | 60 | 60 |
| style R² | 0.31 | 0.30 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.76 | **0.53** | 0.29 | 0.16 | 0.17 |
| unsmoothed (h0) | 0.76 | 0.53 | 0.29 | 0.16 | 0.17 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | -0.06 | 0.08 | -0.03 | 0.02 | -0.04 | 0.52 | -0.13 | 0.22 | 0.10 | -0.22 | -0.17 | -0.11 | -0.14 | 0.17 | 0.31 | -0.19 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.06 | 0.76 | 0.21% | 2.17% | 17.2% |
| 2 | 0.15 | 0.59 | 0.49% | 1.25% | 10.0% |
| 5 | 0.09 | 0.46 | 0.28% | 0.97% | 7.7% |
| 10 | 0.00 | 0.33 | 0.01% | 0.79% | 6.3% |
| 20 | 0.02 | 0.30 | 0.05% | 0.64% | 5.1% |
| 40 | 0.10 | 0.35 | 0.30% | 0.53% | 4.2% |
| 60 | 0.16 | 0.40 | 0.51% | 0.48% | 3.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.13 | 0.14 | 0.15 | 0.16 | 0.13 | 0.13 | 0.11 | 0.10 | 0.10 | 0.12 | 0.11 | 0.11 | 0.06 | 0.06 | 0.08 | 0.08 | 0.08 | 0.08 | 0.06 | 0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.07 | 0.36 | -0.58 | 0.36 | -0.58 | -0.00 | -0.26 |
| 2013 | 0.36 | 2.15 | 1.08 | 2.15 | 1.08 | 2.63 | 2.29 |
| 2014 | 0.16 | 0.74 | -0.11 | 0.74 | -0.11 | 1.47 | 1.16 |
| 2015 | -0.14 | 1.40 | 0.66 | 1.40 | 0.66 | -1.25 | -1.61 |
| 2016 | -0.28 | -0.28 | -0.95 | -0.28 | -0.95 | -0.41 | -0.69 |
| 2017 | 0.07 | 0.63 | 0.05 | 0.63 | 0.05 | -0.20 | -0.42 |
| 2018 | 0.05 | 0.89 | 0.20 | 0.89 | 0.20 | 0.40 | 0.18 |
| 2019 | 0.11 | -0.76 | -1.41 | -0.76 | -1.41 | -1.40 | -1.65 |
| 2020 | 0.31 | 1.06 | 0.46 | 1.06 | 0.46 | 0.43 | 0.27 |
| 2021 | 0.62 | 2.03 | 1.35 | 2.03 | 1.35 | 2.38 | 2.18 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.76

- Top 1% of name-days: 37% of the gross P&L (14% of the absolute contributions); top 10 names: -7%.
- Returns clipped at ±30%: gross Sharpe 0.77 (return a year 2.55% against 2.63%).
- Against the market: long side 2.37% a year (Sharpe 0.67), short side 0.25% (Sharpe 0.07; positive = its names lagged the market); long share 90%. Raw: long 10.26%, short -7.63%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 66% | 1.73% | 0.85 | 0.44 |
| mid | 27% | 0.71% | 0.30 | 0.48 |
| high | 7% | 0.19% | 0.13 | 0.08 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ZYNE@2015-08-05 | ZYNE | -0.257% | -9.8% | 481 |
| BCRX@2004-01-02 | BCRX | -0.153% | -5.8% | 700 |
| TDSC@2004-01-02 | DDD | -0.138% | -5.3% | 1332 |
| PBYI@2012-10-19 | PBYI | 0.134% | 5.1% | 847 |
| CWEI@2004-01-02 | CWEI | -0.131% | -5.0% | 844 |
| GPRO@2014-06-26 | GPRO | 0.122% | 4.6% | 866 |
| WLL@2004-01-02 | WLL | 0.116% | 4.4% | 829 |
| GBT@2015-08-12 | GBT | 0.114% | 4.3% | 904 |
| INSM@2004-01-02 | INSM | 0.109% | 4.1% | 1081 |
| HTI@2004-11-01 | HALO | -0.105% | -4.0% | 1170 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-28 | ZYNE@2015-08-05 | ZYNE | -0.02592 | 52.5% | -1.3608% | -5.2% |  |
| 2017-08-04 | AAOI@2013-09-26 | AAOI | 0.02549 | -34.1% | -0.8685% | -3.3% |  |
| 2018-04-23 | PRTA@2012-12-21 | PRTA | -0.01066 | -68.8% | 0.7334% | 2.8% |  |
| 2016-09-19 | AVII@2004-01-02 | SRPT | 0.00988 | 73.9% | 0.7297% | 2.8% |  |
| 2017-03-02 | ADPT@2014-06-25 | ADPT | -0.01248 | -57.4% | 0.7166% | 2.7% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00534 | 119.6% | 0.6389% | 2.4% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00373 | 170.8% | 0.6374% | 2.4% |  |
| 2017-08-04 | CARA@2014-01-31 | CARA | -0.02730 | 22.9% | -0.6241% | -2.4% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00287 | 199.7% | -0.5726% | -2.2% |  |
| 2016-02-08 | BCRX@2004-01-02 | BCRX | 0.00787 | -71.0% | -0.5590% | -2.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.13 | 0.15 | 0.06 |

## Trials

Trials in this window, every evaluation counted: **92,787**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
