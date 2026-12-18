# r2_ma25_release_day_return_seasonality__long_fomc_ctrl

Release-day return seasonality: on the eve of a scheduled macro event (FOMC statement, payrolls, CPI), the stock's mean residual return on past events of the same kind (the same stocks win on each event day of a kind), held over the event session: control: the same score on the eves of sessions with no macro calendar event of any kind (``__long`` on FOMC statement eves only).

Family MA, catalogue idea MA25; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.04** |
| Sharpe, gross, unsmoothed | 0.04 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.21 / -0.21 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.08 / 0.08 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -724% / 11% / 83% |
| rank IC (1 session ahead), mean | 0.0008 |
| IC information ratio, annualised | 0.35 |
| IC t-stat (Newey-West, 10 lags) | 1.05 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0009 / 1.11 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.14 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.02 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.32 |
| Sharpe, net of 5 bps/side, best-gross half-life | -3.41 |
| Sharpe, net, traded one session later | -0.31 |
| Sharpe, net of the cost model ($100M) | -0.60 |
| annual return, net of 5 bps | -0.49% |
| daily turnover | 2.2% |
| cost-model cost a year | 0.70% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.24% / -0.21% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 76% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.78.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.04 | 0.10 |
| best-gross half-life | 0 | 5 |
| Sharpe, gross, unsmoothed | 0.04 | 0.04 |
| residual Sharpe after momentum and reversal | -0.21 | -0.03 |
| Sharpe, gross, returns clipped at ±30% | 0.08 | 0.12 |
| rank IC x 100 | 0.08 | 0.01 |
| IC t-stat | 1.05 | 0.05 |
| P&L t-stat, gross, unsmoothed | 0.14 | 0.15 |
| Sharpe, gross, best-net half-life | 0.02 | 0.10 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.32 | -0.14 |
| best-net half-life | 5 | 10 |
| style R² | 0.29 | 0.40 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.04 | **-0.21** | 0.10 | 0.05 | 0.13 |
| unsmoothed (h0) | 0.04 | -0.21 | 0.10 | 0.05 | 0.13 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | 0.00 | 0.28 | 0.11 | -0.15 | 0.19 | 0.31 | -0.21 | 0.19 | 0.07 | -0.24 | -0.11 | -0.15 | -0.07 | 0.23 | 0.29 | -0.67 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.41 | 0.04 | -4.75% | 4.61% | 36.6% |
| 2 | -0.35 | 0.01 | -0.54% | 0.30% | 2.4% |
| 5 | -0.32 | 0.02 | -0.49% | 0.27% | 2.2% |
| 10 | -0.33 | 0.01 | -0.49% | 0.26% | 2.1% |
| 20 | -0.33 | -0.00 | -0.50% | 0.25% | 2.0% |
| 40 | -0.34 | -0.01 | -0.50% | 0.24% | 1.9% |
| 60 | -0.33 | -0.00 | -0.49% | 0.24% | 1.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.08 | 0.10 | 0.07 | 0.08 | 0.06 | 0.12 | 0.10 | 0.11 | 0.08 | 0.12 | 0.09 | 0.04 | 0.07 | 0.08 | 0.02 | 0.09 | 0.13 | 0.15 | 0.05 | 0.07 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.22 | 1.06 | -3.26 | 1.06 | -3.26 | 1.30 | 0.84 |
| 2013 | -0.04 | 0.61 | -4.50 | 0.61 | -4.50 | 0.20 | -0.33 |
| 2014 | -0.25 | -1.53 | -6.21 | -1.53 | -6.21 | -0.64 | -1.10 |
| 2015 | -0.12 | -0.90 | -5.37 | -0.90 | -5.37 | -0.64 | -1.09 |
| 2016 | -0.19 | -0.81 | -4.24 | -0.81 | -4.24 | -0.37 | -0.74 |
| 2017 | 0.07 | -0.29 | -4.47 | -0.29 | -4.47 | -0.38 | -0.80 |
| 2018 | -0.12 | -0.61 | -4.85 | -0.61 | -4.85 | -1.28 | -1.68 |
| 2019 | 0.26 | 0.26 | -3.35 | 0.26 | -3.35 | 0.95 | 0.61 |
| 2020 | 1.00 | 1.64 | -0.31 | 1.64 | -0.31 | 1.11 | 0.88 |
| 2021 | -0.02 | -0.73 | -4.31 | -0.73 | -4.31 | -1.07 | -1.38 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.04

- Top 1% of name-days: -724% of the gross P&L (11% of the absolute contributions); top 10 names: 83%.
- Returns clipped at ±30%: gross Sharpe 0.08 (return a year 0.10% against 0.06%).
- Against the market: long side 0.14% a year (Sharpe 0.21), short side -0.09% (Sharpe -0.11; positive = its names lagged the market); long share 262%. Raw: long 5.48%, short -5.43%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -90% | -0.05% | -0.07 | 0.25 |
| mid | -16% | -0.01% | -0.01 | 0.25 |
| high | 206% | 0.12% | 0.17 | 0.25 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| IMMU@2004-01-02 |  | -0.028% | -50.9% | 702 |
| HIBB@2004-01-02 | HIBB | 0.027% | 48.3% | 1916 |
| BLNK@2018-02-14 | BLNK | 0.025% | 45.0% | 247 |
| PHM@2004-01-02 | PHM | -0.025% | -44.7% | 1916 |
| BOOT@2014-10-30 | BOOT | 0.025% | 43.9% | 887 |
| PRTA@2012-12-21 | PRTA | -0.024% | -43.1% | 1256 |
| LGIH@2013-11-07 | LGIH | 0.024% | 42.3% | 1088 |
| W@2014-10-02 | W | 0.024% | 42.1% | 915 |
| SEDG@2015-03-26 | SEDG | 0.023% | 41.6% | 813 |
| OCN@2004-01-02 | OCN | -0.023% | -41.2% | 857 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00080 | 230.9% | -0.1843% | -33.0% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00117 | 121.7% | -0.1423% | -25.4% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | -0.00128 | 109.7% | -0.1399% | -25.0% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00099 | 124.5% | 0.1233% | 22.0% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | -0.00141 | 87.0% | -0.1224% | -21.9% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.00115 | 98.0% | -0.1127% | -20.1% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00073 | 146.0% | 0.1073% | 19.2% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00099 | 108.0% | -0.1066% | -19.1% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00072 | 145.0% | -0.1037% | -18.5% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.00071 | 140.1% | -0.0992% | -17.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.15 | 0.21 | 0.20 |

## Trials

Trials in this window, every evaluation counted: **55,204**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
