# r2_nw2_news_day_continuation__ctrl_nonews

Contrast: the same score on NONEWS days (no article of any kind).

Family NW, catalogue idea NW2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **-0.38** |
| Sharpe, gross, unsmoothed | -0.84 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.61 / -0.37 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | -0.36 / -0.84 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 195% / 15% / 2% |
| rank IC (1 session ahead), mean | -0.0006 |
| IC information ratio, annualised | -0.18 |
| IC t-stat (Newey-West, 10 lags) | -0.52 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0004 / -0.35 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -2.25 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.38 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.87 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.87 |
| Sharpe, net, traded one session later | -0.77 |
| Sharpe, net of the cost model ($100M) | -1.61 |
| annual return, net of 5 bps | -3.07% |
| daily turnover | 11.8% |
| cost-model cost a year | 4.14% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.77% / -0.58% |
| beta to the equal-weighted market | -0.04 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.38 | -0.31 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.84 | -0.63 |
| residual Sharpe after momentum and reversal | -0.61 | -0.13 |
| Sharpe, gross, returns clipped at ±30% | -0.36 | -0.31 |
| rank IC x 100 | -0.06 | -0.18 |
| IC t-stat | -0.52 | -1.14 |
| P&L t-stat, gross, unsmoothed | -2.25 | -1.94 |
| Sharpe, gross, best-net half-life | -0.38 | -0.31 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.87 | -0.70 |
| best-net half-life | 60 | 60 |
| style R² | 0.71 | 0.68 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | -0.38 | **-0.61** | 0.57 | -0.38 | 0.70 |
| unsmoothed (h0) | -0.84 | -0.37 | -0.01 | -0.56 | 0.60 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.23 | -0.30 | 0.03 | 0.10 | -0.06 | -0.20 | 0.66 | 0.36 | 0.28 | 0.30 | -0.31 | -0.37 | -0.28 | -0.27 | 0.18 | 0.71 | -1.17 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -5.02 | -0.84 | -13.75% | 11.20% | 88.9% |
| 2 | -3.26 | -1.09 | -9.75% | 6.25% | 49.6% |
| 5 | -2.51 | -1.02 | -7.70% | 4.33% | 34.3% |
| 10 | -2.07 | -0.96 | -6.41% | 3.19% | 25.4% |
| 20 | -1.59 | -0.78 | -5.07% | 2.34% | 18.6% |
| 40 | -1.11 | -0.52 | -3.77% | 1.74% | 13.8% |
| 60 | -0.87 | -0.38 | -3.07% | 1.49% | 11.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.06 | -0.06 | -0.14 | 0.14 | 0.04 | -0.02 | 0.08 | 0.07 | 0.19 | -0.02 | -0.14 | -0.14 | -0.08 | 0.12 | 0.04 | -0.07 | -0.06 | -0.05 | 0.03 | 0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.58 | -2.16 | -2.86 | -3.78 | -11.59 | -2.16 | -2.86 |
| 2013 | 0.05 | -0.01 | -0.87 | -0.93 | -9.97 | -0.01 | -0.87 |
| 2014 | 0.28 | 0.50 | -0.15 | 1.28 | -4.85 | 0.50 | -0.15 |
| 2015 | -0.42 | 1.04 | 0.63 | -1.21 | -6.64 | 1.04 | 0.63 |
| 2016 | 0.33 | -1.17 | -1.85 | -0.30 | -5.62 | -1.17 | -1.85 |
| 2017 | -0.10 | -0.68 | -1.33 | -1.48 | -8.50 | -0.68 | -1.33 |
| 2018 | -0.35 | 0.76 | 0.19 | -1.92 | -8.29 | 0.76 | 0.19 |
| 2019 | 0.58 | -1.53 | -2.11 | 1.10 | -4.86 | -1.53 | -2.11 |
| 2020 | -0.55 | -0.54 | -0.80 | -1.75 | -3.63 | -0.54 | -0.80 |
| 2021 | 0.15 | -0.70 | -1.20 | -0.38 | -3.69 | -0.70 | -1.20 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe -0.38

- Top 1% of name-days: 195% of the gross P&L (15% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe -0.36 (return a year -1.25% against -1.33%).
- Against the market: long side -0.77% a year (Sharpe -0.40), short side -0.58% (Sharpe -0.31; positive = its names lagged the market); long share 57%. Raw: long 7.10%, short -8.43%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 66% | -0.88% | -0.69 | 0.34 |
| mid | 2% | -0.03% | -0.02 | 0.34 |
| high | 31% | -0.42% | -0.30 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| INHX@2004-06-04 |  | -0.065% | 4.9% | 39 |
| ALLK@2018-07-19 | ALLK | -0.062% | 4.7% | 610 |
| ICPT@2012-10-11 | ICPT | 0.055% | -4.2% | 2014 |
| BODY@2010-10-15 | BODY | -0.047% | 3.6% | 399 |
| CLVS@2011-11-16 | CLVS | 0.046% | -3.5% | 1866 |
| RUN@2015-08-05 | RUN | 0.040% | -3.0% | 1300 |
| BLUE@2013-06-19 | BLUE | 0.038% | -2.9% | 1864 |
| CRBP@2015-04-16 | CRBP | -0.037% | 2.7% | 859 |
| STMP@2004-01-02 |  | 0.035% | -2.6% | 2475 |
| CLN@2004-01-02 | CLSN | -0.034% | 2.5% | 21 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.00436 | 140.1% | -0.6102% | 4.6% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00175 | 281.1% | 0.4906% | -3.7% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | -0.00440 | 110.5% | -0.4861% | 3.7% |  |
| 2012-05-04 | BODY@2010-10-15 | BODY | 0.00840 | -48.6% | -0.4080% | 3.1% |  |
| 2012-11-05 | NTE@2004-01-02 | NTE | 0.00746 | 41.2% | 0.3071% | -2.3% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00349 | -81.2% | -0.2836% | 2.1% | yes |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00131 | 193.5% | 0.2544% | -1.9% |  |
| 2020-09-08 | CRBP@2015-04-16 | CRBP | 0.00268 | -75.9% | -0.2031% | 1.5% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00117 | 171.6% | -0.2003% | 1.5% |  |
| 2021-06-08 | DPHC@2019-04-17 | RIDE | 0.01229 | -16.3% | -0.2000% | 1.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.84

- Top 1% of name-days: 32% of the gross P&L (12% of the absolute contributions); top 10 names: 6%.
- Returns clipped at ±30%: gross Sharpe -0.84 (return a year -2.23% against -2.30%).
- Against the market: long side -1.23% a year (Sharpe -0.82), short side -1.08% (Sharpe -0.76; positive = its names lagged the market); long share 53%. Raw: long 6.65%, short -8.95%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 33% | -0.75% | -0.65 | 0.35 |
| mid | 35% | -0.80% | -0.63 | 0.34 |
| high | 33% | -0.75% | -0.72 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | 0.042% | -1.8% | 1664 |
| GCO@2004-01-02 | GCO | -0.038% | 1.6% | 2183 |
| WATT@2014-03-28 | WATT | -0.034% | 1.5% | 544 |
| HOLI@2008-08-01 | HOLI | -0.032% | 1.4% | 2278 |
| ACHC@2011-11-01 | ACHC | -0.030% | 1.3% | 2037 |
| TSRO@2012-06-28 | TSRO | -0.030% | 1.3% | 1197 |
| BMRN@2004-01-02 | BMRN | -0.030% | 1.3% | 2208 |
| BAS@2005-12-09 | BAS | -0.029% | 1.2% | 1308 |
| UNFI@2004-01-02 | UNFI | 0.026% | -1.1% | 2217 |
| MBI@2004-01-02 | MBI | 0.026% | -1.1% | 2222 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00096 | 281.1% | 0.2711% | -1.2% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00129 | 193.5% | -0.2496% | 1.1% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00111 | 168.1% | -0.1872% | 0.8% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00050 | 295.4% | -0.1476% | 0.6% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | -0.00130 | 110.5% | -0.1432% | 0.6% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00163 | -87.3% | 0.1422% | -0.6% | yes |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00115 | 119.6% | -0.1370% | 0.6% |  |
| 2020-03-02 | KPTI@2013-11-06 | KPTI | 0.00183 | 69.6% | 0.1272% | -0.6% |  |
| 2021-12-27 | BBIO@2019-06-27 | BBIO | -0.00173 | -72.0% | 0.1242% | -0.5% |  |
| 2020-03-19 | FLR@2004-01-02 | FLR | -0.00150 | 76.2% | -0.1140% | 0.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.09 | -0.09 | -0.16 |

## Trials

Trials in this window, every evaluation counted: **24,012**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
