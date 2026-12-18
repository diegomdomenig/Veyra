# r2_pm1_resid_mom_beta__w126

T-stat of the residual over 6-1 months (t-126..t-22).

Family PM, catalogue idea PM1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.44** |
| Sharpe, gross, unsmoothed | 0.33 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.34 / 0.05 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.42 / 0.31 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -44% / 14% / 17% |
| rank IC (1 session ahead), mean | 0.0070 |
| IC information ratio, annualised | 1.24 |
| IC t-stat (Newey-West, 10 lags) | 4.03 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0070 / 4.03 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.05 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.44 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.31 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.31 |
| Sharpe, net, traded one session later | 0.31 |
| Sharpe, net of the cost model ($100M) | 0.18 |
| annual return, net of 5 bps | 1.38% |
| daily turnover | 2.8% |
| cost-model cost a year | 0.94% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.24% / 0.75% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.44 | 0.24 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.33 | 0.12 |
| residual Sharpe after momentum and reversal | 0.34 | 0.55 |
| Sharpe, gross, returns clipped at ±30% | 0.42 | 0.24 |
| rank IC x 100 | 0.70 | 0.83 |
| IC t-stat | 4.03 | 3.73 |
| P&L t-stat, gross, unsmoothed | 1.05 | 0.39 |
| Sharpe, gross, best-net half-life | 0.44 | 0.24 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.31 | 0.14 |
| best-net half-life | 60 | 60 |
| style R² | 0.90 | 0.87 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.44 | **0.34** | 0.96 | -0.01 | 0.94 |
| unsmoothed (h0) | 0.33 | 0.05 | 0.78 | -0.05 | 0.81 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.14 | 0.18 | 0.01 | -0.03 | -0.00 | 0.92 | -0.01 | 0.37 | 0.19 | -0.36 | -0.37 | -0.29 | -0.29 | 0.27 | 0.90 | 0.18 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.18 | 0.33 | -0.72% | 1.76% | 14.0% |
| 2 | 0.09 | 0.36 | 0.35% | 0.82% | 6.5% |
| 5 | 0.15 | 0.36 | 0.62% | 0.58% | 4.6% |
| 10 | 0.19 | 0.37 | 0.76% | 0.48% | 3.8% |
| 20 | 0.22 | 0.38 | 0.93% | 0.41% | 3.2% |
| 40 | 0.27 | 0.41 | 1.18% | 0.36% | 2.9% |
| 60 | 0.31 | 0.44 | 1.38% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.70 | 0.69 | 0.71 | 0.69 | 0.69 | 0.68 | 0.69 | 0.70 | 0.70 | 0.69 | 0.68 | 0.66 | 0.64 | 0.64 | 0.64 | 0.65 | 0.65 | 0.65 | 0.66 | 0.67 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.27 | 0.45 | 0.27 | -0.17 | -0.88 | 0.45 | 0.27 |
| 2013 | 0.63 | 0.67 | 0.46 | 0.57 | -0.23 | 0.67 | 0.46 |
| 2014 | 0.50 | 0.01 | -0.21 | 0.47 | -0.24 | 0.01 | -0.21 |
| 2015 | 1.69 | 1.31 | 1.19 | 1.24 | 0.82 | 1.31 | 1.19 |
| 2016 | 0.19 | -1.33 | -1.48 | -0.79 | -1.46 | -1.33 | -1.48 |
| 2017 | 0.77 | 0.80 | 0.64 | 0.77 | 0.17 | 0.80 | 0.64 |
| 2018 | 1.20 | 0.98 | 0.83 | 1.38 | 0.80 | 0.98 | 0.83 |
| 2019 | 0.23 | -0.19 | -0.32 | -0.46 | -1.00 | -0.19 | -0.32 |
| 2020 | 0.87 | 0.55 | 0.46 | 0.18 | -0.13 | 0.55 | 0.46 |
| 2021 | 0.68 | 1.13 | 0.99 | 0.25 | -0.26 | 1.13 | 0.99 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.44

- Top 1% of name-days: -44% of the gross P&L (14% of the absolute contributions); top 10 names: 17%.
- Returns clipped at ±30%: gross Sharpe 0.42 (return a year 1.88% against 1.98%).
- Against the market: long side 1.24% a year (Sharpe 0.49), short side 0.75% (Sharpe 0.35; positive = its names lagged the market); long share 62%. Raw: long 9.10%, short -7.12%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 13% | 0.26% | 0.19 | 0.32 |
| mid | 59% | 1.17% | 0.62 | 0.35 |
| high | 28% | 0.55% | 0.29 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AXSM@2015-11-19 | AXSM | 0.047% | 2.4% | 695 |
| ENPH@2012-03-30 | ENPH | 0.045% | 2.3% | 989 |
| PCYC@2004-01-02 |  | 0.044% | 2.2% | 857 |
| INHX@2004-06-04 |  | 0.042% | 2.1% | 40 |
| NVDA@2004-01-02 | NVDA | 0.042% | 2.1% | 2517 |
| BVSN@2004-01-02 | BVSN | -0.039% | -2.0% | 231 |
| AEGR@2010-10-22 | AEGR | 0.038% | 1.9% | 817 |
| TNDM@2013-11-14 | TNDM | 0.038% | 1.9% | 903 |
| IMMU@2004-01-02 |  | 0.038% | 1.9% | 926 |
| BCEI@2011-12-15 |  | 0.035% | 1.8% | 1590 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00288 | 140.1% | 0.4040% | 2.0% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00124 | 199.7% | 0.2476% | 1.3% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00106 | 230.9% | -0.2443% | -1.2% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00156 | 145.0% | 0.2258% | 1.1% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00250 | -81.2% | -0.2029% | -1.0% | yes |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00090 | 171.6% | -0.1552% | -0.8% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00102 | 130.0% | -0.1321% | -0.7% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00134 | 97.6% | -0.1310% | -0.7% |  |
| 2020-08-19 | MNTA@2004-06-22 | MNTA | 0.00189 | 69.2% | 0.1308% | 0.7% |  |
| 2019-09-12 | AAVL@2014-07-31 | ADVM | 0.00259 | -50.3% | -0.1306% | -0.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.33

- Top 1% of name-days: -91% of the gross P&L (13% of the absolute contributions); top 10 names: 21%.
- Returns clipped at ±30%: gross Sharpe 0.31 (return a year 1.24% against 1.29%).
- Against the market: long side 0.85% a year (Sharpe 0.39), short side 0.45% (Sharpe 0.23; positive = its names lagged the market); long share 65%. Raw: long 8.71%, short -7.42%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 14% | 0.17% | 0.14 | 0.32 |
| mid | 54% | 0.69% | 0.42 | 0.34 |
| high | 33% | 0.42% | 0.25 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.048% | 3.7% | 2285 |
| LL@2007-11-09 | LL | 0.035% | 2.7% | 2075 |
| AEGR@2010-10-22 | AEGR | 0.035% | 2.7% | 817 |
| PBYI@2012-10-19 | PBYI | -0.034% | -2.7% | 1951 |
| NVDA@2004-01-02 | NVDA | 0.034% | 2.7% | 2517 |
| IMMU@2004-01-02 |  | 0.030% | 2.4% | 926 |
| TCK@2006-06-29 | TECK | 0.030% | 2.4% | 2434 |
| ENPH@2012-03-30 | ENPH | 0.030% | 2.3% | 989 |
| PCYC@2004-01-02 |  | 0.030% | 2.3% | 857 |
| INHX@2004-06-04 |  | 0.029% | 2.3% | 40 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00200 | 140.1% | 0.2797% | 2.2% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00091 | 295.4% | -0.2694% | -2.1% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00139 | 171.6% | -0.2386% | -1.9% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00111 | 199.7% | 0.2211% | 1.7% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00136 | 130.0% | -0.1770% | -1.4% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00120 | 146.0% | -0.1757% | -1.4% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00176 | -81.2% | -0.1427% | -1.1% | yes |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00084 | 145.0% | 0.1213% | 0.9% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00115 | 103.9% | 0.1192% | 0.9% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00121 | 98.0% | 0.1189% | 0.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.57 | 0.69 | 0.91 |

## Trials

Trials in this window, every evaluation counted: **8,500**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
