# r2_lc11_passenger_rev__both_thr0

As both, any co-named company that moved more than the passenger (no threshold): the dense borrowed move.

Family LC, catalogue idea LC11; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.32** |
| Sharpe, gross, unsmoothed | 0.04 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.16 / -0.00 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.33 / 0.07 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 144% / 39% / -26% |
| rank IC (1 session ahead), mean | 0.0010 |
| IC information ratio, annualised | 0.15 |
| IC t-stat (Newey-West, 10 lags) | 0.44 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | 0.0072 / 1.27 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.14 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.25 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.95 |
| Sharpe, net of 5 bps/side, best-gross half-life | -2.63 |
| Sharpe, net, traded one session later | -0.88 |
| Sharpe, net of the cost model ($100M) | -2.00 |
| annual return, net of 5 bps | -1.70% |
| daily turnover | 7.9% |
| cost-model cost a year | 2.92% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.08% / -0.34% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.32 | 0.44 |
| best-gross half-life | 2 | 5 |
| Sharpe, gross, unsmoothed | 0.04 | -0.05 |
| residual Sharpe after momentum and reversal | 0.16 | 0.20 |
| Sharpe, gross, returns clipped at ±30% | 0.33 | 0.45 |
| rank IC x 100 | 0.10 | -0.10 |
| IC t-stat | 0.44 | -0.57 |
| P&L t-stat, gross, unsmoothed | 0.14 | -0.14 |
| Sharpe, gross, best-net half-life | -0.25 | -0.14 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.95 | -0.69 |
| best-net half-life | 60 | 60 |
| style R² | 0.12 | 0.28 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.32 | **0.16** | -0.01 | 0.16 | 0.04 |
| unsmoothed (h0) | 0.04 | -0.00 | -0.04 | 0.09 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.09 | 0.12 | -0.05 | 0.04 | -0.04 | 0.03 | -0.28 | -0.07 | -0.11 | -0.12 | 0.16 | 0.15 | 0.12 | 0.14 | -0.08 | 0.12 | -1.01 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -4.86 | 0.04 | -20.64% | 20.57% | 163.3% |
| 2 | -2.63 | 0.32 | -7.58% | 8.24% | 65.4% |
| 5 | -1.69 | 0.30 | -3.95% | 4.39% | 34.9% |
| 10 | -1.23 | 0.21 | -2.52% | 2.70% | 21.4% |
| 20 | -1.09 | -0.01 | -1.99% | 1.72% | 13.6% |
| 40 | -1.03 | -0.22 | -1.81% | 1.18% | 9.4% |
| 60 | -0.95 | -0.25 | -1.70% | 1.00% | 7.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.10 | -0.02 | -0.38 | -0.03 | 0.21 | -0.10 | 0.16 | -0.08 | 0.04 | 0.28 | -0.05 | -0.14 | -0.18 | 0.14 | 0.06 | -0.03 | 0.18 | 0.03 | -0.22 | -0.21 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 1.32 | 1.19 | -2.24 | -0.54 | -5.90 | 3.44 | 2.66 |
| 2013 | -1.42 | 0.51 | -3.01 | 0.56 | -5.05 | 0.57 | -0.25 |
| 2014 | -0.56 | 0.18 | -4.53 | 0.68 | -7.15 | 0.43 | -0.46 |
| 2015 | -0.71 | -0.11 | -3.85 | -0.74 | -6.03 | -1.18 | -1.86 |
| 2016 | 0.63 | -1.13 | -4.83 | -0.02 | -6.04 | -0.67 | -1.48 |
| 2017 | 1.31 | 1.83 | -1.50 | 1.15 | -4.39 | 0.98 | 0.24 |
| 2018 | 0.29 | 0.25 | -2.85 | 0.43 | -4.95 | -0.73 | -1.48 |
| 2019 | -0.50 | 0.82 | -2.35 | 0.25 | -5.09 | 0.63 | -0.19 |
| 2020 | 0.29 | 0.26 | -1.80 | -0.83 | -4.41 | -1.39 | -1.99 |
| 2021 | 0.35 | -0.25 | -2.21 | 0.15 | -3.21 | -2.30 | -2.85 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.32

- Top 1% of name-days: 144% of the gross P&L (39% of the absolute contributions); top 10 names: -26%.
- Returns clipped at ±30%: gross Sharpe 0.33 (return a year 0.93% against 0.91%).
- Against the market: long side 0.43% a year (Sharpe 0.18), short side 0.52% (Sharpe 0.20; positive = its names lagged the market); long share 45%. Raw: long 8.25%, short -7.34%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -41% | -0.37% | -0.25 | 0.20 |
| mid | 39% | 0.35% | 0.21 | 0.25 |
| high | 102% | 0.93% | 0.39 | 0.55 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | -0.199% | -21.9% | 985 |
| SAVE@2011-05-26 | SAVE | 0.197% | 21.7% | 2412 |
| WDC@2004-01-02 | WDC | -0.144% | -15.8% | 2517 |
| ACB@2018-10-23 | ACB | 0.123% | 13.5% | 337 |
| DALw@2007-04-26 | DAL | -0.108% | -11.9% | 2517 |
| QCOM@2004-01-02 | QCOM | -0.107% | -11.7% | 2517 |
| PENN@2004-01-02 | PENN | 0.106% | 11.7% | 2517 |
| BLNK@2018-02-14 | BLNK | -0.106% | -11.7% | 336 |
| MAT@2004-01-02 | MAT | -0.102% | -11.3% | 2517 |
| CMCSA@2004-01-02 | CMCSA | 0.101% | 11.2% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-02-11 | ACB@2018-10-23 | ACB | -0.03721 | -23.5% | 0.8752% | 9.6% |  |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | 0.01163 | 74.1% | 0.8622% | 9.5% |  |
| 2012-04-19 | MLNX@2007-02-08 | MLNX | -0.01637 | 52.1% | -0.8533% | -9.4% |  |
| 2020-11-06 | TLRY@2018-07-19 | TLRY | 0.03590 | 23.1% | 0.8310% | 9.2% |  |
| 2020-11-05 | TLRY@2018-07-19 | TLRY | 0.02518 | 30.3% | 0.7637% | 8.4% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00732 | 96.0% | -0.7027% | -7.7% |  |
| 2021-02-10 | ACB@2018-10-23 | ACB | -0.02978 | 21.2% | -0.6315% | -7.0% |  |
| 2020-06-25 | RAD@2004-01-02 | RAD | 0.02364 | 26.6% | 0.6281% | 6.9% |  |
| 2021-02-11 | CRON@2018-02-27 | CRON | -0.02853 | -21.9% | 0.6239% | 6.9% |  |
| 2013-10-31 | ARIA@2004-01-02 | ARIA | -0.01400 | -44.4% | 0.6221% | 6.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.04

- Top 1% of name-days: 196% of the gross P&L (51% of the absolute contributions); top 10 names: -148%.
- Returns clipped at ±30%: gross Sharpe 0.07 (return a year 0.30% against 0.19%).
- Against the market: long side 0.59% a year (Sharpe 0.17), short side -0.32% (Sharpe -0.09; positive = its names lagged the market); long share 217%. Raw: long 8.39%, short -8.21%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -409% | -0.77% | -0.35 | 0.22 |
| mid | 188% | 0.35% | 0.13 | 0.25 |
| high | 322% | 0.61% | 0.18 | 0.53 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MGG@2004-01-02 | MGM | -0.289% | -152.8% | 2517 |
| NVAX@2004-01-02 | NVAX | -0.262% | -138.5% | 985 |
| NFLX@2004-01-02 | NFLX | 0.217% | 115.0% | 2517 |
| WYNN@2004-01-02 | WYNN | -0.211% | -111.8% | 2517 |
| FRO@2004-01-02 | FRO | -0.208% | -110.4% | 926 |
| IHP@2004-01-02 | DIN | -0.205% | -108.4% | 2517 |
| ESPR@2013-06-26 | ESPR | 0.172% | 90.9% | 1762 |
| MSFT@2004-01-02 | MSFT | 0.170% | 90.0% | 2517 |
| CGC@2018-05-24 | CGC | 0.168% | 89.0% | 652 |
| CMCSA@2004-01-02 | CMCSA | 0.168% | 88.9% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-04-19 | MLNX@2007-02-08 | MLNX | -0.03481 | 52.1% | -1.8140% | -96.1% |  |
| 2020-03-18 | IHP@2004-01-02 | DIN | 0.04064 | -44.2% | -1.7968% | -95.2% |  |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | 0.02222 | 74.1% | 1.6474% | 87.3% |  |
| 2021-02-11 | APHA@2018-11-02 | APHA | -0.03760 | -35.8% | 1.3469% | 71.4% |  |
| 2015-01-12 | TKMR@2010-11-15 | TKMR | 0.02213 | 57.2% | 1.2659% | 67.1% |  |
| 2020-08-03 | CODX@2017-07-12 | CODX | -0.04203 | 28.3% | -1.1910% | -63.1% |  |
| 2020-06-25 | RAD@2004-01-02 | RAD | 0.04257 | 26.6% | 1.1311% | 60.0% |  |
| 2020-11-05 | TLRY@2018-07-19 | TLRY | 0.03531 | 30.3% | 1.0709% | 56.8% |  |
| 2020-03-09 | WYNN@2004-01-02 | WYNN | 0.08287 | -12.9% | -1.0664% | -56.5% |  |
| 2020-06-18 | ABM@2004-01-02 | ABM | -0.05147 | 20.0% | -1.0284% | -54.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.12 | 0.16 | 0.22 |

## Trials

Trials in this window, every evaluation counted: **14,856**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
