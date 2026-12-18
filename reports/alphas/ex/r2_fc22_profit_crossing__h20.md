# r2_fc22_profit_crossing__h20

Up-event at the release (t_R) of a quarter with net_income_q > 0 after at least four consecutive losses (each as first reported and public by then), down-event at net_income_q < 0 after at least four profits; score +-min(|net_income_q| / assets[1] / 0.01, 1); held 20 sessions; other universe names 0; no position on sessions with fewer than 30 live events.

Family FU-C, catalogue idea FC22; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.79** |
| Sharpe, gross, unsmoothed | 0.79 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.64 / 0.64 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.77 / 0.77 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 80% / 43% / 63% |
| rank IC (1 session ahead), mean | 0.0027 |
| IC information ratio, annualised | 0.43 |
| IC t-stat (Newey-West, 10 lags) | 0.80 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 97% |
| event IC (scored names only), mean / t-stat | 0.0035 / 0.61 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.39 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.76 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.38 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.26 |
| Sharpe, net, traded one session later | 0.34 |
| Sharpe, net of the cost model ($100M) | -0.78 |
| annual return, net of 5 bps | 0.93% |
| daily turnover | 5.9% |
| cost-model cost a year | 3.69% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.71% / 1.14% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 35% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.82.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.79 | 0.83 |
| best-gross half-life | 0 | 5 |
| Sharpe, gross, unsmoothed | 0.79 | 0.79 |
| residual Sharpe after momentum and reversal | 0.64 | 0.83 |
| Sharpe, gross, returns clipped at ±30% | 0.77 | 0.82 |
| rank IC x 100 | 0.27 | 0.31 |
| IC t-stat | 0.80 | 1.24 |
| P&L t-stat, gross, unsmoothed | 2.39 | 2.41 |
| Sharpe, gross, best-net half-life | 0.76 | 0.83 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.38 | 0.49 |
| best-net half-life | 10 | 5 |
| style R² | 0.15 | 0.12 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.79 | **0.64** | 0.13 | 0.04 | 0.10 |
| unsmoothed (h0) | 0.79 | 0.64 | 0.13 | 0.04 | 0.10 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.08 | 0.14 | -0.03 | 0.01 | 0.01 | 0.32 | 0.03 | 0.11 | 0.05 | -0.17 | -0.19 | -0.23 | -0.16 | 0.17 | 0.15 | 0.48 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.26 | 0.79 | 0.51% | 0.96% | 7.7% |
| 2 | 0.25 | 0.68 | 0.52% | 0.79% | 6.3% |
| 5 | 0.38 | 0.77 | 0.82% | 0.74% | 5.9% |
| 10 | 0.38 | 0.76 | 0.93% | 0.75% | 5.9% |
| 20 | -0.07 | 0.26 | -0.19% | 0.69% | 5.5% |
| 40 | -0.26 | -0.00 | -0.63% | 0.37% | 3.0% |
| 60 | -0.24 | 0.02 | -0.56% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.27 | 0.18 | 0.05 | 0.05 | 0.05 | 0.16 | 0.14 | 0.21 | 0.05 | -0.17 | -0.26 | -0.03 | 0.17 | 0.31 | 0.35 | 0.32 | 0.23 | 0.19 | 0.03 | -0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.68 | 1.93 | 1.32 | 1.93 | 1.32 | 1.86 | 1.43 |
| 2013 | 1.01 | 0.13 | -0.64 | 0.13 | -0.64 | 0.59 | 0.03 |
| 2014 | -0.52 | 1.29 | 0.65 | 1.29 | 0.65 | -0.13 | -0.52 |
| 2015 | 0.31 | 1.42 | 0.74 | 1.42 | 0.74 | 1.64 | 1.19 |
| 2016 | 0.89 | 0.67 | 0.15 | 0.67 | 0.15 | 0.62 | 0.23 |
| 2017 | 1.48 | 1.05 | 0.54 | 1.05 | 0.54 | 0.38 | -0.03 |
| 2018 | 1.45 | 0.48 | -0.18 | 0.48 | -0.18 | 0.88 | 0.49 |
| 2019 | -0.78 | 3.09 | 2.45 | 3.09 | 2.45 | 0.34 | -0.00 |
| 2020 | -0.95 | -0.26 | -0.65 | -0.26 | -0.65 | 0.78 | 0.49 |
| 2021 | 1.00 | -0.10 | -0.56 | -0.10 | -0.56 | 0.91 | 0.55 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.79

- Top 1% of name-days: 80% of the gross P&L (43% of the absolute contributions); top 10 names: 63%.
- Returns clipped at ±30%: gross Sharpe 0.77 (return a year 1.52% against 1.56%).
- Against the market: long side 0.11% a year (Sharpe 0.06), short side 1.46% (Sharpe 0.68; positive = its names lagged the market); long share 7%. Raw: long 2.06%, short -0.50%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 30% | 0.46% | 0.34 | 0.12 |
| mid | 25% | 0.39% | 0.33 | 0.12 |
| high | 45% | 0.70% | 0.70 | 0.12 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FANG@2012-10-12 | FANG | 0.145% | 9.3% | 734 |
| AMHC@2004-01-02 | TVTY | 0.137% | 8.8% | 886 |
| MRO@2004-01-02 | MRO | 0.102% | 6.5% | 864 |
| APYw@2018-04-27 |  | 0.101% | 6.5% | 128 |
| NKTR@2004-01-02 | NKTR | 0.095% | 6.1% | 886 |
| RNT@2004-01-02 | PRG | 0.092% | 5.9% | 886 |
| LTHM@2018-10-11 | LTHM | 0.082% | 5.3% | 214 |
| ATRO@2004-01-02 | ATRO | 0.082% | 5.2% | 670 |
| ANGI@2011-11-17 | ANGI | 0.076% | 4.9% | 701 |
| DNOWw@2014-05-20 | DNOW | 0.075% | 4.8% | 484 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | ANK@2004-01-02 | ATNI | -0.01224 | 62.9% | -0.7703% | -4.9% |  |
| 2020-03-24 | AGS@2018-01-26 | AGS | 0.01818 | 39.1% | 0.7113% | 4.6% |  |
| 2020-03-25 | CMN@2004-01-02 | CMD | -0.01970 | 35.5% | -0.6989% | -4.5% |  |
| 2020-03-24 | APYw@2018-04-27 | APY | -0.01758 | 38.7% | -0.6812% | -4.4% |  |
| 2020-03-20 | GCA@2005-09-23 | EVRI | -0.01390 | 45.3% | -0.6295% | -4.0% |  |
| 2020-03-24 | CDLX@2018-02-09 | CDLX | 0.01794 | 34.0% | 0.6096% | 3.9% |  |
| 2020-03-16 | GCA@2005-09-23 | EVRI | -0.00958 | -60.5% | 0.5798% | 3.7% |  |
| 2016-11-30 | CRC@2014-12-01 | CRC | 0.01285 | 44.4% | 0.5704% | 3.7% |  |
| 2020-03-24 | GPS@2004-01-02 | GPS | -0.01763 | 29.5% | -0.5193% | -3.3% |  |
| 2020-03-18 | AGS@2018-01-26 | AGS | 0.01227 | -41.3% | -0.5071% | -3.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.17 | 0.51 | 0.15 |

## Trials

Trials in this window, every evaluation counted: **67,783**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
