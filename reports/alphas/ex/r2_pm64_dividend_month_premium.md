# r2_pm64_dividend_month_premium

Regular payer whose predicted next ex-dividend date is 1-20 sessions ahead: +1; other regular payers balance to zero; non-payers 0 (catalogue main).

Family PM, catalogue idea PM64; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.23** |
| Sharpe, gross, unsmoothed | 0.23 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.16 / 0.16 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.21 / 0.21 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 400% / 15% / 46% |
| rank IC (1 session ahead), mean | -0.0019 |
| IC information ratio, annualised | -0.52 |
| IC t-stat (Newey-West, 10 lags) | -1.78 |
| years with positive IC | 10% |
| share of names scored exactly 0 (sparse above 50%) | 51% |
| event IC (scored names only), mean / t-stat | -0.0000 / -0.04 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.73 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.12 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.23 |
| Sharpe, net of 5 bps/side, best-gross half-life | -2.10 |
| Sharpe, net, traded one session later | -1.27 |
| Sharpe, net of the cost model ($100M) | -2.17 |
| annual return, net of 5 bps | -1.56% |
| daily turnover | 9.1% |
| cost-model cost a year | 2.35% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.09% / -0.07% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.86.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.23 | 0.07 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.23 | 0.07 |
| residual Sharpe after momentum and reversal | 0.16 | 0.10 |
| Sharpe, gross, returns clipped at ±30% | 0.21 | 0.06 |
| rank IC x 100 | -0.19 | -0.19 |
| IC t-stat | -1.78 | -1.87 |
| P&L t-stat, gross, unsmoothed | 0.73 | 0.22 |
| Sharpe, gross, best-net half-life | -0.12 | -0.36 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.23 | -1.28 |
| best-net half-life | 60 | 60 |
| style R² | 0.11 | 0.21 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.23 | **0.16** | 0.02 | 0.01 | 0.01 |
| unsmoothed (h0) | 0.23 | 0.16 | 0.02 | 0.01 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | -0.08 | 0.11 | -0.10 | 0.07 | 0.09 | 0.22 | -0.12 | 0.09 | 0.01 | -0.08 | -0.11 | -0.07 | -0.10 | 0.21 | 0.11 | -1.58 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.10 | 0.23 | -1.89% | 1.84% | 14.6% |
| 2 | -1.78 | 0.07 | -1.66% | 1.47% | 11.7% |
| 5 | -1.75 | 0.03 | -1.64% | 1.41% | 11.2% |
| 10 | -1.74 | 0.01 | -1.66% | 1.42% | 11.2% |
| 20 | -1.66 | -0.05 | -1.69% | 1.39% | 11.0% |
| 40 | -1.38 | -0.07 | -1.60% | 1.27% | 10.1% |
| 60 | -1.23 | -0.12 | -1.56% | 1.15% | 9.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.19 | -0.21 | -0.25 | -0.27 | -0.26 | -0.24 | -0.27 | -0.27 | -0.27 | -0.24 | -0.23 | -0.24 | -0.25 | -0.27 | -0.29 | -0.29 | -0.27 | -0.28 | -0.29 | -0.32 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.32 | 1.63 | -0.88 | 1.63 | -0.88 | 0.03 | -1.20 |
| 2013 | -0.07 | 1.33 | -1.44 | 1.33 | -1.44 | 0.14 | -1.18 |
| 2014 | -0.51 | 1.15 | -1.87 | 1.15 | -1.87 | -1.49 | -3.10 |
| 2015 | -0.38 | -0.55 | -2.95 | -0.55 | -2.95 | 0.40 | -1.09 |
| 2016 | -0.43 | 0.03 | -2.28 | 0.03 | -2.28 | -0.23 | -1.49 |
| 2017 | -0.01 | -0.96 | -3.37 | -0.96 | -3.37 | -0.30 | -1.75 |
| 2018 | -0.10 | -1.23 | -3.53 | -1.23 | -3.53 | 2.69 | 1.30 |
| 2019 | -0.20 | -0.47 | -3.02 | -0.47 | -3.02 | -0.75 | -2.06 |
| 2020 | 0.68 | 1.02 | -0.56 | 1.02 | -0.56 | -0.20 | -0.81 |
| 2021 | -0.56 | 0.38 | -2.14 | 0.38 | -2.14 | -1.11 | -1.95 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.23

- Top 1% of name-days: 400% of the gross P&L (15% of the absolute contributions); top 10 names: 46%.
- Returns clipped at ±30%: gross Sharpe 0.21 (return a year 0.18% against 0.20%).
- Against the market: long side 0.07% a year (Sharpe 0.04), short side 0.14% (Sharpe 0.07; positive = its names lagged the market); long share 35%. Raw: long 7.94%, short -7.73%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 56% | 0.11% | 0.19 | 0.30 |
| mid | -77% | -0.16% | -0.27 | 0.30 |
| high | 122% | 0.25% | 0.43 | 0.40 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CODI@2006-05-11 | CODI | 0.055% | 26.7% | 2411 |
| IHP@2004-01-02 | DIN | -0.045% | -22.2% | 2517 |
| SSW@2005-08-09 | ATCO | 0.045% | 21.9% | 2517 |
| CNSL@2005-07-22 | CNSL | 0.034% | 16.9% | 1865 |
| AVGO@2009-08-06 | AVGO | 0.034% | 16.8% | 2517 |
| SM@2004-01-02 | SM | 0.034% | 16.6% | 2307 |
| METH@2004-01-09 | MEI | -0.032% | -15.9% | 2055 |
| TRGP@2010-12-07 | TRGP | 0.032% | 15.6% | 2517 |
| SABR@2014-04-17 | SABR | -0.031% | -15.1% | 1701 |
| CVI@2007-10-23 | CVI | -0.031% | -15.0% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | PLAY@2014-10-10 | PLAY | 0.00265 | 76.6% | 0.2029% | 10.0% |  |
| 2020-03-19 | DSW@2005-06-29 | DBI | 0.00216 | 85.2% | 0.1838% | 9.0% |  |
| 2019-07-12 | TOWR@2010-10-15 | TOWR | 0.00232 | 69.6% | 0.1614% | 7.9% |  |
| 2020-03-24 | PLAY@2014-10-10 | PLAY | 0.00274 | 57.1% | 0.1565% | 7.7% |  |
| 2020-03-19 | ANK@2004-01-02 | ATNI | 0.00240 | 62.9% | 0.1509% | 7.4% |  |
| 2020-10-08 | EV@2004-01-02 | EV | 0.00289 | 48.1% | 0.1389% | 6.8% |  |
| 2015-12-17 | TK@2004-01-02 | TK | 0.00237 | -58.4% | -0.1387% | -6.8% |  |
| 2020-03-18 | SKYW@2004-01-02 | SKYW | 0.00278 | -44.8% | -0.1247% | -6.1% |  |
| 2020-03-18 | IHP@2004-01-02 | DIN | 0.00278 | -44.2% | -0.1228% | -6.0% |  |
| 2013-10-21 | XTXI@2004-01-13 | XTXI | 0.00169 | 71.5% | 0.1206% | 5.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.18 | -0.27 | -0.06 |

## Trials

Trials in this window, every evaluation counted: **57,206**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
