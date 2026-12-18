# r2_in27_stake_depletion__top_np_dm3y

IN27: how much of their stakes insiders sold over the year. DEP = shares sold (code S, plans and exercise-linked sales included, sell-to-cover excluded) by officers and directors who are people on the roster with a known stake, with K in the last W sessions, over the sum of (stake + those sales); stake = the latest shares after of each common-stock account reported on a Form 3/4/5 in the last 400 days, split-adjusted; CEO, CFO, COO, president and chair only; numerator: sales without a 10b5-1 flag only; score -(DEP - its own mean over the trailing 3 years, sampled every 21 sessions at lags 0 .. 693, at least 24 samples), W = 252 sessions.

Family IN, catalogue idea IN27; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.49** |
| Sharpe, gross, unsmoothed | 0.49 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.93 / 0.93 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.52 / 0.52 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 133% / 11% / 22% |
| rank IC (1 session ahead), mean | -0.0006 |
| IC information ratio, annualised | -0.36 |
| IC t-stat (Newey-West, 10 lags) | -1.18 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 22% |
| event IC (scored names only), mean / t-stat | -0.0011 / -1.80 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.59 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.42 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.05 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.10 |
| Sharpe, net, traded one session later | -0.07 |
| Sharpe, net of the cost model ($100M) | -0.39 |
| annual return, net of 5 bps | -0.06% |
| daily turnover | 2.1% |
| cost-model cost a year | 0.63% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.60% / -0.14% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 87% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.49 | 0.61 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.49 | 0.61 |
| residual Sharpe after momentum and reversal | 0.93 | 0.90 |
| Sharpe, gross, returns clipped at ±30% | 0.52 | 0.63 |
| rank IC x 100 | -0.06 | -0.06 |
| IC t-stat | -1.18 | -1.08 |
| P&L t-stat, gross, unsmoothed | 1.59 | 1.97 |
| Sharpe, gross, best-net half-life | 0.42 | 0.55 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.05 | 0.14 |
| best-net half-life | 20 | 20 |
| style R² | 0.30 | 0.34 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.49 | **0.93** | -0.14 | -0.03 | 0.32 |
| unsmoothed (h0) | 0.49 | 0.93 | -0.14 | -0.03 | 0.32 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | 0.01 | -0.17 | -0.02 | 0.05 | -0.02 | -0.51 | 0.06 | -0.29 | -0.02 | 0.22 | 0.20 | 0.23 | 0.19 | -0.21 | 0.30 | 0.15 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.10 | 0.49 | -0.11% | 0.40% | 3.2% |
| 2 | -0.07 | 0.45 | -0.07% | 0.32% | 2.6% |
| 5 | -0.06 | 0.43 | -0.07% | 0.30% | 2.4% |
| 10 | -0.06 | 0.42 | -0.06% | 0.28% | 2.2% |
| 20 | -0.05 | 0.42 | -0.06% | 0.27% | 2.1% |
| 40 | -0.07 | 0.39 | -0.08% | 0.26% | 2.0% |
| 60 | -0.08 | 0.37 | -0.09% | 0.25% | 2.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.06 | -0.07 | -0.07 | -0.08 | -0.07 | -0.08 | -0.07 | -0.07 | -0.07 | -0.07 | -0.07 | -0.07 | -0.07 | -0.06 | -0.06 | -0.06 | -0.05 | -0.06 | -0.06 | -0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.03 | 0.65 | -0.08 | 0.65 | -0.08 | 0.04 | -0.52 |
| 2013 | -0.29 | -0.90 | -1.70 | -0.90 | -1.70 | -1.04 | -1.65 |
| 2014 | -0.04 | -0.02 | -0.77 | -0.02 | -0.77 | 0.49 | -0.06 |
| 2015 | -0.13 | 0.65 | 0.08 | 0.65 | 0.08 | 0.80 | 0.35 |
| 2016 | 0.31 | 2.32 | 1.74 | 2.32 | 1.74 | 2.42 | 1.97 |
| 2017 | -0.20 | -0.98 | -1.73 | -0.98 | -1.73 | -1.16 | -1.72 |
| 2018 | -0.28 | 0.65 | 0.01 | 0.65 | 0.01 | 0.48 | -0.03 |
| 2019 | 0.17 | 1.48 | 0.95 | 1.48 | 0.95 | 1.32 | 0.89 |
| 2020 | -0.00 | 0.39 | -0.04 | 0.39 | -0.04 | 0.06 | -0.32 |
| 2021 | -0.20 | 0.02 | -0.54 | 0.02 | -0.54 | 0.09 | -0.36 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.49

- Top 1% of name-days: 133% of the gross P&L (11% of the absolute contributions); top 10 names: 22%.
- Returns clipped at ±30%: gross Sharpe 0.52 (return a year 0.56% against 0.54%).
- Against the market: long side 0.61% a year (Sharpe 0.73), short side -0.06% (Sharpe -0.08; positive = its names lagged the market); long share 111%. Raw: long 8.49%, short -7.94%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 79% | 0.43% | 0.65 | 0.30 |
| mid | 6% | 0.03% | 0.05 | 0.33 |
| high | 15% | 0.08% | 0.13 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| UNFI@2004-01-02 | UNFI | 0.036% | 6.6% | 2517 |
| WTW@2004-01-02 | WW | -0.031% | -5.7% | 2411 |
| ITMN@2004-01-02 |  | 0.029% | 5.4% | 691 |
| ARGN@2004-01-02 | THRM | 0.029% | 5.3% | 2517 |
| OAS@2010-06-17 | OAS | -0.028% | -5.2% | 1807 |
| KRA@2009-12-17 | KRA | 0.028% | 5.2% | 2517 |
| PAMT@2012-03-22 | HEAR | 0.028% | 5.2% | 882 |
| BLDR@2005-06-22 | BLDR | 0.028% | 5.1% | 1595 |
| LCI@2004-01-02 | LCI | 0.027% | 4.9% | 1639 |
| NVAX@2004-01-02 | NVAX | -0.027% | -4.9% | 924 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00105 | 199.7% | 0.2101% | 3.9% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00107 | 170.8% | 0.1831% | 3.4% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00107 | 168.1% | -0.1803% | -3.3% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00123 | 146.0% | -0.1802% | -3.3% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00125 | -84.5% | 0.1055% | 1.9% | yes |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00117 | 87.7% | -0.1024% | -1.9% |  |
| 2021-11-02 | CD@2004-01-02 | CAR | 0.00089 | 108.3% | 0.0963% | 1.8% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00076 | 120.1% | 0.0917% | 1.7% |  |
| 2021-11-18 | DRNA@2014-01-30 | DRNA | 0.00116 | 78.7% | 0.0915% | 1.7% |  |
| 2020-03-19 | DSW@2005-06-29 | DBI | -0.00100 | 85.2% | -0.0854% | -1.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.16 | -0.17 | -0.16 |

## Trials

Trials in this window, every evaluation counted: **65,746**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
