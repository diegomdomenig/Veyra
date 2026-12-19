# r2_pa32_fresh_divergence__speed

PA32 weighting open gaps by the speed of opening, |z(d) - z(d-2)|, instead of the age decay.

Family PX-A, catalogue idea PA32; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.46** |
| Sharpe, gross, unsmoothed | 0.46 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.61 / 0.61 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.48 / 0.48 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 119% / 11% / -0% |
| rank IC (1 session ahead), mean | -0.0025 |
| IC information ratio, annualised | -0.61 |
| IC t-stat (Newey-West, 10 lags) | -1.73 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0025 / -1.73 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.29 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.20 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.24 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.80 |
| Sharpe, net, traded one session later | -0.31 |
| Sharpe, net of the cost model ($100M) | -0.72 |
| annual return, net of 5 bps | -0.78% |
| daily turnover | 9.5% |
| cost-model cost a year | 2.75% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.69% / -0.03% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 91% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.46 | 0.43 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.46 | 0.43 |
| residual Sharpe after momentum and reversal | 0.61 | 0.34 |
| Sharpe, gross, returns clipped at ±30% | 0.48 | 0.44 |
| rank IC x 100 | -0.25 | -0.27 |
| IC t-stat | -1.73 | -1.64 |
| P&L t-stat, gross, unsmoothed | 1.29 | 1.25 |
| Sharpe, gross, best-net half-life | 0.20 | 0.18 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.24 | -0.05 |
| best-net half-life | 5 | 10 |
| style R² | 0.76 | 0.77 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.46 | **0.61** | -0.43 | 0.39 | 0.73 |
| unsmoothed (h0) | 0.46 | 0.61 | -0.43 | 0.39 | 0.73 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.26 | 0.31 | -0.09 | -0.09 | 0.08 | 0.17 | -0.72 | -0.30 | -0.23 | -0.32 | 0.30 | 0.37 | 0.28 | 0.28 | -0.18 | 0.76 | -1.02 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.80 | 0.46 | -5.13% | 6.20% | 49.2% |
| 2 | -0.44 | 0.32 | -1.37% | 2.12% | 16.8% |
| 5 | -0.24 | 0.20 | -0.78% | 1.19% | 9.5% |
| 10 | -0.24 | 0.07 | -0.82% | 0.81% | 6.4% |
| 20 | -0.30 | -0.07 | -1.07% | 0.58% | 4.6% |
| 40 | -0.36 | -0.18 | -1.40% | 0.45% | 3.6% |
| 60 | -0.40 | -0.23 | -1.59% | 0.41% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.25 | -0.28 | -0.29 | -0.32 | -0.32 | -0.30 | -0.32 | -0.30 | -0.31 | -0.30 | -0.28 | -0.32 | -0.34 | -0.37 | -0.36 | -0.34 | -0.36 | -0.36 | -0.40 | -0.43 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.29 | 1.79 | -1.42 | 1.79 | -1.42 | 1.36 | 0.78 |
| 2013 | -0.15 | 0.20 | -4.05 | 0.20 | -4.05 | -0.07 | -0.85 |
| 2014 | -0.25 | -0.37 | -3.97 | -0.37 | -3.97 | -0.11 | -0.79 |
| 2015 | -1.18 | -1.89 | -4.60 | -1.89 | -4.60 | -1.74 | -2.24 |
| 2016 | 0.17 | 1.53 | -1.67 | 1.53 | -1.67 | 1.87 | 1.25 |
| 2017 | -0.33 | -0.04 | -3.30 | -0.04 | -3.30 | -0.44 | -1.05 |
| 2018 | -0.64 | -0.19 | -3.33 | -0.19 | -3.33 | -0.61 | -1.18 |
| 2019 | 0.34 | 1.54 | -1.12 | 1.54 | -1.12 | 0.93 | 0.44 |
| 2020 | -0.28 | 1.10 | 0.03 | 1.10 | 0.03 | 0.53 | 0.30 |
| 2021 | -0.45 | 0.48 | -1.86 | 0.48 | -1.86 | 0.15 | -0.30 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.46

- Top 1% of name-days: 119% of the gross P&L (11% of the absolute contributions); top 10 names: -0%.
- Returns clipped at ±30%: gross Sharpe 0.48 (return a year 1.35% against 1.32%).
- Against the market: long side 0.94% a year (Sharpe 0.63), short side 0.38% (Sharpe 0.25; positive = its names lagged the market); long share 71%. Raw: long 8.82%, short -7.50%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 58% | 0.77% | 0.72 | 0.33 |
| mid | 13% | 0.18% | 0.16 | 0.33 |
| high | 28% | 0.38% | 0.30 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| INSM@2004-01-02 | INSM | 0.036% | 2.7% | 1999 |
| GME@2004-01-02 | GME | -0.036% | -2.7% | 2273 |
| ICPT@2012-10-11 | ICPT | -0.034% | -2.5% | 1987 |
| LNG@2004-01-02 | LNG | -0.031% | -2.4% | 2478 |
| SGMO@2004-01-02 | SGMO | 0.029% | 2.2% | 1886 |
| MGNX@2013-10-10 | MGNX | 0.028% | 2.2% | 1485 |
| HTI@2004-11-01 | HALO | 0.028% | 2.1% | 2517 |
| OXY@2004-01-02 | OXY | 0.027% | 2.0% | 2515 |
| XEC@2004-01-02 |  | -0.026% | -1.9% | 2454 |
| AMC@2013-12-18 | AMC | -0.025% | -1.9% | 1464 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00061 | 281.1% | -0.1727% | -1.3% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00095 | 170.8% | 0.1628% | 1.2% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00090 | 171.6% | 0.1542% | 1.2% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00156 | 95.2% | -0.1487% | -1.1% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00072 | 193.5% | -0.1392% | -1.1% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00113 | 119.6% | 0.1347% | 1.0% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00103 | 130.4% | 0.1346% | 1.0% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.00129 | 99.8% | -0.1282% | -1.0% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00092 | 134.8% | -0.1242% | -0.9% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00084 | 145.0% | 0.1221% | 0.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.19 | -0.33 | -0.27 |

## Trials

Trials in this window, every evaluation counted: **73,299**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
