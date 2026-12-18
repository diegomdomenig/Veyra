# r2_nw3_bad_news_drift_asymmetry__1530_vsall_news

[1530] __1530_vsall on any non-LIST article (not earnings).

Family NW, catalogue idea NW3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.21** |
| Sharpe, gross, unsmoothed | 0.21 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.46 / 0.46 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.27 / 0.27 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -591% / 18% / -73% |
| rank IC (1 session ahead), mean | 0.0013 |
| IC information ratio, annualised | 0.37 |
| IC t-stat (Newey-West, 10 lags) | 1.27 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 82% |
| event IC (scored names only), mean / t-stat | 0.0024 / 1.76 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.68 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.04 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.59 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.60 |
| Sharpe, net, traded one session later | -0.63 |
| Sharpe, net of the cost model ($100M) | -1.15 |
| annual return, net of 5 bps | -0.88% |
| daily turnover | 4.5% |
| cost-model cost a year | 1.40% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.05% / -0.03% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.50.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.21 | 0.21 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.21 | 0.21 |
| residual Sharpe after momentum and reversal | 0.46 | 0.45 |
| Sharpe, gross, returns clipped at ±30% | 0.27 | 0.24 |
| rank IC x 100 | 0.13 | -0.11 |
| IC t-stat | 1.27 | -1.18 |
| P&L t-stat, gross, unsmoothed | 0.68 | 0.71 |
| Sharpe, gross, best-net half-life | -0.04 | -0.02 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.59 | -0.31 |
| best-net half-life | 60 | 60 |
| style R² | 0.21 | 0.73 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.21 | **0.46** | -0.01 | -0.13 | 0.08 |
| unsmoothed (h0) | 0.21 | 0.46 | -0.01 | -0.13 | 0.08 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.06 | -0.00 | -0.06 | 0.11 | -0.12 | -0.35 | 0.12 | 0.05 | 0.00 | -0.01 | 0.01 | 0.02 | 0.12 | -0.00 | -0.08 | 0.21 | -0.43 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.60 | 0.21 | -2.65% | 2.74% | 21.7% |
| 2 | -1.53 | -0.08 | -2.30% | 1.93% | 15.3% |
| 5 | -1.36 | -0.09 | -1.91% | 1.53% | 12.1% |
| 10 | -1.13 | -0.09 | -1.55% | 1.18% | 9.3% |
| 20 | -0.92 | -0.10 | -1.26% | 0.88% | 7.0% |
| 40 | -0.69 | -0.05 | -0.99% | 0.66% | 5.2% |
| 60 | -0.59 | -0.04 | -0.88% | 0.57% | 4.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.13 | 0.12 | 0.07 | 0.03 | 0.01 | 0.07 | 0.06 | 0.08 | 0.06 | 0.10 | 0.06 | 0.04 | 0.05 | 0.12 | 0.10 | 0.11 | 0.13 | 0.18 | 0.17 | 0.13 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.18 | 1.90 | -0.28 | 1.90 | -0.28 | -0.43 | -1.02 |
| 2013 | 0.12 | 1.98 | -0.60 | 1.98 | -0.60 | -1.65 | -2.29 |
| 2014 | 0.53 | 1.37 | -1.23 | 1.37 | -1.23 | -0.10 | -0.77 |
| 2015 | 0.10 | 1.23 | -0.77 | 1.23 | -0.77 | 1.56 | 0.93 |
| 2016 | -0.19 | 0.86 | -1.14 | 0.86 | -1.14 | 0.96 | 0.43 |
| 2017 | 0.56 | -0.15 | -2.24 | -0.15 | -2.24 | 1.03 | 0.39 |
| 2018 | 0.24 | 0.48 | -1.60 | 0.48 | -1.60 | -0.38 | -0.98 |
| 2019 | 0.21 | -2.27 | -4.17 | -2.27 | -4.17 | -1.35 | -1.94 |
| 2020 | 0.28 | -1.54 | -2.60 | -1.54 | -2.60 | -1.03 | -1.46 |
| 2021 | -0.36 | 0.87 | -0.86 | 0.87 | -0.86 | 1.11 | 0.66 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.21

- Top 1% of name-days: -591% of the gross P&L (18% of the absolute contributions); top 10 names: -73%.
- Returns clipped at ±30%: gross Sharpe 0.27 (return a year 0.42% against 0.34%).
- Against the market: long side -0.16% a year (Sharpe -0.19), short side 0.51% (Sharpe 0.30; positive = its names lagged the market); long share -47%. Raw: long 7.70%, short -7.36%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -60% | -0.21% | -0.24 | 0.24 |
| mid | 94% | 0.32% | 0.30 | 0.33 |
| high | 67% | 0.23% | 0.25 | 0.44 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.062% | -18.2% | 2517 |
| ZYNE@2015-08-05 | ZYNE | 0.049% | 14.2% | 632 |
| RCII@2004-01-02 | RCII | -0.042% | -12.2% | 2517 |
| IMMU@2004-01-02 |  | -0.041% | -12.1% | 926 |
| KMRT@2004-01-02 | SHLD | -0.040% | -11.7% | 1490 |
| AIMT@2015-08-06 |  | -0.039% | -11.3% | 945 |
| CBI@2004-01-02 |  | -0.038% | -11.1% | 1614 |
| TGI@2004-01-02 | TGI | -0.037% | -11.0% | 2517 |
| KPTI@2013-11-06 | KPTI | 0.037% | 10.9% | 1699 |
| ALNY@2004-05-28 | ALNY | -0.037% | -10.8% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00258 | 171.6% | -0.4421% | -12.9% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | -0.00274 | 106.0% | -0.2900% | -8.5% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00274 | 96.0% | -0.2629% | -7.7% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00193 | 134.8% | -0.2600% | -7.6% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | -0.00293 | 87.0% | -0.2545% | -7.5% |  |
| 2020-12-09 | ITEK@2015-02-18 | RCKT | -0.00286 | 83.4% | -0.2381% | -7.0% |  |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | -0.00269 | -85.4% | 0.2299% | 6.7% | yes |
| 2020-03-19 | GES@2004-01-02 | GES | -0.00176 | 124.5% | -0.2187% | -6.4% |  |
| 2012-02-23 | VVUS@2004-01-02 | VVUS | -0.00280 | 77.5% | -0.2172% | -6.4% |  |
| 2012-08-02 | NITE@2004-01-02 | KCG | -0.00329 | -62.8% | 0.2065% | 6.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.24 | -0.08 | 0.16 |

## Trials

Trials in this window, every evaluation counted: **34,778**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
