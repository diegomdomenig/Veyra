# r2_ps11_voltime_rev__z5_lo

-Z_5 to t-1 only after light volume (av_5 < -0.5) (control).

Family PS, catalogue idea PS11; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.79** |
| Sharpe, gross, unsmoothed | 0.71 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.52 / 0.45 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.83 / 0.66 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 128% / 56% / 6% |
| rank IC (1 session ahead), mean | 0.0001 |
| IC information ratio, annualised | 0.08 |
| IC t-stat (Newey-West, 10 lags) | 0.26 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0005 / -0.19 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.22 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.76 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.06 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.19 |
| Sharpe, net, traded one session later | -0.08 |
| Sharpe, net of the cost model ($100M) | -4.40 |
| annual return, net of 5 bps | 0.31% |
| daily turnover | 27.0% |
| cost-model cost a year | 26.63% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 3.12% / 0.87% |
| beta to the equal-weighted market | 0.05 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.86.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.79 | 0.87 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.71 | 0.70 |
| residual Sharpe after momentum and reversal | 0.52 | 0.60 |
| Sharpe, gross, returns clipped at ±30% | 0.83 | 0.81 |
| rank IC x 100 | 0.01 | 0.02 |
| IC t-stat | 0.26 | 0.32 |
| P&L t-stat, gross, unsmoothed | 2.22 | 2.15 |
| Sharpe, gross, best-net half-life | 0.76 | 0.83 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.06 | 0.26 |
| best-net half-life | 5 | 5 |
| style R² | 0.14 | 0.22 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.79 | **0.52** | -0.04 | 0.76 | 0.18 |
| unsmoothed (h0) | 0.71 | 0.45 | 0.01 | 0.83 | 0.13 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.18 | 0.17 | 0.12 | -0.07 | 0.03 | 0.08 | -0.03 | -0.34 | -0.01 | -0.07 | 0.05 | 0.06 | 0.00 | 0.02 | -0.02 | 0.14 | -0.26 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.16 | 0.71 | -9.87% | 15.60% | 123.8% |
| 2 | -0.19 | 0.79 | -1.27% | 6.27% | 49.7% |
| 5 | 0.06 | 0.76 | 0.31% | 3.41% | 27.0% |
| 10 | 0.06 | 0.61 | 0.23% | 2.09% | 16.6% |
| 20 | -0.13 | 0.32 | -0.45% | 1.33% | 10.5% |
| 40 | -0.27 | 0.11 | -0.86% | 0.95% | 7.6% |
| 60 | -0.34 | 0.02 | -1.04% | 0.84% | 6.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.01 | -0.04 | -0.06 | -0.06 | -0.03 | -0.06 | -0.09 | 0.01 | -0.04 | -0.01 | -0.05 | -0.03 | -0.05 | -0.12 | -0.07 | -0.01 | 0.03 | -0.00 | -0.06 | 0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.04 | 0.54 | -0.73 | 0.14 | -2.08 | 0.70 | -0.30 |
| 2013 | 0.05 | 0.11 | -1.61 | -0.17 | -2.88 | -0.70 | -1.95 |
| 2014 | 0.03 | 2.19 | 1.00 | 0.33 | -1.86 | 2.83 | 1.95 |
| 2015 | -0.26 | 0.85 | -0.30 | -0.40 | -2.52 | 0.47 | -0.31 |
| 2016 | 0.01 | 0.24 | -0.47 | 1.04 | -0.80 | 0.25 | -0.30 |
| 2017 | -0.24 | -0.26 | -1.77 | 0.94 | -1.56 | -0.35 | -1.31 |
| 2018 | 0.21 | 0.89 | -0.33 | 1.35 | -0.89 | 1.13 | 0.31 |
| 2019 | -0.06 | 0.27 | -0.79 | -0.14 | -1.85 | 0.75 | -0.04 |
| 2020 | 0.13 | 1.53 | 0.90 | 1.94 | 0.79 | 1.26 | 0.80 |
| 2021 | 0.30 | 1.19 | 0.38 | 1.20 | -0.41 | 0.94 | 0.42 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.79

- Top 1% of name-days: 128% of the gross P&L (56% of the absolute contributions); top 10 names: 6%.
- Returns clipped at ±30%: gross Sharpe 0.83 (return a year 4.87% against 5.24%).
- Against the market: long side 4.24% a year (Sharpe 0.67), short side 1.03% (Sharpe 0.18; positive = its names lagged the market); long share 80%. Raw: long 12.10%, short -6.86%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 30% | 1.55% | 0.33 | 0.43 |
| mid | 54% | 2.85% | 0.76 | 0.36 |
| high | 16% | 0.83% | 0.28 | 0.22 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ZFGN@2014-06-19 | ZFGN | -0.456% | -8.7% | 232 |
| LXFT@2013-06-26 |  | 0.390% | 7.4% | 986 |
| LAKE@2004-01-02 | LAKE | -0.357% | -6.8% | 452 |
| HGSI@2004-01-02 |  | 0.322% | 6.2% | 170 |
| LJPC@2004-01-02 | LJPC | -0.316% | -6.0% | 652 |
| BCEI@2011-12-15 |  | 0.268% | 5.1% | 1246 |
| DFNS@2020-03-23 | IRNT | -0.238% | -4.5% | 35 |
| OCN@2004-01-02 | OCN | 0.234% | 4.5% | 837 |
| INSY@2013-05-02 | INSY | 0.233% | 4.5% | 1114 |
| APPY@2007-08-28 | RIOT | 0.225% | 4.3% | 340 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-01-20 | ZFGN@2014-06-19 | ZFGN | -0.07721 | 78.6% | -6.0726% | -11.6% |  |
| 2019-01-07 | LXFT@2013-06-26 | LXFT | 0.04640 | 82.0% | 3.8029% | 7.3% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | 0.03261 | 97.6% | 3.1837% | 6.1% |  |
| 2020-06-10 | LAKE@2004-01-02 | LAKE | -0.08646 | 20.4% | -1.7647% | -3.4% |  |
| 2020-05-18 | GLNG@2004-01-02 | GLNG | -0.06495 | 26.1% | -1.6922% | -3.2% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | -0.01714 | 92.5% | -1.5850% | -3.0% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.01398 | 109.7% | 1.5331% | 2.9% |  |
| 2016-04-07 | RLYP@2013-11-15 | RLYP | 0.02249 | 67.6% | 1.5208% | 2.9% |  |
| 2014-05-30 | BLOX@2012-04-20 | BLOX | -0.04033 | -36.8% | 1.4859% | 2.8% |  |
| 2016-04-15 | PTCT@2013-06-20 | PTCT | 0.03073 | 43.2% | 1.3266% | 2.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.71

- Top 1% of name-days: 78% of the gross P&L (14% of the absolute contributions); top 10 names: 15%.
- Returns clipped at ±30%: gross Sharpe 0.66 (return a year 5.24% against 5.98%).
- Against the market: long side 6.22% a year (Sharpe 0.78), short side -0.23% (Sharpe -0.03; positive = its names lagged the market); long share 104%. Raw: long 14.18%, short -8.19%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 43% | 2.59% | 0.44 | 0.42 |
| mid | 31% | 1.83% | 0.35 | 0.36 |
| high | 26% | 1.56% | 0.39 | 0.22 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| LXFT@2013-06-26 | LXFT | 0.824% | 13.8% | 67 |
| LJPC@2004-01-02 | LJPC | -0.594% | -9.9% | 74 |
| PTCT@2013-06-20 | PTCT | 0.384% | 6.4% | 93 |
| TKMR@2010-11-15 | ABUS | 0.381% | 6.4% | 128 |
| ASPS@2009-08-10 | ASPS | -0.380% | -6.3% | 235 |
| LTHM@2018-10-11 | LTHM | 0.357% | 6.0% | 55 |
| VERI@2017-05-12 | VERI | -0.340% | -5.7% | 51 |
| LAKE@2004-01-02 | LAKE | -0.323% | -5.4% | 177 |
| CLVS@2011-11-16 | CLVS | 0.305% | 5.1% | 208 |
| BCEI@2011-12-15 | BCEI | 0.302% | 5.0% | 36 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-01-07 | LXFT@2013-06-26 | LXFT | 0.09482 | 82.0% | 7.7714% | 13.0% |  |
| 2019-01-07 | LJPC@2004-01-02 | LJPC | 0.06569 | -50.2% | -3.2971% | -5.5% |  |
| 2016-04-07 | RLYP@2013-11-15 | RLYP | 0.03891 | 67.6% | 2.6309% | 4.4% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | 0.02685 | 97.6% | 2.6217% | 4.4% |  |
| 2019-08-15 | PVTL@2018-04-20 | PVTL | 0.03753 | 68.7% | 2.5770% | 4.3% |  |
| 2013-04-09 | FSLR@2006-11-17 | FSLR | -0.05042 | 45.5% | -2.2953% | -3.8% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | -0.02474 | 92.5% | -2.2878% | -3.8% |  |
| 2016-04-15 | PTCT@2013-06-20 | PTCT | 0.04870 | 43.2% | 2.1029% | 3.5% |  |
| 2019-11-12 | SLDB@2018-01-26 | SLDB | 0.02819 | -74.4% | -2.0963% | -3.5% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.01409 | 146.0% | 2.0576% | 3.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.00 | 0.08 | -0.03 |

## Trials

Trials in this window, every evaluation counted: **10,012**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
