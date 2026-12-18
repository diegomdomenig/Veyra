# r2_nw8_soft_news_reversal__kquiet

As main with no non-LIST CORP article known by 15:30 of k+1 (no hard story arrived after the soft day).

Family NW, catalogue idea NW8; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.15** |
| Sharpe, gross, unsmoothed | 0.12 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.03 / -0.02 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.08 / 0.02 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 26% / 34% / -49% |
| rank IC (1 session ahead), mean | -0.0002 |
| IC information ratio, annualised | -0.12 |
| IC t-stat (Newey-West, 10 lags) | -0.35 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0027 / -0.83 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.40 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.15 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.19 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.23 |
| Sharpe, net, traded one session later | -0.18 |
| Sharpe, net of the cost model ($100M) | -0.70 |
| annual return, net of 5 bps | -0.52% |
| daily turnover | 5.2% |
| cost-model cost a year | 2.02% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.32% / 0.09% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 79% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.79.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.15 | 0.34 |
| best-gross half-life | 20 | 0 |
| Sharpe, gross, unsmoothed | 0.12 | 0.34 |
| residual Sharpe after momentum and reversal | 0.03 | 0.16 |
| Sharpe, gross, returns clipped at ±30% | 0.08 | 0.26 |
| rank IC x 100 | -0.02 | 0.03 |
| IC t-stat | -0.35 | 0.68 |
| P&L t-stat, gross, unsmoothed | 0.40 | 1.28 |
| Sharpe, gross, best-net half-life | 0.15 | 0.11 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.19 | -0.14 |
| best-net half-life | 40 | 60 |
| style R² | 0.05 | 0.12 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.15 | **0.03** | -0.06 | 0.17 | 0.05 |
| unsmoothed (h0) | 0.12 | -0.02 | 0.02 | 0.48 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.10 | 0.08 | 0.00 | -0.06 | 0.01 | 0.06 | -0.13 | -0.14 | -0.04 | -0.09 | 0.03 | 0.08 | 0.07 | 0.07 | -0.00 | 0.05 | -0.38 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.81 | 0.12 | -8.27% | 9.30% | 73.8% |
| 2 | -0.96 | -0.31 | -6.76% | 4.38% | 34.8% |
| 5 | -0.65 | -0.11 | -3.27% | 2.46% | 19.5% |
| 10 | -0.49 | -0.04 | -1.93% | 1.52% | 12.1% |
| 20 | -0.23 | 0.15 | -0.71% | 0.93% | 7.3% |
| 40 | -0.19 | 0.15 | -0.52% | 0.66% | 5.2% |
| 60 | -0.21 | 0.11 | -0.54% | 0.57% | 4.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.02 | -0.06 | -0.11 | -0.00 | 0.02 | 0.04 | -0.01 | -0.01 | -0.03 | 0.01 | 0.02 | 0.02 | 0.03 | 0.06 | 0.05 | 0.01 | 0.06 | -0.05 | -0.02 | 0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.15 | -0.43 | -0.79 | -0.60 | -1.88 | -0.19 | -0.50 |
| 2013 | 0.07 | 1.15 | 0.54 | 2.31 | 0.87 | 0.91 | 0.40 |
| 2014 | 0.01 | 0.36 | -0.30 | -1.74 | -3.46 | 1.04 | 0.43 |
| 2015 | -0.28 | -0.83 | -1.28 | -0.42 | -1.57 | -0.65 | -1.05 |
| 2016 | 0.24 | -0.99 | -1.37 | -0.04 | -1.00 | -0.63 | -1.00 |
| 2017 | -0.09 | 1.37 | 0.96 | 0.03 | -1.48 | 1.30 | 0.95 |
| 2018 | 0.04 | 0.44 | 0.09 | 0.74 | -0.42 | 0.19 | -0.11 |
| 2019 | 0.01 | -1.44 | -1.72 | 1.47 | 0.74 | -1.36 | -1.61 |
| 2020 | 0.01 | 0.82 | 0.50 | 0.34 | -0.25 | 0.56 | 0.28 |
| 2021 | 0.03 | 1.22 | 0.84 | -0.80 | -1.48 | 0.74 | 0.40 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.15

- Top 1% of name-days: 26% of the gross P&L (34% of the absolute contributions); top 10 names: -49%.
- Returns clipped at ±30%: gross Sharpe 0.08 (return a year 0.22% against 0.47%).
- Against the market: long side 0.41% a year (Sharpe 0.13), short side 0.08% (Sharpe 0.03; positive = its names lagged the market); long share 84%. Raw: long 8.27%, short -7.80%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -40% | -0.19% | -0.12 | 0.18 |
| mid | 162% | 0.76% | 0.40 | 0.28 |
| high | -22% | -0.10% | -0.05 | 0.54 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | 0.217% | 46.2% | 966 |
| FSLR@2006-11-17 | FSLR | -0.177% | -37.7% | 2517 |
| WVE@2015-11-11 | WVE | -0.146% | -31.2% | 615 |
| BODY@2010-10-15 | BODY | -0.143% | -30.5% | 398 |
| DB@2004-01-02 | DB | 0.136% | 28.9% | 2517 |
| ROKU@2017-09-28 | ROKU | -0.121% | -25.7% | 805 |
| CCXI@2012-02-08 | CCXI | 0.119% | 25.4% | 409 |
| PLUG@2004-01-02 | PLUG | -0.115% | -24.6% | 400 |
| DALw@2007-04-26 | DAL | 0.111% | 23.7% | 2517 |
| SGMS@2004-01-02 | SGMS | -0.110% | -23.5% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-05-04 | BODY@2010-10-15 | BODY | 0.02769 | -48.6% | -1.3443% | -28.7% |  |
| 2020-12-02 | FCEL@2004-01-02 | FCEL | 0.06321 | -20.0% | -1.2643% | -27.0% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00724 | 120.1% | 0.8696% | 18.5% |  |
| 2019-04-16 | WVE@2015-11-11 | WVE | 0.03075 | -28.1% | -0.8632% | -18.4% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | 0.00881 | 96.0% | 0.8458% | 18.0% |  |
| 2019-06-04 | ZYNE@2015-08-05 | ZYNE | -0.06617 | 12.7% | -0.8414% | -17.9% |  |
| 2019-12-30 | WVE@2015-11-11 | WVE | 0.01633 | -49.5% | -0.8077% | -17.2% |  |
| 2017-01-09 | ARIA@2004-01-02 | ARIA | 0.01049 | 72.9% | 0.7639% | 16.3% |  |
| 2017-11-06 | TACX@2004-01-27 | HMNY | -0.01505 | 47.2% | -0.7096% | -15.1% |  |
| 2017-12-22 | RXDX@2014-03-14 | RXDX | 0.00966 | 72.7% | 0.7023% | 15.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.12

- Top 1% of name-days: 245% of the gross P&L (17% of the absolute contributions); top 10 names: 51%.
- Returns clipped at ±30%: gross Sharpe 0.02 (return a year 0.20% against 1.23%).
- Against the market: long side 3.21% a year (Sharpe 0.42), short side -1.95% (Sharpe -0.24; positive = its names lagged the market); long share 256%. Raw: long 9.40%, short -8.17%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 18% | 0.23% | 0.04 | 0.12 |
| mid | 111% | 1.37% | 0.23 | 0.20 |
| high | -29% | -0.36% | -0.05 | 0.46 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CYRX@2015-07-24 | CYRX | -0.807% | -65.5% | 14 |
| AMC@2013-12-18 | AMC | -0.702% | -57.0% | 58 |
| GBT@2015-08-12 | GBT | 0.678% | 55.0% | 79 |
| RARX@2016-10-26 | RARX | 0.636% | 51.6% | 5 |
| BA@2004-01-02 | BA | -0.544% | -44.2% | 355 |
| AIMT@2015-08-06 | AIMT | 0.478% | 38.8% | 33 |
| BLUE@2013-06-19 | BLUE | -0.477% | -38.7% | 84 |
| TLRY@2018-07-19 | TLRY | 0.475% | 38.6% | 49 |
| TTWO@2004-01-02 | TTWO | 0.450% | 36.5% | 173 |
| CYTK@2004-04-29 | CYTK | 0.444% | 36.0% | 56 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.08048 | 95.2% | -7.6636% | -62.3% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | 0.06189 | 101.1% | 6.2568% | 50.8% |  |
| 2020-08-26 | CYRX@2015-07-24 | CYRX | -0.20753 | 27.9% | -5.7989% | -47.1% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.02633 | 171.6% | 4.5181% | 36.7% |  |
| 2021-06-02 | BBBY@2004-01-02 | BBBY | -0.06771 | 62.1% | -4.2051% | -34.2% |  |
| 2020-11-06 | GBT@2015-08-12 | GBT | -0.10755 | -36.7% | 3.9421% | 32.0% |  |
| 2015-06-01 | SINA@2004-01-02 | SINA | 0.16569 | 23.3% | 3.8565% | 31.3% |  |
| 2020-10-08 | CYTK@2004-04-29 | CYTK | -0.08306 | -42.1% | 3.5005% | 28.4% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | 0.03478 | 92.6% | 3.2212% | 26.2% |  |
| 2016-03-01 | PTCT@2013-06-20 | PTCT | 0.10551 | -30.5% | -3.2128% | -26.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.06 | -0.05 | 0.02 |

## Trials

Trials in this window, every evaluation counted: **65,648**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
