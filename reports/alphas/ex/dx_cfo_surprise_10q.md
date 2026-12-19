# dx_cfo_surprise_10q

Seasonally differenced quarterly operating cash flow over assets, standardised by its previous 8 seasonal differences, from the 10-Q/10-K's availability, held h sessions [h=40, rank].

Family D, catalogue idea EA15; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.65** |
| Sharpe, gross, unsmoothed | 0.65 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.52 / 0.52 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.85 / 0.85 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -92% / 15% / -24% |
| rank IC (1 session ahead), mean | 0.0035 |
| IC information ratio, annualised | 1.47 |
| IC t-stat (Newey-West, 10 lags) | 4.07 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 43% |
| event IC (scored names only), mean / t-stat | 0.0073 / 7.66 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.02 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.62 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.23 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.78 |
| Sharpe, net, traded one session later | 0.22 |
| Sharpe, net of the cost model ($100M) | -0.13 |
| annual return, net of 5 bps | 0.37% |
| daily turnover | 3.1% |
| cost-model cost a year | 0.96% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.72% / 0.27% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.65 | **0.52** | 0.13 | 0.01 | 0.20 |
| unsmoothed (h0) | 0.65 | 0.52 | 0.13 | 0.01 | 0.20 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.19 | -0.08 | 0.01 | -0.01 | -0.17 | 0.45 | -0.04 | 0.12 | 0.19 | -0.19 | -0.17 | 0.12 | -0.02 | 0.28 | 0.40 | -0.04 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.78 | 0.65 | -1.06% | 1.71% | 13.6% |
| 2 | -0.74 | 0.31 | -0.99% | 1.16% | 9.2% |
| 5 | -0.55 | 0.29 | -0.73% | 0.87% | 6.9% |
| 10 | -0.27 | 0.39 | -0.36% | 0.65% | 5.1% |
| 20 | -0.01 | 0.52 | -0.01% | 0.50% | 4.0% |
| 40 | 0.18 | 0.62 | 0.28% | 0.42% | 3.4% |
| 60 | 0.23 | 0.62 | 0.37% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.35 | 0.28 | 0.25 | 0.25 | 0.28 | 0.23 | 0.23 | 0.24 | 0.22 | 0.24 | 0.26 | 0.24 | 0.27 | 0.27 | 0.28 | 0.27 | 0.30 | 0.30 | 0.31 | 0.31 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.46 | 1.43 | -0.42 | 1.43 | -0.42 | 0.99 | 0.36 |
| 2013 | 0.25 | 0.47 | -1.57 | 0.47 | -1.57 | -0.67 | -1.23 |
| 2014 | 0.54 | 0.72 | -1.27 | 0.72 | -1.27 | 0.22 | -0.33 |
| 2015 | 0.72 | 2.31 | 0.72 | 2.31 | 0.72 | 1.22 | 0.73 |
| 2016 | 0.22 | 0.20 | -1.55 | 0.20 | -1.55 | 0.27 | -0.19 |
| 2017 | 0.04 | 0.65 | -1.19 | 0.65 | -1.19 | 1.49 | 1.09 |
| 2018 | 0.46 | 3.38 | 1.61 | 3.38 | 1.61 | 2.42 | 1.99 |
| 2019 | -0.04 | -0.40 | -2.21 | -0.40 | -2.21 | -1.33 | -1.79 |
| 2020 | -0.19 | -1.44 | -2.25 | -1.44 | -2.25 | -0.71 | -0.97 |
| 2021 | 1.07 | 1.81 | 0.62 | 1.81 | 0.62 | 2.98 | 2.64 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.65

- Top 1% of name-days: -92% of the gross P&L (15% of the absolute contributions); top 10 names: -24%.
- Returns clipped at ±30%: gross Sharpe 0.85 (return a year 1.12% against 0.90%).
- Against the market: long side 0.56% a year (Sharpe 0.47), short side 0.33% (Sharpe 0.28; positive = its names lagged the market); long share 63%. Raw: long 8.45%, short -7.55%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 71% | 0.64% | 0.82 | 0.31 |
| mid | 2% | 0.02% | 0.02 | 0.32 |
| high | 27% | 0.24% | 0.28 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.129% | -14.4% | 2285 |
| CVM@2004-01-02 | CVM | 0.055% | 6.2% | 588 |
| STRP@2013-08-01 |  | -0.044% | -5.0% | 565 |
| GES@2004-01-02 | GES | 0.041% | 4.6% | 2517 |
| CONN@2004-01-02 | CONN | -0.038% | -4.2% | 1970 |
| PETS@2004-01-23 | PETS | -0.034% | -3.8% | 2517 |
| NAV@2004-01-02 |  | -0.034% | -3.8% | 2391 |
| SWKS@2004-01-02 | SWKS | 0.033% | 3.7% | 2517 |
| SCHN@2004-01-02 | SCHN | -0.032% | -3.5% | 2517 |
| ITCI@2014-01-31 | ITCI | -0.032% | -3.5% | 1595 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.00516 | 134.8% | -0.6963% | -7.8% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00482 | 92.7% | -0.4466% | -5.0% |  |
| 2021-01-29 | GME@2004-01-02 | GME | -0.00506 | 67.9% | -0.3431% | -3.8% |  |
| 2021-02-02 | GME@2004-01-02 | GME | -0.00488 | -60.0% | 0.2930% | 3.3% |  |
| 2021-01-27 | CVM@2004-01-02 | CVM | 0.00360 | 72.5% | 0.2612% | 2.9% |  |
| 2021-01-28 | GME@2004-01-02 | GME | -0.00527 | -44.3% | 0.2335% | 2.6% |  |
| 2021-01-22 | GME@2004-01-02 | GME | -0.00440 | 51.1% | -0.2248% | -2.5% |  |
| 2021-01-13 | GME@2004-01-02 | GME | -0.00360 | 57.4% | -0.2065% | -2.3% |  |
| 2020-01-31 | NAV@2004-01-02 | NAV | -0.00364 | 52.1% | -0.1900% | -2.1% |  |
| 2021-02-04 | GME@2004-01-02 | GME | -0.00418 | -42.1% | 0.1761% | 2.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.47 | 0.19 | 0.44 |

## Trials

Trials in this window, every evaluation counted: **74,874**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
