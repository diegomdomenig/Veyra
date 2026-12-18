# r2_xs11_unfiled_news_move__early_base

Every such hard-article move, -z[k] held 10 sessions from k+1 (the base of __early).

Family XS, catalogue idea XS11; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.44** |
| Sharpe, gross, unsmoothed | -0.11 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.33 / -0.30 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.44 / -0.10 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 84% / 40% / 5% |
| rank IC (1 session ahead), mean | 0.0003 |
| IC information ratio, annualised | 0.21 |
| IC t-stat (Newey-West, 10 lags) | 0.66 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0004 / -0.15 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.38 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.44 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.01 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.01 |
| Sharpe, net, traded one session later | 0.07 |
| Sharpe, net of the cost model ($100M) | -0.92 |
| annual return, net of 5 bps | -0.03% |
| daily turnover | 11.3% |
| cost-model cost a year | 4.78% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.10% / 1.72% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.44 | 0.40 |
| best-gross half-life | 10 | 10 |
| Sharpe, gross, unsmoothed | -0.11 | -0.13 |
| residual Sharpe after momentum and reversal | 0.33 | 0.24 |
| Sharpe, gross, returns clipped at ±30% | 0.44 | 0.40 |
| rank IC x 100 | 0.03 | 0.03 |
| IC t-stat | 0.66 | 0.70 |
| P&L t-stat, gross, unsmoothed | -0.38 | -0.44 |
| Sharpe, gross, best-net half-life | 0.44 | 0.36 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.01 | 0.02 |
| best-net half-life | 10 | 20 |
| style R² | 0.10 | 0.13 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.44 | **0.33** | -0.08 | 0.20 | 0.05 |
| unsmoothed (h0) | -0.11 | -0.30 | -0.06 | 0.49 | 0.06 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.23 | 0.22 | 0.09 | -0.12 | 0.05 | 0.13 | -0.09 | -0.20 | -0.05 | -0.12 | 0.06 | 0.08 | 0.03 | 0.04 | 0.00 | 0.10 | -0.28 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.89 | -0.11 | -6.51% | 5.46% | 43.4% |
| 2 | -0.44 | 0.14 | -2.57% | 3.14% | 24.9% |
| 5 | -0.14 | 0.37 | -0.65% | 2.11% | 16.8% |
| 10 | -0.01 | 0.44 | -0.03% | 1.42% | 11.3% |
| 20 | -0.02 | 0.36 | -0.06% | 0.92% | 7.3% |
| 40 | -0.10 | 0.24 | -0.27% | 0.65% | 5.1% |
| 60 | -0.13 | 0.18 | -0.34% | 0.56% | 4.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.03 | 0.06 | 0.06 | 0.10 | 0.08 | 0.07 | 0.08 | 0.10 | 0.08 | 0.11 | 0.12 | 0.04 | 0.02 | 0.03 | 0.02 | 0.05 | 0.01 | 0.05 | 0.04 | 0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.15 | -0.10 | -0.67 | -0.06 | -1.00 | -0.10 | -0.67 |
| 2013 | 0.07 | -0.17 | -0.80 | 0.01 | -1.06 | -0.17 | -0.80 |
| 2014 | 0.33 | 1.77 | 1.22 | 0.80 | -0.30 | 1.77 | 1.22 |
| 2015 | 0.10 | 0.17 | -0.34 | 0.16 | -0.88 | 0.17 | -0.34 |
| 2016 | 0.00 | 0.98 | 0.52 | 0.63 | -0.16 | 0.98 | 0.52 |
| 2017 | 0.12 | -0.69 | -1.17 | -1.13 | -1.92 | -0.69 | -1.17 |
| 2018 | 0.22 | 0.51 | 0.06 | 0.95 | 0.13 | 0.51 | 0.06 |
| 2019 | -0.03 | 0.63 | 0.21 | -0.41 | -1.11 | 0.63 | 0.21 |
| 2020 | -0.40 | 1.26 | 0.95 | -1.03 | -1.60 | 1.26 | 0.95 |
| 2021 | 0.06 | -0.27 | -0.68 | -0.09 | -0.72 | -0.27 | -0.68 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.44

- Top 1% of name-days: 84% of the gross P&L (40% of the absolute contributions); top 10 names: 5%.
- Returns clipped at ±30%: gross Sharpe 0.44 (return a year 1.55% against 1.64%).
- Against the market: long side -0.10% a year (Sharpe -0.03), short side 1.72% (Sharpe 0.55; positive = its names lagged the market); long share -6%. Raw: long 7.76%, short -6.12%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 5% | 0.09% | 0.04 | 0.22 |
| mid | 41% | 0.67% | 0.28 | 0.32 |
| high | 54% | 0.88% | 0.42 | 0.46 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PBYI@2012-10-19 | PBYI | 0.206% | 12.6% | 1847 |
| ALNY@2004-05-28 | ALNY | 0.192% | 11.8% | 2517 |
| RIMM@2004-01-02 | BB | -0.182% | -11.1% | 2307 |
| TSRO@2012-06-28 |  | 0.173% | 10.6% | 1284 |
| MNK@2013-07-01 | MNK | -0.153% | -9.4% | 1257 |
| RETA@2016-05-26 | RETA | -0.140% | -8.6% | 753 |
| SAGE@2014-07-18 | SAGE | -0.130% | -8.0% | 1581 |
| ICPT@2012-10-11 | ICPT | -0.125% | -7.6% | 2008 |
| ALDR@2014-05-08 |  | 0.120% | 7.4% | 1093 |
| HAQ.U@2005-07-29 | ALT | 0.118% | 7.2% | 220 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00403 | 295.4% | 1.1893% | 7.3% |  |
| 2017-12-07 | SAGE@2014-07-18 | SAGE | -0.01306 | 70.0% | -0.9147% | -5.6% |  |
| 2021-02-02 | RIMM@2004-01-02 | BB | 0.04306 | -21.1% | -0.9066% | -5.5% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | 0.01042 | 87.0% | 0.9065% | 5.5% |  |
| 2017-09-20 | ALNY@2004-05-28 | ALNY | 0.01746 | 51.7% | 0.9028% | 5.5% |  |
| 2019-09-16 | ALDR@2014-05-08 | ALDR | 0.01026 | 83.9% | 0.8606% | 5.3% |  |
| 2013-10-31 | ARIA@2004-01-02 | ARIA | 0.01823 | -44.4% | -0.8101% | -5.0% |  |
| 2018-06-04 | NKTR@2004-01-02 | NKTR | 0.01857 | -41.8% | -0.7766% | -4.8% |  |
| 2013-02-14 | STZ@2004-01-02 | STZ | 0.01994 | 37.2% | 0.7424% | 4.5% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | -0.00686 | 103.9% | -0.7126% | -4.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.11

- Top 1% of name-days: -119% of the gross P&L (15% of the absolute contributions); top 10 names: 152%.
- Returns clipped at ±30%: gross Sharpe -0.10 (return a year -0.70% against -0.79%).
- Against the market: long side -2.91% a year (Sharpe -0.48), short side 2.12% (Sharpe 0.39; positive = its names lagged the market); long share 367%. Raw: long 5.33%, short -6.12%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 72% | -0.57% | -0.14 | 0.22 |
| mid | 229% | -1.81% | -0.38 | 0.31 |
| high | -201% | 1.60% | 0.38 | 0.47 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RETA@2016-05-26 | RETA | -0.614% | 77.6% | 66 |
| NVAX@2004-01-02 | NVAX | 0.468% | -59.1% | 153 |
| CCXI@2012-02-08 | CCXI | -0.326% | 41.2% | 23 |
| KPTI@2013-11-06 | KPTI | -0.308% | 38.9% | 124 |
| ALXN@2004-01-02 | ALXN | 0.306% | -38.7% | 308 |
| SLDB@2018-01-26 | SLDB | 0.293% | -37.0% | 10 |
| PTCT@2013-06-20 | PTCT | -0.272% | 34.3% | 205 |
| TSLA@2010-06-29 | TSLA | -0.262% | 33.1% | 569 |
| CVM@2004-01-02 | CVM | -0.247% | 31.2% | 70 |
| ARQL@2004-01-02 | ARQL | -0.241% | 30.5% | 19 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-05-07 | CCXI@2012-02-08 | CCXI | 0.06173 | -61.9% | -3.8243% | 48.4% |  |
| 2012-02-23 | VVUS@2004-01-02 | VVUS | 0.02953 | 77.5% | 2.2900% | -29.0% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | -0.02155 | 103.9% | -2.2385% | 28.3% |  |
| 2013-02-14 | STZ@2004-01-02 | STZ | 0.05771 | 37.2% | 2.1488% | -27.2% |  |
| 2019-10-15 | RETA@2016-05-26 | RETA | -0.03697 | 57.0% | -2.1071% | 26.6% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | 0.02319 | 87.0% | 2.0171% | -25.5% |  |
| 2021-06-30 | HAQ.U@2005-07-29 | ALT | -0.04815 | -38.1% | 1.8323% | -23.2% |  |
| 2020-05-18 | NVAX@2004-01-02 | NVAX | 0.05721 | 30.6% | 1.7480% | -22.1% |  |
| 2020-01-08 | ITCI@2014-01-31 | ITCI | -0.11390 | -15.0% | 1.7121% | -21.7% |  |
| 2016-02-26 | PTCT@2013-06-20 | PTCT | 0.05582 | -29.4% | -1.6420% | 20.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.01 | -0.07 | 0.15 |

## Trials

Trials in this window, every evaluation counted: **16,592**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
