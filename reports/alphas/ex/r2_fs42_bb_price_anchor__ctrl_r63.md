# r2_fs42_bb_price_anchor__ctrl_r63

Control: minus the 63-session return through t-1 among anchor names.

Family FU-S, catalogue idea FS42; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.36** |
| Sharpe, gross, unsmoothed | 0.36 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.18 / 0.18 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.36 / 0.36 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 66% / 14% / 43% |
| rank IC (1 session ahead), mean | -0.0001 |
| IC information ratio, annualised | -0.06 |
| IC t-stat (Newey-West, 10 lags) | -0.18 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0002 / -0.12 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.15 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.25 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.04 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.32 |
| Sharpe, net, traded one session later | -0.06 |
| Sharpe, net of the cost model ($100M) | -0.35 |
| annual return, net of 5 bps | -0.16% |
| daily turnover | 6.8% |
| cost-model cost a year | 2.01% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.27% / -0.30% |
| beta to the equal-weighted market | 0.05 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.85.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.36 | 0.37 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.36 | 0.37 |
| residual Sharpe after momentum and reversal | 0.18 | 0.16 |
| Sharpe, gross, returns clipped at ±30% | 0.36 | 0.37 |
| rank IC x 100 | -0.01 | -0.01 |
| IC t-stat | -0.18 | -0.10 |
| P&L t-stat, gross, unsmoothed | 1.15 | 1.25 |
| Sharpe, gross, best-net half-life | 0.25 | 0.23 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.04 | 0.09 |
| best-net half-life | 5 | 20 |
| style R² | 0.35 | 0.49 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.36 | **0.18** | -0.33 | 0.49 | 0.33 |
| unsmoothed (h0) | 0.36 | 0.18 | -0.33 | 0.49 | 0.33 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.25 | 0.23 | -0.04 | -0.10 | 0.06 | 0.16 | -0.43 | -0.23 | -0.18 | -0.21 | 0.22 | 0.25 | 0.25 | 0.22 | -0.10 | 0.35 | -0.44 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.32 | 0.36 | -1.30% | 2.55% | 20.2% |
| 2 | -0.06 | 0.31 | -0.24% | 1.20% | 9.5% |
| 5 | -0.04 | 0.25 | -0.16% | 0.85% | 6.8% |
| 10 | -0.05 | 0.20 | -0.19% | 0.68% | 5.4% |
| 20 | -0.07 | 0.15 | -0.26% | 0.55% | 4.3% |
| 40 | -0.10 | 0.09 | -0.36% | 0.45% | 3.6% |
| 60 | -0.13 | 0.05 | -0.49% | 0.40% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.01 | -0.01 | 0.00 | -0.03 | -0.02 | -0.03 | -0.03 | -0.04 | -0.09 | -0.08 | -0.08 | -0.06 | -0.06 | -0.06 | -0.08 | -0.08 | -0.08 | -0.10 | -0.10 | -0.12 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.18 | 1.37 | 0.43 | 1.37 | 0.43 | 1.81 | 1.43 |
| 2013 | 0.03 | -0.11 | -1.18 | -0.11 | -1.18 | 0.38 | -0.06 |
| 2014 | -0.08 | -0.82 | -1.81 | -0.82 | -1.81 | -0.75 | -1.15 |
| 2015 | -0.30 | -1.03 | -1.83 | -1.03 | -1.83 | -1.14 | -1.45 |
| 2016 | 0.06 | 0.40 | -0.64 | 0.40 | -0.64 | 0.21 | -0.20 |
| 2017 | -0.12 | -0.02 | -0.97 | -0.02 | -0.97 | -0.03 | -0.39 |
| 2018 | -0.10 | -0.96 | -1.77 | -0.96 | -1.77 | -0.98 | -1.29 |
| 2019 | 0.09 | 1.03 | 0.13 | 1.03 | 0.13 | 0.89 | 0.55 |
| 2020 | 0.20 | 1.49 | 1.12 | 1.49 | 1.12 | 1.17 | 1.00 |
| 2021 | -0.07 | 0.43 | -0.26 | 0.43 | -0.26 | 0.04 | -0.22 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.36

- Top 1% of name-days: 66% of the gross P&L (14% of the absolute contributions); top 10 names: 43%.
- Returns clipped at ±30%: gross Sharpe 0.36 (return a year 1.47% against 1.50%).
- Against the market: long side 1.64% a year (Sharpe 0.57), short side -0.13% (Sharpe -0.04; positive = its names lagged the market); long share 108%. Raw: long 9.51%, short -8.01%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -40% | -0.59% | -0.36 | 0.23 |
| mid | -7% | -0.10% | -0.05 | 0.31 |
| high | 146% | 2.19% | 0.85 | 0.46 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| QDEL@2004-01-02 | QDEL | 0.241% | 16.1% | 670 |
| FLEX@2004-01-02 | FLEX | 0.167% | 11.1% | 1940 |
| ASIXw@2016-09-15 | ASIX | -0.144% | -9.7% | 451 |
| ELF@2016-09-22 | ELF | 0.138% | 9.2% | 239 |
| WDR@2004-01-02 |  | 0.135% | 9.0% | 2241 |
| ALXN@2004-01-02 | ALXN | 0.123% | 8.2% | 1210 |
| CHGO@2004-01-02 | BJRI | -0.123% | -8.2% | 946 |
| CROX@2006-02-08 | CROX | -0.122% | -8.2% | 1080 |
| FII@2004-01-02 | FHI | 0.117% | 7.8% | 1028 |
| WLP@2004-01-02 | ANTM | 0.117% | 7.8% | 1971 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-04-10 | PAY@2005-04-29 | PAY | 0.01275 | 51.9% | 0.6611% | 4.4% |  |
| 2020-03-24 | LCC@2005-09-27 | AAL | 0.01781 | 35.8% | 0.6376% | 4.3% |  |
| 2020-03-19 | DXC@2017-04-03 | DXC | 0.01759 | 33.9% | 0.5969% | 4.0% |  |
| 2020-03-18 | EXTN@2015-11-04 | EXTN | -0.02461 | -23.8% | 0.5859% | 3.9% |  |
| 2020-12-03 | WDR@2004-01-02 | WDR | 0.01132 | 50.4% | 0.5709% | 3.8% |  |
| 2017-08-03 | STMP@2004-01-02 | STMP | -0.01358 | 35.9% | -0.4872% | -3.3% |  |
| 2020-03-24 | DXC@2017-04-03 | DXC | 0.01140 | 40.2% | 0.4587% | 3.1% |  |
| 2020-03-19 | BHE@2004-01-02 | BHE | 0.02052 | 22.1% | 0.4536% | 3.0% |  |
| 2020-01-28 | DLPH@2017-12-05 | DLPH | 0.00735 | 59.8% | 0.4396% | 2.9% |  |
| 2020-03-09 | EXTN@2015-11-04 | EXTN | -0.01827 | -23.9% | 0.4359% | 2.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.12 | -0.04 | 0.05 |

## Trials

Trials in this window, every evaluation counted: **56,506**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
