# r2_fc22_profit_crossing__r13_h40

Crossings after a short run (1-3 quarters of the other sign, not 4 or more), both legs, score +-min(|net_income_q| / assets[1] / 0.01, 1), held 40 sessions; other universe names 0; no position on sessions with fewer than 30 live events.

Family FU-C, catalogue idea FC22; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.05** |
| Sharpe, gross, unsmoothed | -0.39 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.09 / -0.31 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | -0.02 / -0.46 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -335% / 23% / -158% |
| rank IC (1 session ahead), mean | -0.0014 |
| IC information ratio, annualised | -0.27 |
| IC t-stat (Newey-West, 10 lags) | -0.87 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 93% |
| event IC (scored names only), mean / t-stat | 0.0025 / 1.14 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.24 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.05 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.33 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.33 |
| Sharpe, net, traded one session later | -0.32 |
| Sharpe, net of the cost model ($100M) | -0.86 |
| annual return, net of 5 bps | -0.61% |
| daily turnover | 3.7% |
| cost-model cost a year | 1.45% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.02% / 0.11% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 89% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.05 | 0.21 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.39 | -0.30 |
| residual Sharpe after momentum and reversal | 0.09 | 0.29 |
| Sharpe, gross, returns clipped at ±30% | -0.02 | 0.20 |
| rank IC x 100 | -0.14 | 0.04 |
| IC t-stat | -0.87 | 0.29 |
| P&L t-stat, gross, unsmoothed | -1.24 | -0.98 |
| Sharpe, gross, best-net half-life | 0.05 | 0.21 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.33 | -0.10 |
| best-net half-life | 60 | 60 |
| style R² | 0.10 | 0.26 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.05 | **0.09** | -0.02 | -0.01 | 0.00 |
| unsmoothed (h0) | -0.39 | -0.31 | -0.02 | -0.04 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.08 | -0.21 | 0.01 | -0.00 | -0.12 | -0.07 | 0.00 | -0.14 | 0.10 | 0.09 | 0.10 | 0.23 | 0.15 | -0.12 | 0.10 | -0.47 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.33 | -0.39 | -2.84% | 1.80% | 14.2% |
| 2 | -1.19 | -0.49 | -2.42% | 1.21% | 9.6% |
| 5 | -1.03 | -0.44 | -1.99% | 0.89% | 7.1% |
| 10 | -0.93 | -0.45 | -1.77% | 0.66% | 5.2% |
| 20 | -0.71 | -0.27 | -1.33% | 0.57% | 4.5% |
| 40 | -0.48 | -0.07 | -0.88% | 0.50% | 3.9% |
| 60 | -0.33 | 0.05 | -0.61% | 0.46% | 3.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.14 | -0.15 | -0.12 | -0.11 | -0.09 | -0.19 | -0.20 | -0.15 | -0.11 | -0.12 | -0.11 | -0.11 | -0.11 | -0.12 | -0.17 | -0.21 | -0.30 | -0.30 | -0.26 | -0.30 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.66 | 1.34 | 1.06 | -0.10 | -0.90 | 1.34 | 1.06 |
| 2013 | 0.03 | 0.60 | 0.10 | 0.72 | -0.43 | 0.60 | 0.10 |
| 2014 | 0.14 | -0.92 | -1.35 | -0.11 | -1.48 | -0.92 | -1.35 |
| 2015 | -0.22 | -0.35 | -0.77 | -0.53 | -1.45 | -0.35 | -0.77 |
| 2016 | 0.01 | -0.26 | -0.65 | -1.53 | -2.57 | -0.26 | -0.65 |
| 2017 | -0.28 | 0.57 | 0.14 | -0.18 | -1.18 | 0.57 | 0.14 |
| 2018 | 0.37 | -0.34 | -0.82 | 0.54 | -0.43 | -0.34 | -0.82 |
| 2019 | 0.55 | -1.14 | -1.57 | -0.83 | -1.98 | -1.14 | -1.57 |
| 2020 | -0.49 | -1.70 | -2.06 | -1.91 | -2.63 | -1.70 | -2.06 |
| 2021 | -0.86 | 2.27 | 1.93 | 0.56 | -0.23 | 2.27 | 1.93 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.05

- Top 1% of name-days: -335% of the gross P&L (23% of the absolute contributions); top 10 names: -158%.
- Returns clipped at ±30%: gross Sharpe -0.02 (return a year -0.03% against 0.10%).
- Against the market: long side -0.02% a year (Sharpe -0.01), short side 0.11% (Sharpe 0.07; positive = its names lagged the market); long share -18%. Raw: long 7.85%, short -7.75%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -231% | -0.23% | -0.19 | 0.37 |
| mid | 650% | 0.64% | 0.49 | 0.33 |
| high | -319% | -0.31% | -0.36 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GPAC@2015-10-29 | PRPL | -0.127% | -129.1% | 442 |
| AVII@2004-01-02 | SRPT | 0.108% | 109.8% | 2328 |
| FLGT@2016-09-29 | FLGT | -0.066% | -67.0% | 442 |
| ROKU@2017-09-28 | ROKU | -0.065% | -66.4% | 819 |
| SGMS@2004-01-02 | SGMS | -0.061% | -62.4% | 2517 |
| MNK@2013-07-01 | MNK | -0.060% | -61.2% | 1302 |
| RUBI@2014-04-02 | MGNI | -0.060% | -61.0% | 944 |
| ZU@2013-11-15 |  | 0.060% | 60.7% | 251 |
| DVAX@2004-02-19 | DVAX | 0.059% | 60.0% | 1029 |
| GME@2004-01-02 | GME | 0.058% | 59.0% | 2285 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00963 | 199.7% | 1.9233% | 196.3% |  |
| 2015-04-29 | IG@2004-01-02 | IG | 0.01208 | -34.6% | -0.4179% | -42.7% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00325 | 120.1% | -0.3902% | -39.8% |  |
| 2021-08-09 | LCA@2019-06-06 | GNOG | 0.00752 | 50.8% | 0.3818% | 39.0% |  |
| 2016-05-31 | CLF@2004-01-02 | CLF | 0.00958 | 39.4% | 0.3777% | 38.6% |  |
| 2021-12-08 | VIH@2020-11-19 | BKKT | -0.01151 | 29.8% | -0.3425% | -35.0% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.00494 | 68.6% | -0.3393% | -34.6% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00215 | 146.0% | 0.3145% | 32.1% |  |
| 2021-11-02 | CD@2004-01-02 | CAR | 0.00248 | 108.3% | 0.2689% | 27.4% |  |
| 2017-01-09 | ARIA@2004-01-02 | ARIA | -0.00359 | 72.9% | -0.2615% | -26.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.39

- Top 1% of name-days: 77% of the gross P&L (33% of the absolute contributions); top 10 names: 46%.
- Returns clipped at ±30%: gross Sharpe -0.46 (return a year -0.92% against -0.82%).
- Against the market: long side -0.58% a year (Sharpe -0.27), short side -0.22% (Sharpe -0.10; positive = its names lagged the market); long share 72%. Raw: long 6.35%, short -7.17%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 37% | -0.30% | -0.20 | 0.33 |
| mid | -31% | 0.25% | 0.16 | 0.29 |
| high | 94% | -0.77% | -0.68 | 0.27 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | 0.130% | -15.8% | 2082 |
| MODI@2004-01-02 | MOD | -0.097% | 11.8% | 1839 |
| GME@2004-01-02 | GME | 0.092% | -11.3% | 2018 |
| GPAC@2015-10-29 | PRPL | -0.079% | 9.6% | 411 |
| MGG@2004-01-02 | MGM | -0.078% | 9.5% | 2250 |
| KRA@2009-12-17 | KRA | -0.072% | 8.8% | 2250 |
| LCI@2004-01-02 | LCI | -0.069% | 8.5% | 1484 |
| UNFI@2004-01-02 | UNFI | -0.069% | 8.4% | 2250 |
| UIS@2004-01-02 | UIS | -0.068% | 8.2% | 2250 |
| PAH@2014-01-23 | ESI | -0.067% | 8.2% | 1568 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00847 | 199.7% | 1.6916% | -20.6% |  |
| 2021-01-27 | BBBY@2004-01-02 | BBBY | -0.01489 | 43.4% | -0.6470% | 7.9% |  |
| 2012-07-30 | SGR@2004-01-02 | SHAW | -0.01000 | 55.5% | -0.5547% | 6.8% |  |
| 2015-10-26 | PNY@2004-01-02 | PNY | -0.01475 | 36.9% | -0.5452% | 6.7% |  |
| 2021-01-28 | BBBY@2004-01-02 | BBBY | -0.01456 | -36.4% | 0.5298% | -6.5% |  |
| 2016-04-18 | CVT@2013-08-09 | CVT | -0.00697 | 65.4% | -0.4558% | 5.6% |  |
| 2017-07-10 | ANF@2004-01-02 | ANF | -0.02144 | -21.1% | 0.4532% | -5.5% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00312 | 134.8% | 0.4210% | -5.1% |  |
| 2017-04-20 | OCN@2004-01-02 | OCN | -0.00745 | -53.9% | 0.4012% | -4.9% |  |
| 2015-12-10 | BLT@2004-01-02 | BLT | 0.00469 | 84.2% | 0.3947% | -4.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.17 | 0.05 | -0.29 |

## Trials

Trials in this window, every evaluation counted: **69,694**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
