# r2_ow46_press_levered_hf__hilev

Holder pressure from levered hedge funds: 13F holders' leave-one-out book returns weighted by Own x the percentile of LEV = ADV RAUM / 13F value, ORTH on own and industry returns; only HF filers in the top third of LEV.

Family OW, catalogue idea OW46; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.62** |
| Sharpe, gross, unsmoothed | 0.62 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.74 / 0.74 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.70 / 0.70 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 89% / 17% / 25% |
| rank IC (1 session ahead), mean | 0.0011 |
| IC information ratio, annualised | 0.55 |
| IC t-stat (Newey-West, 10 lags) | 1.65 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0011 / 1.65 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.84 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.60 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.04 |
| Sharpe, net of 5 bps/side, best-gross half-life | -2.74 |
| Sharpe, net, traded one session later | 0.04 |
| Sharpe, net of the cost model ($100M) | -0.86 |
| annual return, net of 5 bps | 0.08% |
| daily turnover | 6.2% |
| cost-model cost a year | 2.46% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.57% / 0.55% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 91% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.86.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.62 | 0.75 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.62 | 0.75 |
| residual Sharpe after momentum and reversal | 0.74 | 1.07 |
| Sharpe, gross, returns clipped at ±30% | 0.70 | 0.81 |
| rank IC x 100 | 0.11 | 0.20 |
| IC t-stat | 1.65 | 2.77 |
| P&L t-stat, gross, unsmoothed | 1.84 | 2.41 |
| Sharpe, gross, best-net half-life | 0.60 | 0.36 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.04 | -0.10 |
| best-net half-life | 60 | 60 |
| style R² | 0.10 | 0.15 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.62 | **0.74** | 0.00 | -0.07 | 0.02 |
| unsmoothed (h0) | 0.62 | 0.74 | 0.00 | -0.07 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.11 | -0.10 | 0.01 | 0.06 | -0.03 | 0.00 | 0.22 | 0.05 | 0.19 | 0.04 | -0.15 | -0.14 | -0.16 | -0.14 | 0.14 | 0.10 | 0.05 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.74 | 0.62 | -4.79% | 5.62% | 44.6% |
| 2 | -1.34 | 0.40 | -2.34% | 2.80% | 22.2% |
| 5 | -0.85 | 0.44 | -1.48% | 2.01% | 15.9% |
| 10 | -0.55 | 0.46 | -0.97% | 1.53% | 12.2% |
| 20 | -0.29 | 0.51 | -0.52% | 1.17% | 9.2% |
| 40 | -0.04 | 0.59 | -0.08% | 0.89% | 7.0% |
| 60 | 0.04 | 0.60 | 0.08% | 0.78% | 6.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.11 | 0.06 | 0.03 | 0.06 | 0.01 | 0.00 | 0.02 | 0.03 | 0.08 | 0.10 | 0.14 | 0.12 | 0.12 | 0.12 | 0.07 | 0.12 | 0.08 | 0.08 | 0.04 | 0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.01 | 0.71 | -3.69 | 0.71 | -3.69 | 0.50 | -0.29 |
| 2013 | 0.02 | -1.69 | -6.56 | -1.69 | -6.56 | -0.64 | -1.41 |
| 2014 | 0.08 | 1.11 | -3.36 | 1.11 | -3.36 | 0.32 | -0.35 |
| 2015 | 0.82 | 3.68 | 0.12 | 3.68 | 0.12 | 0.80 | 0.18 |
| 2016 | 0.07 | 0.17 | -2.87 | 0.17 | -2.87 | -0.66 | -1.28 |
| 2017 | -0.03 | 0.25 | -3.34 | 0.25 | -3.34 | 1.12 | 0.50 |
| 2018 | 0.12 | 0.14 | -3.67 | 0.14 | -3.67 | 1.68 | 1.05 |
| 2019 | 0.10 | 0.74 | -2.61 | 0.74 | -2.61 | 0.38 | -0.19 |
| 2020 | 0.34 | 0.90 | -1.40 | 0.90 | -1.40 | 1.69 | 1.33 |
| 2021 | -0.44 | -0.06 | -2.96 | -0.06 | -2.96 | -0.08 | -0.55 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.62

- Top 1% of name-days: 89% of the gross P&L (17% of the absolute contributions); top 10 names: 25%.
- Returns clipped at ±30%: gross Sharpe 0.70 (return a year 1.17% against 1.08%).
- Against the market: long side 0.58% a year (Sharpe 0.42), short side 0.50% (Sharpe 0.33; positive = its names lagged the market); long share 53%. Raw: long 8.46%, short -7.38%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 26% | 0.28% | 0.25 | 0.34 |
| mid | 20% | 0.22% | 0.20 | 0.34 |
| high | 54% | 0.58% | 0.66 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TGTX@2013-05-30 | TGTX | -0.072% | -6.7% | 1574 |
| AXSM@2015-11-19 | AXSM | 0.055% | 5.1% | 690 |
| THC@2004-01-02 | THC | -0.054% | -5.0% | 2472 |
| NVRO@2014-11-06 | NVRO | 0.053% | 4.9% | 1540 |
| RUN@2015-08-05 | RUN | 0.053% | 4.9% | 1295 |
| AERI@2013-10-25 | AERI | 0.052% | 4.9% | 1718 |
| ZGNX@2010-11-23 | ZGNX | 0.051% | 4.7% | 1569 |
| AMHC@2004-01-02 | TVTY | 0.048% | 4.4% | 2517 |
| TRGP@2010-12-07 | TRGP | 0.045% | 4.2% | 2517 |
| TALO@2018-05-10 | TALO | 0.045% | 4.1% | 583 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00207 | 151.2% | 0.3125% | 2.9% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00159 | 172.2% | 0.2732% | 2.5% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00203 | 121.7% | -0.2467% | -2.3% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00211 | 108.0% | -0.2283% | -2.1% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00171 | 130.4% | -0.2233% | -2.1% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00196 | 112.4% | -0.2208% | -2.0% |  |
| 2021-11-18 | DRNA@2014-01-30 | DRNA | -0.00280 | 78.7% | -0.2206% | -2.0% |  |
| 2012-06-22 | HNR@2004-01-02 | HNR | 0.00253 | 86.9% | 0.2197% | 2.0% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | -0.00212 | 101.1% | -0.2143% | -2.0% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00125 | 170.8% | 0.2142% | 2.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.02 | 0.15 | 0.20 |

## Trials

Trials in this window, every evaluation counted: **41,008**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
