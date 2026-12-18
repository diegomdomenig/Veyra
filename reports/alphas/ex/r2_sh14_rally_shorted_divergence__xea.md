# r2_sh14_rally_shorted_divergence__xea

SH14: a month-long rise with shorting rising into it reverses, one with shorting falling stands; raw = -up * T, up = max(RR_s / (sigma_63 sqrt s), 0) with RR_s the industry-relative (leave-one-out SIC2) log return over s sessions, T = SH4's trend of the daily FINRA logit short ratio q* (mean over the s sessions against the mean of the l sessions before, in units of their sd / sqrt s, clipped to +-5); 0 where RR_s <= 0; (s, l) = (21, 126) unless stated; FINRA files and bars through t-1; (21, 126), names with an earnings release on t-21 .. t out (no position; XS19: around releases off-exchange shorting behaves like buying, and the 21-session trend window then holds one).

Family SH, catalogue idea SH14; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.78** |
| Sharpe, gross, unsmoothed | 0.48 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.66 / 0.37 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.89 / 0.55 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 52% / 14% / 8% |
| rank IC (1 session ahead), mean | 0.0011 |
| IC information ratio, annualised | 0.57 |
| IC t-stat (Newey-West, 10 lags) | 1.87 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 49% |
| event IC (scored names only), mean / t-stat | 0.0005 / 0.63 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.48 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.50 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.18 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.14 |
| Sharpe, net, traded one session later | -0.15 |
| Sharpe, net of the cost model ($100M) | -0.89 |
| annual return, net of 5 bps | -0.22% |
| daily turnover | 4.5% |
| cost-model cost a year | 1.42% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.06% / 0.57% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 68% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.78 | 0.71 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.48 | 0.44 |
| residual Sharpe after momentum and reversal | 0.66 | 0.59 |
| Sharpe, gross, returns clipped at ±30% | 0.89 | 0.80 |
| rank IC x 100 | 0.11 | 0.09 |
| IC t-stat | 1.87 | 1.48 |
| P&L t-stat, gross, unsmoothed | 1.48 | 1.43 |
| Sharpe, gross, best-net half-life | 0.50 | 0.37 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.18 | -0.21 |
| best-net half-life | 40 | 40 |
| style R² | 0.09 | 0.16 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.78 | **0.66** | 0.01 | 0.05 | 0.02 |
| unsmoothed (h0) | 0.48 | 0.37 | 0.01 | 0.06 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.11 | -0.07 | 0.05 | 0.02 | -0.04 | 0.10 | -0.07 | -0.14 | -0.13 | 0.08 | 0.03 | 0.06 | 0.01 | 0.04 | 0.02 | 0.09 | -0.22 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.68 | 0.48 | -4.38% | 4.92% | 39.0% |
| 2 | -1.43 | 0.75 | -2.04% | 2.86% | 22.7% |
| 5 | -1.14 | 0.78 | -1.43% | 2.15% | 17.0% |
| 10 | -0.99 | 0.58 | -1.10% | 1.49% | 11.8% |
| 20 | -0.27 | 0.58 | -0.30% | 0.70% | 5.5% |
| 40 | -0.18 | 0.50 | -0.22% | 0.57% | 4.5% |
| 60 | -0.19 | 0.42 | -0.23% | 0.52% | 4.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.11 | 0.09 | 0.14 | 0.20 | 0.16 | 0.17 | 0.19 | 0.16 | 0.13 | 0.13 | 0.13 | 0.10 | 0.11 | 0.09 | 0.08 | -0.00 | 0.04 | 0.03 | 0.04 | 0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.06 | 1.43 | -0.81 | 0.83 | -3.37 | 0.85 | 0.03 |
| 2013 | 0.20 | 1.48 | -0.84 | 1.16 | -3.02 | -0.63 | -1.46 |
| 2014 | 0.28 | 1.95 | -0.60 | 1.52 | -2.50 | 1.18 | 0.33 |
| 2015 | -0.12 | 0.34 | -1.71 | 0.63 | -3.03 | -0.85 | -1.50 |
| 2016 | 0.05 | -0.42 | -2.50 | -0.95 | -4.11 | 0.91 | 0.14 |
| 2017 | -0.05 | 0.51 | -1.67 | 2.20 | -1.39 | 1.57 | 0.75 |
| 2018 | 0.14 | 1.94 | -0.07 | 0.53 | -2.61 | 1.13 | 0.43 |
| 2019 | 0.26 | 0.01 | -1.89 | -0.80 | -3.76 | 0.62 | -0.20 |
| 2020 | 0.02 | 0.65 | -0.71 | -0.02 | -2.18 | -0.26 | -0.75 |
| 2021 | 0.29 | 0.61 | -0.95 | 0.86 | -1.93 | 1.22 | 0.67 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.78

- Top 1% of name-days: 52% of the gross P&L (14% of the absolute contributions); top 10 names: 8%.
- Returns clipped at ±30%: gross Sharpe 0.89 (return a year 1.07% against 0.97%).
- Against the market: long side -0.28% a year (Sharpe -0.18), short side 1.27% (Sharpe 0.75; positive = its names lagged the market); long share -28%. Raw: long 7.57%, short -6.60%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 0% | 0.00% | 0.00 | 0.32 |
| mid | 50% | 0.48% | 0.61 | 0.34 |
| high | 50% | 0.49% | 0.67 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PLT@2004-01-02 | POLY | 0.045% | 4.7% | 2193 |
| PTCT@2013-06-20 | PTCT | 0.043% | 4.4% | 1464 |
| APA@2004-01-02 | APA | -0.036% | -3.7% | 2026 |
| CLR@2007-05-15 | CLR | -0.035% | -3.6% | 2037 |
| ERI@2014-09-22 | CZR | 0.035% | 3.6% | 934 |
| KORS@2011-12-15 | CPRI | 0.035% | 3.6% | 1912 |
| URBN@2004-01-02 | URBN | -0.035% | -3.6% | 2046 |
| CDIS@2004-01-02 | HLX | 0.032% | 3.3% | 1556 |
| GME@2004-01-02 | GME | -0.032% | -3.3% | 1868 |
| AGIO@2013-07-24 | AGIO | 0.029% | 3.0% | 1494 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00169 | 193.5% | -0.3275% | -3.4% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00083 | 295.4% | -0.2458% | -2.5% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00200 | 120.1% | -0.2407% | -2.5% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00096 | 168.1% | -0.1619% | -1.7% |  |
| 2018-05-23 | CARA@2014-01-31 | CARA | 0.00362 | 42.8% | 0.1549% | 1.6% |  |
| 2015-11-16 | CLVS@2011-11-16 | CLVS | 0.00222 | -69.6% | -0.1542% | -1.6% |  |
| 2020-06-01 | MYOV@2016-10-27 | MYOV | 0.00385 | 38.2% | 0.1471% | 1.5% |  |
| 2018-08-24 | HIBB@2004-01-02 | HIBB | 0.00482 | -30.2% | -0.1455% | -1.5% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00124 | 112.4% | 0.1396% | 1.4% |  |
| 2013-09-25 | MAKO@2008-02-14 | MAKO | 0.00160 | 82.2% | 0.1317% | 1.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.48

- Top 1% of name-days: 58% of the gross P&L (17% of the absolute contributions); top 10 names: 14%.
- Returns clipped at ±30%: gross Sharpe 0.55 (return a year 0.85% against 0.79%).
- Against the market: long side -0.99% a year (Sharpe -0.50), short side 1.79% (Sharpe 0.82; positive = its names lagged the market); long share -124%. Raw: long 6.87%, short -6.08%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -42% | -0.33% | -0.30 | 0.32 |
| mid | 86% | 0.68% | 0.68 | 0.34 |
| high | 56% | 0.44% | 0.49 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PLT@2004-01-02 | POLY | 0.068% | 8.7% | 1923 |
| DXPE@2004-01-02 | DXPE | 0.058% | 7.3% | 1425 |
| KRNT@2015-04-02 | KRNT | -0.055% | -7.0% | 596 |
| SLDB@2018-01-26 | SLDB | -0.054% | -6.9% | 121 |
| HQY@2014-07-31 | HQY | 0.054% | 6.9% | 1035 |
| URBN@2004-01-02 | URBN | -0.049% | -6.3% | 1642 |
| WOR@2004-01-02 | WOR | -0.048% | -6.2% | 1631 |
| FTCH@2018-09-21 | FTCH | 0.046% | 5.9% | 554 |
| SWIR@2004-01-02 | SWIR | 0.046% | 5.8% | 1873 |
| SPAQ@2018-10-02 | FSR | 0.045% | 5.7% | 237 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00175 | 230.9% | -0.4038% | -5.1% |  |
| 2019-11-12 | SLDB@2018-01-26 | SLDB | 0.00449 | -74.4% | -0.3338% | -4.2% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00164 | 193.5% | -0.3169% | -4.0% |  |
| 2019-08-14 | MYGN@2004-01-02 | MYGN | 0.00660 | -42.8% | -0.2822% | -3.6% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00090 | 295.4% | -0.2647% | -3.4% |  |
| 2020-05-13 | UNFI@2004-01-02 | UNFI | 0.00563 | 45.6% | 0.2568% | 3.3% |  |
| 2018-08-20 | LCI@2004-01-02 | LCI | 0.00402 | -60.4% | -0.2429% | -3.1% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00206 | 114.4% | 0.2358% | 3.0% |  |
| 2019-11-08 | ANAB@2017-01-26 | ANAB | 0.00320 | -71.8% | -0.2297% | -2.9% |  |
| 2014-08-08 | TKMR@2010-11-15 | TKMR | 0.00495 | 45.1% | 0.2233% | 2.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.07 | 0.08 | 0.20 |

## Trials

Trials in this window, every evaluation counted: **52,698**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
