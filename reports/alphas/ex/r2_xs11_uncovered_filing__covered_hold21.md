# r2_xs11_uncovered_filing__covered_hold21

Complement of __hold21: covered filings, z0 held flat 21 sessions.

Family XS, catalogue idea XS11; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.62** |
| Sharpe, gross, unsmoothed | -0.12 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.58 / -0.03 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.62 / -0.24 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 82% / 23% / 7% |
| rank IC (1 session ahead), mean | -0.0003 |
| IC information ratio, annualised | -0.21 |
| IC t-stat (Newey-West, 10 lags) | -0.65 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0003 / -0.25 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.38 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.62 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.24 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.24 |
| Sharpe, net, traded one session later | 0.20 |
| Sharpe, net of the cost model ($100M) | -0.22 |
| annual return, net of 5 bps | 0.47% |
| daily turnover | 3.8% |
| cost-model cost a year | 1.38% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.27% / 0.99% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.62 | 0.59 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.12 | -0.16 |
| residual Sharpe after momentum and reversal | 0.58 | 0.65 |
| Sharpe, gross, returns clipped at ±30% | 0.62 | 0.61 |
| rank IC x 100 | -0.03 | -0.01 |
| IC t-stat | -0.65 | -0.32 |
| P&L t-stat, gross, unsmoothed | -0.38 | -0.50 |
| Sharpe, gross, best-net half-life | 0.62 | 0.59 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.24 | 0.25 |
| best-net half-life | 60 | 60 |
| style R² | 0.11 | 0.13 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.62 | **0.58** | 0.10 | -0.01 | 0.05 |
| unsmoothed (h0) | -0.12 | -0.03 | 0.06 | -0.15 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.16 | -0.14 | -0.08 | 0.06 | -0.02 | -0.14 | 0.21 | 0.00 | 0.11 | 0.14 | -0.05 | -0.06 | -0.01 | -0.04 | 0.03 | 0.11 | 0.30 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.94 | -0.12 | -3.47% | 2.76% | 21.9% |
| 2 | -0.55 | 0.06 | -1.86% | 1.83% | 14.5% |
| 5 | -0.40 | 0.15 | -1.21% | 1.42% | 11.3% |
| 10 | -0.22 | 0.28 | -0.60% | 1.08% | 8.6% |
| 20 | -0.03 | 0.42 | -0.06% | 0.77% | 6.1% |
| 40 | 0.16 | 0.56 | 0.33% | 0.56% | 4.4% |
| 60 | 0.24 | 0.62 | 0.47% | 0.48% | 3.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.03 | 0.02 | 0.03 | 0.08 | 0.06 | 0.12 | 0.10 | 0.09 | 0.10 | 0.07 | 0.07 | 0.07 | 0.08 | 0.07 | 0.06 | 0.08 | 0.07 | 0.06 | 0.05 | 0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.24 | 0.82 | 0.45 | -0.60 | -1.41 | 0.82 | 0.45 |
| 2013 | -0.33 | -0.58 | -1.05 | -1.35 | -2.54 | -0.58 | -1.05 |
| 2014 | 0.18 | 2.20 | 1.73 | 0.98 | -0.09 | 2.20 | 1.73 |
| 2015 | -0.02 | 1.29 | 0.87 | -0.47 | -1.40 | 1.29 | 0.87 |
| 2016 | -0.06 | 1.39 | 0.94 | -0.31 | -1.19 | 1.39 | 0.94 |
| 2017 | -0.16 | 3.29 | 2.88 | -0.23 | -1.10 | 3.29 | 2.88 |
| 2018 | 0.19 | 2.27 | 1.93 | 1.09 | 0.27 | 2.27 | 1.93 |
| 2019 | -0.12 | -1.15 | -1.55 | -0.16 | -0.96 | -1.15 | -1.55 |
| 2020 | 0.27 | -1.31 | -1.62 | 0.31 | -0.27 | -1.31 | -1.62 |
| 2021 | -0.01 | -0.54 | -0.89 | -0.72 | -1.41 | -0.54 | -0.89 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.62

- Top 1% of name-days: 82% of the gross P&L (23% of the absolute contributions); top 10 names: 7%.
- Returns clipped at ±30%: gross Sharpe 0.62 (return a year 1.14% against 1.21%).
- Against the market: long side 0.27% a year (Sharpe 0.17), short side 0.99% (Sharpe 0.58; positive = its names lagged the market); long share 22%. Raw: long 8.07%, short -6.87%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 59% | 0.72% | 0.59 | 0.25 |
| mid | 26% | 0.31% | 0.26 | 0.33 |
| high | 15% | 0.18% | 0.14 | 0.42 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ARNA@2004-01-02 | ARNA | 0.124% | 10.3% | 1308 |
| IMMU@2004-01-02 |  | 0.124% | 10.3% | 926 |
| KEYW@2010-10-01 | KEYW | 0.108% | 9.0% | 462 |
| TRWH@2019-03-29 | BALY | -0.094% | -7.8% | 442 |
| TSLA@2010-06-29 | TSLA | -0.093% | -7.7% | 2517 |
| PLUG@2004-01-02 | PLUG | 0.088% | 7.3% | 442 |
| PACB@2010-10-27 | PACB | -0.086% | -7.1% | 507 |
| PBYI@2012-10-19 | PBYI | -0.086% | -7.1% | 1810 |
| WLL@2004-01-02 | WLL | -0.082% | -6.8% | 1971 |
| ONNN@2004-01-02 | ON | 0.081% | 6.7% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-11-07 | SEND@2017-11-15 | SEND | 0.02441 | 35.5% | 0.8677% | 7.2% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00441 | 120.1% | -0.5294% | -4.4% |  |
| 2020-05-06 | BYND@2019-05-02 | BYND | 0.01788 | 26.0% | 0.4651% | 3.9% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00224 | 199.7% | 0.4466% | 3.7% |  |
| 2020-09-08 | CRBP@2015-04-16 | CRBP | -0.00557 | -75.9% | 0.4225% | 3.5% |  |
| 2018-04-23 | PRTA@2012-12-21 | PRTA | 0.00614 | -68.8% | -0.4224% | -3.5% |  |
| 2021-02-02 | AMC@2013-12-18 | AMC | -0.00887 | -41.2% | 0.3653% | 3.0% |  |
| 2012-05-15 | CSOD@2011-03-17 | CSOD | -0.02464 | 14.7% | -0.3620% | -3.0% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | -0.00481 | 74.6% | -0.3585% | -3.0% |  |
| 2012-06-27 | ARNA@2004-01-02 | ARNA | 0.01214 | 28.7% | 0.3485% | 2.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.12

- Top 1% of name-days: 164% of the gross P&L (14% of the absolute contributions); top 10 names: 92%.
- Returns clipped at ±30%: gross Sharpe -0.24 (return a year -0.86% against -0.45%).
- Against the market: long side -0.83% a year (Sharpe -0.30), short side 0.40% (Sharpe 0.13; positive = its names lagged the market); long share 190%. Raw: long 6.99%, short -7.44%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 9% | -0.04% | -0.02 | 0.23 |
| mid | 1% | -0.00% | -0.00 | 0.31 |
| high | 91% | -0.41% | -0.17 | 0.46 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PBYI@2012-10-19 | PBYI | -0.293% | 64.5% | 294 |
| VVUS@2004-01-02 | VVUS | 0.225% | -49.5% | 298 |
| IMMU@2004-01-02 | IMMU | 0.199% | -43.8% | 318 |
| PUMP@2017-03-17 | PUMP | -0.188% | 41.5% | 83 |
| SAVE@2011-05-26 | SAVE | -0.178% | 39.2% | 345 |
| PRTA@2012-12-21 | PRTA | -0.173% | 38.0% | 219 |
| SIG@2004-11-16 | SIG | -0.169% | 37.2% | 388 |
| MRTX@2013-07-15 | MRTX | 0.163% | -35.9% | 189 |
| SPWRA@2008-09-30 | SPWR | -0.142% | 31.2% | 547 |
| AMC@2013-12-18 | AMC | 0.137% | -30.2% | 214 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-02-23 | VVUS@2004-01-02 | VVUS | 0.02228 | 77.5% | 1.7275% | -38.1% |  |
| 2018-04-23 | PRTA@2012-12-21 | PRTA | 0.02294 | -68.8% | -1.5779% | 34.8% |  |
| 2019-05-09 | CNDTw@2016-12-13 | CNDT | -0.02517 | -38.8% | 0.9767% | -21.5% |  |
| 2017-05-22 | PBYI@2012-10-19 | PBYI | -0.02141 | 39.2% | -0.8381% | 18.5% |  |
| 2020-08-26 | CYRX@2015-07-24 | CYRX | 0.02924 | 27.9% | 0.8171% | -18.0% |  |
| 2019-10-15 | RETA@2016-05-26 | RETA | 0.01412 | 57.0% | 0.8047% | -17.7% |  |
| 2020-03-24 | CHEF@2011-07-28 | CHEF | 0.01428 | 55.2% | 0.7886% | -17.4% |  |
| 2015-09-29 | OVAS@2013-04-30 | OVAS | -0.01890 | -41.0% | 0.7746% | -17.1% |  |
| 2020-12-29 | ARCT@2017-11-16 | ARCT | -0.01415 | -54.2% | 0.7666% | -16.9% |  |
| 2021-01-26 | VIR@2019-10-11 | VIR | 0.01023 | 74.3% | 0.7606% | -16.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.11 | -0.06 | -0.07 |

## Trials

Trials in this window, every evaluation counted: **18,118**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
