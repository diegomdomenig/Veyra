# r2_xs18_ea_drift_news_silence__rank

As main with the rank transform.

Family XS, catalogue idea XS18; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.44** |
| Sharpe, gross, unsmoothed | 0.20 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.14 / -0.16 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.50 / 0.30 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -117% / 12% / -5% |
| rank IC (1 session ahead), mean | 0.0057 |
| IC information ratio, annualised | 1.98 |
| IC t-stat (Newey-West, 10 lags) | 5.84 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0074 / 5.55 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.63 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.44 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.22 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.22 |
| Sharpe, net, traded one session later | 0.22 |
| Sharpe, net of the cost model ($100M) | 0.05 |
| annual return, net of 5 bps | 0.58% |
| daily turnover | 2.6% |
| cost-model cost a year | 0.78% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.08% / 0.07% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.44 | 0.30 |
| best-gross half-life | 60 | 5 |
| Sharpe, gross, unsmoothed | 0.20 | 0.17 |
| residual Sharpe after momentum and reversal | 0.14 | 0.32 |
| Sharpe, gross, returns clipped at ±30% | 0.50 | 0.38 |
| rank IC x 100 | 0.57 | 0.63 |
| IC t-stat | 5.84 | 5.66 |
| P&L t-stat, gross, unsmoothed | 0.63 | 0.53 |
| Sharpe, gross, best-net half-life | 0.44 | 0.28 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.22 | 0.11 |
| best-net half-life | 60 | 60 |
| style R² | 0.74 | 0.76 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.44 | **0.14** | 0.45 | 0.05 | 0.61 |
| unsmoothed (h0) | 0.20 | -0.16 | 0.42 | 0.04 | 0.52 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.17 | 0.17 | 0.04 | -0.03 | 0.07 | 0.69 | -0.09 | 0.47 | 0.11 | -0.42 | -0.41 | -0.22 | -0.29 | 0.55 | 0.74 | -0.31 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.65 | 0.20 | -1.72% | 2.01% | 15.9% |
| 2 | -0.35 | 0.25 | -0.91% | 1.31% | 10.4% |
| 5 | -0.10 | 0.36 | -0.24% | 0.89% | 7.0% |
| 10 | 0.06 | 0.40 | 0.14% | 0.60% | 4.8% |
| 20 | 0.15 | 0.42 | 0.37% | 0.44% | 3.5% |
| 40 | 0.20 | 0.43 | 0.52% | 0.35% | 2.8% |
| 60 | 0.22 | 0.44 | 0.58% | 0.32% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.57 | 0.56 | 0.55 | 0.56 | 0.55 | 0.56 | 0.54 | 0.54 | 0.55 | 0.55 | 0.54 | 0.51 | 0.48 | 0.48 | 0.48 | 0.49 | 0.49 | 0.50 | 0.49 | 0.49 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.30 | 0.46 | 0.13 | 0.83 | -0.68 | 0.46 | 0.13 |
| 2013 | -0.08 | -0.87 | -1.35 | -2.11 | -3.85 | -0.87 | -1.35 |
| 2014 | 0.44 | 1.54 | 1.06 | 0.01 | -1.61 | 1.54 | 1.06 |
| 2015 | 1.12 | 1.76 | 1.52 | 1.54 | 0.60 | 1.76 | 1.52 |
| 2016 | 0.27 | -1.50 | -1.72 | -1.70 | -2.68 | -1.50 | -1.72 |
| 2017 | 1.03 | 1.34 | 1.04 | 2.08 | 0.88 | 1.34 | 1.04 |
| 2018 | 0.76 | 1.45 | 1.15 | 0.96 | -0.45 | 1.45 | 1.15 |
| 2019 | 0.40 | -0.51 | -0.75 | 0.19 | -0.78 | -0.51 | -0.75 |
| 2020 | 0.51 | 0.57 | 0.44 | -0.04 | -0.46 | 0.57 | 0.44 |
| 2021 | 0.98 | 0.85 | 0.66 | 0.39 | -0.28 | 0.85 | 0.66 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.44

- Top 1% of name-days: -117% of the gross P&L (12% of the absolute contributions); top 10 names: -5%.
- Returns clipped at ±30%: gross Sharpe 0.50 (return a year 1.30% against 1.16%).
- Against the market: long side 1.08% a year (Sharpe 0.66), short side 0.07% (Sharpe 0.06; positive = its names lagged the market); long share 94%. Raw: long 8.94%, short -7.79%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 20% | 0.23% | 0.23 | 0.31 |
| mid | 62% | 0.72% | 0.59 | 0.34 |
| high | 18% | 0.21% | 0.16 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.101% | -8.7% | 2257 |
| DXCM@2005-04-14 | DXCM | 0.052% | 4.5% | 2430 |
| SGMS@2004-01-02 | SGMS | -0.052% | -4.5% | 2517 |
| NVAX@2004-01-02 | NVAX | -0.042% | -3.6% | 919 |
| FTNT@2009-11-18 | FTNT | 0.040% | 3.5% | 2372 |
| DVAX@2004-02-19 | DVAX | 0.038% | 3.3% | 986 |
| EPAM@2012-02-08 | EPAM | 0.035% | 3.1% | 2048 |
| STRP@2013-08-01 |  | -0.034% | -3.0% | 556 |
| NFLX@2004-01-02 | NFLX | 0.034% | 3.0% | 2517 |
| ASPS@2009-08-10 | ASPS | -0.034% | -2.9% | 2079 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.00217 | 134.8% | -0.2932% | -2.5% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00082 | 295.4% | -0.2414% | -2.1% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00217 | 92.7% | -0.2010% | -1.7% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00191 | 103.9% | -0.1990% | -1.7% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.00260 | 68.6% | -0.1783% | -1.5% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00122 | 130.0% | 0.1590% | 1.4% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00161 | -92.8% | 0.1490% | 1.3% | yes |
| 2021-01-29 | GME@2004-01-02 | GME | -0.00218 | 67.9% | -0.1481% | -1.3% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00122 | 112.2% | -0.1366% | -1.2% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00070 | 193.5% | 0.1351% | 1.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.20

- Top 1% of name-days: -346% of the gross P&L (15% of the absolute contributions); top 10 names: -89%.
- Returns clipped at ±30%: gross Sharpe 0.30 (return a year 0.76% against 0.53%).
- Against the market: long side 0.97% a year (Sharpe 0.52), short side -0.46% (Sharpe -0.24; positive = its names lagged the market); long share 190%. Raw: long 8.84%, short -8.31%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 64% | 0.34% | 0.32 | 0.31 |
| mid | 14% | 0.07% | 0.06 | 0.33 |
| high | 22% | 0.12% | 0.08 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.244% | -45.9% | 1294 |
| BBBY@2004-01-02 | BBBY | -0.091% | -17.0% | 1408 |
| STRP@2013-08-01 | STRP | -0.071% | -13.4% | 347 |
| ZS@2018-03-16 | ZS | -0.061% | -11.5% | 419 |
| ASPS@2009-08-10 | ASPS | -0.053% | -9.9% | 1308 |
| CVM@2004-01-02 | CVM | 0.052% | 9.8% | 312 |
| BLI@2004-01-02 | BIG | -0.050% | -9.4% | 1602 |
| AVAV@2007-01-23 | AVAV | -0.049% | -9.2% | 1495 |
| THO@2004-01-02 | THO | 0.047% | 8.8% | 1578 |
| AA@2016-11-01 | AA | 0.047% | 8.8% | 640 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.00457 | 134.8% | -0.6156% | -11.6% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00632 | 92.7% | -0.5859% | -11.0% |  |
| 2021-01-22 | GME@2004-01-02 | GME | -0.00987 | 51.1% | -0.5040% | -9.5% |  |
| 2021-01-13 | GME@2004-01-02 | GME | -0.00851 | 57.4% | -0.4883% | -9.2% |  |
| 2021-01-27 | CVM@2004-01-02 | CVM | -0.00616 | 72.5% | -0.4465% | -8.4% |  |
| 2020-01-21 | CVM@2004-01-02 | CVM | 0.01548 | 22.9% | 0.3551% | 6.7% |  |
| 2020-01-31 | NAV@2004-01-02 | NAV | -0.00548 | 52.1% | -0.2858% | -5.4% |  |
| 2021-10-19 | RIMM@2004-01-02 | BB | -0.01893 | 14.1% | -0.2661% | -5.0% |  |
| 2019-10-10 | BBBY@2004-01-02 | BBBY | -0.01173 | 21.6% | -0.2532% | -4.8% |  |
| 2021-01-27 | FIZ@2004-01-02 | FIZZ | -0.00621 | 40.2% | -0.2494% | -4.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.47 | 0.46 | 0.78 |

## Trials

Trials in this window, every evaluation counted: **26,700**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
