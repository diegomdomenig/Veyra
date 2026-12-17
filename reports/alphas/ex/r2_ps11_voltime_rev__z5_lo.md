# r2_ps11_voltime_rev__z5_lo

-Z_5 to t-1 only after light volume (av_5 < -0.5) (control).

Family PS, catalogue idea PS11; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.75** |
| Sharpe, gross, unsmoothed | 0.67 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.51 / 0.43 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.74 / 0.64 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 123% / 49% / 9% |
| rank IC (1 session ahead), mean | 0.0001 |
| IC information ratio, annualised | 0.08 |
| IC t-stat (Newey-West, 10 lags) | 0.27 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0000 / -0.01 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.17 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.64 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.08 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.05 |
| Sharpe, net, traded one session later | -0.02 |
| Sharpe, net of the cost model ($100M) | -2.67 |
| annual return, net of 5 bps | 0.35% |
| daily turnover | 16.6% |
| cost-model cost a year | 13.64% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.00% / 0.69% |
| beta to the equal-weighted market | 0.05 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.75 | 0.80 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.67 | 0.64 |
| residual Sharpe after momentum and reversal | 0.51 | 0.55 |
| Sharpe, gross, returns clipped at ±30% | 0.74 | 0.72 |
| rank IC x 100 | 0.01 | 0.02 |
| IC t-stat | 0.27 | 0.43 |
| P&L t-stat, gross, unsmoothed | 2.17 | 2.01 |
| Sharpe, gross, best-net half-life | 0.64 | 0.69 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.08 | 0.25 |
| best-net half-life | 10 | 10 |
| style R² | 0.15 | 0.24 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.75 | **0.51** | -0.06 | 0.56 | 0.17 |
| unsmoothed (h0) | 0.67 | 0.43 | -0.01 | 0.84 | 0.14 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.22 | 0.22 | 0.13 | -0.10 | 0.04 | 0.10 | -0.07 | -0.33 | -0.03 | -0.10 | 0.04 | 0.07 | -0.00 | 0.02 | -0.03 | 0.15 | -0.23 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.18 | 0.67 | -10.13% | 15.61% | 123.9% |
| 2 | -0.26 | 0.72 | -1.73% | 6.27% | 49.7% |
| 5 | 0.05 | 0.75 | 0.24% | 3.41% | 27.0% |
| 10 | 0.08 | 0.64 | 0.35% | 2.09% | 16.6% |
| 20 | -0.09 | 0.36 | -0.33% | 1.33% | 10.6% |
| 40 | -0.27 | 0.12 | -0.85% | 0.96% | 7.6% |
| 60 | -0.33 | 0.02 | -1.03% | 0.85% | 6.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.01 | -0.04 | -0.03 | -0.07 | -0.03 | -0.08 | -0.05 | 0.03 | -0.05 | 0.01 | -0.03 | -0.03 | -0.06 | -0.06 | -0.04 | 0.00 | 0.06 | -0.02 | -0.03 | 0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.05 | 0.29 | -0.66 | -0.43 | -2.64 | -0.05 | -0.84 |
| 2013 | 0.11 | -0.46 | -1.71 | 0.52 | -2.14 | -1.53 | -2.51 |
| 2014 | 0.03 | 2.23 | 1.37 | -0.20 | -2.38 | 2.17 | 1.49 |
| 2015 | -0.15 | 0.59 | -0.20 | -0.23 | -2.41 | 0.25 | -0.36 |
| 2016 | -0.01 | 0.34 | -0.22 | 0.97 | -0.74 | 0.10 | -0.39 |
| 2017 | -0.20 | -0.37 | -1.35 | 0.98 | -1.51 | -0.27 | -1.02 |
| 2018 | 0.14 | 1.01 | 0.17 | 1.12 | -1.09 | 1.34 | 0.71 |
| 2019 | -0.01 | 0.89 | 0.11 | -0.16 | -1.84 | 1.15 | 0.57 |
| 2020 | 0.06 | 1.37 | 0.91 | 2.05 | 0.90 | 1.21 | 0.83 |
| 2021 | 0.22 | 0.99 | 0.47 | 1.21 | -0.43 | 0.94 | 0.53 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.75

- Top 1% of name-days: 123% of the gross P&L (49% of the absolute contributions); top 10 names: 9%.
- Returns clipped at ±30%: gross Sharpe 0.74 (return a year 3.44% against 3.90%).
- Against the market: long side 3.15% a year (Sharpe 0.60), short side 0.76% (Sharpe 0.17; positive = its names lagged the market); long share 81%. Raw: long 10.99%, short -7.09%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 15% | 0.60% | 0.16 | 0.43 |
| mid | 58% | 2.24% | 0.76 | 0.35 |
| high | 27% | 1.06% | 0.46 | 0.22 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| LAKE@2004-01-02 | LAKE | -0.241% | -6.2% | 431 |
| DFNS@2020-03-23 | IRNT | -0.241% | -6.2% | 35 |
| HGSI@2004-01-02 |  | 0.237% | 6.1% | 170 |
| APT@2004-01-02 | APT | 0.231% | 5.9% | 293 |
| LXFT@2013-06-26 |  | 0.213% | 5.4% | 1125 |
| ZFGN@2014-06-19 | ZFGN | -0.207% | -5.3% | 232 |
| OCN@2004-01-02 | OCN | 0.190% | 4.9% | 837 |
| DNJR@2018-03-20 | BTBT | 0.189% | 4.8% | 190 |
| NABI@2004-01-02 | VXRT | -0.188% | -4.8% | 283 |
| APPY@2007-08-28 | RIOT | 0.183% | 4.7% | 340 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-01-20 | ZFGN@2014-06-19 | ZFGN | -0.04977 | 78.6% | -3.9145% | -10.0% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | 0.02362 | 97.6% | 2.3058% | 5.9% |  |
| 2019-01-07 | LXFT@2013-06-26 | LXFT | 0.02581 | 82.0% | 2.1153% | 5.4% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.01599 | 109.7% | 1.7541% | 4.5% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | 0.01859 | 83.0% | 1.5424% | 4.0% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00859 | 168.1% | -1.4441% | -3.7% |  |
| 2020-06-10 | LAKE@2004-01-02 | LAKE | -0.06631 | 20.4% | -1.3535% | -3.5% |  |
| 2021-12-16 | DFNS@2020-03-23 | IRNT | 0.03999 | -31.5% | -1.2584% | -3.2% |  |
| 2016-04-07 | RLYP@2013-11-15 | RLYP | 0.01685 | 67.6% | 1.1394% | 2.9% |  |
| 2014-05-30 | BLOX@2012-04-20 | BLOX | -0.02762 | -36.8% | 1.0177% | 2.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.67

- Top 1% of name-days: 79% of the gross P&L (13% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 0.64 (return a year 5.04% against 5.72%).
- Against the market: long side 6.51% a year (Sharpe 0.81), short side -0.78% (Sharpe -0.12; positive = its names lagged the market); long share 114%. Raw: long 14.23%, short -8.50%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 41% | 2.37% | 0.39 | 0.42 |
| mid | 25% | 1.40% | 0.27 | 0.36 |
| high | 34% | 1.95% | 0.49 | 0.22 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| LXFT@2013-06-26 | LXFT | 0.830% | 14.5% | 71 |
| LJPC@2004-01-02 | LJPC | -0.608% | -10.6% | 74 |
| ASPS@2009-08-10 | ASPS | -0.456% | -8.0% | 234 |
| TKMR@2010-11-15 | ABUS | 0.397% | 6.9% | 128 |
| PTCT@2013-06-20 | PTCT | 0.385% | 6.7% | 91 |
| BCEI@2011-12-15 | BCEI | 0.352% | 6.1% | 37 |
| VERI@2017-05-12 | VERI | -0.345% | -6.0% | 51 |
| FSLR@2006-11-17 | FSLR | -0.325% | -5.7% | 125 |
| LTHM@2018-10-11 | LTHM | 0.291% | 5.1% | 56 |
| LAKE@2004-01-02 | LAKE | -0.291% | -5.1% | 163 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-01-07 | LXFT@2013-06-26 | LXFT | 0.09532 | 82.0% | 7.8120% | 13.7% |  |
| 2019-01-07 | LJPC@2004-01-02 | LJPC | 0.06502 | -50.2% | -3.2635% | -5.7% |  |
| 2016-04-07 | RLYP@2013-11-15 | RLYP | 0.04498 | 67.6% | 3.0411% | 5.3% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | -0.02981 | 92.5% | -2.7572% | -4.8% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | 0.02576 | 97.6% | 2.5153% | 4.4% |  |
| 2019-08-15 | PVTL@2018-04-20 | PVTL | 0.03650 | 68.7% | 2.5064% | 4.4% |  |
| 2013-04-09 | FSLR@2006-11-17 | FSLR | -0.05316 | 45.5% | -2.4199% | -4.2% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.01506 | 146.0% | 2.1990% | 3.8% |  |
| 2016-04-15 | PTCT@2013-06-20 | PTCT | 0.04909 | 43.2% | 2.1194% | 3.7% |  |
| 2019-11-12 | SLDB@2018-01-26 | SLDB | 0.02719 | -74.4% | -2.0217% | -3.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.02 | 0.07 | 0.01 |

## Trials

Trials in this window, every evaluation counted: **4,244**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
