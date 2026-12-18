# r2_ma25_release_day_return_seasonality__long

Release-day return seasonality: on the eve of a scheduled macro event (FOMC statement, payrolls, CPI), the stock's mean residual return on past events of the same kind (the same stocks win on each event day of a kind), held over the event session: the return minus its leave-one-out SIC2 mean (no fitted residual) over all events of the kind within 1,000 sessions (at least 20; about 47 monthly events, 31 FOMC meetings), t-statistic.

Family MA, catalogue idea MA25; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.73** |
| Sharpe, gross, unsmoothed | 0.73 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.66 / 0.66 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.73 / 0.73 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 2% / 11% / 14% |
| rank IC (1 session ahead), mean | 0.0071 |
| IC information ratio, annualised | 2.55 |
| IC t-stat (Newey-West, 10 lags) | 3.73 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0071 / 3.69 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.49 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.22 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.09 |
| Sharpe, net of 5 bps/side, best-gross half-life | -3.61 |
| Sharpe, net, traded one session later | -0.12 |
| Sharpe, net of the cost model ($100M) | -0.41 |
| annual return, net of 5 bps | -0.16% |
| daily turnover | 2.4% |
| cost-model cost a year | 0.87% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.29% / 0.10% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 12% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.74.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.73 | 0.99 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.73 | 0.99 |
| residual Sharpe after momentum and reversal | 0.66 | 0.94 |
| Sharpe, gross, returns clipped at ±30% | 0.73 | 0.99 |
| rank IC x 100 | 0.71 | 1.23 |
| IC t-stat | 3.73 | 3.61 |
| P&L t-stat, gross, unsmoothed | 2.49 | 3.38 |
| Sharpe, gross, best-net half-life | 0.22 | 0.22 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.09 | 0.03 |
| best-net half-life | 60 | 60 |
| style R² | 0.36 | 0.55 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.73 | **0.66** | 0.02 | 0.01 | 0.02 |
| unsmoothed (h0) | 0.73 | 0.66 | 0.02 | 0.01 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.08 | 0.24 | 0.12 | -0.11 | 0.09 | 0.41 | -0.11 | 0.39 | 0.07 | -0.33 | -0.24 | -0.25 | -0.23 | 0.29 | 0.36 | -0.36 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.61 | 0.73 | -2.61% | 3.06% | 24.3% |
| 2 | -1.53 | 0.44 | -2.14% | 2.61% | 20.7% |
| 5 | -1.06 | -0.02 | -1.91% | 1.65% | 13.1% |
| 10 | -0.20 | 0.13 | -0.40% | 0.41% | 3.3% |
| 20 | -0.12 | 0.18 | -0.23% | 0.33% | 2.6% |
| 40 | -0.10 | 0.21 | -0.17% | 0.31% | 2.4% |
| 60 | -0.09 | 0.22 | -0.16% | 0.30% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.71 | -0.21 | 0.21 | 0.09 | 0.20 | 0.38 | -0.26 | -0.23 | -0.16 | -0.22 | 0.33 | 0.01 | 0.34 | -0.06 | 0.59 | 0.40 | -0.17 | 0.05 | 0.15 | 0.13 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.58 | 0.92 | -5.88 | 0.92 | -5.88 | 1.50 | 1.07 |
| 2013 | -0.24 | -0.67 | -7.19 | -0.67 | -7.19 | -0.73 | -1.25 |
| 2014 | 0.72 | 0.34 | -5.77 | 0.34 | -5.77 | -1.13 | -1.61 |
| 2015 | 0.43 | 0.57 | -4.46 | 0.57 | -4.46 | -1.83 | -2.32 |
| 2016 | 0.93 | 0.90 | -4.97 | 0.90 | -4.97 | 0.18 | -0.27 |
| 2017 | 1.35 | 2.15 | -3.42 | 2.15 | -3.42 | -0.03 | -0.49 |
| 2018 | 0.35 | 0.12 | -5.10 | 0.12 | -5.10 | -0.31 | -0.69 |
| 2019 | 0.26 | 0.79 | -5.28 | 0.79 | -5.28 | 1.50 | 1.18 |
| 2020 | 2.35 | 1.78 | -0.59 | 1.78 | -0.59 | 1.36 | 1.16 |
| 2021 | 0.47 | 0.04 | -2.74 | 0.04 | -2.74 | -0.46 | -0.70 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.73

- Top 1% of name-days: 2% of the gross P&L (11% of the absolute contributions); top 10 names: 14%.
- Returns clipped at ±30%: gross Sharpe 0.73 (return a year 0.48% against 0.48%).
- Against the market: long side 0.22% a year (Sharpe 0.65), short side 0.26% (Sharpe 0.71; positive = its names lagged the market); long share 45%. Raw: long 2.30%, short -1.82%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 32% | 0.15% | 0.48 | 0.04 |
| mid | 23% | 0.11% | 0.33 | 0.04 |
| high | 46% | 0.22% | 0.79 | 0.04 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TUP@2004-01-02 | TUP | 0.014% | 2.9% | 293 |
| SA@2004-04-20 | SA | 0.012% | 2.4% | 294 |
| FOSL@2004-01-02 | FOSL | -0.011% | -2.4% | 253 |
| IRBT@2005-11-09 | IRBT | 0.011% | 2.4% | 310 |
| CHRS@2014-11-06 | CHRS | 0.011% | 2.3% | 164 |
| APPN@2017-05-25 | APPN | 0.011% | 2.2% | 84 |
| MNTA@2004-06-22 |  | 0.011% | 2.2% | 272 |
| PCG@2004-01-02 | PCG | 0.011% | 2.2% | 310 |
| TDSC@2004-01-02 | DDD | -0.010% | -2.1% | 299 |
| ITT@2004-01-02 | ITT | 0.010% | 2.1% | 310 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-10-10 | RARX@2016-10-26 | RARX | 0.00097 | 101.1% | 0.0977% | 2.0% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00097 | 87.7% | -0.0855% | -1.8% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00087 | 96.0% | -0.0837% | -1.7% |  |
| 2021-01-13 | GME@2004-01-02 | GME | -0.00127 | 57.4% | -0.0728% | -1.5% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | 0.00085 | -84.5% | -0.0715% | -1.5% | yes |
| 2020-12-10 | SGMO@2004-01-02 | SGMO | 0.00109 | 53.0% | 0.0575% | 1.2% |  |
| 2012-08-03 | NITE@2004-01-02 | KCG | 0.00099 | 57.0% | 0.0566% | 1.2% |  |
| 2019-07-31 | TWOU@2014-03-28 | TWOU | -0.00087 | -64.9% | 0.0562% | 1.2% |  |
| 2014-11-07 | ZONA@2004-01-02 | RPRX | 0.00098 | 56.9% | 0.0558% | 1.2% |  |
| 2015-07-29 | RJET@2004-05-27 | RJET | 0.00104 | 52.9% | 0.0553% | 1.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.40 | 0.63 | 1.00 |

## Trials

Trials in this window, every evaluation counted: **53,076**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
