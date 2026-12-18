# r2_ma25_release_day_return_seasonality__payrolls

Release-day return seasonality: on the eve of a scheduled macro event (FOMC statement, payrolls, CPI), the stock's mean residual return on past events of the same kind (the same stocks win on each event day of a kind), held over the event session: the main on payroll eves only.

Family MA, catalogue idea MA25; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.36** |
| Sharpe, gross, unsmoothed | 0.36 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.33 / 0.33 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.36 / 0.36 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 72% / 11% / 57% |
| rank IC (1 session ahead), mean | 0.0025 |
| IC information ratio, annualised | 1.20 |
| IC t-stat (Newey-West, 10 lags) | 0.84 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0027 / 0.82 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.15 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.12 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.32 |
| Sharpe, net of 5 bps/side, best-gross half-life | -2.78 |
| Sharpe, net, traded one session later | -0.32 |
| Sharpe, net of the cost model ($100M) | -0.65 |
| annual return, net of 5 bps | -0.37% |
| daily turnover | 2.0% |
| cost-model cost a year | 0.64% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.39% / -0.24% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 5% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.36 | 0.15 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.36 | 0.15 |
| residual Sharpe after momentum and reversal | 0.33 | 0.15 |
| Sharpe, gross, returns clipped at ±30% | 0.36 | 0.14 |
| rank IC x 100 | 0.25 | 0.11 |
| IC t-stat | 0.84 | 0.28 |
| P&L t-stat, gross, unsmoothed | 1.15 | 0.48 |
| Sharpe, gross, best-net half-life | 0.12 | 0.07 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.32 | -0.25 |
| best-net half-life | 20 | 20 |
| style R² | 0.07 | 0.28 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.36 | **0.33** | 0.00 | 0.00 | 0.00 |
| unsmoothed (h0) | 0.36 | 0.33 | 0.00 | 0.00 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.08 | -0.09 | 0.11 | -0.11 | 0.00 | 0.15 | 0.10 | 0.03 | 0.13 | -0.02 | 0.00 | 0.02 | 0.02 | -0.08 | 0.07 | -0.38 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.78 | 0.36 | -1.09% | 1.20% | 9.5% |
| 2 | -2.16 | -0.33 | -1.53% | 1.24% | 9.9% |
| 5 | -1.85 | -0.39 | -1.80% | 1.30% | 10.3% |
| 10 | -0.83 | -0.11 | -1.04% | 0.66% | 5.3% |
| 20 | -0.32 | 0.12 | -0.37% | 0.25% | 2.0% |
| 40 | -0.36 | 0.07 | -0.41% | 0.25% | 2.0% |
| 60 | -0.35 | 0.08 | -0.40% | 0.25% | 1.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.25 | -0.46 | -0.09 | -0.19 | 0.04 | 0.54 | -0.20 | 0.23 | -0.21 | -0.57 | 0.23 | 0.04 | -0.19 | 0.03 | 0.57 | -0.20 | -0.45 | 0.75 | 0.15 | 0.36 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.16 | 0.16 | -3.48 | 0.16 | -3.48 | 0.38 | -0.09 |
| 2013 | 0.54 | 1.39 | -3.99 | 1.39 | -3.99 | -0.05 | -0.59 |
| 2014 | 0.82 | -0.46 | -3.75 | -0.46 | -3.75 | -0.09 | -0.60 |
| 2015 | 0.56 | 0.55 | -2.12 | 0.55 | -2.12 | -1.20 | -1.69 |
| 2016 | -1.29 | -1.18 | -3.61 | -1.18 | -3.61 | 0.09 | -0.32 |
| 2017 | 1.36 | 1.64 | -1.58 | 1.64 | -1.58 | 1.68 | 1.25 |
| 2018 | -0.74 | -0.84 | -3.69 | -0.84 | -3.69 | 0.52 | 0.11 |
| 2019 | -1.17 | -0.73 | -3.58 | -0.73 | -3.58 | 0.47 | 0.07 |
| 2020 | 1.73 | 1.68 | -1.70 | 1.68 | -1.70 | -0.09 | -0.50 |
| 2021 | 0.52 | 0.86 | -1.55 | 0.86 | -1.55 | -0.54 | -0.93 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.36

- Top 1% of name-days: 72% of the gross P&L (11% of the absolute contributions); top 10 names: 57%.
- Returns clipped at ±30%: gross Sharpe 0.36 (return a year 0.12% against 0.12%).
- Against the market: long side 0.15% a year (Sharpe 0.65), short side -0.03% (Sharpe -0.15; positive = its names lagged the market); long share 125%. Raw: long 1.68%, short -1.56%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 94% | 0.11% | 0.50 | 0.02 |
| mid | -20% | -0.02% | -0.13 | 0.02 |
| high | 26% | 0.03% | 0.22 | 0.02 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GCO@2004-01-02 | GCO | 0.010% | 8.7% | 120 |
| NUS@2004-01-02 | NUS | 0.010% | 8.4% | 120 |
| CHRS@2014-11-06 | CHRS | 0.010% | 8.0% | 55 |
| DCPH@2017-09-28 | DCPH | 0.008% | 7.0% | 20 |
| ITT@2004-01-02 | ITT | 0.008% | 6.8% | 120 |
| SNCR@2006-06-15 | SNCR | 0.008% | 6.3% | 78 |
| ERII@2008-07-02 | ERII | 0.007% | 6.1% | 46 |
| NLNK@2011-11-11 | NLNK | 0.007% | 6.0% | 34 |
| PBYI@2012-10-19 | PBYI | 0.007% | 6.0% | 77 |
| CCXI@2012-02-08 | CCXI | -0.007% | -5.8% | 7 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-11-05 | DCPH@2017-09-28 | DCPH | -0.00104 | -75.5% | 0.0782% | 6.5% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00074 | 96.0% | -0.0712% | -5.9% |  |
| 2018-11-02 | PBYI@2012-10-19 | PBYI | -0.00101 | -48.0% | 0.0487% | 4.0% |  |
| 2018-05-04 | UEIC@2004-01-02 | UEIC | -0.00118 | -36.1% | 0.0427% | 3.5% |  |
| 2015-11-06 | ECOM@2013-05-23 | ECOM | 0.00092 | 45.0% | 0.0416% | 3.4% |  |
| 2016-02-05 | DATA@2013-05-17 | DATA | 0.00084 | -49.4% | -0.0416% | -3.4% |  |
| 2017-10-06 | SNCR@2006-06-15 | SNCR | 0.00130 | 32.0% | 0.0416% | 3.4% |  |
| 2015-11-06 | LXU@2004-01-02 | LXU | -0.00094 | -44.0% | 0.0414% | 3.4% |  |
| 2015-08-07 | CENX@2004-01-02 | CENX | 0.00111 | -37.0% | -0.0410% | -3.4% |  |
| 2018-04-06 | NLNK@2011-11-11 | NLNK | -0.00093 | -42.6% | 0.0395% | 3.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.19 | 0.24 | 0.34 |

## Trials

Trials in this window, every evaluation counted: **52,180**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
