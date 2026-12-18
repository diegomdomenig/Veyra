# r2_fc12_expected_sue_next__ctrl_sue_w1

Control on the __lag4_w1 book: the latest surprise sue (clipped +-3): in the pre-release window: from w sessions before the expected next release (t_R of the same fiscal quarter a year earlier + 364 days) until the release, at most 10 sessions after the expected date; sessions with at least 50 such names, w = 1.

Family FU-C, catalogue idea FC12; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.43** |
| Sharpe, gross, unsmoothed | -0.40 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.32 / -0.42 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.44 / -0.48 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -40% / 20% / 40% |
| rank IC (1 session ahead), mean | -0.0003 |
| IC information ratio, annualised | -0.17 |
| IC t-stat (Newey-West, 10 lags) | -0.29 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 2% |
| event IC (scored names only), mean / t-stat | -0.0029 / -0.96 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.26 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.43 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.09 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.09 |
| Sharpe, net, traded one session later | 0.13 |
| Sharpe, net of the cost model ($100M) | -0.30 |
| annual return, net of 5 bps | 0.18% |
| daily turnover | 3.2% |
| cost-model cost a year | 1.17% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.56% / 0.29% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 30% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.43 | 0.11 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.40 | -0.52 |
| residual Sharpe after momentum and reversal | 0.32 | 0.17 |
| Sharpe, gross, returns clipped at ±30% | 0.44 | 0.14 |
| rank IC x 100 | -0.03 | -0.04 |
| IC t-stat | -0.29 | -0.43 |
| P&L t-stat, gross, unsmoothed | -1.26 | -1.55 |
| Sharpe, gross, best-net half-life | 0.43 | 0.11 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.09 | -0.15 |
| best-net half-life | 60 | 60 |
| style R² | 0.21 | 0.38 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.43 | **0.32** | 0.18 | -0.01 | 0.17 |
| unsmoothed (h0) | -0.40 | -0.42 | 0.09 | -0.02 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.15 | -0.02 | 0.06 | -0.02 | 0.03 | 0.36 | 0.01 | 0.18 | 0.12 | -0.16 | -0.18 | 0.03 | -0.13 | 0.22 | 0.21 | -0.17 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.29 | -0.40 | -5.98% | 4.07% | 32.3% |
| 2 | -1.19 | -0.44 | -3.38% | 2.03% | 16.1% |
| 5 | -1.12 | -0.43 | -2.80% | 1.62% | 12.9% |
| 10 | -0.87 | -0.21 | -2.18% | 1.51% | 12.0% |
| 20 | -0.48 | 0.12 | -1.19% | 1.26% | 10.0% |
| 40 | -0.01 | 0.35 | -0.01% | 0.44% | 3.5% |
| 60 | 0.09 | 0.43 | 0.18% | 0.40% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.03 | 0.08 | -0.02 | 0.15 | 0.06 | 0.05 | 0.09 | 0.12 | 0.15 | 0.13 | 0.07 | 0.05 | 0.09 | 0.12 | 0.11 | 0.13 | 0.09 | 0.02 | 0.02 | 0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.01 | 0.76 | 0.39 | 0.40 | -0.67 | 0.76 | 0.39 |
| 2013 | 0.31 | 1.04 | 0.59 | -0.46 | -1.32 | 1.04 | 0.59 |
| 2014 | 0.32 | 1.61 | 1.10 | -0.53 | -1.72 | 1.61 | 1.10 |
| 2015 | 0.02 | 0.58 | 0.23 | -0.57 | -1.42 | 0.58 | 0.23 |
| 2016 | -0.34 | -0.93 | -1.28 | -1.13 | -1.80 | -0.93 | -1.28 |
| 2017 | -0.20 | 0.56 | 0.22 | -0.71 | -1.71 | 0.56 | 0.22 |
| 2018 | -0.45 | 0.63 | 0.30 | -1.97 | -2.94 | 0.63 | 0.30 |
| 2019 | -0.09 | -0.05 | -0.39 | 0.91 | 0.14 | -0.05 | -0.39 |
| 2020 | 0.07 | -0.10 | -0.38 | 0.10 | -0.89 | -0.10 | -0.38 |
| 2021 | 0.10 | 1.17 | 0.85 | 0.30 | -0.88 | 1.17 | 0.85 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.43

- Top 1% of name-days: -40% of the gross P&L (20% of the absolute contributions); top 10 names: 40%.
- Returns clipped at ±30%: gross Sharpe 0.44 (return a year 0.83% against 0.83%).
- Against the market: long side 0.56% a year (Sharpe 0.36), short side 0.29% (Sharpe 0.20; positive = its names lagged the market); long share 66%. Raw: long 8.41%, short -7.58%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 62% | 0.51% | 0.45 | 0.30 |
| mid | 26% | 0.21% | 0.17 | 0.33 |
| high | 13% | 0.11% | 0.10 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | -0.135% | -16.2% | 755 |
| KEM@2010-06-22 |  | 0.116% | 14.0% | 804 |
| EHTH@2006-10-13 | EHTH | 0.112% | 13.4% | 1356 |
| SOLR@2008-07-24 |  | -0.106% | -12.8% | 317 |
| SGMO@2004-01-02 | SGMO | 0.102% | 12.2% | 1837 |
| BEN@2004-01-02 | BEN | 0.097% | 11.6% | 2517 |
| GTI@2004-01-02 | GTI | 0.081% | 9.7% | 691 |
| MXL@2010-03-24 | MXL | -0.074% | -8.8% | 1552 |
| CTXS@2004-01-02 | CTXS | 0.073% | 8.7% | 2517 |
| RRC@2004-01-02 | RRC | 0.069% | 8.3% | 2214 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-11-04 | MXL@2010-03-24 | MXL | -0.02175 | 27.9% | -0.6062% | -7.3% |  |
| 2012-02-23 | GTI@2004-01-02 | GTI | -0.03829 | -14.1% | 0.5389% | 6.5% |  |
| 2018-08-02 | STAA@2004-01-02 | STAA | 0.02238 | 21.5% | 0.4806% | 5.8% |  |
| 2012-02-02 | OTEX@2004-01-02 | OTEX | -0.03030 | 14.7% | -0.4452% | -5.4% |  |
| 2021-09-13 | MWK@2019-06-12 | ATER | -0.00731 | 52.4% | -0.3829% | -4.6% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | 0.00425 | 87.3% | 0.3711% | 4.5% |  |
| 2020-05-12 | NVAX@2004-01-02 | NVAX | -0.00563 | 62.5% | -0.3520% | -4.2% |  |
| 2021-08-27 | MWK@2019-06-12 | ATER | -0.00733 | 47.2% | -0.3460% | -4.2% |  |
| 2017-11-02 | KEM@2010-06-22 | KEM | 0.00909 | -35.6% | -0.3237% | -3.9% |  |
| 2019-01-23 | EHTH@2006-10-13 | EHTH | 0.02437 | 12.9% | 0.3141% | 3.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.40

- Top 1% of name-days: 44% of the gross P&L (16% of the absolute contributions); top 10 names: 21%.
- Returns clipped at ±30%: gross Sharpe -0.48 (return a year -2.12% against -1.84%).
- Against the market: long side -1.77% a year (Sharpe -0.49), short side -0.01% (Sharpe -0.00; positive = its names lagged the market); long share 100%. Raw: long 1.62%, short -3.46%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 6% | -0.10% | -0.03 | 0.09 |
| mid | 55% | -1.01% | -0.36 | 0.10 |
| high | 39% | -0.72% | -0.27 | 0.11 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PBYI@2012-10-19 | PBYI | 0.268% | -14.6% | 44 |
| PTCT@2013-06-20 | PTCT | -0.248% | 13.5% | 50 |
| ASPS@2009-08-10 | ASPS | -0.205% | 11.2% | 92 |
| DXPE@2004-01-02 | DXPE | 0.194% | -10.6% | 57 |
| ATHN@2007-09-20 |  | -0.193% | 10.5% | 79 |
| MYGN@2004-01-02 | MYGN | -0.166% | 9.0% | 76 |
| DEPO@2004-01-02 | DEPO | -0.164% | 8.9% | 40 |
| TASR@2004-01-02 | AXON | -0.132% | 7.2% | 91 |
| AVII@2004-01-02 | SRPT | 0.130% | -7.1% | 69 |
| MWK@2019-06-12 | ATER | 0.126% | -6.9% | 8 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-08-10 | DXPE@2004-01-02 | DXPE | 0.03599 | 58.3% | 2.0965% | -11.4% |  |
| 2016-03-01 | ASPS@2009-08-10 | ASPS | 0.05292 | -28.4% | -1.5029% | 8.2% |  |
| 2013-11-12 | AVII@2004-01-02 | SRPT | -0.02299 | -64.0% | 1.4718% | -8.0% |  |
| 2016-03-01 | PTCT@2013-06-20 | PTCT | 0.04632 | -30.5% | -1.4106% | 7.7% |  |
| 2016-08-10 | MYGN@2004-01-02 | MYGN | 0.03974 | -33.1% | -1.3165% | 7.2% |  |
| 2019-03-01 | PBYI@2012-10-19 | PBYI | 0.03279 | 40.0% | 1.3112% | -7.2% |  |
| 2020-05-12 | NVAX@2004-01-02 | NVAX | -0.02009 | 62.5% | -1.2565% | 6.9% |  |
| 2021-05-10 | TTD@2016-09-21 | TTD | 0.04834 | -26.0% | -1.2559% | 6.9% |  |
| 2021-08-09 | MWK@2019-06-12 | ATER | -0.03571 | -33.3% | 1.1889% | -6.5% |  |
| 2013-11-08 | SNTS@2004-04-01 | SNTS | 0.03131 | 37.6% | 1.1771% | -6.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.00 | 0.02 | -0.12 |

## Trials

Trials in this window, every evaluation counted: **63,016**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
