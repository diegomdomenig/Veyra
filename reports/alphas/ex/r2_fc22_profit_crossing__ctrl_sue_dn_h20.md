# r2_fc22_profit_crossing__ctrl_sue_dn_h20

Control on the __dn_h20 book: the latest EPS SUE (from the release) for the same names and sessions; other universe names 0; no position on sessions with fewer than 30 live events.

Family FU-C, catalogue idea FC22; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.99** |
| Sharpe, gross, unsmoothed | 0.99 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.87 / 0.87 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.92 / 0.92 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 124% / 39% / 72% |
| rank IC (1 session ahead), mean | 0.0001 |
| IC information ratio, annualised | 0.01 |
| IC t-stat (Newey-West, 10 lags) | 0.02 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | -0.0089 / -1.19 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.17 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.95 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.56 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.49 |
| Sharpe, net, traded one session later | 0.41 |
| Sharpe, net of the cost model ($100M) | -0.77 |
| annual return, net of 5 bps | 0.92% |
| daily turnover | 4.6% |
| cost-model cost a year | 2.88% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.02% / 1.58% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 25% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.99 | 0.97 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.99 | 0.97 |
| residual Sharpe after momentum and reversal | 0.87 | 1.01 |
| Sharpe, gross, returns clipped at ±30% | 0.92 | 0.91 |
| rank IC x 100 | 0.01 | 0.47 |
| IC t-stat | 0.02 | 1.69 |
| P&L t-stat, gross, unsmoothed | 3.17 | 2.89 |
| Sharpe, gross, best-net half-life | 0.95 | 0.92 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.56 | 0.58 |
| best-net half-life | 2 | 2 |
| style R² | 0.09 | 0.14 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.99 | **0.87** | 0.07 | 0.03 | 0.05 |
| unsmoothed (h0) | 0.99 | 0.87 | 0.07 | 0.03 | 0.05 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.10 | 0.13 | -0.04 | 0.04 | -0.06 | 0.20 | -0.01 | 0.10 | -0.01 | -0.15 | -0.14 | -0.18 | -0.13 | 0.11 | 0.09 | 0.66 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.49 | 0.99 | 0.74% | 0.70% | 5.5% |
| 2 | 0.56 | 0.95 | 0.92% | 0.57% | 4.6% |
| 5 | 0.49 | 0.86 | 0.84% | 0.55% | 4.3% |
| 10 | 0.48 | 0.83 | 0.92% | 0.55% | 4.4% |
| 20 | 0.07 | 0.38 | 0.15% | 0.50% | 3.9% |
| 40 | -0.18 | 0.08 | -0.38% | 0.34% | 2.7% |
| 60 | -0.22 | 0.05 | -0.45% | 0.31% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.01 | 0.10 | -0.27 | -0.14 | -0.10 | 0.03 | -0.14 | 0.06 | -0.02 | 0.02 | 0.08 | 0.23 | 0.49 | 0.46 | 0.39 | 0.30 | 0.48 | 0.20 | 0.10 | 0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.83 | 1.77 | 1.14 | 1.77 | 1.14 | 2.29 | 1.77 |
| 2013 | 1.06 | 0.87 | 0.00 | 0.87 | 0.00 | 0.93 | 0.19 |
| 2014 | -1.32 | -0.30 | -0.98 | -0.30 | -0.98 | -0.17 | -0.65 |
| 2015 | 0.46 | 1.27 | 0.61 | 1.27 | 0.61 | 1.86 | 1.31 |
| 2016 | 0.39 | 0.24 | -0.39 | 0.24 | -0.39 | -0.57 | -1.05 |
| 2017 | 1.08 | 2.57 | 2.08 | 2.57 | 2.08 | 2.34 | 1.92 |
| 2018 | 1.96 | 1.27 | 0.52 | 1.27 | 0.52 | 0.97 | 0.35 |
| 2019 | -0.69 | 3.75 | 3.21 | 3.75 | 3.21 | 3.76 | 3.34 |
| 2020 | -0.70 | 0.55 | 0.20 | 0.55 | 0.20 | 0.47 | 0.21 |
| 2021 | -4.15 | -1.66 | -1.86 | -1.66 | -1.86 | -1.41 | -1.56 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.99

- Top 1% of name-days: 124% of the gross P&L (39% of the absolute contributions); top 10 names: 72%.
- Returns clipped at ±30%: gross Sharpe 0.92 (return a year 1.37% against 1.50%).
- Against the market: long side -0.23% a year (Sharpe -0.19), short side 1.71% (Sharpe 0.85; positive = its names lagged the market); long share -16%. Raw: long -0.88%, short 2.38%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 30% | 0.45% | 0.45 | 0.08 |
| mid | 23% | 0.35% | 0.39 | 0.08 |
| high | 46% | 0.69% | 0.85 | 0.08 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| APYw@2018-04-27 |  | 0.168% | 11.2% | 98 |
| FANG@2012-10-12 | FANG | 0.156% | 10.4% | 487 |
| AMHC@2004-01-02 | TVTY | 0.130% | 8.7% | 622 |
| GCA@2005-09-23 | EVRI | 0.116% | 7.8% | 256 |
| RNT@2004-01-02 | PRG | 0.101% | 6.8% | 622 |
| HHCw@2010-11-05 | HHC | 0.086% | 5.7% | 622 |
| CMN@2004-01-02 | CMD | 0.084% | 5.6% | 605 |
| DNOWw@2014-05-20 | DNOW | 0.082% | 5.5% | 365 |
| VIA.B@2004-01-02 | VIAC | 0.077% | 5.1% | 622 |
| NLS@2004-01-02 | NLS | 0.074% | 4.9% | 228 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | ANK@2004-01-02 | ATNI | -0.01299 | 62.9% | -0.8178% | -5.5% |  |
| 2020-03-16 | GCA@2005-09-23 | EVRI | -0.01039 | -60.5% | 0.6293% | 4.2% |  |
| 2020-03-09 | MRC@2012-04-12 | MRC | -0.01053 | -51.4% | 0.5410% | 3.6% |  |
| 2020-03-18 | ANK@2004-01-02 | ATNI | -0.01221 | -38.6% | 0.4719% | 3.2% |  |
| 2020-03-09 | MRO@2004-01-02 | MRO | -0.00991 | -46.9% | 0.4641% | 3.1% |  |
| 2020-03-09 | FANG@2012-10-12 | FANG | -0.01034 | -44.6% | 0.4616% | 3.1% |  |
| 2020-03-09 | APYw@2018-04-27 | APY | -0.01040 | -44.2% | 0.4594% | 3.1% |  |
| 2020-03-17 | BPA@2004-01-02 | ANIP | -0.01292 | 34.9% | -0.4507% | -3.0% |  |
| 2020-03-12 | AMHC@2004-01-02 | TVTY | -0.01144 | -37.6% | 0.4299% | 2.9% |  |
| 2020-03-18 | GCA@2005-09-23 | EVRI | -0.01170 | -36.3% | 0.4248% | 2.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.00 | 0.25 | -0.32 |

## Trials

Trials in this window, every evaluation counted: **69,330**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
