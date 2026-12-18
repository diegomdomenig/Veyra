# r2_fq49_owner_earnings_yield__vs

The main score sized by inverse volatility.

Family FU-Q, catalogue idea FQ49; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.12** |
| Sharpe, gross, unsmoothed | 0.12 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.35 / 0.35 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.17 / 0.17 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -180% / 11% / -22% |
| rank IC (1 session ahead), mean | 0.0035 |
| IC information ratio, annualised | 0.67 |
| IC t-stat (Newey-West, 10 lags) | 1.98 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0034 / 1.97 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.37 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.12 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.12 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.12 |
| Sharpe, net, traded one session later | -0.21 |
| Sharpe, net of the cost model ($100M) | -0.35 |
| annual return, net of 5 bps | -0.38% |
| daily turnover | 4.1% |
| cost-model cost a year | 1.23% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.40% / -0.01% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 78% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.12 | 0.18 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.12 | 0.18 |
| residual Sharpe after momentum and reversal | 0.35 | 0.31 |
| Sharpe, gross, returns clipped at ±30% | 0.17 | 0.24 |
| rank IC x 100 | 0.35 | 0.56 |
| IC t-stat | 1.98 | 2.77 |
| P&L t-stat, gross, unsmoothed | 0.37 | 0.54 |
| Sharpe, gross, best-net half-life | 0.12 | 0.18 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.12 | -0.02 |
| best-net half-life | 0 | 0 |
| style R² | 0.73 | 0.72 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.12 | **0.35** | -0.38 | 0.04 | 0.30 |
| unsmoothed (h0) | 0.12 | 0.35 | -0.38 | 0.04 | 0.30 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.11 | 0.09 | -0.43 | -0.03 | 0.07 | -0.15 | -0.51 | -0.04 | -0.49 | 0.07 | 0.43 | 0.41 | 0.63 | 0.43 | -0.39 | 0.73 | -0.58 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.12 | 0.12 | -0.38% | 0.52% | 4.1% |
| 2 | -0.20 | 0.01 | -0.62% | 0.40% | 3.2% |
| 5 | -0.26 | -0.06 | -0.81% | 0.37% | 3.0% |
| 10 | -0.30 | -0.11 | -0.94% | 0.36% | 2.8% |
| 20 | -0.34 | -0.15 | -1.05% | 0.34% | 2.7% |
| 40 | -0.36 | -0.17 | -1.12% | 0.33% | 2.7% |
| 60 | -0.36 | -0.17 | -1.11% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.35 | 0.29 | 0.26 | 0.23 | 0.22 | 0.21 | 0.20 | 0.19 | 0.18 | 0.17 | 0.18 | 0.17 | 0.16 | 0.16 | 0.16 | 0.15 | 0.14 | 0.13 | 0.12 | 0.12 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.62 | 0.95 | 0.36 | 0.95 | 0.36 | 0.95 | 0.36 |
| 2013 | 1.08 | 1.89 | 1.31 | 1.89 | 1.31 | 1.89 | 1.31 |
| 2014 | 1.00 | 1.00 | 0.53 | 1.00 | 0.53 | 1.00 | 0.53 |
| 2015 | 0.09 | -0.05 | -0.37 | -0.05 | -0.37 | -0.05 | -0.37 |
| 2016 | 1.39 | 2.76 | 2.45 | 2.76 | 2.45 | 2.76 | 2.45 |
| 2017 | 0.01 | -1.62 | -1.96 | -1.62 | -1.96 | -1.62 | -1.96 |
| 2018 | -0.23 | -0.73 | -1.04 | -0.73 | -1.04 | -0.73 | -1.04 |
| 2019 | -0.58 | -0.75 | -1.01 | -0.75 | -1.01 | -0.75 | -1.01 |
| 2020 | -1.48 | -1.58 | -1.72 | -1.58 | -1.72 | -1.58 | -1.72 |
| 2021 | 1.57 | 2.06 | 1.89 | 2.06 | 1.89 | 2.06 | 1.89 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.12

- Top 1% of name-days: -180% of the gross P&L (11% of the absolute contributions); top 10 names: -22%.
- Returns clipped at ±30%: gross Sharpe 0.17 (return a year 0.53% against 0.39%).
- Against the market: long side 0.40% a year (Sharpe 0.24), short side -0.01% (Sharpe -0.00; positive = its names lagged the market); long share 102%. Raw: long 8.28%, short -7.89%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 139% | 0.54% | 0.45 | 0.33 |
| mid | -51% | -0.20% | -0.14 | 0.32 |
| high | 12% | 0.05% | 0.04 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.044% | -11.4% | 2478 |
| CD@2004-01-02 | CAR | 0.043% | 11.1% | 2517 |
| AMZN@2004-01-02 | AMZN | -0.042% | -10.9% | 2517 |
| WST@2004-01-02 | WST | -0.042% | -10.8% | 2517 |
| MOV@2004-01-02 | MOV | 0.041% | 10.5% | 2454 |
| POOL@2004-01-02 | POOL | -0.040% | -10.2% | 2517 |
| NFLX@2004-01-02 | NFLX | -0.038% | -9.8% | 2517 |
| USNA@2004-01-02 | USNA | 0.036% | 9.3% | 2466 |
| KLAC@2004-01-02 | KLAC | 0.035% | 9.0% | 2517 |
| ALNY@2004-05-28 | ALNY | -0.035% | -8.9% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00083 | 230.9% | -0.1924% | -5.0% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00109 | 171.6% | -0.1864% | -4.8% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00062 | 193.5% | -0.1201% | -3.1% |  |
| 2013-10-21 | XTXI@2004-01-13 | XTXI | -0.00162 | 71.5% | -0.1155% | -3.0% |  |
| 2020-03-19 | GES@2004-01-02 | GES | -0.00088 | 124.5% | -0.1094% | -2.8% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00039 | 281.1% | -0.1083% | -2.8% |  |
| 2020-09-02 | CORT@2004-04-14 | CORT | 0.00179 | 58.5% | 0.1048% | 2.7% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00080 | 130.0% | -0.1041% | -2.7% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00090 | 112.4% | -0.1007% | -2.6% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00059 | 168.1% | -0.0989% | -2.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.68 | 0.19 | 0.10 |

## Trials

Trials in this window, every evaluation counted: **59,278**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
