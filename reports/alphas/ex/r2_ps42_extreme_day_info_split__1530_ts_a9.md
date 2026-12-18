# r2_ps42_extreme_day_info_split__1530_ts_a9

__1530_ts with the fade at ages 1 .. 9.

Family PS, catalogue idea PS42; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.84** |
| Sharpe, gross, unsmoothed | 0.84 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.76 / 0.76 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.85 / 0.85 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 45% / 17% / 6% |
| rank IC (1 session ahead), mean | 0.0015 |
| IC information ratio, annualised | 0.88 |
| IC t-stat (Newey-West, 10 lags) | 2.23 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0066 / 2.51 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.39 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.28 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.18 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.12 |
| Sharpe, net, traded one session later | -0.37 |
| Sharpe, net of the cost model ($100M) | -0.76 |
| annual return, net of 5 bps | -0.31% |
| daily turnover | 4.3% |
| cost-model cost a year | 1.51% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.28% / 0.22% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 93% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.79.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.84 | 0.98 |
| best-gross half-life | 0 | 2 |
| Sharpe, gross, unsmoothed | 0.84 | 0.95 |
| residual Sharpe after momentum and reversal | 0.76 | 0.84 |
| Sharpe, gross, returns clipped at ±30% | 0.85 | 0.97 |
| rank IC x 100 | 0.15 | 0.15 |
| IC t-stat | 2.23 | 2.05 |
| P&L t-stat, gross, unsmoothed | 2.39 | 2.94 |
| Sharpe, gross, best-net half-life | 0.28 | 0.60 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.18 | 0.35 |
| best-net half-life | 60 | 60 |
| style R² | 0.13 | 0.42 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.84 | **0.76** | 0.02 | 0.21 | 0.01 |
| unsmoothed (h0) | 0.84 | 0.76 | 0.02 | 0.21 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.20 | 0.17 | -0.03 | -0.07 | 0.01 | 0.16 | -0.01 | -0.18 | 0.06 | -0.04 | 0.03 | 0.08 | 0.16 | 0.11 | 0.01 | 0.13 | -0.72 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.12 | 0.84 | -8.30% | 14.31% | 113.5% |
| 2 | -0.49 | 0.78 | -2.14% | 5.30% | 42.1% |
| 5 | -0.54 | 0.43 | -1.69% | 2.78% | 22.1% |
| 10 | -0.48 | 0.28 | -1.19% | 1.64% | 13.0% |
| 20 | -0.38 | 0.21 | -0.82% | 1.02% | 8.1% |
| 40 | -0.24 | 0.26 | -0.43% | 0.64% | 5.1% |
| 60 | -0.18 | 0.28 | -0.31% | 0.54% | 4.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.15 | 0.06 | 0.04 | 0.07 | -0.00 | 0.11 | 0.07 | 0.09 | -0.03 | -0.03 | 0.10 | 0.08 | 0.06 | -0.03 | 0.10 | 0.05 | -0.00 | -0.00 | -0.02 | -0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.38 | 1.20 | -0.74 | 1.20 | -0.74 | 0.62 | -0.02 |
| 2013 | 0.06 | 2.86 | -0.35 | 2.86 | -0.35 | 0.07 | -0.70 |
| 2014 | -0.20 | -0.83 | -3.31 | -0.83 | -3.31 | -0.07 | -0.63 |
| 2015 | 0.03 | 1.82 | -0.34 | 1.82 | -0.34 | 0.27 | -0.26 |
| 2016 | 0.19 | 0.01 | -1.89 | 0.01 | -1.89 | -0.69 | -1.25 |
| 2017 | 0.24 | -0.35 | -2.30 | -0.35 | -2.30 | 0.70 | 0.17 |
| 2018 | 0.03 | -0.84 | -3.21 | -0.84 | -3.21 | 0.41 | -0.28 |
| 2019 | 0.09 | 2.26 | 0.17 | 2.26 | 0.17 | 0.33 | -0.19 |
| 2020 | 0.66 | 1.92 | 0.62 | 1.92 | 0.62 | 0.88 | 0.62 |
| 2021 | 0.17 | 0.71 | -0.61 | 0.71 | -0.61 | -0.17 | -0.61 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.84

- Top 1% of name-days: 45% of the gross P&L (17% of the absolute contributions); top 10 names: 6%.
- Returns clipped at ±30%: gross Sharpe 0.85 (return a year 5.98% against 6.24%).
- Against the market: long side 0.55% a year (Sharpe 0.10), short side 5.67% (Sharpe 1.08; positive = its names lagged the market); long share 9%. Raw: long 6.59%, short -0.35%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 42% | 2.61% | 0.56 | 0.34 |
| mid | 46% | 2.87% | 0.66 | 0.31 |
| high | 12% | 0.76% | 0.21 | 0.28 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ITCI@2014-01-31 | ITCI | 0.457% | 7.3% | 73 |
| IPOC@2020-06-12 | CLOV | 0.414% | 6.6% | 3 |
| UNA@2004-01-02 | IN | -0.295% | -4.7% | 18 |
| AERI@2013-10-25 | AERI | 0.280% | 4.5% | 79 |
| ESPR@2013-06-26 | ESPR | -0.275% | -4.4% | 104 |
| REGI@2012-01-19 | REGI | 0.268% | 4.3% | 133 |
| DVAX@2004-02-19 | DVAX | -0.245% | -3.9% | 40 |
| APLS@2017-11-09 | APLS | -0.244% | -3.9% | 32 |
| IDIX@2004-07-22 | IDIX | 0.238% | 3.8% | 5 |
| AKN@2004-11-24 | AKRX | -0.232% | -3.7% | 87 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-06-08 | IPOC@2020-06-12 | CLOV | 0.06074 | 85.8% | 5.2126% | 8.4% |  |
| 2012-04-18 | UNA@2004-01-02 | IN | 0.11806 | -27.6% | -3.2529% | -5.2% |  |
| 2016-09-06 | DVAX@2004-02-19 | DVAX | -0.10512 | 28.3% | -2.9772% | -4.8% |  |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | -0.03160 | 74.1% | -2.3429% | -3.8% |  |
| 2019-12-17 | REGI@2012-01-19 | REGI | 0.08512 | 26.9% | 2.2916% | 3.7% |  |
| 2021-06-03 | BBBY@2004-01-02 | BBBY | 0.07652 | -27.8% | -2.1282% | -3.4% |  |
| 2012-01-10 | IDIX@2004-07-22 | IDIX | 0.08545 | 24.2% | 2.0699% | 3.3% |  |
| 2015-11-24 | WFR@2004-01-02 | SUNE | 0.04704 | 37.3% | 1.7563% | 2.8% |  |
| 2019-12-10 | SGMO@2004-01-02 | SGMO | -0.13872 | -12.2% | 1.6886% | 2.7% |  |
| 2021-12-27 | BBIO@2019-06-27 | BBIO | -0.02331 | -72.0% | 1.6777% | 2.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.15 | 0.15 | 0.09 |

## Trials

Trials in this window, every evaluation counted: **38,334**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
