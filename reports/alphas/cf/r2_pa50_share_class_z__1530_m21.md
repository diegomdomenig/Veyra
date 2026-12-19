# r2_pa50_share_class_z__1530_m21

__1530 with the mean and sd of the close ratio over 21 sessions.

Family PX-A, catalogue idea PA50; neutralisation: market; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **-0.51** |
| Sharpe, gross, unsmoothed | -0.61 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | -0.49 / -0.61 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | -0.51 / -0.61 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 89% / 10% / 116% |
| rank IC (1 session ahead), mean | n/a |
| IC information ratio, annualised | n/a |
| IC t-stat (Newey-West, 10 lags) | n/a |
| years with positive IC | 0% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0031 / 0.23 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.92 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.62 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.70 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.79 |
| Sharpe, net, traded one session later | -0.67 |
| Sharpe, net of the cost model ($100M) | -1.09 |
| annual return, net of 5 bps | -9.00% |
| daily turnover | 6.5% |
| cost-model cost a year | 6.09% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -1.40% / -6.99% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 1% |

## Two neutralisations

Headline: **market** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: market+style. Correlation of their daily gross P&L: 0.71.

| metric | **market** (headline) | market+style |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.51 | -0.11 |
| best-gross half-life | 2 | 40 |
| Sharpe, gross, unsmoothed | -0.61 | -0.92 |
| residual Sharpe after momentum and reversal | -0.49 | -0.16 |
| Sharpe, gross, returns clipped at ±30% | -0.51 | -0.11 |
| rank IC x 100 | n/a | n/a |
| IC t-stat | n/a | n/a |
| P&L t-stat, gross, unsmoothed | -0.92 | -1.32 |
| Sharpe, gross, best-net half-life | -0.62 | -0.11 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.70 | -0.24 |
| best-net half-life | 60 | 40 |
| style R² | 0.04 | 0.04 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (market): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | -0.51 | **-0.49** | -0.08 | 0.01 | 0.01 |
| unsmoothed (h0) | -0.61 | -0.61 | -0.12 | 0.07 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.06 | 0.11 | -0.04 | 0.06 | 0.01 | 0.06 | -0.08 | 0.01 | -0.05 | -0.01 | 0.02 | -0.06 | 0.02 | -0.05 | -0.02 | 0.04 | -0.93 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.20 | -0.61 | -13.73% | 6.51% | 51.7% |
| 2 | -0.79 | -0.51 | -8.71% | 2.83% | 22.4% |
| 5 | -0.86 | -0.65 | -9.38% | 1.96% | 15.5% |
| 10 | -0.99 | -0.83 | -11.20% | 1.51% | 12.0% |
| 20 | -0.81 | -0.70 | -9.80% | 1.17% | 9.3% |
| 40 | -0.78 | -0.69 | -9.87% | 0.91% | 7.2% |
| 60 | -0.70 | -0.62 | -9.00% | 0.81% | 6.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | nan | -0.63 | -0.89 | -0.62 | -1.13 | -0.84 | -0.94 |
| 2023 | nan | -0.37 | -0.68 | -0.63 | -1.35 | -0.46 | -0.53 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe -0.51

- Top 1% of name-days: 89% of the gross P&L (10% of the absolute contributions); top 10 names: 116%.
- Returns clipped at ±30%: gross Sharpe -0.51 (return a year -5.64% against -5.64%).
- Against the market: long side -3.24% a year (Sharpe -0.41), short side -2.40% (Sharpe -0.28; positive = its names lagged the market); long share 57%. Raw: long -2.31%, short -3.33%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 55% | -3.13% | -0.47 | 0.11 |
| mid | -97% | 5.49% | 0.80 | 0.42 |
| high | 142% | -8.00% | -0.91 | 0.47 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| Z@2011-07-20 | Z | -7.111% | 126.1% | 501 |
| LBTYK@2005-09-07 | LBTYK | 3.094% | -54.9% | 501 |
| LGF.B@2016-12-09 | LGF.B | -1.966% | 34.9% | 314 |
| DISCA@2005-07-21 |  | 1.828% | -32.4% | 73 |
| GOOGL@2014-04-03 | GOOGL | 1.710% | -30.3% | 501 |
| FWONK@2017-01-25 | FWONK | -1.442% | 25.6% | 476 |
| LBRDK@2014-11-05 | LBRDK | -1.427% | 25.3% | 501 |
| BRK.A@2004-01-02 | BRK.A | -1.145% | 20.3% | 312 |
| LEN@2004-01-02 | LEN | -1.022% | 18.1% | 501 |
| NYLD@2013-07-17 | CWEN | 0.924% | -16.4% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-02-10 | LGF@2004-01-02 | LGF.A | -0.14489 | 25.3% | -3.6707% | 32.7% |  |
| 2022-01-07 | DISCA@2005-07-21 | DISCA | 0.17260 | 16.9% | 2.9124% | -26.0% |  |
| 2023-05-26 | LGF@2004-01-02 | LGF.A | 0.17466 | 13.8% | 2.4044% | -21.5% |  |
| 2022-05-06 | NWSA@2013-07-01 | NWSA | -0.16103 | -13.3% | 2.1384% | -19.1% |  |
| 2022-05-17 | LGF.B@2016-12-09 | LGF.B | 0.20406 | 10.3% | 2.0924% | -18.7% |  |
| 2023-01-04 | LGF.B@2016-12-09 | LGF.B | -0.12885 | 15.6% | -2.0087% | 17.9% |  |
| 2022-02-11 | Z@2011-07-20 | Z | -0.13813 | 13.5% | -1.8714% | 16.7% |  |
| 2023-11-14 | Z@2011-07-20 | Z | -0.15269 | 12.2% | -1.8686% | 16.7% |  |
| 2022-05-06 | UAA@2016-12-07 | UAA | 0.07445 | -23.8% | -1.7713% | 15.8% |  |
| 2022-11-10 | LEN@2004-01-02 | LEN | 0.13359 | 12.6% | 1.6790% | -15.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.61

- Top 1% of name-days: 47% of the gross P&L (10% of the absolute contributions); top 10 names: 41%.
- Returns clipped at ±30%: gross Sharpe -0.61 (return a year -6.97% against -6.97%).
- Against the market: long side -3.59% a year (Sharpe -0.43), short side -3.38% (Sharpe -0.39; positive = its names lagged the market); long share 52%. Raw: long -2.66%, short -4.31%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 41% | -2.88% | -0.45 | 0.11 |
| mid | -2% | 0.15% | 0.02 | 0.42 |
| high | 61% | -4.24% | -0.46 | 0.47 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| Z@2011-07-20 | Z | -5.847% | 83.9% | 501 |
| FWONK@2017-01-25 | FWONK | -3.533% | 50.7% | 471 |
| DISCA@2005-07-21 |  | 3.287% | -47.2% | 69 |
| GOOGL@2014-04-03 | GOOGL | 2.886% | -41.4% | 501 |
| FOXA@2019-03-19 | FOXA | 2.180% | -31.3% | 501 |
| LBRDK@2014-11-05 | LBRDK | -1.922% | 27.6% | 501 |
| LBTYK@2005-09-07 | LBTYK | 1.569% | -22.5% | 501 |
| LGF.B@2016-12-09 | LGF.B | -1.458% | 20.9% | 314 |
| BRK.A@2004-01-02 | BRK.A | -1.402% | 20.1% | 312 |
| HEI@2004-01-02 | HEI | 1.365% | -19.6% | 455 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-01-07 | DISCA@2005-07-21 | DISCA | 0.20890 | 16.9% | 3.5249% | -25.4% |  |
| 2022-05-17 | LGF.B@2016-12-09 | LGF.B | 0.23926 | 10.3% | 2.4533% | -17.7% |  |
| 2023-11-14 | Z@2011-07-20 | Z | -0.18462 | 12.2% | -2.2593% | 16.3% |  |
| 2022-05-11 | LGF.B@2016-12-09 | LGF.B | 0.17640 | -11.4% | -2.0142% | 14.5% |  |
| 2022-10-17 | FOXA@2019-03-19 | FOXA | -0.20895 | -9.4% | 1.9670% | -14.2% |  |
| 2023-02-10 | LGF@2004-01-02 | LGF.A | -0.07755 | 25.3% | -1.9645% | 14.2% |  |
| 2022-11-10 | LEN@2004-01-02 | LEN | 0.14983 | 12.6% | 1.8831% | -13.6% |  |
| 2022-02-11 | UAA@2016-12-07 | UAA | 0.14945 | -12.5% | -1.8672% | 13.5% |  |
| 2022-11-10 | LGF.B@2016-12-09 | LGF.B | 0.20250 | 9.2% | 1.8565% | -13.4% |  |
| 2022-10-26 | GOOGL@2014-04-03 | GOOGL | -0.20137 | -9.1% | 1.8406% | -13.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| nan | nan | nan |

## Trials

Trials in this window, every evaluation counted: **6,406**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
