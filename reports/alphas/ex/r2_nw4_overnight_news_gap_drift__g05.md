# r2_nw4_overnight_news_gap_drift__g05

As main with |g| >= 0.5 (more events: the main is live on few sessions).

Family NW, catalogue idea NW4; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.32** |
| Sharpe, gross, unsmoothed | -0.32 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.30 / -0.30 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.37 / -0.37 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 41% / 15% / -5% |
| rank IC (1 session ahead), mean | -0.0010 |
| IC information ratio, annualised | -0.71 |
| IC t-stat (Newey-West, 10 lags) | -2.13 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0087 / -2.91 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.03 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.43 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.78 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.45 |
| Sharpe, net, traded one session later | -0.69 |
| Sharpe, net of the cost model ($100M) | -1.54 |
| annual return, net of 5 bps | -1.95% |
| daily turnover | 4.9% |
| cost-model cost a year | 2.61% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.54% / -0.51% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 81% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.32 | -0.22 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | -0.32 | -0.22 |
| residual Sharpe after momentum and reversal | -0.30 | -0.20 |
| Sharpe, gross, returns clipped at ±30% | -0.37 | -0.27 |
| rank IC x 100 | -0.10 | -0.09 |
| IC t-stat | -2.13 | -1.92 |
| P&L t-stat, gross, unsmoothed | -1.03 | -0.69 |
| Sharpe, gross, best-net half-life | -0.43 | -0.33 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.78 | -0.62 |
| best-net half-life | 60 | 60 |
| style R² | 0.05 | 0.03 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.32 | **-0.30** | 0.05 | -0.10 | 0.00 |
| unsmoothed (h0) | -0.32 | -0.30 | 0.05 | -0.10 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.07 | 0.05 | 0.02 | -0.04 | 0.09 | 0.16 | -0.02 | 0.05 | 0.04 | -0.05 | -0.04 | -0.01 | 0.00 | 0.05 | 0.05 | -0.95 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.45 | -0.32 | -15.33% | 11.76% | 93.4% |
| 2 | -1.25 | -0.42 | -8.16% | 5.19% | 41.2% |
| 5 | -1.01 | -0.37 | -4.59% | 2.67% | 21.2% |
| 10 | -0.92 | -0.39 | -3.19% | 1.59% | 12.6% |
| 20 | -0.83 | -0.39 | -2.33% | 0.98% | 7.8% |
| 40 | -0.80 | -0.42 | -2.01% | 0.70% | 5.5% |
| 60 | -0.78 | -0.43 | -1.95% | 0.61% | 4.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.10 | -0.03 | -0.01 | -0.04 | -0.05 | -0.08 | -0.01 | 0.01 | -0.01 | -0.05 | -0.01 | 0.03 | 0.01 | 0.04 | 0.03 | 0.01 | 0.05 | -0.05 | -0.04 | -0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.17 | -0.15 | -1.77 | -0.15 | -1.77 | -0.84 | -1.31 |
| 2013 | -0.07 | 0.69 | -0.74 | 0.69 | -0.74 | 1.12 | 0.70 |
| 2014 | -0.27 | -1.76 | -3.19 | -1.76 | -3.19 | -1.59 | -1.86 |
| 2015 | -0.14 | -0.97 | -2.24 | -0.97 | -2.24 | 0.54 | 0.14 |
| 2016 | -0.11 | -1.43 | -2.34 | -1.43 | -2.34 | -1.37 | -1.79 |
| 2017 | -0.17 | 1.13 | -0.06 | 1.13 | -0.06 | 1.29 | 0.95 |
| 2018 | -0.01 | -0.50 | -1.69 | -0.50 | -1.69 | -0.57 | -0.95 |
| 2019 | -0.23 | 1.51 | 0.62 | 1.51 | 0.62 | -0.73 | -1.04 |
| 2020 | 0.03 | 0.06 | -0.85 | 0.06 | -0.85 | -1.52 | -1.82 |
| 2021 | -0.25 | -0.84 | -1.79 | -0.84 | -1.79 | 0.13 | -0.20 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.32

- Top 1% of name-days: 41% of the gross P&L (15% of the absolute contributions); top 10 names: -5%.
- Returns clipped at ±30%: gross Sharpe -0.37 (return a year -3.68% against -3.36%).
- Against the market: long side -4.97% a year (Sharpe -0.66), short side 1.60% (Sharpe 0.19; positive = its names lagged the market); long share 147%. Raw: long 1.85%, short -5.21%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -93% | 3.12% | 0.48 | 0.21 |
| mid | 97% | -3.27% | -0.46 | 0.27 |
| high | 95% | -3.20% | -0.58 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | -0.969% | 28.9% | 145 |
| NLNK@2011-11-11 | NLNK | 0.872% | -26.0% | 36 |
| RETA@2016-05-26 | RETA | 0.711% | -21.2% | 24 |
| NVAX@2004-01-02 | NVAX | -0.492% | 14.6% | 76 |
| ARIA@2004-01-02 | ARIA | 0.459% | -13.7% | 130 |
| ESPR@2013-06-26 | ESPR | -0.429% | 12.8% | 53 |
| ARCT@2017-11-16 | ARCT | 0.423% | -12.6% | 12 |
| HRTX@2014-01-23 | HRTX | -0.413% | 12.3% | 60 |
| PTIE@2004-01-02 | SAVA | 0.384% | -11.4% | 15 |
| TCDA@2018-06-28 | TCDA | -0.382% | 11.4% | 8 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-04-22 | AVII@2004-01-02 | SRPT | -0.14472 | 35.7% | -5.1609% | 15.4% |  |
| 2019-10-15 | RETA@2016-05-26 | RETA | 0.08065 | 57.0% | 4.5964% | -13.7% |  |
| 2016-09-19 | AVII@2004-01-02 | SRPT | -0.05770 | 73.9% | -4.2614% | 12.7% |  |
| 2021-08-03 | ARCT@2017-11-16 | ARCT | 0.05637 | 68.1% | 3.8367% | -11.4% |  |
| 2012-06-21 | ONXX@2004-01-02 | ONXX | -0.07859 | 43.1% | -3.3848% | 10.1% |  |
| 2015-08-18 | OMER@2009-10-08 | OMER | 0.04671 | 72.0% | 3.3646% | -10.0% |  |
| 2016-02-26 | PTCT@2013-06-20 | PTCT | -0.10649 | -29.4% | 3.1325% | -9.3% |  |
| 2020-10-30 | TCDA@2018-06-28 | TCDA | -0.10551 | 28.8% | -3.0422% | 9.1% |  |
| 2018-09-20 | CRBP@2015-04-16 | CRBP | 0.05596 | 53.6% | 3.0008% | -8.9% |  |
| 2013-10-11 | ARIA@2004-01-02 | ARIA | -0.13364 | -21.3% | 2.8408% | -8.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.01 | -0.17 | -0.12 |

## Trials

Trials in this window, every evaluation counted: **41,568**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
