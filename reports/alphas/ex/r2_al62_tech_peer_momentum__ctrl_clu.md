# r2_al62_tech_peer_momentum__ctrl_clu

AL62 control: PA5 statistical-cluster momentum, the leave-one-out cluster mean of the PCA residual summed over rows t-21 .. t-1, on AL62's E.

Family AL, catalogue idea AL62; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.06** |
| Sharpe, gross, unsmoothed | -0.36 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.06 / -0.34 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | -0.04 / -0.38 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 272% / 14% / 27% |
| rank IC (1 session ahead), mean | -0.0017 |
| IC information ratio, annualised | -0.60 |
| IC t-stat (Newey-West, 10 lags) | -2.04 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0017 / -2.04 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.20 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.06 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.31 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.31 |
| Sharpe, net, traded one session later | -0.31 |
| Sharpe, net of the cost model ($100M) | -0.79 |
| annual return, net of 5 bps | -0.71% |
| daily turnover | 4.7% |
| cost-model cost a year | 1.69% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.45% / -1.32% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 33% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.06 | -0.06 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.36 | -0.44 |
| residual Sharpe after momentum and reversal | -0.06 | -0.09 |
| Sharpe, gross, returns clipped at ±30% | -0.04 | -0.14 |
| rank IC x 100 | -0.17 | -0.18 |
| IC t-stat | -2.04 | -2.04 |
| P&L t-stat, gross, unsmoothed | -1.20 | -1.41 |
| Sharpe, gross, best-net half-life | 0.06 | -0.06 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.31 | -0.40 |
| best-net half-life | 60 | 60 |
| style R² | 0.11 | 0.15 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.06 | **-0.06** | 0.15 | 0.00 | 0.09 |
| unsmoothed (h0) | -0.36 | -0.34 | 0.02 | -0.03 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.07 | 0.08 | 0.03 | -0.05 | -0.05 | 0.29 | -0.00 | 0.12 | 0.11 | -0.12 | -0.11 | -0.10 | -0.06 | 0.13 | 0.11 | -0.37 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.35 | -0.36 | -4.59% | 3.63% | 28.8% |
| 2 | -1.36 | -0.36 | -2.69% | 1.73% | 13.7% |
| 5 | -1.01 | -0.26 | -2.05% | 1.27% | 10.1% |
| 10 | -0.82 | -0.20 | -1.68% | 1.03% | 8.1% |
| 20 | -0.67 | -0.17 | -1.43% | 0.82% | 6.5% |
| 40 | -0.43 | -0.02 | -0.96% | 0.66% | 5.2% |
| 60 | -0.31 | 0.06 | -0.71% | 0.59% | 4.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.17 | -0.19 | -0.18 | -0.18 | -0.13 | -0.10 | -0.08 | -0.03 | 0.00 | -0.03 | -0.05 | -0.00 | 0.02 | 0.06 | 0.06 | 0.07 | 0.01 | -0.01 | 0.05 | 0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.10 | -0.08 | -0.52 | -0.48 | -2.79 | -0.08 | -0.52 |
| 2013 | -0.51 | -0.09 | -0.55 | -1.68 | -4.11 | -0.09 | -0.55 |
| 2014 | 0.09 | 0.17 | -0.26 | 0.74 | -1.62 | 0.17 | -0.26 |
| 2015 | 0.13 | 0.80 | 0.35 | 1.19 | -1.09 | 0.80 | 0.35 |
| 2016 | -0.34 | 0.67 | 0.25 | -0.36 | -2.43 | 0.67 | 0.25 |
| 2017 | 0.09 | 1.48 | 1.13 | 0.86 | -1.30 | 1.48 | 1.13 |
| 2018 | -0.26 | 0.49 | 0.11 | -1.69 | -3.72 | 0.49 | 0.11 |
| 2019 | -0.57 | -0.90 | -1.27 | -0.80 | -2.82 | -0.90 | -1.27 |
| 2020 | 0.08 | -0.22 | -0.50 | 0.31 | -1.20 | -0.22 | -0.50 |
| 2021 | -0.52 | -1.11 | -1.41 | -1.57 | -3.19 | -1.11 | -1.41 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.06

- Top 1% of name-days: 272% of the gross P&L (14% of the absolute contributions); top 10 names: 27%.
- Returns clipped at ±30%: gross Sharpe -0.04 (return a year -0.08% against 0.13%).
- Against the market: long side 1.45% a year (Sharpe 0.47), short side -1.32% (Sharpe -0.50; positive = its names lagged the market); long share 1111%. Raw: long 9.31%, short -9.18%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 447% | 0.59% | 0.46 | 0.27 |
| mid | -142% | -0.19% | -0.14 | 0.31 |
| high | -205% | -0.27% | -0.20 | 0.42 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| W@2014-10-02 | W | 0.093% | 70.8% | 464 |
| INGN@2014-02-14 | INGN | 0.088% | 66.6% | 1040 |
| CARA@2014-01-31 | CARA | 0.087% | 65.9% | 771 |
| TNDM@2013-11-14 | TNDM | -0.081% | -61.4% | 886 |
| PACB@2010-10-27 | PACB | -0.079% | -59.8% | 834 |
| SPWRA@2008-09-30 | SPWR | 0.074% | 55.7% | 2316 |
| PBYI@2012-10-19 | PBYI | -0.074% | -55.7% | 1911 |
| DOMO@2018-06-29 | DOMO | -0.072% | -54.2% | 613 |
| MRNA@2018-12-07 | MRNA | -0.067% | -50.6% | 508 |
| PTLA@2013-05-22 |  | 0.066% | 50.1% | 1411 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-03-28 | ZONA@2004-01-02 | RPRX | -0.00877 | 76.3% | -0.6697% | -50.8% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00220 | 295.4% | -0.6501% | -49.3% |  |
| 2017-12-22 | RXDX@2014-03-14 | RXDX | 0.00827 | 72.7% | 0.6010% | 45.6% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | 0.00658 | 87.3% | 0.5742% | 43.5% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00333 | 168.1% | 0.5596% | 42.4% |  |
| 2021-03-31 | MVIS@2004-01-02 | MVIS | 0.01040 | 50.7% | 0.5271% | 40.0% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00199 | 230.9% | -0.4601% | -34.9% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00231 | 193.5% | 0.4474% | 33.9% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00231 | 172.2% | 0.3971% | 30.1% |  |
| 2021-04-26 | MVIS@2004-01-02 | MVIS | 0.00748 | 47.1% | 0.3526% | 26.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.36

- Top 1% of name-days: -20% of the gross P&L (12% of the absolute contributions); top 10 names: -46%.
- Returns clipped at ±30%: gross Sharpe -0.38 (return a year -0.69% against -0.71%).
- Against the market: long side 1.24% a year (Sharpe 0.44), short side -1.97% (Sharpe -0.72; positive = its names lagged the market); long share -169%. Raw: long 9.12%, short -9.83%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 80% | -0.57% | -0.49 | 0.26 |
| mid | 20% | -0.14% | -0.12 | 0.31 |
| high | -0% | 0.00% | 0.00 | 0.44 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| OSTK@2004-01-02 | OSTK | 0.111% | -15.7% | 1744 |
| SGMS@2004-01-02 | SGMS | 0.090% | -12.6% | 2517 |
| MGNX@2013-10-10 | MGNX | 0.078% | -11.0% | 1726 |
| MRNA@2018-12-07 | MRNA | -0.078% | 10.9% | 508 |
| ROKU@2017-09-28 | ROKU | 0.076% | -10.7% | 748 |
| GTHX@2017-05-17 | GTHX | -0.075% | 10.6% | 748 |
| ZONA@2004-01-02 | RPRX | -0.075% | 10.5% | 657 |
| NTGR@2004-01-02 | NTGR | 0.068% | -9.5% | 2517 |
| GPRO@2014-06-26 | GPRO | 0.067% | -9.5% | 1154 |
| MAKO@2008-02-14 |  | 0.065% | -9.1% | 502 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00270 | 168.1% | 0.4546% | -6.4% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00196 | 230.9% | 0.4524% | -6.4% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00242 | 130.0% | 0.3149% | -4.4% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00308 | 99.8% | 0.3069% | -4.3% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.00303 | 98.0% | -0.2968% | 4.2% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00235 | 121.7% | 0.2860% | -4.0% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00236 | 119.6% | 0.2818% | -4.0% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00295 | 95.1% | -0.2801% | 3.9% |  |
| 2017-08-30 | OTIC@2014-08-13 | OTIC | -0.00327 | -82.8% | 0.2707% | -3.8% | yes |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | -0.00349 | 76.3% | -0.2667% | 3.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.30 | -0.19 | -0.08 |

## Trials

Trials in this window, every evaluation counted: **56,492**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
