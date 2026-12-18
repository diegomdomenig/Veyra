# r2_pm59_seasonality_resid__ctrl_raw

Control: old seasonality shape on the capped years, mean raw 21-session window return of years 1-4.

Family PM, catalogue idea PM59; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.02** |
| Sharpe, gross, unsmoothed | 0.02 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.12 / -0.12 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.05 / 0.05 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -2008% / 13% / 63% |
| rank IC (1 session ahead), mean | 0.0029 |
| IC information ratio, annualised | 1.02 |
| IC t-stat (Newey-West, 10 lags) | 3.05 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0029 / 3.05 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.05 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.13 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.45 |
| Sharpe, net of 5 bps/side, best-gross half-life | -2.25 |
| Sharpe, net, traded one session later | -0.43 |
| Sharpe, net of the cost model ($100M) | -0.88 |
| annual return, net of 5 bps | -1.18% |
| daily turnover | 4.7% |
| cost-model cost a year | 1.74% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.12% / -0.46% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 97% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.02 | -0.13 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.02 | -0.13 |
| residual Sharpe after momentum and reversal | -0.12 | -0.22 |
| Sharpe, gross, returns clipped at ±30% | 0.05 | -0.11 |
| rank IC x 100 | 0.29 | 0.28 |
| IC t-stat | 3.05 | 2.29 |
| P&L t-stat, gross, unsmoothed | 0.05 | -0.42 |
| Sharpe, gross, best-net half-life | -0.13 | -0.27 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.45 | -0.53 |
| best-net half-life | 60 | 60 |
| style R² | 0.57 | 0.55 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.02 | **-0.12** | 0.12 | 0.01 | 0.09 |
| unsmoothed (h0) | 0.02 | -0.12 | 0.12 | 0.01 | 0.09 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.09 | 0.12 | 0.09 | -0.03 | -0.03 | 0.43 | -0.04 | 0.66 | -0.02 | -0.38 | -0.39 | -0.24 | -0.33 | 0.31 | 0.57 | -1.06 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.25 | 0.02 | -3.96% | 3.74% | 29.7% |
| 2 | -1.21 | -0.10 | -2.20% | 1.76% | 14.0% |
| 5 | -0.97 | -0.16 | -1.85% | 1.30% | 10.3% |
| 10 | -0.85 | -0.22 | -1.74% | 1.05% | 8.3% |
| 20 | -0.72 | -0.23 | -1.61% | 0.84% | 6.7% |
| 40 | -0.55 | -0.18 | -1.37% | 0.68% | 5.4% |
| 60 | -0.45 | -0.13 | -1.18% | 0.60% | 4.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.29 | 0.19 | 0.18 | 0.12 | 0.08 | 0.09 | 0.08 | 0.06 | 0.04 | 0.01 | 0.01 | 0.01 | 0.03 | -0.01 | -0.05 | -0.09 | -0.08 | -0.12 | -0.14 | -0.23 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.65 | 2.16 | -0.98 | 2.16 | -0.98 | -0.38 | -0.85 |
| 2013 | 0.32 | 0.70 | -2.72 | 0.70 | -2.72 | -1.15 | -1.70 |
| 2014 | 0.41 | 1.05 | -1.86 | 1.05 | -1.86 | 0.36 | -0.15 |
| 2015 | 1.08 | 2.48 | -0.05 | 2.48 | -0.05 | 1.66 | 1.27 |
| 2016 | 0.37 | 0.06 | -1.80 | 0.06 | -1.80 | -1.90 | -2.18 |
| 2017 | 1.21 | 2.57 | -0.17 | 2.57 | -0.17 | -1.06 | -1.54 |
| 2018 | 0.16 | -0.08 | -2.60 | -0.08 | -2.60 | -1.42 | -1.80 |
| 2019 | -0.69 | -2.83 | -5.23 | -2.83 | -5.23 | -0.54 | -0.85 |
| 2020 | -0.08 | -1.18 | -2.91 | -1.18 | -2.91 | 2.16 | 1.92 |
| 2021 | -0.51 | -1.86 | -3.53 | -1.86 | -3.53 | -0.27 | -0.48 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.02

- Top 1% of name-days: -2008% of the gross P&L (13% of the absolute contributions); top 10 names: 63%.
- Returns clipped at ±30%: gross Sharpe 0.05 (return a year 0.09% against 0.03%).
- Against the market: long side 0.15% a year (Sharpe 0.12), short side -0.13% (Sharpe -0.12; positive = its names lagged the market); long share 853%. Raw: long 8.02%, short -7.99%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 114% | 0.03% | 0.03 | 0.36 |
| mid | 117% | 0.03% | 0.03 | 0.34 |
| high | -131% | -0.04% | -0.04 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| DXCM@2005-04-14 | DXCM | 0.040% | 145.3% | 2517 |
| W@2014-10-02 | W | 0.038% | 136.9% | 1325 |
| WATT@2014-03-28 | WATT | -0.035% | -125.8% | 669 |
| BLUE@2013-06-19 | BLUE | 0.032% | 115.3% | 1650 |
| PRTA@2012-12-21 | PRTA | 0.031% | 110.3% | 1772 |
| GEB@2004-01-02 | INO | -0.030% | -109.6% | 1305 |
| SHOP@2015-05-21 | SHOP | 0.030% | 108.9% | 1166 |
| VSTO@2015-02-10 | VSTO | -0.030% | -107.8% | 1236 |
| GME@2004-01-02 | GME | -0.029% | -105.1% | 2285 |
| RDUS@2014-06-06 | RDUS | -0.029% | -105.0% | 1407 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00157 | 168.1% | -0.2642% | -95.1% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00166 | 146.0% | -0.2425% | -87.3% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00122 | 151.2% | 0.1852% | 66.6% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00125 | 145.0% | -0.1805% | -64.9% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00076 | 193.5% | -0.1464% | -52.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00084 | 171.6% | 0.1435% | 51.6% |  |
| 2016-09-19 | AVII@2004-01-02 | SRPT | 0.00194 | 73.9% | 0.1430% | 51.4% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00069 | 199.7% | -0.1374% | -49.5% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | 0.00128 | 106.0% | 0.1360% | 48.9% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | 0.00152 | 87.3% | 0.1330% | 47.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.20 | 0.21 | 0.47 |

## Trials

Trials in this window, every evaluation counted: **44,774**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
