# r2_al62_tech_peer_momentum__ctrl_clux

AL62 control: PA5 statistical-cluster momentum from cluster members outside the stock's sic2, summed over rows t-21 .. t-1, on AL62's E.

Family AL, catalogue idea AL62; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **-0.05** |
| Sharpe, gross, unsmoothed | -0.32 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.17 / -0.34 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | -0.09 / -0.43 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -47% / 14% / -29% |
| rank IC (1 session ahead), mean | -0.0015 |
| IC information ratio, annualised | -0.53 |
| IC t-stat (Newey-West, 10 lags) | -1.79 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0015 / -1.79 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.08 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.05 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.42 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.42 |
| Sharpe, net, traded one session later | -0.42 |
| Sharpe, net of the cost model ($100M) | -0.90 |
| annual return, net of 5 bps | -0.93% |
| daily turnover | 4.6% |
| cost-model cost a year | 1.62% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.59% / -1.70% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 33% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.05 | -0.16 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.32 | -0.40 |
| residual Sharpe after momentum and reversal | -0.17 | -0.18 |
| Sharpe, gross, returns clipped at ±30% | -0.09 | -0.19 |
| rank IC x 100 | -0.15 | -0.16 |
| IC t-stat | -1.79 | -1.80 |
| P&L t-stat, gross, unsmoothed | -1.08 | -1.32 |
| Sharpe, gross, best-net half-life | -0.05 | -0.16 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.42 | -0.50 |
| best-net half-life | 60 | 60 |
| style R² | 0.07 | 0.12 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | -0.05 | **-0.17** | 0.12 | 0.02 | 0.06 |
| unsmoothed (h0) | -0.32 | -0.34 | 0.02 | 0.00 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.06 | 0.05 | 0.01 | -0.05 | -0.02 | 0.23 | -0.02 | 0.07 | 0.10 | -0.09 | -0.07 | -0.06 | -0.04 | 0.11 | 0.07 | -0.52 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.32 | -0.32 | -4.48% | 3.61% | 28.7% |
| 2 | -1.44 | -0.42 | -2.79% | 1.73% | 13.7% |
| 5 | -1.21 | -0.42 | -2.36% | 1.28% | 10.2% |
| 10 | -1.04 | -0.39 | -2.05% | 1.04% | 8.2% |
| 20 | -0.83 | -0.31 | -1.69% | 0.80% | 6.4% |
| 40 | -0.56 | -0.14 | -1.18% | 0.64% | 5.1% |
| 60 | -0.42 | -0.05 | -0.93% | 0.58% | 4.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.15 | -0.17 | -0.17 | -0.18 | -0.12 | -0.10 | -0.08 | -0.05 | -0.02 | -0.05 | -0.06 | -0.02 | 0.01 | 0.01 | -0.01 | 0.02 | -0.02 | -0.05 | -0.00 | -0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.20 | 0.12 | -0.33 | -0.19 | -2.43 | 0.12 | -0.33 |
| 2013 | -0.52 | 0.89 | 0.40 | -1.93 | -4.40 | 0.89 | 0.40 |
| 2014 | 0.18 | -0.31 | -0.76 | 1.34 | -0.93 | -0.31 | -0.76 |
| 2015 | 0.04 | 1.38 | 0.90 | 1.08 | -1.21 | 1.38 | 0.90 |
| 2016 | -0.28 | -0.11 | -0.51 | -0.47 | -2.55 | -0.11 | -0.51 |
| 2017 | 0.09 | 0.07 | -0.28 | 0.27 | -1.84 | 0.07 | -0.28 |
| 2018 | -0.19 | -0.03 | -0.39 | -1.36 | -3.26 | -0.03 | -0.39 |
| 2019 | -0.30 | -0.70 | -1.10 | 0.35 | -1.81 | -0.70 | -1.10 |
| 2020 | -0.03 | -0.07 | -0.34 | 0.28 | -1.23 | -0.07 | -0.34 |
| 2021 | -0.65 | -1.11 | -1.45 | -2.34 | -4.10 | -1.11 | -1.45 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe -0.05

- Top 1% of name-days: -47% of the gross P&L (14% of the absolute contributions); top 10 names: -29%.
- Returns clipped at ±30%: gross Sharpe -0.09 (return a year -0.19% against -0.10%).
- Against the market: long side 1.59% a year (Sharpe 0.52), short side -1.70% (Sharpe -0.62; positive = its names lagged the market); long share -1462%. Raw: long 9.45%, short -9.56%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -382% | 0.40% | 0.31 | 0.27 |
| mid | 190% | -0.20% | -0.14 | 0.31 |
| high | 292% | -0.30% | -0.24 | 0.43 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| IMMU@2004-01-02 |  | 0.099% | -95.0% | 908 |
| W@2014-10-02 | W | 0.088% | -85.0% | 464 |
| TNDM@2013-11-14 | TNDM | -0.086% | 82.9% | 886 |
| FGEN@2014-11-14 | FGEN | -0.085% | 82.1% | 1537 |
| ITCI@2014-01-31 | ITCI | 0.080% | -77.3% | 1579 |
| INGN@2014-02-14 | INGN | 0.079% | -75.8% | 1040 |
| ARCT@2017-11-16 | ARCT | 0.077% | -74.5% | 340 |
| SNTA@2007-02-06 | MDGL | -0.077% | 74.5% | 1247 |
| PACB@2010-10-27 | PACB | -0.073% | 70.0% | 834 |
| PTCT@2013-06-20 | PTCT | -0.072% | 69.4% | 1810 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00729 | 145.0% | -1.0574% | 101.8% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | 0.00656 | 87.3% | 0.5723% | -55.1% |  |
| 2017-12-22 | RXDX@2014-03-14 | RXDX | 0.00769 | 72.7% | 0.5585% | -53.8% |  |
| 2021-03-31 | MVIS@2004-01-02 | MVIS | 0.01011 | 50.7% | 0.5127% | -49.4% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00360 | 130.4% | 0.4691% | -45.2% |  |
| 2020-11-06 | VTUS@2010-12-17 | ASMB | -0.00675 | -69.4% | 0.4683% | -45.1% |  |
| 2021-04-26 | MVIS@2004-01-02 | MVIS | 0.00816 | 47.1% | 0.3847% | -37.0% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00286 | 130.0% | 0.3714% | -35.8% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00374 | 96.0% | -0.3587% | 34.5% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00350 | 95.1% | -0.3324% | 32.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.32

- Top 1% of name-days: -14% of the gross P&L (12% of the absolute contributions); top 10 names: -50%.
- Returns clipped at ±30%: gross Sharpe -0.43 (return a year -0.79% against -0.62%).
- Against the market: long side 1.53% a year (Sharpe 0.56), short side -2.18% (Sharpe -0.82; positive = its names lagged the market); long share -234%. Raw: long 9.42%, short -10.04%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 92% | -0.57% | -0.49 | 0.25 |
| mid | 69% | -0.43% | -0.34 | 0.30 |
| high | -61% | 0.38% | 0.32 | 0.44 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PBYI@2012-10-19 | PBYI | 0.148% | -23.7% | 1803 |
| OSTK@2004-01-02 | OSTK | 0.110% | -17.7% | 1744 |
| MGNX@2013-10-10 | MGNX | 0.098% | -15.6% | 1672 |
| SGMS@2004-01-02 | SGMS | 0.090% | -14.5% | 2517 |
| SNTA@2007-02-06 | MDGL | -0.078% | 12.5% | 1045 |
| NTNX@2016-09-30 | NTNX | 0.069% | -11.1% | 1027 |
| HTI@2004-11-01 | HALO | -0.069% | 11.0% | 2476 |
| MAKO@2008-02-14 |  | 0.065% | -10.4% | 475 |
| FOLD@2007-05-31 | FOLD | -0.062% | 10.0% | 1561 |
| CREE@2004-01-02 | WOLF | -0.062% | 10.0% | 2388 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00231 | 295.4% | 0.6839% | -11.0% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00267 | 230.9% | 0.6161% | -9.9% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00363 | 145.0% | -0.5265% | 8.4% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00279 | 168.1% | 0.4686% | -7.5% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00208 | 172.2% | -0.3591% | 5.8% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00273 | 130.4% | 0.3557% | -5.7% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00289 | 121.7% | 0.3516% | -5.6% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00318 | 99.8% | 0.3170% | -5.1% |  |
| 2017-08-30 | OTIC@2014-08-13 | OTIC | -0.00328 | -82.8% | 0.2719% | -4.4% | yes |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.00266 | 98.0% | -0.2606% | 4.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.43 | -0.18 | 0.05 |

## Trials

Trials in this window, every evaluation counted: **56,562**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
