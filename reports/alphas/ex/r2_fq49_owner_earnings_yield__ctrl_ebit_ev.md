# r2_fq49_owner_earnings_yield__ctrl_ebit_ev

Control: TTM operating income / enterprise value (the old ebit_ev shape), same frame, EV and dating as the main; ex-financials.

Family FU-Q, catalogue idea FQ49; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.18** |
| Sharpe, gross, unsmoothed | -0.18 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.08 / -0.08 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.11 / -0.11 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 233% / 13% / 40% |
| rank IC (1 session ahead), mean | 0.0030 |
| IC information ratio, annualised | 0.56 |
| IC t-stat (Newey-West, 10 lags) | 1.65 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0030 / 1.65 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.54 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | -0.18 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.40 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.40 |
| Sharpe, net, traded one session later | -0.45 |
| Sharpe, net of the cost model ($100M) | -0.69 |
| annual return, net of 5 bps | -1.39% |
| daily turnover | 4.1% |
| cost-model cost a year | 1.51% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.26% / -0.36% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 71% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.86.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.18 | -0.19 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | -0.18 | -0.19 |
| residual Sharpe after momentum and reversal | -0.08 | -0.10 |
| Sharpe, gross, returns clipped at ±30% | -0.11 | -0.09 |
| rank IC x 100 | 0.30 | 0.56 |
| IC t-stat | 1.65 | 2.54 |
| P&L t-stat, gross, unsmoothed | -0.54 | -0.57 |
| Sharpe, gross, best-net half-life | -0.18 | -0.19 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.40 | -0.34 |
| best-net half-life | 0 | 0 |
| style R² | 0.71 | 0.77 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.18 | **-0.08** | -0.34 | 0.07 | 0.21 |
| unsmoothed (h0) | -0.18 | -0.08 | -0.34 | 0.07 | 0.21 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.09 | 0.05 | -0.45 | -0.00 | 0.05 | -0.15 | -0.42 | -0.07 | -0.35 | 0.11 | 0.40 | 0.39 | 0.72 | 0.40 | -0.31 | 0.71 | -1.40 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.40 | -0.18 | -1.39% | 0.51% | 4.1% |
| 2 | -0.42 | -0.25 | -1.47% | 0.37% | 2.9% |
| 5 | -0.47 | -0.30 | -1.62% | 0.33% | 2.6% |
| 10 | -0.50 | -0.34 | -1.72% | 0.31% | 2.5% |
| 20 | -0.52 | -0.36 | -1.78% | 0.30% | 2.4% |
| 40 | -0.52 | -0.36 | -1.79% | 0.30% | 2.4% |
| 60 | -0.50 | -0.34 | -1.71% | 0.30% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.30 | 0.28 | 0.26 | 0.25 | 0.24 | 0.24 | 0.23 | 0.23 | 0.22 | 0.22 | 0.22 | 0.21 | 0.20 | 0.19 | 0.20 | 0.19 | 0.19 | 0.18 | 0.17 | 0.17 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.70 | 0.33 | -0.09 | 0.33 | -0.09 | 0.33 | -0.09 |
| 2013 | 0.79 | -0.46 | -0.86 | -0.46 | -0.86 | -0.46 | -0.86 |
| 2014 | 0.60 | -0.03 | -0.33 | -0.03 | -0.33 | -0.03 | -0.33 |
| 2015 | 0.15 | -0.37 | -0.60 | -0.37 | -0.60 | -0.37 | -0.60 |
| 2016 | 1.21 | 1.68 | 1.43 | 1.68 | 1.43 | 1.68 | 1.43 |
| 2017 | 0.19 | -1.22 | -1.49 | -1.22 | -1.49 | -1.22 | -1.49 |
| 2018 | -0.69 | -1.45 | -1.69 | -1.45 | -1.69 | -1.45 | -1.69 |
| 2019 | -0.10 | 0.07 | -0.14 | 0.07 | -0.14 | 0.07 | -0.14 |
| 2020 | -1.25 | -1.57 | -1.71 | -1.57 | -1.71 | -1.57 | -1.71 |
| 2021 | 1.41 | 1.75 | 1.57 | 1.75 | 1.57 | 1.75 | 1.57 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.18

- Top 1% of name-days: 233% of the gross P&L (13% of the absolute contributions); top 10 names: 40%.
- Returns clipped at ±30%: gross Sharpe -0.11 (return a year -0.36% against -0.62%).
- Against the market: long side -0.26% a year (Sharpe -0.12), short side -0.36% (Sharpe -0.16; positive = its names lagged the market); long share 42%. Raw: long 7.62%, short -8.24%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -90% | 0.56% | 0.37 | 0.37 |
| mid | 97% | -0.61% | -0.41 | 0.33 |
| high | 93% | -0.58% | -0.51 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.083% | 13.3% | 2478 |
| FOSL@2004-01-02 | FOSL | -0.072% | 11.6% | 1949 |
| HEES@2006-01-31 | HEES | 0.069% | -11.1% | 2412 |
| AMHC@2004-01-02 | TVTY | -0.059% | 9.4% | 2466 |
| W@2014-10-02 | W | -0.054% | 8.7% | 1574 |
| AMZN@2004-01-02 | AMZN | -0.053% | 8.4% | 2517 |
| AVII@2004-01-02 | SRPT | -0.050% | 8.0% | 2327 |
| USNA@2004-01-02 | USNA | 0.050% | -8.0% | 2466 |
| GIII@2004-01-02 | GIII | 0.049% | -7.8% | 2447 |
| RUN@2015-08-05 | RUN | -0.048% | 7.7% | 1300 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00220 | 114.4% | -0.2516% | 4.0% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00108 | 230.9% | -0.2484% | 4.0% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00134 | 168.1% | -0.2256% | 3.6% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00154 | 146.0% | 0.2256% | -3.6% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | 0.00221 | 91.1% | 0.2011% | -3.2% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00117 | 171.6% | -0.2000% | 3.2% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00099 | 193.5% | -0.1911% | 3.1% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00107 | 151.2% | -0.1613% | 2.6% |  |
| 2020-03-19 | IMAX@2004-01-02 | IMAX | 0.00254 | 59.3% | 0.1508% | -2.4% |  |
| 2018-08-20 | LCI@2004-01-02 | LCI | 0.00244 | -60.4% | -0.1471% | 2.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.77 | 0.11 | -0.04 |

## Trials

Trials in this window, every evaluation counted: **57,318**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
