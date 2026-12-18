# r2_fc12_expected_sue_next__wreg

The four surprises weighted by a pooled OLS of the surprise on its four lags (re-estimated each month end over the quarters of the trailing 300 days, the surprises standardised over 4 values for the fit), in the pre-release window: from w sessions before the expected next release (t_R of the same fiscal quarter a year earlier + 364 days) until the release, at most 10 sessions after the expected date; sessions with at least 50 such names, w = 15 (FC12 d).

Family FU-C, catalogue idea FC12; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.43** |
| Sharpe, gross, unsmoothed | 0.09 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.23 / -0.01 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.43 / 0.10 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 61% / 25% / 60% |
| rank IC (1 session ahead), mean | 0.0011 |
| IC information ratio, annualised | 0.67 |
| IC t-stat (Newey-West, 10 lags) | 2.02 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0039 / 2.38 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.25 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.43 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.23 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.23 |
| Sharpe, net, traded one session later | -0.24 |
| Sharpe, net of the cost model ($100M) | -1.25 |
| annual return, net of 5 bps | -0.59% |
| daily turnover | 11.6% |
| cost-model cost a year | 4.11% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.72% / 0.38% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 89% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.43 | 0.24 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.09 | -0.13 |
| residual Sharpe after momentum and reversal | 0.23 | 0.16 |
| Sharpe, gross, returns clipped at ±30% | 0.43 | 0.25 |
| rank IC x 100 | 0.11 | 0.12 |
| IC t-stat | 2.02 | 2.17 |
| P&L t-stat, gross, unsmoothed | 0.25 | -0.38 |
| Sharpe, gross, best-net half-life | 0.43 | 0.24 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.23 | -0.35 |
| best-net half-life | 5 | 5 |
| style R² | 0.16 | 0.23 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.43 | **0.23** | 0.20 | 0.07 | 0.14 |
| unsmoothed (h0) | 0.09 | -0.01 | 0.19 | 0.06 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.00 | -0.09 | -0.03 | -0.01 | 0.00 | -0.03 | 0.30 | -0.12 | 0.03 | 0.13 | -0.11 | -0.12 | 0.02 | -0.02 | 0.17 | 0.16 | -0.55 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.73 | 0.09 | -3.77% | 3.99% | 31.7% |
| 2 | -0.36 | 0.25 | -1.54% | 2.39% | 19.0% |
| 5 | -0.23 | 0.43 | -0.59% | 1.46% | 11.6% |
| 10 | -0.32 | 0.30 | -0.58% | 0.87% | 6.9% |
| 20 | -0.35 | 0.15 | -0.57% | 0.56% | 4.5% |
| 40 | -0.46 | -0.02 | -0.73% | 0.44% | 3.5% |
| 60 | -0.48 | -0.07 | -0.76% | 0.41% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.11 | 0.09 | 0.10 | 0.15 | 0.14 | 0.15 | 0.15 | 0.13 | 0.13 | 0.11 | 0.12 | 0.11 | 0.12 | 0.14 | 0.11 | 0.14 | 0.15 | 0.16 | 0.14 | 0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.34 | 1.80 | 0.92 | 0.06 | -0.93 | 1.80 | 0.92 |
| 2013 | 0.04 | 0.11 | -0.78 | -1.95 | -3.24 | 0.11 | -0.78 |
| 2014 | 0.05 | 0.03 | -0.87 | -0.10 | -1.08 | 0.03 | -0.87 |
| 2015 | 0.28 | 0.68 | 0.02 | -0.04 | -0.77 | 0.68 | 0.02 |
| 2016 | 0.04 | 0.99 | 0.36 | 1.27 | 0.46 | 0.99 | 0.36 |
| 2017 | 0.25 | 0.57 | -0.27 | 1.23 | 0.38 | 0.57 | -0.27 |
| 2018 | -0.13 | 1.19 | 0.48 | 0.62 | -0.17 | 1.19 | 0.48 |
| 2019 | -0.14 | 0.57 | -0.07 | -0.35 | -1.20 | 0.57 | -0.07 |
| 2020 | 0.20 | -0.89 | -1.26 | -1.20 | -1.81 | -0.89 | -1.26 |
| 2021 | 0.19 | 0.56 | -0.12 | 1.11 | 0.26 | 0.56 | -0.12 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.43

- Top 1% of name-days: 61% of the gross P&L (25% of the absolute contributions); top 10 names: 60%.
- Returns clipped at ±30%: gross Sharpe 0.43 (return a year 1.07% against 1.11%).
- Against the market: long side 0.72% a year (Sharpe 0.31), short side 0.38% (Sharpe 0.18; positive = its names lagged the market); long share 66%. Raw: long 8.52%, short -7.41%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 77% | 0.85% | 0.55 | 0.28 |
| mid | 46% | 0.51% | 0.34 | 0.31 |
| high | -23% | -0.25% | -0.17 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CTRN@2005-05-18 | CTRN | 0.128% | 11.5% | 1420 |
| ZUMZ@2005-05-06 | ZUMZ | 0.123% | 11.1% | 1921 |
| LE@2014-04-07 | LE | 0.107% | 9.6% | 1227 |
| KFY@2004-01-02 | KFY | 0.104% | 9.3% | 2043 |
| CONN@2004-01-02 | CONN | 0.103% | 9.3% | 1507 |
| THO@2004-01-02 | THO | 0.096% | 8.7% | 2157 |
| AEOS@2004-01-02 | AEO | -0.095% | -8.6% | 2074 |
| SGH@2017-05-24 | SGH | 0.094% | 8.5% | 771 |
| LAKE@2004-01-02 | LAKE | 0.090% | 8.1% | 442 |
| ASPS@2009-08-10 | ASPS | -0.089% | -8.0% | 1797 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | DSW@2005-06-29 | DBI | 0.00965 | 85.2% | 0.8220% | 7.4% |  |
| 2016-09-20 | DBRN@2004-01-02 | ASNA | 0.02239 | -29.9% | -0.6702% | -6.0% |  |
| 2019-09-25 | SGH@2017-05-24 | SGH | -0.05697 | -11.4% | 0.6511% | 5.9% |  |
| 2021-03-25 | GME@2004-01-02 | GME | -0.01224 | 52.7% | -0.6450% | -5.8% |  |
| 2017-09-28 | CMTL@2004-01-02 | CMTL | 0.03418 | -17.4% | -0.5948% | -5.4% |  |
| 2016-06-16 | KFY@2004-01-02 | KFY | -0.03004 | -19.1% | 0.5743% | 5.2% |  |
| 2019-09-25 | CAMP@2004-01-02 | CAMP | 0.07877 | 6.8% | 0.5361% | 4.8% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00417 | 124.5% | 0.5195% | 4.7% |  |
| 2017-09-08 | ZUMZ@2005-05-06 | ZUMZ | 0.02067 | 23.5% | 0.4854% | 4.4% |  |
| 2018-03-26 | FINL@2004-01-02 | FINL | 0.01543 | 31.1% | 0.4796% | 4.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.09

- Top 1% of name-days: -39% of the gross P&L (29% of the absolute contributions); top 10 names: 59%.
- Returns clipped at ±30%: gross Sharpe 0.10 (return a year 0.51% against 0.45%).
- Against the market: long side -0.27% a year (Sharpe -0.06), short side 0.67% (Sharpe 0.15; positive = its names lagged the market); long share -67%. Raw: long 7.72%, short -7.28%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 322% | 1.44% | 0.43 | 0.26 |
| mid | -11% | -0.05% | -0.02 | 0.28 |
| high | -211% | -0.94% | -0.34 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| DSW@2005-06-29 | DBI | -0.512% | -114.8% | 402 |
| LE@2014-04-07 | LE | 0.399% | 89.4% | 361 |
| ANF@2004-01-02 | ANF | -0.312% | -69.9% | 623 |
| FL@2004-01-02 | FL | -0.275% | -61.7% | 590 |
| KFY@2004-01-02 | KFY | 0.255% | 57.3% | 542 |
| FIVE@2012-07-19 | FIVE | 0.250% | 56.2% | 455 |
| ADXS@2013-10-17 | ADXS | -0.248% | -55.6% | 150 |
| RAD@2004-01-02 | RAD | 0.239% | 53.5% | 241 |
| CONN@2004-01-02 | CONN | 0.233% | 52.3% | 426 |
| VRNT@2004-01-02 | VRNT | 0.233% | 52.3% | 552 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-06-06 | HOME@2016-08-04 | HOME | 0.03530 | -57.2% | -2.0180% | -45.3% |  |
| 2018-12-13 | MW@2004-01-02 | TLRD | -0.06221 | -29.8% | 1.8565% | 41.7% |  |
| 2020-03-18 | RSC@2004-01-02 | REX | -0.05096 | -34.4% | 1.7505% | 39.3% |  |
| 2019-12-11 | PLAB@2004-01-02 | PLAB | -0.08207 | 20.4% | -1.6714% | -37.5% |  |
| 2020-03-18 | SIG@2004-11-16 | SIG | 0.04804 | -33.0% | -1.5868% | -35.6% |  |
| 2020-03-16 | DSW@2005-06-29 | DBI | 0.03972 | -39.9% | -1.5846% | -35.6% |  |
| 2020-03-17 | DSW@2005-06-29 | DBI | 0.04655 | -31.4% | -1.4631% | -32.9% |  |
| 2012-11-27 | RAH@2004-01-02 | RAH | 0.05295 | 26.4% | 1.4000% | 31.4% |  |
| 2018-03-26 | FINL@2004-01-02 | FINL | 0.04446 | 31.1% | 1.3822% | 31.0% |  |
| 2015-12-16 | ADXS@2013-10-17 | ADXS | -0.04378 | 31.6% | -1.3820% | -31.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.16 | 0.11 | 0.08 |

## Trials

Trials in this window, every evaluation counted: **61,406**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
