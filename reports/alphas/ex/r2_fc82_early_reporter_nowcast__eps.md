# r2_fc82_early_reporter_nowcast__eps

N = mean clipped (+-3) eps_sue of the firm's 15 KNN peers (D10) whose latest released quarter ends within 45 days of its expected period end (at least 3), each dated at the peer's own release; while the firm waits for its own release of that quarter (at most 10 sessions after its expected release date); other names neutral; no position on sessions with fewer than 30 live names (FC82 b).

Family FU-C, catalogue idea FC82; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.14** |
| Sharpe, gross, unsmoothed | 0.01 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.10 / -0.06 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.10 / -0.07 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 76% / 41% / 157% |
| rank IC (1 session ahead), mean | 0.0001 |
| IC information ratio, annualised | 0.05 |
| IC t-stat (Newey-West, 10 lags) | 0.12 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0018 / -0.72 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.02 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | -0.05 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.43 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.44 |
| Sharpe, net, traded one session later | -0.45 |
| Sharpe, net of the cost model ($100M) | -0.88 |
| annual return, net of 5 bps | -0.84% |
| daily turnover | 3.8% |
| cost-model cost a year | 1.36% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.83% / -0.94% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 66% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.43.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.14 | 0.09 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.01 | 0.00 |
| residual Sharpe after momentum and reversal | 0.10 | -0.02 |
| Sharpe, gross, returns clipped at ±30% | 0.10 | 0.02 |
| rank IC x 100 | 0.01 | 0.04 |
| IC t-stat | 0.12 | 0.67 |
| P&L t-stat, gross, unsmoothed | 0.02 | 0.01 |
| Sharpe, gross, best-net half-life | -0.05 | 0.09 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.43 | -0.38 |
| best-net half-life | 40 | 2 |
| style R² | 0.06 | 0.09 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.14 | **0.10** | -0.02 | 0.09 | 0.00 |
| unsmoothed (h0) | 0.01 | -0.06 | -0.04 | 0.16 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.07 | 0.05 | -0.09 | 0.00 | 0.03 | -0.09 | 0.04 | -0.10 | -0.10 | 0.04 | 0.09 | 0.11 | 0.10 | 0.05 | -0.05 | 0.06 | -0.59 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.76 | 0.01 | -4.58% | 4.45% | 35.3% |
| 2 | -0.44 | 0.14 | -2.18% | 2.70% | 21.4% |
| 5 | -0.60 | 0.03 | -2.10% | 2.01% | 15.9% |
| 10 | -0.68 | -0.04 | -1.87% | 1.53% | 12.1% |
| 20 | -0.47 | -0.03 | -0.96% | 0.64% | 5.1% |
| 40 | -0.43 | -0.05 | -0.84% | 0.48% | 3.8% |
| 60 | -0.47 | -0.12 | -0.90% | 0.43% | 3.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.01 | 0.04 | 0.03 | -0.01 | 0.04 | -0.04 | 0.01 | 0.04 | 0.02 | 0.04 | 0.04 | -0.02 | 0.02 | -0.02 | 0.03 | 0.03 | 0.06 | 0.09 | 0.06 | 0.07 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.02 | -1.01 | -1.71 | -0.71 | -1.71 | 0.70 | 0.29 |
| 2013 | 0.35 | 2.61 | 2.02 | 2.03 | 1.15 | 2.15 | 1.69 |
| 2014 | -0.30 | 0.37 | -0.27 | -0.58 | -1.50 | -1.05 | -1.52 |
| 2015 | 0.12 | -1.32 | -1.96 | -1.61 | -2.37 | -1.12 | -1.53 |
| 2016 | -0.26 | 0.01 | -0.63 | 0.39 | -0.41 | 1.11 | 0.70 |
| 2017 | 0.37 | 0.55 | -0.10 | 0.59 | -0.22 | 1.49 | 1.09 |
| 2018 | -0.08 | 0.91 | 0.34 | 0.10 | -0.64 | 0.29 | -0.16 |
| 2019 | 0.18 | 0.45 | -0.14 | 0.03 | -0.65 | 0.14 | -0.28 |
| 2020 | 0.01 | -0.40 | -0.81 | 0.42 | -0.18 | -0.72 | -1.08 |
| 2021 | -0.35 | -0.73 | -1.26 | -0.66 | -1.35 | -1.87 | -2.12 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.14

- Top 1% of name-days: 76% of the gross P&L (41% of the absolute contributions); top 10 names: 157%.
- Returns clipped at ±30%: gross Sharpe 0.10 (return a year 0.49% against 0.70%).
- Against the market: long side 1.94% a year (Sharpe 0.43), short side -1.26% (Sharpe -0.30; positive = its names lagged the market); long share 287%. Raw: long 7.68%, short -6.98%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 83% | 0.58% | 0.14 | 0.22 |
| mid | -14% | -0.10% | -0.03 | 0.23 |
| high | 31% | 0.22% | 0.07 | 0.29 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CONN@2004-01-02 | CONN | 0.637% | 90.9% | 1000 |
| SCVL@2004-01-02 | SCVL | 0.463% | 66.1% | 233 |
| CIEN@2004-01-02 | CIEN | 0.345% | 49.2% | 1495 |
| AHC@2004-01-02 | HES | -0.301% | -42.8% | 1013 |
| OXM@2004-01-02 | OXM | -0.298% | -42.6% | 1345 |
| CVI@2007-10-23 | CVI | 0.247% | 35.3% | 1322 |
| VRA@2010-10-21 | VRA | 0.229% | 32.7% | 1129 |
| SPLK@2012-04-19 | SPLK | -0.225% | -32.1% | 1175 |
| CTXS@2004-01-02 | CTXS | 0.225% | 32.0% | 706 |
| AMBA@2012-10-10 | AMBA | -0.220% | -31.3% | 1088 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-04-17 | AHC@2004-01-02 | HES | -0.19332 | 14.8% | -2.8576% | -40.8% |  |
| 2020-04-17 | CVI@2007-10-23 | CVI | 0.19332 | 13.4% | 2.5824% | 36.9% |  |
| 2020-03-19 | HOME@2016-08-04 | HOME | 0.05333 | 37.8% | 2.0180% | 28.8% |  |
| 2020-03-24 | RH@2012-11-02 | RH | -0.06818 | 29.4% | -2.0032% | -28.6% |  |
| 2015-09-11 | ZUMZ@2005-05-06 | ZUMZ | 0.06096 | -32.5% | -1.9787% | -28.2% |  |
| 2013-10-10 | CTXS@2004-01-02 | CTXS | -0.15154 | -11.9% | 1.7982% | 25.7% |  |
| 2020-03-18 | HOME@2016-08-04 | HOME | 0.04744 | -34.8% | -1.6510% | -23.6% |  |
| 2020-03-24 | SCVL@2004-01-02 | SCVL | 0.06409 | 25.1% | 1.6102% | 23.0% |  |
| 2020-03-26 | SCVL@2004-01-02 | SCVL | 0.06433 | 24.9% | 1.6010% | 22.9% |  |
| 2013-07-18 | SVU@2004-01-02 | SVU | -0.09332 | 16.8% | -1.5714% | -22.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.01

- Top 1% of name-days: -360% of the gross P&L (28% of the absolute contributions); top 10 names: 644%.
- Returns clipped at ±30%: gross Sharpe -0.07 (return a year -0.41% against 0.04%).
- Against the market: long side 0.78% a year (Sharpe 0.15), short side -0.77% (Sharpe -0.15; positive = its names lagged the market); long share 28065%. Raw: long 4.84%, short -4.80%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 1828% | 0.72% | 0.14 | 0.20 |
| mid | -1539% | -0.61% | -0.14 | 0.20 |
| high | -189% | -0.07% | -0.02 | 0.26 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RH@2012-11-02 | RH | 0.776% | 1961.5% | 707 |
| HOME@2016-08-04 | HOME | -0.483% | -1221.4% | 215 |
| PVH@2004-01-02 | PVH | -0.322% | -814.3% | 1084 |
| CIEN@2004-01-02 | CIEN | 0.313% | 789.8% | 1101 |
| AHC@2004-01-02 | HES | -0.287% | -724.6% | 105 |
| CONN@2004-01-02 | CONN | 0.285% | 719.0% | 771 |
| ZUMZ@2005-05-06 | ZUMZ | -0.281% | -708.8% | 464 |
| SPLK@2012-04-19 | SPLK | -0.277% | -700.6% | 647 |
| PANW@2012-07-20 | PANW | 0.275% | 694.8% | 681 |
| REVG@2017-01-27 | REVG | 0.257% | 648.5% | 187 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-06-09 | RH@2012-11-02 | RH | -0.17781 | -21.2% | 3.7761% | 955.2% |  |
| 2015-09-11 | ZUMZ@2005-05-06 | ZUMZ | 0.08841 | -32.5% | -2.8696% | -725.9% |  |
| 2020-04-17 | AHC@2004-01-02 | HES | -0.19332 | 14.8% | -2.8576% | -722.9% |  |
| 2017-09-08 | ZUMZ@2005-05-06 | ZUMZ | -0.11784 | 23.5% | -2.7674% | -700.1% |  |
| 2020-04-17 | CVI@2007-10-23 | CVI | 0.19332 | 13.4% | 2.5824% | 653.2% |  |
| 2020-03-19 | HOME@2016-08-04 | HOME | 0.06689 | 37.8% | 2.5308% | 640.2% |  |
| 2020-03-18 | SIG@2004-11-16 | SIG | -0.07630 | -33.0% | 2.5201% | 637.5% |  |
| 2019-06-06 | CLDR@2017-04-28 | CLDR | -0.05925 | -40.8% | 2.4170% | 611.4% |  |
| 2020-03-16 | SCVL@2004-01-02 | SCVL | 0.08837 | -25.9% | -2.2901% | -579.3% |  |
| 2013-12-05 | METH@2004-01-09 | MEI | 0.05165 | 43.1% | 2.2242% | 562.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.17 | -0.16 | 0.04 |

## Trials

Trials in this window, every evaluation counted: **89,679**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
