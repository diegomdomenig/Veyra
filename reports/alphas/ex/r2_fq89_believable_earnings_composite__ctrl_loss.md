# r2_fq89_believable_earnings_composite__ctrl_loss

Control (component, FQ26a minimal): -share of loss quarters in the last 12 (release-dated net income, at least 6); ex-financials.

Family FU-Q, catalogue idea FQ89; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.07** |
| Sharpe, gross, unsmoothed | 0.07 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.25 / 0.25 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.15 / 0.15 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -417% / 12% / -126% |
| rank IC (1 session ahead), mean | 0.0048 |
| IC information ratio, annualised | 1.22 |
| IC t-stat (Newey-West, 10 lags) | 3.71 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 42% |
| event IC (scored names only), mean / t-stat | -0.0045 / -2.27 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.20 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.04 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.16 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.16 |
| Sharpe, net, traded one session later | -0.16 |
| Sharpe, net of the cost model ($100M) | -0.34 |
| annual return, net of 5 bps | -0.43% |
| daily turnover | 2.4% |
| cost-model cost a year | 0.80% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.34% / -0.25% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 77% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.68.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.07 | -0.07 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.07 | -0.07 |
| residual Sharpe after momentum and reversal | 0.25 | 0.13 |
| Sharpe, gross, returns clipped at ±30% | 0.15 | 0.05 |
| rank IC x 100 | 0.48 | 0.93 |
| IC t-stat | 3.71 | 4.17 |
| P&L t-stat, gross, unsmoothed | 0.20 | -0.20 |
| Sharpe, gross, best-net half-life | 0.04 | -0.07 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.16 | -0.18 |
| best-net half-life | 2 | 0 |
| style R² | 0.62 | 0.83 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.07 | **0.25** | -0.23 | -0.02 | 0.15 |
| unsmoothed (h0) | 0.07 | 0.25 | -0.23 | -0.02 | 0.15 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.05 | -0.00 | -0.52 | 0.04 | 0.06 | -0.31 | -0.37 | 0.06 | -0.28 | 0.14 | 0.36 | 0.29 | 0.59 | 0.29 | -0.37 | 0.62 | -0.55 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.16 | 0.07 | -0.45% | 0.38% | 3.0% |
| 2 | -0.16 | 0.04 | -0.43% | 0.30% | 2.4% |
| 5 | -0.17 | 0.03 | -0.45% | 0.28% | 2.3% |
| 10 | -0.18 | 0.02 | -0.48% | 0.27% | 2.2% |
| 20 | -0.20 | 0.00 | -0.52% | 0.27% | 2.1% |
| 40 | -0.22 | -0.01 | -0.55% | 0.27% | 2.2% |
| 60 | -0.22 | -0.01 | -0.55% | 0.27% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.48 | 0.48 | 0.48 | 0.48 | 0.47 | 0.48 | 0.49 | 0.49 | 0.48 | 0.48 | 0.48 | 0.48 | 0.47 | 0.47 | 0.47 | 0.47 | 0.47 | 0.47 | 0.46 | 0.46 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.53 | -0.17 | -0.56 | -0.17 | -0.56 | -0.20 | -0.56 |
| 2013 | 0.35 | -1.38 | -1.79 | -1.38 | -1.79 | -1.46 | -1.83 |
| 2014 | 0.22 | -1.26 | -1.60 | -1.26 | -1.60 | -1.23 | -1.53 |
| 2015 | 0.50 | 0.75 | 0.48 | 0.75 | 0.48 | 0.71 | 0.48 |
| 2016 | 1.11 | 2.69 | 2.46 | 2.69 | 2.46 | 2.65 | 2.44 |
| 2017 | 0.38 | -1.14 | -1.45 | -1.14 | -1.45 | -1.18 | -1.45 |
| 2018 | 0.34 | -0.26 | -0.54 | -0.26 | -0.54 | -0.31 | -0.55 |
| 2019 | 0.59 | 0.68 | 0.41 | 0.68 | 0.41 | 0.62 | 0.38 |
| 2020 | -0.57 | -1.51 | -1.67 | -1.51 | -1.67 | -1.52 | -1.66 |
| 2021 | 1.38 | 1.65 | 1.47 | 1.65 | 1.47 | 1.66 | 1.50 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.07

- Top 1% of name-days: -417% of the gross P&L (12% of the absolute contributions); top 10 names: -126%.
- Returns clipped at ±30%: gross Sharpe 0.15 (return a year 0.42% against 0.19%).
- Against the market: long side 0.37% a year (Sharpe 0.30), short side -0.22% (Sharpe -0.10; positive = its names lagged the market); long share 247%. Raw: long 8.25%, short -8.07%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 537% | 1.00% | 0.83 | 0.33 |
| mid | -223% | -0.41% | -0.35 | 0.34 |
| high | -214% | -0.40% | -0.41 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.086% | -46.4% | 2485 |
| CVNA@2017-04-28 | CVNA | -0.059% | -31.5% | 903 |
| TTD@2016-09-21 | TTD | 0.056% | 30.0% | 1070 |
| DXCM@2005-04-14 | DXCM | -0.054% | -28.8% | 2480 |
| PANW@2012-07-20 | PANW | -0.052% | -28.2% | 2120 |
| RGEN@2004-01-02 | RGEN | 0.049% | 26.1% | 1911 |
| W@2014-10-02 | W | -0.048% | -25.7% | 1574 |
| SEDG@2015-03-26 | SEDG | 0.045% | 24.3% | 1449 |
| PODD@2007-05-15 | PODD | -0.043% | -23.0% | 2489 |
| ALNY@2004-05-28 | ALNY | -0.042% | -22.7% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00136 | 168.1% | -0.2282% | -12.3% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00079 | 281.1% | -0.2215% | -11.9% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00085 | 171.6% | -0.1464% | -7.9% |  |
| 2013-10-21 | XTXI@2004-01-13 | XTXI | -0.00179 | 71.5% | -0.1282% | -6.9% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00064 | 193.5% | -0.1244% | -6.7% |  |
| 2020-09-02 | CORT@2004-04-14 | CORT | 0.00208 | 58.5% | 0.1213% | 6.5% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | -0.00135 | -89.9% | 0.1210% | 6.5% | yes |
| 2019-01-24 | PCG@2004-01-02 | PCG | 0.00159 | 74.6% | 0.1186% | 6.4% |  |
| 2020-03-19 | CNK@2007-04-24 | CNK | 0.00146 | 73.1% | 0.1066% | 5.7% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.00106 | 98.0% | -0.1040% | -5.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.85 | 0.26 | 0.41 |

## Trials

Trials in this window, every evaluation counted: **89,077**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
