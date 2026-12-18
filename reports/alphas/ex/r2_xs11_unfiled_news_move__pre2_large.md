# r2_xs11_unfiled_news_move__pre2_large

As __pre2, large half only.

Family XS, catalogue idea XS11; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.69** |
| Sharpe, gross, unsmoothed | 0.32 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.67 / 0.26 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.64 / 0.30 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 91% / 34% / 37% |
| rank IC (1 session ahead), mean | 0.0007 |
| IC information ratio, annualised | 0.52 |
| IC t-stat (Newey-West, 10 lags) | 1.42 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0062 / 1.41 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.00 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.69 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.44 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.44 |
| Sharpe, net, traded one session later | 0.42 |
| Sharpe, net of the cost model ($100M) | 0.17 |
| annual return, net of 5 bps | 1.73% |
| daily turnover | 6.0% |
| cost-model cost a year | 1.80% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.01% / 1.72% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 69% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.86.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.69 | 0.91 |
| best-gross half-life | 20 | 20 |
| Sharpe, gross, unsmoothed | 0.32 | 0.57 |
| residual Sharpe after momentum and reversal | 0.67 | 0.86 |
| Sharpe, gross, returns clipped at ±30% | 0.64 | 0.87 |
| rank IC x 100 | 0.07 | 0.10 |
| IC t-stat | 1.42 | 2.00 |
| P&L t-stat, gross, unsmoothed | 1.00 | 1.89 |
| Sharpe, gross, best-net half-life | 0.69 | 0.91 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.44 | 0.71 |
| best-net half-life | 20 | 20 |
| style R² | 0.02 | 0.03 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.69 | **0.67** | -0.08 | 0.08 | 0.01 |
| unsmoothed (h0) | 0.32 | 0.26 | -0.02 | 0.13 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.09 | 0.08 | 0.06 | -0.05 | 0.02 | -0.01 | -0.08 | -0.07 | -0.05 | -0.05 | 0.01 | 0.05 | 0.01 | 0.06 | -0.01 | 0.02 | 0.43 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.42 | 0.32 | -2.75% | 4.65% | 36.9% |
| 2 | 0.02 | 0.48 | 0.10% | 2.70% | 21.4% |
| 5 | 0.21 | 0.57 | 1.17% | 1.83% | 14.5% |
| 10 | 0.30 | 0.60 | 1.46% | 1.23% | 9.8% |
| 20 | 0.44 | 0.69 | 1.73% | 0.76% | 6.0% |
| 40 | 0.39 | 0.63 | 1.37% | 0.56% | 4.4% |
| 60 | 0.22 | 0.45 | 0.69% | 0.46% | 3.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.07 | 0.07 | 0.10 | 0.07 | 0.07 | 0.04 | 0.09 | 0.05 | 0.01 | 0.04 | 0.06 | 0.02 | -0.05 | 0.06 | 0.09 | 0.06 | -0.03 | -0.02 | -0.02 | -0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.01 | 0.19 | -0.10 | -0.04 | -0.86 | 0.19 | -0.10 |
| 2013 | -0.05 | 1.33 | 0.98 | 0.40 | -0.56 | 1.33 | 0.98 |
| 2014 | 0.08 | 0.77 | 0.38 | 0.48 | -0.40 | 0.77 | 0.38 |
| 2015 | 0.37 | 0.34 | -0.00 | 1.82 | 1.03 | 0.34 | -0.00 |
| 2016 | 0.36 | 2.68 | 2.40 | 3.09 | 2.35 | 2.68 | 2.40 |
| 2017 | -0.15 | -0.58 | -0.94 | -2.15 | -2.96 | -0.58 | -0.94 |
| 2018 | 0.08 | 1.87 | 1.66 | -0.54 | -1.25 | 1.87 | 1.66 |
| 2019 | -0.14 | 1.50 | 1.30 | 1.14 | 0.57 | 1.50 | 1.30 |
| 2020 | 0.01 | 0.41 | 0.25 | 0.15 | -0.28 | 0.41 | 0.25 |
| 2021 | -0.10 | -1.30 | -1.56 | -1.01 | -1.75 | -1.30 | -1.56 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.69

- Top 1% of name-days: 91% of the gross P&L (34% of the absolute contributions); top 10 names: 37%.
- Returns clipped at ±30%: gross Sharpe 0.64 (return a year 2.44% against 2.73%).
- Against the market: long side 1.01% a year (Sharpe 0.29), short side 1.72% (Sharpe 0.47; positive = its names lagged the market); long share 37%. Raw: long 8.40%, short -5.67%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 31% | 0.84% | 0.63 | 0.07 |
| mid | -21% | -0.56% | -0.21 | 0.23 |
| high | 90% | 2.45% | 0.84 | 0.68 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GERN@2004-01-02 | GERN | 0.475% | 17.4% | 16 |
| ACB@2018-10-23 | ACB | -0.343% | -12.6% | 42 |
| FCAU@2014-10-13 | STLA | -0.289% | -10.6% | 1323 |
| VRX@2004-01-02 | BHC | 0.250% | 9.2% | 2130 |
| ONXX@2004-01-02 |  | 0.245% | 9.0% | 462 |
| KRNT@2015-04-02 | KRNT | 0.243% | 8.9% | 375 |
| DISH@2004-01-02 | DISH | 0.242% | 8.8% | 2338 |
| PFE@2004-01-02 | PFE | -0.232% | -8.5% | 2438 |
| DXCM@2005-04-14 | DXCM | 0.212% | 7.8% | 982 |
| TXT@2004-01-02 | TXT | 0.193% | 7.1% | 1916 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-09-23 | ACB@2018-10-23 | ACB | 0.12159 | -29.4% | -3.5714% | -13.1% |  |
| 2018-09-27 | GERN@2004-01-02 | GERN | -0.04884 | -62.9% | 3.0732% | 11.3% |  |
| 2020-09-22 | ACB@2018-10-23 | ACB | 0.12416 | 15.8% | 1.9646% | 7.2% |  |
| 2012-06-21 | ONXX@2004-01-02 | ONXX | 0.04070 | 43.1% | 1.7529% | 6.4% |  |
| 2018-01-17 | JUNO@2014-12-19 | JUNO | 0.02213 | 51.9% | 1.1475% | 4.2% |  |
| 2018-09-28 | GERN@2004-01-02 | GERN | -0.04530 | -23.8% | 1.0785% | 4.0% |  |
| 2019-11-07 | DXCM@2005-04-14 | DXCM | 0.03959 | 27.2% | 1.0751% | 3.9% |  |
| 2020-03-24 | AER@2006-11-21 | AER | 0.02843 | 33.8% | 0.9621% | 3.5% |  |
| 2020-02-20 | ET@2004-01-02 | ETFC | 0.04242 | 21.8% | 0.9252% | 3.4% |  |
| 2021-03-11 | HEXO@2019-01-23 | HEXO | -0.08181 | 11.2% | -0.9184% | -3.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.32

- Top 1% of name-days: 62% of the gross P&L (12% of the absolute contributions); top 10 names: 24%.
- Returns clipped at ±30%: gross Sharpe 0.30 (return a year 1.93% against 2.05%).
- Against the market: long side 1.29% a year (Sharpe 0.24), short side 0.67% (Sharpe 0.13; positive = its names lagged the market); long share 66%. Raw: long 4.47%, short -2.41%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 24% | 0.50% | 0.20 | 0.04 |
| mid | -41% | -0.85% | -0.24 | 0.13 |
| high | 117% | 2.41% | 0.45 | 0.43 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RIMM@2004-01-02 | BB | -0.498% | -24.3% | 225 |
| MRNA@2018-12-07 | MRNA | -0.381% | -18.5% | 96 |
| VRX@2004-01-02 | BHC | 0.367% | 17.9% | 137 |
| ISIS@2004-01-02 | IONS | 0.363% | 17.7% | 77 |
| AGIO@2013-07-24 | AGIO | 0.342% | 16.7% | 20 |
| NEOG@2004-01-02 | NEOG | -0.331% | -16.1% | 9 |
| ONXX@2004-01-02 | ONXX | 0.328% | 16.0% | 20 |
| VRTX@2004-01-02 | VRTX | 0.312% | 15.2% | 134 |
| SSYS@2004-01-02 | SSYS | -0.305% | -14.9% | 109 |
| IPXL@2004-01-02 | IPXL | 0.296% | 14.4% | 19 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-06-21 | ONXX@2004-01-02 | ONXX | 0.07547 | 43.1% | 3.2503% | 15.8% |  |
| 2020-09-23 | ACB@2018-10-23 | ACB | 0.10083 | -29.4% | -2.9616% | -14.4% |  |
| 2018-09-25 | NEOG@2004-01-02 | NEOG | 0.16888 | -15.8% | -2.6642% | -13.0% |  |
| 2015-10-30 | ABBVw@2012-12-10 | ABBV | 0.24920 | 10.1% | 2.5105% | 12.2% |  |
| 2019-06-25 | WPI@2004-01-02 | AGN | 0.08624 | 25.4% | 2.1871% | 10.7% |  |
| 2017-10-06 | SNCR@2006-06-15 | SNCR | 0.05817 | 32.0% | 1.8611% | 9.1% |  |
| 2017-01-30 | RAD@2004-01-02 | RAD | 0.10559 | -17.5% | -1.8436% | -9.0% |  |
| 2017-04-06 | JAZZ@2007-06-01 | JAZZ | -0.19169 | 9.4% | -1.8031% | -8.8% |  |
| 2015-07-24 | BIIB@2004-01-02 | BIIB | 0.08093 | -22.1% | -1.7870% | -8.7% |  |
| 2016-07-28 | N@2007-12-20 | N | 0.09510 | 18.4% | 1.7490% | 8.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.05 | -0.07 | 0.15 |

## Trials

Trials in this window, every evaluation counted: **17,292**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
