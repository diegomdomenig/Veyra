# r2_xs51_insider_vs_short__buy_sht_pos

Doubt test: Insiders vs short sellers: INET = IB - IABS over 63 sessions (IB distinct officer / director buyers, IABS sellers above their seasonal norm, IN25's baseline); SHT = rank of short interest / shares (2018 on) or SH2's pseudo short interest PSI; short build = short-interest surprise u or M_21 of the abnormal short ratio a; among names with IB >= 1 only, score SHT; position inputs only (sir, u): no score before 2018.

Family XS, catalogue idea XS51; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.39** |
| Sharpe, gross, unsmoothed | 0.39 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.42 / 0.42 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.35 / 0.35 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 15% / 11% / 56% |
| rank IC (1 session ahead), mean | 0.0010 |
| IC information ratio, annualised | 0.58 |
| IC t-stat (Newey-West, 10 lags) | 0.94 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0037 / 1.38 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.10 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.33 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.18 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.12 |
| Sharpe, net, traded one session later | 0.19 |
| Sharpe, net of the cost model ($100M) | -0.12 |
| annual return, net of 5 bps | 0.37% |
| daily turnover | 1.8% |
| cost-model cost a year | 0.84% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.40% / 0.29% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 37% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.53.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.39 | 0.22 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.39 | 0.22 |
| residual Sharpe after momentum and reversal | 0.42 | 0.10 |
| Sharpe, gross, returns clipped at ±30% | 0.35 | 0.16 |
| rank IC x 100 | 0.10 | -0.00 |
| IC t-stat | 0.94 | -0.01 |
| P&L t-stat, gross, unsmoothed | 1.10 | 0.60 |
| Sharpe, gross, best-net half-life | 0.33 | 0.19 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.18 | 0.08 |
| best-net half-life | 10 | 2 |
| style R² | 0.17 | 0.42 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.39 | **0.42** | 0.07 | -0.06 | 0.03 |
| unsmoothed (h0) | 0.39 | 0.42 | 0.07 | -0.06 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.00 | -0.02 | 0.22 | -0.02 | -0.07 | 0.29 | 0.12 | 0.12 | 0.07 | -0.03 | -0.12 | -0.17 | -0.13 | -0.10 | 0.19 | 0.17 | 0.19 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.12 | 0.39 | 0.27% | 0.48% | 3.8% |
| 2 | 0.16 | 0.36 | 0.35% | 0.33% | 2.6% |
| 5 | 0.17 | 0.34 | 0.36% | 0.27% | 2.2% |
| 10 | 0.18 | 0.33 | 0.37% | 0.23% | 1.8% |
| 20 | 0.14 | 0.29 | 0.28% | 0.19% | 1.5% |
| 40 | 0.08 | 0.21 | 0.14% | 0.17% | 1.3% |
| 60 | 0.05 | 0.18 | 0.09% | 0.16% | 1.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.10 | 0.09 | 0.08 | 0.09 | 0.07 | 0.06 | 0.09 | 0.09 | 0.10 | 0.09 | 0.07 | 0.05 | 0.06 | 0.06 | 0.07 | 0.03 | 0.05 | 0.09 | 0.07 | 0.10 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2014 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2015 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2016 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2017 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2018 | 0.07 | 1.01 | 0.57 | 1.01 | 0.57 | 0.72 | 0.45 |
| 2019 | -0.00 | 0.12 | -0.36 | 0.12 | -0.36 | 0.49 | 0.20 |
| 2020 | 0.26 | 1.56 | 1.19 | 1.56 | 1.19 | 1.41 | 1.17 |
| 2021 | 0.05 | -0.34 | -0.77 | -0.34 | -0.77 | -0.48 | -0.72 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.39

- Top 1% of name-days: 15% of the gross P&L (11% of the absolute contributions); top 10 names: 56%.
- Returns clipped at ±30%: gross Sharpe 0.35 (return a year 0.74% against 0.84%).
- Against the market: long side 0.68% a year (Sharpe 0.36), short side 0.16% (Sharpe 0.07; positive = its names lagged the market); long share 81%. Raw: long 4.06%, short -3.22%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -70% | -0.59% | -0.20 | 0.15 |
| mid | 118% | 0.99% | 0.45 | 0.12 |
| high | 52% | 0.44% | 0.39 | 0.10 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ENPH@2012-03-30 | ENPH | 0.157% | 18.7% | 155 |
| LGND@2004-01-02 | LGND | 0.136% | 16.2% | 245 |
| ARVN@2018-09-27 | ARVN | 0.121% | 14.4% | 267 |
| LACO@2004-01-02 | GDEN | -0.104% | -12.4% | 242 |
| THR@2011-05-05 | THR | -0.100% | -12.0% | 284 |
| AMRX@2018-05-07 | AMRX | 0.089% | 10.6% | 42 |
| TCBI@2004-01-02 | TCBI | 0.084% | 10.1% | 415 |
| OMI@2004-01-02 | OMI | 0.084% | 10.0% | 126 |
| CD@2004-01-02 | CAR | 0.084% | 10.0% | 306 |
| UHALQ@2004-01-02 | UHAL | -0.079% | -9.5% | 270 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-12-14 | ARVN@2018-09-27 | ARVN | 0.00769 | 95.1% | 0.7311% | 8.7% |  |
| 2020-07-21 | OMI@2004-01-02 | OMI | 0.00857 | 81.4% | 0.6969% | 8.3% |  |
| 2020-03-09 | CLR@2007-05-15 | CLR | -0.01023 | -52.5% | 0.5375% | 6.4% |  |
| 2021-01-27 | CVM@2004-01-02 | CVM | 0.00714 | 72.5% | 0.5182% | 6.2% |  |
| 2019-07-10 | AMRX@2018-05-07 | AMRX | -0.01319 | -36.0% | 0.4746% | 5.7% |  |
| 2020-03-19 | PFGC@2015-10-01 | PFGC | -0.00686 | 59.1% | -0.4052% | -4.8% |  |
| 2020-02-19 | ENPH@2012-03-30 | ENPH | 0.00937 | 42.4% | 0.3977% | 4.7% |  |
| 2021-08-06 | COUP@2014-03-07 | QUOT | -0.01479 | -25.0% | 0.3702% | 4.4% |  |
| 2021-10-28 | CREE@2004-01-02 | WOLF | 0.01066 | 33.2% | 0.3540% | 4.2% |  |
| 2020-03-13 | EXTN@2015-11-04 | EXTN | -0.00635 | 55.7% | -0.3536% | -4.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.11 | 0.09 | 0.01 |

## Trials

Trials in this window, every evaluation counted: **66,803**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
