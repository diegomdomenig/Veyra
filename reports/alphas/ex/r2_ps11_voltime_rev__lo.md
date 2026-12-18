# r2_ps11_voltime_rev__lo

PS11 main only after light volume (av_5 < -0.5), neutral elsewhere.

Family PS, catalogue idea PS11; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.77** |
| Sharpe, gross, unsmoothed | 0.67 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.55 / 0.39 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.74 / 0.64 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 143% / 49% / -2% |
| rank IC (1 session ahead), mean | -0.0001 |
| IC information ratio, annualised | -0.03 |
| IC t-stat (Newey-West, 10 lags) | -0.11 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0027 / -1.09 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.10 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.77 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.13 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.13 |
| Sharpe, net, traded one session later | 0.07 |
| Sharpe, net of the cost model ($100M) | -3.67 |
| annual return, net of 5 bps | 0.69% |
| daily turnover | 24.7% |
| cost-model cost a year | 23.11% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 3.16% / 0.88% |
| beta to the equal-weighted market | 0.05 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.86.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.77 | 0.85 |
| best-gross half-life | 5 | 2 |
| Sharpe, gross, unsmoothed | 0.67 | 0.61 |
| residual Sharpe after momentum and reversal | 0.55 | 0.60 |
| Sharpe, gross, returns clipped at ±30% | 0.74 | 0.77 |
| rank IC x 100 | -0.01 | -0.03 |
| IC t-stat | -0.11 | -0.63 |
| P&L t-stat, gross, unsmoothed | 2.10 | 1.95 |
| Sharpe, gross, best-net half-life | 0.77 | 0.82 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.13 | 0.32 |
| best-net half-life | 5 | 5 |
| style R² | 0.12 | 0.20 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.77 | **0.55** | -0.05 | 0.49 | 0.12 |
| unsmoothed (h0) | 0.67 | 0.39 | 0.04 | 0.85 | 0.15 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.18 | 0.18 | 0.13 | -0.07 | 0.03 | 0.10 | -0.02 | -0.31 | 0.01 | -0.08 | 0.07 | 0.06 | -0.02 | 0.02 | -0.00 | 0.12 | -0.16 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.09 | 0.67 | -9.02% | 14.27% | 113.3% |
| 2 | -0.14 | 0.76 | -0.94% | 5.68% | 45.1% |
| 5 | 0.13 | 0.77 | 0.69% | 3.11% | 24.7% |
| 10 | 0.10 | 0.60 | 0.43% | 1.91% | 15.2% |
| 20 | -0.08 | 0.31 | -0.31% | 1.22% | 9.7% |
| 40 | -0.23 | 0.10 | -0.77% | 0.88% | 6.9% |
| 60 | -0.33 | -0.02 | -1.10% | 0.77% | 6.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.01 | -0.09 | -0.05 | -0.04 | -0.02 | -0.07 | -0.01 | -0.03 | -0.09 | 0.03 | -0.05 | -0.07 | -0.07 | -0.10 | 0.03 | -0.01 | -0.00 | 0.02 | 0.00 | -0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.24 | 1.19 | 0.35 | -0.13 | -2.61 | 1.19 | 0.35 |
| 2013 | -0.02 | -0.71 | -1.85 | 0.19 | -2.73 | -0.71 | -1.85 |
| 2014 | -0.03 | 2.53 | 1.71 | 0.18 | -1.84 | 2.53 | 1.71 |
| 2015 | -0.16 | -0.25 | -0.95 | -0.30 | -2.26 | -0.25 | -0.95 |
| 2016 | -0.14 | 0.09 | -0.48 | 0.16 | -1.45 | 0.09 | -0.48 |
| 2017 | -0.01 | 0.25 | -0.54 | 0.06 | -2.21 | 0.25 | -0.54 |
| 2018 | 0.09 | 1.07 | 0.40 | 1.19 | -0.81 | 1.07 | 0.40 |
| 2019 | -0.09 | 0.92 | 0.22 | 0.56 | -1.13 | 0.92 | 0.22 |
| 2020 | 0.22 | 1.33 | 0.91 | 1.64 | 0.58 | 1.33 | 0.91 |
| 2021 | 0.33 | 0.95 | 0.47 | 2.00 | 0.51 | 0.95 | 0.47 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.77

- Top 1% of name-days: 143% of the gross P&L (49% of the absolute contributions); top 10 names: -2%.
- Returns clipped at ±30%: gross Sharpe 0.74 (return a year 3.57% against 4.04%).
- Against the market: long side 3.16% a year (Sharpe 0.58), short side 0.88% (Sharpe 0.19; positive = its names lagged the market); long share 78%. Raw: long 11.02%, short -6.98%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 1% | 0.02% | 0.01 | 0.43 |
| mid | 68% | 2.74% | 0.93 | 0.35 |
| high | 32% | 1.28% | 0.54 | 0.22 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| APT@2004-01-02 | APT | 0.282% | 7.0% | 293 |
| NABI@2004-01-02 | VXRT | -0.280% | -6.9% | 283 |
| DFNS@2020-03-23 | IRNT | -0.270% | -6.7% | 35 |
| AVII@2004-01-02 | SRPT | -0.231% | -5.7% | 2270 |
| LAKE@2004-01-02 | LAKE | -0.224% | -5.5% | 452 |
| OCN@2004-01-02 | OCN | 0.221% | 5.5% | 837 |
| GDP@2004-01-02 | GDP | 0.209% | 5.2% | 755 |
| DNJR@2018-03-20 | BTBT | 0.199% | 4.9% | 190 |
| HGSI@2004-01-02 |  | 0.194% | 4.8% | 170 |
| ZFGN@2014-06-19 | ZFGN | -0.180% | -4.5% | 232 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-01-20 | ZFGN@2014-06-19 | ZFGN | -0.04374 | 78.6% | -3.4399% | -8.5% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | 0.02000 | 97.6% | 1.9529% | 4.8% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | 0.02068 | 92.5% | 1.9126% | 4.7% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.01728 | 109.7% | 1.8960% | 4.7% |  |
| 2020-06-10 | LAKE@2004-01-02 | LAKE | -0.07533 | 20.4% | -1.5377% | -3.8% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | 0.01750 | 83.0% | 1.4519% | 3.6% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00813 | 168.1% | -1.3660% | -3.4% |  |
| 2021-12-16 | DFNS@2020-03-23 | IRNT | 0.04031 | -31.5% | -1.2686% | -3.1% |  |
| 2014-11-28 | GDP@2004-01-02 | GDP | -0.03671 | -34.2% | 1.2570% | 3.1% |  |
| 2020-09-09 | ITCI@2014-01-31 | ITCI | 0.01710 | 72.9% | 1.2464% | 3.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.67

- Top 1% of name-days: 63% of the gross P&L (14% of the absolute contributions); top 10 names: 21%.
- Returns clipped at ±30%: gross Sharpe 0.64 (return a year 4.97% against 5.50%).
- Against the market: long side 6.35% a year (Sharpe 0.79), short side -0.82% (Sharpe -0.12; positive = its names lagged the market); long share 115%. Raw: long 14.29%, short -8.79%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 14% | 0.78% | 0.13 | 0.42 |
| mid | 58% | 3.18% | 0.63 | 0.35 |
| high | 28% | 1.55% | 0.39 | 0.22 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| LXFT@2013-06-26 | LXFT | 0.721% | 13.1% | 67 |
| TKMR@2010-11-15 | ABUS | 0.353% | 6.4% | 128 |
| ASPS@2009-08-10 | ASPS | -0.344% | -6.2% | 235 |
| PTCT@2013-06-20 | PTCT | 0.329% | 6.0% | 93 |
| PVTL@2018-04-20 |  | 0.312% | 5.7% | 40 |
| BCEI@2011-12-15 | BCEI | 0.308% | 5.6% | 36 |
| MB@2015-06-19 | MB | 0.275% | 5.0% | 29 |
| NVGS@2013-11-21 | NVGS | -0.268% | -4.9% | 72 |
| LJPC@2004-01-02 | LJPC | -0.267% | -4.9% | 74 |
| VERI@2017-05-12 | VERI | -0.265% | -4.8% | 51 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-01-07 | LXFT@2013-06-26 | LXFT | 0.08868 | 82.0% | 7.2678% | 13.2% |  |
| 2019-01-07 | LJPC@2004-01-02 | LJPC | 0.08993 | -50.2% | -4.5135% | -8.2% |  |
| 2019-08-15 | PVTL@2018-04-20 | PVTL | 0.04225 | 68.7% | 2.9013% | 5.3% |  |
| 2018-12-24 | MB@2015-06-19 | MB | 0.04025 | 65.0% | 2.6148% | 4.8% |  |
| 2016-04-15 | PTCT@2013-06-20 | PTCT | 0.05417 | 43.2% | 2.3388% | 4.3% |  |
| 2020-09-14 | NABI@2004-01-02 | VXRT | -0.04442 | 46.8% | -2.0785% | -3.8% |  |
| 2014-09-19 | ESI@2004-01-02 | ESI | 0.05501 | -35.3% | -1.9416% | -3.5% |  |
| 2020-05-18 | DB@2004-01-02 | DB | 0.18023 | 10.7% | 1.9311% | 3.5% |  |
| 2020-05-18 | TCBI@2004-01-02 | TCBI | -0.12028 | 15.8% | -1.8999% | -3.5% |  |
| 2017-07-13 | NVGS@2013-11-21 | NVGS | -0.05159 | 35.9% | -1.8512% | -3.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.08 | 0.06 | 0.03 |

## Trials

Trials in this window, every evaluation counted: **8,864**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
