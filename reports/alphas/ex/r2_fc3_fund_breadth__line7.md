# r2_fc3_fund_breadth__line7

Diagnostic: signal 7 alone as a magnitude (SG&A ratio fall), state from t_Q.

Family FU-C, catalogue idea FC3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.22** |
| Sharpe, gross, unsmoothed | 0.22 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.00 / 0.00 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.24 / 0.24 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -56% / 12% / -16% |
| rank IC (1 session ahead), mean | 0.0028 |
| IC information ratio, annualised | 1.02 |
| IC t-stat (Newey-West, 10 lags) | 3.10 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0028 / 3.09 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.65 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.11 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.16 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.20 |
| Sharpe, net, traded one session later | -0.14 |
| Sharpe, net of the cost model ($100M) | -0.45 |
| annual return, net of 5 bps | -0.33% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.95% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.42% / -0.19% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 46% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.81.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.22 | 0.19 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.22 | 0.19 |
| residual Sharpe after momentum and reversal | 0.00 | 0.11 |
| Sharpe, gross, returns clipped at ±30% | 0.24 | 0.21 |
| rank IC x 100 | 0.28 | 0.30 |
| IC t-stat | 3.10 | 3.16 |
| P&L t-stat, gross, unsmoothed | 0.65 | 0.57 |
| Sharpe, gross, best-net half-life | 0.11 | 0.19 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.16 | -0.17 |
| best-net half-life | 60 | 0 |
| style R² | 0.31 | 0.35 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.22 | **0.00** | 0.21 | 0.02 | 0.25 |
| unsmoothed (h0) | 0.22 | 0.00 | 0.21 | 0.02 | 0.25 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.09 | -0.16 | 0.03 | 0.05 | -0.03 | -0.00 | 0.40 | -0.00 | 0.24 | 0.09 | -0.21 | -0.21 | -0.16 | -0.16 | 0.43 | 0.31 | -0.38 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.20 | 0.22 | -0.37% | 0.53% | 4.2% |
| 2 | -0.23 | 0.14 | -0.43% | 0.44% | 3.5% |
| 5 | -0.25 | 0.09 | -0.49% | 0.41% | 3.3% |
| 10 | -0.25 | 0.07 | -0.49% | 0.39% | 3.1% |
| 20 | -0.24 | 0.06 | -0.49% | 0.36% | 2.9% |
| 40 | -0.16 | 0.12 | -0.33% | 0.33% | 2.6% |
| 60 | -0.16 | 0.11 | -0.33% | 0.32% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.28 | 0.26 | 0.26 | 0.26 | 0.25 | 0.24 | 0.24 | 0.23 | 0.22 | 0.21 | 0.21 | 0.21 | 0.21 | 0.21 | 0.21 | 0.21 | 0.21 | 0.21 | 0.20 | 0.20 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.29 | -0.00 | -0.54 | -0.00 | -0.54 | -0.42 | -0.74 |
| 2013 | 0.24 | -0.78 | -1.32 | -0.78 | -1.32 | -0.41 | -0.78 |
| 2014 | 0.66 | 2.40 | 1.79 | 2.40 | 1.79 | 2.17 | 1.79 |
| 2015 | 0.52 | 0.38 | 0.00 | 0.38 | 0.00 | 0.33 | 0.08 |
| 2016 | -0.13 | -1.34 | -1.77 | -1.34 | -1.77 | -1.26 | -1.52 |
| 2017 | 1.03 | 2.07 | 1.61 | 2.07 | 1.61 | 0.86 | 0.61 |
| 2018 | 0.13 | 0.65 | 0.12 | 0.65 | 0.12 | 0.81 | 0.48 |
| 2019 | -0.40 | -1.20 | -1.64 | -1.20 | -1.64 | -0.73 | -1.01 |
| 2020 | -0.09 | -0.27 | -0.56 | -0.27 | -0.56 | -0.15 | -0.37 |
| 2021 | 0.52 | 1.26 | 0.86 | 1.26 | 0.86 | 0.50 | 0.28 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.22

- Top 1% of name-days: -56% of the gross P&L (12% of the absolute contributions); top 10 names: -16%.
- Returns clipped at ±30%: gross Sharpe 0.24 (return a year 0.44% against 0.41%).
- Against the market: long side 0.64% a year (Sharpe 0.43), short side -0.25% (Sharpe -0.18; positive = its names lagged the market); long share 163%. Raw: long 8.53%, short -8.12%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -29% | -0.12% | -0.11 | 0.33 |
| mid | 150% | 0.62% | 0.60 | 0.33 |
| high | -20% | -0.08% | -0.09 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.126% | -30.5% | 2285 |
| DXCM@2005-04-14 | DXCM | 0.093% | 22.4% | 2517 |
| STRP@2013-08-01 |  | -0.087% | -21.1% | 565 |
| TASR@2004-01-02 | AXON | -0.084% | -20.4% | 2266 |
| TSLA@2010-06-29 | TSLA | 0.074% | 18.0% | 2517 |
| ITMN@2004-01-02 |  | 0.070% | 16.9% | 691 |
| CLVS@2011-11-16 | CLVS | -0.059% | -14.3% | 739 |
| PCRX@2011-02-03 | PCRX | 0.056% | 13.5% | 2347 |
| SFIX@2017-11-17 | SFIX | -0.055% | -13.4% | 796 |
| PACB@2010-10-27 | PACB | 0.053% | 12.8% | 881 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00263 | 172.2% | 0.4537% | 11.0% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00183 | 170.8% | 0.3129% | 7.6% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00232 | 134.8% | -0.3123% | -7.6% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00201 | 151.2% | -0.3035% | -7.4% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00230 | 130.0% | 0.2994% | 7.3% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00251 | 103.9% | -0.2607% | -6.3% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00228 | 112.2% | -0.2555% | -6.2% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | 0.00253 | 92.5% | 0.2340% | 5.7% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.00319 | 68.6% | -0.2191% | -5.3% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | -0.00259 | 84.4% | -0.2185% | -5.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.23 | 0.18 | 0.46 |

## Trials

Trials in this window, every evaluation counted: **21,758**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
