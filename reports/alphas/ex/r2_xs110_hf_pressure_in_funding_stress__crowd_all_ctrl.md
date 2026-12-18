# r2_xs110_hf_pressure_in_funding_stress__crowd_all_ctrl

Hedge-fund holder pressure in funding stress: P = OW46's ORTH(HP[HF, LEV, w]); C = OWC5, log(1 + HF value price-updated to t-1 / 63-session dollar volume) ranked within market-cap deciles; S = mean z (own trailing 252 sessions) of the 21-session change in BAA10Y, VIX and VIX / VIX3M, closes to t-1; control: -rk(C) on every session.

Family XS, catalogue idea XS110; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.28** |
| Sharpe, gross, unsmoothed | -0.28 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.10 / -0.10 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.29 / -0.29 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -130% / 11% / -4% |
| rank IC (1 session ahead), mean | -0.0016 |
| IC information ratio, annualised | -0.54 |
| IC t-stat (Newey-West, 10 lags) | -1.58 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0016 / -1.58 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.78 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | -0.33 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.63 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.74 |
| Sharpe, net, traded one session later | -0.64 |
| Sharpe, net of the cost model ($100M) | -0.93 |
| annual return, net of 5 bps | -1.32% |
| daily turnover | 3.1% |
| cost-model cost a year | 1.01% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.30% / -0.39% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 94% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.28 | -0.22 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | -0.28 | -0.22 |
| residual Sharpe after momentum and reversal | -0.10 | -0.30 |
| Sharpe, gross, returns clipped at ±30% | -0.29 | -0.26 |
| rank IC x 100 | -0.16 | -0.21 |
| IC t-stat | -1.58 | -2.11 |
| P&L t-stat, gross, unsmoothed | -0.78 | -0.60 |
| Sharpe, gross, best-net half-life | -0.33 | -0.24 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.63 | -0.53 |
| best-net half-life | 2 | 2 |
| style R² | 0.42 | 0.43 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.28 | **-0.10** | -0.23 | -0.00 | 0.27 |
| unsmoothed (h0) | -0.28 | -0.10 | -0.23 | -0.00 | 0.27 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.13 | 0.12 | -0.09 | -0.13 | 0.04 | 0.06 | -0.43 | 0.15 | -0.35 | -0.11 | 0.41 | 0.25 | 0.27 | 0.15 | -0.29 | 0.42 | -0.66 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.74 | -0.28 | -1.51% | 0.68% | 5.4% |
| 2 | -0.63 | -0.33 | -1.32% | 0.39% | 3.1% |
| 5 | -0.64 | -0.37 | -1.36% | 0.33% | 2.6% |
| 10 | -0.65 | -0.39 | -1.39% | 0.30% | 2.4% |
| 20 | -0.67 | -0.42 | -1.44% | 0.28% | 2.2% |
| 40 | -0.67 | -0.44 | -1.45% | 0.26% | 2.1% |
| 60 | -0.66 | -0.43 | -1.43% | 0.25% | 2.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.16 | -0.16 | -0.16 | -0.16 | -0.16 | -0.17 | -0.16 | -0.16 | -0.16 | -0.16 | -0.16 | -0.16 | -0.16 | -0.17 | -0.16 | -0.17 | -0.17 | -0.16 | -0.16 | -0.16 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.39 | -1.68 | -2.52 | -1.68 | -2.52 | -1.95 | -2.55 |
| 2013 | 0.04 | -1.51 | -2.38 | -1.51 | -2.38 | -1.46 | -2.06 |
| 2014 | -0.32 | -2.73 | -3.36 | -2.73 | -3.36 | -2.70 | -3.15 |
| 2015 | -0.34 | -1.13 | -1.70 | -1.13 | -1.70 | -1.03 | -1.42 |
| 2016 | 0.31 | 1.70 | 1.16 | 1.70 | 1.16 | 1.79 | 1.42 |
| 2017 | -0.48 | -2.10 | -2.72 | -2.10 | -2.72 | -2.08 | -2.49 |
| 2018 | 0.28 | 0.40 | -0.23 | 0.40 | -0.23 | 0.30 | -0.13 |
| 2019 | 0.02 | -0.76 | -1.37 | -0.76 | -1.37 | -0.67 | -1.08 |
| 2020 | -0.21 | 0.97 | 0.69 | 0.97 | 0.69 | 0.67 | 0.48 |
| 2021 | -0.53 | -0.11 | -0.43 | -0.11 | -0.43 | -0.10 | -0.32 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.28

- Top 1% of name-days: -130% of the gross P&L (11% of the absolute contributions); top 10 names: -4%.
- Returns clipped at ±30%: gross Sharpe -0.29 (return a year -0.58% against -0.58%).
- Against the market: long side -0.27% a year (Sharpe -0.25), short side -0.31% (Sharpe -0.27; positive = its names lagged the market); long share 47%. Raw: long 7.61%, short -8.19%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 53% | -0.31% | -0.33 | 0.34 |
| mid | 71% | -0.41% | -0.47 | 0.33 |
| high | -24% | 0.14% | 0.13 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | 0.044% | -7.6% | 2517 |
| NVAX@2004-01-02 | NVAX | 0.042% | -7.2% | 985 |
| TTD@2016-09-21 | TTD | 0.039% | -6.8% | 1070 |
| PCYC@2004-01-02 |  | -0.038% | 6.6% | 854 |
| AVII@2004-01-02 | SRPT | 0.036% | -6.3% | 2327 |
| TDG@2006-03-15 | TDG | -0.036% | 6.3% | 2517 |
| LNG@2004-01-02 | LNG | -0.034% | 5.9% | 2517 |
| IMMU@2004-01-02 |  | -0.032% | 5.6% | 921 |
| AMD@2004-01-02 | AMD | 0.032% | -5.6% | 1532 |
| ABMD@2004-01-02 | ABMD | -0.030% | 5.2% | 2515 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00104 | 199.7% | 0.2076% | -3.6% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00066 | 281.1% | -0.1843% | 3.2% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00055 | 295.4% | 0.1634% | -2.8% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00128 | 114.4% | -0.1469% | 2.5% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00108 | 112.2% | -0.1210% | 2.1% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00068 | 172.2% | -0.1177% | 2.0% |  |
| 2021-11-02 | CD@2004-01-02 | CAR | -0.00104 | 108.3% | -0.1132% | 2.0% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00057 | 193.5% | 0.1102% | -1.9% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | 0.00124 | 88.3% | 0.1096% | -1.9% |  |
| 2017-09-26 | AXON@2015-06-11 | AXON | -0.00143 | -73.9% | 0.1056% | -1.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.05 | -0.15 | -0.46 |

## Trials

Trials in this window, every evaluation counted: **72,662**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
