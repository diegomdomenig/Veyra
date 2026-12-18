# r2_xs51_insider_vs_short__bear

Insiders vs short sellers: INET = IB - IABS over 63 sessions (IB distinct officer / director buyers, IABS sellers above their seasonal norm, IN25's baseline); SHT = rank of short interest / shares (2018 on) or SH2's pseudo short interest PSI; short build = short-interest surprise u or M_21 of the abnormal short ratio a; the agree-bearish term only, -1[IABS >= 2, build > 0] (1 + max(SHT, 0)); position inputs where at least half the universe has u (2018 on), flow inputs before.

Family XS, catalogue idea XS51; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.36** |
| Sharpe, gross, unsmoothed | 0.32 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.65 / 0.53 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.34 / 0.34 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -262% / 30% / -37% |
| rank IC (1 session ahead), mean | 0.0038 |
| IC information ratio, annualised | 0.71 |
| IC t-stat (Newey-West, 10 lags) | 2.40 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 97% |
| event IC (scored names only), mean / t-stat | -0.0028 / -0.88 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.99 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.30 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.09 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.20 |
| Sharpe, net, traded one session later | -0.08 |
| Sharpe, net of the cost model ($100M) | -0.44 |
| annual return, net of 5 bps | -0.17% |
| daily turnover | 4.2% |
| cost-model cost a year | 1.23% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.03% / 0.65% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.36 | 0.48 |
| best-gross half-life | 5 | 10 |
| Sharpe, gross, unsmoothed | 0.32 | 0.38 |
| residual Sharpe after momentum and reversal | 0.65 | 0.71 |
| Sharpe, gross, returns clipped at ±30% | 0.34 | 0.45 |
| rank IC x 100 | 0.38 | 0.32 |
| IC t-stat | 2.40 | 2.51 |
| P&L t-stat, gross, unsmoothed | 0.99 | 1.18 |
| Sharpe, gross, best-net half-life | 0.30 | 0.45 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.09 | 0.12 |
| best-net half-life | 20 | 20 |
| style R² | 0.37 | 0.45 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.36 | **0.65** | -0.27 | 0.01 | 0.29 |
| unsmoothed (h0) | 0.32 | 0.53 | -0.25 | 0.02 | 0.21 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | 0.13 | -0.11 | 0.02 | 0.02 | 0.01 | -0.56 | -0.02 | -0.29 | -0.13 | 0.26 | 0.29 | 0.14 | 0.20 | -0.23 | 0.37 | 0.14 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.76 | 0.32 | -1.88% | 2.41% | 19.2% |
| 2 | -0.38 | 0.33 | -0.89% | 1.41% | 11.2% |
| 5 | -0.20 | 0.36 | -0.45% | 1.00% | 7.9% |
| 10 | -0.12 | 0.34 | -0.25% | 0.73% | 5.8% |
| 20 | -0.09 | 0.30 | -0.17% | 0.53% | 4.2% |
| 40 | -0.10 | 0.24 | -0.19% | 0.39% | 3.1% |
| 60 | -0.12 | 0.21 | -0.22% | 0.35% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.38 | 0.38 | 0.45 | 0.46 | 0.47 | 0.42 | 0.40 | 0.44 | 0.42 | 0.39 | 0.39 | 0.40 | 0.36 | 0.27 | 0.22 | 0.25 | 0.22 | 0.19 | 0.18 | 0.12 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.11 | 0.88 | 0.22 | 0.62 | -0.81 | 0.53 | 0.05 |
| 2013 | 0.95 | 1.61 | 0.65 | 1.64 | -0.36 | 1.13 | 0.47 |
| 2014 | 0.81 | 0.64 | -0.06 | 1.47 | -0.12 | -0.20 | -0.69 |
| 2015 | 0.69 | -0.75 | -1.23 | -0.12 | -1.22 | -0.29 | -0.62 |
| 2016 | -0.16 | 1.10 | 0.59 | 0.70 | -0.45 | 1.18 | 0.85 |
| 2017 | -0.20 | 1.44 | 0.81 | 1.48 | 0.19 | 0.56 | 0.11 |
| 2018 | 0.21 | -0.85 | -1.54 | -0.75 | -1.92 | -0.48 | -0.96 |
| 2019 | 0.62 | 2.50 | 1.89 | 2.03 | 0.96 | 2.26 | 1.84 |
| 2020 | 0.80 | -0.48 | -0.87 | -0.34 | -0.97 | -0.25 | -0.54 |
| 2021 | -0.04 | -0.88 | -1.41 | -1.49 | -2.29 | -0.69 | -1.06 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.36

- Top 1% of name-days: -262% of the gross P&L (30% of the absolute contributions); top 10 names: -37%.
- Returns clipped at ±30%: gross Sharpe 0.34 (return a year 0.76% against 0.80%).
- Against the market: long side 0.00% a year (Sharpe 0.00), short side 0.81% (Sharpe 0.28; positive = its names lagged the market); long share 0%. Raw: long 7.86%, short -7.06%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 97% | 0.77% | 0.64 | 0.30 |
| mid | 1% | 0.01% | 0.01 | 0.33 |
| high | 2% | 0.02% | 0.01 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| Z@2011-07-20 | Z | -0.182% | -22.8% | 2391 |
| RUN@2015-08-05 | RUN | -0.119% | -14.8% | 1300 |
| RUBI@2014-04-02 | MGNI | -0.106% | -13.2% | 944 |
| AM@2014-11-05 | AM | 0.104% | 13.0% | 589 |
| EBS@2006-11-15 | EBS | -0.101% | -12.6% | 2517 |
| NTNX@2016-09-30 | NTNX | 0.100% | 12.5% | 1070 |
| VRA@2010-10-21 | VRA | 0.094% | 11.7% | 2075 |
| FMI@2013-09-25 |  | -0.090% | -11.3% | 862 |
| AIR@2004-01-02 | AIR | 0.083% | 10.3% | 2517 |
| MUR@2004-01-02 | MUR | -0.077% | -9.6% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-03-01 | PBYI@2012-10-19 | PBYI | -0.01354 | 40.0% | -0.5413% | -6.8% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00370 | 134.8% | -0.4996% | -6.2% |  |
| 2020-03-19 | AIR@2004-01-02 | AIR | -0.01310 | 36.4% | -0.4775% | -6.0% |  |
| 2020-03-18 | AIR@2004-01-02 | AIR | -0.01303 | -33.8% | 0.4397% | 5.5% |  |
| 2020-08-04 | IRTC@2016-10-20 | IRTC | -0.01224 | 32.6% | -0.3993% | -5.0% |  |
| 2015-12-16 | ADXS@2013-10-17 | ADXS | -0.01235 | 31.6% | -0.3898% | -4.9% |  |
| 2015-10-30 | YELL@2004-01-02 | YRCW | -0.01203 | 31.8% | -0.3832% | -4.8% |  |
| 2019-02-22 | Z@2011-07-20 | Z | -0.01447 | 26.4% | -0.3816% | -4.8% |  |
| 2019-03-01 | NTNX@2016-09-30 | NTNX | -0.01099 | -32.7% | 0.3598% | 4.5% |  |
| 2021-01-26 | PRTS@2007-02-09 | PRTS | -0.00743 | 48.2% | -0.3578% | -4.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.32

- Top 1% of name-days: -374% of the gross P&L (35% of the absolute contributions); top 10 names: -92%.
- Returns clipped at ±30%: gross Sharpe 0.34 (return a year 0.83% against 0.79%).
- Against the market: long side -0.14% a year (Sharpe -0.10), short side 0.96% (Sharpe 0.31; positive = its names lagged the market); long share -17%. Raw: long 7.72%, short -6.94%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 122% | 0.95% | 0.69 | 0.30 |
| mid | -15% | -0.12% | -0.07 | 0.33 |
| high | -7% | -0.05% | -0.04 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RUBI@2014-04-02 | MGNI | -0.211% | -26.9% | 944 |
| Z@2011-07-20 | Z | -0.190% | -24.3% | 2391 |
| RUN@2015-08-05 | RUN | -0.167% | -21.3% | 1300 |
| GME@2004-01-02 | GME | -0.145% | -18.4% | 2285 |
| VRA@2010-10-21 | VRA | 0.117% | 14.9% | 2075 |
| FMI@2013-09-25 |  | -0.111% | -14.2% | 862 |
| EBS@2006-11-15 | EBS | -0.110% | -14.1% | 2517 |
| AIR@2004-01-02 | AIR | 0.106% | 13.4% | 2517 |
| AMC@2013-12-18 | AMC | -0.090% | -11.5% | 1491 |
| AM@2014-11-05 | AM | 0.084% | 10.7% | 589 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.00606 | 134.8% | -0.8176% | -10.4% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00606 | 92.7% | -0.5615% | -7.2% |  |
| 2019-02-22 | Z@2011-07-20 | Z | -0.01756 | 26.4% | -0.4631% | -5.9% |  |
| 2020-03-19 | AIR@2004-01-02 | AIR | -0.01245 | 36.4% | -0.4537% | -5.8% |  |
| 2020-05-05 | AKBA@2014-03-20 | AKBA | -0.01174 | 38.0% | -0.4459% | -5.7% |  |
| 2019-12-09 | FATE@2013-10-01 | FATE | -0.01075 | 41.3% | -0.4444% | -5.7% |  |
| 2020-08-04 | IRTC@2016-10-20 | IRTC | -0.01306 | 32.6% | -0.4262% | -5.4% |  |
| 2020-03-18 | AIR@2004-01-02 | AIR | -0.01251 | -33.8% | 0.4222% | 5.4% |  |
| 2020-02-27 | NTNX@2016-09-30 | NTNX | -0.01422 | -28.6% | 0.4065% | 5.2% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00419 | 95.2% | -0.3989% | -5.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.33 | 0.35 | 0.44 |

## Trials

Trials in this window, every evaluation counted: **66,075**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
