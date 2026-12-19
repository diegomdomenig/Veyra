# r2_fq66_value_remeasured_composite__ctrl_old

Control: the old value_composite rebuilt like for like: mean within-industry rank of book / price, earnings / price, operating cash flow / price, sales / price and EBIT / EV, at least 3 of 5, previous close; ex-financials.

Family FU-Q, catalogue idea FQ66; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.06** |
| Sharpe, gross, unsmoothed | -0.06 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.13 / 0.13 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.00 / 0.00 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 395% / 12% / 197% |
| rank IC (1 session ahead), mean | -0.0001 |
| IC information ratio, annualised | -0.02 |
| IC t-stat (Newey-West, 10 lags) | -0.07 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0001 / -0.07 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.17 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | -0.06 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.25 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.25 |
| Sharpe, net, traded one session later | -0.29 |
| Sharpe, net of the cost model ($100M) | -0.46 |
| annual return, net of 5 bps | -1.09% |
| daily turnover | 4.7% |
| cost-model cost a year | 1.55% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.28% / -0.53% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 76% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.06 | 0.02 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | -0.06 | 0.02 |
| residual Sharpe after momentum and reversal | 0.13 | 0.07 |
| Sharpe, gross, returns clipped at ±30% | 0.00 | 0.09 |
| rank IC x 100 | -0.01 | 0.13 |
| IC t-stat | -0.07 | 0.51 |
| P&L t-stat, gross, unsmoothed | -0.17 | 0.06 |
| Sharpe, gross, best-net half-life | -0.06 | 0.02 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.25 | -0.13 |
| best-net half-life | 0 | 0 |
| style R² | 0.81 | 0.79 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.06 | **0.13** | -0.60 | 0.11 | 0.40 |
| unsmoothed (h0) | -0.06 | 0.13 | -0.60 | 0.11 | 0.40 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.12 | 0.11 | -0.41 | -0.02 | 0.07 | -0.12 | -0.58 | -0.09 | -0.48 | 0.06 | 0.45 | 0.52 | 0.66 | 0.48 | -0.37 | 0.81 | -1.18 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.25 | -0.06 | -1.09% | 0.60% | 4.7% |
| 2 | -0.25 | -0.11 | -1.11% | 0.37% | 2.9% |
| 5 | -0.28 | -0.16 | -1.25% | 0.32% | 2.5% |
| 10 | -0.31 | -0.19 | -1.36% | 0.30% | 2.4% |
| 20 | -0.34 | -0.21 | -1.46% | 0.28% | 2.3% |
| 40 | -0.36 | -0.23 | -1.54% | 0.28% | 2.2% |
| 60 | -0.36 | -0.24 | -1.56% | 0.28% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.01 | -0.04 | -0.05 | -0.07 | -0.08 | -0.09 | -0.10 | -0.10 | -0.11 | -0.11 | -0.11 | -0.12 | -0.12 | -0.13 | -0.13 | -0.14 | -0.15 | -0.16 | -0.17 | -0.17 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.47 | 0.95 | 0.58 | 0.95 | 0.58 | 0.95 | 0.58 |
| 2013 | 0.79 | 0.80 | 0.41 | 0.80 | 0.41 | 0.80 | 0.41 |
| 2014 | 0.56 | -0.06 | -0.36 | -0.06 | -0.36 | -0.06 | -0.36 |
| 2015 | -0.67 | -0.82 | -1.01 | -0.82 | -1.01 | -0.82 | -1.01 |
| 2016 | 1.43 | 2.13 | 1.92 | 2.13 | 1.92 | 2.13 | 1.92 |
| 2017 | -0.44 | -1.50 | -1.74 | -1.50 | -1.74 | -1.50 | -1.74 |
| 2018 | -1.18 | -1.64 | -1.86 | -1.64 | -1.86 | -1.64 | -1.86 |
| 2019 | -0.58 | -0.08 | -0.25 | -0.08 | -0.25 | -0.08 | -0.25 |
| 2020 | -1.61 | -1.16 | -1.28 | -1.16 | -1.28 | -1.16 | -1.28 |
| 2021 | 1.09 | 1.72 | 1.56 | 1.72 | 1.56 | 1.72 | 1.56 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.06

- Top 1% of name-days: 395% of the gross P&L (12% of the absolute contributions); top 10 names: 197%.
- Returns clipped at ±30%: gross Sharpe 0.00 (return a year 0.01% against -0.25%).
- Against the market: long side 0.28% a year (Sharpe 0.14), short side -0.53% (Sharpe -0.19; positive = its names lagged the market); long share -116%. Raw: long 8.17%, short -8.41%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -329% | 0.81% | 0.49 | 0.32 |
| mid | 221% | -0.54% | -0.29 | 0.34 |
| high | 208% | -0.51% | -0.34 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | -0.061% | 24.9% | 2327 |
| ALNY@2004-05-28 | ALNY | -0.051% | 20.8% | 2517 |
| DXCM@2005-04-14 | DXCM | -0.051% | 20.7% | 2479 |
| TSLA@2010-06-29 | TSLA | -0.049% | 19.8% | 2478 |
| ITCI@2014-01-31 | ITCI | -0.048% | 19.5% | 1595 |
| STRP@2013-08-01 |  | -0.046% | 18.9% | 565 |
| MPWR@2004-11-19 | MPWR | -0.046% | 18.7% | 2468 |
| IMMU@2004-01-02 |  | -0.045% | 18.3% | 921 |
| POOL@2004-01-02 | POOL | -0.045% | 18.2% | 2517 |
| W@2014-10-02 | W | -0.041% | 16.9% | 1574 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00104 | 281.1% | -0.2934% | 12.0% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00110 | 230.9% | -0.2530% | 10.3% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00147 | 171.6% | -0.2529% | 10.3% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00106 | 193.5% | -0.2049% | 8.4% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00114 | 168.1% | -0.1917% | 7.8% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00115 | 151.2% | -0.1733% | 7.1% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00086 | 199.7% | -0.1724% | 7.0% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00098 | 172.2% | -0.1685% | 6.9% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00126 | 119.6% | -0.1511% | 6.2% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00083 | 170.8% | -0.1411% | 5.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.60 | -0.19 | -0.40 |

## Trials

Trials in this window, every evaluation counted: **75,266**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
