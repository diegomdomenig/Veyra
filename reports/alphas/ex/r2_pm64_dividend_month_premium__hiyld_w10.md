# r2_pm64_dividend_month_premium__hiyld_w10

Top-third yield payers, predicted ex-date 1-10 sessions ahead.

Family PM, catalogue idea PM64; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.79** |
| Sharpe, gross, unsmoothed | 0.79 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.64 / 0.64 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.80 / 0.80 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 141% / 24% / -12% |
| rank IC (1 session ahead), mean | 0.0008 |
| IC information ratio, annualised | 0.24 |
| IC t-stat (Newey-West, 10 lags) | 0.78 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 84% |
| event IC (scored names only), mean / t-stat | 0.0053 / 1.98 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.48 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.30 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.01 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.78 |
| Sharpe, net, traded one session later | -0.02 |
| Sharpe, net of the cost model ($100M) | -0.28 |
| annual return, net of 5 bps | -0.03% |
| daily turnover | 3.6% |
| cost-model cost a year | 1.05% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.47% / 0.21% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.79 | 0.68 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.79 | 0.68 |
| residual Sharpe after momentum and reversal | 0.64 | 0.63 |
| Sharpe, gross, returns clipped at ±30% | 0.80 | 0.66 |
| rank IC x 100 | 0.08 | -0.07 |
| IC t-stat | 0.78 | -0.78 |
| P&L t-stat, gross, unsmoothed | 2.48 | 2.24 |
| Sharpe, gross, best-net half-life | 0.30 | 0.02 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.01 | -0.23 |
| best-net half-life | 60 | 60 |
| style R² | 0.72 | 0.67 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.79 | **0.64** | 0.16 | 0.02 | 0.22 |
| unsmoothed (h0) | 0.79 | 0.64 | 0.16 | 0.02 | 0.22 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.16 | 0.21 | 0.05 | -0.06 | 0.06 | 0.61 | -0.10 | 0.45 | 0.09 | -0.66 | -0.38 | -0.30 | -0.31 | 0.39 | 0.72 | -0.61 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.78 | 0.79 | -1.22% | 2.21% | 17.5% |
| 2 | -0.72 | 0.48 | -1.15% | 1.67% | 13.2% |
| 5 | -0.73 | 0.25 | -1.21% | 1.37% | 10.9% |
| 10 | -0.60 | 0.14 | -1.10% | 1.10% | 8.7% |
| 20 | -0.37 | 0.15 | -0.76% | 0.82% | 6.5% |
| 40 | -0.11 | 0.26 | -0.24% | 0.56% | 4.5% |
| 60 | -0.01 | 0.30 | -0.03% | 0.45% | 3.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.08 | 0.08 | 0.06 | 0.09 | 0.13 | 0.11 | 0.11 | 0.11 | 0.09 | 0.14 | 0.10 | 0.13 | 0.10 | 0.10 | 0.05 | 0.06 | 0.02 | -0.01 | -0.02 | -0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.66 | 4.71 | 2.60 | 4.71 | 2.60 | -0.05 | -0.60 |
| 2013 | 0.31 | 1.88 | -0.29 | 1.88 | -0.29 | 0.58 | 0.03 |
| 2014 | -0.19 | 0.24 | -1.88 | 0.24 | -1.88 | -0.05 | -0.63 |
| 2015 | -0.40 | -0.81 | -2.38 | -0.81 | -2.38 | 1.21 | 0.81 |
| 2016 | -0.60 | -1.77 | -3.39 | -1.77 | -3.39 | -2.09 | -2.43 |
| 2017 | 0.05 | 0.64 | -1.27 | 0.64 | -1.27 | 1.50 | 1.11 |
| 2018 | -0.06 | -0.47 | -2.20 | -0.47 | -2.20 | 0.83 | 0.46 |
| 2019 | -0.11 | 1.44 | -0.12 | 1.44 | -0.12 | 0.48 | 0.16 |
| 2020 | 0.28 | 1.86 | 0.88 | 1.86 | 0.88 | 0.82 | 0.64 |
| 2021 | 0.85 | 0.79 | -0.67 | 0.79 | -0.67 | -0.15 | -0.41 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.79

- Top 1% of name-days: 141% of the gross P&L (24% of the absolute contributions); top 10 names: -12%.
- Returns clipped at ±30%: gross Sharpe 0.80 (return a year 1.24% against 1.23%).
- Against the market: long side 0.73% a year (Sharpe 0.27), short side 0.52% (Sharpe 0.16; positive = its names lagged the market); long share 58%. Raw: long 8.59%, short -7.36%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 66% | 0.82% | 0.86 | 0.32 |
| mid | 5% | 0.06% | 0.06 | 0.30 |
| high | 29% | 0.36% | 0.38 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| IHP@2004-01-02 | DIN | -0.138% | -11.2% | 2517 |
| CODI@2006-05-11 | CODI | 0.097% | 7.9% | 2411 |
| TRGP@2010-12-07 | TRGP | 0.087% | 7.0% | 2517 |
| SSW@2005-08-09 | ATCO | 0.083% | 6.7% | 2517 |
| PLCE@2004-01-02 | PLCE | -0.082% | -6.6% | 2517 |
| OLN@2004-01-02 | OLN | -0.073% | -5.9% | 2517 |
| CVI@2007-10-23 | CVI | -0.067% | -5.4% | 2517 |
| TUP@2004-01-02 | TUP | 0.065% | 5.3% | 2368 |
| BKE@2004-01-02 | BKE | -0.063% | -5.1% | 2517 |
| CY@2004-01-02 |  | -0.063% | -5.1% | 2096 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | DSW@2005-06-29 | DBI | 0.00709 | 85.2% | 0.6036% | 4.9% |  |
| 2020-03-18 | IHP@2004-01-02 | DIN | 0.00821 | -44.2% | -0.3631% | -2.9% |  |
| 2020-03-16 | DSW@2005-06-29 | DBI | 0.00865 | -39.9% | -0.3451% | -2.8% |  |
| 2020-03-17 | DSW@2005-06-29 | DBI | 0.00929 | -31.4% | -0.2919% | -2.4% |  |
| 2020-03-09 | OXY@2004-01-02 | OXY | 0.00570 | -50.5% | -0.2878% | -2.3% |  |
| 2020-03-18 | IBOC@2004-01-02 | IBOC | 0.00848 | -32.8% | -0.2784% | -2.3% |  |
| 2020-03-17 | PLCE@2004-01-02 | PLCE | 0.00926 | -29.1% | -0.2696% | -2.2% |  |
| 2020-03-18 | XHR@2015-02-04 | XHR | 0.00771 | -33.9% | -0.2612% | -2.1% |  |
| 2020-03-17 | BLI@2004-01-02 | BIG | 0.00895 | 28.5% | 0.2548% | 2.1% |  |
| 2020-03-24 | DSW@2005-06-29 | DBI | 0.00730 | 33.5% | 0.2447% | 2.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.12 | 0.12 | 0.13 |

## Trials

Trials in this window, every evaluation counted: **58,732**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
