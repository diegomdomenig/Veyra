# r2_xs51_insider_vs_short__bear_xb

Insiders vs short sellers: INET = IB - IABS over 63 sessions (IB distinct officer / director buyers, IABS sellers above their seasonal norm, IN25's baseline); SHT = rank of short interest / shares (2018 on) or SH2's pseudo short interest PSI; short build = short-interest surprise u or M_21 of the abnormal short ratio a; -1[IABS >= 2, build <= 0] (abnormal selling without shorts building: the bearish leg's complement); position inputs where at least half the universe has u (2018 on), flow inputs before.

Family XS, catalogue idea XS51; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.11** |
| Sharpe, gross, unsmoothed | 0.01 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.49 / 0.27 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.12 / -0.02 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -502% / 20% / -390% |
| rank IC (1 session ahead), mean | 0.0017 |
| IC information ratio, annualised | 0.33 |
| IC t-stat (Newey-West, 10 lags) | 1.16 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 97% |
| event IC (scored names only), mean / t-stat | -0.0020 / -0.63 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.03 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.11 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.24 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.25 |
| Sharpe, net, traded one session later | -0.22 |
| Sharpe, net of the cost model ($100M) | -0.51 |
| annual return, net of 5 bps | -0.41% |
| daily turnover | 2.7% |
| cost-model cost a year | 0.80% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.10% / 0.09% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.11 | 0.20 |
| best-gross half-life | 40 | 20 |
| Sharpe, gross, unsmoothed | 0.01 | 0.16 |
| residual Sharpe after momentum and reversal | 0.49 | 0.38 |
| Sharpe, gross, returns clipped at ±30% | 0.12 | 0.19 |
| rank IC x 100 | 0.17 | 0.07 |
| IC t-stat | 1.16 | 0.56 |
| P&L t-stat, gross, unsmoothed | 0.03 | 0.50 |
| Sharpe, gross, best-net half-life | 0.11 | 0.19 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.24 | -0.09 |
| best-net half-life | 60 | 60 |
| style R² | 0.43 | 0.51 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.11 | **0.49** | -0.26 | -0.00 | 0.43 |
| unsmoothed (h0) | 0.01 | 0.27 | -0.25 | -0.02 | 0.27 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | 0.12 | -0.07 | -0.00 | 0.04 | 0.07 | -0.60 | 0.02 | -0.34 | -0.13 | 0.30 | 0.28 | 0.15 | 0.21 | -0.23 | 0.43 | 0.00 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.15 | 0.01 | -2.54% | 2.31% | 18.3% |
| 2 | -0.71 | 0.03 | -1.53% | 1.35% | 10.7% |
| 5 | -0.53 | 0.05 | -1.10% | 0.96% | 7.6% |
| 10 | -0.41 | 0.07 | -0.81% | 0.71% | 5.6% |
| 20 | -0.30 | 0.11 | -0.56% | 0.51% | 4.1% |
| 40 | -0.25 | 0.11 | -0.44% | 0.39% | 3.1% |
| 60 | -0.24 | 0.11 | -0.41% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.17 | 0.15 | 0.13 | 0.14 | 0.13 | 0.11 | 0.11 | 0.08 | 0.14 | 0.20 | 0.27 | 0.29 | 0.33 | 0.40 | 0.50 | 0.43 | 0.45 | 0.47 | 0.46 | 0.40 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.61 | -0.08 | -0.58 | 0.74 | -0.82 | -0.40 | -0.88 |
| 2013 | 0.73 | 1.36 | 0.82 | 0.99 | -0.77 | 1.36 | 0.83 |
| 2014 | 0.18 | 0.74 | 0.27 | -0.80 | -2.41 | 0.65 | 0.19 |
| 2015 | 0.29 | -0.79 | -1.17 | -0.45 | -1.91 | -0.74 | -1.11 |
| 2016 | -0.05 | 0.77 | 0.43 | 0.68 | -0.48 | 0.71 | 0.38 |
| 2017 | 0.04 | -0.66 | -1.03 | -0.73 | -2.22 | -0.74 | -1.09 |
| 2018 | -0.12 | -0.34 | -0.76 | -1.07 | -2.39 | -0.06 | -0.45 |
| 2019 | 0.55 | 1.30 | 0.93 | 0.79 | -0.30 | 1.29 | 0.93 |
| 2020 | 0.58 | 0.14 | -0.11 | -0.18 | -0.77 | 0.31 | 0.06 |
| 2021 | -1.11 | -0.75 | -1.06 | 0.07 | -0.84 | -0.80 | -1.10 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.11

- Top 1% of name-days: -502% of the gross P&L (20% of the absolute contributions); top 10 names: -390%.
- Returns clipped at ±30%: gross Sharpe 0.12 (return a year 0.20% against 0.20%).
- Against the market: long side 0.06% a year (Sharpe 0.07), short side 0.15% (Sharpe 0.07; positive = its names lagged the market); long share 28%. Raw: long 7.92%, short -7.72%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 63% | 0.13% | 0.14 | 0.30 |
| mid | 128% | 0.26% | 0.28 | 0.33 |
| high | -91% | -0.18% | -0.18 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| DXCM@2005-04-14 | DXCM | -0.125% | -62.4% | 2517 |
| FIVN@2014-04-04 | FIVN | -0.086% | -42.9% | 1300 |
| MARA@2014-07-28 | MARA | -0.084% | -41.9% | 251 |
| RUN@2015-08-05 | RUN | -0.083% | -41.7% | 1300 |
| ENPH@2012-03-30 | ENPH | -0.080% | -39.8% | 989 |
| FMI@2013-09-25 |  | -0.072% | -36.0% | 862 |
| SNAP@2017-03-02 | SNAP | -0.067% | -33.6% | 967 |
| NVDA@2004-01-02 | NVDA | -0.062% | -31.1% | 2517 |
| TWLO@2016-06-23 | TWLO | -0.062% | -30.9% | 1133 |
| SAM@2004-01-02 | SAM | -0.060% | -30.1% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-09-22 | MRIN@2013-03-22 | MRIN | -0.00788 | 61.9% | -0.4873% | -24.4% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00283 | 168.1% | -0.4752% | -23.8% |  |
| 2020-05-05 | AKBA@2014-03-20 | AKBA | -0.00851 | 38.0% | -0.3232% | -16.2% |  |
| 2020-03-09 | MUR@2004-01-02 | MUR | -0.00646 | -42.5% | 0.2744% | 13.7% |  |
| 2021-10-11 | FLXN@2014-02-12 | FLXN | -0.00467 | 58.7% | -0.2738% | -13.7% |  |
| 2021-01-07 | MARA@2014-07-28 | MARA | -0.00836 | 31.8% | -0.2661% | -13.3% |  |
| 2020-05-07 | TWLO@2016-06-23 | TWLO | -0.00642 | 39.6% | -0.2542% | -12.7% |  |
| 2012-01-23 | TDI@2004-01-02 | TWIN | -0.01340 | -18.8% | 0.2517% | 12.6% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00223 | 103.9% | -0.2319% | -11.6% |  |
| 2020-03-24 | AL@2011-04-19 | AL | -0.00470 | 45.4% | -0.2130% | -10.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.01

- Top 1% of name-days: -19586% of the gross P&L (33% of the absolute contributions); top 10 names: -3889%.
- Returns clipped at ±30%: gross Sharpe -0.02 (return a year -0.03% against 0.02%).
- Against the market: long side -0.13% a year (Sharpe -0.09), short side 0.16% (Sharpe 0.06; positive = its names lagged the market); long share -387%. Raw: long 7.73%, short -7.72%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 1246% | 0.23% | 0.17 | 0.30 |
| mid | 241% | 0.04% | 0.03 | 0.32 |
| high | -1388% | -0.25% | -0.19 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| DXCM@2005-04-14 | DXCM | -0.190% | -1046.1% | 2517 |
| ENPH@2012-03-30 | ENPH | -0.142% | -781.7% | 989 |
| TWLO@2016-06-23 | TWLO | -0.125% | -686.7% | 1133 |
| RUN@2015-08-05 | RUN | -0.089% | -492.1% | 1300 |
| SAM@2004-01-02 | SAM | -0.086% | -474.1% | 2517 |
| SNAP@2017-03-02 | SNAP | -0.084% | -463.2% | 967 |
| RH@2012-11-02 | RH | 0.080% | 442.7% | 2055 |
| RGEN@2004-01-02 | RGEN | -0.073% | -403.5% | 1911 |
| OIS@2004-01-02 | OIS | 0.069% | 378.2% | 2075 |
| NKTR@2004-01-02 | NKTR | -0.066% | -362.4% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-10-11 | FLXN@2014-02-12 | FLXN | -0.00939 | 58.7% | -0.5509% | -303.8% |  |
| 2020-05-07 | TWLO@2016-06-23 | TWLO | -0.01383 | 39.6% | -0.5479% | -302.2% |  |
| 2021-09-22 | MRIN@2013-03-22 | MRIN | -0.00820 | 61.9% | -0.5072% | -279.7% |  |
| 2016-07-21 | RLYP@2013-11-15 | RLYP | -0.00829 | 59.0% | -0.4890% | -269.7% |  |
| 2019-03-01 | PBYI@2012-10-19 | PBYI | -0.01204 | 40.0% | -0.4816% | -265.6% |  |
| 2016-02-12 | AXL@2004-01-02 | AXL | -0.01883 | 22.5% | -0.4231% | -233.3% |  |
| 2020-03-19 | AKBA@2014-03-20 | AKBA | -0.01203 | 34.9% | -0.4196% | -231.4% |  |
| 2019-08-08 | GTT@2013-06-17 | GTT | -0.00890 | -46.3% | 0.4126% | 227.5% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00390 | 103.9% | -0.4057% | -223.7% |  |
| 2020-03-09 | OIS@2004-01-02 | OIS | -0.00853 | -47.4% | 0.4040% | 222.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.27 | 0.06 | 0.02 |

## Trials

Trials in this window, every evaluation counted: **66,705**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
