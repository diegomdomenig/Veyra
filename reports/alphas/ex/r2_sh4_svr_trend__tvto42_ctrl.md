# r2_sh4_svr_trend__tvto42_ctrl

SH4: a stock acquiring short sellers underperforms; raw = -T, T = the mean of the daily FINRA logit short ratio q* (minus its daily median over members) over the last s sessions against the mean of the l sessions before them, in units of their sd / sqrt s (sd floored at its 20th percentile across members), clipped to +-5; (s, l) = (21, 126) unless stated; FINRA files and bars through t-1; Control: (42, 168), T of ln(TV / sh), the off-exchange turnover trend (the volume part of ln sto, no shorting).

Family SH, catalogue idea SH4; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **-0.41** |
| Sharpe, gross, unsmoothed | -0.41 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | -0.45 / -0.44 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | -0.38 / -0.39 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -14% / 12% / 31% |
| rank IC (1 session ahead), mean | -0.0007 |
| IC information ratio, annualised | -0.32 |
| IC t-stat (Newey-West, 10 lags) | -0.99 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0007 / -0.99 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.32 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | -0.44 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.99 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.02 |
| Sharpe, net, traded one session later | -0.98 |
| Sharpe, net of the cost model ($100M) | -1.51 |
| annual return, net of 5 bps | -1.51% |
| daily turnover | 4.6% |
| cost-model cost a year | 1.39% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.17% / -0.52% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 92% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.85.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.41 | -0.42 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | -0.41 | -0.42 |
| residual Sharpe after momentum and reversal | -0.45 | -0.46 |
| Sharpe, gross, returns clipped at ±30% | -0.38 | -0.34 |
| rank IC x 100 | -0.07 | 0.04 |
| IC t-stat | -0.99 | 0.50 |
| P&L t-stat, gross, unsmoothed | -1.32 | -1.34 |
| Sharpe, gross, best-net half-life | -0.44 | -0.46 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.99 | -0.95 |
| best-net half-life | 5 | 5 |
| style R² | 0.37 | 0.28 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | -0.41 | **-0.45** | 0.07 | -0.03 | 0.05 |
| unsmoothed (h0) | -0.41 | -0.44 | 0.07 | -0.03 | 0.05 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.05 | 0.02 | 0.31 | -0.03 | 0.03 | 0.02 | 0.28 | 0.05 | 0.20 | -0.43 | -0.20 | -0.21 | -0.31 | -0.24 | 0.19 | 0.37 | -0.73 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.23 | -0.41 | -1.92% | 1.03% | 8.2% |
| 2 | -1.02 | -0.41 | -1.58% | 0.70% | 5.6% |
| 5 | -0.99 | -0.44 | -1.51% | 0.59% | 4.6% |
| 10 | -1.01 | -0.51 | -1.54% | 0.51% | 4.0% |
| 20 | -1.06 | -0.61 | -1.63% | 0.44% | 3.5% |
| 40 | -1.15 | -0.74 | -1.81% | 0.39% | 3.1% |
| 60 | -1.22 | -0.83 | -1.98% | 0.38% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.07 | -0.08 | -0.09 | -0.11 | -0.11 | -0.11 | -0.12 | -0.11 | -0.12 | -0.12 | -0.14 | -0.15 | -0.15 | -0.16 | -0.17 | -0.18 | -0.18 | -0.18 | -0.19 | -0.20 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.25 | -0.64 | -1.48 | -0.74 | -1.85 | -0.69 | -1.44 |
| 2013 | -0.05 | 0.25 | -0.73 | 0.25 | -1.07 | 0.21 | -0.65 |
| 2014 | -0.07 | 0.23 | -0.49 | 0.23 | -0.74 | 0.14 | -0.51 |
| 2015 | -0.14 | -0.39 | -1.16 | -0.55 | -1.59 | -0.26 | -0.92 |
| 2016 | -0.08 | -1.67 | -2.37 | -1.43 | -2.38 | -2.03 | -2.65 |
| 2017 | -0.05 | -1.06 | -1.94 | -0.92 | -2.10 | -1.22 | -2.02 |
| 2018 | 0.28 | 0.75 | 0.01 | 0.74 | -0.26 | 0.78 | 0.14 |
| 2019 | -0.11 | -0.19 | -1.02 | -0.24 | -1.36 | -0.02 | -0.75 |
| 2020 | 0.28 | 0.07 | -0.31 | 0.07 | -0.41 | -0.06 | -0.40 |
| 2021 | -0.54 | -1.34 | -1.74 | -1.41 | -1.92 | -1.24 | -1.59 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe -0.41

- Top 1% of name-days: -14% of the gross P&L (12% of the absolute contributions); top 10 names: 31%.
- Returns clipped at ±30%: gross Sharpe -0.38 (return a year -0.58% against -0.63%).
- Against the market: long side -0.12% a year (Sharpe -0.12), short side -0.53% (Sharpe -0.67; positive = its names lagged the market); long share 19%. Raw: long 7.75%, short -8.38%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -41% | 0.26% | 0.20 | 0.34 |
| mid | 86% | -0.54% | -0.59 | 0.34 |
| high | 55% | -0.35% | -0.39 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.040% | 6.4% | 2285 |
| APA@2004-01-02 | APA | -0.034% | 5.4% | 2496 |
| MGNX@2013-10-10 | MGNX | -0.034% | 5.4% | 1742 |
| QDEL@2004-01-02 | QDEL | -0.031% | 5.0% | 2491 |
| KMRT@2004-01-02 | SHLD | -0.030% | 4.8% | 1490 |
| AMHC@2004-01-02 | TVTY | 0.030% | -4.7% | 2490 |
| CWEI@2004-01-02 |  | -0.029% | 4.6% | 1311 |
| ICPT@2012-10-11 | ICPT | -0.028% | 4.4% | 2014 |
| KRA@2009-12-17 | KRA | -0.027% | 4.3% | 2492 |
| STMP@2004-01-02 |  | 0.027% | -4.3% | 2447 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00090 | 281.1% | -0.2544% | 4.1% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00077 | 295.4% | -0.2276% | 3.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00131 | 130.4% | -0.1707% | 2.7% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00129 | 119.6% | -0.1538% | 2.4% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00081 | 172.2% | -0.1400% | 2.2% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00080 | 168.1% | 0.1344% | -2.1% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00109 | 121.7% | -0.1324% | 2.1% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00115 | 112.4% | 0.1295% | -2.1% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00065 | 193.5% | -0.1260% | 2.0% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00082 | 151.2% | 0.1235% | -2.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.41

- Top 1% of name-days: 2% of the gross P&L (12% of the absolute contributions); top 10 names: 30%.
- Returns clipped at ±30%: gross Sharpe -0.39 (return a year -0.59% against -0.64%).
- Against the market: long side -0.11% a year (Sharpe -0.10), short side -0.56% (Sharpe -0.70; positive = its names lagged the market); long share 16%. Raw: long 7.77%, short -8.41%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -33% | 0.21% | 0.17 | 0.33 |
| mid | 80% | -0.51% | -0.56 | 0.34 |
| high | 54% | -0.34% | -0.39 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.039% | 6.1% | 2285 |
| MGNX@2013-10-10 | MGNX | -0.037% | 5.7% | 1742 |
| APA@2004-01-02 | APA | -0.035% | 5.5% | 2496 |
| AMHC@2004-01-02 | TVTY | 0.031% | -4.8% | 2490 |
| OMI@2004-01-02 | OMI | 0.030% | -4.6% | 2367 |
| CWEI@2004-01-02 |  | -0.030% | 4.6% | 1311 |
| ICPT@2012-10-11 | ICPT | -0.029% | 4.6% | 2014 |
| KMRT@2004-01-02 | SHLD | -0.029% | 4.5% | 1490 |
| QDEL@2004-01-02 | QDEL | -0.029% | 4.5% | 2491 |
| KRA@2009-12-17 | KRA | -0.027% | 4.2% | 2492 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00098 | 281.1% | -0.2747% | 4.3% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00077 | 295.4% | -0.2283% | 3.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00132 | 130.4% | -0.1719% | 2.7% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00125 | 119.6% | -0.1501% | 2.3% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00112 | 121.7% | -0.1365% | 2.1% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00090 | 151.2% | 0.1355% | -2.1% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00076 | 172.2% | -0.1317% | 2.0% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00067 | 193.5% | -0.1290% | 2.0% |  |
| 2016-06-27 | HTWR@2009-02-25 | HTWR | 0.00126 | 92.8% | 0.1170% | -1.8% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00103 | 112.4% | 0.1156% | -1.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.25 | 0.00 | 0.08 |

## Trials

Trials in this window, every evaluation counted: **60,860**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
