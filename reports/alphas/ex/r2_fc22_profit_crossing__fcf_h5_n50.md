# r2_fc22_profit_crossing__fcf_h5_n50

cfo_ttm - capex_ttm crossing zero (x > 0 > x[1] or x < 0 < x[1]), dated at the 10-Q; score +-min(|x| / assets[1] / 0.04, 1); held 5 sessions; other universe names 0; no position on sessions with fewer than 50 live events.

Family FU-C, catalogue idea FC22; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.77** |
| Sharpe, gross, unsmoothed | 0.28 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.76 / 0.27 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.75 / 0.28 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 96% / 46% / 36% |
| rank IC (1 session ahead), mean | 0.0135 |
| IC information ratio, annualised | 3.57 |
| IC t-stat (Newey-West, 10 lags) | 1.97 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 97% |
| event IC (scored names only), mean / t-stat | 0.0664 / 2.82 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.76 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.77 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.55 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.55 |
| Sharpe, net, traded one session later | 0.42 |
| Sharpe, net of the cost model ($100M) | -0.49 |
| annual return, net of 5 bps | 0.39% |
| daily turnover | 1.1% |
| cost-model cost a year | 0.97% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.35% / 0.20% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 1% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.97.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.77 | 0.67 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.28 | 0.12 |
| residual Sharpe after momentum and reversal | 0.76 | 0.66 |
| Sharpe, gross, returns clipped at ±30% | 0.75 | 0.64 |
| rank IC x 100 | 1.35 | -0.22 |
| IC t-stat | 1.97 | -0.20 |
| P&L t-stat, gross, unsmoothed | 0.76 | 0.32 |
| Sharpe, gross, best-net half-life | 0.77 | 0.67 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.55 | 0.47 |
| best-net half-life | 5 | 5 |
| style R² | 0.01 | 0.01 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.77 | **0.76** | 0.01 | -0.00 | 0.00 |
| unsmoothed (h0) | 0.28 | 0.27 | 0.00 | -0.00 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.00 | -0.03 | 0.01 | -0.02 | 0.01 | -0.02 | 0.05 | 0.03 | 0.02 | 0.03 | -0.03 | -0.04 | -0.01 | -0.01 | 0.04 | 0.01 | 0.53 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.13 | 0.28 | -0.04% | 0.14% | 1.1% |
| 2 | 0.34 | 0.60 | 0.19% | 0.14% | 1.1% |
| 5 | 0.55 | 0.77 | 0.39% | 0.14% | 1.1% |
| 10 | 0.26 | 0.45 | 0.24% | 0.15% | 1.2% |
| 20 | 0.49 | 0.67 | 0.64% | 0.18% | 1.4% |
| 40 | 0.01 | 0.16 | 0.02% | 0.19% | 1.5% |
| 60 | 0.03 | 0.19 | 0.05% | 0.21% | 1.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 1.35 | 1.20 | 1.26 | 1.55 | 1.55 | -0.02 | -0.60 | -1.54 | -1.68 | -2.17 | -1.09 | -2.32 | 1.38 | 0.61 | 3.55 | 1.21 | -1.66 | -3.57 | -1.54 | -0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 5.85 | -0.15 | -0.63 | 1.74 | -0.60 | -0.15 | -0.63 |
| 2013 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2014 | -2.41 | 1.29 | 1.14 | 1.00 | 0.80 | 1.29 | 1.14 |
| 2015 | -5.68 | 0.65 | 0.31 | 0.78 | -0.33 | 0.65 | 0.31 |
| 2016 | 4.42 | 0.47 | 0.27 | 0.31 | -0.25 | 0.47 | 0.27 |
| 2017 | -0.09 | 2.95 | 2.70 | 1.72 | 1.11 | 2.95 | 2.70 |
| 2018 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2019 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2020 | 3.59 | -1.10 | -1.19 | -1.29 | -1.36 | -1.10 | -1.19 |
| 2021 | 1.32 | 2.88 | 2.63 | 1.41 | 0.97 | 2.88 | 2.63 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.77

- Top 1% of name-days: 96% of the gross P&L (46% of the absolute contributions); top 10 names: 36%.
- Returns clipped at ±30%: gross Sharpe 0.75 (return a year 0.52% against 0.54%).
- Against the market: long side 0.35% a year (Sharpe 0.52), short side 0.20% (Sharpe 0.27; positive = its names lagged the market); long share 64%. Raw: long 0.76%, short -0.22%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 92% | 0.50% | 0.96 | 0.02 |
| mid | 40% | 0.22% | 0.43 | 0.02 |
| high | -32% | -0.17% | -0.36 | 0.02 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| X@2004-01-02 | X | -0.084% | -15.4% | 143 |
| CATS@2017-04-26 | OTRK | 0.080% | 14.7% | 26 |
| DVAX@2004-02-19 | DVAX | 0.060% | 10.9% | 62 |
| ANDE@2004-01-02 | ANDE | 0.054% | 9.9% | 143 |
| REGI@2012-01-19 | REGI | 0.040% | 7.4% | 119 |
| PHH@2005-02-01 | PHH | 0.040% | 7.3% | 104 |
| OPK@2007-06-13 | OPK | 0.037% | 6.8% | 93 |
| ESV@2004-01-02 | ESV | 0.035% | 6.4% | 80 |
| DYN@2012-10-03 | DYN | -0.033% | -6.0% | 80 |
| DRNA@2014-01-30 | DRNA | -0.033% | -6.0% | 39 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-08-19 | CATS@2017-04-26 | OTRK | -0.01066 | -44.5% | 0.4743% | 8.7% |  |
| 2015-03-09 | RTI@2004-01-02 | RTI | 0.00981 | 39.3% | 0.3856% | 7.1% |  |
| 2017-03-15 | KCG@2013-07-05 | KCG | 0.01137 | 23.1% | 0.2625% | 4.8% |  |
| 2016-03-02 | X@2004-01-02 | X | -0.01100 | 23.5% | -0.2585% | -4.8% |  |
| 2020-08-17 | OSTK@2004-01-02 | OSTK | 0.00972 | 26.5% | 0.2579% | 4.7% |  |
| 2015-11-11 | HZNP@2011-07-28 | HZNP | 0.01236 | -19.6% | -0.2424% | -4.5% |  |
| 2020-08-10 | FLGT@2016-09-29 | FLGT | -0.01015 | 21.3% | -0.2167% | -4.0% |  |
| 2017-05-19 | CALA@2014-10-02 | CALA | 0.01237 | 17.5% | 0.2166% | 4.0% |  |
| 2015-03-17 | BGC@2004-01-02 | BGC | 0.00964 | 21.3% | 0.2050% | 3.8% |  |
| 2021-05-13 | FLR@2004-01-02 | FLR | -0.00997 | -20.4% | 0.2034% | 3.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.28

- Top 1% of name-days: -36% of the gross P&L (48% of the absolute contributions); top 10 names: -16%.
- Returns clipped at ±30%: gross Sharpe 0.28 (return a year 0.10% against 0.09%).
- Against the market: long side 0.13% a year (Sharpe 0.40), short side -0.04% (Sharpe -0.09; positive = its names lagged the market); long share 138%. Raw: long -0.13%, short 0.22%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 164% | 0.16% | 0.69 | 0.00 |
| mid | 38% | 0.04% | 0.14 | 0.00 |
| high | -101% | -0.10% | -0.35 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| X@2004-01-02 | X | -0.038% | -39.6% | 23 |
| ESV@2004-01-02 | ESV | 0.029% | 30.4% | 10 |
| NVAX@2004-01-02 | NVAX | -0.027% | -28.0% | 13 |
| RDC@2004-01-02 | RDC | 0.024% | 25.8% | 14 |
| ATI@2004-01-02 | ATI | -0.023% | -24.3% | 23 |
| HZNP@2011-07-28 | HZNP | -0.022% | -23.0% | 19 |
| DVAX@2004-02-19 | DVAX | 0.020% | 21.5% | 12 |
| REGI@2012-01-19 | REGI | 0.019% | 20.1% | 19 |
| GRPN@2011-11-04 | GRPN | 0.019% | 19.6% | 9 |
| FLGT@2016-09-29 | FLGT | -0.018% | -18.6% | 9 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-03-02 | X@2004-01-02 | X | -0.01100 | 23.5% | -0.2585% | -27.3% |  |
| 2015-11-11 | HZNP@2011-07-28 | HZNP | 0.01236 | -19.6% | -0.2424% | -25.6% |  |
| 2020-08-10 | FLGT@2016-09-29 | FLGT | -0.01015 | 21.3% | -0.2167% | -22.9% |  |
| 2016-03-02 | DYN@2012-10-03 | DYN | -0.01200 | 14.1% | -0.1689% | -17.8% |  |
| 2021-08-11 | MWK@2019-06-12 | ATER | -0.00975 | -16.9% | 0.1646% | 17.4% |  |
| 2020-08-12 | NVAX@2004-01-02 | NVAX | 0.00978 | -16.8% | -0.1639% | -17.3% |  |
| 2016-03-03 | ESV@2004-01-02 | ESV | 0.01157 | 14.1% | 0.1630% | 17.2% |  |
| 2017-03-06 | RRD@2004-03-01 | RRD | -0.01203 | -12.2% | 0.1462% | 15.4% |  |
| 2016-03-03 | RDC@2004-01-02 | RDC | 0.01168 | 11.4% | 0.1332% | 14.1% |  |
| 2016-03-02 | ATI@2004-01-02 | ATI | -0.01083 | 12.1% | -0.1313% | -13.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 2.75 | 2.22 | 0.38 |

## Trials

Trials in this window, every evaluation counted: **68,924**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
