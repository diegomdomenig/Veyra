# r2_an34_pt_against_price__dn

Cut-after-rise leg only (dT < 0 after gapP > 0) against every other universe name at 0 (ungated z), DECAY 42.

Family AN, catalogue idea AN34; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.23** |
| Sharpe, gross, unsmoothed | 0.23 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.10 / 0.10 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.15 / 0.15 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -554% / 39% / 60% |
| rank IC (1 session ahead), mean | -0.0062 |
| IC information ratio, annualised | -0.95 |
| IC t-stat (Newey-West, 10 lags) | -1.98 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | -0.0034 / -0.62 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.79 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.23 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.07 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.07 |
| Sharpe, net, traded one session later | -0.29 |
| Sharpe, net of the cost model ($100M) | -0.86 |
| annual return, net of 5 bps | -0.15% |
| daily turnover | 4.3% |
| cost-model cost a year | 2.22% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.40% / 0.90% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 39% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.23 | 0.20 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.23 | 0.20 |
| residual Sharpe after momentum and reversal | 0.10 | 0.17 |
| Sharpe, gross, returns clipped at ±30% | 0.15 | 0.14 |
| rank IC x 100 | -0.62 | -0.38 |
| IC t-stat | -1.98 | -1.61 |
| P&L t-stat, gross, unsmoothed | 0.79 | 0.62 |
| Sharpe, gross, best-net half-life | 0.23 | 0.20 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.07 | -0.05 |
| best-net half-life | 0 | 0 |
| style R² | 0.09 | 0.09 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.23 | **0.10** | 0.11 | 0.04 | 0.06 |
| unsmoothed (h0) | 0.23 | 0.10 | 0.11 | 0.04 | 0.06 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.11 | 0.03 | 0.15 | -0.07 | 0.01 | -0.03 | 0.25 | -0.09 | 0.09 | -0.04 | -0.08 | -0.08 | -0.02 | -0.08 | 0.07 | 0.09 | -0.19 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.07 | 0.23 | -0.15% | 0.54% | 4.3% |
| 2 | -0.35 | -0.12 | -0.72% | 0.38% | 3.0% |
| 5 | -0.53 | -0.31 | -1.07% | 0.34% | 2.7% |
| 10 | -0.65 | -0.44 | -1.26% | 0.29% | 2.3% |
| 20 | -0.92 | -0.72 | -1.74% | 0.26% | 2.0% |
| 40 | -0.86 | -0.65 | -1.56% | 0.24% | 1.9% |
| 60 | -0.73 | -0.53 | -1.41% | 0.24% | 1.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.62 | -0.64 | -0.62 | -0.50 | -0.49 | -0.49 | -0.46 | -0.43 | -0.40 | -0.41 | -0.47 | -0.42 | -0.35 | -0.39 | -0.51 | -0.42 | -0.35 | -0.45 | -0.51 | -0.45 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.79 | 0.04 | -0.40 | 0.04 | -0.40 | 0.04 | -0.40 |
| 2013 | -0.72 | -0.81 | -1.29 | -0.81 | -1.29 | -0.81 | -1.29 |
| 2014 | -1.26 | -0.22 | -0.68 | -0.22 | -0.68 | -0.22 | -0.68 |
| 2015 | 6.63 | 1.00 | 0.86 | 1.00 | 0.86 | 1.00 | 0.86 |
| 2016 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2017 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2018 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2019 | 0.40 | 0.17 | -0.30 | 0.17 | -0.30 | 0.17 | -0.30 |
| 2020 | -0.58 | 0.91 | 0.50 | 0.91 | 0.50 | 0.91 | 0.50 |
| 2021 | -1.66 | 0.78 | 0.38 | 0.78 | 0.38 | 0.78 | 0.38 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.23

- Top 1% of name-days: -554% of the gross P&L (39% of the absolute contributions); top 10 names: 60%.
- Returns clipped at ±30%: gross Sharpe 0.15 (return a year 0.31% against 0.49%).
- Against the market: long side -0.40% a year (Sharpe -0.27), short side 0.90% (Sharpe 0.38; positive = its names lagged the market); long share -82%. Raw: long 4.89%, short -4.40%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 51% | 0.25% | 0.22 | 0.09 |
| mid | 158% | 0.77% | 0.59 | 0.12 |
| high | -110% | -0.54% | -0.33 | 0.18 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| OIS@2004-01-02 | OIS | 0.147% | 30.1% | 550 |
| RDUS@2014-06-06 | RDUS | 0.128% | 26.1% | 663 |
| HP@2004-01-02 | HP | 0.108% | 22.1% | 984 |
| CREE@2004-01-02 | WOLF | -0.103% | -21.1% | 984 |
| MTDR@2012-02-02 | MTDR | 0.102% | 20.8% | 655 |
| TDCw@2007-09-12 | TDC | -0.100% | -20.4% | 984 |
| CHGO@2004-01-02 | BJRI | 0.097% | 19.9% | 984 |
| BBBY@2004-01-02 | BBBY | 0.095% | 19.4% | 963 |
| BE@2018-07-25 | BE | -0.093% | -19.0% | 539 |
| AVM@2004-01-02 |  | -0.089% | -18.3% | 718 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-04-07 | FGEN@2014-11-14 | FGEN | -0.01870 | -43.0% | 0.8044% | 16.5% |  |
| 2021-01-08 | AVII@2004-01-02 | SRPT | -0.01415 | -51.3% | 0.7260% | 14.9% |  |
| 2020-10-01 | AVM@2004-01-02 | AMAG | -0.01572 | 45.2% | -0.7108% | -14.6% |  |
| 2021-12-08 | RDUS@2014-06-06 | RDUS | -0.01594 | -44.3% | 0.7062% | 14.5% |  |
| 2020-03-19 | TLRY@2018-07-19 | TLRY | -0.01258 | 55.9% | -0.7030% | -14.4% |  |
| 2020-03-26 | TLRY@2018-07-19 | TLRY | -0.01213 | 56.7% | -0.6881% | -14.1% |  |
| 2019-08-02 | BL@2016-10-28 | BL | -0.01824 | 31.7% | -0.5775% | -11.8% |  |
| 2019-04-05 | DLTH@2015-11-20 | DLTH | -0.02099 | -25.2% | 0.5298% | 10.8% |  |
| 2013-06-03 | SNTA@2007-02-06 | SNTA | -0.01524 | -34.0% | 0.5185% | 10.6% |  |
| 2021-08-05 | ITRI@2004-01-02 | ITRI | -0.01837 | -26.4% | 0.4856% | 9.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.67 | -0.52 | -0.85 |

## Trials

Trials in this window, every evaluation counted: **92,017**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
