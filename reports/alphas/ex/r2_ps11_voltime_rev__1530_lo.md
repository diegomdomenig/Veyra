# r2_ps11_voltime_rev__1530_lo

__1530 only after light volume (av_5 < -0.5: the volume clock is longer), neutral elsewhere.

Family PS, catalogue idea PS11; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.95** |
| Sharpe, gross, unsmoothed | 0.72 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.72 / 0.45 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.89 / 0.64 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 121% / 48% / 5% |
| rank IC (1 session ahead), mean | 0.0006 |
| IC information ratio, annualised | 0.41 |
| IC t-stat (Newey-West, 10 lags) | 1.27 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0028 / 1.08 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.34 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.83 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.31 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.28 |
| Sharpe, net, traded one session later | 0.23 |
| Sharpe, net of the cost model ($100M) | -2.05 |
| annual return, net of 5 bps | 1.29% |
| daily turnover | 15.3% |
| cost-model cost a year | 11.73% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.35% / 1.12% |
| beta to the equal-weighted market | 0.05 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.95 | 0.85 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.72 | 0.49 |
| residual Sharpe after momentum and reversal | 0.72 | 0.61 |
| Sharpe, gross, returns clipped at ±30% | 0.89 | 0.73 |
| rank IC x 100 | 0.06 | -0.01 |
| IC t-stat | 1.27 | -0.11 |
| P&L t-stat, gross, unsmoothed | 2.34 | 1.62 |
| Sharpe, gross, best-net half-life | 0.83 | 0.76 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.31 | 0.36 |
| best-net half-life | 10 | 10 |
| style R² | 0.17 | 0.27 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.95 | **0.72** | -0.05 | 0.55 | 0.18 |
| unsmoothed (h0) | 0.72 | 0.45 | 0.06 | 0.84 | 0.15 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.24 | 0.23 | 0.16 | -0.11 | 0.04 | 0.13 | -0.05 | -0.34 | -0.01 | -0.12 | 0.06 | 0.09 | -0.03 | 0.01 | -0.01 | 0.17 | -0.02 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.09 | 0.72 | -8.90% | 14.56% | 115.5% |
| 2 | -0.07 | 0.90 | -0.43% | 5.71% | 45.3% |
| 5 | 0.28 | 0.95 | 1.39% | 3.12% | 24.8% |
| 10 | 0.31 | 0.83 | 1.29% | 1.93% | 15.3% |
| 20 | 0.14 | 0.56 | 0.51% | 1.24% | 9.8% |
| 40 | -0.04 | 0.31 | -0.14% | 0.90% | 7.1% |
| 60 | -0.15 | 0.18 | -0.47% | 0.80% | 6.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.06 | -0.07 | -0.08 | -0.10 | -0.06 | -0.02 | -0.04 | -0.02 | -0.04 | -0.05 | -0.02 | -0.03 | -0.04 | -0.05 | -0.07 | -0.02 | 0.00 | 0.01 | 0.06 | -0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.08 | 0.55 | -0.23 | 0.22 | -1.84 | 0.33 | -0.31 |
| 2013 | -0.02 | -0.72 | -1.99 | 0.78 | -3.07 | -1.73 | -2.68 |
| 2014 | -0.02 | 1.55 | 0.72 | -0.17 | -2.42 | 1.84 | 1.20 |
| 2015 | -0.00 | -0.14 | -0.90 | 0.66 | -1.33 | -0.56 | -1.15 |
| 2016 | 0.09 | 0.78 | 0.09 | 0.95 | -0.93 | 0.65 | 0.10 |
| 2017 | 0.16 | 1.01 | 0.11 | 1.39 | -1.24 | 1.08 | 0.37 |
| 2018 | 0.10 | 0.73 | 0.01 | -0.25 | -2.42 | 1.02 | 0.49 |
| 2019 | -0.12 | 1.61 | 0.90 | 1.13 | -0.29 | 1.69 | 1.14 |
| 2020 | 0.15 | 1.92 | 1.49 | 0.90 | -0.22 | 1.89 | 1.55 |
| 2021 | 0.34 | 1.16 | 0.65 | 1.44 | -0.18 | 0.80 | 0.41 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.95

- Top 1% of name-days: 121% of the gross P&L (48% of the absolute contributions); top 10 names: 5%.
- Returns clipped at ±30%: gross Sharpe 0.89 (return a year 4.04% against 4.76%).
- Against the market: long side 3.38% a year (Sharpe 0.64), short side 1.38% (Sharpe 0.33; positive = its names lagged the market); long share 71%. Raw: long 11.22%, short -6.46%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 8% | 0.40% | 0.11 | 0.43 |
| mid | 58% | 2.77% | 1.01 | 0.35 |
| high | 33% | 1.59% | 0.68 | 0.22 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| DFNS@2020-03-23 | IRNT | -0.310% | -6.5% | 36 |
| HGSI@2004-01-02 |  | 0.270% | 5.7% | 170 |
| NABI@2004-01-02 | VXRT | -0.264% | -5.5% | 290 |
| OCN@2004-01-02 | OCN | 0.194% | 4.1% | 838 |
| ESPR@2004-01-02 | ESPR | -0.190% | -4.0% | 1590 |
| LAKE@2004-01-02 | LAKE | -0.181% | -3.8% | 432 |
| BCEI@2011-12-15 |  | 0.180% | 3.8% | 1503 |
| LJPC@2004-01-02 | LJPC | 0.180% | 3.8% | 652 |
| DPII@2004-01-02 | INFI | 0.173% | 3.6% | 854 |
| APT@2004-01-02 | APT | 0.168% | 3.5% | 294 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-04-19 | HGSI@2004-01-02 | HGSI | 0.02797 | 97.6% | 2.7303% | 5.7% |  |
| 2016-01-20 | ZFGN@2014-06-19 | ZFGN | -0.03057 | 78.6% | -2.4042% | -5.1% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | 0.02002 | 92.5% | 1.8511% | 3.9% |  |
| 2021-12-16 | DFNS@2020-03-23 | IRNT | 0.04966 | -31.5% | -1.5629% | -3.3% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.01248 | 109.7% | 1.3687% | 2.9% |  |
| 2019-01-07 | LXFT@2013-06-26 | LXFT | 0.01558 | 82.0% | 1.2771% | 2.7% |  |
| 2019-08-15 | PVTL@2018-04-20 | PVTL | 0.01695 | 68.7% | 1.1637% | 2.4% |  |
| 2020-06-10 | LAKE@2004-01-02 | LAKE | -0.05582 | 20.4% | -1.1394% | -2.4% |  |
| 2020-09-09 | ITCI@2014-01-31 | ITCI | 0.01528 | 72.9% | 1.1138% | 2.3% |  |
| 2016-06-14 | DPII@2004-01-02 | INFI | -0.01595 | -69.2% | 1.1031% | 2.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.72

- Top 1% of name-days: 58% of the gross P&L (13% of the absolute contributions); top 10 names: 33%.
- Returns clipped at ±30%: gross Sharpe 0.64 (return a year 4.59% against 5.90%).
- Against the market: long side 5.68% a year (Sharpe 0.69), short side 0.23% (Sharpe 0.04; positive = its names lagged the market); long share 96%. Raw: long 13.28%, short -7.38%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 16% | 0.97% | 0.17 | 0.42 |
| mid | 58% | 3.45% | 0.71 | 0.35 |
| high | 25% | 1.48% | 0.40 | 0.22 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| LXFT@2013-06-26 | LXFT | 0.778% | 13.2% | 76 |
| PTCT@2013-06-20 | PTCT | 0.455% | 7.7% | 103 |
| DFNS@2020-03-23 | IRNT | -0.409% | -6.9% | 34 |
| HGSI@2004-01-02 | HGSI | 0.405% | 6.9% | 16 |
| ASPS@2009-08-10 | ASPS | -0.376% | -6.4% | 240 |
| ENDP@2004-01-02 | ENDP | 0.361% | 6.1% | 96 |
| CLVS@2011-11-16 | CLVS | 0.349% | 5.9% | 219 |
| XNPT@2005-06-02 | XNPT | 0.323% | 5.5% | 43 |
| PVTL@2018-04-20 |  | 0.321% | 5.4% | 43 |
| MJES@2005-01-26 | PTE | -0.275% | -4.7% | 83 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-01-07 | LXFT@2013-06-26 | LXFT | 0.09519 | 82.0% | 7.8011% | 13.2% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | 0.04390 | 97.6% | 4.2864% | 7.3% |  |
| 2016-04-15 | PTCT@2013-06-20 | PTCT | 0.07580 | 43.2% | 3.2729% | 5.6% |  |
| 2019-08-15 | PVTL@2018-04-20 | PVTL | 0.04518 | 68.7% | 3.1028% | 5.3% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.02076 | 146.0% | 3.0317% | 5.1% |  |
| 2016-06-27 | HTWR@2009-02-25 | HTWR | 0.02340 | 92.8% | 2.1702% | 3.7% |  |
| 2015-01-13 | ECOM@2013-05-23 | ECOM | -0.03845 | -53.5% | 2.0582% | 3.5% |  |
| 2019-01-07 | ENDP@2004-01-02 | ENDP | 0.15901 | 10.2% | 1.6245% | 2.8% |  |
| 2021-12-16 | DFNS@2020-03-23 | IRNT | 0.05139 | -31.5% | -1.6174% | -2.7% |  |
| 2020-12-07 | KODK@2013-11-01 | KODK | -0.02658 | 59.9% | -1.5921% | -2.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.01 | 0.08 | 0.08 |

## Trials

Trials in this window, every evaluation counted: **3,992**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
