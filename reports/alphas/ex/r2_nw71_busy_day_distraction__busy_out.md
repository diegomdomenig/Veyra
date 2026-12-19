# r2_nw71_busy_day_distraction__busy_out

Busy dummy on the outside-sic2 B: z[k] on events with B_out >= 0.8 only (variants c and d).

Family NW, catalogue idea NW71; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.20** |
| Sharpe, gross, unsmoothed | -0.37 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.11 / -0.31 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.15 / -0.37 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 55% / 25% / -37% |
| rank IC (1 session ahead), mean | -0.0006 |
| IC information ratio, annualised | -0.41 |
| IC t-stat (Newey-West, 10 lags) | -0.81 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0043 / -1.25 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.14 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.20 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.05 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.05 |
| Sharpe, net, traded one session later | 0.00 |
| Sharpe, net of the cost model ($100M) | -0.38 |
| annual return, net of 5 bps | -0.12% |
| daily turnover | 3.0% |
| cost-model cost a year | 1.23% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.57% / -0.05% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 36% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.20 | 0.24 |
| best-gross half-life | 40 | 40 |
| Sharpe, gross, unsmoothed | -0.37 | -0.13 |
| residual Sharpe after momentum and reversal | 0.11 | 0.25 |
| Sharpe, gross, returns clipped at ±30% | 0.15 | 0.19 |
| rank IC x 100 | -0.06 | 0.07 |
| IC t-stat | -0.81 | 1.07 |
| P&L t-stat, gross, unsmoothed | -1.14 | -0.43 |
| Sharpe, gross, best-net half-life | 0.20 | 0.24 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.05 | 0.02 |
| best-net half-life | 60 | 40 |
| style R² | 0.05 | 0.05 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.20 | **0.11** | 0.08 | 0.04 | 0.02 |
| unsmoothed (h0) | -0.37 | -0.31 | 0.02 | -0.11 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.00 | 0.02 | -0.03 | 0.08 | -0.06 | 0.03 | 0.12 | -0.07 | 0.05 | 0.10 | -0.01 | 0.01 | 0.05 | 0.03 | 0.02 | 0.05 | -0.24 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.90 | -0.37 | -4.12% | 2.32% | 18.4% |
| 2 | -0.55 | -0.18 | -2.44% | 1.54% | 12.2% |
| 5 | -0.48 | -0.16 | -2.18% | 1.32% | 10.5% |
| 10 | -0.55 | -0.24 | -2.56% | 1.26% | 10.0% |
| 20 | -0.29 | -0.00 | -1.33% | 1.08% | 8.6% |
| 40 | -0.05 | 0.20 | -0.14% | 0.41% | 3.3% |
| 60 | -0.05 | 0.20 | -0.12% | 0.38% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.06 | -0.04 | 0.01 | 0.09 | 0.09 | 0.04 | -0.03 | -0.07 | -0.06 | -0.09 | -0.06 | 0.01 | -0.03 | -0.05 | -0.10 | -0.05 | 0.02 | -0.01 | -0.06 | -0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.01 | 0.54 | 0.20 | -1.65 | -2.23 | 0.50 | 0.16 |
| 2013 | -0.15 | 0.97 | 0.66 | -0.68 | -1.49 | 1.02 | 0.72 |
| 2014 | -0.52 | -0.85 | -1.21 | -2.35 | -3.06 | -0.93 | -1.28 |
| 2015 | 0.09 | -1.42 | -1.70 | -0.93 | -1.55 | -1.73 | -2.00 |
| 2016 | -0.01 | 1.00 | 0.73 | 1.38 | 0.89 | 0.97 | 0.71 |
| 2017 | 0.29 | 1.41 | 1.11 | 0.43 | -0.03 | 1.58 | 1.28 |
| 2018 | -0.19 | 0.17 | -0.07 | -1.30 | -1.81 | 0.33 | 0.10 |
| 2019 | 0.05 | 0.01 | -0.25 | 0.49 | -0.15 | 0.25 | -0.00 |
| 2020 | -0.17 | -0.34 | -0.54 | -0.20 | -0.65 | -0.34 | -0.54 |
| 2021 | 0.04 | 0.68 | 0.48 | -0.06 | -0.44 | 0.58 | 0.39 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.20

- Top 1% of name-days: 55% of the gross P&L (25% of the absolute contributions); top 10 names: -37%.
- Returns clipped at ±30%: gross Sharpe 0.15 (return a year 0.36% against 0.52%).
- Against the market: long side 0.59% a year (Sharpe 0.27), short side -0.06% (Sharpe -0.03; positive = its names lagged the market); long share 112%. Raw: long 8.43%, short -7.91%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -4% | -0.02% | -0.01 | 0.25 |
| mid | -17% | -0.09% | -0.05 | 0.32 |
| high | 121% | 0.63% | 0.41 | 0.43 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PLUG@2004-01-02 | PLUG | 0.257% | 49.0% | 401 |
| NVAX@2004-01-02 | NVAX | -0.207% | -39.5% | 945 |
| PRTA@2012-12-21 | PRTA | 0.177% | 33.8% | 1484 |
| CCw@2015-06-19 | CC | 0.170% | 32.4% | 1358 |
| SILK@2019-04-04 | SILK | -0.168% | -32.1% | 417 |
| MRNA@2018-12-07 | MRNA | -0.168% | -32.1% | 476 |
| TSRO@2012-06-28 |  | -0.134% | -25.5% | 1260 |
| AERI@2013-10-25 | AERI | -0.131% | -25.0% | 1684 |
| CBLK@2018-05-04 |  | 0.125% | 23.9% | 126 |
| CVM@2004-01-02 | CVM | -0.115% | -21.9% | 549 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-10-30 | ESIO@2004-01-02 | ESIO | 0.01072 | 91.1% | 0.9766% | 18.7% |  |
| 2016-04-11 | UEPS@2005-08-03 | UEPS | -0.02990 | 30.5% | -0.9121% | -17.4% |  |
| 2020-09-08 | CRBP@2015-04-16 | CRBP | -0.01171 | -75.9% | 0.8886% | 17.0% |  |
| 2021-02-03 | NABI@2004-01-02 | VXRT | -0.01453 | -57.8% | 0.8397% | 16.0% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00474 | 170.8% | -0.8098% | -15.5% |  |
| 2017-12-07 | SAGE@2014-07-18 | SAGE | 0.01078 | 70.0% | 0.7551% | 14.4% |  |
| 2015-06-16 | AERI@2013-10-25 | AERI | -0.01505 | 50.0% | -0.7529% | -14.4% |  |
| 2021-02-12 | PRTA@2012-12-21 | PRTA | 0.01620 | 45.5% | 0.7376% | 14.1% |  |
| 2021-02-02 | NABI@2004-01-02 | VXRT | -0.01429 | 49.8% | -0.7124% | -13.6% |  |
| 2021-02-08 | NABI@2004-01-02 | VXRT | -0.02410 | 23.5% | -0.5665% | -10.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.37

- Top 1% of name-days: 43% of the gross P&L (18% of the absolute contributions); top 10 names: 98%.
- Returns clipped at ±30%: gross Sharpe -0.37 (return a year -1.57% against -1.71%).
- Against the market: long side -1.48% a year (Sharpe -0.44), short side -0.22% (Sharpe -0.06; positive = its names lagged the market); long share 87%. Raw: long 0.47%, short -2.18%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -83% | 1.42% | 0.62 | 0.08 |
| mid | 59% | -1.00% | -0.28 | 0.11 |
| high | 124% | -2.13% | -0.89 | 0.17 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| VVUS@2004-01-02 | VVUS | -0.337% | 19.7% | 50 |
| TSRO@2012-06-28 | TSRO | -0.334% | 19.5% | 84 |
| FLR@2004-01-02 | FLR | -0.315% | 18.5% | 127 |
| VIR@2019-10-11 | VIR | -0.283% | 16.5% | 20 |
| CCXI@2012-02-08 | CCXI | 0.273% | -16.0% | 12 |
| PTIE@2004-01-02 | SAVA | -0.239% | 14.0% | 20 |
| RLYP@2013-11-15 | RLYP | -0.223% | 13.0% | 39 |
| BIIB@2004-01-02 | BIIB | -0.211% | 12.3% | 166 |
| NABI@2004-01-02 | VXRT | -0.205% | 12.0% | 29 |
| DRNA@2014-01-30 | DRNA | 0.197% | -11.5% | 49 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-28 | VIR@2019-10-11 | VIR | 0.13935 | -29.3% | -4.0829% | 23.9% |  |
| 2012-02-23 | VVUS@2004-01-02 | VVUS | -0.04459 | 77.5% | -3.4572% | 20.2% |  |
| 2017-05-22 | PBYI@2012-10-19 | PBYI | -0.08115 | 39.2% | -3.1771% | 18.6% |  |
| 2021-01-29 | NABI@2004-01-02 | VXRT | -0.06963 | 34.3% | -2.3886% | 14.0% |  |
| 2021-05-07 | CCXI@2012-02-08 | CCXI | -0.03781 | -61.9% | 2.3421% | -13.7% |  |
| 2019-08-02 | FLR@2004-01-02 | FLR | 0.06663 | -26.7% | -1.7762% | 10.4% |  |
| 2020-03-13 | COTY@2013-06-13 | COTY | -0.07482 | 23.3% | -1.7457% | 10.2% |  |
| 2012-08-03 | NITE@2004-01-02 | KCG | -0.03013 | 57.0% | -1.7167% | 10.1% |  |
| 2018-11-16 | TSRO@2012-06-28 | TSRO | -0.05222 | 31.5% | -1.6437% | 9.6% |  |
| 2016-03-01 | PTCT@2013-06-20 | PTCT | -0.05017 | -30.5% | 1.5278% | -8.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.03 | 0.12 | -0.23 |

## Trials

Trials in this window, every evaluation counted: **81,069**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
