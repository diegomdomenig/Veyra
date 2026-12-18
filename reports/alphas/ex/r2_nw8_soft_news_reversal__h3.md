# r2_nw8_soft_news_reversal__h3

As main, decayed over 3 sessions (variant d).

Family NW, catalogue idea NW8; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.40** |
| Sharpe, gross, unsmoothed | 0.17 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.28 / 0.02 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.33 / 0.09 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 75% / 25% / 47% |
| rank IC (1 session ahead), mean | 0.0009 |
| IC information ratio, annualised | 0.62 |
| IC t-stat (Newey-West, 10 lags) | 1.34 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0053 / 1.24 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.60 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.40 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.10 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.10 |
| Sharpe, net, traded one session later | -0.02 |
| Sharpe, net of the cost model ($100M) | -0.42 |
| annual return, net of 5 bps | 0.27% |
| daily turnover | 4.8% |
| cost-model cost a year | 2.08% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.37% / -0.22% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 42% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.80.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.40 | 0.52 |
| best-gross half-life | 40 | 40 |
| Sharpe, gross, unsmoothed | 0.17 | 0.15 |
| residual Sharpe after momentum and reversal | 0.28 | 0.41 |
| Sharpe, gross, returns clipped at ±30% | 0.33 | 0.48 |
| rank IC x 100 | 0.09 | 0.10 |
| IC t-stat | 1.34 | 1.33 |
| P&L t-stat, gross, unsmoothed | 0.60 | 0.59 |
| Sharpe, gross, best-net half-life | 0.40 | 0.52 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.10 | 0.29 |
| best-net half-life | 40 | 40 |
| style R² | 0.06 | 0.12 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.40 | **0.28** | -0.05 | 0.16 | 0.05 |
| unsmoothed (h0) | 0.17 | 0.02 | -0.00 | 0.39 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.09 | 0.07 | 0.00 | -0.04 | -0.02 | 0.07 | -0.10 | -0.20 | -0.03 | -0.09 | 0.05 | 0.08 | 0.07 | 0.05 | 0.03 | 0.06 | -0.13 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.76 | 0.17 | -5.77% | 6.92% | 54.9% |
| 2 | -0.98 | -0.37 | -5.82% | 3.45% | 27.3% |
| 5 | -0.45 | -0.01 | -2.34% | 2.08% | 16.5% |
| 10 | -0.19 | 0.17 | -0.81% | 1.34% | 10.6% |
| 20 | -0.14 | 0.17 | -0.50% | 0.84% | 6.7% |
| 40 | 0.10 | 0.40 | 0.27% | 0.61% | 4.8% |
| 60 | 0.05 | 0.35 | 0.13% | 0.50% | 4.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.09 | -0.01 | -0.06 | -0.08 | 0.00 | 0.09 | 0.05 | 0.03 | 0.16 | 0.08 | 0.02 | 0.04 | -0.01 | 0.02 | -0.09 | 0.04 | -0.01 | 0.01 | 0.01 | -0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.23 | -0.84 | -1.15 | -1.16 | -2.08 | -0.84 | -1.15 |
| 2013 | 0.16 | 0.85 | 0.51 | 0.98 | -0.15 | 0.85 | 0.51 |
| 2014 | 0.07 | 0.64 | 0.06 | -1.14 | -3.12 | 0.64 | 0.06 |
| 2015 | -0.30 | -0.01 | -0.39 | -1.99 | -3.45 | -0.01 | -0.39 |
| 2016 | -0.20 | 0.88 | 0.60 | -0.26 | -0.85 | 0.88 | 0.60 |
| 2017 | -0.16 | 0.42 | 0.09 | -1.05 | -2.58 | 0.42 | 0.09 |
| 2018 | 0.39 | 0.02 | -0.27 | 0.29 | -0.77 | 0.02 | -0.27 |
| 2019 | 0.45 | 0.37 | 0.11 | 0.63 | -0.17 | 0.37 | 0.11 |
| 2020 | 0.46 | 0.62 | 0.38 | 1.70 | 1.12 | 0.62 | 0.38 |
| 2021 | 0.20 | 0.84 | 0.55 | 0.67 | -0.42 | 0.84 | 0.55 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.40

- Top 1% of name-days: 75% of the gross P&L (25% of the absolute contributions); top 10 names: 47%.
- Returns clipped at ±30%: gross Sharpe 0.33 (return a year 0.89% against 1.13%).
- Against the market: long side 1.37% a year (Sharpe 0.49), short side -0.22% (Sharpe -0.08; positive = its names lagged the market); long share 119%. Raw: long 9.34%, short -8.21%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 46% | 0.51% | 0.36 | 0.18 |
| mid | 105% | 1.19% | 0.70 | 0.27 |
| high | -51% | -0.57% | -0.28 | 0.54 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ARRY@2004-01-02 |  | 0.215% | 19.1% | 510 |
| PLUG@2004-01-02 | PLUG | -0.212% | -18.8% | 379 |
| NVAX@2004-01-02 | NVAX | 0.181% | 16.0% | 965 |
| ZM@2019-04-18 | ZM | -0.180% | -16.0% | 439 |
| AAVL@2014-07-31 | ADVM | 0.141% | 12.6% | 411 |
| AMC@2013-12-18 | AMC | 0.136% | 12.1% | 850 |
| CWEI@2004-01-02 |  | 0.134% | 11.9% | 981 |
| TSLA@2010-06-29 | TSLA | -0.133% | -11.8% | 2389 |
| NDAQ@2005-02-10 | NDAQ | 0.128% | 11.4% | 2463 |
| KERX@2004-01-02 | KERX | 0.125% | 11.1% | 588 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-02-02 | AMC@2013-12-18 | AMC | -0.03822 | -41.2% | 1.5748% | 14.0% |  |
| 2021-06-14 | DPHC@2019-04-17 | RIDE | 0.06000 | -18.8% | -1.1306% | -10.0% |  |
| 2016-08-01 | KERX@2004-01-02 | KERX | -0.02899 | -35.9% | 1.0400% | 9.2% |  |
| 2019-05-21 | ARRY@2004-01-02 | ARRY | 0.04094 | 22.9% | 0.9395% | 8.3% |  |
| 2019-06-17 | ARRY@2004-01-02 | ARRY | 0.01546 | 56.9% | 0.8803% | 7.8% |  |
| 2017-12-22 | RXDX@2014-03-14 | RXDX | 0.01179 | 72.7% | 0.8569% | 7.6% |  |
| 2019-08-01 | MYGN@2004-01-02 | MYGN | 0.01363 | 54.5% | 0.7424% | 6.6% |  |
| 2020-07-13 | PLUG@2004-01-02 | PLUG | -0.06495 | -10.6% | 0.6914% | 6.1% |  |
| 2020-07-06 | PLUG@2004-01-02 | PLUG | -0.06513 | 9.7% | -0.6298% | -5.6% |  |
| 2021-02-02 | RIMM@2004-01-02 | BB | -0.02917 | -21.1% | 0.6140% | 5.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.17

- Top 1% of name-days: 45% of the gross P&L (16% of the absolute contributions); top 10 names: 85%.
- Returns clipped at ±30%: gross Sharpe 0.09 (return a year 0.63% against 1.25%).
- Against the market: long side 2.52% a year (Sharpe 0.42), short side -1.30% (Sharpe -0.22; positive = its names lagged the market); long share 206%. Raw: long 6.73%, short -5.48%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 52% | 0.65% | 0.18 | 0.06 |
| mid | 157% | 1.95% | 0.42 | 0.10 |
| high | -109% | -1.36% | -0.28 | 0.26 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CYTK@2004-04-29 | CYTK | 0.611% | 49.0% | 22 |
| BIIB@2004-01-02 | BIIB | -0.469% | -37.7% | 80 |
| TLRY@2018-07-19 | TLRY | 0.455% | 36.5% | 29 |
| SGMO@2004-01-02 | SGMO | 0.414% | 33.2% | 16 |
| AIMT@2015-08-06 | AIMT | 0.324% | 26.0% | 16 |
| BLNK@2018-02-14 | BLNK | -0.321% | -25.7% | 37 |
| APPY@2007-08-28 | RIOT | 0.318% | 25.5% | 35 |
| TSLA@2010-06-29 | TSLA | -0.310% | -24.8% | 156 |
| GBT@2015-08-12 | GBT | 0.295% | 23.7% | 35 |
| ANAB@2017-01-26 | ANAB | -0.256% | -20.5% | 9 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-10-08 | CYTK@2004-04-29 | CYTK | -0.12722 | -42.1% | 5.3617% | 43.1% |  |
| 2020-12-10 | SGMO@2004-01-02 | SGMO | 0.08217 | 53.0% | 4.3535% | 35.0% |  |
| 2020-09-01 | URGN@2017-05-04 | URGN | 0.22036 | -15.0% | -3.3110% | -26.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.01824 | 171.6% | 3.1291% | 25.1% |  |
| 2020-11-04 | BIIB@2004-01-02 | BIIB | -0.07113 | 44.0% | -3.1281% | -25.1% |  |
| 2020-11-06 | GBT@2015-08-12 | GBT | -0.08473 | -36.7% | 3.1057% | 24.9% |  |
| 2020-08-31 | URGN@2017-05-04 | URGN | 0.20936 | 12.6% | 2.6299% | 21.1% |  |
| 2021-02-11 | APHA@2018-11-02 | APHA | -0.07327 | -35.8% | 2.6243% | 21.1% |  |
| 2013-04-03 | UNXLD@2010-12-10 | UNXL | 0.12652 | 19.1% | 2.4197% | 19.4% |  |
| 2016-02-04 | PACB@2010-10-27 | PACB | -0.10830 | -22.2% | 2.3988% | 19.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.23 | -0.05 | 0.11 |

## Trials

Trials in this window, every evaluation counted: **63,765**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
