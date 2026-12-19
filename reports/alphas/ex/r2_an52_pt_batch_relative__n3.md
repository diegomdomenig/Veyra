# r2_an52_pt_batch_relative__n3

As main with batches of at least 3 companies.

Family AN, catalogue idea AN52; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.81** |
| Sharpe, gross, unsmoothed | 0.56 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.75 / 0.54 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.88 / 0.58 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 30% / 27% / 42% |
| rank IC (1 session ahead), mean | 0.0010 |
| IC information ratio, annualised | 0.65 |
| IC t-stat (Newey-West, 10 lags) | 1.65 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0078 / 2.94 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.62 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.81 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.62 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.62 |
| Sharpe, net, traded one session later | 0.60 |
| Sharpe, net of the cost model ($100M) | 0.40 |
| annual return, net of 5 bps | 1.87% |
| daily turnover | 3.0% |
| cost-model cost a year | 1.03% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 3.04% / -0.58% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 66% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.81 | 0.68 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.56 | 0.28 |
| residual Sharpe after momentum and reversal | 0.75 | 0.74 |
| Sharpe, gross, returns clipped at ±30% | 0.88 | 0.75 |
| rank IC x 100 | 0.10 | 0.07 |
| IC t-stat | 1.65 | 0.97 |
| P&L t-stat, gross, unsmoothed | 1.62 | 0.84 |
| Sharpe, gross, best-net half-life | 0.81 | 0.68 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.62 | 0.54 |
| best-net half-life | 60 | 60 |
| style R² | 0.27 | 0.29 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.81 | **0.75** | 0.34 | -0.03 | 0.25 |
| unsmoothed (h0) | 0.56 | 0.54 | 0.25 | -0.09 | 0.11 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.10 | 0.10 | 0.04 | -0.05 | -0.06 | 0.47 | 0.02 | 0.20 | 0.12 | -0.24 | -0.18 | -0.18 | -0.12 | 0.19 | 0.27 | 0.65 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.18 | 0.56 | 0.63% | 1.13% | 8.9% |
| 2 | 0.24 | 0.52 | 0.87% | 0.84% | 6.7% |
| 5 | 0.24 | 0.47 | 0.88% | 0.68% | 5.4% |
| 10 | 0.25 | 0.46 | 0.89% | 0.56% | 4.5% |
| 20 | 0.36 | 0.54 | 1.23% | 0.47% | 3.7% |
| 40 | 0.47 | 0.65 | 1.63% | 0.42% | 3.3% |
| 60 | 0.62 | 0.81 | 1.87% | 0.38% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.10 | 0.11 | 0.11 | 0.11 | 0.09 | 0.11 | 0.10 | 0.13 | 0.10 | 0.07 | 0.05 | 0.07 | 0.10 | 0.10 | 0.08 | 0.07 | 0.11 | 0.08 | 0.06 | 0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.05 | 0.13 | -0.15 | 0.14 | -0.42 | 0.13 | -0.15 |
| 2013 | -0.09 | 0.34 | 0.04 | -0.59 | -1.19 | 0.34 | 0.04 |
| 2014 | 0.33 | 1.71 | 1.49 | 1.28 | 1.07 | 1.71 | 1.49 |
| 2015 | 0.09 | 1.33 | 1.20 | 0.46 | 0.39 | 1.33 | 1.20 |
| 2016 | -0.09 | 0.22 | 0.05 | 0.18 | -0.14 | 0.22 | 0.05 |
| 2017 | 0.03 | 2.76 | 2.61 | -0.68 | -0.91 | 2.76 | 2.61 |
| 2018 | -0.15 | 0.45 | 0.25 | 1.16 | 0.71 | 0.45 | 0.25 |
| 2019 | 0.03 | 0.25 | 0.04 | 0.94 | 0.46 | 0.25 | 0.04 |
| 2020 | 0.28 | 0.34 | 0.15 | 0.87 | 0.40 | 0.34 | 0.15 |
| 2021 | 0.31 | 1.12 | 0.90 | 0.19 | -0.35 | 1.12 | 0.90 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.81

- Top 1% of name-days: 30% of the gross P&L (27% of the absolute contributions); top 10 names: 42%.
- Returns clipped at ±30%: gross Sharpe 0.88 (return a year 2.63% against 2.47%).
- Against the market: long side 3.04% a year (Sharpe 0.85), short side -0.58% (Sharpe -0.17; positive = its names lagged the market); long share 123%. Raw: long 10.43%, short -7.96%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -1% | -0.03% | -0.02 | 0.08 |
| mid | 53% | 1.30% | 0.68 | 0.22 |
| high | 49% | 1.21% | 0.50 | 0.56 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| KBH@2004-01-02 | KBH | 0.712% | 28.8% | 1336 |
| TSO@2004-01-02 |  | 0.423% | 17.1% | 987 |
| PHM@2004-01-02 | PHM | 0.415% | 16.8% | 1366 |
| RES@2004-01-02 | RES | -0.339% | -13.7% | 926 |
| MTH@2004-01-02 | MTH | -0.258% | -10.5% | 1511 |
| HOC@2004-01-02 | HFC | -0.225% | -9.1% | 1794 |
| LEN@2004-01-02 | LEN | -0.224% | -9.1% | 1443 |
| CDIS@2004-01-02 | HLX | 0.201% | 8.1% | 148 |
| NOW@2012-06-29 | NOW | 0.174% | 7.0% | 1107 |
| HTI@2004-11-01 | HALO | 0.168% | 6.8% | 1349 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-11-28 | SYRG@2011-07-27 | SYRG | 0.07297 | -18.5% | -1.3515% | -5.5% |  |
| 2018-04-30 | TSO@2004-01-02 | ANDV | 0.09352 | 13.0% | 1.2181% | 4.9% |  |
| 2014-12-09 | SYRG@2011-07-27 | SYRG | 0.07886 | 14.7% | 1.1595% | 4.7% |  |
| 2018-07-27 | TWTR@2013-11-07 | TWTR | 0.05507 | -20.5% | -1.1312% | -4.6% |  |
| 2014-10-28 | SYRG@2011-07-27 | SYRG | 0.07158 | 14.8% | 1.0565% | 4.3% |  |
| 2016-11-30 | RES@2004-01-02 | RES | -0.07690 | 13.1% | -1.0095% | -4.1% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00893 | 112.4% | -1.0038% | -4.1% |  |
| 2016-04-12 | ESV@2004-01-02 | ESV | -0.07093 | 13.8% | -0.9759% | -4.0% |  |
| 2014-12-16 | SYRG@2011-07-27 | SYRG | 0.08191 | 11.8% | 0.9669% | 3.9% |  |
| 2016-11-30 | ESV@2004-01-02 | ESV | -0.03872 | 25.0% | -0.9667% | -3.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.56

- Top 1% of name-days: 73% of the gross P&L (21% of the absolute contributions); top 10 names: 32%.
- Returns clipped at ±30%: gross Sharpe 0.58 (return a year 1.97% against 1.92%).
- Against the market: long side 2.19% a year (Sharpe 0.54), short side -0.27% (Sharpe -0.06; positive = its names lagged the market); long share 114%. Raw: long 8.34%, short -6.42%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 3% | 0.06% | 0.03 | 0.05 |
| mid | 16% | 0.30% | 0.13 | 0.15 |
| high | 81% | 1.56% | 0.55 | 0.45 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TWTR@2013-11-07 | TWTR | 0.369% | 19.2% | 567 |
| REGN@2004-01-02 | REGN | 0.343% | 17.8% | 690 |
| LEAP@2005-06-29 | LEAP | -0.262% | -13.7% | 134 |
| NOG@2008-03-26 | NOG | -0.262% | -13.6% | 157 |
| CECO@2004-01-02 | CECO | -0.261% | -13.6% | 42 |
| SYRG@2011-07-27 | SYRG | 0.252% | 13.1% | 72 |
| SPN@2004-01-02 | SPN | 0.234% | 12.2% | 146 |
| JCP@2004-01-02 | JCP | -0.221% | -11.5% | 93 |
| TKMR@2010-11-15 | TKMR | 0.212% | 11.0% | 42 |
| TSO@2004-01-02 | ANDV | 0.207% | 10.8% | 250 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-11-28 | SYRG@2011-07-27 | SYRG | 0.14510 | -18.5% | -2.6875% | -14.0% |  |
| 2014-10-28 | SYRG@2011-07-27 | SYRG | 0.12397 | 14.8% | 1.8300% | 9.5% |  |
| 2014-12-09 | SYRG@2011-07-27 | SYRG | 0.11352 | 14.7% | 1.6690% | 8.7% |  |
| 2016-06-06 | SPN@2004-01-02 | SPN | 0.14565 | 10.1% | 1.4728% | 7.7% |  |
| 2014-10-27 | SYRG@2011-07-27 | SYRG | 0.12477 | -11.6% | -1.4449% | -7.5% |  |
| 2014-12-04 | SYRG@2011-07-27 | SYRG | 0.14969 | -9.5% | -1.4256% | -7.4% |  |
| 2014-02-27 | JCP@2004-01-02 | JCP | -0.05367 | 25.3% | -1.3597% | -7.1% |  |
| 2014-12-16 | SYRG@2011-07-27 | SYRG | 0.11458 | 11.8% | 1.3526% | 7.0% |  |
| 2014-12-19 | PVA@2004-01-02 | PVA | -0.06828 | 19.2% | -1.3077% | -6.8% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.01094 | 112.4% | -1.2297% | -6.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.07 | 0.09 | 0.15 |

## Trials

Trials in this window, every evaluation counted: **92,913**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
