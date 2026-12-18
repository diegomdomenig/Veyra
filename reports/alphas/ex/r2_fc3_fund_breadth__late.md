# r2_fc3_fund_breadth__late

The main score only from 60 sessions after t_Q on (names outside at 0): does breadth still earn once the surprise drift is over?.

Family FU-C, catalogue idea FC3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.21** |
| Sharpe, gross, unsmoothed | -0.21 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.01 / -0.31 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.17 / -0.24 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -45% / 19% / -34% |
| rank IC (1 session ahead), mean | 0.0005 |
| IC information ratio, annualised | 0.31 |
| IC t-stat (Newey-West, 10 lags) | 0.97 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 9% |
| event IC (scored names only), mean / t-stat | 0.0023 / 0.90 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.67 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.21 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.10 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.10 |
| Sharpe, net, traded one session later | -0.13 |
| Sharpe, net of the cost model ($100M) | -0.56 |
| annual return, net of 5 bps | -0.22% |
| daily turnover | 3.6% |
| cost-model cost a year | 1.48% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.10% / 0.37% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.21 | 0.06 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.21 | -0.28 |
| residual Sharpe after momentum and reversal | 0.01 | 0.04 |
| Sharpe, gross, returns clipped at ±30% | 0.17 | 0.04 |
| rank IC x 100 | 0.05 | 0.06 |
| IC t-stat | 0.97 | 1.29 |
| P&L t-stat, gross, unsmoothed | -0.67 | -0.99 |
| Sharpe, gross, best-net half-life | 0.21 | 0.06 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.10 | -0.18 |
| best-net half-life | 60 | 60 |
| style R² | 0.32 | 0.37 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.21 | **0.01** | 0.25 | 0.01 | 0.26 |
| unsmoothed (h0) | -0.21 | -0.31 | 0.28 | 0.08 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.15 | 0.02 | 0.03 | 0.00 | -0.03 | 0.44 | -0.02 | 0.28 | 0.11 | -0.24 | -0.22 | -0.07 | -0.15 | 0.38 | 0.32 | -0.44 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.96 | -0.21 | -7.35% | 5.48% | 43.5% |
| 2 | -0.89 | -0.39 | -5.64% | 2.95% | 23.4% |
| 5 | -0.82 | -0.39 | -3.81% | 1.78% | 14.1% |
| 10 | -0.59 | -0.18 | -1.96% | 1.12% | 8.9% |
| 20 | -0.35 | 0.03 | -0.88% | 0.72% | 5.7% |
| 40 | -0.16 | 0.17 | -0.36% | 0.51% | 4.1% |
| 60 | -0.10 | 0.21 | -0.22% | 0.45% | 3.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.05 | 0.02 | 0.01 | 0.04 | 0.06 | 0.07 | 0.09 | 0.06 | 0.06 | 0.11 | 0.11 | 0.11 | 0.10 | 0.11 | 0.10 | 0.09 | 0.12 | 0.12 | 0.14 | 0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.16 | 0.46 | 0.06 | -0.62 | -1.44 | 0.46 | 0.06 |
| 2013 | 0.01 | 1.08 | 0.66 | 0.30 | -0.75 | 1.08 | 0.66 |
| 2014 | -0.21 | 0.18 | -0.28 | -0.06 | -1.09 | 0.18 | -0.28 |
| 2015 | 0.22 | 1.24 | 0.91 | 0.04 | -0.78 | 1.24 | 0.91 |
| 2016 | 0.08 | -1.16 | -1.45 | -0.89 | -1.70 | -1.16 | -1.45 |
| 2017 | 0.45 | 1.67 | 1.38 | 1.42 | 0.70 | 1.67 | 1.38 |
| 2018 | -0.12 | -0.42 | -0.71 | -0.72 | -1.39 | -0.42 | -0.71 |
| 2019 | 0.02 | -0.96 | -1.30 | 0.43 | -0.26 | -0.96 | -1.30 |
| 2020 | -0.07 | -0.52 | -0.76 | -0.58 | -1.24 | -0.52 | -0.76 |
| 2021 | -0.06 | 1.41 | 1.11 | -1.14 | -1.79 | 1.41 | 1.11 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.21

- Top 1% of name-days: -45% of the gross P&L (19% of the absolute contributions); top 10 names: -34%.
- Returns clipped at ±30%: gross Sharpe 0.17 (return a year 0.37% against 0.48%).
- Against the market: long side 0.10% a year (Sharpe 0.05), short side 0.37% (Sharpe 0.25; positive = its names lagged the market); long share 21%. Raw: long 7.96%, short -7.49%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -8% | -0.04% | -0.03 | 0.34 |
| mid | 93% | 0.44% | 0.34 | 0.33 |
| high | 16% | 0.07% | 0.07 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GERN@2004-01-02 | GERN | -0.165% | -34.4% | 59 |
| CPE@2004-01-02 | CPE | 0.159% | 33.3% | 417 |
| APPY@2007-08-28 | RIOT | -0.128% | -26.8% | 415 |
| NTN@2004-01-02 | BTX | 0.125% | 26.1% | 127 |
| TMHC@2013-04-10 | TMHC | -0.088% | -18.4% | 1663 |
| ANGI@2011-11-17 | ANGI | -0.083% | -17.3% | 1883 |
| SPWRA@2008-09-30 | SPWR | 0.080% | 16.6% | 2331 |
| NHTC@2015-02-17 | NHTC | 0.073% | 15.2% | 566 |
| FCEL@2004-01-02 | FCEL | -0.069% | -14.4% | 269 |
| BRY@2018-07-26 | BRY | -0.068% | -14.2% | 37 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-09-27 | GERN@2004-01-02 | GERN | 0.01629 | -62.9% | -1.0247% | -21.5% |  |
| 2019-09-12 | AAVL@2014-07-31 | ADVM | -0.01707 | -50.3% | 0.8594% | 18.0% |  |
| 2018-11-07 | SEND@2017-11-15 | SEND | 0.01769 | 35.5% | 0.6287% | 13.2% |  |
| 2016-11-03 | ERII@2008-07-02 | ERII | 0.02251 | -22.6% | -0.5078% | -10.6% |  |
| 2015-02-13 | MX@2011-03-11 | MX | -0.00870 | -49.9% | 0.4346% | 9.1% |  |
| 2018-08-02 | STAA@2004-01-02 | STAA | 0.01962 | 21.5% | 0.4212% | 8.8% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00214 | 193.5% | -0.4144% | -8.7% |  |
| 2018-11-07 | MDXG@2013-04-25 | MDXG | 0.00966 | -41.2% | -0.3976% | -8.3% |  |
| 2018-09-28 | GERN@2004-01-02 | GERN | 0.01635 | -23.8% | -0.3892% | -8.2% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | 0.00403 | 95.9% | 0.3865% | 8.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.21

- Top 1% of name-days: 139% of the gross P&L (26% of the absolute contributions); top 10 names: 111%.
- Returns clipped at ±30%: gross Sharpe -0.24 (return a year -1.79% against -1.63%).
- Against the market: long side -4.08% a year (Sharpe -0.64), short side 2.45% (Sharpe 0.41; positive = its names lagged the market); long share 250%. Raw: long 3.60%, short -5.23%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 184% | -3.00% | -0.54 | 0.34 |
| mid | -39% | 0.63% | 0.13 | 0.31 |
| high | -46% | 0.75% | 0.18 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SAGE@2014-07-18 | SAGE | -0.567% | 34.8% | 84 |
| UNFI@2004-01-02 | UNFI | -0.536% | 32.9% | 69 |
| MDC@2004-01-02 | MDC | 0.418% | -25.7% | 793 |
| APPY@2007-08-28 | RIOT | -0.389% | 23.9% | 120 |
| CREE@2004-01-02 | CREE | 0.389% | -23.9% | 291 |
| PLT@2004-01-02 | POLY | -0.381% | 23.4% | 238 |
| SGH@2017-05-24 | SGH | -0.378% | 23.2% | 103 |
| ALNY@2004-05-28 | ALNY | -0.376% | 23.1% | 182 |
| NTN@2004-01-02 | BTX | 0.363% | -22.3% | 117 |
| MOS@2004-10-25 | MOS | -0.354% | 21.7% | 300 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-07-16 | ALNY@2004-05-28 | ALNY | -0.06214 | 53.0% | -3.2958% | 20.3% |  |
| 2019-09-12 | AAVL@2014-07-31 | ADVM | -0.05780 | -50.3% | 2.9093% | -17.9% |  |
| 2019-06-03 | MLAB@2004-01-02 | MLAB | 0.11278 | -25.7% | -2.9013% | 17.8% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.02278 | 124.5% | 2.8355% | -17.4% |  |
| 2021-09-28 | UNFI@2004-01-02 | UNFI | -0.10433 | 23.7% | -2.4757% | 15.2% |  |
| 2018-12-13 | MW@2004-01-02 | TLRD | -0.08292 | -29.8% | 2.4744% | -15.2% |  |
| 2017-06-23 | SNCR@2006-06-15 | SNCR | -0.06990 | 33.3% | -2.3299% | 14.3% |  |
| 2017-09-15 | NCMI@2007-02-08 | NCMI | 0.12370 | 18.2% | 2.2568% | -13.9% |  |
| 2018-11-28 | CHS@2004-01-02 | CHS | -0.06061 | -34.6% | 2.0949% | -12.9% |  |
| 2018-09-27 | GERN@2004-01-02 | GERN | 0.03307 | -62.9% | -2.0808% | 12.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.16 | 0.09 | 0.23 |

## Trials

Trials in this window, every evaluation counted: **20,988**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
