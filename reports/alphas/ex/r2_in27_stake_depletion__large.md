# r2_in27_stake_depletion__large

IN27: how much of their stakes insiders sold over the year. DEP = shares sold (code S, plans and exercise-linked sales included, sell-to-cover excluded) by officers and directors who are people on the roster with a known stake, with K in the last W sessions, over the sum of (stake + those sales); stake = the latest shares after of each common-stock account reported on a Form 3/4/5 in the last 400 days, split-adjusted; score -DEP, carried (0 where no counted owner sold; no score where none counts); W = 252 sessions, the more liquid half of the universe only (63-session dollar volume through t-1).

Family IN, catalogue idea IN27; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **-0.17** |
| Sharpe, gross, unsmoothed | -0.25 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.08 / 0.05 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | -0.31 / -0.35 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -224% / 14% / -71% |
| rank IC (1 session ahead), mean | -0.0033 |
| IC information ratio, annualised | -1.32 |
| IC t-stat (Newey-West, 10 lags) | -4.25 |
| years with positive IC | 10% |
| share of names scored exactly 0 (sparse above 50%) | 8% |
| event IC (scored names only), mean / t-stat | -0.0026 / -2.53 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.79 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | -0.17 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.39 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.39 |
| Sharpe, net, traded one session later | -0.39 |
| Sharpe, net of the cost model ($100M) | -0.46 |
| annual return, net of 5 bps | -0.90% |
| daily turnover | 2.0% |
| cost-model cost a year | 0.41% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.13% / -0.27% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.17 | 0.02 |
| best-gross half-life | 40 | 20 |
| Sharpe, gross, unsmoothed | -0.25 | -0.01 |
| residual Sharpe after momentum and reversal | 0.08 | 0.05 |
| Sharpe, gross, returns clipped at ±30% | -0.31 | -0.08 |
| rank IC x 100 | -0.33 | -0.34 |
| IC t-stat | -4.25 | -3.85 |
| P&L t-stat, gross, unsmoothed | -0.79 | -0.05 |
| Sharpe, gross, best-net half-life | -0.17 | 0.01 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.39 | -0.15 |
| best-net half-life | 40 | 40 |
| style R² | 0.60 | 0.66 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | -0.17 | **0.08** | -0.31 | -0.01 | 0.38 |
| unsmoothed (h0) | -0.25 | 0.05 | -0.36 | -0.03 | 0.47 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.10 | 0.13 | -0.18 | -0.08 | 0.08 | -0.01 | -0.57 | 0.01 | -0.55 | -0.01 | 0.41 | 0.41 | 0.34 | 0.36 | -0.39 | 0.60 | -0.45 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.56 | -0.25 | -1.34% | 0.48% | 3.8% |
| 2 | -0.50 | -0.24 | -1.19% | 0.36% | 2.8% |
| 5 | -0.47 | -0.23 | -1.11% | 0.32% | 2.5% |
| 10 | -0.44 | -0.21 | -1.04% | 0.29% | 2.3% |
| 20 | -0.41 | -0.19 | -0.95% | 0.27% | 2.1% |
| 40 | -0.39 | -0.17 | -0.90% | 0.25% | 2.0% |
| 60 | -0.40 | -0.18 | -0.90% | 0.25% | 2.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.33 | -0.33 | -0.32 | -0.32 | -0.31 | -0.31 | -0.32 | -0.31 | -0.31 | -0.32 | -0.31 | -0.31 | -0.31 | -0.32 | -0.32 | -0.31 | -0.31 | -0.31 | -0.31 | -0.30 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.08 | 0.67 | 0.35 | 0.39 | -0.04 | 0.67 | 0.35 |
| 2013 | -0.06 | 1.57 | 1.15 | 1.09 | 0.49 | 1.57 | 1.15 |
| 2014 | -0.57 | -1.30 | -1.59 | -1.44 | -1.86 | -1.30 | -1.59 |
| 2015 | -0.67 | -1.66 | -1.93 | -1.56 | -1.92 | -1.66 | -1.93 |
| 2016 | 0.18 | 1.91 | 1.68 | 1.88 | 1.54 | 1.91 | 1.68 |
| 2017 | -0.60 | -1.45 | -1.78 | -1.36 | -1.83 | -1.45 | -1.78 |
| 2018 | -0.29 | -0.47 | -0.74 | -0.23 | -0.60 | -0.47 | -0.74 |
| 2019 | -0.28 | 0.53 | 0.32 | 0.47 | 0.19 | 0.53 | 0.32 |
| 2020 | -0.76 | -1.50 | -1.66 | -1.33 | -1.54 | -1.50 | -1.66 |
| 2021 | -0.17 | 0.48 | 0.32 | 0.11 | -0.12 | 0.48 | 0.32 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe -0.17

- Top 1% of name-days: -224% of the gross P&L (14% of the absolute contributions); top 10 names: -71%.
- Returns clipped at ±30%: gross Sharpe -0.31 (return a year -0.68% against -0.40%).
- Against the market: long side -0.13% a year (Sharpe -0.07), short side -0.27% (Sharpe -0.11; positive = its names lagged the market); long share 32%. Raw: long 7.73%, short -8.13%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 1% | -0.01% | -0.07 | 0.01 |
| mid | 76% | -0.30% | -0.26 | 0.33 |
| high | 23% | -0.09% | -0.06 | 0.67 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVDA@2004-01-02 | NVDA | 0.092% | -23.0% | 2517 |
| TSLA@2010-06-29 | TSLA | 0.076% | -18.9% | 2517 |
| TTD@2016-09-21 | TTD | -0.070% | 17.4% | 1069 |
| GME@2004-01-02 | GME | 0.066% | -16.4% | 2284 |
| ROKU@2017-09-28 | ROKU | -0.066% | 16.4% | 818 |
| MELI@2007-08-10 | MELI | 0.065% | -16.1% | 2517 |
| FTNT@2009-11-18 | FTNT | 0.062% | -15.4% | 2517 |
| SIVB@2004-01-02 | SIVB | -0.060% | 15.0% | 2517 |
| CTAS@2004-01-02 | CTAS | 0.060% | -14.9% | 2517 |
| PBYI@2012-10-19 | PBYI | 0.059% | -14.8% | 1950 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00295 | 295.4% | 0.8710% | -21.8% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00160 | 134.8% | 0.2156% | -5.4% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00252 | -84.5% | 0.2127% | -5.3% | yes |
| 2016-12-12 | OPHT@2013-09-25 | OPHT | -0.00237 | -86.4% | 0.2047% | -5.1% | yes |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00202 | 99.8% | 0.2013% | -5.0% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00180 | 98.0% | 0.1768% | -4.4% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00108 | 140.1% | 0.1516% | -3.8% |  |
| 2021-01-26 | GME@2004-01-02 | GME | 0.00163 | 92.7% | 0.1514% | -3.8% |  |
| 2021-03-31 | MVIS@2004-01-02 | MVIS | 0.00284 | 50.7% | 0.1438% | -3.6% |  |
| 2021-06-02 | BBBY@2004-01-02 | BBBY | 0.00230 | 62.1% | 0.1427% | -3.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.25

- Top 1% of name-days: -120% of the gross P&L (12% of the absolute contributions); top 10 names: -24%.
- Returns clipped at ±30%: gross Sharpe -0.35 (return a year -0.83% against -0.61%).
- Against the market: long side -0.33% a year (Sharpe -0.19), short side -0.27% (Sharpe -0.11; positive = its names lagged the market); long share 56%. Raw: long 7.53%, short -8.13%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -0% | 0.00% | n/a | 0.00 |
| mid | 52% | -0.32% | -0.27 | 0.33 |
| high | 48% | -0.29% | -0.18 | 0.67 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVDA@2004-01-02 | NVDA | 0.087% | -14.3% | 2517 |
| TSLA@2010-06-29 | TSLA | 0.071% | -11.7% | 2517 |
| TTD@2016-09-21 | TTD | -0.064% | 10.6% | 1069 |
| ROKU@2017-09-28 | ROKU | -0.061% | 10.0% | 818 |
| MELI@2007-08-10 | MELI | 0.059% | -9.8% | 2481 |
| MXB@2007-11-15 | MSCI | 0.059% | -9.7% | 2148 |
| SIVB@2004-01-02 | SIVB | -0.058% | 9.5% | 2311 |
| FTNT@2009-11-18 | FTNT | 0.057% | -9.4% | 2517 |
| NVAX@2004-01-02 | NVAX | -0.056% | 9.3% | 906 |
| CTAS@2004-01-02 | CTAS | 0.054% | -8.9% | 2481 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00277 | 295.4% | 0.8188% | -13.5% |  |
| 2016-12-12 | OPHT@2013-09-25 | OPHT | -0.00295 | -86.4% | 0.2547% | -4.2% | yes |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00267 | -84.5% | 0.2255% | -3.7% | yes |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00196 | 99.8% | 0.1958% | -3.2% |  |
| 2020-08-19 | MNTA@2004-06-22 | MNTA | -0.00274 | 69.2% | -0.1894% | 3.1% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00178 | 98.0% | 0.1747% | -2.9% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00116 | 140.1% | 0.1620% | -2.7% |  |
| 2016-05-31 | CLF@2004-01-02 | CLF | -0.00388 | 39.4% | -0.1528% | 2.5% |  |
| 2016-04-07 | RLYP@2013-11-15 | RLYP | -0.00221 | 67.6% | -0.1497% | 2.5% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00136 | 108.0% | 0.1472% | -2.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| nan | -0.40 | -0.43 |

## Trials

Trials in this window, every evaluation counted: **64,976**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
