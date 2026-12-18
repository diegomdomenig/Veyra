# r2_xs19_ea_drift_short_response__disagree_large

As __disagree, large half only (market-cap rank <= 1,000 at a+3).

Family XS, catalogue idea XS19; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.75** |
| Sharpe, gross, unsmoothed | 0.29 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.64 / 0.12 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.75 / 0.29 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 18% / 19% / 37% |
| rank IC (1 session ahead), mean | 0.0014 |
| IC information ratio, annualised | 1.00 |
| IC t-stat (Newey-West, 10 lags) | 3.13 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0069 / 3.51 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.96 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.73 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.48 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.48 |
| Sharpe, net, traded one session later | 0.46 |
| Sharpe, net of the cost model ($100M) | 0.44 |
| annual return, net of 5 bps | 1.14% |
| daily turnover | 2.8% |
| cost-model cost a year | 0.45% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.34% / 0.39% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 95% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.75 | 0.50 |
| best-gross half-life | 40 | 20 |
| Sharpe, gross, unsmoothed | 0.29 | 0.16 |
| residual Sharpe after momentum and reversal | 0.64 | 0.55 |
| Sharpe, gross, returns clipped at ±30% | 0.75 | 0.49 |
| rank IC x 100 | 0.14 | 0.17 |
| IC t-stat | 3.13 | 3.75 |
| P&L t-stat, gross, unsmoothed | 0.96 | 0.51 |
| Sharpe, gross, best-net half-life | 0.73 | 0.49 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.48 | 0.29 |
| best-net half-life | 60 | 40 |
| style R² | 0.52 | 0.57 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.75 | **0.64** | 0.34 | 0.02 | 0.41 |
| unsmoothed (h0) | 0.29 | 0.12 | 0.33 | 0.02 | 0.17 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.13 | 0.20 | 0.04 | -0.04 | 0.06 | 0.58 | -0.03 | 0.45 | 0.03 | -0.37 | -0.37 | -0.26 | -0.31 | 0.43 | 0.52 | 0.40 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.70 | 0.29 | -2.52% | 3.32% | 26.4% |
| 2 | -0.32 | 0.35 | -1.05% | 1.98% | 15.7% |
| 5 | -0.01 | 0.49 | -0.02% | 1.19% | 9.5% |
| 10 | 0.23 | 0.62 | 0.62% | 0.77% | 6.1% |
| 20 | 0.40 | 0.72 | 1.01% | 0.55% | 4.3% |
| 40 | 0.48 | 0.75 | 1.15% | 0.41% | 3.2% |
| 60 | 0.48 | 0.73 | 1.14% | 0.36% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.14 | 0.12 | 0.13 | 0.14 | 0.14 | 0.15 | 0.14 | 0.17 | 0.12 | 0.12 | 0.14 | 0.11 | 0.10 | 0.08 | 0.07 | 0.07 | 0.06 | 0.06 | 0.04 | 0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.16 | 0.34 | 0.01 | 1.00 | -0.10 | 0.19 | -0.12 |
| 2013 | -0.01 | -2.53 | -2.97 | -1.68 | -3.08 | -2.60 | -3.01 |
| 2014 | 0.00 | 1.35 | 0.90 | 0.89 | -0.36 | 1.21 | 0.78 |
| 2015 | 0.21 | 1.78 | 1.50 | -0.20 | -1.16 | 1.68 | 1.41 |
| 2016 | 0.17 | -0.88 | -1.20 | -0.92 | -2.25 | -0.96 | -1.25 |
| 2017 | 0.33 | 1.64 | 1.26 | 0.65 | -0.63 | 1.61 | 1.26 |
| 2018 | 0.25 | 1.48 | 1.17 | 0.68 | -0.66 | 1.67 | 1.39 |
| 2019 | 0.22 | 0.08 | -0.18 | 0.82 | -0.06 | -0.02 | -0.26 |
| 2020 | 0.02 | 1.40 | 1.22 | 0.55 | -0.07 | 1.57 | 1.40 |
| 2021 | 0.06 | 1.60 | 1.37 | 0.43 | -0.37 | 1.53 | 1.32 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.75

- Top 1% of name-days: 18% of the gross P&L (19% of the absolute contributions); top 10 names: 37%.
- Returns clipped at ±30%: gross Sharpe 0.75 (return a year 1.78% against 1.81%).
- Against the market: long side 1.35% a year (Sharpe 0.46), short side 0.45% (Sharpe 0.22; positive = its names lagged the market); long share 75%. Raw: long 9.22%, short -7.42%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -1% | -0.02% | -0.09 | 0.03 |
| mid | 30% | 0.54% | 0.55 | 0.32 |
| high | 71% | 1.29% | 0.62 | 0.65 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| IMMU@2004-01-02 |  | 0.129% | 7.2% | 548 |
| FTNT@2009-11-18 | FTNT | 0.129% | 7.1% | 2371 |
| VEEV@2013-10-16 | VEEV | 0.116% | 6.4% | 1658 |
| SQ@2015-11-19 | SQ | 0.096% | 5.3% | 1108 |
| HZNP@2011-07-28 | HZNP | 0.089% | 4.9% | 1672 |
| LNG@2004-01-02 | LNG | 0.088% | 4.9% | 2302 |
| EPAM@2012-02-08 | EPAM | 0.084% | 4.7% | 1422 |
| PAYC@2014-04-15 | PAYC | 0.083% | 4.6% | 1109 |
| ADSK@2004-01-02 | ADSK | -0.075% | -4.1% | 2517 |
| CSC@2004-01-02 |  | -0.070% | -3.9% | 1340 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.01001 | 98.0% | 0.9810% | 5.4% |  |
| 2017-09-20 | ALNY@2004-05-28 | ALNY | -0.00629 | 51.7% | -0.3251% | -1.8% |  |
| 2020-03-18 | ESNT@2013-10-31 | ESNT | 0.00734 | -42.9% | -0.3149% | -1.7% |  |
| 2020-03-19 | ESNT@2013-10-31 | ESNT | 0.00754 | 38.8% | 0.2927% | 1.6% |  |
| 2012-12-20 | NYX@2006-03-08 | NYX | -0.00838 | 34.1% | -0.2857% | -1.6% |  |
| 2020-03-24 | BHFWV@2017-07-17 | BHF | -0.00856 | 29.3% | -0.2508% | -1.4% |  |
| 2020-03-10 | CY@2004-01-02 | CY | -0.00496 | 48.9% | -0.2424% | -1.3% |  |
| 2019-11-01 | ANET@2014-06-06 | ANET | 0.00941 | -24.2% | -0.2280% | -1.3% |  |
| 2020-03-26 | ESNT@2013-10-31 | ESNT | 0.00859 | 26.1% | 0.2238% | 1.2% |  |
| 2020-03-19 | EXAS@2004-01-02 | EXAS | 0.00680 | 32.5% | 0.2208% | 1.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.29

- Top 1% of name-days: -87% of the gross P&L (22% of the absolute contributions); top 10 names: 47%.
- Returns clipped at ±30%: gross Sharpe 0.29 (return a year 1.01% against 1.04%).
- Against the market: long side 0.38% a year (Sharpe 0.09), short side 0.65% (Sharpe 0.19; positive = its names lagged the market); long share 37%. Raw: long 7.63%, short -6.60%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -28% | -0.30% | -0.66 | 0.02 |
| mid | 35% | 0.37% | 0.19 | 0.28 |
| high | 93% | 0.97% | 0.31 | 0.65 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| IMMU@2004-01-02 | IMMU | 0.288% | 27.7% | 150 |
| BF.B@2004-01-02 | BF.B | 0.254% | 24.5% | 532 |
| HQY@2014-07-31 | HQY | -0.241% | -23.2% | 262 |
| GS@2004-01-02 | GS | 0.183% | 17.6% | 591 |
| RHAT@2004-01-02 | RHT | 0.175% | 16.8% | 311 |
| MDLA@2019-07-19 | MDLA | 0.170% | 16.4% | 60 |
| ADSK@2004-01-02 | ADSK | -0.168% | -16.2% | 564 |
| MU@2004-01-02 | MU | -0.167% | -16.1% | 431 |
| STZ@2004-01-02 | STZ | -0.165% | -15.8% | 468 |
| TIBX@2004-01-02 | TIBX | 0.157% | 15.2% | 112 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.02014 | 98.0% | 1.9738% | 19.0% |  |
| 2019-04-17 | HQY@2014-07-31 | HQY | 0.15394 | -11.7% | -1.7985% | -17.3% |  |
| 2019-10-16 | WDAY@2012-10-12 | WDAY | -0.11569 | -11.3% | 1.3106% | 12.6% |  |
| 2015-10-22 | LLTC@2004-01-02 | LLTC | -0.19257 | 5.8% | -1.1226% | -10.8% |  |
| 2015-04-27 | AKN@2004-11-24 | AKRX | 0.04962 | -22.0% | -1.0905% | -10.5% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00906 | 112.2% | -1.0159% | -9.8% |  |
| 2012-07-06 | RHAT@2004-01-02 | RHT | 0.14117 | -6.6% | -0.9292% | -9.0% |  |
| 2020-04-17 | SAIC@2013-09-30 | SAIC | 0.12861 | 7.0% | 0.9034% | 8.7% |  |
| 2020-04-17 | LULU@2007-07-30 | LULU | 0.10346 | 8.0% | 0.8244% | 7.9% |  |
| 2020-10-22 | CFG@2014-09-24 | CFG | 0.17163 | 4.8% | 0.8161% | 7.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.11 | 0.11 | 0.27 |

## Trials

Trials in this window, every evaluation counted: **35,702**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
