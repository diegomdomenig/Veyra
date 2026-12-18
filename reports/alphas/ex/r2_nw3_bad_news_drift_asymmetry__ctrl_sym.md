# r2_nw3_bad_news_drift_asymmetry__ctrl_sym

Symmetric control: the same events and size with both signs treated alike, x = z[k] (continuation on both sides), gated.

Family NW, catalogue idea NW3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.20** |
| Sharpe, gross, unsmoothed | 0.20 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.44 / 0.44 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.23 / 0.23 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -3% / 15% / -13% |
| rank IC (1 session ahead), mean | 0.0004 |
| IC information ratio, annualised | 0.27 |
| IC t-stat (Newey-West, 10 lags) | 0.83 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0016 / 0.85 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.63 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.06 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.43 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.84 |
| Sharpe, net, traded one session later | -0.49 |
| Sharpe, net of the cost model ($100M) | -0.94 |
| annual return, net of 5 bps | -0.94% |
| daily turnover | 4.4% |
| cost-model cost a year | 1.67% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.34% / 0.26% |
| beta to the equal-weighted market | -0.03 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.20 | 0.35 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.20 | 0.35 |
| residual Sharpe after momentum and reversal | 0.44 | 0.62 |
| Sharpe, gross, returns clipped at ±30% | 0.23 | 0.38 |
| rank IC x 100 | 0.04 | 0.04 |
| IC t-stat | 0.83 | 0.71 |
| P&L t-stat, gross, unsmoothed | 0.63 | 1.08 |
| Sharpe, gross, best-net half-life | -0.06 | -0.08 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.43 | -0.42 |
| best-net half-life | 60 | 60 |
| style R² | 0.23 | 0.22 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.20 | **0.44** | 0.04 | -0.41 | 0.10 |
| unsmoothed (h0) | 0.20 | 0.44 | 0.04 | -0.41 | 0.10 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.27 | -0.27 | -0.09 | 0.13 | -0.06 | -0.08 | 0.35 | 0.04 | 0.15 | 0.20 | -0.15 | -0.15 | -0.05 | -0.10 | 0.10 | 0.23 | -0.49 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.84 | 0.20 | -4.23% | 4.97% | 39.4% |
| 2 | -0.74 | 0.04 | -3.07% | 3.01% | 23.9% |
| 5 | -0.87 | -0.18 | -2.94% | 2.08% | 16.5% |
| 10 | -0.88 | -0.30 | -2.51% | 1.41% | 11.2% |
| 20 | -0.74 | -0.26 | -1.82% | 0.92% | 7.3% |
| 40 | -0.52 | -0.12 | -1.17% | 0.64% | 5.1% |
| 60 | -0.43 | -0.06 | -0.94% | 0.55% | 4.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.04 | 0.03 | 0.02 | -0.00 | -0.01 | -0.01 | 0.04 | 0.04 | 0.01 | -0.02 | -0.04 | -0.03 | 0.00 | -0.01 | 0.02 | -0.01 | 0.00 | -0.04 | 0.01 | -0.00 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.09 | 0.30 | -0.90 | 0.30 | -0.90 | 0.60 | 0.18 |
| 2013 | 0.17 | 0.06 | -1.48 | 0.06 | -1.48 | 0.22 | -0.30 |
| 2014 | -0.48 | -1.86 | -3.36 | -1.86 | -3.36 | -1.17 | -1.56 |
| 2015 | 0.17 | 0.45 | -0.86 | 0.45 | -0.86 | 0.21 | -0.19 |
| 2016 | -0.05 | -1.00 | -2.00 | -1.00 | -2.00 | -1.38 | -1.77 |
| 2017 | -0.05 | 1.29 | 0.22 | 1.29 | 0.22 | 1.81 | 1.41 |
| 2018 | -0.06 | -1.01 | -2.06 | -1.01 | -2.06 | 0.46 | 0.12 |
| 2019 | 0.05 | 0.15 | -0.79 | 0.15 | -0.79 | 0.02 | -0.35 |
| 2020 | 0.44 | 1.87 | 1.16 | 1.87 | 1.16 | -1.04 | -1.33 |
| 2021 | 0.11 | 0.37 | -0.56 | 0.37 | -0.56 | 0.23 | -0.10 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.20

- Top 1% of name-days: -3% of the gross P&L (15% of the absolute contributions); top 10 names: -13%.
- Returns clipped at ±30%: gross Sharpe 0.23 (return a year 1.11% against 0.99%).
- Against the market: long side -1.45% a year (Sharpe -0.36), short side 2.43% (Sharpe 0.57; positive = its names lagged the market); long share -147%. Raw: long 6.41%, short -5.42%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 103% | 1.01% | 0.36 | 0.22 |
| mid | 67% | 0.66% | 0.20 | 0.30 |
| high | -70% | -0.69% | -0.24 | 0.47 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RETA@2016-05-26 | RETA | 0.440% | 44.6% | 76 |
| ALXN@2004-01-02 | ALXN | -0.206% | -20.9% | 480 |
| NVAX@2004-01-02 | NVAX | -0.199% | -20.1% | 248 |
| PTCT@2013-06-20 | PTCT | 0.194% | 19.7% | 303 |
| ALNY@2004-05-28 | ALNY | -0.185% | -18.7% | 576 |
| MNK@2013-07-01 | MNK | 0.182% | 18.4% | 337 |
| PTIE@2004-01-02 | SAVA | -0.178% | -18.1% | 46 |
| ADXS@2013-10-17 | ADXS | -0.175% | -17.7% | 155 |
| KPTI@2013-11-06 | KPTI | 0.174% | 17.6% | 263 |
| VVUS@2004-01-02 | VVUS | -0.171% | -17.4% | 182 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-05-07 | CCXI@2012-02-08 | CCXI | -0.03203 | -61.9% | 1.9841% | 20.1% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | -0.01762 | 87.0% | -1.5330% | -15.5% |  |
| 2019-10-15 | RETA@2016-05-26 | RETA | 0.02675 | 57.0% | 1.5248% | 15.5% |  |
| 2012-02-23 | VVUS@2004-01-02 | VVUS | -0.01672 | 77.5% | -1.2961% | -13.1% |  |
| 2021-02-12 | PRTA@2012-12-21 | PRTA | 0.02775 | 45.5% | 1.2636% | 12.8% |  |
| 2021-04-29 | AAVL@2014-07-31 | ADVM | -0.01928 | -62.3% | 1.2014% | 12.2% |  |
| 2019-08-14 | MYGN@2004-01-02 | MYGN | 0.02657 | -42.8% | -1.1363% | -11.5% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | 0.01089 | 103.9% | 1.1310% | 11.5% |  |
| 2012-08-03 | NITE@2004-01-02 | KCG | -0.01971 | 57.0% | -1.1227% | -11.4% |  |
| 2021-06-30 | HAQ.U@2005-07-29 | ALT | 0.02767 | -38.1% | -1.0528% | -10.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.20 | 0.10 | -0.13 |

## Trials

Trials in this window, every evaluation counted: **33,336**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
