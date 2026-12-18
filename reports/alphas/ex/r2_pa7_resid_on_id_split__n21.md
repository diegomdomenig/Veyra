# r2_pa7_resid_on_id_split__n21

PA7 with 21-session sums.

Family PX-A, catalogue idea PA7; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **1.18** |
| Sharpe, gross, unsmoothed | 1.18 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.95 / 0.91 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 1.22 / 1.22 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 57% / 11% / 2% |
| rank IC (1 session ahead), mean | 0.0014 |
| IC information ratio, annualised | 0.56 |
| IC t-stat (Newey-West, 10 lags) | 1.47 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0014 / 1.47 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.88 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 1.07 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.25 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.15 |
| Sharpe, net, traded one session later | 0.15 |
| Sharpe, net of the cost model ($100M) | -0.64 |
| annual return, net of 5 bps | 0.43% |
| daily turnover | 9.4% |
| cost-model cost a year | 2.71% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.87% / 0.99% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 97% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.18 | 0.93 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 1.18 | 0.92 |
| residual Sharpe after momentum and reversal | 0.95 | 0.69 |
| Sharpe, gross, returns clipped at ±30% | 1.22 | 0.95 |
| rank IC x 100 | 0.14 | 0.11 |
| IC t-stat | 1.47 | 1.14 |
| P&L t-stat, gross, unsmoothed | 2.88 | 2.52 |
| Sharpe, gross, best-net half-life | 1.07 | 0.90 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.25 | 0.25 |
| best-net half-life | 5 | 5 |
| style R² | 0.40 | 0.48 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 1.18 | **0.95** | -0.05 | 0.28 | 0.35 |
| unsmoothed (h0) | 1.18 | 0.91 | -0.03 | 0.37 | 0.47 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.29 | 0.29 | 0.01 | -0.16 | 0.10 | 0.28 | -0.18 | -0.49 | -0.02 | -0.20 | 0.10 | 0.20 | 0.15 | 0.16 | 0.01 | 0.40 | -0.59 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.60 | 1.18 | -1.20% | 3.32% | 26.4% |
| 2 | 0.15 | 1.18 | 0.28% | 1.60% | 12.7% |
| 5 | 0.25 | 1.07 | 0.43% | 1.19% | 9.4% |
| 10 | 0.19 | 0.88 | 0.32% | 0.95% | 7.5% |
| 20 | 0.02 | 0.58 | 0.04% | 0.75% | 5.9% |
| 40 | -0.20 | 0.24 | -0.38% | 0.59% | 4.7% |
| 60 | -0.32 | 0.07 | -0.63% | 0.52% | 4.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.14 | 0.13 | 0.16 | 0.14 | 0.17 | 0.17 | 0.14 | 0.10 | 0.10 | 0.12 | 0.13 | 0.07 | 0.05 | 0.04 | 0.03 | 0.02 | 0.00 | -0.01 | -0.04 | -0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.12 | 2.23 | 0.68 | 2.48 | -0.55 | 2.38 | 1.23 |
| 2013 | 0.23 | 1.57 | -0.43 | 1.91 | -1.96 | 1.39 | -0.14 |
| 2014 | 0.23 | -0.08 | -1.38 | 0.32 | -2.11 | -0.69 | -1.72 |
| 2015 | -0.21 | -0.16 | -1.50 | -0.12 | -2.72 | -0.27 | -1.28 |
| 2016 | 0.26 | 1.47 | 0.16 | 1.20 | -1.28 | 1.47 | 0.45 |
| 2017 | 0.50 | 1.59 | -0.15 | 2.07 | -1.26 | 1.30 | -0.03 |
| 2018 | -0.37 | -1.40 | -2.85 | -0.91 | -3.80 | -1.47 | -2.52 |
| 2019 | 0.16 | 1.80 | 0.47 | 1.34 | -1.25 | 1.41 | 0.40 |
| 2020 | 0.03 | 1.44 | 0.96 | 1.48 | 0.70 | 1.57 | 1.15 |
| 2021 | 0.40 | 3.83 | 2.84 | 3.37 | 1.59 | 3.68 | 2.86 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 1.18

- Top 1% of name-days: 57% of the gross P&L (11% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe 1.22 (return a year 2.12% against 2.13%).
- Against the market: long side 1.06% a year (Sharpe 1.12), short side 1.06% (Sharpe 1.08; positive = its names lagged the market); long share 50%. Raw: long 8.94%, short -6.81%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 36% | 0.77% | 0.86 | 0.34 |
| mid | 28% | 0.59% | 0.73 | 0.33 |
| high | 36% | 0.77% | 0.94 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.047% | 2.2% | 2199 |
| TGI@2004-01-02 | TGI | 0.042% | 2.0% | 2517 |
| INSM@2004-01-02 | INSM | 0.039% | 1.8% | 1977 |
| PBYI@2012-10-19 | PBYI | -0.037% | -1.7% | 1910 |
| MNK@2013-07-01 | MNK | -0.029% | -1.4% | 1259 |
| MUR@2004-01-02 | MUR | 0.028% | 1.3% | 2517 |
| FSLR@2006-11-17 | FSLR | -0.027% | -1.3% | 2517 |
| INGN@2014-02-14 | INGN | -0.025% | -1.2% | 1574 |
| LXU@2004-01-02 | LXU | -0.025% | -1.2% | 1592 |
| GLNG@2004-01-02 | GLNG | 0.024% | 1.1% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00094 | 295.4% | -0.2775% | -1.3% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00098 | 170.8% | 0.1665% | 0.8% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00091 | 171.6% | 0.1566% | 0.7% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00087 | 172.2% | 0.1504% | 0.7% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00095 | 146.0% | 0.1381% | 0.6% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00115 | 119.6% | 0.1376% | 0.6% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00071 | 193.5% | 0.1369% | 0.6% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00105 | 130.0% | 0.1368% | 0.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00103 | 130.4% | 0.1344% | 0.6% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00101 | 120.1% | -0.1217% | -0.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.18

- Top 1% of name-days: 54% of the gross P&L (11% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe 1.22 (return a year 2.36% against 2.37%).
- Against the market: long side 1.17% a year (Sharpe 1.12), short side 1.20% (Sharpe 1.11; positive = its names lagged the market); long share 49%. Raw: long 9.05%, short -6.68%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 32% | 0.77% | 0.81 | 0.34 |
| mid | 34% | 0.80% | 0.90 | 0.33 |
| high | 34% | 0.81% | 0.94 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.045% | 1.9% | 2199 |
| TGI@2004-01-02 | TGI | 0.043% | 1.8% | 2517 |
| INSM@2004-01-02 | INSM | 0.040% | 1.7% | 1973 |
| PBYI@2012-10-19 | PBYI | -0.035% | -1.5% | 1910 |
| GLNG@2004-01-02 | GLNG | 0.031% | 1.3% | 2517 |
| BE@2018-07-25 | BE | 0.028% | 1.2% | 482 |
| MNK@2013-07-01 | MNK | -0.027% | -1.2% | 1259 |
| LXU@2004-01-02 | LXU | -0.027% | -1.1% | 1592 |
| FSLR@2006-11-17 | FSLR | -0.026% | -1.1% | 2517 |
| INGN@2014-02-14 | INGN | -0.023% | -1.0% | 1574 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00085 | 295.4% | -0.2507% | -1.1% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00092 | 170.8% | 0.1569% | 0.7% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00080 | 193.5% | 0.1544% | 0.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00086 | 171.6% | 0.1475% | 0.6% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00101 | 130.0% | 0.1311% | 0.6% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00109 | 119.6% | 0.1305% | 0.6% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00105 | 120.1% | -0.1265% | -0.5% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00082 | 146.0% | 0.1192% | 0.5% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00110 | 103.9% | 0.1143% | 0.5% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00093 | 121.7% | 0.1136% | 0.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.06 | 0.21 | 0.29 |

## Trials

Trials in this window, every evaluation counted: **19,658**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
