# r2_nw2_news_day_continuation__sign

As main with x = sign(z[k]) (direction of the news day only).

Family NW, catalogue idea NW2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.41** |
| Sharpe, gross, unsmoothed | -0.05 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.38 / 0.20 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.39 / -0.00 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -52% / 21% / 43% |
| rank IC (1 session ahead), mean | 0.0004 |
| IC information ratio, annualised | 0.27 |
| IC t-stat (Newey-West, 10 lags) | 0.84 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0017 / 0.85 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.14 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.41 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.06 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.06 |
| Sharpe, net, traded one session later | -0.04 |
| Sharpe, net of the cost model ($100M) | -0.77 |
| annual return, net of 5 bps | -0.11% |
| daily turnover | 5.0% |
| cost-model cost a year | 1.98% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.26% / 0.50% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.41 | 0.18 |
| best-gross half-life | 60 | 0 |
| Sharpe, gross, unsmoothed | -0.05 | 0.18 |
| residual Sharpe after momentum and reversal | 0.38 | 0.48 |
| Sharpe, gross, returns clipped at ±30% | 0.39 | 0.19 |
| rank IC x 100 | 0.04 | 0.06 |
| IC t-stat | 0.84 | 1.23 |
| P&L t-stat, gross, unsmoothed | -0.14 | 0.58 |
| Sharpe, gross, best-net half-life | 0.41 | 0.16 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.06 | -0.24 |
| best-net half-life | 60 | 60 |
| style R² | 0.15 | 0.17 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.41 | **0.38** | 0.14 | -0.05 | 0.13 |
| unsmoothed (h0) | -0.05 | 0.20 | -0.01 | -0.44 | 0.09 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.13 | -0.18 | -0.06 | 0.09 | -0.05 | -0.06 | 0.31 | 0.07 | 0.11 | 0.15 | -0.14 | -0.11 | -0.05 | -0.01 | 0.08 | 0.15 | -0.14 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.89 | -0.05 | -10.59% | 10.09% | 80.1% |
| 2 | -1.17 | 0.07 | -4.68% | 4.69% | 37.2% |
| 5 | -0.86 | 0.12 | -2.62% | 2.74% | 21.7% |
| 10 | -0.64 | 0.16 | -1.58% | 1.71% | 13.6% |
| 20 | -0.38 | 0.26 | -0.79% | 1.08% | 8.5% |
| 40 | -0.12 | 0.40 | -0.22% | 0.74% | 5.9% |
| 60 | -0.06 | 0.41 | -0.11% | 0.63% | 5.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.04 | 0.05 | -0.02 | 0.00 | 0.00 | 0.04 | 0.08 | 0.06 | -0.03 | 0.01 | 0.00 | -0.03 | -0.01 | 0.00 | -0.01 | 0.04 | 0.05 | 0.04 | 0.05 | 0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.01 | 0.63 | 0.05 | -0.81 | -3.12 | 0.63 | 0.05 |
| 2013 | 0.10 | 0.66 | -0.02 | 0.11 | -2.40 | 0.66 | -0.02 |
| 2014 | -0.18 | 0.56 | -0.01 | -0.66 | -3.23 | 0.56 | -0.01 |
| 2015 | -0.05 | 0.11 | -0.42 | -0.04 | -2.16 | 0.11 | -0.42 |
| 2016 | -0.10 | 0.31 | -0.18 | -1.16 | -2.96 | 0.31 | -0.18 |
| 2017 | 0.17 | 1.91 | 1.43 | 1.56 | -0.54 | 1.91 | 1.43 |
| 2018 | 0.20 | 1.46 | 1.01 | -0.03 | -2.09 | 1.46 | 1.01 |
| 2019 | -0.17 | -0.89 | -1.32 | -1.06 | -2.75 | -0.89 | -1.32 |
| 2020 | 0.29 | -0.59 | -0.96 | 0.82 | -0.38 | -0.59 | -0.96 |
| 2021 | 0.13 | 0.68 | 0.27 | 0.34 | -1.28 | 0.68 | 0.27 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.41

- Top 1% of name-days: -52% of the gross P&L (21% of the absolute contributions); top 10 names: 43%.
- Returns clipped at ±30%: gross Sharpe 0.39 (return a year 0.71% against 0.77%).
- Against the market: long side 0.26% a year (Sharpe 0.14), short side 0.50% (Sharpe 0.27; positive = its names lagged the market); long share 34%. Raw: long 8.13%, short -7.36%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 56% | 0.43% | 0.39 | 0.26 |
| mid | 47% | 0.36% | 0.32 | 0.32 |
| high | -3% | -0.02% | -0.02 | 0.42 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MNK@2013-07-01 | MNK | 0.105% | 13.7% | 1257 |
| VRX@2004-01-02 | BHC | 0.102% | 13.3% | 2517 |
| NVAX@2004-01-02 | NVAX | 0.101% | 13.1% | 945 |
| MRNA@2018-12-07 | MRNA | -0.095% | -12.4% | 489 |
| CMTL@2004-01-02 | CMTL | -0.081% | -10.5% | 2517 |
| AVRO@2018-06-21 | AVRO | -0.075% | -9.7% | 336 |
| IMMU@2004-01-02 |  | 0.070% | 9.1% | 909 |
| ERII@2008-07-02 | ERII | 0.068% | 8.9% | 1300 |
| EROS@2013-11-13 | EROS | 0.068% | 8.8% | 933 |
| SGMO@2004-01-02 | SGMO | 0.065% | 8.4% | 1805 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-11-03 | ERII@2008-07-02 | ERII | -0.04718 | -22.6% | 1.0641% | 13.9% |  |
| 2021-03-02 | AMRS@2010-09-28 | AMRS | 0.02246 | 27.4% | 0.6153% | 8.0% |  |
| 2019-06-14 | ARQL@2004-01-02 | ARQL | -0.01495 | 30.4% | -0.4539% | -5.9% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00152 | 295.4% | -0.4488% | -5.9% |  |
| 2018-01-03 | APPY@2007-08-28 | RIOT | -0.03140 | -12.7% | 0.3984% | 5.2% |  |
| 2020-04-02 | AVRO@2018-06-21 | AVRO | -0.04134 | 9.4% | -0.3900% | -5.1% |  |
| 2017-08-07 | DVAX@2004-02-19 | DVAX | 0.03427 | 11.2% | 0.3830% | 5.0% |  |
| 2017-10-18 | SPPI@2004-01-02 | SPPI | 0.01032 | 36.0% | 0.3719% | 4.8% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | -0.00351 | 101.1% | -0.3547% | -4.6% |  |
| 2020-12-02 | VTIQ@2018-06-11 | NKLA | -0.06397 | 5.5% | -0.3499% | -4.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.05

- Top 1% of name-days: 848% of the gross P&L (13% of the absolute contributions); top 10 names: -587%.
- Returns clipped at ±30%: gross Sharpe -0.00 (return a year -0.01% against -0.25%).
- Against the market: long side -0.73% a year (Sharpe -0.17), short side 0.49% (Sharpe 0.10; positive = its names lagged the market); long share 300%. Raw: long 7.25%, short -7.51%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -845% | 2.15% | 0.67 | 0.22 |
| mid | -156% | 0.40% | 0.11 | 0.29 |
| high | 1101% | -2.80% | -0.79 | 0.49 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | 0.548% | -215.7% | 899 |
| INSY@2013-05-02 | INSY | 0.358% | -140.9% | 234 |
| ITEK@2015-02-18 | RCKT | 0.322% | -126.6% | 57 |
| AVII@2004-01-02 | SRPT | -0.285% | 112.2% | 366 |
| MRNA@2018-12-07 | MRNA | 0.283% | -111.4% | 253 |
| WFII@2004-01-02 | KTOS | 0.251% | -98.7% | 308 |
| RETA@2016-05-26 | RETA | 0.245% | -96.5% | 56 |
| OSTK@2004-01-02 | OSTK | -0.241% | 94.6% | 114 |
| MNK@2013-07-01 | MNK | 0.223% | -87.9% | 254 |
| PCG@2004-01-02 | PCG | -0.214% | 84.1% | 281 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-12-09 | ITEK@2015-02-18 | RCKT | 0.02767 | 83.4% | 2.3070% | -90.9% |  |
| 2020-11-04 | BIIB@2004-01-02 | BIIB | -0.04626 | 44.0% | -2.0341% | 80.1% |  |
| 2016-09-19 | AVII@2004-01-02 | SRPT | -0.02735 | 73.9% | -2.0199% | 79.5% |  |
| 2021-08-03 | ARCT@2017-11-16 | ARCT | 0.02787 | 68.1% | 1.8966% | -74.7% |  |
| 2012-02-23 | VVUS@2004-01-02 | VVUS | -0.02329 | 77.5% | -1.8054% | 71.1% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.01804 | 99.8% | 1.8001% | -70.9% |  |
| 2021-01-29 | NABI@2004-01-02 | VXRT | -0.04036 | 34.3% | -1.3844% | 54.5% |  |
| 2020-08-24 | SRNE@2013-10-25 | SRNE | -0.07130 | -19.1% | 1.3636% | -53.7% |  |
| 2012-08-03 | NITE@2004-01-02 | KCG | -0.02233 | 57.0% | -1.2725% | 50.1% |  |
| 2019-10-25 | PCG@2004-01-02 | PCG | 0.03884 | -30.6% | -1.1869% | 46.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.18 | -0.03 | -0.04 |

## Trials

Trials in this window, every evaluation counted: **24,054**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
