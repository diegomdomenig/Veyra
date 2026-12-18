# r2_ma16_foreign_overnight_gap__for_level_ctrl

Foreign overnight gap: the move a stock's within-industry exposures to market-purged country ETF returns imply from today's overnight country-ETF moves (the foreign sessions), the part not in its own open: control: the within-industry composite foreign exposure Bw alone, no shock (the book the ``__for`` score times).

Family MA, catalogue idea MA16; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.35** |
| Sharpe, gross, unsmoothed | -0.35 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.29 / -0.29 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.31 / -0.31 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -40% / 11% / 28% |
| rank IC (1 session ahead), mean | -0.0026 |
| IC information ratio, annualised | -0.84 |
| IC t-stat (Newey-West, 10 lags) | -2.46 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 2% |
| event IC (scored names only), mean / t-stat | -0.0026 / -2.42 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.04 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | -0.35 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.69 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.71 |
| Sharpe, net, traded one session later | -0.70 |
| Sharpe, net of the cost model ($100M) | -0.93 |
| annual return, net of 5 bps | -1.13% |
| daily turnover | 2.4% |
| cost-model cost a year | 0.69% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.32% / -0.89% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 84% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.61.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.35 | 0.31 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | -0.35 | 0.31 |
| residual Sharpe after momentum and reversal | -0.29 | 0.26 |
| Sharpe, gross, returns clipped at ±30% | -0.31 | 0.31 |
| rank IC x 100 | -0.26 | -0.23 |
| IC t-stat | -2.46 | -1.43 |
| P&L t-stat, gross, unsmoothed | -1.04 | 0.95 |
| Sharpe, gross, best-net half-life | -0.35 | 0.31 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.69 | 0.13 |
| best-net half-life | 2 | 2 |
| style R² | 0.20 | 0.54 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.35 | **-0.29** | -0.11 | 0.02 | 0.10 |
| unsmoothed (h0) | -0.35 | -0.29 | -0.11 | 0.02 | 0.10 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | 0.15 | 0.05 | 0.11 | -0.13 | 0.07 | -0.27 | -0.06 | -0.24 | -0.04 | 0.13 | 0.28 | 0.14 | 0.19 | -0.11 | 0.20 | -0.62 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.71 | -0.35 | -1.17% | 0.35% | 2.8% |
| 2 | -0.69 | -0.35 | -1.13% | 0.30% | 2.4% |
| 5 | -0.70 | -0.38 | -1.14% | 0.28% | 2.2% |
| 10 | -0.72 | -0.40 | -1.17% | 0.26% | 2.1% |
| 20 | -0.75 | -0.44 | -1.21% | 0.25% | 2.0% |
| 40 | -0.80 | -0.49 | -1.27% | 0.24% | 1.9% |
| 60 | -0.84 | -0.53 | -1.33% | 0.23% | 1.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.26 | -0.26 | -0.25 | -0.25 | -0.25 | -0.26 | -0.25 | -0.26 | -0.26 | -0.26 | -0.26 | -0.26 | -0.27 | -0.26 | -0.26 | -0.26 | -0.27 | -0.27 | -0.27 | -0.28 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.03 | 0.24 | -0.23 | 0.24 | -0.23 | 0.28 | -0.15 |
| 2013 | 0.00 | -0.36 | -0.96 | -0.36 | -0.96 | -0.33 | -0.87 |
| 2014 | -0.37 | -0.71 | -1.20 | -0.71 | -1.20 | -0.68 | -1.13 |
| 2015 | -0.89 | -2.02 | -2.42 | -2.02 | -2.42 | -2.00 | -2.37 |
| 2016 | 0.28 | 0.84 | 0.57 | 0.84 | 0.57 | 0.84 | 0.59 |
| 2017 | -0.02 | -0.73 | -1.11 | -0.73 | -1.11 | -0.70 | -1.05 |
| 2018 | -0.38 | 0.25 | -0.14 | 0.25 | -0.14 | 0.25 | -0.11 |
| 2019 | -0.34 | 0.45 | 0.17 | 0.45 | 0.17 | 0.44 | 0.18 |
| 2020 | -0.61 | -0.75 | -1.11 | -0.75 | -1.11 | -0.86 | -1.19 |
| 2021 | -0.31 | -1.37 | -1.73 | -1.37 | -1.73 | -1.38 | -1.71 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.35

- Top 1% of name-days: -40% of the gross P&L (11% of the absolute contributions); top 10 names: 28%.
- Returns clipped at ±30%: gross Sharpe -0.31 (return a year -0.51% against -0.57%).
- Against the market: long side 0.32% a year (Sharpe 0.29), short side -0.87% (Sharpe -0.73; positive = its names lagged the market); long share -57%. Raw: long 8.18%, short -8.75%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 25% | -0.14% | -0.17 | 0.30 |
| mid | 95% | -0.54% | -0.66 | 0.32 |
| high | -20% | 0.11% | 0.12 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CTRN@2005-05-18 | CTRN | -0.044% | 7.7% | 2517 |
| CLR@2007-05-15 | CLR | -0.042% | 7.5% | 2517 |
| CLF@2004-01-02 | CLF | -0.040% | 7.1% | 2223 |
| PETD@2004-01-02 | PDCE | -0.039% | 6.9% | 2517 |
| NVAX@2004-01-02 | NVAX | 0.038% | -6.7% | 985 |
| NVDA@2004-01-02 | NVDA | -0.033% | 5.8% | 2517 |
| ASGN@2004-01-02 | ASGN | -0.032% | 5.7% | 2412 |
| WLL@2004-01-02 | WLL | 0.032% | -5.6% | 2077 |
| PCR@2004-01-02 | TPC | 0.032% | -5.6% | 2517 |
| LL@2007-11-09 | LL | -0.031% | 5.5% | 2075 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00093 | 230.9% | -0.2149% | 3.8% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00123 | 171.6% | 0.2105% | -3.7% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00135 | 121.7% | -0.1643% | 2.9% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00067 | 172.2% | -0.1148% | 2.0% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00083 | 134.8% | -0.1116% | 2.0% |  |
| 2020-03-09 | SM@2004-01-02 | SM | -0.00156 | -61.3% | 0.0954% | -1.7% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00049 | 193.5% | 0.0941% | -1.7% |  |
| 2020-08-19 | MNTA@2004-06-22 | MNTA | -0.00135 | 69.2% | -0.0934% | 1.6% |  |
| 2014-01-07 | NBIX@2004-01-02 | NBIX | -0.00100 | 89.7% | -0.0899% | 1.6% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.00095 | 92.6% | -0.0876% | 1.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.02 | -0.33 | -0.46 |

## Trials

Trials in this window, every evaluation counted: **33,546**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
