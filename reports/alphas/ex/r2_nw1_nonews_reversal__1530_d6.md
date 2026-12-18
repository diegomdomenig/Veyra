# r2_nw1_nonews_reversal__1530_d6

[1530] minus (z1530[t] + sum of z over t-5 .. t-1), t-5 .. t-1 NONEWS and no article known by 15:30 of t.

Family NW, catalogue idea NW1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.14** |
| Sharpe, gross, unsmoothed | 1.14 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.84 / 0.84 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.19 / 1.19 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 45% / 15% / 1% |
| rank IC (1 session ahead), mean | 0.0030 |
| IC information ratio, annualised | 0.97 |
| IC t-stat (Newey-West, 10 lags) | 2.71 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0045 / 2.62 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.93 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.91 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.32 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.42 |
| Sharpe, net, traded one session later | 0.20 |
| Sharpe, net of the cost model ($100M) | -0.56 |
| annual return, net of 5 bps | 0.89% |
| daily turnover | 11.3% |
| cost-model cost a year | 3.91% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.37% / 1.20% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.14 | 0.87 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.14 | 0.87 |
| residual Sharpe after momentum and reversal | 0.84 | 0.61 |
| Sharpe, gross, returns clipped at ±30% | 1.19 | 0.90 |
| rank IC x 100 | 0.30 | 0.35 |
| IC t-stat | 2.71 | 2.55 |
| P&L t-stat, gross, unsmoothed | 2.93 | 2.37 |
| Sharpe, gross, best-net half-life | 0.91 | 0.62 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.32 | 0.18 |
| best-net half-life | 20 | 20 |
| style R² | 0.47 | 0.45 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.14 | **0.84** | 0.08 | 0.84 | 0.73 |
| unsmoothed (h0) | 1.14 | 0.84 | 0.08 | 0.84 | 0.73 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.30 | 0.32 | 0.04 | -0.09 | 0.04 | 0.23 | -0.31 | -0.51 | -0.10 | -0.26 | 0.18 | 0.27 | 0.17 | 0.21 | -0.04 | 0.47 | -0.30 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.42 | 1.14 | -5.18% | 9.09% | 72.2% |
| 2 | -0.35 | 1.08 | -1.14% | 4.43% | 35.2% |
| 5 | 0.02 | 1.06 | 0.07% | 2.85% | 22.6% |
| 10 | 0.26 | 1.05 | 0.73% | 2.00% | 15.9% |
| 20 | 0.32 | 0.91 | 0.89% | 1.43% | 11.3% |
| 40 | 0.23 | 0.68 | 0.68% | 1.06% | 8.4% |
| 60 | 0.14 | 0.52 | 0.42% | 0.92% | 7.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.30 | 0.10 | 0.05 | -0.01 | -0.12 | -0.08 | 0.01 | 0.05 | 0.10 | 0.04 | 0.11 | 0.11 | 0.10 | 0.08 | -0.01 | -0.02 | -0.07 | -0.06 | -0.02 | -0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.43 | 2.70 | -1.85 | 2.70 | -1.85 | 2.52 | 1.68 |
| 2013 | 0.60 | 3.37 | -2.02 | 3.37 | -2.02 | 0.58 | -0.36 |
| 2014 | 0.13 | 0.04 | -3.15 | 0.04 | -3.15 | -0.01 | -0.57 |
| 2015 | 0.24 | 0.85 | -2.21 | 0.85 | -2.21 | -0.50 | -1.02 |
| 2016 | 0.22 | 0.68 | -2.31 | 0.68 | -2.31 | 1.29 | 0.61 |
| 2017 | 0.64 | 1.48 | -2.57 | 1.48 | -2.57 | 1.68 | 0.90 |
| 2018 | 0.04 | 0.40 | -3.71 | 0.40 | -3.71 | 0.13 | -0.61 |
| 2019 | -0.13 | -0.27 | -3.61 | -0.27 | -3.61 | 1.96 | 1.20 |
| 2020 | 0.57 | 2.34 | 1.04 | 2.34 | 1.04 | 1.01 | 0.65 |
| 2021 | 0.27 | 0.87 | -1.19 | 0.87 | -1.19 | 1.55 | 1.01 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.14

- Top 1% of name-days: 45% of the gross P&L (15% of the absolute contributions); top 10 names: 1%.
- Returns clipped at ±30%: gross Sharpe 1.19 (return a year 4.29% against 4.16%).
- Against the market: long side 2.34% a year (Sharpe 1.16), short side 1.83% (Sharpe 0.70; positive = its names lagged the market); long share 56%. Raw: long 10.22%, short -6.06%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 37% | 1.52% | 0.86 | 0.42 |
| mid | 39% | 1.62% | 0.86 | 0.36 |
| high | 24% | 1.02% | 0.96 | 0.21 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ATKR@2016-06-10 | ATKR | -0.087% | -2.1% | 790 |
| PRFT@2004-01-02 | PRFT | 0.071% | 1.7% | 367 |
| CWEI@2004-01-02 |  | -0.057% | -1.4% | 984 |
| HOLI@2008-08-01 | HOLI | 0.048% | 1.2% | 1811 |
| ARVN@2018-09-27 | ARVN | -0.048% | -1.1% | 282 |
| EXTN@2015-11-04 | EXTN | -0.047% | -1.1% | 599 |
| ECPG@2004-01-02 | ECPG | 0.045% | 1.1% | 1956 |
| ABD@2005-08-17 | ACCO | 0.044% | 1.1% | 1852 |
| FOE@2004-01-02 | FOE | 0.041% | 1.0% | 1708 |
| SSW@2005-08-09 | ATCO | 0.040% | 1.0% | 1612 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | PRFT@2004-01-02 | PRFT | 0.01962 | 37.9% | 0.7439% | 1.8% |  |
| 2020-03-18 | ATKR@2016-06-10 | ATKR | 0.01577 | -40.8% | -0.6434% | -1.5% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00401 | 95.1% | -0.3810% | -0.9% |  |
| 2020-03-17 | WVE@2015-11-11 | WVE | -0.00716 | 52.8% | -0.3779% | -0.9% |  |
| 2020-03-13 | EXTN@2015-11-04 | EXTN | -0.00670 | 55.7% | -0.3733% | -0.9% |  |
| 2020-03-18 | PLXS@2004-01-02 | PLXS | 0.01622 | -21.3% | -0.3460% | -0.8% |  |
| 2020-03-18 | MTRX@2004-01-02 | MTRX | -0.00863 | -38.7% | 0.3339% | 0.8% |  |
| 2020-03-18 | MOG.A@2004-01-02 | MOG.A | 0.01521 | -20.9% | -0.3171% | -0.8% |  |
| 2020-03-24 | NVRO@2014-11-06 | NVRO | 0.01444 | 21.0% | 0.3030% | 0.7% |  |
| 2020-03-18 | VSTO@2015-02-10 | VSTO | -0.01310 | -22.8% | 0.2985% | 0.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.23 | 0.22 | 0.47 |

## Trials

Trials in this window, every evaluation counted: **16,858**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
