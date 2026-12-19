# r2_an1_rc_quiet_signed__muted

Quiet rating changes the tape has not confirmed by 15:30 of k (sign(x) * z1530[k] < 0.66, about the lower 40%), DECAY 10.

Family AN, catalogue idea AN1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.66** |
| Sharpe, gross, unsmoothed | -0.03 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.51 / -0.15 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.69 / 0.06 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 18% / 26% / 12% |
| rank IC (1 session ahead), mean | 0.0005 |
| IC information ratio, annualised | 0.33 |
| IC t-stat (Newey-West, 10 lags) | 1.04 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0024 / 0.84 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.08 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.66 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.26 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.26 |
| Sharpe, net, traded one session later | 0.25 |
| Sharpe, net of the cost model ($100M) | -0.14 |
| annual return, net of 5 bps | 0.57% |
| daily turnover | 5.0% |
| cost-model cost a year | 1.51% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.27% / 1.15% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.66 | 0.80 |
| best-gross half-life | 40 | 40 |
| Sharpe, gross, unsmoothed | -0.03 | 0.04 |
| residual Sharpe after momentum and reversal | 0.51 | 0.67 |
| Sharpe, gross, returns clipped at ±30% | 0.69 | 0.84 |
| rank IC x 100 | 0.05 | 0.11 |
| IC t-stat | 1.04 | 2.42 |
| P&L t-stat, gross, unsmoothed | -0.08 | 0.12 |
| Sharpe, gross, best-net half-life | 0.66 | 0.80 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.26 | 0.48 |
| best-net half-life | 40 | 40 |
| style R² | 0.06 | 0.11 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.66 | **0.51** | 0.01 | 0.11 | 0.04 |
| unsmoothed (h0) | -0.03 | -0.15 | 0.09 | 0.25 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.16 | 0.10 | 0.06 | -0.01 | 0.01 | 0.04 | 0.03 | -0.21 | -0.00 | -0.09 | -0.05 | 0.01 | 0.04 | 0.02 | 0.03 | 0.06 | 0.01 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.05 | -0.03 | -7.59% | 7.15% | 56.7% |
| 2 | -0.72 | -0.06 | -4.29% | 3.66% | 29.0% |
| 5 | -0.37 | 0.18 | -1.67% | 2.24% | 17.8% |
| 10 | -0.11 | 0.37 | -0.38% | 1.45% | 11.5% |
| 20 | 0.11 | 0.55 | 0.31% | 0.93% | 7.4% |
| 40 | 0.26 | 0.66 | 0.57% | 0.63% | 5.0% |
| 60 | 0.23 | 0.61 | 0.46% | 0.53% | 4.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.05 | 0.05 | 0.01 | -0.01 | 0.02 | 0.05 | 0.00 | 0.02 | 0.05 | 0.03 | 0.03 | 0.10 | 0.06 | 0.01 | -0.01 | -0.01 | -0.00 | -0.02 | -0.00 | 0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.16 | 0.87 | 0.42 | 0.32 | -0.76 | 0.87 | 0.42 |
| 2013 | 0.20 | 1.19 | 0.67 | 0.80 | -0.70 | 1.19 | 0.67 |
| 2014 | -0.02 | 1.18 | 0.81 | -1.77 | -2.81 | 1.18 | 0.81 |
| 2015 | 0.04 | 0.45 | 0.09 | 0.79 | -0.31 | 0.45 | 0.09 |
| 2016 | -0.09 | -0.66 | -1.07 | 0.10 | -0.99 | -0.66 | -1.07 |
| 2017 | -0.00 | 1.31 | 0.91 | 0.63 | -0.54 | 1.31 | 0.91 |
| 2018 | 0.07 | 0.22 | -0.24 | 0.35 | -0.82 | 0.22 | -0.24 |
| 2019 | 0.01 | 1.22 | 0.81 | -0.55 | -1.48 | 1.22 | 0.81 |
| 2020 | 0.19 | -0.24 | -0.56 | -0.13 | -0.81 | -0.24 | -0.56 |
| 2021 | -0.13 | 1.78 | 1.37 | -0.34 | -1.39 | 1.78 | 1.37 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.66

- Top 1% of name-days: 18% of the gross P&L (26% of the absolute contributions); top 10 names: 12%.
- Returns clipped at ±30%: gross Sharpe 0.69 (return a year 1.50% against 1.45%).
- Against the market: long side 0.27% a year (Sharpe 0.10), short side 1.15% (Sharpe 0.44; positive = its names lagged the market); long share 19%. Raw: long 8.14%, short -6.69%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 18% | 0.27% | 0.28 | 0.10 |
| mid | 63% | 0.91% | 0.62 | 0.30 |
| high | 19% | 0.27% | 0.16 | 0.60 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| HP@2004-01-02 | HP | -0.170% | -11.8% | 2517 |
| ESPR@2013-06-26 | ESPR | 0.158% | 10.9% | 1750 |
| WLL@2004-01-02 | WLL | 0.136% | 9.4% | 1971 |
| ALB@2004-01-02 | ALB | -0.112% | -7.8% | 2009 |
| SWN@2004-01-02 | SWN | -0.105% | -7.2% | 1482 |
| HAL@2004-01-02 | HAL | -0.104% | -7.2% | 2297 |
| DVN@2004-01-02 | DVN | 0.102% | 7.1% | 2488 |
| RIG@2004-01-02 | RIG | 0.089% | 6.2% | 1929 |
| NFX@2004-01-02 |  | 0.089% | 6.2% | 1801 |
| MUR@2004-01-02 | MUR | 0.087% | 6.0% | 2126 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-09-16 | WLL@2004-01-02 | WLL | -0.01183 | 48.9% | -0.5788% | -4.0% |  |
| 2014-09-29 | ATHL@2013-08-02 | ATHL | 0.02279 | 24.8% | 0.5653% | 3.9% |  |
| 2018-11-14 | SWCH@2017-10-06 | SWCH | 0.02132 | -23.7% | -0.5041% | -3.5% |  |
| 2021-12-03 | DASH@2020-12-09 | DASH | 0.09600 | -5.1% | -0.4860% | -3.4% |  |
| 2015-11-06 | ZSPH@2014-06-18 | ZSPH | -0.01075 | 40.6% | -0.4370% | -3.0% |  |
| 2012-07-27 | AWAY@2011-06-29 | AWAY | 0.05355 | 7.8% | 0.4180% | 2.9% |  |
| 2017-11-10 | TTD@2016-09-21 | TTD | -0.02856 | -14.0% | 0.3991% | 2.8% |  |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | 0.00536 | 74.1% | 0.3977% | 2.8% |  |
| 2016-11-30 | ATW@2004-01-02 | ATW | -0.01885 | 21.0% | -0.3954% | -2.7% |  |
| 2020-03-09 | MRO@2004-01-02 | MRO | -0.00840 | -46.9% | 0.3936% | 2.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.03

- Top 1% of name-days: 2083% of the gross P&L (14% of the absolute contributions); top 10 names: 897%.
- Returns clipped at ±30%: gross Sharpe 0.06 (return a year 0.41% against -0.20%).
- Against the market: long side 1.00% a year (Sharpe 0.17), short side -1.24% (Sharpe -0.20; positive = its names lagged the market); long share -412%. Raw: long 9.31%, short -9.51%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -4% | 0.01% | 0.00 | 0.09 |
| mid | -101% | 0.20% | 0.04 | 0.28 |
| high | 205% | -0.41% | -0.07 | 0.61 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| HP@2004-01-02 | HP | -0.560% | 283.2% | 332 |
| SM@2004-01-02 | SM | -0.472% | 238.4% | 199 |
| TTD@2016-09-21 | TTD | 0.406% | -205.4% | 83 |
| MYGN@2004-01-02 | MYGN | -0.399% | 201.4% | 30 |
| MGNX@2013-10-10 | MGNX | -0.394% | 199.1% | 28 |
| ITMN@2004-01-02 | ITMN | -0.375% | 189.7% | 16 |
| ECA@2004-01-02 | ECA | 0.373% | -188.6% | 160 |
| CSTM@2013-05-23 | CSTM | -0.357% | 180.3% | 44 |
| EV@2004-01-02 | EV | 0.345% | -174.5% | 118 |
| APA@2004-01-02 | APA | -0.344% | 173.8% | 226 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.03167 | 130.4% | -4.1304% | 209.0% |  |
| 2019-08-01 | MYGN@2004-01-02 | MYGN | -0.07073 | 54.5% | -3.8521% | 194.9% |  |
| 2014-08-25 | ITMN@2004-01-02 | ITMN | -0.09542 | 35.4% | -3.3788% | 171.0% |  |
| 2020-10-08 | EV@2004-01-02 | EV | 0.06304 | 48.1% | 3.0348% | -153.6% |  |
| 2014-11-19 | CSTM@2013-05-23 | CSTM | 0.15529 | -14.5% | -2.2512% | 113.9% |  |
| 2020-03-09 | CF@2005-08-11 | CF | 0.14316 | -15.4% | -2.2033% | 111.5% |  |
| 2020-11-09 | PAMT@2012-03-22 | HEAR | 0.11958 | -18.3% | -2.1888% | 110.7% |  |
| 2020-03-09 | APA@2004-01-02 | APA | 0.03699 | -53.9% | -1.9924% | 100.8% |  |
| 2016-08-18 | NTAP@2004-01-02 | NTAP | 0.10943 | 17.4% | 1.9079% | -96.5% |  |
| 2012-08-07 | FOSL@2004-01-02 | FOSL | 0.05964 | 31.5% | 1.8782% | -95.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.02 | 0.19 | -0.04 |

## Trials

Trials in this window, every evaluation counted: **87,145**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
