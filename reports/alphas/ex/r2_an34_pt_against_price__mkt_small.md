# r2_an34_pt_against_price__mkt_small

As mkt, ranks 1,001-2,000 only.

Family AN, catalogue idea AN34; neutralisation: market+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.52** |
| Sharpe, gross, unsmoothed | 0.51 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.44 / 0.47 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.58 / 0.65 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 32% / 20% / 53% |
| rank IC (1 session ahead), mean | 0.0012 |
| IC information ratio, annualised | 0.70 |
| IC t-stat (Newey-West, 10 lags) | 1.41 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0118 / 1.96 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.16 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.52 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.44 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.44 |
| Sharpe, net, traded one session later | 0.43 |
| Sharpe, net of the cost model ($100M) | 0.06 |
| annual return, net of 5 bps | 2.22% |
| daily turnover | 2.3% |
| cost-model cost a year | 2.18% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.87% / -0.26% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 31% |

## Two neutralisations

Headline: **market+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: market. Correlation of their daily gross P&L: 0.89.

| metric | **market+style** (headline) | market |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.52 | 0.68 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.51 | 0.31 |
| residual Sharpe after momentum and reversal | 0.44 | 0.66 |
| Sharpe, gross, returns clipped at ±30% | 0.58 | 0.81 |
| rank IC x 100 | 0.12 | 0.23 |
| IC t-stat | 1.41 | 2.50 |
| P&L t-stat, gross, unsmoothed | 2.16 | 1.15 |
| Sharpe, gross, best-net half-life | 0.52 | 0.68 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.44 | 0.61 |
| best-net half-life | 60 | 60 |
| style R² | 0.06 | 0.07 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (market+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.52 | **0.44** | 0.15 | 0.01 | 0.03 |
| unsmoothed (h0) | 0.51 | 0.47 | 0.08 | 0.02 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.06 | 0.10 | -0.00 | 0.04 | -0.02 | 0.15 | -0.06 | 0.10 | -0.01 | -0.13 | -0.10 | -0.07 | -0.11 | 0.11 | 0.06 | 0.42 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.37 | 0.51 | 2.49% | 0.86% | 6.8% |
| 2 | 0.22 | 0.32 | 1.37% | 0.55% | 4.3% |
| 5 | 0.30 | 0.39 | 1.73% | 0.44% | 3.5% |
| 10 | 0.35 | 0.43 | 1.91% | 0.38% | 3.0% |
| 20 | 0.14 | 0.22 | 0.79% | 0.32% | 2.6% |
| 40 | 0.18 | 0.25 | 1.03% | 0.31% | 2.5% |
| 60 | 0.44 | 0.52 | 2.22% | 0.28% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.12 | 0.10 | 0.14 | 0.10 | 0.09 | 0.17 | 0.24 | 0.26 | 0.29 | 0.27 | 0.28 | 0.30 | 0.24 | 0.22 | 0.29 | 0.23 | 0.24 | 0.23 | 0.29 | 0.26 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -1.35 | 0.35 | 0.28 | 0.07 | 0.02 | 0.35 | 0.28 |
| 2013 | 0.23 | 0.76 | 0.64 | 1.92 | 1.63 | 0.76 | 0.64 |
| 2014 | -0.55 | 0.46 | 0.34 | -0.92 | -1.08 | 0.46 | 0.34 |
| 2015 | nan | 0.31 | 0.25 | n/a | n/a | 0.31 | 0.25 |
| 2016 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2017 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2018 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2019 | -0.44 | -0.81 | -0.87 | -0.90 | -1.07 | -0.81 | -0.87 |
| 2020 | 0.31 | 1.54 | 1.43 | 1.77 | 1.53 | 1.54 | 1.43 |
| 2021 | 0.08 | 0.98 | 0.84 | 0.13 | -0.06 | 0.98 | 0.84 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.52

- Top 1% of name-days: 32% of the gross P&L (20% of the absolute contributions); top 10 names: 53%.
- Returns clipped at ±30%: gross Sharpe 0.58 (return a year 2.78% against 2.64%).
- Against the market: long side 2.87% a year (Sharpe 0.62), short side -0.26% (Sharpe -0.06; positive = its names lagged the market); long share 110%. Raw: long 8.50%, short -5.87%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -14% | -0.37% | -0.11 | 0.21 |
| mid | 144% | 3.80% | 0.92 | 0.26 |
| high | -30% | -0.79% | -0.42 | 0.05 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NUVA@2004-05-13 | NUVA | 0.395% | 15.0% | 601 |
| MTDR@2012-02-02 | MTDR | 0.392% | 14.9% | 574 |
| STMP@2004-01-02 |  | 0.337% | 12.8% | 532 |
| CELL@2004-01-02 | CELL | 0.276% | 10.5% | 105 |
| SMSC@2004-01-02 | SMSC | -0.272% | -10.3% | 127 |
| HTI@2004-11-01 | HALO | -0.271% | -10.3% | 1054 |
| FATE@2013-10-01 | FATE | 0.270% | 10.3% | 520 |
| SZI@2004-05-12 | XPO | 0.260% | 9.9% | 406 |
| MPWR@2004-11-19 | MPWR | 0.237% | 9.0% | 651 |
| SFIX@2017-11-17 | SFIX | -0.234% | -8.9% | 484 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-01-12 | TKMR@2010-11-15 | TKMR | -0.05008 | 57.2% | -2.8644% | -10.9% |  |
| 2012-05-02 | SMSC@2004-01-02 | SMSC | -0.06351 | 38.8% | -2.4663% | -9.4% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | 0.02270 | 95.9% | 2.1781% | 8.3% |  |
| 2014-11-28 | SYRG@2011-07-27 | SYRG | -0.11457 | -18.5% | 2.1219% | 8.1% |  |
| 2020-02-20 | STMP@2004-01-02 | STMP | 0.02753 | 65.5% | 1.8034% | 6.9% |  |
| 2020-04-15 | FIXX@2018-03-28 | FIXX | 0.06459 | -27.8% | -1.7933% | -6.8% |  |
| 2014-12-09 | SYRG@2011-07-27 | SYRG | -0.11029 | 14.7% | -1.6215% | -6.2% |  |
| 2012-01-05 | DNDN@2004-01-02 | DNDN | -0.04045 | 39.7% | -1.6073% | -6.1% |  |
| 2020-03-09 | MTDR@2012-02-02 | MTDR | -0.02197 | -64.1% | 1.4085% | 5.4% |  |
| 2020-01-31 | ADNT@2016-10-31 | ADNT | 0.04258 | 33.1% | 1.4083% | 5.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.51

- Top 1% of name-days: -12% of the gross P&L (12% of the absolute contributions); top 10 names: -3%.
- Returns clipped at ±30%: gross Sharpe 0.65 (return a year 3.98% against 3.43%).
- Against the market: long side 1.87% a year (Sharpe 0.31), short side 1.57% (Sharpe 0.30; positive = its names lagged the market); long share 54%. Raw: long 5.65%, short -2.22%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 25% | 0.84% | 0.20 | 0.12 |
| mid | 86% | 2.94% | 0.53 | 0.16 |
| high | -10% | -0.36% | -0.12 | 0.03 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ARCT@2017-11-16 | ARCT | -0.578% | -16.8% | 34 |
| CODX@2017-07-12 | CODX | 0.521% | 15.2% | 119 |
| BBBY@2004-01-02 | BBBY | 0.465% | 13.6% | 61 |
| ALLK@2018-07-19 | ALLK | -0.458% | -13.3% | 13 |
| HAQ.U@2005-07-29 | ALT | -0.441% | -12.8% | 52 |
| RLGY@2012-10-11 | RLGY | -0.387% | -11.3% | 16 |
| MTDR@2012-02-02 | MTDR | 0.386% | 11.2% | 92 |
| OIS@2004-01-02 | OIS | 0.374% | 10.9% | 36 |
| PLAY@2014-10-10 | PLAY | 0.342% | 10.0% | 152 |
| WTW@2004-01-02 | WW | -0.341% | -9.9% | 177 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-12-22 | ALLK@2018-07-19 | ALLK | 0.06944 | -89.9% | -6.2405% | -18.2% | yes |
| 2021-01-07 | ARCT@2017-11-16 | ARCT | -0.09544 | 35.6% | -3.4025% | -9.9% |  |
| 2021-06-30 | HAQ.U@2005-07-29 | ALT | 0.08801 | -38.1% | -3.3486% | -9.8% |  |
| 2013-04-05 | RIGL@2004-01-02 | RIGL | 0.06338 | -40.2% | -2.5504% | -7.4% |  |
| 2013-06-03 | SNTA@2007-02-06 | SNTA | -0.07380 | -34.0% | 2.5100% | 7.3% |  |
| 2012-01-05 | ACOM@2009-11-05 | ACOM | 0.12297 | 20.1% | 2.4734% | 7.2% |  |
| 2020-08-19 | MNTA@2004-06-22 | MNTA | 0.03242 | 69.2% | 2.2422% | 6.5% |  |
| 2020-03-09 | PETD@2004-01-02 | PDCE | 0.04109 | -48.2% | -1.9816% | -5.8% |  |
| 2019-11-08 | GDOT@2010-07-22 | GDOT | 0.10686 | -18.1% | -1.9302% | -5.6% |  |
| 2020-03-19 | NCMI@2007-02-08 | NCMI | 0.03094 | 62.4% | 1.9294% | 5.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.03 | 0.20 | -0.13 |

## Trials

Trials in this window, every evaluation counted: **92,297**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
