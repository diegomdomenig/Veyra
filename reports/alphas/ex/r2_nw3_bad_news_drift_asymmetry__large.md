# r2_nw3_bad_news_drift_asymmetry__large

Main, large half only (market-cap rank <= 1,000).

Family NW, catalogue idea NW3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.00** |
| Sharpe, gross, unsmoothed | -0.43 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.02 / -0.33 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.05 / -0.42 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -30357% / 23% / 6487% |
| rank IC (1 session ahead), mean | -0.0007 |
| IC information ratio, annualised | -0.49 |
| IC t-stat (Newey-West, 10 lags) | -1.58 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0029 / -1.41 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.43 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.00 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.35 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.35 |
| Sharpe, net, traded one session later | -0.38 |
| Sharpe, net of the cost model ($100M) | -0.62 |
| annual return, net of 5 bps | -0.79% |
| daily turnover | 4.3% |
| cost-model cost a year | 1.17% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.52% / 0.52% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.76.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.00 | 0.33 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.43 | -0.15 |
| residual Sharpe after momentum and reversal | -0.02 | 0.43 |
| Sharpe, gross, returns clipped at ±30% | 0.05 | 0.40 |
| rank IC x 100 | -0.07 | 0.01 |
| IC t-stat | -1.58 | 0.32 |
| P&L t-stat, gross, unsmoothed | -1.43 | -0.50 |
| Sharpe, gross, best-net half-life | 0.00 | 0.33 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.35 | 0.06 |
| best-net half-life | 60 | 60 |
| style R² | 0.10 | 0.23 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.00 | **-0.02** | 0.11 | -0.05 | 0.06 |
| unsmoothed (h0) | -0.43 | -0.33 | 0.03 | -0.20 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.00 | -0.03 | 0.13 | 0.08 | -0.04 | 0.04 | 0.25 | 0.06 | 0.12 | -0.07 | -0.16 | -0.08 | -0.14 | -0.09 | 0.15 | 0.10 | -0.29 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.52 | -0.43 | -8.05% | 5.53% | 43.9% |
| 2 | -1.15 | -0.40 | -5.22% | 3.16% | 25.1% |
| 5 | -1.17 | -0.52 | -4.31% | 2.13% | 16.9% |
| 10 | -1.09 | -0.54 | -3.32% | 1.44% | 11.4% |
| 20 | -0.84 | -0.38 | -2.17% | 0.93% | 7.4% |
| 40 | -0.52 | -0.14 | -1.22% | 0.64% | 5.1% |
| 60 | -0.35 | 0.00 | -0.79% | 0.54% | 4.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.07 | -0.00 | 0.00 | -0.01 | 0.01 | -0.03 | -0.02 | 0.00 | -0.02 | 0.00 | 0.00 | -0.04 | -0.02 | -0.01 | 0.00 | 0.01 | 0.04 | 0.05 | 0.02 | -0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.17 | -0.25 | -0.68 | -0.41 | -1.83 | -0.25 | -0.68 |
| 2013 | 0.29 | 0.78 | 0.32 | 0.52 | -0.83 | 0.78 | 0.32 |
| 2014 | -0.31 | -1.25 | -1.68 | -1.58 | -3.04 | -1.25 | -1.68 |
| 2015 | 0.17 | 1.67 | 1.28 | 1.06 | -0.29 | 1.67 | 1.28 |
| 2016 | -0.21 | -1.49 | -1.89 | -1.65 | -2.89 | -1.49 | -1.89 |
| 2017 | -0.11 | 0.92 | 0.59 | -0.53 | -1.68 | 0.92 | 0.59 |
| 2018 | 0.05 | -1.47 | -1.84 | -0.44 | -1.59 | -1.47 | -1.84 |
| 2019 | -0.34 | -1.26 | -1.66 | -2.15 | -3.24 | -1.26 | -1.66 |
| 2020 | -0.04 | -0.25 | -0.52 | 0.84 | 0.15 | -0.25 | -0.52 |
| 2021 | 0.01 | 1.72 | 1.46 | -0.74 | -1.71 | 1.72 | 1.46 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.00

- Top 1% of name-days: -30357% of the gross P&L (23% of the absolute contributions); top 10 names: 6487%.
- Returns clipped at ±30%: gross Sharpe 0.05 (return a year 0.11% against 0.00%).
- Against the market: long side -0.52% a year (Sharpe -0.20), short side 0.52% (Sharpe 0.22; positive = its names lagged the market); long share -13089%. Raw: long 7.34%, short -7.34%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -480% | -0.01% | -0.01 | 0.06 |
| mid | 19208% | 0.24% | 0.21 | 0.26 |
| high | -18628% | -0.24% | -0.13 | 0.68 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ADXS@2013-10-17 | ADXS | 0.165% | 13051.3% | 653 |
| DESP@2017-09-20 | DESP | -0.162% | -12769.7% | 442 |
| RIMM@2004-01-02 | BB | 0.150% | 11863.7% | 2307 |
| BYND@2019-05-02 | BYND | -0.149% | -11785.4% | 421 |
| TSLA@2010-06-29 | TSLA | 0.127% | 10007.8% | 2517 |
| TERP@2014-07-18 |  | 0.119% | 9368.4% | 1281 |
| YHOO@2004-01-02 | AABA | 0.114% | 9016.8% | 1427 |
| HPQ@2004-01-02 | HPQ | -0.099% | -7815.4% | 2517 |
| ALNY@2004-05-28 | ALNY | -0.095% | -7493.7% | 2134 |
| PII@2004-01-02 | PII | -0.088% | -6957.0% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-02-02 | RIMM@2004-01-02 | BB | -0.06920 | -21.1% | 1.4569% | 11516.9% |  |
| 2017-11-06 | TACX@2004-01-27 | HMNY | 0.01922 | 47.2% | 0.9064% | 7165.0% |  |
| 2020-05-06 | BYND@2019-05-02 | BYND | -0.02727 | 26.0% | -0.7093% | -5606.8% |  |
| 2021-02-05 | RIMM@2004-01-02 | BB | -0.07307 | 8.9% | -0.6495% | -5134.5% |  |
| 2021-03-04 | VUZI@2015-01-28 | VUZI | 0.02835 | -22.9% | -0.6493% | -5132.7% |  |
| 2020-03-17 | NVAX@2004-01-02 | NVAX | 0.01626 | 37.5% | 0.6094% | 4817.6% |  |
| 2017-09-20 | ALNY@2004-05-28 | ALNY | -0.01166 | 51.7% | -0.6031% | -4767.3% |  |
| 2020-03-09 | NVAX@2004-01-02 | NVAX | 0.02713 | -19.7% | -0.5348% | -4227.6% |  |
| 2020-12-28 | VTIQ@2018-06-11 | NKLA | -0.02609 | 19.3% | -0.5039% | -3983.1% |  |
| 2018-07-05 | MJES@2005-01-26 | COOL | -0.04191 | 11.8% | -0.4950% | -3913.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.43

- Top 1% of name-days: 113% of the gross P&L (15% of the absolute contributions); top 10 names: -19%.
- Returns clipped at ±30%: gross Sharpe -0.42 (return a year -2.15% against -2.27%).
- Against the market: long side -2.86% a year (Sharpe -0.63), short side 0.63% (Sharpe 0.13; positive = its names lagged the market); long share 128%. Raw: long 4.97%, short -7.24%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -29% | 0.66% | 0.48 | 0.04 |
| mid | -4% | 0.09% | 0.03 | 0.22 |
| high | 133% | -3.02% | -0.67 | 0.74 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | -0.401% | 17.7% | 186 |
| ALLO@2018-10-11 | ALLO | 0.312% | -13.7% | 20 |
| TSLA@2010-06-29 | TSLA | 0.293% | -12.9% | 1117 |
| AER@2006-11-21 | AER | 0.283% | -12.5% | 173 |
| STZ@2004-01-02 | STZ | -0.264% | 11.6% | 176 |
| ICPT@2012-10-11 | ICPT | 0.224% | -9.9% | 124 |
| ALXN@2004-01-02 | ALXN | -0.215% | 9.5% | 480 |
| ALNY@2004-05-28 | ALNY | -0.215% | 9.5% | 457 |
| COTY@2013-06-13 | COTY | 0.213% | -9.4% | 173 |
| BIIB@2004-01-02 | BIIB | 0.212% | -9.3% | 686 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-14 | ALLO@2018-10-11 | ALLO | 0.07926 | 36.0% | 2.8502% | -12.6% |  |
| 2017-09-20 | ALNY@2004-05-28 | ALNY | -0.05291 | 51.7% | -2.7359% | 12.1% |  |
| 2013-02-14 | STZ@2004-01-02 | STZ | -0.05652 | 37.2% | -2.1046% | 9.3% |  |
| 2018-11-16 | PCG@2004-01-02 | PCG | -0.04303 | 37.5% | -1.6156% | 7.1% |  |
| 2018-11-15 | PCG@2004-01-02 | PCG | -0.04885 | -30.7% | 1.4987% | -6.6% |  |
| 2014-08-25 | ITMN@2004-01-02 | ITMN | -0.03803 | 35.4% | -1.3468% | 5.9% |  |
| 2014-10-13 | SOLR@2008-07-24 | GTAT | 0.02315 | -51.9% | -1.2004% | 5.3% |  |
| 2020-05-06 | BYND@2019-05-02 | BYND | -0.04588 | 26.0% | -1.1933% | 5.3% |  |
| 2020-12-18 | SWI@2018-10-19 | SWI | -0.05859 | -19.4% | 1.1386% | -5.0% |  |
| 2014-05-27 | SLE@2004-01-02 | HSH | -0.05001 | 22.1% | -1.1038% | 4.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.20 | 0.03 | -0.20 |

## Trials

Trials in this window, every evaluation counted: **33,308**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
