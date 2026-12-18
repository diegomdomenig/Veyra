# r2_fq16_loss_firm_rd_driven__ctrl_prof

Control: operating income / average assets, every firm (plain profitability).

Family FU-Q, catalogue idea FQ16; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.00** |
| Sharpe, gross, unsmoothed | 0.00 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.08 / 0.08 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.14 / 0.14 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -7454730% / 12% / 36435% |
| rank IC (1 session ahead), mean | 0.0059 |
| IC information ratio, annualised | 1.48 |
| IC t-stat (Newey-West, 10 lags) | 4.33 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0059 / 4.32 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.00 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.00 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.25 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.25 |
| Sharpe, net, traded one session later | -0.26 |
| Sharpe, net of the cost model ($100M) | -0.52 |
| annual return, net of 5 bps | -0.64% |
| daily turnover | 3.1% |
| cost-model cost a year | 1.09% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.28% / -0.32% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 71% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.70.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.00 | -0.12 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.00 | -0.12 |
| residual Sharpe after momentum and reversal | 0.08 | 0.05 |
| Sharpe, gross, returns clipped at ±30% | 0.14 | 0.02 |
| rank IC x 100 | 0.59 | 0.94 |
| IC t-stat | 4.33 | 4.47 |
| P&L t-stat, gross, unsmoothed | 0.00 | -0.34 |
| Sharpe, gross, best-net half-life | 0.00 | -0.13 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.25 | -0.24 |
| best-net half-life | 0 | 60 |
| style R² | 0.52 | 0.80 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.00 | **0.08** | -0.11 | -0.00 | 0.04 |
| unsmoothed (h0) | 0.00 | 0.08 | -0.11 | -0.00 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | -0.05 | -0.47 | 0.07 | 0.04 | -0.24 | -0.20 | 0.01 | -0.17 | 0.17 | 0.26 | 0.19 | 0.63 | 0.23 | -0.23 | 0.52 | -0.83 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.25 | 0.00 | -0.64% | 0.39% | 3.1% |
| 2 | -0.25 | -0.03 | -0.65% | 0.32% | 2.5% |
| 5 | -0.26 | -0.04 | -0.66% | 0.30% | 2.4% |
| 10 | -0.28 | -0.07 | -0.71% | 0.29% | 2.3% |
| 20 | -0.29 | -0.08 | -0.73% | 0.28% | 2.2% |
| 40 | -0.29 | -0.08 | -0.72% | 0.28% | 2.2% |
| 60 | -0.29 | -0.07 | -0.70% | 0.28% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.59 | 0.57 | 0.56 | 0.57 | 0.56 | 0.56 | 0.56 | 0.56 | 0.55 | 0.54 | 0.54 | 0.54 | 0.53 | 0.53 | 0.53 | 0.53 | 0.53 | 0.53 | 0.52 | 0.52 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.57 | -0.84 | -1.19 | -0.84 | -1.19 | -0.84 | -1.19 |
| 2013 | 0.51 | -1.25 | -1.65 | -1.25 | -1.65 | -1.25 | -1.65 |
| 2014 | 0.38 | -0.69 | -0.98 | -0.69 | -0.98 | -0.69 | -0.98 |
| 2015 | 0.72 | 0.75 | 0.47 | 0.75 | 0.47 | 0.75 | 0.47 |
| 2016 | 0.72 | 1.34 | 1.07 | 1.34 | 1.07 | 1.34 | 1.07 |
| 2017 | 0.72 | -0.74 | -1.05 | -0.74 | -1.05 | -0.74 | -1.05 |
| 2018 | 0.37 | -0.25 | -0.52 | -0.25 | -0.52 | -0.25 | -0.52 |
| 2019 | 0.29 | -0.34 | -0.61 | -0.34 | -0.61 | -0.34 | -0.61 |
| 2020 | -0.21 | -1.22 | -1.41 | -1.22 | -1.41 | -1.22 | -1.41 |
| 2021 | 1.81 | 2.19 | 2.00 | 2.19 | 2.00 | 2.19 | 2.00 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.00

- Top 1% of name-days: -7454730% of the gross P&L (12% of the absolute contributions); top 10 names: 36435%.
- Returns clipped at ±30%: gross Sharpe 0.14 (return a year 0.34% against 0.00%).
- Against the market: long side 0.28% a year (Sharpe 0.19), short side -0.32% (Sharpe -0.13; positive = its names lagged the market); long share -826%. Raw: long 8.16%, short -8.16%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 1918487% | 0.46% | 0.38 | 0.32 |
| mid | -352540% | -0.08% | -0.07 | 0.35 |
| high | -1565847% | -0.37% | -0.39 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.086% | -361176.4% | 2456 |
| UBNT@2011-10-14 | UI | 0.075% | 317639.2% | 2301 |
| STMP@2004-01-02 |  | 0.065% | 273867.4% | 2362 |
| MED@2004-01-02 | MED | 0.062% | 260873.3% | 2465 |
| MANH@2004-01-02 | MANH | 0.060% | 251220.1% | 2480 |
| ALNY@2004-05-28 | ALNY | -0.059% | -247631.2% | 2514 |
| AMZN@2004-01-02 | AMZN | -0.055% | -230271.0% | 2517 |
| AVII@2004-01-02 | SRPT | -0.054% | -226660.0% | 2305 |
| W@2014-10-02 | W | -0.050% | -208572.0% | 1574 |
| USNA@2004-01-02 | USNA | 0.049% | 207145.1% | 2426 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00244 | 146.0% | 0.3566% | 150387.3% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00134 | 168.1% | -0.2255% | -95080.6% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00111 | 199.7% | -0.2219% | -93584.9% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00066 | 295.4% | -0.1961% | -82679.3% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | 0.00215 | 91.1% | 0.1961% | 82678.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00109 | 171.6% | -0.1866% | -78691.2% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00157 | 114.4% | -0.1790% | -75501.3% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00080 | 193.5% | -0.1546% | -65207.6% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00150 | 97.6% | -0.1467% | -61879.8% |  |
| 2020-09-02 | CORT@2004-04-14 | CORT | 0.00247 | 58.5% | 0.1442% | 60791.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.86 | 0.42 | 0.52 |

## Trials

Trials in this window, every evaluation counted: **50,514**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
