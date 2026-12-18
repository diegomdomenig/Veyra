# r2_ma25_release_day_return_seasonality__long_excess

Release-day return seasonality: on the eve of a scheduled macro event (FOMC statement, payrolls, CPI), the stock's mean residual return on past events of the same kind (the same stocks win on each event day of a kind), held over the event session: ``__long`` as an excess: the event mean of the industry-relative return minus its mean over all of the last 1,000 sessions, over the event mean's standard error.

Family MA, catalogue idea MA25; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.86** |
| Sharpe, gross, unsmoothed | 0.86 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.82 / 0.82 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.86 / 0.86 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 17% / 11% / 21% |
| rank IC (1 session ahead), mean | 0.0060 |
| IC information ratio, annualised | 2.35 |
| IC t-stat (Newey-West, 10 lags) | 3.15 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0061 / 3.12 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.92 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.05 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.33 |
| Sharpe, net of 5 bps/side, best-gross half-life | -3.82 |
| Sharpe, net, traded one session later | -0.38 |
| Sharpe, net of the cost model ($100M) | -0.74 |
| annual return, net of 5 bps | -0.48% |
| daily turnover | 2.3% |
| cost-model cost a year | 0.88% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.11% / -0.05% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 12% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.70.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.86 | 1.06 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.86 | 1.06 |
| residual Sharpe after momentum and reversal | 0.82 | 1.02 |
| Sharpe, gross, returns clipped at ±30% | 0.86 | 1.06 |
| rank IC x 100 | 0.60 | 1.12 |
| IC t-stat | 3.15 | 2.95 |
| P&L t-stat, gross, unsmoothed | 2.92 | 3.54 |
| Sharpe, gross, best-net half-life | 0.05 | 0.19 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.33 | -0.04 |
| best-net half-life | 60 | 60 |
| style R² | 0.09 | 0.38 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.86 | **0.82** | 0.00 | 0.01 | 0.00 |
| unsmoothed (h0) | 0.86 | 0.82 | 0.00 | 0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | 0.01 | 0.12 | 0.12 | -0.11 | 0.05 | 0.02 | -0.13 | -0.03 | 0.08 | -0.08 | 0.07 | -0.04 | 0.04 | 0.05 | 0.09 | -0.41 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.82 | 0.86 | -2.57% | 3.06% | 24.3% |
| 2 | -2.00 | 0.24 | -2.47% | 2.63% | 20.8% |
| 5 | -1.53 | -0.26 | -2.28% | 1.67% | 13.3% |
| 10 | -0.54 | -0.09 | -0.81% | 0.42% | 3.3% |
| 20 | -0.41 | -0.02 | -0.62% | 0.33% | 2.6% |
| 40 | -0.35 | 0.03 | -0.51% | 0.30% | 2.4% |
| 60 | -0.33 | 0.05 | -0.48% | 0.30% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.60 | -0.38 | 0.05 | -0.23 | -0.01 | 0.24 | -0.28 | -0.49 | -0.25 | -0.56 | -0.00 | -0.19 | 0.25 | -0.15 | 0.21 | 0.31 | -0.24 | 0.05 | 0.05 | 0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.91 | 1.88 | -6.14 | 1.88 | -6.14 | 1.47 | 1.02 |
| 2013 | -0.30 | -0.29 | -7.07 | -0.29 | -7.07 | -0.35 | -0.89 |
| 2014 | 0.89 | 0.76 | -5.01 | 0.76 | -5.01 | -0.89 | -1.35 |
| 2015 | -0.27 | -0.11 | -4.65 | -0.11 | -4.65 | -2.22 | -2.56 |
| 2016 | 1.14 | 1.57 | -5.05 | 1.57 | -5.05 | 1.36 | 1.03 |
| 2017 | 0.67 | 1.56 | -4.16 | 1.56 | -4.16 | -1.54 | -2.04 |
| 2018 | -0.00 | -0.16 | -5.57 | -0.16 | -5.57 | -0.60 | -1.06 |
| 2019 | 0.02 | 0.73 | -6.12 | 0.73 | -6.12 | 1.61 | 1.16 |
| 2020 | 2.28 | 2.27 | -0.68 | 2.27 | -0.68 | 0.86 | 0.57 |
| 2021 | 0.82 | 0.53 | -2.29 | 0.53 | -2.29 | -0.11 | -0.48 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.86

- Top 1% of name-days: 17% of the gross P&L (11% of the absolute contributions); top 10 names: 21%.
- Returns clipped at ±30%: gross Sharpe 0.86 (return a year 0.52% against 0.53%).
- Against the market: long side 0.23% a year (Sharpe 0.72), short side 0.30% (Sharpe 0.88; positive = its names lagged the market); long share 44%. Raw: long 2.31%, short -1.79%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 34% | 0.18% | 0.57 | 0.04 |
| mid | 21% | 0.11% | 0.35 | 0.04 |
| high | 45% | 0.24% | 0.94 | 0.04 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TUP@2004-01-02 | TUP | 0.014% | 2.6% | 293 |
| PCG@2004-01-02 | PCG | 0.013% | 2.4% | 310 |
| MNTA@2004-06-22 |  | 0.012% | 2.3% | 272 |
| SA@2004-04-20 | SA | 0.012% | 2.2% | 294 |
| CHRS@2014-11-06 | CHRS | 0.011% | 2.2% | 164 |
| IRBT@2005-11-09 | IRBT | 0.011% | 2.1% | 310 |
| ITT@2004-01-02 | ITT | 0.011% | 2.0% | 310 |
| APPN@2017-05-25 | APPN | 0.010% | 1.9% | 84 |
| TGI@2004-01-02 | TGI | 0.010% | 1.8% | 310 |
| RRGB@2004-01-02 | RRGB | 0.010% | 1.8% | 310 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-10-10 | RARX@2016-10-26 | RARX | 0.00094 | 101.1% | 0.0948% | 1.8% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00086 | 96.0% | -0.0824% | -1.6% |  |
| 2021-01-13 | GME@2004-01-02 | GME | -0.00121 | 57.4% | -0.0696% | -1.3% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | 0.00078 | -84.5% | -0.0661% | -1.3% | yes |
| 2012-08-03 | NITE@2004-01-02 | KCG | 0.00105 | 57.0% | 0.0597% | 1.1% |  |
| 2020-12-10 | SGMO@2004-01-02 | SGMO | 0.00112 | 53.0% | 0.0593% | 1.1% |  |
| 2015-07-29 | RJET@2004-05-27 | RJET | 0.00111 | 52.9% | 0.0586% | 1.1% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00065 | 87.7% | -0.0571% | -1.1% |  |
| 2019-07-31 | TWOU@2014-03-28 | TWOU | -0.00085 | -64.9% | 0.0554% | 1.1% |  |
| 2016-12-15 | PACB@2010-10-27 | PACB | -0.00122 | -43.6% | 0.0534% | 1.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.37 | 0.53 | 0.78 |

## Trials

Trials in this window, every evaluation counted: **55,036**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
