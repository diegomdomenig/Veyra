# r2_pr20_semibeta_spread__c_w504

As __c over 504 sessions.

Family PX-R, catalogue idea PR20; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.39** |
| Sharpe, gross, unsmoothed | 0.39 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.06 / -0.06 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.40 / 0.40 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 73% / 13% / 0% |
| rank IC (1 session ahead), mean | -0.0002 |
| IC information ratio, annualised | -0.05 |
| IC t-stat (Newey-West, 10 lags) | -0.15 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0002 / -0.15 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.05 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.33 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.08 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.05 |
| Sharpe, net, traded one session later | 0.02 |
| Sharpe, net of the cost model ($100M) | -0.20 |
| annual return, net of 5 bps | 0.22% |
| daily turnover | 3.7% |
| cost-model cost a year | 1.27% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.53% / 0.40% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 96% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.97.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.39 | 0.40 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.39 | 0.40 |
| residual Sharpe after momentum and reversal | -0.06 | 0.03 |
| Sharpe, gross, returns clipped at ±30% | 0.40 | 0.40 |
| rank IC x 100 | -0.02 | -0.03 |
| IC t-stat | -0.15 | -0.21 |
| P&L t-stat, gross, unsmoothed | 1.05 | 1.11 |
| Sharpe, gross, best-net half-life | 0.33 | 0.35 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.08 | 0.14 |
| best-net half-life | 2 | 2 |
| style R² | 0.49 | 0.55 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.39 | **-0.06** | -0.01 | 0.47 | 0.32 |
| unsmoothed (h0) | 0.39 | -0.06 | -0.01 | 0.47 | 0.32 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.26 | 0.25 | 0.18 | -0.00 | -0.04 | 0.34 | -0.03 | -0.49 | 0.35 | -0.21 | -0.11 | 0.00 | -0.02 | -0.01 | 0.26 | 0.49 | -0.95 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.05 | 0.39 | 0.15% | 0.79% | 6.3% |
| 2 | 0.08 | 0.33 | 0.22% | 0.46% | 3.7% |
| 5 | 0.06 | 0.30 | 0.15% | 0.38% | 3.0% |
| 10 | 0.01 | 0.26 | 0.02% | 0.33% | 2.7% |
| 20 | -0.05 | 0.21 | -0.10% | 0.31% | 2.4% |
| 40 | -0.06 | 0.19 | -0.13% | 0.29% | 2.3% |
| 60 | -0.09 | 0.17 | -0.19% | 0.28% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.02 | -0.03 | -0.05 | -0.06 | -0.07 | -0.07 | -0.08 | -0.08 | -0.07 | -0.08 | -0.07 | -0.08 | -0.08 | -0.09 | -0.08 | -0.08 | -0.08 | -0.09 | -0.09 | -0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.12 | 1.07 | 0.57 | 1.07 | 0.57 | 0.99 | 0.63 |
| 2013 | -0.23 | -0.62 | -1.45 | -0.62 | -1.45 | -0.66 | -1.20 |
| 2014 | -0.34 | -0.71 | -1.39 | -0.71 | -1.39 | -0.67 | -1.11 |
| 2015 | -0.60 | -0.21 | -0.75 | -0.21 | -0.75 | -0.21 | -0.57 |
| 2016 | 0.03 | -0.48 | -0.81 | -0.48 | -0.81 | -0.47 | -0.71 |
| 2017 | 0.57 | 1.06 | 0.57 | 1.06 | 0.57 | 1.11 | 0.76 |
| 2018 | -0.54 | -0.28 | -1.09 | -0.28 | -1.09 | -0.48 | -0.99 |
| 2019 | 0.36 | 1.17 | 0.52 | 1.17 | 0.52 | 1.47 | 1.01 |
| 2020 | 0.74 | 1.76 | 1.58 | 1.76 | 1.58 | 1.60 | 1.46 |
| 2021 | -0.05 | -0.51 | -0.71 | -0.51 | -0.71 | -0.55 | -0.72 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.39

- Top 1% of name-days: 73% of the gross P&L (13% of the absolute contributions); top 10 names: 0%.
- Returns clipped at ±30%: gross Sharpe 0.40 (return a year 1.17% against 1.20%).
- Against the market: long side 0.66% a year (Sharpe 0.37), short side 0.54% (Sharpe 0.34; positive = its names lagged the market); long share 55%. Raw: long 8.52%, short -7.32%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -31% | -0.37% | -0.27 | 0.36 |
| mid | 61% | 0.73% | 0.57 | 0.33 |
| high | 70% | 0.84% | 0.67 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CLVS@2011-11-16 | CLVS | 0.047% | 3.9% | 1787 |
| SSYS@2004-01-02 | SSYS | -0.042% | -3.5% | 2517 |
| GME@2004-01-02 | GME | -0.042% | -3.5% | 2285 |
| STRP@2013-08-01 |  | -0.040% | -3.4% | 565 |
| WTW@2004-01-02 | WW | 0.040% | 3.3% | 2411 |
| NVAX@2004-01-02 | NVAX | -0.039% | -3.3% | 985 |
| CD@2004-01-02 | CAR | 0.039% | 3.3% | 2517 |
| SM@2004-01-02 | SM | 0.039% | 3.2% | 2307 |
| NFLX@2004-01-02 | NFLX | 0.035% | 2.9% | 2517 |
| OSTK@2004-01-02 | OSTK | -0.034% | -2.8% | 2181 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00148 | 199.7% | -0.2964% | -2.5% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00143 | 168.1% | -0.2399% | -2.0% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00087 | 230.9% | 0.2012% | 1.7% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00084 | 193.5% | -0.1624% | -1.4% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00087 | 171.6% | 0.1494% | 1.2% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.00149 | 98.0% | -0.1462% | -1.2% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00151 | 95.2% | -0.1441% | -1.2% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00108 | 130.4% | 0.1412% | 1.2% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00084 | 151.2% | -0.1268% | -1.1% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | 0.00119 | 106.0% | 0.1263% | 1.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.25 | 0.03 | 0.15 |

## Trials

Trials in this window, every evaluation counted: **5,798**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
