# r2_xs51_insider_vs_short__bear_pos

Insiders vs short sellers: INET = IB - IABS over 63 sessions (IB distinct officer / director buyers, IABS sellers above their seasonal norm, IN25's baseline); SHT = rank of short interest / shares (2018 on) or SH2's pseudo short interest PSI; short build = short-interest surprise u or M_21 of the abnormal short ratio a; the agree-bearish term only, -1[IABS >= 2, build > 0] (1 + max(SHT, 0)); position inputs only (sir, u): no score before 2018.

Family XS, catalogue idea XS51; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.18** |
| Sharpe, gross, unsmoothed | -0.11 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.41 / 0.03 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.12 / -0.07 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -117% / 21% / -203% |
| rank IC (1 session ahead), mean | 0.0037 |
| IC information ratio, annualised | 0.56 |
| IC t-stat (Newey-West, 10 lags) | 1.25 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 97% |
| event IC (scored names only), mean / t-stat | -0.0004 / -0.07 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.34 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.18 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.02 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.02 |
| Sharpe, net, traded one session later | -0.02 |
| Sharpe, net of the cost model ($100M) | -0.24 |
| annual return, net of 5 bps | -0.02% |
| daily turnover | 1.2% |
| cost-model cost a year | 0.43% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.11% / 0.34% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 37% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.18 | 0.33 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.11 | -0.09 |
| residual Sharpe after momentum and reversal | 0.41 | 0.50 |
| Sharpe, gross, returns clipped at ±30% | 0.12 | 0.29 |
| rank IC x 100 | 0.37 | 0.28 |
| IC t-stat | 1.25 | 1.22 |
| P&L t-stat, gross, unsmoothed | -0.34 | -0.27 |
| Sharpe, gross, best-net half-life | 0.18 | 0.33 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.02 | 0.18 |
| best-net half-life | 60 | 60 |
| style R² | 0.26 | 0.33 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.18 | **0.41** | -0.13 | -0.00 | 0.23 |
| unsmoothed (h0) | -0.11 | 0.03 | -0.15 | 0.00 | 0.14 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | 0.09 | -0.16 | 0.04 | 0.02 | -0.03 | -0.45 | 0.01 | -0.25 | -0.10 | 0.27 | 0.20 | 0.14 | 0.16 | -0.23 | 0.26 | 0.19 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.61 | -0.11 | -1.13% | 0.84% | 6.6% |
| 2 | -0.42 | -0.05 | -0.75% | 0.57% | 4.5% |
| 5 | -0.29 | 0.02 | -0.48% | 0.41% | 3.3% |
| 10 | -0.22 | 0.04 | -0.33% | 0.30% | 2.4% |
| 20 | -0.14 | 0.08 | -0.20% | 0.22% | 1.7% |
| 40 | -0.05 | 0.15 | -0.07% | 0.17% | 1.4% |
| 60 | -0.02 | 0.18 | -0.02% | 0.15% | 1.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.37 | 0.35 | 0.41 | 0.52 | 0.60 | 0.61 | 0.56 | 0.50 | 0.52 | 0.46 | 0.43 | 0.37 | 0.32 | 0.26 | 0.04 | -0.08 | -0.23 | -0.25 | -0.20 | -0.18 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2014 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2015 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2016 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2017 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2018 | 0.00 | -0.27 | -0.63 | -0.54 | -1.51 | -0.27 | -0.63 |
| 2019 | 0.62 | 2.27 | 1.91 | 2.03 | 0.96 | 2.27 | 1.91 |
| 2020 | 0.80 | 0.05 | -0.23 | -0.34 | -0.97 | 0.05 | -0.23 |
| 2021 | -0.04 | -0.55 | -0.85 | -1.49 | -2.29 | -0.55 | -0.85 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.18

- Top 1% of name-days: -117% of the gross P&L (21% of the absolute contributions); top 10 names: -203%.
- Returns clipped at ±30%: gross Sharpe 0.12 (return a year 0.15% against 0.23%).
- Against the market: long side -0.11% a year (Sharpe -0.13), short side 0.34% (Sharpe 0.20; positive = its names lagged the market); long share -46%. Raw: long 3.27%, short -3.04%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 134% | 0.30% | 0.47 | 0.12 |
| mid | -6% | -0.01% | -0.02 | 0.12 |
| high | -28% | -0.06% | -0.08 | 0.13 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| Z@2011-07-20 | Z | -0.117% | -51.9% | 939 |
| RUBI@2014-04-02 | MGNI | -0.084% | -37.1% | 483 |
| MARA@2014-07-28 | MARA | -0.081% | -35.9% | 251 |
| NUAN@2004-01-02 | NUAN | -0.068% | -30.1% | 939 |
| TTGT@2007-05-17 | TTGT | -0.068% | -30.0% | 861 |
| AM@2014-11-05 | AM | 0.061% | 26.8% | 589 |
| WK@2014-12-12 | WK | -0.059% | -26.1% | 796 |
| NKTR@2004-01-02 | NKTR | 0.056% | 24.7% | 939 |
| MED@2004-01-02 | MED | -0.053% | -23.2% | 939 |
| FATE@2013-10-01 | FATE | -0.047% | -20.6% | 775 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-02-08 | MARA@2014-07-28 | MARA | -0.00849 | 42.4% | -0.3600% | -16.0% |  |
| 2021-02-23 | WKHS@2016-01-07 | WKHS | -0.00758 | -47.5% | 0.3599% | 16.0% |  |
| 2021-01-26 | PRTS@2007-02-09 | PRTS | -0.00664 | 48.2% | -0.3198% | -14.2% |  |
| 2021-01-26 | WKHS@2016-01-07 | WKHS | -0.01000 | 30.2% | -0.3024% | -13.4% |  |
| 2018-06-04 | NKTR@2004-01-02 | NKTR | -0.00640 | -41.8% | 0.2677% | 11.9% |  |
| 2021-03-01 | MARA@2014-07-28 | MARA | -0.00921 | 27.7% | -0.2550% | -11.3% |  |
| 2018-05-03 | AKAO@2014-03-12 | AKAO | -0.01005 | -24.8% | 0.2488% | 11.0% |  |
| 2020-12-02 | WKHS@2016-01-07 | WKHS | -0.01301 | -19.0% | 0.2475% | 11.0% |  |
| 2021-02-23 | MARA@2014-07-28 | MARA | -0.00972 | -23.0% | 0.2240% | 9.9% |  |
| 2021-03-09 | MARA@2014-07-28 | MARA | -0.00745 | 29.0% | -0.2160% | -9.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.11

- Top 1% of name-days: 809% of the gross P&L (37% of the absolute contributions); top 10 names: 354%.
- Returns clipped at ±30%: gross Sharpe -0.07 (return a year -0.12% against -0.21%).
- Against the market: long side -0.17% a year (Sharpe -0.14), short side -0.00% (Sharpe -0.00; positive = its names lagged the market); long share 99%. Raw: long 3.20%, short -3.41%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -253% | 0.52% | 0.50 | 0.11 |
| mid | 225% | -0.46% | -0.41 | 0.12 |
| high | 128% | -0.26% | -0.22 | 0.14 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RUBI@2014-04-02 | MGNI | -0.208% | 101.1% | 483 |
| Z@2011-07-20 | Z | -0.187% | 90.8% | 939 |
| RUN@2015-08-05 | RUN | -0.166% | 80.6% | 939 |
| GME@2004-01-02 | GME | -0.165% | 80.3% | 707 |
| EBS@2006-11-15 | EBS | -0.111% | 53.7% | 939 |
| AIR@2004-01-02 | AIR | 0.097% | -47.2% | 939 |
| VRA@2010-10-21 | VRA | 0.096% | -46.6% | 497 |
| AMC@2013-12-18 | AMC | -0.087% | 42.5% | 729 |
| AM@2014-11-05 | AM | 0.084% | -40.8% | 589 |
| TTGT@2007-05-17 | TTGT | -0.081% | 39.3% | 861 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.00606 | 134.8% | -0.8176% | 39.8% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00606 | 92.7% | -0.5615% | 27.3% |  |
| 2019-02-22 | Z@2011-07-20 | Z | -0.01756 | 26.4% | -0.4631% | 22.5% |  |
| 2020-03-19 | AIR@2004-01-02 | AIR | -0.01245 | 36.4% | -0.4537% | 22.1% |  |
| 2020-05-05 | AKBA@2014-03-20 | AKBA | -0.01174 | 38.0% | -0.4459% | 21.7% |  |
| 2019-12-09 | FATE@2013-10-01 | FATE | -0.01075 | 41.3% | -0.4444% | 21.6% |  |
| 2020-08-04 | IRTC@2016-10-20 | IRTC | -0.01306 | 32.6% | -0.4262% | 20.7% |  |
| 2020-03-18 | AIR@2004-01-02 | AIR | -0.01251 | -33.8% | 0.4222% | -20.5% |  |
| 2020-02-27 | NTNX@2016-09-30 | NTNX | -0.01422 | -28.6% | 0.4065% | -19.8% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00419 | 95.2% | -0.3989% | 19.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.19 | 0.43 | 0.46 |

## Trials

Trials in this window, every evaluation counted: **66,831**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
