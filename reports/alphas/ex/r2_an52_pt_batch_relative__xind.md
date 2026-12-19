# r2_an52_pt_batch_relative__xind

Batches across all industries: one broker's target changes in one session, at least 6 companies, x relative to the broker-session mean and sd.

Family AN, catalogue idea AN52; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.56** |
| Sharpe, gross, unsmoothed | 0.52 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.51 / 0.51 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.60 / 0.54 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 64% / 33% / 27% |
| rank IC (1 session ahead), mean | 0.0022 |
| IC information ratio, annualised | 1.23 |
| IC t-stat (Newey-West, 10 lags) | 3.19 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0088 / 3.43 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.65 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.52 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.37 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.35 |
| Sharpe, net, traded one session later | 0.33 |
| Sharpe, net of the cost model ($100M) | 0.25 |
| annual return, net of 5 bps | 1.33% |
| daily turnover | 2.8% |
| cost-model cost a year | 0.79% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.36% / -0.49% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 64% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.56 | 0.40 |
| best-gross half-life | 5 | 60 |
| Sharpe, gross, unsmoothed | 0.52 | 0.29 |
| residual Sharpe after momentum and reversal | 0.51 | 0.44 |
| Sharpe, gross, returns clipped at ±30% | 0.60 | 0.45 |
| rank IC x 100 | 0.22 | 0.17 |
| IC t-stat | 3.19 | 2.07 |
| P&L t-stat, gross, unsmoothed | 1.65 | 0.90 |
| Sharpe, gross, best-net half-life | 0.52 | 0.40 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.37 | 0.29 |
| best-net half-life | 60 | 60 |
| style R² | 0.39 | 0.40 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.56 | **0.51** | 0.39 | -0.08 | 0.20 |
| unsmoothed (h0) | 0.52 | 0.51 | 0.36 | -0.13 | 0.20 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.12 | 0.11 | 0.02 | -0.04 | -0.05 | 0.57 | 0.01 | 0.22 | 0.18 | -0.28 | -0.23 | -0.19 | -0.13 | 0.24 | 0.39 | 0.31 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.16 | 0.52 | 0.61% | 1.23% | 9.8% |
| 2 | 0.27 | 0.53 | 1.05% | 0.87% | 6.9% |
| 5 | 0.35 | 0.56 | 1.42% | 0.68% | 5.4% |
| 10 | 0.33 | 0.51 | 1.29% | 0.54% | 4.3% |
| 20 | 0.24 | 0.40 | 0.91% | 0.44% | 3.5% |
| 40 | 0.32 | 0.47 | 1.23% | 0.39% | 3.1% |
| 60 | 0.37 | 0.52 | 1.33% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.22 | 0.22 | 0.19 | 0.21 | 0.18 | 0.18 | 0.18 | 0.22 | 0.24 | 0.23 | 0.23 | 0.22 | 0.20 | 0.19 | 0.20 | 0.19 | 0.19 | 0.17 | 0.20 | 0.19 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.15 | 0.36 | -0.02 | 0.32 | -0.33 | 0.38 | 0.14 |
| 2013 | 0.13 | -0.14 | -0.52 | 0.25 | -0.49 | 0.90 | 0.62 |
| 2014 | 0.44 | 1.79 | 1.65 | 1.59 | 1.38 | 1.21 | 0.97 |
| 2015 | 0.17 | 0.28 | 0.24 | 0.24 | 0.18 | 1.09 | 0.95 |
| 2016 | 0.31 | 0.29 | 0.16 | 0.45 | 0.28 | 0.01 | -0.11 |
| 2017 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2018 | -0.03 | 0.87 | 0.63 | 0.60 | 0.20 | 0.68 | 0.51 |
| 2019 | 0.01 | -0.03 | -0.38 | 0.09 | -0.48 | -0.22 | -0.42 |
| 2020 | 0.36 | 0.69 | 0.47 | 0.64 | 0.29 | 0.30 | 0.17 |
| 2021 | 0.48 | 0.17 | -0.19 | 0.10 | -0.50 | 1.62 | 1.45 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.56

- Top 1% of name-days: 64% of the gross P&L (33% of the absolute contributions); top 10 names: 27%.
- Returns clipped at ±30%: gross Sharpe 0.60 (return a year 2.36% against 2.27%).
- Against the market: long side 3.24% a year (Sharpe 0.82), short side -0.99% (Sharpe -0.25; positive = its names lagged the market); long share 144%. Raw: long 9.63%, short -7.36%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 16% | 0.36% | 0.18 | 0.06 |
| mid | 22% | 0.49% | 0.24 | 0.15 |
| high | 63% | 1.42% | 0.44 | 0.46 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SYRG@2011-07-27 | SYRG | 0.477% | 21.0% | 82 |
| SYNA@2004-01-02 | SYNA | 0.435% | 19.2% | 1004 |
| NOG@2008-03-26 | NOG | -0.306% | -13.5% | 513 |
| LEAP@2005-06-29 |  | -0.278% | -12.3% | 564 |
| BRCM@2004-01-02 | BRCM | -0.258% | -11.4% | 521 |
| TSO@2004-01-02 |  | 0.210% | 9.2% | 645 |
| LUV@2004-01-02 | LUV | -0.194% | -8.6% | 1285 |
| SLXP@2004-01-02 | SLXP | 0.175% | 7.7% | 645 |
| AWAY@2011-06-29 | AWAY | 0.174% | 7.7% | 458 |
| CRZO@2004-01-02 |  | 0.170% | 7.5% | 484 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-06-11 | SYNA@2004-01-02 | SYNA | 0.12849 | 29.0% | 3.7203% | 16.4% |  |
| 2014-10-28 | SYRG@2011-07-27 | SYRG | 0.22808 | 14.8% | 3.3667% | 14.9% |  |
| 2014-10-27 | SYRG@2011-07-27 | SYRG | 0.22823 | -11.6% | -2.6431% | -11.7% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.01724 | 112.4% | -1.9384% | -8.6% |  |
| 2014-11-28 | SYRG@2011-07-27 | SYRG | 0.09150 | -18.5% | -1.6948% | -7.5% |  |
| 2014-12-09 | SYRG@2011-07-27 | SYRG | 0.09693 | 14.7% | 1.4251% | 6.3% |  |
| 2014-05-28 | SYNA@2004-01-02 | SYNA | 0.11661 | 12.1% | 1.4097% | 6.2% |  |
| 2014-10-31 | SYRG@2011-07-27 | SYRG | 0.19161 | 7.2% | 1.3819% | 6.1% |  |
| 2014-10-23 | SYRG@2011-07-27 | SYRG | 0.22766 | 5.8% | 1.3275% | 5.9% |  |
| 2014-06-13 | AWAY@2011-06-29 | AWAY | -0.17367 | 7.3% | -1.2714% | -5.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.52

- Top 1% of name-days: 39% of the gross P&L (24% of the absolute contributions); top 10 names: 31%.
- Returns clipped at ±30%: gross Sharpe 0.54 (return a year 2.06% against 2.00%).
- Against the market: long side 2.45% a year (Sharpe 0.64), short side -0.46% (Sharpe -0.12; positive = its names lagged the market); long share 123%. Raw: long 8.82%, short -6.82%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 20% | 0.39% | 0.20 | 0.06 |
| mid | 23% | 0.46% | 0.21 | 0.14 |
| high | 57% | 1.14% | 0.37 | 0.44 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SYRG@2011-07-27 | SYRG | 0.494% | 24.8% | 72 |
| NOG@2008-03-26 | NOG | -0.253% | -12.7% | 211 |
| AWAY@2011-06-29 | AWAY | 0.219% | 11.0% | 193 |
| LEAP@2005-06-29 | LEAP | -0.186% | -9.3% | 231 |
| SLXP@2004-01-02 | SLXP | 0.184% | 9.2% | 240 |
| NOI@2004-01-02 | NOV | -0.175% | -8.8% | 607 |
| ZS@2018-03-16 | ZS | 0.173% | 8.7% | 335 |
| TWTR@2013-11-07 | TWTR | 0.166% | 8.3% | 599 |
| RNG@2013-09-27 | RNG | 0.163% | 8.1% | 502 |
| REXX@2007-07-25 | REXX | -0.160% | -8.0% | 39 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-10-28 | SYRG@2011-07-27 | SYRG | 0.22794 | 14.8% | 3.3647% | 16.9% |  |
| 2014-10-27 | SYRG@2011-07-27 | SYRG | 0.22886 | -11.6% | -2.6504% | -13.3% |  |
| 2014-11-28 | SYRG@2011-07-27 | SYRG | 0.08889 | -18.5% | -1.6465% | -8.3% |  |
| 2014-12-09 | SYRG@2011-07-27 | SYRG | 0.10413 | 14.7% | 1.5309% | 7.7% |  |
| 2014-05-28 | SYNA@2004-01-02 | SYNA | 0.12189 | 12.1% | 1.4735% | 7.4% |  |
| 2014-12-19 | PVA@2004-01-02 | PVA | -0.07148 | 19.2% | -1.3690% | -6.9% |  |
| 2014-10-23 | SYRG@2011-07-27 | SYRG | 0.22766 | 5.8% | 1.3275% | 6.7% |  |
| 2014-12-16 | SYRG@2011-07-27 | SYRG | 0.10444 | 11.8% | 1.2328% | 6.2% |  |
| 2015-02-03 | RRC@2004-01-02 | RRC | 0.14933 | 7.5% | 1.1182% | 5.6% |  |
| 2014-12-17 | PVA@2004-01-02 | PVA | -0.07234 | 15.1% | -1.0896% | -5.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.28 | 0.32 | 0.24 |

## Trials

Trials in this window, every evaluation counted: **92,941**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
