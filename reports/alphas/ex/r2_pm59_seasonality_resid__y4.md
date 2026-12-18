# r2_pm59_seasonality_resid__y4

enow over year 4 only (lag profile).

Family PM, catalogue idea PM59; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.22** |
| Sharpe, gross, unsmoothed | 0.22 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.16 / 0.16 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.19 / 0.19 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 31% / 13% / -13% |
| rank IC (1 session ahead), mean | 0.0012 |
| IC information ratio, annualised | 0.57 |
| IC t-stat (Newey-West, 10 lags) | 1.88 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0012 / 1.88 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.76 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.09 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.41 |
| Sharpe, net of 5 bps/side, best-gross half-life | -2.53 |
| Sharpe, net, traded one session later | -0.41 |
| Sharpe, net of the cost model ($100M) | -0.90 |
| annual return, net of 5 bps | -0.65% |
| daily turnover | 4.3% |
| cost-model cost a year | 1.33% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.36% / -0.21% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 89% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.80.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.22 | 0.17 |
| best-gross half-life | 0 | 20 |
| Sharpe, gross, unsmoothed | 0.22 | 0.13 |
| residual Sharpe after momentum and reversal | 0.16 | 0.23 |
| Sharpe, gross, returns clipped at ±30% | 0.19 | 0.13 |
| rank IC x 100 | 0.12 | 0.15 |
| IC t-stat | 1.88 | 1.75 |
| P&L t-stat, gross, unsmoothed | 0.76 | 0.43 |
| Sharpe, gross, best-net half-life | 0.09 | 0.13 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.41 | -0.24 |
| best-net half-life | 60 | 60 |
| style R² | 0.10 | 0.34 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.22 | **0.16** | 0.03 | 0.01 | 0.01 |
| unsmoothed (h0) | 0.22 | 0.16 | 0.03 | 0.01 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | -0.02 | 0.08 | 0.08 | -0.06 | -0.05 | 0.15 | 0.02 | 0.18 | -0.03 | -0.16 | -0.19 | -0.10 | -0.14 | 0.17 | 0.10 | -0.38 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.53 | 0.22 | -3.73% | 3.81% | 30.2% |
| 2 | -1.34 | 0.01 | -2.00% | 1.77% | 14.0% |
| 5 | -1.07 | -0.06 | -1.62% | 1.28% | 10.1% |
| 10 | -0.83 | -0.01 | -1.27% | 1.00% | 8.0% |
| 20 | -0.61 | 0.06 | -0.95% | 0.78% | 6.2% |
| 40 | -0.46 | 0.10 | -0.72% | 0.62% | 4.9% |
| 60 | -0.41 | 0.09 | -0.65% | 0.55% | 4.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.12 | 0.09 | 0.06 | 0.02 | 0.00 | 0.01 | 0.02 | 0.02 | -0.01 | -0.01 | -0.01 | 0.02 | 0.01 | 0.00 | -0.01 | -0.00 | 0.01 | -0.03 | -0.02 | -0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.03 | -0.23 | -3.95 | -0.23 | -3.95 | -1.64 | -2.28 |
| 2013 | 0.08 | 0.59 | -3.81 | 0.59 | -3.81 | 0.55 | -0.25 |
| 2014 | -0.01 | 1.15 | -2.54 | 1.15 | -2.54 | -0.52 | -1.16 |
| 2015 | 0.35 | 0.77 | -2.62 | 0.77 | -2.62 | 0.56 | -0.06 |
| 2016 | 0.40 | 1.03 | -2.02 | 1.03 | -2.02 | -1.21 | -1.76 |
| 2017 | 0.54 | 1.24 | -1.95 | 1.24 | -1.95 | 0.58 | 0.01 |
| 2018 | -0.03 | 0.11 | -2.19 | 0.11 | -2.19 | -0.69 | -1.21 |
| 2019 | 0.11 | 0.48 | -2.20 | 0.48 | -2.20 | 0.81 | 0.40 |
| 2020 | 0.05 | -0.04 | -1.75 | -0.04 | -1.75 | 1.14 | 0.78 |
| 2021 | -0.24 | -1.76 | -4.16 | -1.76 | -4.16 | 0.35 | -0.06 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.22

- Top 1% of name-days: 31% of the gross P&L (13% of the absolute contributions); top 10 names: -13%.
- Returns clipped at ±30%: gross Sharpe 0.19 (return a year 0.27% against 0.33%).
- Against the market: long side 0.54% a year (Sharpe 0.53), short side -0.21% (Sharpe -0.20; positive = its names lagged the market); long share 165%. Raw: long 8.41%, short -8.08%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 111% | 0.36% | 0.40 | 0.34 |
| mid | -6% | -0.02% | -0.02 | 0.33 |
| high | -5% | -0.02% | -0.02 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ITMN@2004-01-02 |  | 0.043% | 13.3% | 691 |
| ZGNX@2010-11-23 | ZGNX | 0.038% | 11.6% | 1574 |
| TDSC@2004-01-02 | DDD | -0.034% | -10.2% | 2434 |
| PLUG@2004-01-02 | PLUG | -0.031% | -9.5% | 442 |
| ITEK@2015-02-18 | RCKT | -0.031% | -9.5% | 483 |
| MBI@2004-01-02 | MBI | -0.031% | -9.4% | 2517 |
| OMER@2009-10-08 | OMER | 0.030% | 9.2% | 1742 |
| CZR@2012-02-08 |  | 0.028% | 8.6% | 1130 |
| ANGI@2011-11-17 | ANGI | -0.027% | -8.4% | 1510 |
| TCK@2006-06-29 | TECK | -0.027% | -8.4% | 2434 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00254 | 170.8% | 0.4345% | 13.3% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00154 | 230.9% | 0.3558% | 10.9% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00205 | 172.2% | 0.3532% | 10.8% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00216 | 99.8% | 0.2160% | 6.6% |  |
| 2020-03-19 | GES@2004-01-02 | GES | -0.00141 | 124.5% | -0.1750% | -5.3% |  |
| 2020-12-09 | ITEK@2015-02-18 | RCKT | -0.00209 | 83.4% | -0.1740% | -5.3% |  |
| 2020-09-09 | ITCI@2014-01-31 | ITCI | -0.00233 | 72.9% | -0.1698% | -5.2% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00151 | 112.4% | -0.1693% | -5.2% |  |
| 2020-09-08 | CRBP@2015-04-16 | CRBP | 0.00221 | -75.9% | -0.1676% | -5.1% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00122 | 121.7% | -0.1484% | -4.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.28 | 0.02 | 0.08 |

## Trials

Trials in this window, every evaluation counted: **45,222**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
