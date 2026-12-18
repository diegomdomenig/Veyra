# r2_pa27_pci_pairs__bylr

PA27 with each stock's 5 pairs of largest LR against a pure random walk (R2_MR >= 0.5, half-life 2-20).

Family PX-A, catalogue idea PA27; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.01** |
| Sharpe, gross, unsmoothed | 1.01 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.21 / 1.21 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.98 / 0.98 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 82% / 11% / 12% |
| rank IC (1 session ahead), mean | -0.0014 |
| IC information ratio, annualised | -0.43 |
| IC t-stat (Newey-West, 10 lags) | -1.15 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0014 / -1.15 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.64 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.39 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.10 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.77 |
| Sharpe, net, traded one session later | 0.08 |
| Sharpe, net of the cost model ($100M) | -0.19 |
| annual return, net of 5 bps | 0.27% |
| daily turnover | 4.3% |
| cost-model cost a year | 1.32% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.37% / -0.32% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 57% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.01 | 0.97 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.01 | 0.97 |
| residual Sharpe after momentum and reversal | 1.21 | 1.11 |
| Sharpe, gross, returns clipped at ±30% | 0.98 | 0.93 |
| rank IC x 100 | -0.14 | -0.18 |
| IC t-stat | -1.15 | -1.33 |
| P&L t-stat, gross, unsmoothed | 2.64 | 2.67 |
| Sharpe, gross, best-net half-life | 0.39 | 0.50 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.10 | 0.27 |
| best-net half-life | 40 | 40 |
| style R² | 0.72 | 0.77 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.01 | **1.21** | -0.26 | 0.32 | 0.57 |
| unsmoothed (h0) | 1.01 | 1.21 | -0.26 | 0.32 | 0.57 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.10 | 0.19 | -0.15 | -0.03 | 0.03 | 0.06 | -0.79 | -0.01 | -0.33 | -0.25 | 0.32 | 0.34 | 0.23 | 0.26 | -0.27 | 0.72 | 0.54 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.77 | 1.01 | -1.70% | 3.69% | 29.3% |
| 2 | -0.08 | 0.82 | -0.19% | 1.75% | 13.9% |
| 5 | -0.02 | 0.64 | -0.05% | 1.23% | 9.8% |
| 10 | 0.02 | 0.54 | 0.05% | 0.96% | 7.6% |
| 20 | 0.07 | 0.45 | 0.18% | 0.71% | 5.6% |
| 40 | 0.10 | 0.39 | 0.27% | 0.54% | 4.3% |
| 60 | 0.08 | 0.34 | 0.23% | 0.47% | 3.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.14 | -0.14 | -0.17 | -0.21 | -0.20 | -0.18 | -0.17 | -0.18 | -0.23 | -0.22 | -0.20 | -0.24 | -0.24 | -0.27 | -0.28 | -0.26 | -0.28 | -0.26 | -0.30 | -0.30 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.29 | 2.39 | 0.29 | 2.39 | 0.29 | 1.03 | 0.75 |
| 2013 | -0.13 | 1.09 | -2.53 | 1.09 | -2.53 | 0.70 | 0.15 |
| 2014 | -0.19 | 0.31 | -2.95 | 0.31 | -2.95 | 0.92 | 0.41 |
| 2015 | -0.84 | -1.35 | -3.73 | -1.35 | -3.73 | -1.48 | -1.84 |
| 2016 | 0.11 | 1.37 | -0.94 | 1.37 | -0.94 | 1.25 | 0.89 |
| 2017 | 0.26 | 2.41 | -0.53 | 2.41 | -0.53 | 0.50 | 0.05 |
| 2018 | -0.92 | -1.68 | -4.42 | -1.68 | -4.42 | -1.07 | -1.52 |
| 2019 | -0.07 | 0.80 | -1.27 | 0.80 | -1.27 | 1.36 | 1.04 |
| 2020 | 0.28 | 2.36 | 1.44 | 2.36 | 1.44 | 0.62 | 0.46 |
| 2021 | -0.18 | 1.11 | -0.68 | 1.11 | -0.68 | 0.11 | -0.14 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.01

- Top 1% of name-days: 82% of the gross P&L (11% of the absolute contributions); top 10 names: 12%.
- Returns clipped at ±30%: gross Sharpe 0.98 (return a year 2.13% against 2.23%).
- Against the market: long side 1.49% a year (Sharpe 0.95), short side 0.75% (Sharpe 0.50; positive = its names lagged the market); long share 67%. Raw: long 9.37%, short -7.14%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 47% | 1.04% | 1.16 | 0.29 |
| mid | 22% | 0.49% | 0.49 | 0.33 |
| high | 32% | 0.70% | 0.62 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| INSM@2004-01-02 | INSM | 0.064% | 2.9% | 1260 |
| PVAC@2016-12-28 | PVAC | 0.047% | 2.1% | 366 |
| CNO@2004-01-02 | CNO | 0.042% | 1.9% | 2475 |
| SAH@2004-01-02 | SAH | 0.041% | 1.8% | 2310 |
| CENX@2004-01-02 | CENX | 0.038% | 1.7% | 1254 |
| CREE@2004-01-02 | WOLF | -0.037% | -1.7% | 1613 |
| WAL@2005-06-30 | WAL | -0.037% | -1.7% | 2492 |
| CLVS@2011-11-16 | CLVS | 0.036% | 1.6% | 911 |
| SM@2004-01-02 | SM | 0.036% | 1.6% | 2299 |
| TGI@2004-01-02 | TGI | 0.036% | 1.6% | 1345 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00135 | 295.4% | 0.3981% | 1.8% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00189 | 146.0% | 0.2754% | 1.2% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00223 | 119.6% | 0.2667% | 1.2% |  |
| 2017-08-30 | OTIC@2014-08-13 | OTIC | -0.00202 | -82.8% | 0.1673% | 0.7% | yes |
| 2020-04-06 | ERI@2014-09-22 | ERI | -0.00439 | 38.1% | -0.1672% | -0.7% |  |
| 2020-04-06 | SSP@2004-01-02 | SSP | 0.00449 | 35.1% | 0.1578% | 0.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00091 | 171.6% | 0.1567% | 0.7% |  |
| 2020-03-19 | NMRK@2017-12-15 | NMRK | -0.00225 | 66.0% | -0.1483% | -0.7% |  |
| 2020-03-09 | SM@2004-01-02 | SM | -0.00231 | -61.3% | 0.1418% | 0.6% |  |
| 2015-08-18 | OMER@2009-10-08 | OMER | 0.00192 | 72.0% | 0.1384% | 0.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.20 | -0.13 | -0.15 |

## Trials

Trials in this window, every evaluation counted: **69,078**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
