# r2_an35_pt_breadth__xown_mkt

As xown, market + style neutralisation.

Family AN, catalogue idea AN35; neutralisation: market+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.82** |
| Sharpe, gross, unsmoothed | 0.82 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.50 / 0.50 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.86 / 0.86 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 30% / 14% / 14% |
| rank IC (1 session ahead), mean | 0.0035 |
| IC information ratio, annualised | 1.04 |
| IC t-stat (Newey-West, 10 lags) | 3.30 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0050 / 3.64 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.66 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.59 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.40 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.19 |
| Sharpe, net, traded one session later | 0.39 |
| Sharpe, net of the cost model ($100M) | 0.25 |
| annual return, net of 5 bps | 1.29% |
| daily turnover | 3.1% |
| cost-model cost a year | 0.88% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.11% / 0.80% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **market+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: market. Correlation of their daily gross P&L: 0.89.

| metric | **market+style** (headline) | market |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.82 | 0.60 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.82 | 0.60 |
| residual Sharpe after momentum and reversal | 0.50 | 0.44 |
| Sharpe, gross, returns clipped at ±30% | 0.86 | 0.64 |
| rank IC x 100 | 0.35 | 0.45 |
| IC t-stat | 3.30 | 3.39 |
| P&L t-stat, gross, unsmoothed | 2.66 | 1.86 |
| Sharpe, gross, best-net half-life | 0.59 | 0.47 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.40 | 0.32 |
| best-net half-life | 60 | 60 |
| style R² | 0.62 | 0.63 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (market+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.82 | **0.50** | 0.34 | 0.14 | 0.49 |
| unsmoothed (h0) | 0.82 | 0.50 | 0.34 | 0.14 | 0.49 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.10 | 0.17 | 0.03 | -0.02 | 0.02 | 0.73 | -0.08 | 0.39 | 0.09 | -0.42 | -0.32 | -0.29 | -0.26 | 0.30 | 0.62 | 0.21 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.19 | 0.82 | 0.56% | 1.57% | 12.5% |
| 2 | 0.30 | 0.72 | 0.85% | 0.98% | 7.8% |
| 5 | 0.31 | 0.67 | 0.89% | 0.79% | 6.3% |
| 10 | 0.29 | 0.60 | 0.82% | 0.66% | 5.2% |
| 20 | 0.28 | 0.54 | 0.82% | 0.53% | 4.2% |
| 40 | 0.34 | 0.56 | 1.06% | 0.43% | 3.4% |
| 60 | 0.40 | 0.59 | 1.29% | 0.38% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.35 | 0.35 | 0.36 | 0.35 | 0.37 | 0.37 | 0.34 | 0.33 | 0.30 | 0.30 | 0.30 | 0.27 | 0.27 | 0.29 | 0.31 | 0.31 | 0.31 | 0.30 | 0.31 | 0.29 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.34 | 0.48 | -0.49 | 0.48 | -0.49 | 0.11 | -0.15 |
| 2013 | 0.82 | 2.62 | 1.50 | 2.62 | 1.50 | 1.46 | 1.12 |
| 2014 | -0.11 | 0.45 | -0.48 | 0.45 | -0.48 | 0.97 | 0.57 |
| 2015 | 0.13 | 1.30 | 0.70 | 1.30 | 0.70 | 1.46 | 1.20 |
| 2016 | 0.10 | -1.05 | -1.78 | -1.05 | -1.78 | -1.10 | -1.37 |
| 2017 | -0.32 | 1.04 | 0.41 | 1.04 | 0.41 | -0.39 | -0.67 |
| 2018 | 0.50 | 1.40 | 0.76 | 1.40 | 0.76 | 1.12 | 0.93 |
| 2019 | 0.28 | -0.42 | -1.00 | -0.42 | -1.00 | -0.43 | -0.59 |
| 2020 | 0.87 | 1.64 | 1.19 | 1.64 | 1.19 | 1.31 | 1.19 |
| 2021 | 0.88 | 0.88 | 0.37 | 0.88 | 0.37 | 1.20 | 1.04 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.82

- Top 1% of name-days: 30% of the gross P&L (14% of the absolute contributions); top 10 names: 14%.
- Returns clipped at ±30%: gross Sharpe 0.86 (return a year 2.45% against 2.39%).
- Against the market: long side 1.54% a year (Sharpe 0.77), short side 0.84% (Sharpe 0.47; positive = its names lagged the market); long share 65%. Raw: long 9.42%, short -7.03%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 20% | 0.47% | 0.56 | 0.16 |
| mid | 31% | 0.74% | 0.62 | 0.30 |
| high | 49% | 1.17% | 0.56 | 0.54 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVDA@2004-01-02 | NVDA | 0.089% | 3.7% | 2493 |
| ZYNE@2015-08-05 | ZYNE | -0.089% | -3.7% | 481 |
| NFLX@2004-01-02 | NFLX | 0.080% | 3.4% | 2505 |
| GME@2004-01-02 | GME | -0.061% | -2.6% | 1978 |
| AMD@2004-01-02 | AMD | 0.061% | 2.5% | 1525 |
| KITE@2014-06-20 |  | 0.054% | 2.3% | 543 |
| FL@2004-01-02 | FL | 0.050% | 2.1% | 2290 |
| AAP@2004-01-02 | AAP | 0.049% | 2.1% | 2092 |
| GPRO@2014-06-26 | GPRO | 0.047% | 2.0% | 966 |
| INSM@2004-01-02 | INSM | 0.047% | 2.0% | 1111 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-28 | ZYNE@2015-08-05 | ZYNE | -0.01053 | 52.5% | -0.5529% | -2.3% |  |
| 2017-08-04 | AAOI@2013-09-26 | AAOI | 0.01165 | -34.1% | -0.3968% | -1.7% |  |
| 2017-08-28 | KITE@2014-06-20 | KITE | 0.01162 | 28.0% | 0.3254% | 1.4% |  |
| 2017-08-18 | FL@2004-01-02 | FL | -0.01034 | -27.9% | 0.2886% | 1.2% |  |
| 2017-11-07 | MNK@2013-07-01 | MNK | -0.00810 | -35.5% | 0.2874% | 1.2% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00240 | 114.4% | -0.2742% | -1.1% |  |
| 2017-08-04 | CARA@2014-01-31 | CARA | -0.01187 | 22.9% | -0.2714% | -1.1% |  |
| 2017-11-02 | NWL@2004-01-02 | NWL | -0.00975 | -26.8% | 0.2613% | 1.1% |  |
| 2017-11-06 | TACX@2004-01-27 | HMNY | -0.00526 | 47.2% | -0.2481% | -1.0% |  |
| 2017-08-08 | DF@2004-01-02 | DF | -0.01160 | -20.8% | 0.2409% | 1.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.18 | 0.35 | 0.60 |

## Trials

Trials in this window, every evaluation counted: **92,759**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
