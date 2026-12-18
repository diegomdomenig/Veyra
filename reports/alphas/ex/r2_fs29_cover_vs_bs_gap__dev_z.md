# r2_fs29_cover_vs_bs_gap__dev_z

-(X - mean of the previous 8 X) / their std (floored at 0.2%, clipped +-5), held 42 sessions.

Family FU-S, catalogue idea FS29; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.18** |
| Sharpe, gross, unsmoothed | 0.12 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.01 / -0.01 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.30 / 0.27 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -265% / 15% / 101% |
| rank IC (1 session ahead), mean | 0.0007 |
| IC information ratio, annualised | 0.42 |
| IC t-stat (Newey-West, 10 lags) | 1.38 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 1% |
| event IC (scored names only), mean / t-stat | 0.0019 / 2.05 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.39 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.11 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.38 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.43 |
| Sharpe, net, traded one session later | -0.41 |
| Sharpe, net of the cost model ($100M) | -0.96 |
| annual return, net of 5 bps | -0.65% |
| daily turnover | 4.7% |
| cost-model cost a year | 1.58% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.00% / -0.83% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.86.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.18 | 0.44 |
| best-gross half-life | 5 | 2 |
| Sharpe, gross, unsmoothed | 0.12 | 0.41 |
| residual Sharpe after momentum and reversal | 0.01 | 0.36 |
| Sharpe, gross, returns clipped at ±30% | 0.30 | 0.51 |
| rank IC x 100 | 0.07 | 0.06 |
| IC t-stat | 1.38 | 1.05 |
| P&L t-stat, gross, unsmoothed | 0.39 | 1.37 |
| Sharpe, gross, best-net half-life | 0.11 | 0.36 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.38 | -0.20 |
| best-net half-life | 10 | 5 |
| style R² | 0.17 | 0.18 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.18 | **0.01** | 0.09 | 0.05 | 0.06 |
| unsmoothed (h0) | 0.12 | -0.01 | 0.09 | 0.05 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.09 | -0.05 | 0.13 | 0.04 | -0.02 | 0.08 | 0.18 | -0.11 | 0.28 | -0.05 | -0.20 | -0.17 | -0.20 | -0.17 | 0.27 | 0.17 | -0.47 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.86 | 0.12 | -1.93% | 1.96% | 15.5% |
| 2 | -0.57 | 0.16 | -1.17% | 1.24% | 9.9% |
| 5 | -0.43 | 0.18 | -0.77% | 0.84% | 6.7% |
| 10 | -0.38 | 0.11 | -0.65% | 0.59% | 4.7% |
| 20 | -0.41 | -0.01 | -0.72% | 0.46% | 3.6% |
| 40 | -0.49 | -0.14 | -0.88% | 0.39% | 3.1% |
| 60 | -0.57 | -0.24 | -1.05% | 0.36% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.07 | 0.07 | 0.07 | 0.07 | 0.04 | 0.06 | 0.07 | 0.06 | 0.07 | 0.07 | 0.03 | 0.01 | 0.02 | 0.03 | 0.04 | 0.04 | 0.02 | 0.01 | 0.04 | 0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.07 | -1.37 | -2.00 | -0.41 | -1.42 | -1.32 | -1.84 |
| 2013 | -0.03 | 0.29 | -0.47 | -0.29 | -1.47 | 0.27 | -0.32 |
| 2014 | 0.16 | 1.23 | 0.46 | 0.31 | -0.91 | 0.98 | 0.35 |
| 2015 | -0.05 | -0.55 | -1.31 | 0.14 | -1.07 | -0.27 | -0.86 |
| 2016 | -0.08 | -0.90 | -1.53 | -1.11 | -2.13 | -0.84 | -1.37 |
| 2017 | 0.10 | 0.34 | -0.46 | -0.29 | -1.61 | 0.49 | -0.13 |
| 2018 | 0.43 | 0.60 | -0.13 | 0.99 | -0.13 | 0.78 | 0.18 |
| 2019 | -0.05 | 0.49 | -0.27 | 1.38 | 0.00 | -0.21 | -0.80 |
| 2020 | 0.33 | 1.11 | 0.70 | 0.43 | -0.30 | 1.11 | 0.79 |
| 2021 | 0.02 | 0.20 | -0.23 | 0.21 | -0.43 | -0.28 | -0.66 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.18

- Top 1% of name-days: -265% of the gross P&L (15% of the absolute contributions); top 10 names: 101%.
- Returns clipped at ±30%: gross Sharpe 0.30 (return a year 0.50% against 0.32%).
- Against the market: long side 1.13% a year (Sharpe 0.73), short side -0.82% (Sharpe -0.54; positive = its names lagged the market); long share 363%. Raw: long 8.99%, short -8.67%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 50% | 0.16% | 0.16 | 0.33 |
| mid | -15% | -0.05% | -0.04 | 0.35 |
| high | 64% | 0.21% | 0.20 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| LE@2014-04-07 | LE | 0.138% | 43.3% | 1653 |
| GME@2004-01-02 | GME | -0.104% | -32.4% | 2285 |
| BKE@2004-01-02 | BKE | 0.101% | 31.5% | 2517 |
| LTD@2004-01-02 |  | 0.081% | 25.4% | 2433 |
| PMTC@2004-01-02 | PTC | -0.080% | -25.1% | 2517 |
| HPQ@2004-01-02 | HPQ | 0.068% | 21.3% | 2517 |
| CIEN@2004-01-02 | CIEN | -0.066% | -20.6% | 2517 |
| MNK@2013-07-01 | MNK | 0.065% | 20.3% | 1275 |
| RH@2012-11-02 | RH | 0.061% | 19.1% | 1953 |
| BOFI@2005-03-15 | AX | 0.060% | 18.7% | 2096 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.00564 | 134.8% | -0.7606% | -23.8% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00517 | 92.7% | -0.4792% | -15.0% |  |
| 2012-01-26 | PMTC@2004-01-02 | PMTC | -0.02411 | 18.9% | -0.4550% | -14.3% |  |
| 2021-02-02 | GME@2004-01-02 | GME | -0.00752 | -60.0% | 0.4513% | 14.1% |  |
| 2021-01-29 | GME@2004-01-02 | GME | -0.00654 | 67.9% | -0.4441% | -13.9% |  |
| 2021-02-04 | GME@2004-01-02 | GME | -0.00833 | -42.1% | 0.3508% | 11.0% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00294 | 108.0% | -0.3176% | -10.0% |  |
| 2016-02-16 | ADT@2012-10-01 | ADT | -0.00619 | 47.5% | -0.2940% | -9.2% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00313 | -92.8% | 0.2899% | 9.1% | yes |
| 2019-10-10 | RARX@2016-10-26 | RARX | -0.00284 | 101.1% | -0.2870% | -9.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.12

- Top 1% of name-days: -217% of the gross P&L (16% of the absolute contributions); top 10 names: -31%.
- Returns clipped at ±30%: gross Sharpe 0.27 (return a year 0.57% against 0.27%).
- Against the market: long side 1.33% a year (Sharpe 0.70), short side -1.07% (Sharpe -0.51; positive = its names lagged the market); long share 502%. Raw: long 9.19%, short -8.92%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 255% | 0.69% | 0.58 | 0.32 |
| mid | -120% | -0.32% | -0.24 | 0.35 |
| high | -35% | -0.09% | -0.06 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.349% | -128.8% | 1491 |
| PMTC@2004-01-02 | PTC | -0.185% | -68.2% | 1682 |
| LE@2014-04-07 | LE | 0.184% | 67.8% | 1019 |
| GPS@2004-01-02 | GPS | -0.120% | -44.1% | 1689 |
| ARUN@2007-03-27 | ARUN | 0.117% | 43.2% | 570 |
| BKE@2004-01-02 | BKE | 0.098% | 36.1% | 1680 |
| LTD@2004-01-02 |  | 0.089% | 33.0% | 1620 |
| JBL@2004-01-02 | JBL | 0.088% | 32.5% | 1596 |
| CIEN@2004-01-02 | CIEN | -0.086% | -31.8% | 1684 |
| QSII@2004-01-02 | NXGN | 0.080% | 29.5% | 1681 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.01416 | 134.8% | -1.9090% | -70.5% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.01242 | 92.7% | -1.1517% | -42.6% |  |
| 2012-01-26 | PMTC@2004-01-02 | PMTC | -0.05720 | 18.9% | -1.0793% | -39.9% |  |
| 2021-01-29 | GME@2004-01-02 | GME | -0.01355 | 67.9% | -0.9199% | -34.0% |  |
| 2021-02-02 | GME@2004-01-02 | GME | -0.01235 | -60.0% | 0.7407% | 27.4% |  |
| 2021-01-28 | GME@2004-01-02 | GME | -0.01423 | -44.3% | 0.6300% | 23.3% |  |
| 2021-01-22 | GME@2004-01-02 | GME | -0.01183 | 51.1% | -0.6044% | -22.3% |  |
| 2021-01-13 | GME@2004-01-02 | GME | -0.01004 | 57.4% | -0.5759% | -21.3% |  |
| 2013-01-31 | LQDT@2006-02-23 | LQDT | -0.02336 | -22.4% | 0.5234% | 19.3% |  |
| 2021-02-04 | GME@2004-01-02 | GME | -0.01139 | -42.1% | 0.4797% | 17.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.10 | 0.05 | 0.13 |

## Trials

Trials in this window, every evaluation counted: **11,104**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
