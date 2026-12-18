# r2_nw3_bad_news_drift_asymmetry__1530_pos_large

[1530] __1530_pos in the large half.

Family NW, catalogue idea NW3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.73** |
| Sharpe, gross, unsmoothed | 0.40 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.56 / 0.18 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.72 / 0.42 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -182% / 21% / -83% |
| rank IC (1 session ahead), mean | 0.0046 |
| IC information ratio, annualised | 0.74 |
| IC t-stat (Newey-West, 10 lags) | 2.41 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 97% |
| event IC (scored names only), mean / t-stat | 0.0042 / 1.35 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.23 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.63 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.02 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.09 |
| Sharpe, net, traded one session later | -0.05 |
| Sharpe, net of the cost model ($100M) | -0.31 |
| annual return, net of 5 bps | -0.02% |
| daily turnover | 5.1% |
| cost-model cost a year | 1.04% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.12% / 0.97% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 94% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.42.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.73 | 0.39 |
| best-gross half-life | 10 | 10 |
| Sharpe, gross, unsmoothed | 0.40 | 0.28 |
| residual Sharpe after momentum and reversal | 0.56 | 0.24 |
| Sharpe, gross, returns clipped at ±30% | 0.72 | 0.33 |
| rank IC x 100 | 0.46 | -0.01 |
| IC t-stat | 2.41 | -0.07 |
| P&L t-stat, gross, unsmoothed | 1.23 | 0.92 |
| Sharpe, gross, best-net half-life | 0.63 | 0.30 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.02 | 0.02 |
| best-net half-life | 20 | 20 |
| style R² | 0.09 | 0.79 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.73 | **0.56** | 0.03 | 0.07 | 0.04 |
| unsmoothed (h0) | 0.40 | 0.18 | 0.04 | 0.13 | 0.07 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.22 | 0.18 | 0.06 | 0.08 | -0.11 | 0.03 | 0.09 | -0.14 | 0.12 | -0.06 | -0.06 | -0.04 | -0.03 | -0.06 | 0.03 | 0.09 | -0.27 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.07 | 0.40 | -2.13% | 2.68% | 21.3% |
| 2 | -0.52 | 0.61 | -0.91% | 1.73% | 13.7% |
| 5 | -0.28 | 0.71 | -0.43% | 1.28% | 10.2% |
| 10 | -0.09 | 0.73 | -0.14% | 0.94% | 7.4% |
| 20 | -0.02 | 0.63 | -0.02% | 0.64% | 5.1% |
| 40 | -0.07 | 0.45 | -0.10% | 0.47% | 3.7% |
| 60 | -0.15 | 0.32 | -0.21% | 0.40% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.46 | 0.37 | 0.43 | 0.44 | 0.51 | 0.51 | 0.55 | 0.51 | 0.52 | 0.55 | 0.53 | 0.49 | 0.51 | 0.48 | 0.44 | 0.45 | 0.46 | 0.42 | 0.40 | 0.35 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.56 | -0.31 | -1.33 | 0.43 | -1.28 | -0.09 | -0.88 |
| 2013 | -0.03 | 0.42 | -0.57 | 1.15 | -0.65 | -0.79 | -1.60 |
| 2014 | 1.32 | 1.88 | 0.83 | 1.67 | -0.05 | 1.24 | 0.41 |
| 2015 | 0.44 | 0.60 | -0.31 | -0.57 | -2.09 | 0.98 | 0.23 |
| 2016 | -0.02 | 1.98 | 1.15 | 2.88 | 1.37 | 1.81 | 1.18 |
| 2017 | 1.15 | 1.29 | 0.27 | 0.79 | -1.14 | 1.78 | 0.95 |
| 2018 | 0.44 | 0.54 | -0.38 | -0.00 | -1.56 | 0.65 | -0.08 |
| 2019 | 0.32 | 2.10 | 1.36 | -0.24 | -2.26 | 1.84 | 1.26 |
| 2020 | -0.01 | 0.94 | 0.34 | -0.72 | -1.65 | 1.42 | 0.97 |
| 2021 | 0.26 | -1.43 | -2.06 | -0.33 | -1.36 | -2.02 | -2.53 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.73

- Top 1% of name-days: -182% of the gross P&L (21% of the absolute contributions); top 10 names: -83%.
- Returns clipped at ±30%: gross Sharpe 0.72 (return a year 1.02% against 1.05%).
- Against the market: long side -0.18% a year (Sharpe -0.12), short side 1.20% (Sharpe 0.61; positive = its names lagged the market); long share -17%. Raw: long 8.04%, short -6.99%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -52% | -0.55% | -0.64 | 0.13 |
| mid | 119% | 1.25% | 1.16 | 0.25 |
| high | 33% | 0.35% | 0.25 | 0.61 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.223% | -21.2% | 2502 |
| MRNA@2018-12-07 | MRNA | -0.108% | -10.3% | 510 |
| CSIQ@2006-11-09 | CSIQ | -0.076% | -7.2% | 2127 |
| FB@2012-05-18 | FB | -0.075% | -7.1% | 2147 |
| SSYS@2004-01-02 | SSYS | -0.071% | -6.8% | 2502 |
| PFE@2004-01-02 | PFE | -0.068% | -6.5% | 2502 |
| QDEL@2004-01-02 | QDEL | -0.067% | -6.4% | 2502 |
| SPOT@2018-04-03 | SPOT | -0.062% | -5.9% | 679 |
| GOOGL@2014-04-03 | GOOGL | -0.059% | -5.6% | 1523 |
| YHOO@2004-01-02 | AABA | -0.059% | -5.6% | 1427 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00367 | 95.2% | -0.3490% | -3.3% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00333 | 103.9% | -0.3465% | -3.3% |  |
| 2021-03-04 | VUZI@2015-01-28 | VUZI | -0.01182 | -22.9% | 0.2708% | 2.6% |  |
| 2019-10-10 | PCG@2004-01-02 | PCG | -0.00848 | -29.1% | 0.2465% | 2.4% |  |
| 2017-04-20 | OCN@2004-01-02 | OCN | -0.00441 | -53.9% | 0.2375% | 2.3% |  |
| 2015-07-01 | BAX@2004-01-02 | BAX | -0.00533 | -44.4% | 0.2366% | 2.3% |  |
| 2019-10-25 | PCG@2004-01-02 | PCG | -0.00767 | -30.6% | 0.2344% | 2.2% |  |
| 2021-03-08 | GME@2004-01-02 | GME | -0.00545 | 41.2% | -0.2246% | -2.1% |  |
| 2020-03-09 | PUMP@2017-03-17 | PUMP | -0.00535 | -41.8% | 0.2234% | 2.1% |  |
| 2019-10-29 | PCG@2004-01-02 | PCG | -0.00666 | 32.4% | -0.2155% | -2.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.40

- Top 1% of name-days: -533% of the gross P&L (30% of the absolute contributions); top 10 names: -80%.
- Returns clipped at ±30%: gross Sharpe 0.42 (return a year 0.80% against 0.79%).
- Against the market: long side -0.05% a year (Sharpe -0.03), short side 0.82% (Sharpe 0.33; positive = its names lagged the market); long share -6%. Raw: long 7.62%, short -6.83%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -32% | -0.25% | -0.30 | 0.13 |
| mid | 102% | 0.81% | 0.67 | 0.23 |
| high | 30% | 0.23% | 0.13 | 0.59 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AMC@2013-12-18 | AMC | -0.193% | -24.5% | 1413 |
| MRNA@2018-12-07 | MRNA | -0.185% | -23.5% | 444 |
| TSLA@2010-06-29 | TSLA | -0.175% | -22.2% | 2369 |
| NKTR@2004-01-02 | NKTR | 0.091% | 11.5% | 2369 |
| CSIQ@2006-11-09 | CSIQ | -0.087% | -11.0% | 1996 |
| SSYS@2004-01-02 | SSYS | -0.083% | -10.6% | 2369 |
| SOLR@2008-07-24 |  | 0.068% | 8.6% | 506 |
| RAX@2008-08-08 |  | 0.067% | 8.5% | 1234 |
| PFE@2004-01-02 | PFE | -0.065% | -8.2% | 2369 |
| CELG@2004-01-02 |  | -0.065% | -8.2% | 1925 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.01070 | 95.2% | -1.0185% | -12.9% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00705 | 134.8% | -0.9506% | -12.1% |  |
| 2021-01-29 | GME@2004-01-02 | GME | -0.00709 | 67.9% | -0.4810% | -6.1% |  |
| 2021-02-02 | GME@2004-01-02 | GME | -0.00747 | -60.0% | 0.4483% | 5.7% |  |
| 2019-02-28 | HZNP@2011-07-28 | HZNP | -0.01261 | 32.8% | -0.4132% | -5.2% |  |
| 2019-10-10 | PCG@2004-01-02 | PCG | -0.01302 | -29.1% | 0.3784% | 4.8% |  |
| 2021-05-27 | AMC@2013-12-18 | AMC | -0.01043 | 35.6% | -0.3712% | -4.7% |  |
| 2016-05-20 | IOC@2004-09-08 | IOC | -0.00972 | 37.7% | -0.3661% | -4.6% |  |
| 2016-01-04 | FCAU@2014-10-13 | FCAU | -0.01021 | -35.7% | 0.3641% | 4.6% |  |
| 2016-03-15 | VRX@2004-01-02 | VRX | -0.00669 | -51.5% | 0.3443% | 4.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.23 | 0.12 | 0.47 |

## Trials

Trials in this window, every evaluation counted: **35,100**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
