# r2_pr2_lowrisk_short_leg_kink__p4

Smooth convex form: minus the iv63 percentile to the 4th, z-scored.

Family PX-R, catalogue idea PR2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.49** |
| Sharpe, gross, unsmoothed | 0.49 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.47 / 0.45 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.56 / 0.55 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -198% / 14% / -18% |
| rank IC (1 session ahead), mean | 0.0046 |
| IC information ratio, annualised | 1.20 |
| IC t-stat (Newey-West, 10 lags) | 3.98 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0046 / 3.97 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.59 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.47 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.23 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.12 |
| Sharpe, net, traded one session later | 0.24 |
| Sharpe, net of the cost model ($100M) | -0.02 |
| annual return, net of 5 bps | 0.56% |
| daily turnover | 2.6% |
| cost-model cost a year | 0.95% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.15% / -0.08% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 89% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.50.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.49 | -0.04 |
| best-gross half-life | 2 | 60 |
| Sharpe, gross, unsmoothed | 0.49 | -0.04 |
| residual Sharpe after momentum and reversal | 0.47 | 0.13 |
| Sharpe, gross, returns clipped at ±30% | 0.56 | 0.07 |
| rank IC x 100 | 0.46 | 0.99 |
| IC t-stat | 3.98 | 4.44 |
| P&L t-stat, gross, unsmoothed | 1.59 | -0.13 |
| Sharpe, gross, best-net half-life | 0.47 | -0.04 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.23 | -0.12 |
| best-net half-life | 60 | 60 |
| style R² | 0.52 | 0.88 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.49 | **0.47** | -0.06 | 0.05 | 0.02 |
| unsmoothed (h0) | 0.49 | 0.45 | -0.05 | 0.07 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.18 | 0.06 | -0.50 | 0.14 | -0.00 | -0.42 | -0.21 | -0.01 | -0.09 | 0.10 | 0.08 | 0.20 | 0.39 | 0.11 | -0.26 | 0.52 | -0.04 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.07 | 0.49 | -0.16% | 1.07% | 8.5% |
| 2 | 0.12 | 0.49 | 0.27% | 0.64% | 5.0% |
| 5 | 0.16 | 0.48 | 0.37% | 0.51% | 4.1% |
| 10 | 0.17 | 0.46 | 0.41% | 0.44% | 3.5% |
| 20 | 0.19 | 0.46 | 0.46% | 0.39% | 3.1% |
| 40 | 0.21 | 0.46 | 0.51% | 0.35% | 2.8% |
| 60 | 0.23 | 0.47 | 0.56% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.46 | 0.46 | 0.44 | 0.44 | 0.45 | 0.47 | 0.47 | 0.46 | 0.46 | 0.44 | 0.44 | 0.43 | 0.41 | 0.41 | 0.41 | 0.41 | 0.42 | 0.40 | 0.40 | 0.38 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.59 | 1.19 | 0.64 | 1.22 | 0.39 | 0.88 | 0.51 |
| 2013 | 0.44 | 0.34 | -0.19 | 0.32 | -0.50 | 0.42 | 0.07 |
| 2014 | 0.12 | -0.04 | -0.56 | -0.10 | -0.89 | 0.68 | 0.38 |
| 2015 | 0.33 | 1.17 | 0.73 | 1.29 | 0.62 | 1.25 | 0.98 |
| 2016 | 0.78 | 0.43 | 0.04 | 0.25 | -0.31 | 0.99 | 0.73 |
| 2017 | 0.33 | -0.19 | -0.66 | -0.24 | -0.92 | 0.01 | -0.27 |
| 2018 | 0.30 | 0.69 | 0.14 | 0.93 | 0.10 | 0.36 | 0.04 |
| 2019 | 0.73 | 0.80 | 0.42 | 0.96 | 0.38 | 0.40 | 0.16 |
| 2020 | -0.05 | -0.54 | -0.80 | -0.56 | -0.93 | -1.01 | -1.20 |
| 2021 | 1.04 | 1.56 | 1.31 | 1.51 | 1.14 | 1.55 | 1.39 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.49

- Top 1% of name-days: -198% of the gross P&L (14% of the absolute contributions); top 10 names: -18%.
- Returns clipped at ±30%: gross Sharpe 0.56 (return a year 1.32% against 1.16%).
- Against the market: long side 1.22% a year (Sharpe 0.96), short side -0.16% (Sharpe -0.10; positive = its names lagged the market); long share 115%. Raw: long 9.07%, short -7.91%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 75% | 0.87% | 0.69 | 0.32 |
| mid | 36% | 0.42% | 0.37 | 0.34 |
| high | -11% | -0.13% | -0.13 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.069% | -6.0% | 2517 |
| NVAX@2004-01-02 | NVAX | 0.059% | 5.1% | 985 |
| EXAS@2004-01-02 | EXAS | -0.057% | -4.9% | 2517 |
| CVNA@2017-04-28 | CVNA | -0.055% | -4.7% | 857 |
| SM@2004-01-02 | SM | -0.047% | -4.1% | 2307 |
| APA@2004-01-02 | APA | 0.047% | 4.1% | 2496 |
| W@2014-10-02 | W | -0.043% | -3.7% | 1528 |
| SGMS@2004-01-02 | SGMS | -0.040% | -3.4% | 2517 |
| PAYC@2014-04-15 | PAYC | 0.037% | 3.2% | 1655 |
| PENN@2004-01-02 | PENN | -0.037% | -3.2% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-06-09 | IDIX@2004-07-22 | IDIX | -0.00102 | 229.0% | -0.2347% | -2.0% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00098 | 199.7% | 0.1964% | 1.7% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00103 | 168.1% | -0.1730% | -1.5% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00112 | 151.2% | -0.1691% | -1.5% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00149 | 112.2% | 0.1670% | 1.4% |  |
| 2020-03-17 | NVAX@2004-01-02 | NVAX | 0.00420 | 37.5% | 0.1574% | 1.4% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00147 | 103.9% | 0.1529% | 1.3% |  |
| 2020-03-18 | PCR@2004-01-02 | TPC | -0.00250 | 60.8% | -0.1524% | -1.3% |  |
| 2020-03-09 | APA@2004-01-02 | APA | -0.00274 | -53.9% | 0.1476% | 1.3% |  |
| 2014-01-07 | NBIX@2004-01-02 | NBIX | 0.00161 | 89.7% | 0.1443% | 1.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.49

- Top 1% of name-days: -196% of the gross P&L (14% of the absolute contributions); top 10 names: -10%.
- Returns clipped at ±30%: gross Sharpe 0.55 (return a year 1.30% against 1.16%).
- Against the market: long side 1.22% a year (Sharpe 0.95), short side -0.15% (Sharpe -0.09; positive = its names lagged the market); long share 114%. Raw: long 9.07%, short -7.90%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 68% | 0.80% | 0.63 | 0.32 |
| mid | 41% | 0.48% | 0.43 | 0.34 |
| high | -10% | -0.11% | -0.11 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.065% | -5.6% | 2517 |
| EXAS@2004-01-02 | EXAS | -0.057% | -4.9% | 2517 |
| NVAX@2004-01-02 | NVAX | 0.056% | 4.8% | 985 |
| CVNA@2017-04-28 | CVNA | -0.051% | -4.4% | 857 |
| APA@2004-01-02 | APA | 0.047% | 4.0% | 2496 |
| W@2014-10-02 | W | -0.045% | -3.9% | 1528 |
| SM@2004-01-02 | SM | -0.043% | -3.7% | 2307 |
| SGMS@2004-01-02 | SGMS | -0.040% | -3.4% | 2517 |
| AVII@2004-01-02 | SRPT | 0.039% | 3.4% | 2328 |
| PAYC@2014-04-15 | PAYC | 0.036% | 3.1% | 1655 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-06-09 | IDIX@2004-07-22 | IDIX | -0.00112 | 229.0% | -0.2567% | -2.2% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00092 | 199.7% | 0.1837% | 1.6% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00154 | 112.2% | 0.1730% | 1.5% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00114 | 151.2% | -0.1730% | -1.5% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00102 | 168.1% | -0.1708% | -1.5% |  |
| 2020-03-17 | NVAX@2004-01-02 | NVAX | 0.00442 | 37.5% | 0.1655% | 1.4% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00142 | 103.9% | 0.1478% | 1.3% |  |
| 2020-03-09 | APA@2004-01-02 | APA | -0.00273 | -53.9% | 0.1470% | 1.3% |  |
| 2014-01-07 | NBIX@2004-01-02 | NBIX | 0.00160 | 89.7% | 0.1434% | 1.2% |  |
| 2020-03-17 | WVE@2015-11-11 | WVE | 0.00268 | 52.8% | 0.1414% | 1.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.77 | 0.61 | 0.15 |

## Trials

Trials in this window, every evaluation counted: **1,990**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
