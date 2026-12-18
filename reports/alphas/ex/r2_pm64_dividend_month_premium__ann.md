# r2_pm64_dividend_month_premium__ann

Main with annual payers admitted (2 regular dividends in 400 sessions suffice).

Family PM, catalogue idea PM64; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.17** |
| Sharpe, gross, unsmoothed | 0.17 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.10 / 0.10 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.16 / 0.16 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 531% / 15% / 62% |
| rank IC (1 session ahead), mean | -0.0021 |
| IC information ratio, annualised | -0.56 |
| IC t-stat (Newey-West, 10 lags) | -1.92 |
| years with positive IC | 10% |
| share of names scored exactly 0 (sparse above 50%) | 49% |
| event IC (scored names only), mean / t-stat | -0.0001 / -0.08 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.55 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.34 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.36 |
| Sharpe, net of 5 bps/side, best-gross half-life | -2.15 |
| Sharpe, net, traded one session later | -1.39 |
| Sharpe, net of the cost model ($100M) | -2.21 |
| annual return, net of 5 bps | -1.76% |
| daily turnover | 8.5% |
| cost-model cost a year | 2.17% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.23% / -0.22% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.82.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.17 | 0.02 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.17 | 0.02 |
| residual Sharpe after momentum and reversal | 0.10 | 0.06 |
| Sharpe, gross, returns clipped at ±30% | 0.16 | 0.03 |
| rank IC x 100 | -0.21 | -0.19 |
| IC t-stat | -1.92 | -1.86 |
| P&L t-stat, gross, unsmoothed | 0.55 | 0.07 |
| Sharpe, gross, best-net half-life | -0.34 | -0.46 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.36 | -1.30 |
| best-net half-life | 60 | 60 |
| style R² | 0.12 | 0.23 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.17 | **0.10** | 0.02 | 0.01 | 0.01 |
| unsmoothed (h0) | 0.17 | 0.10 | 0.02 | 0.01 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | -0.05 | 0.12 | -0.12 | 0.06 | 0.12 | 0.18 | -0.15 | 0.08 | 0.01 | -0.04 | -0.09 | -0.04 | -0.07 | 0.21 | 0.12 | -1.76 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.15 | 0.17 | -1.93% | 1.83% | 14.6% |
| 2 | -1.84 | 0.01 | -1.70% | 1.46% | 11.6% |
| 5 | -1.81 | -0.05 | -1.70% | 1.40% | 11.1% |
| 10 | -1.80 | -0.10 | -1.74% | 1.39% | 11.1% |
| 20 | -1.73 | -0.20 | -1.80% | 1.35% | 10.7% |
| 40 | -1.49 | -0.27 | -1.78% | 1.20% | 9.5% |
| 60 | -1.36 | -0.34 | -1.76% | 1.07% | 8.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.21 | -0.23 | -0.28 | -0.29 | -0.29 | -0.27 | -0.30 | -0.29 | -0.29 | -0.27 | -0.26 | -0.27 | -0.28 | -0.29 | -0.31 | -0.31 | -0.30 | -0.31 | -0.31 | -0.33 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.33 | 1.70 | -0.78 | 1.70 | -0.78 | -0.13 | -1.26 |
| 2013 | -0.11 | 1.30 | -1.50 | 1.30 | -1.50 | -0.11 | -1.42 |
| 2014 | -0.53 | 1.00 | -2.03 | 1.00 | -2.03 | -1.36 | -2.81 |
| 2015 | -0.44 | -0.51 | -2.91 | -0.51 | -2.91 | 0.46 | -0.95 |
| 2016 | -0.45 | -0.01 | -2.30 | -0.01 | -2.30 | -0.09 | -1.24 |
| 2017 | -0.04 | -0.89 | -3.32 | -0.89 | -3.32 | -0.35 | -1.65 |
| 2018 | -0.08 | -1.24 | -3.55 | -1.24 | -3.55 | 2.22 | 0.91 |
| 2019 | -0.19 | -0.56 | -3.12 | -0.56 | -3.12 | -1.48 | -2.70 |
| 2020 | 0.68 | 0.81 | -0.78 | 0.81 | -0.78 | -0.78 | -1.35 |
| 2021 | -0.58 | 0.24 | -2.23 | 0.24 | -2.23 | -1.06 | -1.80 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.17

- Top 1% of name-days: 531% of the gross P&L (15% of the absolute contributions); top 10 names: 62%.
- Returns clipped at ±30%: gross Sharpe 0.16 (return a year 0.14% against 0.15%).
- Against the market: long side 0.08% a year (Sharpe 0.04), short side 0.08% (Sharpe 0.04; positive = its names lagged the market); long share 49%. Raw: long 7.94%, short -7.79%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 47% | 0.07% | 0.12 | 0.30 |
| mid | -91% | -0.14% | -0.24 | 0.30 |
| high | 144% | 0.22% | 0.39 | 0.40 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CODI@2006-05-11 | CODI | 0.054% | 35.4% | 2411 |
| IHP@2004-01-02 | DIN | -0.044% | -29.0% | 2517 |
| SSW@2005-08-09 | ATCO | 0.044% | 28.8% | 2517 |
| SM@2004-01-02 | SM | 0.034% | 22.4% | 2307 |
| AVGO@2009-08-06 | AVGO | 0.034% | 22.2% | 2517 |
| CNSL@2005-07-22 | CNSL | 0.034% | 22.0% | 1865 |
| TRGP@2010-12-07 | TRGP | 0.032% | 20.8% | 2517 |
| METH@2004-01-09 | MEI | -0.032% | -20.8% | 2055 |
| CVI@2007-10-23 | CVI | -0.032% | -20.8% | 2517 |
| SABR@2014-04-17 | SABR | -0.029% | -18.9% | 1701 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | PLAY@2014-10-10 | PLAY | 0.00261 | 76.6% | 0.2000% | 13.1% |  |
| 2020-03-19 | DSW@2005-06-29 | DBI | 0.00215 | 85.2% | 0.1833% | 12.0% |  |
| 2019-07-12 | TOWR@2010-10-15 | TOWR | 0.00231 | 69.6% | 0.1609% | 10.5% |  |
| 2020-03-24 | PLAY@2014-10-10 | PLAY | 0.00270 | 57.1% | 0.1543% | 10.1% |  |
| 2020-03-19 | ANK@2004-01-02 | ATNI | 0.00239 | 62.9% | 0.1503% | 9.8% |  |
| 2020-10-08 | EV@2004-01-02 | EV | 0.00289 | 48.1% | 0.1389% | 9.1% |  |
| 2015-12-17 | TK@2004-01-02 | TK | 0.00238 | -58.4% | -0.1388% | -9.1% |  |
| 2020-03-18 | SKYW@2004-01-02 | SKYW | 0.00274 | -44.8% | -0.1228% | -8.0% |  |
| 2020-03-18 | IHP@2004-01-02 | DIN | 0.00273 | -44.2% | -0.1208% | -7.9% |  |
| 2013-10-21 | XTXI@2004-01-13 | XTXI | 0.00166 | 71.5% | 0.1183% | 7.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.20 | -0.27 | -0.08 |

## Trials

Trials in this window, every evaluation counted: **57,836**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
