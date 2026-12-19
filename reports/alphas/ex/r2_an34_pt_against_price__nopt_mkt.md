# r2_an34_pt_against_price__nopt_mkt

As nopt (no old target), market + style neutralisation.

Family AN, catalogue idea AN34; neutralisation: market+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.00** |
| Sharpe, gross, unsmoothed | -0.00 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.10 / 0.10 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.02 / -0.02 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -1702% / 16% / 360% |
| rank IC (1 session ahead), mean | -0.0005 |
| IC information ratio, annualised | -0.31 |
| IC t-stat (Newey-West, 10 lags) | -0.99 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0030 / -0.99 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.01 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | -0.00 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.28 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.28 |
| Sharpe, net, traded one session later | -0.42 |
| Sharpe, net of the cost model ($100M) | -1.63 |
| annual return, net of 5 bps | -2.03% |
| daily turnover | 14.1% |
| cost-model cost a year | 11.70% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -1.43% / 1.41% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 90% |

## Two neutralisations

Headline: **market+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: market. Correlation of their daily gross P&L: 0.43.

| metric | **market+style** (headline) | market |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.00 | -0.03 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | -0.00 | -0.03 |
| residual Sharpe after momentum and reversal | 0.10 | -0.01 |
| Sharpe, gross, returns clipped at ±30% | -0.02 | -0.03 |
| rank IC x 100 | -0.05 | -0.06 |
| IC t-stat | -0.99 | -0.97 |
| P&L t-stat, gross, unsmoothed | -0.01 | -0.08 |
| Sharpe, gross, best-net half-life | -0.00 | -0.09 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.28 | -0.22 |
| best-net half-life | 0 | 60 |
| style R² | 0.08 | 0.29 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (market+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.00 | **0.10** | -0.34 | 0.06 | 0.07 |
| unsmoothed (h0) | -0.00 | 0.10 | -0.34 | 0.06 | 0.07 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.09 | 0.10 | 0.03 | 0.00 | -0.01 | -0.03 | -0.23 | -0.03 | -0.05 | -0.08 | 0.10 | 0.10 | 0.11 | 0.07 | -0.04 | 0.08 | -0.23 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.28 | -0.00 | -2.03% | 1.78% | 14.1% |
| 2 | -0.47 | -0.25 | -3.23% | 1.27% | 10.0% |
| 5 | -0.50 | -0.31 | -3.27% | 1.02% | 8.1% |
| 10 | -0.43 | -0.26 | -2.65% | 0.83% | 6.6% |
| 20 | -0.45 | -0.29 | -2.54% | 0.66% | 5.2% |
| 40 | -0.40 | -0.24 | -1.93% | 0.52% | 4.1% |
| 60 | -0.37 | -0.21 | -1.65% | 0.47% | 3.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.05 | -0.06 | -0.09 | -0.09 | -0.11 | -0.14 | -0.14 | -0.13 | -0.11 | -0.09 | -0.07 | -0.05 | -0.07 | -0.06 | -0.04 | -0.02 | -0.06 | -0.04 | -0.01 | -0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.04 | -0.32 | -0.73 | -0.32 | -0.73 | -0.32 | -0.73 |
| 2013 | 0.06 | 0.03 | -0.27 | 0.03 | -0.27 | 0.03 | -0.27 |
| 2014 | -0.21 | 0.16 | -0.11 | 0.16 | -0.11 | 0.16 | -0.11 |
| 2015 | 0.10 | 0.65 | 0.40 | 0.65 | 0.40 | 0.65 | 0.40 |
| 2016 | -0.25 | -0.90 | -1.11 | -0.90 | -1.11 | -0.90 | -1.11 |
| 2017 | -0.06 | 0.71 | 0.50 | 0.71 | 0.50 | 0.71 | 0.50 |
| 2018 | -0.16 | -0.48 | -0.75 | -0.48 | -0.75 | -0.48 | -0.75 |
| 2019 | -0.08 | 0.31 | -0.04 | 0.31 | -0.04 | 0.31 | -0.04 |
| 2020 | 0.02 | -0.22 | -0.52 | -0.22 | -0.52 | -0.22 | -0.52 |
| 2021 | 0.02 | 0.11 | -0.17 | 0.11 | -0.17 | 0.11 | -0.17 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.00

- Top 1% of name-days: -1702% of the gross P&L (16% of the absolute contributions); top 10 names: 360%.
- Returns clipped at ±30%: gross Sharpe -0.02 (return a year -0.16% against -0.03%).
- Against the market: long side -1.43% a year (Sharpe -0.26), short side 1.41% (Sharpe 0.27; positive = its names lagged the market); long share 9227%. Raw: long 5.66%, short -5.69%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -955% | 0.25% | 0.10 | 0.12 |
| mid | -2696% | 0.71% | 0.17 | 0.27 |
| high | 3751% | -0.99% | -0.19 | 0.51 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | -0.412% | 1562.5% | 520 |
| ZONA@2004-01-02 | RPRX | 0.398% | -1507.0% | 42 |
| MW@2004-01-02 | TLRD | -0.384% | 1456.0% | 42 |
| FANG@2012-10-12 | FANG | 0.294% | -1113.8% | 431 |
| KPTI@2013-11-06 | KPTI | 0.282% | -1067.1% | 116 |
| AERI@2013-10-25 | AERI | -0.271% | 1027.5% | 162 |
| OAS@2010-06-17 | OAS | -0.258% | 975.9% | 287 |
| PRTA@2012-12-21 | PRTA | 0.256% | -970.0% | 84 |
| FCX@2004-01-02 | FCX | 0.251% | -951.4% | 579 |
| ARCT@2017-11-16 | ARCT | -0.250% | 947.9% | 96 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-12-08 | MW@2004-01-02 | TLRD | -0.10489 | 39.7% | -4.1611% | 1578.5% |  |
| 2018-04-23 | PRTA@2012-12-21 | PRTA | -0.05147 | -68.8% | 3.5405% | -1343.0% |  |
| 2016-06-13 | LNKD@2011-05-19 | LNKD | 0.06388 | 46.6% | 2.9791% | -1130.1% |  |
| 2018-02-14 | CMG@2006-01-26 | CMG | -0.17006 | 15.4% | -2.6104% | 990.2% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | -0.02552 | -81.2% | 2.0715% | -785.8% | yes |
| 2015-03-02 | LL@2007-11-09 | LL | -0.07074 | -25.1% | 1.7773% | -674.2% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | 0.02345 | 74.6% | 1.7493% | -663.6% |  |
| 2015-04-27 | AERI@2013-10-25 | AERI | -0.10245 | -16.9% | 1.7275% | -655.3% |  |
| 2021-01-07 | ARCT@2017-11-16 | ARCT | -0.04554 | 35.6% | -1.6235% | 615.8% |  |
| 2017-03-01 | FOLD@2007-05-31 | FOLD | 0.08335 | 17.1% | 1.4256% | -540.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.03 | 0.00 | -0.16 |

## Trials

Trials in this window, every evaluation counted: **92,339**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
