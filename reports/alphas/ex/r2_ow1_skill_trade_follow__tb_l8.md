# r2_ow1_skill_trade_follow__tb_l8

13F trades of active filers (10-500 positions) weighted by point-in-time trade skill (SKT: buys minus sells, sector-relative return over the quarter after disclosure); skilled minus unskilled, L = 8.

Family OW, catalogue idea OW1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.26** |
| Sharpe, gross, unsmoothed | 0.26 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.33 / 0.33 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.16 / 0.16 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 139% / 19% / 37% |
| rank IC (1 session ahead), mean | 0.0000 |
| IC information ratio, annualised | 0.03 |
| IC t-stat (Newey-West, 10 lags) | 0.09 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0000 / 0.04 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.81 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.22 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.36 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.45 |
| Sharpe, net, traded one session later | -0.36 |
| Sharpe, net of the cost model ($100M) | -1.23 |
| annual return, net of 5 bps | -0.58% |
| daily turnover | 5.4% |
| cost-model cost a year | 2.10% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.29% / 0.03% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.26 | 0.15 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.26 | 0.15 |
| residual Sharpe after momentum and reversal | 0.33 | 0.16 |
| Sharpe, gross, returns clipped at ±30% | 0.16 | 0.04 |
| rank IC x 100 | 0.00 | -0.02 |
| IC t-stat | 0.09 | -0.33 |
| P&L t-stat, gross, unsmoothed | 0.81 | 0.45 |
| Sharpe, gross, best-net half-life | 0.22 | 0.11 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.36 | -0.43 |
| best-net half-life | 2 | 2 |
| style R² | 0.03 | 0.03 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.26 | **0.33** | -0.01 | -0.03 | 0.01 |
| unsmoothed (h0) | 0.26 | 0.33 | -0.01 | -0.03 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | 0.03 | -0.06 | 0.06 | -0.02 | 0.03 | -0.02 | 0.08 | -0.04 | 0.01 | -0.00 | 0.02 | -0.02 | 0.04 | -0.09 | 0.03 | -0.37 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.45 | 0.26 | -0.72% | 0.89% | 7.0% |
| 2 | -0.36 | 0.22 | -0.58% | 0.68% | 5.4% |
| 5 | -0.39 | 0.12 | -0.63% | 0.58% | 4.6% |
| 10 | -0.52 | -0.04 | -0.84% | 0.52% | 4.1% |
| 20 | -0.68 | -0.24 | -1.08% | 0.46% | 3.6% |
| 40 | -0.72 | -0.30 | -1.13% | 0.41% | 3.2% |
| 60 | -0.68 | -0.28 | -1.08% | 0.38% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.00 | 0.02 | 0.00 | 0.00 | -0.01 | 0.00 | 0.02 | 0.02 | -0.00 | -0.01 | -0.01 | -0.02 | 0.01 | -0.00 | -0.01 | -0.02 | -0.04 | -0.05 | -0.01 | 0.00 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.32 | -0.11 | -1.04 | -0.11 | -1.04 | -0.09 | -0.85 |
| 2013 | -0.24 | 0.09 | -0.79 | 0.09 | -0.79 | -0.00 | -0.69 |
| 2014 | 0.22 | 1.49 | 0.61 | 1.49 | 0.61 | 1.47 | 0.77 |
| 2015 | 0.23 | -1.21 | -2.00 | -1.21 | -2.00 | -1.30 | -1.93 |
| 2016 | 0.03 | -0.07 | -0.82 | -0.07 | -0.82 | -0.13 | -0.76 |
| 2017 | -0.19 | -1.40 | -2.09 | -1.40 | -2.09 | -1.40 | -1.98 |
| 2018 | -0.03 | 0.88 | 0.17 | 0.88 | 0.17 | 1.05 | 0.45 |
| 2019 | 0.11 | 0.48 | -0.16 | 0.48 | -0.16 | 0.43 | -0.10 |
| 2020 | 0.16 | 1.27 | 0.72 | 1.27 | 0.72 | 1.12 | 0.67 |
| 2021 | 0.08 | 0.59 | 0.01 | 0.59 | 0.01 | 0.49 | 0.01 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.26

- Top 1% of name-days: 139% of the gross P&L (19% of the absolute contributions); top 10 names: 37%.
- Returns clipped at ±30%: gross Sharpe 0.16 (return a year 0.24% against 0.42%).
- Against the market: long side 0.33% a year (Sharpe 0.19), short side 0.06% (Sharpe 0.03; positive = its names lagged the market); long share 85%. Raw: long 8.18%, short -7.76%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -105% | -0.44% | -0.42 | 0.34 |
| mid | 96% | 0.40% | 0.37 | 0.37 |
| high | 109% | 0.46% | 0.54 | 0.29 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | 0.076% | 18.3% | 985 |
| GME@2004-01-02 | GME | 0.076% | 18.2% | 2285 |
| CRC@2014-12-01 | CRC | 0.071% | 16.9% | 943 |
| GPAC@2015-10-29 | PRPL | -0.068% | -16.2% | 442 |
| GPRE@2006-03-15 | GPRE | -0.061% | -14.6% | 1869 |
| CD@2004-01-02 | CAR | 0.057% | 13.7% | 2517 |
| CLVS@2011-11-16 | CLVS | 0.053% | 12.6% | 1913 |
| INGN@2014-02-14 | INGN | 0.052% | 12.5% | 1616 |
| IRTC@2016-10-20 | IRTC | -0.052% | -12.4% | 1048 |
| LJPC@2004-01-02 | LJPC | -0.049% | -11.8% | 652 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00199 | 230.9% | 0.4603% | 11.1% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00176 | 172.2% | -0.3026% | -7.3% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | 0.00265 | 103.9% | 0.2751% | 6.6% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00224 | 110.5% | 0.2474% | 5.9% |  |
| 2016-06-27 | HTWR@2009-02-25 | HTWR | 0.00263 | 92.8% | 0.2438% | 5.9% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00214 | 112.4% | 0.2404% | 5.8% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | 0.00273 | 87.3% | 0.2386% | 5.7% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | 0.00270 | 87.7% | 0.2367% | 5.7% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | -0.00256 | 92.5% | -0.2363% | -5.7% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | 0.00242 | 95.9% | 0.2322% | 5.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.07 | 0.01 | 0.07 |

## Trials

Trials in this window, every evaluation counted: **17,600**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
