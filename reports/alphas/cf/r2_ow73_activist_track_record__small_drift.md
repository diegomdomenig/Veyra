# r2_ow73_activist_track_record__small_drift

OW67 first 13D (non-index holder, pct >= 5, no pure deal 13D) by a filer with a point-in-time record: TR = sum AR(k, k + 126) / (n + 3) over its campaigns known 127-882 sessions before, percentile tr among filers with a record; value v (tr - 0.5) 2; less liquid half, record of the drift AR(k + 1, k + 126).

Family OW, catalogue idea OW73; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.46** |
| Sharpe, gross, unsmoothed | -0.46 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.44 / -0.49 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.30 / -0.49 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 60% / 58% / 3% |
| rank IC (1 session ahead), mean | 0.0063 |
| IC information ratio, annualised | 0.70 |
| IC t-stat (Newey-West, 10 lags) | 0.75 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 100% |
| event IC (scored names only), mean / t-stat | n/a / n/a |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.83 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.46 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.38 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.38 |
| Sharpe, net, traded one session later | 0.38 |
| Sharpe, net of the cost model ($100M) | 0.10 |
| annual return, net of 5 bps | 3.29% |
| daily turnover | 3.4% |
| cost-model cost a year | 2.87% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.67% / 3.30% |
| beta to the equal-weighted market | -0.04 |
| universe coverage | 49% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.46 | 0.32 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.46 | -0.44 |
| residual Sharpe after momentum and reversal | 0.44 | 0.20 |
| Sharpe, gross, returns clipped at ±30% | 0.30 | 0.15 |
| rank IC x 100 | 0.63 | 0.35 |
| IC t-stat | 0.75 | 0.49 |
| P&L t-stat, gross, unsmoothed | -0.83 | -0.93 |
| Sharpe, gross, best-net half-life | 0.46 | 0.32 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.38 | 0.27 |
| best-net half-life | 60 | 60 |
| style R² | 0.05 | 0.09 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.46 | **0.44** | 0.20 | -0.07 | 0.02 |
| unsmoothed (h0) | -0.46 | -0.49 | 0.18 | -0.13 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.12 | -0.12 | -0.04 | 0.03 | -0.01 | 0.02 | 0.12 | 0.05 | -0.01 | 0.03 | 0.02 | -0.01 | 0.11 | -0.06 | -0.02 | 0.05 | 0.30 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.56 | -0.46 | -3.50% | 0.47% | 3.7% |
| 2 | -0.53 | -0.45 | -3.31% | 0.39% | 3.1% |
| 5 | -0.53 | -0.45 | -3.34% | 0.36% | 2.9% |
| 10 | -0.57 | -0.50 | -3.77% | 0.36% | 2.8% |
| 20 | -0.08 | -0.01 | -0.57% | 0.37% | 2.9% |
| 40 | -0.21 | -0.13 | -1.46% | 0.40% | 3.2% |
| 60 | 0.38 | 0.46 | 3.29% | 0.43% | 3.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.63 | 0.43 | 0.18 | 0.42 | 0.32 | 0.16 | 0.27 | 0.60 | 0.41 | 0.31 | 0.30 | 0.20 | 0.27 | 0.11 | 0.02 | -0.11 | -0.33 | -0.40 | -0.28 | 0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.92 | 0.80 | 0.70 | -0.46 | -0.58 | 0.80 | 0.70 |
| 2023 | -0.48 | 0.17 | 0.12 | -0.52 | -0.59 | 0.17 | 0.12 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.46

- Top 1% of name-days: 60% of the gross P&L (58% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe 0.30 (return a year 2.26% against 3.90%).
- Against the market: long side 0.67% a year (Sharpe 0.19), short side 3.30% (Sharpe 0.41; positive = its names lagged the market); long share 17%. Raw: long 1.71%, short 2.20%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 75% | 2.95% | 0.33 | 0.34 |
| mid | -29% | -1.12% | -0.20 | 0.27 |
| high | 53% | 2.07% | 1.36 | 0.12 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| LPSN@2004-01-02 | LPSN | 4.618% | 118.4% | 314 |
| CNXC@2020-12-01 | CNXC | -4.259% | -109.1% | 365 |
| COUP@2014-03-07 | QUOT | -1.969% | -50.5% | 104 |
| VIVO@2004-01-02 |  | 1.192% | 30.5% | 272 |
| NGVT@2016-05-16 | NGVT | -0.773% | -19.8% | 365 |
| ALKS@2004-01-02 | ALKS | 0.486% | 12.5% | 365 |
| MRCY@2004-01-02 | MRCY | 0.446% | 11.4% | 365 |
| ABG@2004-01-02 | ABG | 0.342% | 8.8% | 365 |
| PRAA@2004-01-02 | PRAA | 0.310% | 7.9% | 365 |
| GSHT@2017-03-24 | VRRM | -0.276% | -7.1% | 365 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-16 | LPSN@2004-01-02 | LPSN | -0.10630 | -57.7% | 6.1362% | 79.1% |  |
| 2023-11-14 | CNXC@2020-12-01 | CNXC | -0.43451 | 7.2% | -3.1130% | -40.1% |  |
| 2022-08-09 | LPSN@2004-01-02 | LPSN | -0.11894 | -21.8% | 2.5985% | 33.5% |  |
| 2023-02-01 | LPSN@2004-01-02 | LPSN | -0.09978 | 22.0% | -2.1923% | -28.3% |  |
| 2022-11-08 | LPSN@2004-01-02 | LPSN | -0.09053 | 24.2% | -2.1916% | -28.3% |  |
| 2023-11-02 | CNXC@2020-12-01 | CNXC | -0.42632 | 5.0% | -2.1200% | -27.3% |  |
| 2023-03-03 | LPSN@2004-01-02 | LPSN | -0.10630 | 19.4% | -2.0642% | -26.6% |  |
| 2023-10-27 | CNXC@2020-12-01 | CNXC | -0.42190 | -4.1% | 1.7279% | 22.3% |  |
| 2023-12-04 | CNXC@2020-12-01 | CNXC | -0.45564 | 3.7% | -1.6774% | -21.6% |  |
| 2023-02-28 | LPSN@2004-01-02 | LPSN | -0.10861 | -14.3% | 1.5542% | 20.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.46

- Top 1% of name-days: 127% of the gross P&L (58% of the absolute contributions); top 10 names: 128%.
- Returns clipped at ±30%: gross Sharpe -0.49 (return a year -3.05% against -2.91%).
- Against the market: long side -1.98% a year (Sharpe -0.54), short side -0.93% (Sharpe -0.16; positive = its names lagged the market); long share 68%. Raw: long -4.18%, short 1.27%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -49% | 1.42% | 0.20 | 0.22 |
| mid | 200% | -5.83% | -1.09 | 0.18 |
| high | -52% | 1.50% | 1.14 | 0.08 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ENV@2010-07-29 | ENV | -3.940% | 135.4% | 245 |
| CNXC@2020-12-01 | CNXC | -3.746% | 128.7% | 245 |
| LPSN@2004-01-02 | LPSN | 3.353% | -115.2% | 194 |
| COUP@2014-03-07 | QUOT | -2.263% | 77.7% | 104 |
| VIVO@2004-01-02 | VIVO | 1.380% | -47.4% | 194 |
| MCFT@2015-07-17 | MCFT | 1.128% | -38.7% | 145 |
| PRAA@2004-01-02 | PRAA | 1.006% | -34.6% | 245 |
| MRCY@2004-01-02 | MRCY | -0.728% | 25.0% | 245 |
| NVRO@2014-11-06 | NVRO | 0.576% | -19.8% | 245 |
| GSHT@2017-03-24 | VRRM | -0.490% | 16.8% | 245 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-08-09 | LPSN@2004-01-02 | LPSN | -0.15824 | -21.8% | 3.4571% | -59.7% |  |
| 2023-11-14 | CNXC@2020-12-01 | CNXC | -0.43612 | 7.2% | -3.1246% | 54.0% |  |
| 2023-11-02 | CNXC@2020-12-01 | CNXC | -0.42668 | 5.0% | -2.1218% | 36.7% |  |
| 2022-08-26 | LPSN@2004-01-02 | LPSN | -0.18508 | -10.4% | 1.9255% | -33.3% |  |
| 2022-07-20 | LPSN@2004-01-02 | LPSN | -0.15979 | 11.3% | -1.8130% | 31.3% |  |
| 2023-10-27 | CNXC@2020-12-01 | CNXC | -0.42243 | -4.1% | 1.7301% | -29.9% |  |
| 2023-12-04 | CNXC@2020-12-01 | CNXC | -0.45829 | 3.7% | -1.6871% | 29.2% |  |
| 2022-08-19 | LPSN@2004-01-02 | LPSN | -0.18692 | -9.0% | 1.6814% | -29.1% |  |
| 2022-03-16 | LPSN@2004-01-02 | LPSN | -0.10032 | 15.8% | -1.5841% | 27.4% |  |
| 2022-08-03 | LPSN@2004-01-02 | LPSN | -0.15785 | 9.9% | -1.5619% | 27.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.38 | 0.67 | 0.70 |

## Trials

Trials in this window, every evaluation counted: **4,740**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
