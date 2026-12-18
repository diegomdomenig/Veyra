# r2_pm59_seasonality_resid__y1to2

enow over years 1-2 only (recent half; variant d capped).

Family PM, catalogue idea PM59; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.09** |
| Sharpe, gross, unsmoothed | 0.09 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.06 / -0.06 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.13 / 0.13 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -554% / 13% / -113% |
| rank IC (1 session ahead), mean | 0.0029 |
| IC information ratio, annualised | 1.07 |
| IC t-stat (Newey-West, 10 lags) | 3.21 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0029 / 3.21 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.29 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.08 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.40 |
| Sharpe, net of 5 bps/side, best-gross half-life | -2.13 |
| Sharpe, net, traded one session later | -0.38 |
| Sharpe, net of the cost model ($100M) | -0.74 |
| annual return, net of 5 bps | -1.00% |
| daily turnover | 4.4% |
| cost-model cost a year | 1.41% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.09% / -0.12% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 97% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.85.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.09 | -0.02 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.09 | -0.02 |
| residual Sharpe after momentum and reversal | -0.06 | -0.03 |
| Sharpe, gross, returns clipped at ±30% | 0.13 | 0.02 |
| rank IC x 100 | 0.29 | 0.35 |
| IC t-stat | 3.21 | 3.19 |
| P&L t-stat, gross, unsmoothed | 0.29 | -0.06 |
| Sharpe, gross, best-net half-life | -0.08 | -0.15 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.40 | -0.40 |
| best-net half-life | 60 | 60 |
| style R² | 0.66 | 0.68 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.09 | **-0.06** | 0.14 | 0.01 | 0.12 |
| unsmoothed (h0) | 0.09 | -0.06 | 0.14 | 0.01 | 0.12 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.06 | 0.16 | 0.05 | -0.04 | 0.02 | 0.49 | -0.08 | 0.74 | -0.04 | -0.38 | -0.37 | -0.27 | -0.33 | 0.30 | 0.66 | -1.26 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.13 | 0.09 | -3.97% | 3.89% | 30.9% |
| 2 | -1.12 | -0.03 | -2.11% | 1.80% | 14.3% |
| 5 | -0.98 | -0.18 | -1.89% | 1.30% | 10.3% |
| 10 | -0.95 | -0.33 | -1.93% | 1.02% | 8.1% |
| 20 | -0.86 | -0.38 | -1.87% | 0.80% | 6.3% |
| 40 | -0.60 | -0.23 | -1.42% | 0.63% | 5.0% |
| 60 | -0.40 | -0.08 | -1.00% | 0.55% | 4.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.29 | 0.22 | 0.22 | 0.16 | 0.12 | 0.13 | 0.08 | 0.08 | 0.05 | 0.00 | -0.03 | -0.05 | -0.03 | -0.07 | -0.09 | -0.12 | -0.11 | -0.12 | -0.15 | -0.20 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.82 | 3.43 | 0.23 | 3.43 | 0.23 | 1.40 | 0.97 |
| 2013 | 0.62 | 1.75 | -1.54 | 1.75 | -1.54 | -0.51 | -1.04 |
| 2014 | 0.40 | 1.14 | -1.84 | 1.14 | -1.84 | 0.04 | -0.43 |
| 2015 | 1.04 | 2.76 | 0.39 | 2.76 | 0.39 | 1.83 | 1.50 |
| 2016 | 0.21 | -0.89 | -2.65 | -0.89 | -2.65 | -1.98 | -2.23 |
| 2017 | 1.20 | 2.97 | 0.28 | 2.97 | 0.28 | -0.32 | -0.77 |
| 2018 | -0.35 | -1.59 | -3.99 | -1.59 | -3.99 | -2.08 | -2.46 |
| 2019 | -0.66 | -2.26 | -4.67 | -2.26 | -4.67 | -0.17 | -0.51 |
| 2020 | -0.22 | -1.73 | -3.38 | -1.73 | -3.38 | 1.55 | 1.28 |
| 2021 | -0.16 | -1.04 | -2.80 | -1.04 | -2.80 | -0.48 | -0.70 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.09

- Top 1% of name-days: -554% of the gross P&L (13% of the absolute contributions); top 10 names: -113%.
- Returns clipped at ±30%: gross Sharpe 0.13 (return a year 0.24% against 0.17%).
- Against the market: long side 0.12% a year (Sharpe 0.11), short side 0.04% (Sharpe 0.04; positive = its names lagged the market); long share 75%. Raw: long 7.99%, short -7.82%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 15% | 0.03% | 0.03 | 0.34 |
| mid | 27% | 0.05% | 0.05 | 0.33 |
| high | 58% | 0.10% | 0.12 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| DXCM@2005-04-14 | DXCM | 0.041% | 23.7% | 2517 |
| GME@2004-01-02 | GME | -0.039% | -22.8% | 2285 |
| WATT@2014-03-28 | WATT | -0.036% | -20.8% | 669 |
| ZGNX@2010-11-23 | ZGNX | -0.034% | -20.1% | 1574 |
| ANAB@2017-01-26 | ANAB | -0.034% | -19.8% | 742 |
| CRC@2014-12-01 | CRC | -0.033% | -19.1% | 842 |
| SRNE@2013-10-25 | SRNE | -0.031% | -17.8% | 829 |
| NVAX@2004-01-02 | NVAX | -0.029% | -16.7% | 985 |
| COUP@2014-03-07 | QUOT | -0.027% | -15.6% | 1470 |
| TREE@2008-08-21 | TREE | 0.027% | 15.5% | 1742 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00143 | 168.1% | -0.2406% | -14.1% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00169 | 112.4% | -0.1902% | -11.1% |  |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | 0.00199 | 92.4% | 0.1839% | 10.8% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00128 | 130.4% | 0.1674% | 9.8% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00068 | 230.9% | -0.1581% | -9.3% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00137 | 114.4% | 0.1563% | 9.2% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00137 | 112.2% | -0.1536% | -9.0% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | -0.00166 | -89.9% | 0.1493% | 8.7% | yes |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00108 | 134.8% | -0.1458% | -8.5% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00084 | 172.2% | -0.1453% | -8.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.12 | 0.31 | 0.42 |

## Trials

Trials in this window, every evaluation counted: **44,424**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
