# r2_ow67_13d_first_fast__h21

First 13D of a stake (non-index holder, pct >= 5, no pure deal 13D), v = 1 + clip((pct - 5) / 5, 0, 2) held H sessions from the entry row; H = 21.

Family OW, catalogue idea OW67; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **-0.05** |
| Sharpe, gross, unsmoothed | -0.17 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.04 / -0.04 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.01 / -0.10 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -1313% / 50% / -148% |
| rank IC (1 session ahead), mean | 0.0063 |
| IC information ratio, annualised | 0.93 |
| IC t-stat (Newey-West, 10 lags) | 2.83 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 100% |
| event IC (scored names only), mean / t-stat | 0.0228 / 1.08 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.58 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | -0.05 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.30 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.30 |
| Sharpe, net, traded one session later | -0.28 |
| Sharpe, net of the cost model ($100M) | -1.09 |
| annual return, net of 5 bps | -1.66% |
| daily turnover | 9.0% |
| cost-model cost a year | 5.52% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.51% / -0.72% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.05 | -0.05 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | -0.17 | -0.23 |
| residual Sharpe after momentum and reversal | 0.04 | -0.08 |
| Sharpe, gross, returns clipped at ±30% | 0.01 | -0.03 |
| rank IC x 100 | 0.63 | -0.12 |
| IC t-stat | 2.83 | -0.77 |
| P&L t-stat, gross, unsmoothed | -0.58 | -0.75 |
| Sharpe, gross, best-net half-life | -0.05 | -0.05 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.30 | -0.24 |
| best-net half-life | 5 | 5 |
| style R² | 0.04 | 0.06 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | -0.05 | **0.04** | -0.19 | -0.06 | 0.02 |
| unsmoothed (h0) | -0.17 | -0.04 | -0.21 | -0.17 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.06 | -0.08 | 0.04 | -0.00 | -0.03 | -0.15 | 0.00 | -0.06 | 0.05 | 0.07 | 0.06 | 0.03 | 0.07 | -0.06 | 0.04 | -0.28 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.54 | -0.17 | -3.57% | 2.19% | 17.4% |
| 2 | -0.33 | -0.06 | -2.08% | 1.45% | 11.5% |
| 5 | -0.30 | -0.05 | -1.66% | 1.13% | 9.0% |
| 10 | -0.36 | -0.12 | -1.75% | 0.90% | 7.1% |
| 20 | -0.49 | -0.27 | -2.08% | 0.69% | 5.4% |
| 40 | -0.62 | -0.42 | -2.40% | 0.54% | 4.3% |
| 60 | -0.69 | -0.49 | -2.54% | 0.48% | 3.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.63 | 0.57 | 0.51 | 0.52 | 0.46 | 0.39 | 0.30 | 0.38 | 0.40 | 0.46 | 0.42 | 0.45 | 0.45 | 0.39 | 0.44 | 0.42 | 0.42 | 0.48 | 0.45 | 0.46 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.12 | -0.07 | -0.41 | -0.93 | -1.40 | -0.07 | -0.41 |
| 2013 | 1.26 | -0.46 | -0.77 | -0.69 | -1.14 | -0.46 | -0.77 |
| 2014 | 0.83 | 0.57 | 0.28 | 1.14 | 0.70 | 0.57 | 0.28 |
| 2015 | 0.75 | 0.63 | 0.35 | 0.44 | 0.04 | 0.63 | 0.35 |
| 2016 | -0.08 | 1.57 | 1.33 | 1.71 | 1.41 | 1.57 | 1.33 |
| 2017 | 0.16 | -0.93 | -1.20 | -1.20 | -1.62 | -0.93 | -1.20 |
| 2018 | -0.42 | 1.01 | 0.70 | 0.80 | 0.35 | 1.01 | 0.70 |
| 2019 | 0.44 | -0.08 | -0.32 | -1.15 | -1.51 | -0.08 | -0.32 |
| 2020 | 1.15 | -0.89 | -1.07 | -0.33 | -0.58 | -0.89 | -1.07 |
| 2021 | 2.08 | -1.17 | -1.41 | -1.69 | -2.05 | -1.17 | -1.41 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe -0.05

- Top 1% of name-days: -1313% of the gross P&L (50% of the absolute contributions); top 10 names: -148%.
- Returns clipped at ±30%: gross Sharpe 0.01 (return a year 0.03% against -0.27%).
- Against the market: long side 0.51% a year (Sharpe 0.09), short side -0.72% (Sharpe -0.30; positive = its names lagged the market); long share -250%. Raw: long 8.31%, short -8.58%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -25% | 0.07% | 0.02 | 0.33 |
| mid | 100% | -0.28% | -0.06 | 0.36 |
| high | 25% | -0.07% | -0.02 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FLGT@2016-09-29 | FLGT | 0.627% | -228.2% | 442 |
| CWEI@2004-01-02 |  | 0.426% | -155.1% | 1340 |
| PDX@2004-01-02 | MD | -0.346% | 126.0% | 2517 |
| RDC@2004-01-02 |  | -0.313% | 113.8% | 1843 |
| AXON@2015-06-11 | AXON | -0.310% | 112.8% | 191 |
| FD@2004-01-02 | M | 0.299% | -108.8% | 2496 |
| WGO@2004-01-02 | WGO | 0.294% | -107.2% | 2014 |
| NCS@2004-01-02 | CNR | -0.263% | 95.7% | 690 |
| PLUG@2004-01-02 | PLUG | -0.262% | 95.2% | 442 |
| BLI@2004-01-02 | BIG | 0.254% | -92.3% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-26 | AXON@2015-06-11 | AXON | 0.03217 | -73.9% | -2.3776% | 86.6% |  |
| 2016-05-12 | BLOX@2012-04-20 | BLOX | 0.09454 | 24.4% | 2.3033% | -83.9% |  |
| 2018-11-07 | SEND@2017-11-15 | SEND | 0.06348 | 35.5% | 2.2561% | -82.2% |  |
| 2020-03-24 | BLI@2004-01-02 | BIG | 0.06122 | 32.7% | 2.0037% | -73.0% |  |
| 2018-11-07 | INFN@2007-06-07 | INFN | 0.05873 | -33.4% | -1.9609% | 71.4% |  |
| 2014-04-21 | CBEY@2005-11-02 | CBEY | 0.04658 | 38.6% | 1.7960% | -65.4% |  |
| 2020-03-17 | OLN@2004-01-02 | OLN | 0.06709 | 26.7% | 1.7887% | -65.2% |  |
| 2021-06-14 | DNJR@2018-03-20 | BTBT | 0.10113 | 14.9% | 1.5026% | -54.7% |  |
| 2020-03-18 | PDX@2004-01-02 | MD | 0.06371 | -22.2% | -1.4137% | 51.5% |  |
| 2017-05-08 | STRP@2013-08-01 | STRP | 0.04234 | 33.0% | 1.3962% | -50.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.17

- Top 1% of name-days: -171% of the gross P&L (52% of the absolute contributions); top 10 names: -52%.
- Returns clipped at ±30%: gross Sharpe -0.10 (return a year -0.68% against -1.13%).
- Against the market: long side -0.92% a year (Sharpe -0.13), short side -0.14% (Sharpe -0.05; positive = its names lagged the market); long share 87%. Raw: long 6.87%, short -8.00%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -9% | 0.10% | 0.02 | 0.33 |
| mid | 100% | -1.13% | -0.21 | 0.36 |
| high | 9% | -0.10% | -0.03 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CWEI@2004-01-02 |  | 0.658% | -58.3% | 1340 |
| PDX@2004-01-02 | MD | -0.630% | 55.7% | 2517 |
| NCS@2004-01-02 | CNR | -0.447% | 39.5% | 690 |
| TERP@2014-07-18 |  | 0.405% | -35.8% | 1281 |
| OLN@2004-01-02 | OLN | -0.393% | 34.8% | 2517 |
| FLGT@2016-09-29 | FLGT | 0.357% | -31.6% | 442 |
| RDC@2004-01-02 |  | -0.347% | 30.7% | 1843 |
| FD@2004-01-02 | M | 0.344% | -30.4% | 2496 |
| BLOX@2012-04-20 |  | 0.330% | -29.2% | 905 |
| CRSP@2016-10-19 | CRSP | 0.316% | -28.0% | 967 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-05-12 | BLOX@2012-04-20 | BLOX | 0.20138 | 24.4% | 4.9064% | -43.5% |  |
| 2017-09-26 | AXON@2015-06-11 | AXON | 0.04468 | -73.9% | -3.3015% | 29.3% |  |
| 2020-03-19 | WPXw@2011-12-12 | WPX | 0.08217 | 37.4% | 3.0764% | -27.3% |  |
| 2013-10-31 | ARIA@2004-01-02 | ARIA | 0.06108 | -44.4% | -2.7147% | 24.1% |  |
| 2020-03-18 | WPXw@2011-12-12 | WPX | 0.08677 | -27.5% | -2.3856% | 21.1% |  |
| 2014-04-21 | CBEY@2005-11-02 | CBEY | 0.05939 | 38.6% | 2.2899% | -20.3% |  |
| 2020-03-24 | BLI@2004-01-02 | BIG | 0.06884 | 32.7% | 2.2533% | -20.0% |  |
| 2020-03-16 | BLI@2004-01-02 | BIG | 0.08569 | -24.6% | -2.1073% | 18.7% |  |
| 2020-03-17 | OLN@2004-01-02 | OLN | 0.07464 | 26.7% | 1.9899% | -17.6% |  |
| 2018-11-07 | SEND@2017-11-15 | SEND | 0.05556 | 35.5% | 1.9748% | -17.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.61 | 0.42 | 0.65 |

## Trials

Trials in this window, every evaluation counted: **52,796**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
