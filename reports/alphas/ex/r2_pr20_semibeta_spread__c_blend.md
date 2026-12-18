# r2_pr20_semibeta_spread__c_blend

Rank of βN ⟂ β plus rank of −βM⁻ ⟂ β, centred returns.

Family PX-R, catalogue idea PR20; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.53** |
| Sharpe, gross, unsmoothed | 0.53 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.19 / 0.19 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.54 / 0.54 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 66% / 11% / 9% |
| rank IC (1 session ahead), mean | 0.0009 |
| IC information ratio, annualised | 0.25 |
| IC t-stat (Newey-West, 10 lags) | 0.71 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0009 / 0.71 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.41 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.47 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.18 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.06 |
| Sharpe, net, traded one session later | 0.14 |
| Sharpe, net of the cost model ($100M) | -0.08 |
| annual return, net of 5 bps | 0.42% |
| daily turnover | 3.4% |
| cost-model cost a year | 1.05% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.73% / 0.37% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.86.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.53 | 0.30 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.53 | 0.30 |
| residual Sharpe after momentum and reversal | 0.19 | 0.00 |
| Sharpe, gross, returns clipped at ±30% | 0.54 | 0.34 |
| rank IC x 100 | 0.09 | 0.20 |
| IC t-stat | 0.71 | 1.55 |
| P&L t-stat, gross, unsmoothed | 1.41 | 0.81 |
| Sharpe, gross, best-net half-life | 0.47 | 0.21 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.18 | -0.08 |
| best-net half-life | 5 | 5 |
| style R² | 0.45 | 0.44 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.53 | **0.19** | -0.12 | 0.43 | 0.38 |
| unsmoothed (h0) | 0.53 | 0.19 | -0.12 | 0.43 | 0.38 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.29 | 0.28 | 0.03 | 0.00 | -0.03 | 0.25 | -0.26 | -0.41 | 0.21 | -0.22 | 0.03 | 0.14 | 0.16 | 0.13 | 0.12 | 0.45 | -0.69 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.06 | 0.53 | 0.18% | 1.04% | 8.3% |
| 2 | 0.17 | 0.49 | 0.42% | 0.56% | 4.5% |
| 5 | 0.18 | 0.47 | 0.42% | 0.43% | 3.4% |
| 10 | 0.16 | 0.45 | 0.35% | 0.37% | 2.9% |
| 20 | 0.12 | 0.41 | 0.25% | 0.33% | 2.6% |
| 40 | 0.05 | 0.34 | 0.10% | 0.30% | 2.4% |
| 60 | -0.02 | 0.26 | -0.05% | 0.29% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.09 | 0.08 | 0.08 | 0.05 | 0.05 | 0.06 | 0.06 | 0.06 | 0.07 | 0.06 | 0.08 | 0.05 | 0.04 | 0.04 | 0.04 | 0.03 | 0.03 | 0.01 | 0.02 | 0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.12 | 0.73 | -0.11 | 0.73 | -0.11 | 0.50 | 0.06 |
| 2013 | 0.20 | 0.35 | -0.79 | 0.35 | -0.79 | 0.08 | -0.52 |
| 2014 | -0.25 | 0.06 | -0.65 | 0.06 | -0.65 | 0.05 | -0.32 |
| 2015 | -0.62 | -0.47 | -1.12 | -0.47 | -1.12 | -0.60 | -0.92 |
| 2016 | 0.30 | 0.02 | -0.42 | 0.02 | -0.42 | -0.02 | -0.28 |
| 2017 | 0.56 | 0.89 | -0.05 | 0.89 | -0.05 | 1.74 | 1.26 |
| 2018 | -0.71 | -0.77 | -1.47 | -0.77 | -1.47 | -1.07 | -1.43 |
| 2019 | 0.65 | 2.66 | 1.78 | 2.66 | 1.78 | 2.99 | 2.51 |
| 2020 | 0.28 | 1.44 | 1.24 | 1.44 | 1.24 | 1.25 | 1.09 |
| 2021 | 0.36 | 0.40 | -0.17 | 0.40 | -0.17 | 0.38 | 0.07 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.53

- Top 1% of name-days: 66% of the gross P&L (11% of the absolute contributions); top 10 names: 9%.
- Returns clipped at ±30%: gross Sharpe 0.54 (return a year 1.43% against 1.47%).
- Against the market: long side 0.95% a year (Sharpe 0.63), short side 0.51% (Sharpe 0.36; positive = its names lagged the market); long share 65%. Raw: long 8.82%, short -7.35%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 17% | 0.26% | 0.23 | 0.35 |
| mid | 52% | 0.76% | 0.64 | 0.33 |
| high | 30% | 0.45% | 0.38 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GIII@2004-01-02 | GIII | 0.042% | 2.9% | 2517 |
| MED@2004-01-02 | MED | -0.038% | -2.6% | 2517 |
| SM@2004-01-02 | SM | 0.036% | 2.4% | 2307 |
| SIG@2004-11-16 | SIG | 0.034% | 2.3% | 2517 |
| SSYS@2004-01-02 | SSYS | -0.033% | -2.3% | 2517 |
| BOOT@2014-10-30 | BOOT | 0.032% | 2.1% | 1450 |
| TEN@2004-01-02 | TEN | 0.030% | 2.0% | 2181 |
| NVAX@2004-01-02 | NVAX | 0.027% | 1.9% | 985 |
| CASH@2005-01-12 | CASH | 0.027% | 1.9% | 1258 |
| EXAS@2004-01-02 | EXAS | -0.027% | -1.9% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00090 | 295.4% | 0.2661% | 1.8% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00073 | 170.8% | 0.1248% | 0.9% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.00123 | 98.0% | -0.1202% | -0.8% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00099 | 120.1% | -0.1190% | -0.8% |  |
| 2020-03-19 | DSW@2005-06-29 | DBI | 0.00120 | 85.2% | 0.1024% | 0.7% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00079 | 119.6% | -0.0940% | -0.6% |  |
| 2016-12-12 | OPHT@2013-09-25 | OPHT | 0.00102 | -86.4% | -0.0885% | -0.6% | yes |
| 2017-11-09 | OLG@2004-01-02 | BRS | -0.00197 | 44.4% | -0.0872% | -0.6% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00089 | 95.2% | 0.0852% | 0.6% |  |
| 2015-08-18 | OMER@2009-10-08 | OMER | 0.00116 | 72.0% | 0.0838% | 0.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.01 | 0.15 | 0.10 |

## Trials

Trials in this window, every evaluation counted: **5,938**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
