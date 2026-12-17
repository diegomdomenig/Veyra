# r2_pr2_lowrisk_short_leg_kink__xrv

Main score, neutral also to residual volatility (not turnover).

Family PX-R, catalogue idea PR2; neutralisation: industry+style:beta,vol,size,resvol; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.61** |
| Sharpe, gross, unsmoothed | 0.61 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.33 / 0.33 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.66 / 0.66 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -50% / 11% / -15% |
| rank IC (1 session ahead), mean | 0.0040 |
| IC information ratio, annualised | 1.69 |
| IC t-stat (Newey-West, 10 lags) | 5.21 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0040 / 5.21 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.93 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.37 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.13 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.10 |
| Sharpe, net, traded one session later | -0.13 |
| Sharpe, net of the cost model ($100M) | -0.52 |
| annual return, net of 5 bps | -0.21% |
| daily turnover | 4.7% |
| cost-model cost a year | 1.25% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.62% / -0.03% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 89% |

## Two neutralisations

Headline: **industry+style:beta,vol,size,resvol** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.50.

| metric | **industry+style:beta,vol,size,resvol** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.61 | 0.10 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.61 | 0.10 |
| residual Sharpe after momentum and reversal | 0.33 | 0.14 |
| Sharpe, gross, returns clipped at ±30% | 0.66 | 0.21 |
| rank IC x 100 | 0.40 | 0.78 |
| IC t-stat | 5.21 | 5.62 |
| P&L t-stat, gross, unsmoothed | 1.93 | 0.30 |
| Sharpe, gross, best-net half-life | 0.37 | -0.02 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.13 | -0.12 |
| best-net half-life | 20 | 60 |
| style R² | 0.46 | 0.86 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style:beta,vol,size,resvol): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.61 | **0.33** | -0.00 | 0.17 | 0.16 |
| unsmoothed (h0) | 0.61 | 0.33 | -0.00 | 0.17 | 0.16 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.07 | -0.03 | -0.29 | -0.06 | 0.12 | -0.57 | -0.15 | -0.11 | 0.07 | -0.04 | 0.08 | 0.10 | 0.20 | 0.04 | -0.11 | 0.46 | -0.10 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.10 | 0.61 | -1.69% | 2.38% | 18.9% |
| 2 | -0.42 | 0.61 | -0.64% | 1.33% | 10.5% |
| 5 | -0.23 | 0.56 | -0.36% | 0.97% | 7.7% |
| 10 | -0.15 | 0.48 | -0.24% | 0.76% | 6.1% |
| 20 | -0.13 | 0.37 | -0.21% | 0.59% | 4.7% |
| 40 | -0.14 | 0.27 | -0.24% | 0.46% | 3.7% |
| 60 | -0.13 | 0.23 | -0.24% | 0.41% | 3.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.40 | 0.38 | 0.37 | 0.38 | 0.39 | 0.35 | 0.34 | 0.33 | 0.33 | 0.30 | 0.28 | 0.24 | 0.25 | 0.25 | 0.24 | 0.27 | 0.25 | 0.23 | 0.21 | 0.21 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.73 | 2.28 | 0.10 | 2.28 | 0.10 | 1.90 | 1.35 |
| 2013 | 0.15 | -0.49 | -2.89 | -0.49 | -2.89 | 0.26 | -0.37 |
| 2014 | 0.28 | 1.18 | -1.24 | 1.18 | -1.24 | 1.08 | 0.48 |
| 2015 | 0.31 | 0.95 | -1.04 | 0.95 | -1.04 | 1.13 | 0.54 |
| 2016 | 0.30 | -0.09 | -1.98 | -0.09 | -1.98 | 0.14 | -0.42 |
| 2017 | 0.42 | -0.11 | -2.20 | -0.11 | -2.20 | 0.49 | -0.12 |
| 2018 | 0.16 | 0.50 | -1.50 | 0.50 | -1.50 | 0.32 | -0.22 |
| 2019 | 0.59 | 1.54 | -0.67 | 1.54 | -0.67 | 0.50 | -0.11 |
| 2020 | 0.39 | 0.40 | -0.61 | 0.40 | -0.61 | -1.21 | -1.55 |
| 2021 | 0.68 | 0.69 | -0.70 | 0.69 | -0.70 | 0.64 | 0.24 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.61

- Top 1% of name-days: -50% of the gross P&L (11% of the absolute contributions); top 10 names: -15%.
- Returns clipped at ±30%: gross Sharpe 0.66 (return a year 1.02% against 0.94%).
- Against the market: long side 0.58% a year (Sharpe 0.64), short side 0.33% (Sharpe 0.31; positive = its names lagged the market); long share 64%. Raw: long 8.43%, short -7.49%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 147% | 1.38% | 1.00 | 0.32 |
| mid | 27% | 0.25% | 0.31 | 0.33 |
| high | -74% | -0.70% | -0.65 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.039% | -4.1% | 2517 |
| AMD@2004-01-02 | AMD | -0.036% | -3.8% | 1532 |
| NFLX@2004-01-02 | NFLX | -0.035% | -3.7% | 2517 |
| MU@2004-01-02 | MU | -0.031% | -3.3% | 2517 |
| BCEI@2011-12-15 |  | 0.030% | 3.2% | 1544 |
| RNG@2013-09-27 | RNG | 0.029% | 3.1% | 1570 |
| EXAS@2004-01-02 | EXAS | -0.028% | -3.0% | 2517 |
| NOW@2012-06-29 | NOW | 0.028% | 3.0% | 2096 |
| AA@2004-01-02 | AA | -0.028% | -3.0% | 2517 |
| CROX@2006-02-08 | CROX | -0.028% | -3.0% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00162 | 112.2% | 0.1816% | 1.9% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00083 | 193.5% | -0.1599% | -1.7% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00094 | 168.1% | -0.1584% | -1.7% |  |
| 2019-09-16 | ALDR@2014-05-08 | ALDR | 0.00124 | 83.9% | 0.1038% | 1.1% |  |
| 2015-12-28 | CMRX@2013-04-11 | CMRX | 0.00127 | -81.4% | -0.1034% | -1.1% | yes |
| 2014-01-07 | NBIX@2004-01-02 | NBIX | 0.00113 | 89.7% | 0.1012% | 1.1% |  |
| 2020-12-09 | ITEK@2015-02-18 | RCKT | 0.00118 | 83.4% | 0.0988% | 1.1% |  |
| 2020-09-09 | ITCI@2014-01-31 | ITCI | 0.00127 | 72.9% | 0.0927% | 1.0% |  |
| 2021-11-05 | DCPH@2017-09-28 | DCPH | 0.00115 | -75.5% | -0.0871% | -0.9% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00077 | 112.4% | -0.0870% | -0.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.57 | 0.49 | 0.28 |

## Trials

Trials in this window, every evaluation counted: **2,424**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
