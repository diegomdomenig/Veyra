# r2_fl34_nt_late_filing_drift__gated

FL34 late-filing drift: minus the sum over the firm's NT 10-K / NT 10-Q notices (known by 15:30, member on the known day, same form within 5 sessions counted once) of weight x 0.5^((t - t0)/h), weight 1.5 for an NT 10-Q and 1 for an NT 10-K, traded from the close of the known day; others 0, sessions with no live notice NaN; ranked only among names with a live notice (others neutral); half-life 42 sessions, kernel cut at 210.

Family FL, catalogue idea FL34; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.32** |
| Sharpe, gross, unsmoothed | 0.07 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.32 / 0.08 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.35 / 0.08 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 54% / 27% / 52% |
| rank IC (1 session ahead), mean | 0.0002 |
| IC information ratio, annualised | 0.12 |
| IC t-stat (Newey-West, 10 lags) | 0.36 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0031 / 0.96 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.22 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.32 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.22 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.22 |
| Sharpe, net, traded one session later | 0.21 |
| Sharpe, net of the cost model ($100M) | -0.17 |
| annual return, net of 5 bps | 1.85% |
| daily turnover | 4.8% |
| cost-model cost a year | 3.94% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -1.07% / 3.75% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.85.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.32 | 0.32 |
| best-gross half-life | 10 | 20 |
| Sharpe, gross, unsmoothed | 0.07 | 0.13 |
| residual Sharpe after momentum and reversal | 0.32 | 0.34 |
| Sharpe, gross, returns clipped at ±30% | 0.35 | 0.42 |
| rank IC x 100 | 0.02 | 0.02 |
| IC t-stat | 0.36 | 0.41 |
| P&L t-stat, gross, unsmoothed | 0.22 | 0.42 |
| Sharpe, gross, best-net half-life | 0.32 | 0.32 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.22 | 0.25 |
| best-net half-life | 20 | 20 |
| style R² | 0.02 | 0.04 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.32 | **0.32** | 0.11 | -0.06 | 0.00 |
| unsmoothed (h0) | 0.07 | 0.08 | 0.08 | -0.09 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.00 | -0.03 | -0.01 | 0.01 | 0.03 | -0.02 | 0.07 | 0.02 | -0.05 | 0.05 | -0.02 | -0.02 | -0.03 | -0.01 | 0.00 | 0.02 | 0.22 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.07 | 0.07 | -0.72% | 1.14% | 9.1% |
| 2 | 0.15 | 0.27 | 1.52% | 0.91% | 7.2% |
| 5 | 0.18 | 0.29 | 1.73% | 0.79% | 6.3% |
| 10 | 0.22 | 0.32 | 1.95% | 0.69% | 5.5% |
| 20 | 0.22 | 0.32 | 1.85% | 0.61% | 4.8% |
| 40 | 0.17 | 0.27 | 1.34% | 0.54% | 4.3% |
| 60 | 0.13 | 0.23 | 0.93% | 0.51% | 4.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.02 | 0.02 | 0.02 | 0.02 | 0.03 | 0.04 | 0.03 | 0.03 | 0.01 | 0.02 | 0.04 | 0.01 | 0.00 | 0.00 | 0.02 | 0.02 | 0.03 | 0.05 | 0.05 | 0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.06 | 1.13 | 1.02 | 0.73 | 0.54 | 0.82 | 0.70 |
| 2013 | -0.06 | -0.84 | -0.95 | -0.16 | -0.31 | -0.82 | -0.92 |
| 2014 | 0.19 | 1.83 | 1.68 | 1.68 | 1.51 | 1.78 | 1.63 |
| 2015 | 0.06 | 1.33 | 1.23 | -0.10 | -0.28 | 1.29 | 1.19 |
| 2016 | -0.22 | -2.09 | -2.22 | -1.94 | -2.12 | -1.75 | -1.88 |
| 2017 | -0.06 | 1.15 | 1.02 | 1.18 | 1.04 | 1.14 | 1.01 |
| 2018 | 0.21 | 0.50 | 0.39 | 0.22 | 0.09 | 0.46 | 0.35 |
| 2019 | -0.15 | 0.60 | 0.46 | 0.57 | 0.41 | 0.52 | 0.39 |
| 2020 | 0.01 | 0.44 | 0.37 | 0.18 | 0.07 | 0.55 | 0.47 |
| 2021 | 0.12 | -0.22 | -0.30 | -1.05 | -1.15 | -0.21 | -0.29 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.32

- Top 1% of name-days: 54% of the gross P&L (27% of the absolute contributions); top 10 names: 52%.
- Returns clipped at ±30%: gross Sharpe 0.35 (return a year 3.07% against 2.89%).
- Against the market: long side -1.36% a year (Sharpe -0.19), short side 4.19% (Sharpe 0.60; positive = its names lagged the market); long share -48%. Raw: long 6.52%, short -3.63%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 130% | 3.75% | 0.55 | 0.52 |
| mid | -12% | -0.33% | -0.06 | 0.32 |
| high | -18% | -0.53% | -0.12 | 0.16 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CRON@2018-02-27 | CRON | 1.338% | 46.2% | 442 |
| APYw@2018-04-27 |  | 1.116% | 38.6% | 156 |
| VREX@2017-01-30 | VREX | 0.914% | 31.6% | 527 |
| TPNL@2018-08-10 | PAYS | -0.684% | -23.6% | 161 |
| NVAX@2004-01-02 | NVAX | -0.677% | -23.4% | 287 |
| SUPN@2012-05-01 | SUPN | -0.573% | -19.8% | 1292 |
| IRTC@2016-10-20 | IRTC | 0.551% | 19.0% | 715 |
| LPSN@2004-01-02 | LPSN | -0.505% | -17.5% | 212 |
| WOR@2004-01-02 | WOR | 0.469% | 16.2% | 1628 |
| THR@2011-05-05 | THR | -0.446% | -15.4% | 441 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-02-13 | MX@2011-03-11 | MX | -0.09808 | -49.9% | 4.8977% | 16.9% |  |
| 2021-01-29 | NVAX@2004-01-02 | NVAX | -0.05591 | 64.9% | -3.6266% | -12.5% |  |
| 2020-05-13 | VREX@2017-01-30 | VREX | -0.10468 | -32.6% | 3.4134% | 11.8% |  |
| 2016-03-01 | OCN@2004-01-02 | OCN | 0.06895 | -44.3% | -3.0563% | -10.6% |  |
| 2018-05-10 | MDCA@2004-01-02 | MDCA | 0.10254 | -29.2% | -2.9939% | -10.4% |  |
| 2020-11-05 | CRON@2018-02-27 | CRON | 0.17325 | 16.7% | 2.8926% | 10.0% |  |
| 2016-02-29 | OCN@2004-01-02 | OCN | 0.07076 | -38.4% | -2.7155% | -9.4% |  |
| 2020-11-06 | CRON@2018-02-27 | CRON | 0.16791 | 16.2% | 2.7141% | 9.4% |  |
| 2017-02-06 | SCOR@2007-06-27 | SCOR | -0.09466 | -28.4% | 2.6903% | 9.3% |  |
| 2013-05-17 | ARUN@2007-03-27 | ARUN | 0.10421 | -25.6% | -2.6688% | -9.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.07

- Top 1% of name-days: 304% of the gross P&L (14% of the absolute contributions); top 10 names: -148%.
- Returns clipped at ±30%: gross Sharpe 0.08 (return a year 0.75% against 0.66%).
- Against the market: long side -3.37% a year (Sharpe -0.45), short side 3.93% (Sharpe 0.53; positive = its names lagged the market); long share -597%. Raw: long 2.79%, short -2.13%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 418% | 2.75% | 0.37 | 0.49 |
| mid | -151% | -0.99% | -0.16 | 0.31 |
| high | -167% | -1.10% | -0.25 | 0.16 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TPNL@2018-08-10 | PAYS | -1.070% | -162.5% | 133 |
| CRON@2018-02-27 | CRON | 1.017% | 154.4% | 197 |
| MWK@2019-06-12 | ATER | -0.694% | -105.4% | 142 |
| VREX@2017-01-30 | VREX | 0.678% | 103.1% | 349 |
| APYw@2018-04-27 |  | 0.678% | 103.0% | 156 |
| THR@2011-05-05 | THR | -0.601% | -91.4% | 210 |
| SUPN@2012-05-01 | SUPN | -0.562% | -85.5% | 657 |
| IRTC@2016-10-20 | IRTC | 0.523% | 79.5% | 388 |
| NVAX@2004-01-02 | NVAX | -0.487% | -74.0% | 171 |
| NNBR@2004-02-06 | NNBR | -0.453% | -68.8% | 358 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-03-01 | XON@2013-08-08 | XON | 0.10538 | -36.5% | -3.8478% | -58.5% |  |
| 2015-02-13 | MX@2011-03-11 | MX | -0.06865 | -49.9% | 3.4278% | 52.1% |  |
| 2017-02-06 | SCOR@2007-06-27 | SCOR | -0.12017 | -28.4% | 3.4156% | 52.0% |  |
| 2020-10-01 | AVM@2004-01-02 | AMAG | -0.07166 | 45.2% | -3.2401% | -49.3% |  |
| 2020-11-05 | CRON@2018-02-27 | CRON | 0.18644 | 16.7% | 3.1129% | 47.4% |  |
| 2018-05-10 | MDCA@2004-01-02 | MDCA | 0.10574 | -29.2% | -3.0873% | -47.0% |  |
| 2020-11-06 | CRON@2018-02-27 | CRON | 0.18718 | 16.2% | 3.0256% | 46.0% |  |
| 2018-11-07 | MDXG@2013-04-25 | MDXG | -0.07310 | -41.2% | 3.0086% | 45.8% |  |
| 2020-05-13 | VREX@2017-01-30 | VREX | -0.08928 | -32.6% | 2.9112% | 44.3% |  |
| 2018-02-16 | SNCR@2006-06-15 | SNCR | 0.13793 | 21.0% | 2.8952% | 44.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.09 | -0.11 | 0.05 |

## Trials

Trials in this window, every evaluation counted: **39,720**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
