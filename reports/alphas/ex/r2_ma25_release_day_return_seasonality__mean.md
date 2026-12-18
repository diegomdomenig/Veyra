# r2_ma25_release_day_return_seasonality__mean

Release-day return seasonality: on the eve of a scheduled macro event (FOMC statement, payrolls, CPI), the stock's mean residual return on past events of the same kind (the same stocks win on each event day of a kind), held over the event session: the plain mean of e over the past events (not its t-statistic).

Family MA, catalogue idea MA25; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.46** |
| Sharpe, gross, unsmoothed | 0.46 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.39 / 0.39 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.47 / 0.47 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 15% / 12% / 40% |
| rank IC (1 session ahead), mean | 0.0033 |
| IC information ratio, annualised | 1.49 |
| IC t-stat (Newey-West, 10 lags) | 1.71 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0034 / 1.60 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.46 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.08 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.25 |
| Sharpe, net of 5 bps/side, best-gross half-life | -4.25 |
| Sharpe, net, traded one session later | -0.28 |
| Sharpe, net of the cost model ($100M) | -0.58 |
| annual return, net of 5 bps | -0.42% |
| daily turnover | 2.4% |
| cost-model cost a year | 0.86% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.56% / -0.42% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 12% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.46 | 0.69 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.46 | 0.69 |
| residual Sharpe after momentum and reversal | 0.39 | 0.66 |
| Sharpe, gross, returns clipped at ±30% | 0.47 | 0.69 |
| rank IC x 100 | 0.33 | 0.62 |
| IC t-stat | 1.71 | 2.43 |
| P&L t-stat, gross, unsmoothed | 1.46 | 2.28 |
| Sharpe, gross, best-net half-life | 0.08 | -0.02 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.25 | -0.27 |
| best-net half-life | 60 | 60 |
| style R² | 0.32 | 0.44 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.46 | **0.39** | 0.01 | 0.01 | 0.01 |
| unsmoothed (h0) | 0.46 | 0.39 | 0.01 | 0.01 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.09 | -0.10 | 0.21 | 0.13 | -0.13 | 0.14 | 0.44 | -0.05 | 0.34 | 0.08 | -0.24 | -0.22 | -0.18 | -0.22 | 0.22 | 0.32 | -0.50 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -4.25 | 0.46 | -2.82% | 3.06% | 24.3% |
| 2 | -2.17 | 0.15 | -2.59% | 2.63% | 20.9% |
| 5 | -1.28 | -0.04 | -1.96% | 1.67% | 13.3% |
| 10 | -0.45 | -0.03 | -0.73% | 0.43% | 3.4% |
| 20 | -0.38 | -0.02 | -0.62% | 0.34% | 2.7% |
| 40 | -0.29 | 0.05 | -0.48% | 0.31% | 2.5% |
| 60 | -0.25 | 0.08 | -0.42% | 0.30% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.33 | -0.13 | 0.15 | 0.18 | 0.14 | 0.18 | -0.23 | -0.02 | -0.15 | -0.04 | 0.41 | 0.07 | 0.17 | 0.11 | 0.57 | 0.16 | -0.12 | 0.12 | 0.14 | 0.14 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.00 | 0.29 | -6.03 | 0.29 | -6.03 | 0.20 | -0.19 |
| 2013 | -0.51 | -0.62 | -6.24 | -0.62 | -6.24 | -0.68 | -1.12 |
| 2014 | 0.62 | -0.38 | -5.43 | -0.38 | -5.43 | -0.70 | -1.12 |
| 2015 | 0.69 | 0.67 | -3.18 | 0.67 | -3.18 | -1.21 | -1.66 |
| 2016 | -0.45 | -1.18 | -5.84 | -1.18 | -5.84 | -0.59 | -0.99 |
| 2017 | 1.12 | 2.02 | -3.64 | 2.02 | -3.64 | 0.11 | -0.32 |
| 2018 | -0.33 | -1.08 | -5.91 | -1.08 | -5.91 | -0.00 | -0.37 |
| 2019 | 0.49 | 1.71 | -4.00 | 1.71 | -4.00 | 1.41 | 1.09 |
| 2020 | 2.07 | 2.54 | -1.06 | 2.54 | -1.06 | 1.24 | 0.99 |
| 2021 | -0.25 | -0.61 | -4.16 | -0.61 | -4.16 | -0.42 | -0.67 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.46

- Top 1% of name-days: 15% of the gross P&L (12% of the absolute contributions); top 10 names: 40%.
- Returns clipped at ±30%: gross Sharpe 0.47 (return a year 0.27% against 0.27%).
- Against the market: long side 0.21% a year (Sharpe 0.54), short side 0.06% (Sharpe 0.15; positive = its names lagged the market); long share 78%. Raw: long 2.29%, short -2.02%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 21% | 0.06% | 0.18 | 0.04 |
| mid | 42% | 0.11% | 0.37 | 0.04 |
| high | 37% | 0.10% | 0.38 | 0.04 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TUP@2004-01-02 | TUP | 0.021% | 7.7% | 293 |
| IRBT@2005-11-09 | IRBT | 0.018% | 6.8% | 310 |
| FOSL@2004-01-02 | FOSL | -0.016% | -6.0% | 253 |
| PCG@2004-01-02 | PCG | 0.013% | 4.8% | 310 |
| MNTA@2004-06-22 |  | 0.012% | 4.5% | 272 |
| YELL@2004-01-02 | YRCW | 0.012% | 4.5% | 169 |
| TGI@2004-01-02 | TGI | 0.012% | 4.4% | 310 |
| CTCT@2007-10-03 |  | 0.012% | 4.3% | 130 |
| PANL@2004-01-02 | OLED | 0.012% | 4.3% | 310 |
| SNCR@2006-06-15 | SNCR | 0.011% | 4.2% | 199 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00116 | 96.0% | -0.1111% | -4.1% |  |
| 2021-01-13 | GME@2004-01-02 | GME | -0.00193 | 57.4% | -0.1109% | -4.1% |  |
| 2015-07-29 | RJET@2004-05-27 | RJET | 0.00191 | 52.9% | 0.1012% | 3.7% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00115 | 87.7% | -0.1010% | -3.7% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | 0.00097 | -84.5% | -0.0820% | -3.0% | yes |
| 2021-11-05 | DCPH@2017-09-28 | DCPH | -0.00100 | -75.5% | 0.0752% | 2.8% |  |
| 2019-07-31 | TWOU@2014-03-28 | TWOU | -0.00114 | -64.9% | 0.0740% | 2.7% |  |
| 2015-01-16 | ASPS@2009-08-10 | ASPS | -0.00144 | 50.6% | -0.0728% | -2.7% |  |
| 2015-11-06 | CAND@2004-01-02 | ICON | -0.00113 | -57.2% | 0.0650% | 2.4% |  |
| 2015-11-06 | ECOM@2013-05-23 | ECOM | 0.00142 | 45.0% | 0.0639% | 2.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.05 | 0.70 | 0.19 |

## Trials

Trials in this window, every evaluation counted: **52,740**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
