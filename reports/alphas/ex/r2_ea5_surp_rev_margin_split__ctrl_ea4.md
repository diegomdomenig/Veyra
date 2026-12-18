# r2_ea5_surp_rev_margin_split__ctrl_ea4

EA5 control: EA4's main (the revenue surprise over the firm's own revenue-surprise std, own scale only, held 63 sessions, inverse-volatility sizing) on EA5's releases.

Family EA, catalogue idea EA5; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.93** |
| Sharpe, gross, unsmoothed | 0.93 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.93 / 0.93 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.96 / 0.96 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -26% / 11% / -1% |
| rank IC (1 session ahead), mean | 0.0046 |
| IC information ratio, annualised | 1.94 |
| IC t-stat (Newey-West, 10 lags) | 5.31 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 1% |
| event IC (scored names only), mean / t-stat | 0.0063 / 5.74 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.68 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.76 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.44 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.22 |
| Sharpe, net, traded one session later | 0.37 |
| Sharpe, net of the cost model ($100M) | 0.24 |
| annual return, net of 5 bps | 0.71% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.64% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.13% / 0.09% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 85% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.93 | 0.69 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.93 | 0.69 |
| residual Sharpe after momentum and reversal | 0.93 | 0.82 |
| Sharpe, gross, returns clipped at ±30% | 0.96 | 0.71 |
| rank IC x 100 | 0.46 | 0.50 |
| IC t-stat | 5.31 | 5.40 |
| P&L t-stat, gross, unsmoothed | 2.68 | 2.10 |
| Sharpe, gross, best-net half-life | 0.76 | 0.62 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.44 | 0.35 |
| best-net half-life | 60 | 60 |
| style R² | 0.59 | 0.61 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.93 | **0.93** | 0.20 | -0.00 | 0.48 |
| unsmoothed (h0) | 0.93 | 0.93 | 0.20 | -0.00 | 0.48 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.10 | 0.22 | 0.06 | -0.06 | 0.09 | 0.67 | -0.03 | 0.41 | 0.09 | -0.39 | -0.35 | -0.31 | -0.29 | 0.40 | 0.59 | 0.33 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.22 | 0.93 | 0.29% | 0.71% | 5.7% |
| 2 | 0.20 | 0.75 | 0.26% | 0.51% | 4.0% |
| 5 | 0.18 | 0.66 | 0.24% | 0.45% | 3.5% |
| 10 | 0.19 | 0.63 | 0.27% | 0.41% | 3.2% |
| 20 | 0.24 | 0.63 | 0.36% | 0.37% | 2.9% |
| 40 | 0.36 | 0.71 | 0.57% | 0.33% | 2.7% |
| 60 | 0.44 | 0.76 | 0.71% | 0.32% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.46 | 0.43 | 0.42 | 0.41 | 0.40 | 0.40 | 0.40 | 0.40 | 0.39 | 0.39 | 0.39 | 0.40 | 0.39 | 0.38 | 0.37 | 0.37 | 0.37 | 0.38 | 0.37 | 0.36 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | 0.36 | 2.32 | 1.59 | 2.32 | 1.59 | 1.60 | 1.20 |
| 2014 | 0.15 | 0.66 | -0.62 | 0.66 | -0.62 | 2.14 | 1.53 |
| 2015 | 0.80 | 1.88 | 1.11 | 1.88 | 1.11 | 1.73 | 1.36 |
| 2016 | 0.03 | -1.69 | -2.55 | -1.69 | -2.55 | -1.94 | -2.30 |
| 2017 | 0.75 | 2.15 | 1.27 | 2.15 | 1.27 | 2.32 | 1.92 |
| 2018 | 0.62 | 1.68 | 0.81 | 1.68 | 0.81 | 1.17 | 0.76 |
| 2019 | 0.13 | -0.36 | -1.07 | -0.36 | -1.07 | -0.80 | -1.15 |
| 2020 | 0.51 | 0.85 | 0.33 | 0.85 | 0.33 | 0.64 | 0.41 |
| 2021 | 0.71 | 1.76 | 1.04 | 1.76 | 1.04 | 1.86 | 1.53 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.93

- Top 1% of name-days: -26% of the gross P&L (11% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe 0.96 (return a year 1.25% against 1.21%).
- Against the market: long side 1.26% a year (Sharpe 0.68), short side -0.06% (Sharpe -0.03; positive = its names lagged the market); long share 105%. Raw: long 7.63%, short -6.42%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 20% | 0.24% | 0.47 | 0.23 |
| mid | 36% | 0.43% | 0.69 | 0.27 |
| high | 44% | 0.54% | 0.74 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BOBE@2004-01-02 |  | 0.085% | 7.0% | 1085 |
| IHS@2005-11-11 | INFO | -0.072% | -6.0% | 1960 |
| SONC@2004-01-02 |  | -0.064% | -5.2% | 1215 |
| ESL@2004-01-02 |  | -0.063% | -5.2% | 1228 |
| RHAT@2004-01-02 |  | 0.055% | 4.6% | 1392 |
| SNX@2004-01-02 | SNX | 0.048% | 3.9% | 1989 |
| MW@2004-01-02 | TLRD | 0.042% | 3.5% | 1191 |
| SCS@2004-01-02 | SCS | -0.039% | -3.2% | 1859 |
| PKE@2004-01-02 | PKE | -0.035% | -2.9% | 64 |
| AYI@2004-01-02 | AYI | 0.034% | 2.8% | 2086 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-06-25 | MW@2004-01-02 | MW | 0.10031 | 5.7% | 0.5711% | 4.7% |  |
| 2013-06-25 | IHS@2005-11-11 | IHS | -0.11116 | 2.9% | -0.3183% | -2.6% |  |
| 2013-06-21 | IHS@2005-11-11 | IHS | -0.09032 | -3.2% | 0.2875% | 2.4% |  |
| 2013-06-27 | RHAT@2004-01-02 | RHT | 0.06801 | 3.6% | 0.2442% | 2.0% |  |
| 2013-06-26 | SONC@2004-01-02 | SONC | -0.09496 | 2.5% | -0.2389% | -2.0% |  |
| 2013-07-05 | SONC@2004-01-02 | SONC | -0.05690 | 4.0% | -0.2258% | -1.9% |  |
| 2013-06-24 | DBRN@2004-01-02 | ASNA | -0.09630 | -2.1% | 0.1988% | 1.6% |  |
| 2013-06-26 | ALOG@2004-01-02 | ALOG | -0.09320 | -2.1% | 0.1944% | 1.6% |  |
| 2013-06-26 | RHAT@2004-01-02 | RHT | 0.09564 | 2.0% | 0.1940% | 1.6% |  |
| 2013-06-27 | BOBE@2004-01-02 | BOBE | 0.11566 | 1.6% | 0.1865% | 1.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.19 | 0.41 | 0.74 |

## Trials

Trials in this window, every evaluation counted: **39,454**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
