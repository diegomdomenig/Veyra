# r2_nw73_stale_news_fade__small

As main, small half only (market-cap rank > 1,000).

Family NW, catalogue idea NW73; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.00** |
| Sharpe, gross, unsmoothed | -0.00 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.17 / -0.17 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.07 / -0.07 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -125003% / 15% / -43364% |
| rank IC (1 session ahead), mean | -0.0008 |
| IC information ratio, annualised | -0.50 |
| IC t-stat (Newey-West, 10 lags) | -1.61 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 7% |
| event IC (scored names only), mean / t-stat | -0.0036 / -1.34 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.00 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.15 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.44 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.02 |
| Sharpe, net, traded one session later | -0.46 |
| Sharpe, net of the cost model ($100M) | -1.35 |
| annual return, net of 5 bps | -1.50% |
| daily turnover | 5.9% |
| cost-model cost a year | 3.90% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.34% / -0.83% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.00 | -0.10 |
| best-gross half-life | 0 | 10 |
| Sharpe, gross, unsmoothed | -0.00 | -0.11 |
| residual Sharpe after momentum and reversal | -0.17 | -0.29 |
| Sharpe, gross, returns clipped at ±30% | -0.07 | -0.08 |
| rank IC x 100 | -0.08 | -0.09 |
| IC t-stat | -1.61 | -1.53 |
| P&L t-stat, gross, unsmoothed | -0.00 | -0.33 |
| Sharpe, gross, best-net half-life | -0.15 | -0.14 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.44 | -0.40 |
| best-net half-life | 60 | 60 |
| style R² | 0.19 | 0.24 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.00 | **-0.17** | -0.06 | 0.64 | 0.05 |
| unsmoothed (h0) | -0.00 | -0.17 | -0.06 | 0.64 | 0.05 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.25 | 0.24 | -0.01 | -0.05 | 0.01 | 0.10 | -0.31 | -0.13 | -0.12 | -0.19 | 0.14 | 0.18 | 0.12 | 0.17 | -0.09 | 0.19 | -0.70 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.02 | -0.00 | -10.88% | 10.63% | 84.4% |
| 2 | -0.89 | -0.21 | -6.76% | 4.93% | 39.1% |
| 5 | -0.66 | -0.13 | -3.82% | 2.84% | 22.6% |
| 10 | -0.54 | -0.10 | -2.53% | 1.79% | 14.2% |
| 20 | -0.56 | -0.20 | -2.22% | 1.17% | 9.3% |
| 40 | -0.52 | -0.21 | -1.84% | 0.85% | 6.7% |
| 60 | -0.44 | -0.15 | -1.50% | 0.75% | 5.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.08 | -0.03 | -0.06 | -0.04 | -0.05 | -0.07 | 0.07 | 0.11 | 0.06 | 0.01 | -0.01 | -0.11 | 0.02 | 0.05 | 0.03 | -0.03 | -0.06 | -0.05 | -0.04 | 0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.08 | 0.76 | -0.38 | 0.76 | -0.38 | -0.27 | -0.59 |
| 2013 | -0.09 | -1.87 | -3.35 | -1.87 | -3.35 | -0.11 | -0.46 |
| 2014 | -0.06 | -0.48 | -1.95 | -0.48 | -1.95 | 0.63 | 0.31 |
| 2015 | -0.14 | 1.17 | 0.17 | 1.17 | 0.17 | -1.25 | -1.56 |
| 2016 | -0.03 | 0.21 | -0.71 | 0.21 | -0.71 | 0.83 | 0.52 |
| 2017 | -0.33 | -2.46 | -3.53 | -2.46 | -3.53 | -1.70 | -1.97 |
| 2018 | 0.11 | 1.95 | 0.88 | 1.95 | 0.88 | -0.30 | -0.58 |
| 2019 | 0.00 | -0.18 | -1.16 | -0.18 | -1.16 | -1.82 | -2.11 |
| 2020 | -0.17 | 0.37 | -0.41 | 0.37 | -0.41 | 1.26 | 1.03 |
| 2021 | -0.01 | -0.26 | -1.13 | -0.26 | -1.13 | 0.56 | 0.28 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.00

- Top 1% of name-days: -125003% of the gross P&L (15% of the absolute contributions); top 10 names: -43364%.
- Returns clipped at ±30%: gross Sharpe -0.07 (return a year -0.66% against -0.00%).
- Against the market: long side -2.57% a year (Sharpe -0.28), short side 2.53% (Sharpe 0.30; positive = its names lagged the market); long share 6754%. Raw: long 5.25%, short -5.25%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -20388% | 0.87% | 0.13 | 0.45 |
| mid | 20090% | -0.86% | -0.11 | 0.46 |
| high | 397% | -0.02% | -0.00 | 0.08 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| HRTX@2014-01-23 | HRTX | 0.908% | -21282.7% | 147 |
| AVII@2004-01-02 | SRPT | 0.838% | -19654.1% | 331 |
| VVUS@2004-01-02 | VVUS | 0.524% | -12294.1% | 168 |
| GME@2004-01-02 | GME | -0.447% | 10477.1% | 36 |
| CCXI@2012-02-08 | CCXI | -0.423% | 9921.6% | 38 |
| BAS@2005-12-09 | BAS | 0.414% | -9712.0% | 176 |
| CYTK@2004-04-29 | CYTK | 0.405% | -9501.4% | 211 |
| TLRY@2018-07-19 | TLRY | 0.391% | -9175.6% | 83 |
| KPTI@2013-11-06 | KPTI | -0.382% | 8951.5% | 286 |
| AERI@2013-10-25 | AERI | -0.380% | 8905.7% | 199 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-02-23 | VVUS@2004-01-02 | VVUS | 0.06481 | 77.5% | 5.0247% | -11793.2% |  |
| 2021-05-07 | CCXI@2012-02-08 | CCXI | 0.07301 | -61.9% | -4.5230% | 10615.6% |  |
| 2016-09-19 | AVII@2004-01-02 | SRPT | 0.05604 | 73.9% | 4.1389% | -9714.1% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.02864 | 134.8% | -3.8615% | 9063.1% |  |
| 2015-10-16 | ZFGN@2014-06-19 | ZFGN | -0.06624 | -50.7% | 3.3595% | -7884.9% |  |
| 2015-09-28 | HRTX@2014-01-23 | HRTX | -0.14245 | -23.5% | 3.3466% | -7854.5% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | 0.03342 | 97.6% | 3.2628% | -7657.9% |  |
| 2020-10-08 | CYTK@2004-04-29 | CYTK | -0.07353 | -42.1% | 3.0987% | -7272.9% |  |
| 2020-12-29 | ARCT@2017-11-16 | ARCT | 0.05451 | -54.2% | -2.9526% | 6930.0% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | 0.03421 | -84.5% | -2.8919% | 6787.4% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.08 | -0.16 | 0.10 |

## Trials

Trials in this window, every evaluation counted: **84,051**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
