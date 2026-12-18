# r2_pm64_dividend_month_premium__k4to20

Doubt clause: the window without its last 3 sessions (4-20 sessions ahead).

Family PM, catalogue idea PM64; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.10** |
| Sharpe, gross, unsmoothed | 0.10 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.02 / 0.02 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.07 / 0.07 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 830% / 16% / 98% |
| rank IC (1 session ahead), mean | -0.0020 |
| IC information ratio, annualised | -0.51 |
| IC t-stat (Newey-West, 10 lags) | -1.73 |
| years with positive IC | 10% |
| share of names scored exactly 0 (sparse above 50%) | 51% |
| event IC (scored names only), mean / t-stat | 0.0002 / 0.22 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.33 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.19 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.30 |
| Sharpe, net of 5 bps/side, best-gross half-life | -2.28 |
| Sharpe, net, traded one session later | -1.34 |
| Sharpe, net of the cost model ($100M) | -2.27 |
| annual return, net of 5 bps | -1.68% |
| daily turnover | 9.5% |
| cost-model cost a year | 2.44% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.13% / -0.11% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.10 | -0.05 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.10 | -0.05 |
| residual Sharpe after momentum and reversal | 0.02 | -0.02 |
| Sharpe, gross, returns clipped at ±30% | 0.07 | -0.06 |
| rank IC x 100 | -0.20 | -0.21 |
| IC t-stat | -1.73 | -1.87 |
| P&L t-stat, gross, unsmoothed | 0.33 | -0.16 |
| Sharpe, gross, best-net half-life | -0.19 | -0.42 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.30 | -1.37 |
| best-net half-life | 60 | 60 |
| style R² | 0.13 | 0.18 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.10 | **0.02** | 0.02 | 0.02 | 0.01 |
| unsmoothed (h0) | 0.10 | 0.02 | 0.02 | 0.02 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | -0.07 | 0.13 | -0.09 | 0.06 | 0.11 | 0.24 | -0.13 | 0.11 | 0.01 | -0.11 | -0.13 | -0.09 | -0.12 | 0.23 | 0.13 | -1.70 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.28 | 0.10 | -2.16% | 2.00% | 15.9% |
| 2 | -1.86 | 0.03 | -1.79% | 1.57% | 12.4% |
| 5 | -1.84 | -0.02 | -1.76% | 1.49% | 11.8% |
| 10 | -1.85 | -0.07 | -1.79% | 1.46% | 11.6% |
| 20 | -1.77 | -0.15 | -1.82% | 1.42% | 11.3% |
| 40 | -1.48 | -0.15 | -1.73% | 1.30% | 10.4% |
| 60 | -1.30 | -0.19 | -1.68% | 1.19% | 9.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.20 | -0.21 | -0.27 | -0.25 | -0.24 | -0.22 | -0.26 | -0.29 | -0.30 | -0.28 | -0.27 | -0.26 | -0.25 | -0.25 | -0.26 | -0.25 | -0.23 | -0.26 | -0.25 | -0.29 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.43 | 1.01 | -1.61 | 1.01 | -1.61 | -0.08 | -1.35 |
| 2013 | -0.13 | 1.30 | -1.61 | 1.30 | -1.61 | 0.32 | -1.04 |
| 2014 | -0.35 | 1.96 | -1.16 | 1.96 | -1.16 | -1.29 | -2.94 |
| 2015 | -0.24 | -0.51 | -3.11 | -0.51 | -3.11 | 0.37 | -1.15 |
| 2016 | -0.50 | 0.30 | -2.22 | 0.30 | -2.22 | -0.76 | -2.06 |
| 2017 | -0.06 | -1.74 | -4.30 | -1.74 | -4.30 | -0.46 | -1.94 |
| 2018 | -0.10 | -1.24 | -3.55 | -1.24 | -3.55 | 2.45 | 1.07 |
| 2019 | -0.36 | -0.82 | -3.40 | -0.82 | -3.40 | -0.70 | -2.03 |
| 2020 | 0.75 | 0.51 | -1.00 | 0.51 | -1.00 | -0.19 | -0.80 |
| 2021 | -0.56 | 0.74 | -1.88 | 0.74 | -1.88 | -1.20 | -2.05 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.10

- Top 1% of name-days: 830% of the gross P&L (16% of the absolute contributions); top 10 names: 98%.
- Returns clipped at ±30%: gross Sharpe 0.07 (return a year 0.07% against 0.10%).
- Against the market: long side 0.02% a year (Sharpe 0.01), short side 0.08% (Sharpe 0.04; positive = its names lagged the market); long share 24%. Raw: long 7.89%, short -7.79%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 2% | 0.00% | 0.00 | 0.30 |
| mid | -76% | -0.08% | -0.12 | 0.30 |
| high | 174% | 0.17% | 0.29 | 0.40 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CODI@2006-05-11 | CODI | 0.055% | 56.1% | 2411 |
| SSW@2005-08-09 | ATCO | 0.047% | 47.1% | 2517 |
| IHP@2004-01-02 | DIN | -0.040% | -40.6% | 2517 |
| AVGO@2009-08-06 | AVGO | 0.037% | 37.9% | 2517 |
| LNC@2004-01-02 | LNC | -0.035% | -35.6% | 2517 |
| THO@2004-01-02 | THO | -0.034% | -34.8% | 2517 |
| SM@2004-01-02 | SM | 0.034% | 34.0% | 2307 |
| UNM@2004-01-02 | UNM | 0.033% | 33.5% | 2517 |
| CNSL@2005-07-22 | CNSL | 0.032% | 32.6% | 1865 |
| CLDN@2004-01-02 | CGI | -0.032% | -32.4% | 1340 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | PLAY@2014-10-10 | PLAY | 0.00275 | 76.6% | 0.2104% | 21.3% |  |
| 2020-03-19 | DSW@2005-06-29 | DBI | 0.00239 | 85.2% | 0.2034% | 20.6% |  |
| 2019-07-12 | TOWR@2010-10-15 | TOWR | 0.00258 | 69.6% | 0.1796% | 18.2% |  |
| 2020-03-24 | PLAY@2014-10-10 | PLAY | 0.00285 | 57.1% | 0.1626% | 16.5% |  |
| 2020-03-19 | ANK@2004-01-02 | ATNI | 0.00248 | 62.9% | 0.1558% | 15.8% |  |
| 2015-12-07 | GMCR@2004-01-02 | GMCR | 0.00213 | 71.9% | 0.1530% | 15.5% |  |
| 2020-10-08 | EV@2004-01-02 | EV | 0.00312 | 48.1% | 0.1503% | 15.2% |  |
| 2015-12-17 | TK@2004-01-02 | TK | 0.00248 | -58.4% | -0.1449% | -14.7% |  |
| 2020-03-18 | SKYW@2004-01-02 | SKYW | 0.00284 | -44.8% | -0.1274% | -12.9% |  |
| 2020-03-18 | IHP@2004-01-02 | DIN | 0.00284 | -44.2% | -0.1257% | -12.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.21 | -0.26 | -0.07 |

## Trials

Trials in this window, every evaluation counted: **57,556**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
