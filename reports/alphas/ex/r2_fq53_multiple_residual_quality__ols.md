# r2_fq53_multiple_residual_quality__ols

As the main score with a plain OLS fit instead of Huber (variant c).

Family FU-Q, catalogue idea FQ53; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.14** |
| Sharpe, gross, unsmoothed | 0.14 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.47 / 0.47 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.13 / 0.13 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 125% / 12% / -122% |
| rank IC (1 session ahead), mean | -0.0030 |
| IC information ratio, annualised | -0.65 |
| IC t-stat (Newey-West, 10 lags) | -1.80 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0030 / -1.80 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.40 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.14 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.09 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.09 |
| Sharpe, net, traded one session later | -0.13 |
| Sharpe, net of the cost model ($100M) | -0.38 |
| annual return, net of 5 bps | -0.30% |
| daily turnover | 3.9% |
| cost-model cost a year | 1.41% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.76% / -0.31% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 73% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.14 | 0.20 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.14 | 0.20 |
| residual Sharpe after momentum and reversal | 0.47 | 0.23 |
| Sharpe, gross, returns clipped at ±30% | 0.13 | 0.17 |
| rank IC x 100 | -0.30 | -0.51 |
| IC t-stat | -1.80 | -2.41 |
| P&L t-stat, gross, unsmoothed | 0.40 | 0.60 |
| Sharpe, gross, best-net half-life | 0.14 | 0.20 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.09 | 0.03 |
| best-net half-life | 0 | 0 |
| style R² | 0.72 | 0.79 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.14 | **0.47** | -0.49 | 0.06 | 0.48 |
| unsmoothed (h0) | 0.14 | 0.47 | -0.49 | 0.06 | 0.48 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.09 | 0.10 | -0.34 | -0.06 | 0.07 | -0.04 | -0.67 | -0.07 | -0.50 | -0.04 | 0.38 | 0.44 | 0.48 | 0.46 | -0.30 | 0.72 | -0.35 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.09 | 0.14 | -0.30% | 0.49% | 3.9% |
| 2 | -0.11 | 0.07 | -0.35% | 0.34% | 2.7% |
| 5 | -0.15 | 0.03 | -0.47% | 0.31% | 2.4% |
| 10 | -0.17 | -0.01 | -0.56% | 0.29% | 2.3% |
| 20 | -0.20 | -0.04 | -0.66% | 0.28% | 2.2% |
| 40 | -0.23 | -0.07 | -0.75% | 0.27% | 2.1% |
| 60 | -0.23 | -0.07 | -0.74% | 0.27% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.30 | -0.31 | -0.32 | -0.35 | -0.35 | -0.36 | -0.37 | -0.37 | -0.37 | -0.37 | -0.37 | -0.39 | -0.40 | -0.41 | -0.41 | -0.41 | -0.41 | -0.41 | -0.42 | -0.43 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.29 | 0.40 | 0.03 | 0.40 | 0.03 | 0.40 | 0.03 |
| 2013 | 0.47 | 1.49 | 1.06 | 1.49 | 1.06 | 1.49 | 1.06 |
| 2014 | 0.60 | 2.17 | 1.80 | 2.17 | 1.80 | 2.17 | 1.80 |
| 2015 | -0.59 | -0.17 | -0.50 | -0.17 | -0.50 | -0.17 | -0.50 |
| 2016 | 0.68 | 2.19 | 1.88 | 2.19 | 1.88 | 2.19 | 1.88 |
| 2017 | -0.59 | -0.87 | -1.16 | -0.87 | -1.16 | -0.87 | -1.16 |
| 2018 | -0.95 | -1.10 | -1.34 | -1.10 | -1.34 | -1.10 | -1.34 |
| 2019 | -0.91 | -0.37 | -0.57 | -0.37 | -0.57 | -0.37 | -0.57 |
| 2020 | -1.55 | -1.21 | -1.36 | -1.21 | -1.36 | -1.21 | -1.36 |
| 2021 | 0.15 | 1.19 | 1.02 | 1.19 | 1.02 | 1.19 | 1.02 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.14

- Top 1% of name-days: 125% of the gross P&L (12% of the absolute contributions); top 10 names: -122%.
- Returns clipped at ±30%: gross Sharpe 0.13 (return a year 0.43% against 0.44%).
- Against the market: long side 0.76% a year (Sharpe 0.52), short side -0.31% (Sharpe -0.13; positive = its names lagged the market); long share 171%. Raw: long 8.64%, short -8.20%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 91% | 0.40% | 0.41 | 0.31 |
| mid | 20% | 0.09% | 0.06 | 0.34 |
| high | -11% | -0.05% | -0.03 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STRP@2013-08-01 |  | -0.096% | -21.7% | 565 |
| TWP@2004-01-02 | TREX | -0.057% | -12.9% | 2471 |
| MPWR@2004-11-19 | MPWR | -0.053% | -12.1% | 2468 |
| RGEN@2004-01-02 | RGEN | -0.051% | -11.6% | 1911 |
| DXCM@2005-04-14 | DXCM | -0.050% | -11.3% | 2479 |
| EXAS@2004-01-02 | EXAS | -0.049% | -11.0% | 2468 |
| ENPH@2012-03-30 | ENPH | -0.048% | -10.9% | 989 |
| TSLA@2010-06-29 | TSLA | -0.047% | -10.6% | 2478 |
| UBNT@2011-10-14 | UI | -0.046% | -10.5% | 2307 |
| AAON@2004-01-02 | AAON | -0.044% | -10.0% | 2466 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00237 | 151.2% | -0.3584% | -8.1% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00173 | 172.2% | -0.2973% | -6.7% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00148 | 170.8% | 0.2534% | 5.7% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00086 | 230.9% | 0.1994% | 4.5% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | -0.00237 | 76.3% | -0.1811% | -4.1% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00148 | 120.1% | -0.1779% | -4.0% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.00167 | 99.8% | -0.1669% | -3.8% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | -0.00182 | 86.9% | -0.1579% | -3.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00114 | 130.4% | 0.1485% | 3.4% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00082 | 168.1% | 0.1386% | 3.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.03 | -0.33 | -0.52 |

## Trials

Trials in this window, every evaluation counted: **67,181**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
