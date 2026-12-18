# r2_ps3_rev_open_to_open__k5

Minus the 5-day open-to-open residual move over sigma*sqrt(5).

Family PS, catalogue idea PS3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.87** |
| Sharpe, gross, unsmoothed | 0.87 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.50 / 0.50 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.90 / 0.90 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 55% / 12% / 1% |
| rank IC (1 session ahead), mean | 0.0013 |
| IC information ratio, annualised | 0.31 |
| IC t-stat (Newey-West, 10 lags) | 0.88 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0013 / 0.88 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.12 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.71 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.05 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.40 |
| Sharpe, net, traded one session later | -0.08 |
| Sharpe, net of the cost model ($100M) | -0.83 |
| annual return, net of 5 bps | 0.20% |
| daily turnover | 18.0% |
| cost-model cost a year | 5.61% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.55% / 1.17% |
| beta to the equal-weighted market | 0.07 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.87 | 0.70 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.87 | 0.70 |
| residual Sharpe after momentum and reversal | 0.50 | 0.25 |
| Sharpe, gross, returns clipped at ±30% | 0.90 | 0.73 |
| rank IC x 100 | 0.13 | 0.25 |
| IC t-stat | 0.88 | 1.27 |
| P&L t-stat, gross, unsmoothed | 2.12 | 1.86 |
| Sharpe, gross, best-net half-life | 0.71 | 0.38 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.05 | 0.03 |
| best-net half-life | 10 | 20 |
| style R² | 0.58 | 0.59 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.87 | **0.50** | 0.01 | 0.91 | 0.96 |
| unsmoothed (h0) | 0.87 | 0.50 | 0.01 | 0.91 | 0.96 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.37 | 0.37 | 0.03 | -0.11 | 0.07 | 0.26 | -0.27 | -0.61 | -0.05 | -0.29 | 0.15 | 0.27 | 0.18 | 0.20 | -0.03 | 0.58 | -1.02 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.40 | 0.87 | -4.85% | 7.63% | 60.5% |
| 2 | -0.43 | 0.81 | -1.54% | 4.21% | 33.4% |
| 5 | -0.12 | 0.76 | -0.45% | 3.02% | 24.0% |
| 10 | 0.05 | 0.71 | 0.20% | 2.27% | 18.0% |
| 20 | 0.04 | 0.52 | 0.16% | 1.69% | 13.4% |
| 40 | -0.09 | 0.26 | -0.41% | 1.27% | 10.1% |
| 60 | -0.19 | 0.11 | -0.85% | 1.10% | 8.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.13 | 0.13 | 0.02 | -0.05 | -0.11 | -0.11 | -0.09 | -0.04 | 0.03 | 0.14 | 0.04 | 0.03 | -0.02 | -0.06 | -0.09 | 0.01 | -0.08 | -0.09 | -0.06 | -0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.19 | 1.68 | -3.28 | 1.68 | -3.28 | 1.86 | 0.74 |
| 2013 | 0.37 | 1.96 | -3.74 | 1.96 | -3.74 | -0.09 | -1.43 |
| 2014 | -0.09 | -0.59 | -4.12 | -0.59 | -4.12 | -0.64 | -1.48 |
| 2015 | -0.04 | 0.46 | -2.69 | 0.46 | -2.69 | -0.85 | -1.61 |
| 2016 | -0.42 | -0.43 | -3.82 | -0.43 | -3.82 | 1.26 | 0.33 |
| 2017 | 0.41 | 1.04 | -3.07 | 1.04 | -3.07 | 1.18 | 0.08 |
| 2018 | 0.29 | 1.40 | -2.35 | 1.40 | -2.35 | 0.37 | -0.66 |
| 2019 | -0.49 | -0.54 | -3.95 | -0.54 | -3.95 | 1.85 | 0.89 |
| 2020 | 0.83 | 2.22 | 1.22 | 2.22 | 1.22 | 1.18 | 0.88 |
| 2021 | 0.30 | 0.98 | -0.88 | 0.98 | -0.88 | 1.33 | 0.75 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.87

- Top 1% of name-days: 55% of the gross P&L (12% of the absolute contributions); top 10 names: 1%.
- Returns clipped at ±30%: gross Sharpe 0.90 (return a year 3.04% against 3.03%).
- Against the market: long side 1.70% a year (Sharpe 0.92), short side 1.33% (Sharpe 0.77; positive = its names lagged the market); long share 56%. Raw: long 9.58%, short -6.55%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 24% | 0.72% | 0.57 | 0.34 |
| mid | 43% | 1.30% | 0.91 | 0.34 |
| high | 33% | 1.01% | 0.71 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.049% | -1.6% | 2285 |
| CWEI@2004-01-02 |  | -0.035% | -1.1% | 1337 |
| BWS@2004-01-02 | CAL | 0.031% | 1.0% | 2517 |
| CHRS@2014-11-06 | CHRS | 0.031% | 1.0% | 1491 |
| GCO@2004-01-02 | GCO | 0.030% | 1.0% | 2517 |
| NX@2008-04-24 | NX | 0.028% | 0.9% | 2517 |
| PLNT@2015-08-06 | PLNT | 0.027% | 0.9% | 1342 |
| HOLI@2008-08-01 | HOLI | 0.027% | 0.9% | 2390 |
| MXWL@2004-01-02 | MXWL | -0.026% | -0.9% | 901 |
| AVII@2004-01-02 | SRPT | -0.025% | -0.8% | 2322 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00076 | 281.1% | -0.2126% | -0.7% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00123 | 134.8% | -0.1652% | -0.5% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00162 | 95.2% | -0.1543% | -0.5% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00087 | 171.6% | 0.1497% | 0.5% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00063 | 199.7% | -0.1268% | -0.4% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00088 | 140.1% | 0.1227% | 0.4% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00083 | 145.0% | 0.1197% | 0.4% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00098 | 119.6% | 0.1169% | 0.4% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00126 | 92.7% | -0.1168% | -0.4% |  |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | -0.00133 | -85.4% | 0.1139% | 0.4% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.10 | 0.12 | 0.37 |

## Trials

Trials in this window, every evaluation counted: **7,072**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
