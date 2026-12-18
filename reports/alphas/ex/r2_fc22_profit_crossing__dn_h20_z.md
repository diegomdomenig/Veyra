# r2_fc22_profit_crossing__dn_h20_z

Down-crossings only: Up-event at the release (t_R) of a quarter with net_income_q > 0 after at least four consecutive losses (each as first reported and public by then), down-event at net_income_q < 0 after at least four profits; score +-min(|net_income_q| / assets[1] / 0.01, 1); held 20 sessions; up-events and other universe names 0; no position on sessions with fewer than 30 live events; winsorised z-score instead of rank.

Family FU-C, catalogue idea FC22; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.08** |
| Sharpe, gross, unsmoothed | 1.08 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.01 / 1.01 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.01 / 1.01 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 122% / 40% / 69% |
| rank IC (1 session ahead), mean | 0.0008 |
| IC information ratio, annualised | 0.15 |
| IC t-stat (Newey-West, 10 lags) | 0.24 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 97% |
| event IC (scored names only), mean / t-stat | -0.0095 / -1.76 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.29 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.99 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.63 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.56 |
| Sharpe, net, traded one session later | 0.47 |
| Sharpe, net of the cost model ($100M) | -0.50 |
| annual return, net of 5 bps | 1.21% |
| daily turnover | 4.5% |
| cost-model cost a year | 2.79% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.07% / 1.81% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 25% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.72.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.08 | 0.94 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.08 | 0.94 |
| residual Sharpe after momentum and reversal | 1.01 | 1.06 |
| Sharpe, gross, returns clipped at ±30% | 1.01 | 0.91 |
| rank IC x 100 | 0.08 | 0.44 |
| IC t-stat | 0.24 | 1.63 |
| P&L t-stat, gross, unsmoothed | 3.29 | 2.79 |
| Sharpe, gross, best-net half-life | 0.99 | 0.88 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.63 | 0.55 |
| best-net half-life | 10 | 2 |
| style R² | 0.13 | 0.18 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.08 | **1.01** | 0.07 | 0.00 | 0.05 |
| unsmoothed (h0) | 1.08 | 1.01 | 0.07 | 0.00 | 0.05 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.10 | 0.10 | 0.04 | -0.04 | -0.00 | 0.27 | 0.11 | 0.13 | 0.03 | -0.17 | -0.17 | -0.23 | -0.13 | 0.14 | 0.13 | 0.82 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.56 | 1.08 | 0.81% | 0.70% | 5.6% |
| 2 | 0.63 | 1.04 | 0.98% | 0.58% | 4.6% |
| 5 | 0.60 | 0.98 | 1.01% | 0.55% | 4.4% |
| 10 | 0.63 | 0.99 | 1.21% | 0.56% | 4.5% |
| 20 | 0.24 | 0.54 | 0.53% | 0.50% | 4.0% |
| 40 | -0.01 | 0.24 | -0.03% | 0.34% | 2.7% |
| 60 | -0.08 | 0.18 | -0.17% | 0.31% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.08 | 0.07 | -0.23 | -0.13 | -0.10 | 0.04 | -0.16 | 0.01 | -0.02 | -0.02 | -0.04 | 0.08 | 0.36 | 0.30 | 0.21 | 0.06 | 0.22 | -0.16 | -0.15 | -0.27 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.69 | 1.82 | 1.12 | 1.82 | 1.12 | 2.36 | 1.88 |
| 2013 | 0.89 | 0.65 | -0.22 | 0.65 | -0.22 | 1.35 | 0.77 |
| 2014 | -0.91 | 0.10 | -0.62 | 0.10 | -0.62 | -0.69 | -1.05 |
| 2015 | 0.56 | 1.01 | 0.38 | 1.01 | 0.38 | 1.36 | 0.94 |
| 2016 | 0.58 | 0.38 | -0.23 | 0.38 | -0.23 | 0.21 | -0.26 |
| 2017 | 1.20 | 2.43 | 1.97 | 2.43 | 1.97 | 2.17 | 1.80 |
| 2018 | 1.75 | 1.52 | 0.77 | 1.52 | 0.77 | 0.69 | 0.30 |
| 2019 | -0.49 | 3.81 | 3.33 | 3.81 | 3.33 | 2.68 | 2.34 |
| 2020 | -0.77 | 0.48 | 0.08 | 0.48 | 0.08 | 0.81 | 0.55 |
| 2021 | -3.90 | -0.80 | -1.01 | -0.80 | -1.01 | -1.37 | -1.53 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.08

- Top 1% of name-days: 122% of the gross P&L (40% of the absolute contributions); top 10 names: 69%.
- Returns clipped at ±30%: gross Sharpe 1.01 (return a year 1.47% against 1.57%).
- Against the market: long side -0.19% a year (Sharpe -0.16), short side 1.75% (Sharpe 0.85; positive = its names lagged the market); long share -12%. Raw: long -0.84%, short 2.41%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 50% | 0.79% | 0.78 | 0.08 |
| mid | 6% | 0.10% | 0.10 | 0.08 |
| high | 43% | 0.68% | 0.79 | 0.08 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FANG@2012-10-12 | FANG | 0.180% | 11.4% | 487 |
| AMHC@2004-01-02 | TVTY | 0.147% | 9.3% | 622 |
| RNT@2004-01-02 | PRG | 0.117% | 7.4% | 622 |
| GCA@2005-09-23 | EVRI | 0.114% | 7.2% | 256 |
| DNOWw@2014-05-20 | DNOW | 0.095% | 6.0% | 365 |
| VIA.B@2004-01-02 | VIAC | 0.091% | 5.8% | 622 |
| NLS@2004-01-02 | NLS | 0.089% | 5.6% | 228 |
| ATRO@2004-01-02 | ATRO | 0.085% | 5.4% | 445 |
| XEC@2004-01-02 | XEC | 0.082% | 5.2% | 605 |
| CCw@2015-06-19 | CC | 0.081% | 5.2% | 304 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | ANK@2004-01-02 | ATNI | -0.01528 | 62.9% | -0.9619% | -6.1% |  |
| 2020-03-16 | GCA@2005-09-23 | EVRI | -0.01030 | -60.5% | 0.6238% | 4.0% |  |
| 2020-03-09 | MRC@2012-04-12 | MRC | -0.01162 | -51.4% | 0.5972% | 3.8% |  |
| 2020-03-18 | ANK@2004-01-02 | ATNI | -0.01460 | -38.6% | 0.5640% | 3.6% |  |
| 2020-03-17 | BPA@2004-01-02 | ANIP | -0.01527 | 34.9% | -0.5327% | -3.4% |  |
| 2020-03-09 | FANG@2012-10-12 | FANG | -0.01158 | -44.6% | 0.5169% | 3.3% |  |
| 2020-03-12 | AMHC@2004-01-02 | TVTY | -0.01286 | -37.6% | 0.4837% | 3.1% |  |
| 2020-03-18 | GCA@2005-09-23 | EVRI | -0.01310 | -36.3% | 0.4756% | 3.0% |  |
| 2014-11-28 | SGY@2004-01-02 | SGY | -0.01829 | -24.1% | 0.4417% | 2.8% |  |
| 2020-03-09 | XEC@2004-01-02 | XEC | -0.01142 | -38.2% | 0.4366% | 2.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.04 | 0.34 | -0.20 |

## Trials

Trials in this window, every evaluation counted: **69,274**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
