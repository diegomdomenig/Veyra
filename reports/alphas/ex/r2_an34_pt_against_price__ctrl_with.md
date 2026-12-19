# r2_an34_pt_against_price__ctrl_with

Contrast (doubt test): targets moved with the price (sign(dT) = sign(gapP), same thresholds), x = sign(dT) * (1 + min(|gapP|, 0.5) / 0.25), DECAY 42.

Family AN, catalogue idea AN34; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.50** |
| Sharpe, gross, unsmoothed | -0.04 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.39 / -0.16 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.53 / -0.00 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -35% / 27% / 43% |
| rank IC (1 session ahead), mean | 0.0012 |
| IC information ratio, annualised | 0.58 |
| IC t-stat (Newey-West, 10 lags) | 1.73 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0040 / 1.74 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.11 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.50 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.36 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.36 |
| Sharpe, net, traded one session later | 0.38 |
| Sharpe, net of the cost model ($100M) | 0.23 |
| annual return, net of 5 bps | 1.77% |
| daily turnover | 3.6% |
| cost-model cost a year | 1.11% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.96% / 0.56% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 97% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.50 | 0.37 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.04 | -0.12 |
| residual Sharpe after momentum and reversal | 0.39 | 0.60 |
| Sharpe, gross, returns clipped at ±30% | 0.53 | 0.43 |
| rank IC x 100 | 0.12 | 0.18 |
| IC t-stat | 1.73 | 2.14 |
| P&L t-stat, gross, unsmoothed | -0.11 | -0.37 |
| Sharpe, gross, best-net half-life | 0.50 | 0.37 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.36 | 0.27 |
| best-net half-life | 60 | 60 |
| style R² | 0.63 | 0.72 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.50 | **0.39** | 0.86 | -0.06 | 0.63 |
| unsmoothed (h0) | -0.04 | -0.16 | 0.67 | -0.20 | 0.30 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.16 | 0.11 | 0.05 | -0.05 | -0.06 | 0.75 | 0.04 | 0.35 | 0.18 | -0.32 | -0.34 | -0.27 | -0.24 | 0.23 | 0.63 | 0.36 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.44 | -0.04 | -2.48% | 2.04% | 16.2% |
| 2 | -0.30 | 0.00 | -1.61% | 1.38% | 10.9% |
| 5 | -0.22 | 0.02 | -1.19% | 1.08% | 8.5% |
| 10 | -0.12 | 0.09 | -0.60% | 0.85% | 6.7% |
| 20 | 0.05 | 0.22 | 0.28% | 0.65% | 5.2% |
| 40 | 0.21 | 0.36 | 1.09% | 0.52% | 4.1% |
| 60 | 0.36 | 0.50 | 1.77% | 0.45% | 3.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.12 | 0.10 | 0.12 | 0.13 | 0.14 | 0.18 | 0.22 | 0.19 | 0.17 | 0.18 | 0.21 | 0.22 | 0.23 | 0.22 | 0.20 | 0.21 | 0.19 | 0.17 | 0.16 | 0.15 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.07 | 0.21 | 0.05 | 0.62 | 0.14 | 0.21 | 0.05 |
| 2013 | 0.23 | 2.07 | 1.84 | 1.15 | 0.51 | 2.07 | 1.84 |
| 2014 | 0.25 | 0.96 | 0.75 | 0.45 | 0.01 | 0.96 | 0.75 |
| 2015 | 0.31 | 1.64 | 1.51 | 1.39 | 1.04 | 1.64 | 1.51 |
| 2016 | -0.10 | -0.18 | -0.33 | 0.14 | -0.22 | -0.18 | -0.33 |
| 2017 | -0.52 | 0.44 | 0.31 | -1.81 | -2.08 | 0.44 | 0.31 |
| 2018 | -0.04 | 0.75 | 0.60 | -1.26 | -1.71 | 0.75 | 0.60 |
| 2019 | 0.12 | -1.29 | -1.43 | -0.50 | -0.98 | -1.29 | -1.43 |
| 2020 | 0.20 | 0.42 | 0.32 | -0.22 | -0.55 | 0.42 | 0.32 |
| 2021 | 0.48 | 0.82 | 0.67 | 0.18 | -0.32 | 0.82 | 0.67 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.50

- Top 1% of name-days: -35% of the gross P&L (27% of the absolute contributions); top 10 names: 43%.
- Returns clipped at ±30%: gross Sharpe 0.53 (return a year 2.51% against 2.47%).
- Against the market: long side 1.96% a year (Sharpe 0.52), short side 0.56% (Sharpe 0.19; positive = its names lagged the market); long share 78%. Raw: long 9.79%, short -7.32%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 13% | 0.33% | 0.22 | 0.13 |
| mid | 34% | 0.83% | 0.45 | 0.28 |
| high | 53% | 1.32% | 0.33 | 0.59 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVDA@2004-01-02 | NVDA | 0.247% | 10.0% | 2517 |
| AMD@2004-01-02 | AMD | 0.171% | 6.9% | 1404 |
| SQ@2015-11-19 | SQ | 0.165% | 6.7% | 1278 |
| AVII@2004-01-02 | SRPT | 0.155% | 6.3% | 2266 |
| SHOP@2015-05-21 | SHOP | 0.148% | 6.0% | 1324 |
| TDSC@2004-01-02 | DDD | 0.144% | 5.8% | 2434 |
| INHX@2004-06-04 |  | 0.142% | 5.7% | 40 |
| AVXS@2016-02-11 |  | 0.134% | 5.4% | 77 |
| AKS@2004-01-02 | AKS | -0.127% | -5.1% | 546 |
| LNKD@2011-05-19 |  | -0.123% | -5.0% | 1057 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-08-07 | ZYNE@2015-08-05 | ZYNE | 0.03117 | -55.7% | -1.7367% | -7.0% |  |
| 2017-09-28 | ZYNE@2015-08-05 | ZYNE | 0.03019 | 52.5% | 1.5849% | 6.4% |  |
| 2018-04-09 | AVXS@2016-02-11 | AVXS | 0.01751 | 81.6% | 1.4286% | 5.8% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00955 | 140.1% | 1.3378% | 5.4% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00957 | 87.7% | -0.8398% | -3.4% |  |
| 2016-09-23 | TWTR@2013-11-07 | TWTR | -0.03512 | 21.4% | -0.7521% | -3.0% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00506 | 145.0% | 0.7340% | 3.0% |  |
| 2016-06-13 | LNKD@2011-05-19 | LNKD | -0.01562 | 46.6% | -0.7286% | -2.9% |  |
| 2016-10-06 | TWTR@2013-11-07 | TWTR | -0.03307 | -20.1% | 0.6648% | 2.7% |  |
| 2017-08-09 | ZYNE@2015-08-05 | ZYNE | 0.03075 | 21.2% | 0.6522% | 2.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.04

- Top 1% of name-days: 1198% of the gross P&L (23% of the absolute contributions); top 10 names: -502%.
- Returns clipped at ±30%: gross Sharpe -0.00 (return a year -0.02% against -0.20%).
- Against the market: long side -0.30% a year (Sharpe -0.07), short side 0.12% (Sharpe 0.03; positive = its names lagged the market); long share 169%. Raw: long 7.22%, short -7.42%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -31% | 0.06% | 0.03 | 0.11 |
| mid | 428% | -0.86% | -0.32 | 0.24 |
| high | -297% | 0.60% | 0.13 | 0.61 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SOLR@2008-07-24 |  | -0.340% | 168.6% | 155 |
| FSLR@2006-11-17 | FSLR | 0.312% | -154.4% | 765 |
| MW@2004-01-02 | TLRD | -0.296% | 146.4% | 120 |
| BCEI@2011-12-15 |  | 0.289% | -143.2% | 577 |
| PCYC@2004-01-02 | PCYC | 0.269% | -133.5% | 338 |
| NVDA@2004-01-02 | NVDA | 0.264% | -131.0% | 1361 |
| GPRO@2014-06-26 | GPRO | 0.249% | -123.6% | 236 |
| RIMM@2004-01-02 | BB | 0.246% | -121.8% | 550 |
| BLUE@2013-06-19 | BLUE | 0.244% | -120.8% | 718 |
| AVII@2004-01-02 | SRPT | -0.225% | 111.4% | 812 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-10-06 | SOLR@2008-07-24 | GTAT | 0.02444 | -92.8% | -2.2672% | 112.5% | yes |
| 2017-03-09 | MW@2004-01-02 | TLRD | 0.05906 | -32.2% | -1.9030% | 94.4% |  |
| 2017-02-17 | SPWRA@2008-09-30 | SPWR | -0.09769 | 16.7% | -1.6331% | 81.0% |  |
| 2012-08-08 | DF@2004-01-02 | DF | 0.03744 | 40.6% | 1.5194% | -75.4% |  |
| 2012-06-27 | ARNA@2004-01-02 | ARNA | 0.04727 | 28.7% | 1.3567% | -67.3% |  |
| 2018-04-09 | AVXS@2016-02-11 | AVXS | 0.01515 | 81.6% | 1.2360% | -61.3% |  |
| 2015-10-23 | P@2011-06-15 | P | 0.03382 | -35.4% | -1.1983% | 59.4% |  |
| 2014-10-07 | SOLR@2008-07-24 | GTAT | 0.02175 | 51.2% | 1.1148% | -55.3% |  |
| 2017-11-10 | FOSL@2004-01-02 | FOSL | -0.06854 | 16.2% | -1.1101% | 55.1% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | -0.01474 | 74.6% | -1.0993% | 54.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.01 | 0.08 | 0.28 |

## Trials

Trials in this window, every evaluation counted: **92,143**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
