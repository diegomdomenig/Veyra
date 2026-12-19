# r2_an35_pt_breadth__mkt

As main, market + style neutralisation.

Family AN, catalogue idea AN35; neutralisation: market+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.59** |
| Sharpe, gross, unsmoothed | 0.59 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.46 / 0.46 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.57 / 0.57 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 12% / 15% / 27% |
| rank IC (1 session ahead), mean | 0.0039 |
| IC information ratio, annualised | 0.93 |
| IC t-stat (Newey-West, 10 lags) | 2.91 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 48% |
| event IC (scored names only), mean / t-stat | 0.0094 / 4.24 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.87 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.58 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.45 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.25 |
| Sharpe, net, traded one session later | 0.45 |
| Sharpe, net of the cost model ($100M) | 0.35 |
| annual return, net of 5 bps | 2.05% |
| daily turnover | 3.0% |
| cost-model cost a year | 0.83% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.64% / 1.05% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **market+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: market. Correlation of their daily gross P&L: 0.92.

| metric | **market+style** (headline) | market |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.59 | 0.43 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.59 | 0.43 |
| residual Sharpe after momentum and reversal | 0.46 | 0.60 |
| Sharpe, gross, returns clipped at ±30% | 0.57 | 0.44 |
| rank IC x 100 | 0.39 | 0.52 |
| IC t-stat | 2.91 | 3.43 |
| P&L t-stat, gross, unsmoothed | 1.87 | 1.34 |
| Sharpe, gross, best-net half-life | 0.58 | 0.42 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.45 | 0.32 |
| best-net half-life | 60 | 60 |
| style R² | 0.79 | 0.80 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (market+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.59 | **0.46** | 0.52 | -0.08 | 0.63 |
| unsmoothed (h0) | 0.59 | 0.46 | 0.52 | -0.08 | 0.63 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.17 | 0.16 | 0.04 | -0.03 | -0.01 | 0.83 | -0.00 | 0.37 | 0.18 | -0.42 | -0.38 | -0.33 | -0.29 | 0.29 | 0.79 | 0.54 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.25 | 0.59 | 0.94% | 1.05% | 8.4% |
| 2 | 0.23 | 0.51 | 0.87% | 0.83% | 6.6% |
| 5 | 0.23 | 0.47 | 0.88% | 0.72% | 5.7% |
| 10 | 0.24 | 0.46 | 0.97% | 0.61% | 4.9% |
| 20 | 0.29 | 0.47 | 1.20% | 0.50% | 4.0% |
| 40 | 0.38 | 0.53 | 1.68% | 0.41% | 3.3% |
| 60 | 0.45 | 0.58 | 2.05% | 0.37% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.39 | 0.39 | 0.40 | 0.40 | 0.38 | 0.40 | 0.39 | 0.38 | 0.36 | 0.36 | 0.36 | 0.35 | 0.37 | 0.39 | 0.40 | 0.40 | 0.40 | 0.38 | 0.38 | 0.40 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.30 | -0.17 | -0.62 | -0.17 | -0.62 | 0.27 | 0.09 |
| 2013 | 0.90 | 2.28 | 1.76 | 2.28 | 1.76 | 1.60 | 1.40 |
| 2014 | 0.16 | 1.71 | 1.31 | 1.71 | 1.31 | 0.92 | 0.68 |
| 2015 | 0.48 | 1.34 | 0.98 | 1.34 | 0.98 | 1.15 | 1.01 |
| 2016 | -0.04 | -1.25 | -1.71 | -1.25 | -1.71 | -1.30 | -1.50 |
| 2017 | -0.44 | 1.04 | 0.71 | 1.04 | 0.71 | -0.00 | -0.19 |
| 2018 | 0.55 | 1.00 | 0.63 | 1.00 | 0.63 | 1.30 | 1.16 |
| 2019 | 0.10 | -0.47 | -0.80 | -0.47 | -0.80 | -0.33 | -0.45 |
| 2020 | 0.98 | 0.58 | 0.35 | 0.58 | 0.35 | 1.04 | 0.95 |
| 2021 | 0.87 | 0.27 | -0.08 | 0.27 | -0.08 | 1.01 | 0.88 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.59

- Top 1% of name-days: 12% of the gross P&L (15% of the absolute contributions); top 10 names: 27%.
- Returns clipped at ±30%: gross Sharpe 0.57 (return a year 2.16% against 2.24%).
- Against the market: long side 1.58% a year (Sharpe 0.66), short side 0.65% (Sharpe 0.29; positive = its names lagged the market); long share 71%. Raw: long 9.46%, short -7.22%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 13% | 0.30% | 0.36 | 0.14 |
| mid | 30% | 0.68% | 0.49 | 0.29 |
| high | 56% | 1.26% | 0.47 | 0.56 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVDA@2004-01-02 | NVDA | 0.112% | 5.0% | 2493 |
| NFLX@2004-01-02 | NFLX | 0.105% | 4.7% | 2505 |
| ZYNE@2015-08-05 | ZYNE | -0.103% | -4.6% | 481 |
| KITE@2014-06-20 |  | 0.086% | 3.8% | 543 |
| FRED@2004-01-02 | FRED | 0.072% | 3.2% | 662 |
| AMD@2004-01-02 | AMD | 0.071% | 3.2% | 1525 |
| FL@2004-01-02 | FL | 0.068% | 3.0% | 2290 |
| FSLR@2006-11-17 | FSLR | 0.068% | 3.0% | 2291 |
| SOLR@2008-07-24 |  | 0.062% | 2.8% | 442 |
| CMG@2006-01-26 | CMG | 0.057% | 2.5% | 2513 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-28 | ZYNE@2015-08-05 | ZYNE | -0.01566 | 52.5% | -0.8224% | -3.7% |  |
| 2017-08-04 | AAOI@2013-09-26 | AAOI | 0.01726 | -34.1% | -0.5881% | -2.6% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00378 | 140.1% | 0.5301% | 2.4% |  |
| 2017-08-28 | KITE@2014-06-20 | KITE | 0.01796 | 28.0% | 0.5030% | 2.2% |  |
| 2017-08-18 | FL@2004-01-02 | FL | -0.01541 | -27.9% | 0.4303% | 1.9% |  |
| 2017-08-03 | SEDG@2015-03-26 | SEDG | 0.01921 | 20.8% | 0.3993% | 1.8% |  |
| 2017-08-04 | CARA@2014-01-31 | CARA | -0.01715 | 22.9% | -0.3921% | -1.8% |  |
| 2017-08-03 | CENX@2004-01-02 | CENX | 0.01900 | -20.4% | -0.3871% | -1.7% |  |
| 2017-11-07 | MNK@2013-07-01 | MNK | -0.01001 | -35.5% | 0.3554% | 1.6% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00308 | 114.4% | -0.3517% | -1.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.23 | 0.38 | 0.67 |

## Trials

Trials in this window, every evaluation counted: **92,647**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
