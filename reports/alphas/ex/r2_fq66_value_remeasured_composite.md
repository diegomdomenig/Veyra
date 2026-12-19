# r2_fq66_value_remeasured_composite

Corrected value composite: mean of the within-industry ranks of intangible-adjusted book / price (FQ46a), owner earnings / EV (FQ49a), (gross profit - stock pay) / EV (FQ50b), margin-normalised operating income / EV (FQ55c), covered net payout yield (FQ58a) and taxable income yield (FQ69), at least 3 present; ex-financials (variant a).

Family FU-Q, catalogue idea FQ66; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.11** |
| Sharpe, gross, unsmoothed | 0.11 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.43 / 0.43 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.15 / 0.15 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 45% / 11% / -79% |
| rank IC (1 session ahead), mean | 0.0003 |
| IC information ratio, annualised | 0.04 |
| IC t-stat (Newey-West, 10 lags) | 0.12 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0003 / 0.12 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.34 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.11 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.09 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.09 |
| Sharpe, net, traded one session later | -0.14 |
| Sharpe, net of the cost model ($100M) | -0.31 |
| annual return, net of 5 bps | -0.37% |
| daily turnover | 4.7% |
| cost-model cost a year | 1.53% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.73% / -0.25% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 76% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.11 | 0.14 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.11 | 0.14 |
| residual Sharpe after momentum and reversal | 0.43 | 0.28 |
| Sharpe, gross, returns clipped at ±30% | 0.15 | 0.20 |
| rank IC x 100 | 0.03 | 0.24 |
| IC t-stat | 0.12 | 1.00 |
| P&L t-stat, gross, unsmoothed | 0.34 | 0.43 |
| Sharpe, gross, best-net half-life | 0.11 | 0.14 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.09 | -0.01 |
| best-net half-life | 0 | 0 |
| style R² | 0.81 | 0.79 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.11 | **0.43** | -0.61 | 0.06 | 0.45 |
| unsmoothed (h0) | 0.11 | 0.43 | -0.61 | 0.06 | 0.45 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.10 | 0.11 | -0.42 | -0.03 | 0.08 | -0.14 | -0.63 | -0.04 | -0.51 | 0.04 | 0.47 | 0.49 | 0.61 | 0.42 | -0.42 | 0.81 | -0.50 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.09 | 0.11 | -0.37% | 0.59% | 4.7% |
| 2 | -0.10 | 0.05 | -0.43% | 0.37% | 2.9% |
| 5 | -0.14 | 0.00 | -0.57% | 0.32% | 2.5% |
| 10 | -0.17 | -0.03 | -0.69% | 0.30% | 2.4% |
| 20 | -0.19 | -0.06 | -0.80% | 0.28% | 2.3% |
| 40 | -0.22 | -0.09 | -0.90% | 0.28% | 2.2% |
| 60 | -0.23 | -0.10 | -0.92% | 0.28% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.03 | -0.00 | -0.02 | -0.04 | -0.04 | -0.05 | -0.05 | -0.07 | -0.07 | -0.08 | -0.07 | -0.08 | -0.09 | -0.10 | -0.10 | -0.10 | -0.12 | -0.12 | -0.13 | -0.13 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.38 | 0.60 | 0.18 | 0.60 | 0.18 | 0.60 | 0.18 |
| 2013 | 0.68 | 0.89 | 0.47 | 0.89 | 0.47 | 0.89 | 0.47 |
| 2014 | 0.61 | 0.15 | -0.18 | 0.15 | -0.18 | 0.15 | -0.18 |
| 2015 | -0.48 | -0.43 | -0.64 | -0.43 | -0.64 | -0.43 | -0.64 |
| 2016 | 1.36 | 2.35 | 2.13 | 2.35 | 2.13 | 2.35 | 2.13 |
| 2017 | -0.37 | -1.14 | -1.39 | -1.14 | -1.39 | -1.14 | -1.39 |
| 2018 | -0.58 | -0.76 | -1.01 | -0.76 | -1.01 | -0.76 | -1.01 |
| 2019 | -0.78 | -0.20 | -0.40 | -0.20 | -0.40 | -0.20 | -0.40 |
| 2020 | -1.63 | -1.04 | -1.17 | -1.04 | -1.17 | -1.04 | -1.17 |
| 2021 | 1.08 | 1.70 | 1.54 | 1.70 | 1.54 | 1.70 | 1.54 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.11

- Top 1% of name-days: 45% of the gross P&L (11% of the absolute contributions); top 10 names: -79%.
- Returns clipped at ±30%: gross Sharpe 0.15 (return a year 0.62% against 0.47%).
- Against the market: long side 0.73% a year (Sharpe 0.37), short side -0.25% (Sharpe -0.10; positive = its names lagged the market); long share 152%. Raw: long 8.61%, short -8.13%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 245% | 1.16% | 0.80 | 0.31 |
| mid | -111% | -0.53% | -0.29 | 0.33 |
| high | -34% | -0.16% | -0.10 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.057% | -12.0% | 2478 |
| DXCM@2005-04-14 | DXCM | -0.056% | -11.8% | 2479 |
| MPWR@2004-11-19 | MPWR | -0.049% | -10.3% | 2468 |
| WST@2004-01-02 | WST | -0.046% | -9.7% | 2517 |
| DDS@2004-01-02 | DDS | 0.044% | 9.4% | 2517 |
| STRP@2013-08-01 |  | -0.044% | -9.2% | 565 |
| BOOT@2014-10-30 | BOOT | -0.043% | -9.2% | 1471 |
| POOL@2004-01-02 | POOL | -0.043% | -9.2% | 2517 |
| DPZ@2004-07-13 | DPZ | -0.042% | -8.9% | 2477 |
| PODD@2007-05-15 | PODD | -0.041% | -8.7% | 2477 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00110 | 281.1% | -0.3102% | -6.6% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00114 | 230.9% | -0.2626% | -5.6% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00122 | 168.1% | -0.2044% | -4.3% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00111 | 151.2% | -0.1675% | -3.6% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | 0.00180 | 87.7% | 0.1583% | 3.4% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00129 | 114.4% | -0.1481% | -3.1% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00101 | 130.0% | -0.1309% | -2.8% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00071 | 172.2% | -0.1230% | -2.6% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | 0.00145 | 83.0% | 0.1199% | 2.5% |  |
| 2015-12-07 | GMCR@2004-01-02 | GMCR | 0.00157 | 71.9% | 0.1129% | 2.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.54 | -0.13 | -0.26 |

## Trials

Trials in this window, every evaluation counted: **75,210**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
