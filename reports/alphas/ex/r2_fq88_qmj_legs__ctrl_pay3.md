# r2_fq88_qmj_legs__ctrl_pay3

Control (PAY component): 3-year net payout / 3-year gross profit.

Family FU-Q, catalogue idea FQ88; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.05** |
| Sharpe, gross, unsmoothed | 0.05 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.34 / 0.34 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.02 / 0.02 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 322% / 12% / -299% |
| rank IC (1 session ahead), mean | 0.0010 |
| IC information ratio, annualised | 0.22 |
| IC t-stat (Newey-West, 10 lags) | 0.68 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 18% |
| event IC (scored names only), mean / t-stat | 0.0022 / 1.98 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.14 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.05 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.19 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.19 |
| Sharpe, net, traded one session later | -0.19 |
| Sharpe, net of the cost model ($100M) | -0.47 |
| annual return, net of 5 bps | -0.55% |
| daily turnover | 3.4% |
| cost-model cost a year | 1.21% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.28% / -1.16% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 47% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.58.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.05 | -0.13 |
| best-gross half-life | 0 | 60 |
| Sharpe, gross, unsmoothed | 0.05 | -0.14 |
| residual Sharpe after momentum and reversal | 0.34 | 0.08 |
| Sharpe, gross, returns clipped at ±30% | 0.02 | -0.08 |
| rank IC x 100 | 0.10 | 0.50 |
| IC t-stat | 0.68 | 2.32 |
| P&L t-stat, gross, unsmoothed | 0.14 | -0.42 |
| Sharpe, gross, best-net half-life | 0.05 | -0.13 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.19 | -0.27 |
| best-net half-life | 0 | 60 |
| style R² | 0.63 | 0.80 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.05 | **0.34** | -0.35 | -0.03 | 0.31 |
| unsmoothed (h0) | 0.05 | 0.34 | -0.35 | -0.03 | 0.31 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.05 | 0.06 | -0.37 | 0.02 | 0.01 | -0.19 | -0.53 | 0.05 | -0.49 | 0.06 | 0.48 | 0.35 | 0.48 | 0.31 | -0.42 | 0.63 | -0.16 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.19 | 0.05 | -0.55% | 0.43% | 3.4% |
| 2 | -0.20 | 0.01 | -0.58% | 0.36% | 2.8% |
| 5 | -0.22 | -0.01 | -0.61% | 0.34% | 2.7% |
| 10 | -0.25 | -0.04 | -0.69% | 0.32% | 2.6% |
| 20 | -0.25 | -0.04 | -0.69% | 0.32% | 2.5% |
| 40 | -0.21 | -0.00 | -0.57% | 0.31% | 2.4% |
| 60 | -0.21 | 0.01 | -0.54% | 0.31% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.10 | 0.09 | 0.09 | 0.09 | 0.09 | 0.08 | 0.08 | 0.08 | 0.08 | 0.08 | 0.08 | 0.07 | 0.06 | 0.06 | 0.06 | 0.06 | 0.06 | 0.06 | 0.06 | 0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.21 | -0.27 | -0.73 | -0.27 | -0.73 | -0.27 | -0.73 |
| 2013 | 0.10 | -1.07 | -1.62 | -1.07 | -1.62 | -1.07 | -1.62 |
| 2014 | 0.53 | -0.13 | -0.54 | -0.13 | -0.54 | -0.13 | -0.54 |
| 2015 | 0.00 | -0.17 | -0.42 | -0.17 | -0.42 | -0.17 | -0.42 |
| 2016 | 0.85 | 2.32 | 2.09 | 2.32 | 2.09 | 2.32 | 2.09 |
| 2017 | 0.23 | 0.03 | -0.26 | 0.03 | -0.26 | 0.03 | -0.26 |
| 2018 | -0.39 | -1.21 | -1.49 | -1.21 | -1.49 | -1.21 | -1.49 |
| 2019 | -0.24 | 0.55 | 0.31 | 0.55 | 0.31 | 0.55 | 0.31 |
| 2020 | -0.94 | -1.16 | -1.31 | -1.16 | -1.31 | -1.16 | -1.31 |
| 2021 | 0.61 | 1.20 | 1.03 | 1.20 | 1.03 | 1.20 | 1.03 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.05

- Top 1% of name-days: 322% of the gross P&L (12% of the absolute contributions); top 10 names: -299%.
- Returns clipped at ±30%: gross Sharpe 0.02 (return a year 0.06% against 0.13%).
- Against the market: long side 1.28% a year (Sharpe 0.76), short side -1.16% (Sharpe -0.50; positive = its names lagged the market); long share 1122%. Raw: long 9.15%, short -9.02%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -137% | -0.18% | -0.17 | 0.31 |
| mid | 25% | 0.03% | 0.03 | 0.33 |
| high | 212% | 0.28% | 0.20 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.160% | -123.1% | 2273 |
| AMZN@2004-01-02 | AMZN | -0.092% | -71.0% | 2517 |
| PLXS@2004-01-02 | PLXS | 0.085% | 65.8% | 2454 |
| CRM@2004-06-23 | CRM | -0.083% | -64.1% | 2517 |
| DXCM@2005-04-14 | DXCM | -0.079% | -61.0% | 2279 |
| MANH@2004-01-02 | MANH | 0.078% | 60.4% | 2230 |
| CENX@2004-01-02 | CENX | 0.078% | 59.7% | 1719 |
| ENPH@2012-03-30 | ENPH | -0.074% | -57.2% | 989 |
| DHR@2004-01-02 | DHR | -0.071% | -54.5% | 2416 |
| MCHP@2004-01-02 | MCHP | -0.071% | -54.4% | 2413 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-11-01 | CMVT@2004-01-02 | CMVT | -0.00485 | -48.4% | 0.2351% | 18.1% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00187 | 124.5% | 0.2332% | 18.0% |  |
| 2015-01-16 | ASPS@2009-08-10 | ASPS | 0.00414 | 50.6% | 0.2094% | 16.1% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.00200 | 99.8% | -0.1994% | -15.4% |  |
| 2021-01-25 | AXK@2004-01-02 | AXDX | 0.00387 | 47.6% | 0.1842% | 14.2% |  |
| 2012-10-17 | CYMI@2004-01-02 | CYMI | -0.00350 | 49.4% | -0.1728% | -13.3% |  |
| 2021-06-02 | PETS@2004-01-23 | PETS | 0.00291 | 58.4% | 0.1697% | 13.1% |  |
| 2020-03-19 | FLR@2004-01-02 | FLR | 0.00219 | 76.2% | 0.1667% | 12.9% |  |
| 2012-04-19 | MLNX@2007-02-08 | MLNX | -0.00319 | 52.1% | -0.1665% | -12.8% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | 0.00187 | 87.7% | 0.1642% | 12.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.00 | -0.03 | 0.26 |

## Trials

Trials in this window, every evaluation counted: **86,501**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
