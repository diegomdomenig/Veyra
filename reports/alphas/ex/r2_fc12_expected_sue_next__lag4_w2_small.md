# r2_fc12_expected_sue_next__lag4_w2_small

The lag-four term alone, -sue[3] (clipped +-3), on the main's book: in the pre-release window: from w sessions before the expected next release (t_R of the same fiscal quarter a year earlier + 364 days) until the release, at most 10 sessions after the expected date; sessions with at least 50 such names, w = 2; the less liquid half (63-session dollar volume, previous session) only.

Family FU-C, catalogue idea FC12; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.74** |
| Sharpe, gross, unsmoothed | 0.68 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.75 / 0.68 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.71 / 0.65 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 82% / 27% / -2% |
| rank IC (1 session ahead), mean | 0.0019 |
| IC information ratio, annualised | 1.18 |
| IC t-stat (Newey-West, 10 lags) | 2.14 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 3% |
| event IC (scored names only), mean / t-stat | 0.0086 / 2.01 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.13 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.74 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.16 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.16 |
| Sharpe, net, traded one session later | 0.15 |
| Sharpe, net of the cost model ($100M) | -3.43 |
| annual return, net of 5 bps | 0.62% |
| daily turnover | 16.8% |
| cost-model cost a year | 19.55% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.64% / 1.17% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 33% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.75.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.74 | 0.81 |
| best-gross half-life | 2 | 0 |
| Sharpe, gross, unsmoothed | 0.68 | 0.81 |
| residual Sharpe after momentum and reversal | 0.75 | 0.81 |
| Sharpe, gross, returns clipped at ±30% | 0.71 | 0.80 |
| rank IC x 100 | 0.19 | 0.20 |
| IC t-stat | 2.14 | 2.26 |
| P&L t-stat, gross, unsmoothed | 2.13 | 2.56 |
| Sharpe, gross, best-net half-life | 0.74 | 0.80 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.16 | 0.33 |
| best-net half-life | 2 | 2 |
| style R² | 0.01 | 0.01 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.74 | **0.75** | 0.02 | -0.01 | 0.00 |
| unsmoothed (h0) | 0.68 | 0.68 | 0.03 | -0.02 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.02 | 0.01 | 0.02 | -0.02 | 0.01 | 0.02 | 0.02 | -0.04 | 0.06 | 0.01 | 0.01 | 0.01 | -0.00 | 0.00 | 0.01 | 0.16 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.02 | 0.68 | -0.14% | 3.93% | 31.2% |
| 2 | 0.16 | 0.74 | 0.62% | 2.11% | 16.8% |
| 5 | 0.03 | 0.60 | 0.11% | 1.70% | 13.5% |
| 10 | -0.12 | 0.44 | -0.36% | 1.58% | 12.6% |
| 20 | -0.45 | 0.03 | -1.30% | 1.18% | 9.3% |
| 40 | -0.78 | -0.46 | -1.68% | 0.45% | 3.6% |
| 60 | -0.80 | -0.50 | -1.74% | 0.42% | 3.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.19 | 0.12 | 0.08 | 0.05 | -0.01 | 0.03 | -0.06 | -0.02 | 0.06 | -0.07 | -0.19 | -0.12 | 0.10 | 0.05 | -0.03 | -0.02 | -0.04 | -0.06 | -0.06 | -0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.22 | -0.63 | -0.96 | -0.49 | -0.96 | -0.63 | -0.96 |
| 2013 | -0.22 | 1.44 | 0.67 | 0.42 | -0.45 | 1.44 | 0.67 |
| 2014 | -0.29 | -0.68 | -1.35 | -1.57 | -2.43 | -0.68 | -1.35 |
| 2015 | 0.07 | 0.81 | 0.13 | 1.61 | 0.75 | 0.81 | 0.13 |
| 2016 | 0.18 | 2.15 | 1.58 | 0.11 | -0.54 | 2.15 | 1.58 |
| 2017 | 0.82 | 2.47 | 1.84 | 1.99 | 1.16 | 2.47 | 1.84 |
| 2018 | -0.17 | -0.55 | -1.17 | -0.39 | -1.02 | -0.55 | -1.17 |
| 2019 | 0.59 | 1.93 | 1.39 | 1.20 | 0.58 | 1.93 | 1.39 |
| 2020 | 0.47 | 0.04 | -0.39 | 1.84 | 1.25 | 0.04 | -0.39 |
| 2021 | 0.42 | 0.28 | -0.44 | 1.41 | 0.69 | 0.28 | -0.44 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.74

- Top 1% of name-days: 82% of the gross P&L (27% of the absolute contributions); top 10 names: -2%.
- Returns clipped at ±30%: gross Sharpe 0.71 (return a year 2.66% against 2.83%).
- Against the market: long side 1.64% a year (Sharpe 0.46), short side 1.17% (Sharpe 0.33; positive = its names lagged the market); long share 58%. Raw: long 4.81%, short -1.98%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 86% | 2.43% | 0.70 | 0.26 |
| mid | 14% | 0.39% | 0.18 | 0.13 |
| high | 0% | 0.01% | 0.55 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BMI@2004-01-02 | BMI | -0.244% | -8.6% | 461 |
| ASPS@2009-08-10 | ASPS | -0.235% | -8.3% | 450 |
| SFNC@2004-01-02 | SFNC | 0.222% | 7.9% | 584 |
| CTRN@2005-05-18 | CTRN | 0.216% | 7.6% | 17 |
| PLAB@2004-01-02 | PLAB | -0.179% | -6.3% | 78 |
| FOSL@2004-01-02 | FOSL | 0.167% | 5.9% | 91 |
| ASTE@2004-01-02 | ASTE | -0.166% | -5.9% | 615 |
| ANGI@2011-11-17 | ANGI | 0.162% | 5.7% | 271 |
| MANH@2004-01-02 | MANH | 0.141% | 5.0% | 406 |
| FCBP@2004-01-02 | PACW | -0.134% | -4.7% | 314 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-10-17 | BMI@2004-01-02 | BMI | 0.13981 | -12.2% | -1.7064% | -6.0% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | 0.01677 | 87.7% | 1.4709% | 5.2% |  |
| 2020-08-27 | LCI@2004-01-02 | LCI | -0.08312 | -14.7% | 1.2227% | 4.3% |  |
| 2020-09-01 | SCSC@2004-01-02 | SCSC | 0.09168 | -13.3% | -1.2217% | -4.3% |  |
| 2020-05-27 | PLAB@2004-01-02 | PLAB | 0.13649 | -8.6% | -1.1790% | -4.2% |  |
| 2020-04-15 | FIXX@2018-03-28 | FIXX | -0.04085 | -27.8% | 1.1342% | 4.0% |  |
| 2020-05-22 | BKE@2004-01-02 | BKE | 0.16601 | -6.5% | -1.0857% | -3.8% |  |
| 2017-03-15 | RUBI@2014-04-02 | RUBI | -0.03885 | -27.8% | 1.0789% | 3.8% |  |
| 2020-08-26 | RSC@2004-01-02 | REX | -0.05755 | -18.2% | 1.0489% | 3.7% |  |
| 2019-07-18 | EGBN@2004-01-02 | EGBN | -0.03832 | -26.8% | 1.0252% | 3.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.68

- Top 1% of name-days: 15% of the gross P&L (17% of the absolute contributions); top 10 names: -7%.
- Returns clipped at ±30%: gross Sharpe 0.65 (return a year 3.61% against 3.87%).
- Against the market: long side 2.23% a year (Sharpe 0.49), short side 1.62% (Sharpe 0.34; positive = its names lagged the market); long share 58%. Raw: long 5.46%, short -1.59%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 80% | 3.11% | 0.61 | 0.21 |
| mid | 20% | 0.76% | 0.24 | 0.11 |
| high | 0% | 0.00% | n/a | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ASPS@2009-08-10 | ASPS | -0.418% | -10.8% | 118 |
| PBYI@2012-10-19 | PBYI | -0.393% | -10.2% | 37 |
| RLD@2010-07-16 | RLD | 0.344% | 8.9% | 25 |
| PRAA@2004-01-02 | PRAA | -0.240% | -6.2% | 116 |
| NMBL@2013-12-13 | NMBL | 0.232% | 6.0% | 2 |
| BMI@2004-01-02 | BMI | -0.231% | -6.0% | 46 |
| NPTN@2011-02-02 | NPTN | 0.218% | 5.6% | 55 |
| ENV@2010-07-29 | ENV | 0.212% | 5.5% | 101 |
| ZLTQ@2011-10-19 | ZLTQ | 0.209% | 5.4% | 44 |
| LPSN@2004-01-02 | LPSN | -0.207% | -5.4% | 92 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-11-13 | RLD@2010-07-16 | RLD | 0.14076 | 25.1% | 3.5391% | 9.2% |  |
| 2019-03-01 | PBYI@2012-10-19 | PBYI | -0.07357 | 40.0% | -2.9416% | -7.6% |  |
| 2015-08-11 | ENV@2010-07-29 | ENV | -0.07580 | -35.0% | 2.6542% | 6.9% |  |
| 2017-03-07 | NMBL@2013-12-13 | NMBL | 0.05100 | 46.3% | 2.3600% | 6.1% |  |
| 2021-03-01 | ATNX@2017-06-14 | ATNX | -0.03719 | -54.9% | 2.0410% | 5.3% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | 0.02237 | 87.7% | 1.9621% | 5.1% |  |
| 2020-05-11 | REPH@2014-03-07 | REPH | -0.04824 | -39.7% | 1.9135% | 5.0% |  |
| 2020-08-11 | OMER@2009-10-08 | OMER | -0.07099 | -25.5% | 1.8080% | 4.7% |  |
| 2016-01-22 | INDB@2004-01-02 | INDB | -0.24902 | 7.2% | -1.7976% | -4.7% |  |
| 2020-03-04 | QPSA@2011-01-21 | MEET | -0.07574 | 23.1% | -1.7499% | -4.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.24 | 0.19 | -1.65 |

## Trials

Trials in this window, every evaluation counted: **62,862**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
