# r2_fl91_declaration_delay__ctrl_cycle

FL91 control (dividend cycle, not lateness): -1 from the first session after E + 7 days and -2 after E + 30 for every regular payer state, whether or not a new record comes, for 63 sessions; members only, others 0, sessions with no live name NaN.

Family FL, catalogue idea FL91; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.19** |
| Sharpe, gross, unsmoothed | 0.01 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.07 / -0.21 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.19 / -0.01 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -335% / 14% / -305% |
| rank IC (1 session ahead), mean | 0.0019 |
| IC information ratio, annualised | 0.51 |
| IC t-stat (Newey-West, 10 lags) | 1.65 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 74% |
| event IC (scored names only), mean / t-stat | 0.0015 / 0.56 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.04 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.19 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.06 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.06 |
| Sharpe, net, traded one session later | -0.05 |
| Sharpe, net of the cost model ($100M) | -0.24 |
| annual return, net of 5 bps | -0.12% |
| daily turnover | 2.0% |
| cost-model cost a year | 0.59% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.03% / 0.34% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 92% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.66.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.19 | 0.18 |
| best-gross half-life | 60 | 20 |
| Sharpe, gross, unsmoothed | 0.01 | 0.17 |
| residual Sharpe after momentum and reversal | -0.07 | 0.02 |
| Sharpe, gross, returns clipped at ±30% | 0.19 | 0.10 |
| rank IC x 100 | 0.19 | -0.30 |
| IC t-stat | 1.65 | -2.60 |
| P&L t-stat, gross, unsmoothed | 0.04 | 0.57 |
| Sharpe, gross, best-net half-life | 0.19 | 0.18 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.06 | 0.06 |
| best-net half-life | 60 | 40 |
| style R² | 0.40 | 0.55 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.19 | **-0.07** | 0.18 | 0.05 | 0.20 |
| unsmoothed (h0) | 0.01 | -0.21 | 0.18 | 0.03 | 0.18 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.07 | 0.24 | 0.05 | -0.03 | 0.17 | 0.38 | -0.11 | 0.35 | -0.01 | -0.46 | -0.27 | -0.29 | -0.27 | 0.33 | 0.40 | -0.29 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.42 | 0.01 | -0.85% | 0.65% | 5.1% |
| 2 | -0.31 | 0.01 | -0.64% | 0.44% | 3.5% |
| 5 | -0.25 | 0.04 | -0.51% | 0.36% | 2.8% |
| 10 | -0.18 | 0.09 | -0.36% | 0.31% | 2.4% |
| 20 | -0.11 | 0.14 | -0.22% | 0.27% | 2.2% |
| 40 | -0.07 | 0.18 | -0.13% | 0.25% | 2.0% |
| 60 | -0.06 | 0.19 | -0.12% | 0.25% | 2.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.19 | 0.20 | 0.20 | 0.18 | 0.16 | 0.15 | 0.17 | 0.17 | 0.15 | 0.17 | 0.18 | 0.21 | 0.23 | 0.21 | 0.23 | 0.25 | 0.24 | 0.25 | 0.27 | 0.29 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -2.72 | -0.78 | -0.92 | -0.85 | -1.00 | -0.78 | -0.92 |
| 2013 | 0.11 | -0.09 | -0.28 | 0.02 | -0.24 | -0.09 | -0.28 |
| 2014 | 0.83 | 1.03 | 0.78 | -0.18 | -0.58 | 1.03 | 0.78 |
| 2015 | 0.19 | -0.21 | -0.61 | -0.15 | -0.85 | -0.21 | -0.61 |
| 2016 | -0.52 | -2.54 | -2.86 | -2.81 | -3.47 | -2.54 | -2.86 |
| 2017 | 0.27 | 1.49 | 1.07 | 1.13 | 0.31 | 1.49 | 1.07 |
| 2018 | 0.17 | 0.47 | 0.08 | 0.47 | -0.30 | 0.47 | 0.08 |
| 2019 | 0.12 | 0.36 | 0.00 | 0.31 | -0.41 | 0.36 | 0.00 |
| 2020 | 0.72 | 1.46 | 1.26 | 1.44 | 1.10 | 1.46 | 1.26 |
| 2021 | 0.37 | -0.35 | -0.62 | -0.54 | -1.07 | -0.35 | -0.62 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.19

- Top 1% of name-days: -335% of the gross P&L (14% of the absolute contributions); top 10 names: -305%.
- Returns clipped at ±30%: gross Sharpe 0.19 (return a year 0.35% against 0.36%).
- Against the market: long side 0.03% a year (Sharpe 0.03), short side 0.34% (Sharpe 0.17; positive = its names lagged the market); long share 9%. Raw: long 7.31%, short -6.95%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -67% | -0.24% | -0.32 | 0.27 |
| mid | 32% | 0.12% | 0.12 | 0.30 |
| high | 135% | 0.48% | 0.44 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PX@2004-01-02 | LIN | -0.503% | -140.2% | 2311 |
| WCN@2004-01-02 | WCN | -0.441% | -123.1% | 2311 |
| NVDA@2004-01-02 | NVDA | -0.054% | -15.0% | 2311 |
| ICPT@2012-10-11 | ICPT | 0.038% | 10.6% | 2014 |
| ABFS@2004-01-02 | ARCB | -0.035% | -9.7% | 2311 |
| BRKS@2004-01-02 | AZTA | -0.034% | -9.5% | 2311 |
| DDS@2004-01-02 | DDS | -0.032% | -9.0% | 2311 |
| FTAI@2015-05-15 | FTAI | -0.031% | -8.5% | 442 |
| KLAC@2004-01-02 | KLAC | -0.031% | -8.5% | 2311 |
| TROX@2012-06-18 | TROX | 0.030% | 8.3% | 1658 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-24 | PX@2004-01-02 | PX | -0.24688 | -3.3% | 0.8105% | 22.6% |  |
| 2014-02-03 | PX@2004-01-02 | PX | -0.25551 | -2.6% | 0.6576% | 18.4% |  |
| 2013-04-25 | WCN@2004-01-02 | WCN | -0.15150 | 4.1% | -0.6159% | -17.2% |  |
| 2013-12-06 | PX@2004-01-02 | PX | -0.25091 | 2.4% | -0.6084% | -17.0% |  |
| 2014-02-07 | PX@2004-01-02 | PX | -0.25539 | 2.2% | -0.5713% | -16.0% |  |
| 2013-04-15 | PX@2004-01-02 | PX | -0.16354 | -3.0% | 0.4877% | 13.6% |  |
| 2013-06-20 | PX@2004-01-02 | PX | -0.18317 | -2.6% | 0.4843% | 13.5% |  |
| 2013-04-24 | PX@2004-01-02 | PX | -0.16427 | 2.9% | -0.4736% | -13.2% |  |
| 2012-11-02 | WCN@2004-01-02 | WCN | -0.24692 | -1.8% | 0.4487% | 12.5% |  |
| 2014-04-16 | PX@2004-01-02 | PX | -0.24283 | 1.8% | -0.4436% | -12.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.01

- Top 1% of name-days: -4632% of the gross P&L (15% of the absolute contributions); top 10 names: -4771%.
- Returns clipped at ±30%: gross Sharpe -0.01 (return a year -0.03% against 0.03%).
- Against the market: long side 0.10% a year (Sharpe 0.08), short side -0.05% (Sharpe -0.02; positive = its names lagged the market); long share 207%. Raw: long 7.40%, short -7.37%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -1554% | -0.41% | -0.51 | 0.26 |
| mid | -481% | -0.13% | -0.11 | 0.29 |
| high | 2134% | 0.56% | 0.47 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PX@2004-01-02 | LIN | -0.563% | -2140.2% | 2310 |
| WCN@2004-01-02 | WCN | -0.334% | -1270.4% | 2310 |
| HSC@2004-01-02 | HSC | -0.104% | -395.2% | 1656 |
| DK@2006-05-04 | DK | -0.072% | -275.3% | 2310 |
| JCI@2004-01-02 | JCI | -0.055% | -210.7% | 2265 |
| LM@2004-01-02 |  | -0.046% | -176.0% | 1974 |
| NVDA@2004-01-02 | NVDA | -0.045% | -172.3% | 2310 |
| ICPT@2012-10-11 | ICPT | 0.045% | 172.1% | 2014 |
| LII@2004-01-02 | LII | -0.041% | -154.1% | 2310 |
| DDS@2004-01-02 | DDS | -0.039% | -148.6% | 2310 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-03-19 | DK@2006-05-04 | DK | -0.19421 | -6.9% | 1.3354% | 507.8% |  |
| 2014-04-15 | DK@2006-05-04 | DK | -0.19867 | 5.6% | -1.1133% | -423.3% |  |
| 2014-01-24 | PX@2004-01-02 | PX | -0.26476 | -3.3% | 0.8692% | 330.5% |  |
| 2014-03-18 | DK@2006-05-04 | DK | -0.19418 | 3.8% | -0.7405% | -281.6% |  |
| 2013-06-20 | PX@2004-01-02 | PX | -0.26744 | -2.6% | 0.7071% | 268.9% |  |
| 2014-02-03 | PX@2004-01-02 | PX | -0.27321 | -2.6% | 0.7032% | 267.4% |  |
| 2013-12-06 | PX@2004-01-02 | PX | -0.27697 | 2.4% | -0.6716% | -255.4% |  |
| 2013-04-25 | WCN@2004-01-02 | WCN | -0.15914 | 4.1% | -0.6469% | -246.0% |  |
| 2014-02-07 | PX@2004-01-02 | PX | -0.27258 | 2.2% | -0.6097% | -231.9% |  |
| 2014-04-11 | DK@2006-05-04 | DK | -0.19991 | -3.0% | 0.5943% | 226.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.07 | 0.19 | 0.22 |

## Trials

Trials in this window, every evaluation counted: **76,218**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
