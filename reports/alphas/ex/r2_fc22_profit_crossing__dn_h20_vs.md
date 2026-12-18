# r2_fc22_profit_crossing__dn_h20_vs

Down-crossings only: Up-event at the release (t_R) of a quarter with net_income_q > 0 after at least four consecutive losses (each as first reported and public by then), down-event at net_income_q < 0 after at least four profits; score +-min(|net_income_q| / assets[1] / 0.01, 1); held 20 sessions; up-events and other universe names 0; no position on sessions with fewer than 30 live events; sized by inverse volatility.

Family FU-C, catalogue idea FC22; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.21** |
| Sharpe, gross, unsmoothed | 1.21 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.18 / 1.18 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.16 / 1.16 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 116% / 37% / 54% |
| rank IC (1 session ahead), mean | 0.0004 |
| IC information ratio, annualised | 0.08 |
| IC t-stat (Newey-West, 10 lags) | 0.12 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 97% |
| event IC (scored names only), mean / t-stat | -0.0097 / -1.39 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.69 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 1.11 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.63 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.60 |
| Sharpe, net, traded one session later | 0.39 |
| Sharpe, net of the cost model ($100M) | -0.65 |
| annual return, net of 5 bps | 0.86% |
| daily turnover | 4.6% |
| cost-model cost a year | 2.41% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.09% / 1.41% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 25% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.80.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.21 | 1.05 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.21 | 1.05 |
| residual Sharpe after momentum and reversal | 1.18 | 1.22 |
| Sharpe, gross, returns clipped at ±30% | 1.16 | 1.06 |
| rank IC x 100 | 0.04 | 0.48 |
| IC t-stat | 0.12 | 1.74 |
| P&L t-stat, gross, unsmoothed | 3.69 | 3.18 |
| Sharpe, gross, best-net half-life | 1.11 | 1.05 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.63 | 0.61 |
| best-net half-life | 2 | 0 |
| style R² | 0.11 | 0.18 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.21 | **1.18** | 0.06 | -0.01 | 0.04 |
| unsmoothed (h0) | 1.21 | 1.18 | 0.06 | -0.01 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.12 | -0.12 | 0.09 | 0.02 | -0.02 | -0.03 | 0.21 | 0.12 | 0.11 | 0.02 | -0.17 | -0.15 | -0.21 | -0.13 | 0.14 | 0.11 | 0.88 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.60 | 1.21 | 0.76% | 0.71% | 5.7% |
| 2 | 0.63 | 1.11 | 0.86% | 0.58% | 4.6% |
| 5 | 0.58 | 1.03 | 0.84% | 0.56% | 4.4% |
| 10 | 0.50 | 0.93 | 0.82% | 0.57% | 4.6% |
| 20 | 0.01 | 0.38 | 0.02% | 0.53% | 4.2% |
| 40 | -0.29 | 0.03 | -0.53% | 0.38% | 3.0% |
| 60 | -0.29 | 0.06 | -0.48% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.04 | 0.09 | -0.22 | -0.10 | -0.08 | 0.03 | -0.15 | 0.08 | 0.04 | 0.06 | 0.06 | 0.21 | 0.44 | 0.40 | 0.34 | 0.23 | 0.40 | 0.07 | 0.02 | -0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.90 | 2.28 | 1.45 | 2.28 | 1.45 | 2.51 | 1.79 |
| 2013 | 0.93 | 1.24 | 0.02 | 1.24 | 0.02 | 0.92 | -0.01 |
| 2014 | -1.10 | -0.07 | -0.88 | -0.07 | -0.88 | -0.14 | -0.70 |
| 2015 | 0.52 | 1.10 | 0.21 | 1.10 | 0.21 | 1.71 | 0.97 |
| 2016 | 0.27 | 0.47 | -0.27 | 0.47 | -0.27 | -0.60 | -1.16 |
| 2017 | 1.39 | 2.49 | 1.82 | 2.49 | 1.82 | 2.27 | 1.69 |
| 2018 | 1.95 | 2.32 | 1.40 | 2.32 | 1.40 | 2.23 | 1.46 |
| 2019 | -0.61 | 4.19 | 3.53 | 4.19 | 3.53 | 4.11 | 3.58 |
| 2020 | -0.70 | 0.86 | 0.45 | 0.86 | 0.45 | 0.93 | 0.63 |
| 2021 | -4.04 | -0.88 | -1.12 | -0.88 | -1.12 | -1.11 | -1.30 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.21

- Top 1% of name-days: 116% of the gross P&L (37% of the absolute contributions); top 10 names: 54%.
- Returns clipped at ±30%: gross Sharpe 1.16 (return a year 1.47% against 1.53%).
- Against the market: long side -0.06% a year (Sharpe -0.08), short side 1.56% (Sharpe 1.02; positive = its names lagged the market); long share -4%. Raw: long -0.71%, short 2.24%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 46% | 0.70% | 0.84 | 0.08 |
| mid | 21% | 0.32% | 0.41 | 0.08 |
| high | 33% | 0.51% | 0.70 | 0.09 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FANG@2012-10-12 | FANG | 0.104% | 6.8% | 487 |
| APYw@2018-04-27 |  | 0.094% | 6.1% | 98 |
| HHCw@2010-11-05 | HHC | 0.089% | 5.8% | 622 |
| DNOWw@2014-05-20 | DNOW | 0.085% | 5.5% | 365 |
| RNT@2004-01-02 | PRG | 0.083% | 5.4% | 622 |
| GCA@2005-09-23 | EVRI | 0.080% | 5.2% | 256 |
| ELAN@2018-09-20 | ELAN | 0.077% | 5.0% | 120 |
| WWW@2004-01-02 | WWW | 0.074% | 4.8% | 622 |
| CMN@2004-01-02 | CMD | 0.073% | 4.8% | 605 |
| ATRO@2004-01-02 | ATRO | 0.067% | 4.4% | 445 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | ANK@2004-01-02 | ATNI | -0.01698 | 62.9% | -1.0688% | -7.0% |  |
| 2020-03-18 | ANK@2004-01-02 | ATNI | -0.01811 | -38.6% | 0.6997% | 4.6% |  |
| 2020-03-16 | GCA@2005-09-23 | EVRI | -0.00832 | -60.5% | 0.5036% | 3.3% |  |
| 2020-03-17 | SJW@2004-01-02 | SJW | -0.01907 | 26.3% | -0.5019% | -3.3% |  |
| 2020-03-09 | MRC@2012-04-12 | MRC | -0.00897 | -51.4% | 0.4612% | 3.0% |  |
| 2020-03-17 | BPA@2004-01-02 | ANIP | -0.01202 | 34.9% | -0.4194% | -2.7% |  |
| 2020-03-09 | MRO@2004-01-02 | MRO | -0.00870 | -46.9% | 0.4074% | 2.7% |  |
| 2020-03-09 | FANG@2012-10-12 | FANG | -0.00866 | -44.6% | 0.3865% | 2.5% |  |
| 2020-03-09 | APYw@2018-04-27 | APY | -0.00729 | -44.2% | 0.3220% | 2.1% |  |
| 2020-03-16 | SJW@2004-01-02 | SJW | -0.01739 | -18.1% | 0.3145% | 2.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.02 | 0.30 | -0.26 |

## Trials

Trials in this window, every evaluation counted: **69,288**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
