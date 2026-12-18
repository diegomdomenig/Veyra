# r2_fs29_cover_vs_bs_gap__acc

The main score dated by the acceptance rule (the filing day if accepted before 15:30 New York time, else the next day) instead of filed + 1 day.

Family FU-S, catalogue idea FS29; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.26** |
| Sharpe, gross, unsmoothed | 0.26 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.44 / 0.44 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.37 / 0.37 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 155% / 15% / 72% |
| rank IC (1 session ahead), mean | -0.0005 |
| IC information ratio, annualised | -0.23 |
| IC t-stat (Newey-West, 10 lags) | -0.69 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 8% |
| event IC (scored names only), mean / t-stat | 0.0011 / 0.85 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.79 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.08 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.24 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.65 |
| Sharpe, net, traded one session later | -0.25 |
| Sharpe, net of the cost model ($100M) | -0.60 |
| annual return, net of 5 bps | -0.52% |
| daily turnover | 3.5% |
| cost-model cost a year | 1.21% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.03% / -0.87% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.82.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.26 | 0.20 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.26 | 0.20 |
| residual Sharpe after momentum and reversal | 0.44 | 0.36 |
| Sharpe, gross, returns clipped at ±30% | 0.37 | 0.38 |
| rank IC x 100 | -0.05 | 0.03 |
| IC t-stat | -0.69 | 0.43 |
| P&L t-stat, gross, unsmoothed | 0.79 | 0.61 |
| Sharpe, gross, best-net half-life | 0.08 | 0.05 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.24 | -0.14 |
| best-net half-life | 20 | 40 |
| style R² | 0.50 | 0.70 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.26 | **0.44** | -0.22 | 0.02 | 0.18 |
| unsmoothed (h0) | 0.26 | 0.44 | -0.22 | 0.02 | 0.18 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | 0.05 | -0.35 | 0.04 | 0.02 | -0.16 | -0.51 | 0.02 | -0.41 | 0.06 | 0.35 | 0.39 | 0.43 | 0.37 | -0.35 | 0.50 | -0.29 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.65 | 0.26 | -1.57% | 1.93% | 15.4% |
| 2 | -0.49 | 0.17 | -1.11% | 1.23% | 9.8% |
| 5 | -0.36 | 0.15 | -0.76% | 0.83% | 6.6% |
| 10 | -0.28 | 0.12 | -0.59% | 0.58% | 4.6% |
| 20 | -0.24 | 0.08 | -0.52% | 0.44% | 3.5% |
| 40 | -0.25 | 0.03 | -0.56% | 0.37% | 2.9% |
| 60 | -0.27 | -0.02 | -0.64% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.05 | -0.03 | -0.06 | -0.08 | -0.08 | -0.09 | -0.07 | -0.05 | -0.07 | -0.07 | -0.05 | -0.05 | -0.01 | -0.02 | -0.02 | -0.01 | -0.02 | -0.03 | -0.03 | 0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.12 | 0.60 | -0.46 | 0.60 | -0.46 | 0.37 | -0.05 |
| 2013 | -0.05 | -0.03 | -1.15 | -0.03 | -1.15 | 0.04 | -0.45 |
| 2014 | -0.15 | -0.75 | -1.81 | -0.75 | -1.81 | -0.07 | -0.45 |
| 2015 | -0.31 | 0.40 | -0.39 | 0.40 | -0.39 | -0.68 | -0.98 |
| 2016 | 0.28 | 1.44 | 0.48 | 1.44 | 0.48 | 1.73 | 1.40 |
| 2017 | -0.20 | -0.48 | -1.73 | -0.48 | -1.73 | -1.12 | -1.51 |
| 2018 | 0.09 | 0.09 | -0.91 | 0.09 | -0.91 | -0.02 | -0.38 |
| 2019 | -0.08 | 0.22 | -0.68 | 0.22 | -0.68 | 0.15 | -0.16 |
| 2020 | -0.38 | -0.63 | -1.36 | -0.63 | -1.36 | -1.04 | -1.28 |
| 2021 | 0.43 | 1.45 | 0.71 | 1.45 | 0.71 | 1.64 | 1.36 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.26

- Top 1% of name-days: 155% of the gross P&L (15% of the absolute contributions); top 10 names: 72%.
- Returns clipped at ±30%: gross Sharpe 0.37 (return a year 0.87% against 0.62%).
- Against the market: long side 1.31% a year (Sharpe 0.76), short side -0.71% (Sharpe -0.34; positive = its names lagged the market); long share 217%. Raw: long 9.18%, short -8.56%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 78% | 0.49% | 0.36 | 0.33 |
| mid | -25% | -0.15% | -0.10 | 0.34 |
| high | 46% | 0.29% | 0.24 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.159% | -25.6% | 1493 |
| BLI@2004-01-02 | BIG | -0.111% | -18.0% | 1680 |
| LE@2014-04-07 | LE | 0.098% | 15.8% | 1055 |
| PLCE@2004-01-02 | PLCE | 0.097% | 15.6% | 1650 |
| AVAV@2007-01-23 | AVAV | 0.092% | 14.8% | 1666 |
| LAKE@2004-01-02 | LAKE | 0.089% | 14.3% | 258 |
| SMTC@2004-01-02 | SMTC | 0.086% | 13.9% | 1686 |
| DBRN@2004-01-02 | ASNA | 0.085% | 13.8% | 854 |
| RAD@2004-01-02 | RAD | 0.085% | 13.7% | 964 |
| FLEX@2004-01-02 | FLEX | 0.083% | 13.4% | 1676 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | CVM@2004-01-02 | CVM | -0.01110 | 72.5% | -0.8048% | -13.0% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00565 | 134.8% | -0.7621% | -12.3% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00339 | 199.7% | 0.6765% | 10.9% |  |
| 2015-10-14 | BOFI@2005-03-15 | BOFI | -0.01897 | -30.2% | 0.5728% | 9.3% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00202 | 281.1% | -0.5675% | -9.2% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00570 | 92.7% | -0.5288% | -8.5% |  |
| 2015-10-27 | RAD@2004-01-02 | RAD | -0.01239 | 42.6% | -0.5277% | -8.5% |  |
| 2018-10-29 | RHAT@2004-01-02 | RHT | -0.01045 | 45.4% | -0.4743% | -7.7% |  |
| 2013-01-31 | LQDT@2006-02-23 | LQDT | -0.02029 | -22.4% | 0.4546% | 7.3% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00378 | 114.4% | -0.4326% | -7.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.08 | -0.13 | 0.07 |

## Trials

Trials in this window, every evaluation counted: **11,692**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
