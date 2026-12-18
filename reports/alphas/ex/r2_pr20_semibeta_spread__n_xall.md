# r2_pr20_semibeta_spread__n_xall

βN net of βP, βM⁺ and βM⁻ (cross-sectional OLS): βN's own part.

Family PX-R, catalogue idea PR20; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.02** |
| Sharpe, gross, unsmoothed | 0.02 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.27 / -0.27 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.04 / 0.04 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 724% / 13% / -325% |
| rank IC (1 session ahead), mean | -0.0034 |
| IC information ratio, annualised | -0.81 |
| IC t-stat (Newey-West, 10 lags) | -2.27 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0034 / -2.27 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.06 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | -0.06 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.32 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.40 |
| Sharpe, net, traded one session later | -0.36 |
| Sharpe, net of the cost model ($100M) | -0.60 |
| annual return, net of 5 bps | -0.83% |
| daily turnover | 3.4% |
| cost-model cost a year | 1.18% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.21% / 0.06% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.84.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.02 | 0.13 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.02 | 0.13 |
| residual Sharpe after momentum and reversal | -0.27 | -0.26 |
| Sharpe, gross, returns clipped at ±30% | 0.04 | 0.11 |
| rank IC x 100 | -0.34 | -0.43 |
| IC t-stat | -2.27 | -2.19 |
| P&L t-stat, gross, unsmoothed | 0.06 | 0.36 |
| Sharpe, gross, best-net half-life | -0.06 | 0.10 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.32 | -0.06 |
| best-net half-life | 5 | 5 |
| style R² | 0.50 | 0.72 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.02 | **-0.27** | -0.26 | 0.38 | 0.42 |
| unsmoothed (h0) | 0.02 | -0.27 | -0.26 | 0.38 | 0.42 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.23 | 0.25 | 0.01 | 0.01 | -0.02 | 0.21 | -0.49 | -0.38 | -0.03 | -0.17 | 0.11 | 0.25 | 0.21 | 0.23 | 0.06 | 0.50 | -1.12 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.40 | 0.02 | -1.15% | 0.97% | 7.7% |
| 2 | -0.32 | -0.03 | -0.88% | 0.55% | 4.4% |
| 5 | -0.32 | -0.06 | -0.83% | 0.43% | 3.4% |
| 10 | -0.36 | -0.11 | -0.90% | 0.37% | 3.0% |
| 20 | -0.42 | -0.18 | -1.01% | 0.33% | 2.7% |
| 40 | -0.47 | -0.24 | -1.12% | 0.31% | 2.5% |
| 60 | -0.51 | -0.28 | -1.21% | 0.30% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.34 | -0.35 | -0.35 | -0.38 | -0.38 | -0.38 | -0.37 | -0.38 | -0.37 | -0.37 | -0.36 | -0.39 | -0.40 | -0.41 | -0.41 | -0.41 | -0.41 | -0.42 | -0.41 | -0.42 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.27 | 0.56 | -0.05 | 0.56 | -0.05 | 0.36 | 0.02 |
| 2013 | 0.16 | 0.69 | -0.00 | 0.69 | -0.00 | 0.55 | 0.17 |
| 2014 | -0.63 | -0.91 | -1.46 | -0.91 | -1.46 | -0.76 | -1.07 |
| 2015 | -1.54 | -1.48 | -1.89 | -1.48 | -1.89 | -1.59 | -1.81 |
| 2016 | 0.17 | 0.30 | -0.19 | 0.30 | -0.19 | 0.34 | 0.06 |
| 2017 | -0.02 | -0.34 | -1.00 | -0.34 | -1.00 | 0.09 | -0.27 |
| 2018 | -1.14 | -1.54 | -2.04 | -1.54 | -2.04 | -1.73 | -2.00 |
| 2019 | 0.03 | 0.85 | 0.39 | 0.85 | 0.39 | 1.00 | 0.74 |
| 2020 | 0.02 | 1.13 | 0.91 | 1.13 | 0.91 | 1.00 | 0.83 |
| 2021 | -0.16 | -0.15 | -0.69 | -0.15 | -0.69 | -0.19 | -0.48 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.02

- Top 1% of name-days: 724% of the gross P&L (13% of the absolute contributions); top 10 names: -325%.
- Returns clipped at ±30%: gross Sharpe 0.04 (return a year 0.10% against 0.07%).
- Against the market: long side -0.11% a year (Sharpe -0.07), short side 0.18% (Sharpe 0.11; positive = its names lagged the market); long share -164%. Raw: long 7.75%, short -7.68%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -245% | -0.16% | -0.14 | 0.35 |
| mid | 54% | 0.04% | 0.03 | 0.34 |
| high | 291% | 0.19% | 0.15 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FLR@2004-01-02 | FLR | -0.045% | -67.9% | 2517 |
| TDSC@2004-01-02 | DDD | -0.042% | -63.4% | 2434 |
| PI@2016-07-21 | PI | 0.041% | 61.8% | 1113 |
| BWS@2004-01-02 | CAL | -0.040% | -61.2% | 2517 |
| SAGE@2014-07-18 | SAGE | 0.039% | 59.7% | 1638 |
| CCw@2015-06-19 | CC | -0.037% | -56.6% | 1385 |
| NVAX@2004-01-02 | NVAX | -0.034% | -51.8% | 985 |
| ICPT@2012-10-11 | ICPT | -0.033% | -50.2% | 2014 |
| STMP@2004-01-02 |  | -0.032% | -49.1% | 2475 |
| STRP@2013-08-01 |  | -0.031% | -46.5% | 565 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00133 | 172.2% | -0.2286% | -34.8% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00107 | 168.1% | 0.1795% | 27.3% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00092 | 171.6% | 0.1583% | 24.1% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.00161 | 98.0% | -0.1582% | -24.1% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | -0.00166 | 88.3% | -0.1464% | -22.3% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00060 | 230.9% | 0.1391% | 21.2% |  |
| 2019-06-05 | IFRX@2017-11-08 | IFRX | -0.00147 | -91.8% | 0.1351% | 20.6% | yes |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00067 | 199.7% | 0.1341% | 20.4% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00048 | 281.1% | -0.1336% | -20.3% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | 0.00153 | 87.3% | 0.1335% | 20.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.35 | -0.31 | -0.40 |

## Trials

Trials in this window, every evaluation counted: **4,986**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
