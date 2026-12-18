# r2_ps45_rule201_trigger_daily__1530_top

__1530, events in the more liquid half only.

Family PS, catalogue idea PS45; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.48** |
| Sharpe, gross, unsmoothed | 0.48 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.49 / 0.49 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.51 / 0.51 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 105% / 65% / -32% |
| rank IC (1 session ahead), mean | -0.0016 |
| IC information ratio, annualised | -0.22 |
| IC t-stat (Newey-West, 10 lags) | -0.64 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | -0.0082 / -1.09 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.56 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.17 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.34 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.44 |
| Sharpe, net, traded one session later | -0.00 |
| Sharpe, net of the cost model ($100M) | -0.82 |
| annual return, net of 5 bps | -2.20% |
| daily turnover | 7.0% |
| cost-model cost a year | 4.06% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.48% / -0.59% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 81% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.48 | 0.45 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.48 | 0.45 |
| residual Sharpe after momentum and reversal | 0.49 | 0.48 |
| Sharpe, gross, returns clipped at ±30% | 0.51 | 0.47 |
| rank IC x 100 | -0.16 | -0.17 |
| IC t-stat | -0.64 | -0.89 |
| P&L t-stat, gross, unsmoothed | 1.56 | 1.47 |
| Sharpe, gross, best-net half-life | -0.17 | -0.12 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.34 | -0.24 |
| best-net half-life | 60 | 60 |
| style R² | 0.03 | 0.13 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.48 | **0.49** | -0.04 | -0.03 | 0.00 |
| unsmoothed (h0) | 0.48 | 0.49 | -0.04 | -0.03 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.07 | -0.10 | -0.05 | 0.05 | -0.09 | -0.02 | -0.03 | -0.03 | 0.08 | 0.01 | 0.00 | 0.06 | 0.02 | -0.04 | 0.03 | -0.43 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.44 | 0.48 | -13.78% | 18.11% | 143.8% |
| 2 | -1.33 | -0.35 | -8.53% | 6.05% | 48.0% |
| 5 | -0.81 | -0.23 | -4.72% | 3.13% | 24.9% |
| 10 | -0.58 | -0.21 | -3.45% | 1.96% | 15.5% |
| 20 | -0.45 | -0.19 | -2.74% | 1.31% | 10.4% |
| 40 | -0.37 | -0.18 | -2.35% | 0.98% | 7.8% |
| 60 | -0.34 | -0.17 | -2.20% | 0.88% | 7.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.16 | 0.17 | -0.17 | -0.27 | -0.26 | -0.13 | -0.53 | -0.20 | -0.15 | -0.10 | 0.13 | -0.09 | -0.05 | -0.39 | -0.19 | -0.49 | -0.11 | -0.50 | -0.17 | -0.14 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -1.72 | 0.86 | -0.61 | 0.86 | -0.61 | -0.73 | -0.79 |
| 2013 | 0.29 | 0.88 | -1.08 | 0.88 | -1.08 | 0.80 | 0.47 |
| 2014 | -1.58 | 1.35 | -0.34 | 1.35 | -0.34 | 0.02 | -0.19 |
| 2015 | 0.46 | 0.49 | -1.55 | 0.49 | -1.55 | 0.25 | -0.15 |
| 2016 | 0.95 | 1.50 | -0.73 | 1.50 | -0.73 | -0.05 | -0.36 |
| 2017 | -1.06 | -1.23 | -3.28 | -1.23 | -3.28 | -0.49 | -0.85 |
| 2018 | -0.98 | 1.40 | -0.96 | 1.40 | -0.96 | -0.59 | -0.97 |
| 2019 | 1.22 | -0.63 | -2.57 | -0.63 | -2.57 | -0.46 | -0.82 |
| 2020 | 1.03 | -1.68 | -3.76 | -1.68 | -3.76 | 0.07 | -0.36 |
| 2021 | -0.45 | 1.77 | -0.04 | 1.77 | -0.04 | 0.40 | 0.16 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.48

- Top 1% of name-days: 105% of the gross P&L (65% of the absolute contributions); top 10 names: -32%.
- Returns clipped at ±30%: gross Sharpe 0.51 (return a year 4.62% against 4.55%).
- Against the market: long side -3.15% a year (Sharpe -0.37), short side 7.70% (Sharpe 0.84; positive = its names lagged the market); long share -69%. Raw: long 4.00%, short 0.55%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -12% | -0.53% | -0.32 | 0.14 |
| mid | 83% | 3.76% | 0.55 | 0.31 |
| high | 29% | 1.31% | 0.17 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| I@2013-04-18 | I | -0.977% | -21.5% | 359 |
| JCP@2004-01-02 | JCP | -0.493% | -10.8% | 1092 |
| ARIA@2004-01-02 |  | 0.467% | 10.3% | 993 |
| TACX@2004-01-27 | HMNY | -0.464% | -10.2% | 64 |
| OCGN@2019-09-30 | OCGN | -0.450% | -9.9% | 200 |
| CLVS@2011-11-16 | CLVS | 0.449% | 9.9% | 1594 |
| TSLA@2010-06-29 | TSLA | 0.435% | 9.6% | 2102 |
| TERP@2014-07-18 |  | -0.399% | -8.8% | 1090 |
| MNK@2013-07-01 | MNK | -0.395% | -8.7% | 1071 |
| NPSP@2004-01-02 |  | 0.389% | 8.5% | 602 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.03684 | 199.7% | -7.3574% | -16.2% |  |
| 2020-01-08 | CLVS@2011-11-16 | CLVS | 0.13123 | 27.2% | 3.5713% | 7.9% |  |
| 2014-09-10 | NPSP@2004-01-02 | NPSP | 0.13264 | 25.1% | 3.3301% | 7.3% |  |
| 2014-07-22 | HLF@2004-12-16 | HLF | 0.12673 | 25.5% | 3.2256% | 7.1% |  |
| 2014-11-28 | PVA@2004-01-02 | PVA | -0.10724 | -29.4% | 3.1569% | 7.0% |  |
| 2016-05-31 | CLF@2004-01-02 | CLF | -0.07769 | 39.4% | -3.0622% | -6.7% |  |
| 2014-10-07 | SOLR@2008-07-24 | GTAT | 0.05945 | 51.2% | 3.0468% | 6.7% |  |
| 2012-09-06 | OCZ@2010-04-23 | OCZ | -0.14506 | -18.8% | 2.7334% | 6.0% |  |
| 2019-10-29 | PCG@2004-01-02 | PCG | 0.08200 | 32.4% | 2.6543% | 5.8% |  |
| 2016-04-21 | AVII@2004-01-02 | SRPT | -0.05726 | -44.1% | 2.5247% | 5.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.29 | -0.23 | -0.19 |

## Trials

Trials in this window, every evaluation counted: **46,524**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
