# r2_fc3_fund_breadth__line7

Diagnostic: signal 7 alone as a magnitude (SG&A ratio fall), state from t_Q.

Family FU-C, catalogue idea FC3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.24** |
| Sharpe, gross, unsmoothed | 0.24 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.03 / 0.03 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.26 / 0.26 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -52% / 12% / -14% |
| rank IC (1 session ahead), mean | 0.0029 |
| IC information ratio, annualised | 1.08 |
| IC t-stat (Newey-West, 10 lags) | 3.26 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0029 / 3.26 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.70 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.11 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.15 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.18 |
| Sharpe, net, traded one session later | -0.14 |
| Sharpe, net of the cost model ($100M) | -0.45 |
| annual return, net of 5 bps | -0.33% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.95% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.43% / -0.20% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 46% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.81.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.24 | 0.21 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.24 | 0.21 |
| residual Sharpe after momentum and reversal | 0.03 | 0.14 |
| Sharpe, gross, returns clipped at ±30% | 0.26 | 0.23 |
| rank IC x 100 | 0.29 | 0.32 |
| IC t-stat | 3.26 | 3.33 |
| P&L t-stat, gross, unsmoothed | 0.70 | 0.62 |
| Sharpe, gross, best-net half-life | 0.11 | 0.21 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.15 | -0.15 |
| best-net half-life | 60 | 0 |
| style R² | 0.31 | 0.36 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.24 | **0.03** | 0.21 | 0.02 | 0.26 |
| unsmoothed (h0) | 0.24 | 0.03 | 0.21 | 0.02 | 0.26 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.10 | -0.16 | 0.03 | 0.05 | -0.04 | -0.00 | 0.40 | -0.00 | 0.24 | 0.09 | -0.21 | -0.21 | -0.16 | -0.16 | 0.43 | 0.31 | -0.38 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.18 | 0.24 | -0.33% | 0.53% | 4.2% |
| 2 | -0.21 | 0.16 | -0.40% | 0.44% | 3.5% |
| 5 | -0.24 | 0.11 | -0.46% | 0.41% | 3.3% |
| 10 | -0.24 | 0.08 | -0.48% | 0.39% | 3.1% |
| 20 | -0.24 | 0.06 | -0.48% | 0.36% | 2.9% |
| 40 | -0.15 | 0.13 | -0.32% | 0.33% | 2.6% |
| 60 | -0.15 | 0.11 | -0.33% | 0.32% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.29 | 0.27 | 0.27 | 0.27 | 0.27 | 0.26 | 0.25 | 0.24 | 0.23 | 0.22 | 0.23 | 0.23 | 0.22 | 0.22 | 0.23 | 0.23 | 0.23 | 0.22 | 0.21 | 0.21 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.32 | 0.01 | -0.53 | 0.01 | -0.53 | -0.38 | -0.71 |
| 2013 | 0.26 | -0.76 | -1.30 | -0.76 | -1.30 | -0.41 | -0.78 |
| 2014 | 0.68 | 2.46 | 1.85 | 2.46 | 1.85 | 2.15 | 1.77 |
| 2015 | 0.52 | 0.41 | 0.03 | 0.41 | 0.03 | 0.34 | 0.09 |
| 2016 | -0.12 | -1.37 | -1.80 | -1.37 | -1.80 | -1.28 | -1.55 |
| 2017 | 1.02 | 2.09 | 1.62 | 2.09 | 1.62 | 0.83 | 0.57 |
| 2018 | 0.16 | 0.70 | 0.17 | 0.70 | 0.17 | 0.84 | 0.51 |
| 2019 | -0.40 | -1.18 | -1.62 | -1.18 | -1.62 | -0.70 | -0.98 |
| 2020 | -0.06 | -0.23 | -0.51 | -0.23 | -0.51 | -0.13 | -0.35 |
| 2021 | 0.52 | 1.26 | 0.86 | 1.26 | 0.86 | 0.48 | 0.26 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.24

- Top 1% of name-days: -52% of the gross P&L (12% of the absolute contributions); top 10 names: -14%.
- Returns clipped at ±30%: gross Sharpe 0.26 (return a year 0.48% against 0.45%).
- Against the market: long side 0.66% a year (Sharpe 0.44), short side -0.23% (Sharpe -0.16; positive = its names lagged the market); long share 154%. Raw: long 8.55%, short -8.10%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -16% | -0.07% | -0.07 | 0.33 |
| mid | 138% | 0.62% | 0.60 | 0.33 |
| high | -21% | -0.09% | -0.10 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.125% | -27.8% | 2285 |
| DXCM@2005-04-14 | DXCM | 0.092% | 20.5% | 2517 |
| STRP@2013-08-01 |  | -0.086% | -19.2% | 565 |
| TASR@2004-01-02 | AXON | -0.084% | -18.6% | 2266 |
| TSLA@2010-06-29 | TSLA | 0.074% | 16.4% | 2517 |
| ITMN@2004-01-02 |  | 0.070% | 15.4% | 691 |
| CLVS@2011-11-16 | CLVS | -0.059% | -13.0% | 739 |
| PCRX@2011-02-03 | PCRX | 0.056% | 12.4% | 2347 |
| SFIX@2017-11-17 | SFIX | -0.055% | -12.2% | 796 |
| PACB@2010-10-27 | PACB | 0.053% | 11.8% | 881 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00265 | 172.2% | 0.4566% | 10.1% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00233 | 134.8% | -0.3140% | -7.0% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00182 | 170.8% | 0.3109% | 6.9% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00200 | 151.2% | -0.3017% | -6.7% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00230 | 130.0% | 0.2990% | 6.6% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00251 | 103.9% | -0.2609% | -5.8% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00228 | 112.2% | -0.2561% | -5.7% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | 0.00251 | 92.5% | 0.2322% | 5.2% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | -0.00261 | 84.4% | -0.2200% | -4.9% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.00320 | 68.6% | -0.2192% | -4.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.26 | 0.20 | 0.46 |

## Trials

Trials in this window, every evaluation counted: **59,208**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
