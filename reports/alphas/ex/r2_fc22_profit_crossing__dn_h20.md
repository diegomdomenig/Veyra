# r2_fc22_profit_crossing__dn_h20

Down-crossings only: Up-event at the release (t_R) of a quarter with net_income_q > 0 after at least four consecutive losses (each as first reported and public by then), down-event at net_income_q < 0 after at least four profits; score +-min(|net_income_q| / assets[1] / 0.01, 1); held 20 sessions; up-events and other universe names 0; no position on sessions with fewer than 30 live events.

Family FU-C, catalogue idea FC22; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.16** |
| Sharpe, gross, unsmoothed | 1.16 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.07 / 1.07 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.09 / 1.09 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 128% / 38% / 59% |
| rank IC (1 session ahead), mean | 0.0004 |
| IC information ratio, annualised | 0.08 |
| IC t-stat (Newey-West, 10 lags) | 0.12 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 97% |
| event IC (scored names only), mean / t-stat | -0.0097 / -1.39 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.47 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 1.10 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.70 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.65 |
| Sharpe, net, traded one session later | 0.52 |
| Sharpe, net of the cost model ($100M) | -0.69 |
| annual return, net of 5 bps | 1.10% |
| daily turnover | 4.5% |
| cost-model cost a year | 2.87% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.01% / 1.72% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 25% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.16 | 1.05 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.16 | 1.05 |
| residual Sharpe after momentum and reversal | 1.07 | 1.15 |
| Sharpe, gross, returns clipped at ±30% | 1.09 | 1.01 |
| rank IC x 100 | 0.04 | 0.48 |
| IC t-stat | 0.12 | 1.74 |
| P&L t-stat, gross, unsmoothed | 3.47 | 2.96 |
| Sharpe, gross, best-net half-life | 1.10 | 0.99 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.70 | 0.65 |
| best-net half-life | 2 | 2 |
| style R² | 0.09 | 0.16 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.16 | **1.07** | 0.07 | 0.02 | 0.05 |
| unsmoothed (h0) | 1.16 | 1.07 | 0.07 | 0.02 | 0.05 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.10 | 0.12 | -0.02 | 0.01 | -0.04 | 0.21 | 0.03 | 0.11 | -0.01 | -0.17 | -0.14 | -0.19 | -0.13 | 0.13 | 0.09 | 0.84 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.65 | 1.16 | 0.95% | 0.69% | 5.5% |
| 2 | 0.70 | 1.10 | 1.10% | 0.57% | 4.5% |
| 5 | 0.60 | 0.99 | 0.99% | 0.55% | 4.3% |
| 10 | 0.57 | 0.93 | 1.07% | 0.55% | 4.4% |
| 20 | 0.14 | 0.45 | 0.30% | 0.50% | 3.9% |
| 40 | -0.14 | 0.11 | -0.31% | 0.34% | 2.7% |
| 60 | -0.19 | 0.08 | -0.38% | 0.31% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.04 | 0.09 | -0.22 | -0.10 | -0.08 | 0.03 | -0.15 | 0.08 | 0.04 | 0.06 | 0.06 | 0.21 | 0.44 | 0.40 | 0.34 | 0.23 | 0.40 | 0.07 | 0.02 | -0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.90 | 2.33 | 1.63 | 2.33 | 1.63 | 2.48 | 1.90 |
| 2013 | 0.93 | 0.91 | -0.02 | 0.91 | -0.02 | 0.84 | 0.08 |
| 2014 | -1.10 | 0.03 | -0.69 | 0.03 | -0.69 | 0.10 | -0.38 |
| 2015 | 0.52 | 1.30 | 0.62 | 1.30 | 0.62 | 1.94 | 1.38 |
| 2016 | 0.27 | -0.01 | -0.61 | -0.01 | -0.61 | -0.80 | -1.28 |
| 2017 | 1.39 | 2.44 | 1.94 | 2.44 | 1.94 | 2.16 | 1.72 |
| 2018 | 1.95 | 1.49 | 0.71 | 1.49 | 0.71 | 1.15 | 0.54 |
| 2019 | -0.61 | 4.05 | 3.52 | 4.05 | 3.52 | 3.97 | 3.55 |
| 2020 | -0.70 | 0.93 | 0.57 | 0.93 | 0.57 | 0.99 | 0.71 |
| 2021 | -4.04 | -1.29 | -1.50 | -1.29 | -1.50 | -1.32 | -1.48 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.16

- Top 1% of name-days: 128% of the gross P&L (38% of the absolute contributions); top 10 names: 59%.
- Returns clipped at ±30%: gross Sharpe 1.09 (return a year 1.59% against 1.70%).
- Against the market: long side -0.18% a year (Sharpe -0.15), short side 1.87% (Sharpe 0.94; positive = its names lagged the market); long share -11%. Raw: long -0.83%, short 2.53%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 42% | 0.72% | 0.76 | 0.08 |
| mid | 22% | 0.38% | 0.42 | 0.08 |
| high | 35% | 0.60% | 0.75 | 0.08 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| APYw@2018-04-27 |  | 0.153% | 9.0% | 98 |
| FANG@2012-10-12 | FANG | 0.144% | 8.5% | 487 |
| AMHC@2004-01-02 | TVTY | 0.120% | 7.0% | 622 |
| GCA@2005-09-23 | EVRI | 0.110% | 6.4% | 256 |
| RNT@2004-01-02 | PRG | 0.095% | 5.6% | 622 |
| HHCw@2010-11-05 | HHC | 0.079% | 4.6% | 622 |
| CMN@2004-01-02 | CMD | 0.077% | 4.5% | 605 |
| DNOWw@2014-05-20 | DNOW | 0.076% | 4.5% | 365 |
| VIA.B@2004-01-02 | VIAC | 0.073% | 4.3% | 622 |
| NLS@2004-01-02 | NLS | 0.072% | 4.2% | 228 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | ANK@2004-01-02 | ATNI | -0.01227 | 62.9% | -0.7721% | -4.5% |  |
| 2020-03-16 | GCA@2005-09-23 | EVRI | -0.00992 | -60.5% | 0.6007% | 3.5% |  |
| 2020-03-09 | MRC@2012-04-12 | MRC | -0.00962 | -51.4% | 0.4941% | 2.9% |  |
| 2020-03-18 | ANK@2004-01-02 | ATNI | -0.01155 | -38.6% | 0.4461% | 2.6% |  |
| 2020-03-17 | BPA@2004-01-02 | ANIP | -0.01220 | 34.9% | -0.4257% | -2.5% |  |
| 2020-03-09 | MRO@2004-01-02 | MRO | -0.00903 | -46.9% | 0.4231% | 2.5% |  |
| 2020-03-09 | FANG@2012-10-12 | FANG | -0.00942 | -44.6% | 0.4205% | 2.5% |  |
| 2020-03-09 | APYw@2018-04-27 | APY | -0.00924 | -44.2% | 0.4083% | 2.4% |  |
| 2020-03-18 | GCA@2005-09-23 | EVRI | -0.01109 | -36.3% | 0.4024% | 2.4% |  |
| 2020-03-12 | AMHC@2004-01-02 | TVTY | -0.01053 | -37.6% | 0.3959% | 2.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.02 | 0.30 | -0.26 |

## Trials

Trials in this window, every evaluation counted: **68,322**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
