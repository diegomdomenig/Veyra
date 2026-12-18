# r2_nw8_soft_news_reversal__anaonly

Variant c: minus z[k] where every non-LIST article of k is an analyst item (ANAONLY), |z[k]| >= 1, decayed over k+1 .. k+5 (a positive result means reversal).

Family NW, catalogue idea NW8; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.13** |
| Sharpe, gross, unsmoothed | -0.13 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.41 / -0.41 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.09 / -0.09 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 305% / 14% / 168% |
| rank IC (1 session ahead), mean | 0.0004 |
| IC information ratio, annualised | 0.28 |
| IC t-stat (Newey-West, 10 lags) | 0.83 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0001 / -0.04 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.40 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.22 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.64 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.86 |
| Sharpe, net, traded one session later | -0.62 |
| Sharpe, net of the cost model ($100M) | -1.14 |
| annual return, net of 5 bps | -1.26% |
| daily turnover | 4.6% |
| cost-model cost a year | 1.56% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.08% / -0.51% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.13 | -0.10 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | -0.13 | -0.10 |
| residual Sharpe after momentum and reversal | -0.41 | -0.44 |
| Sharpe, gross, returns clipped at ±30% | -0.09 | -0.04 |
| rank IC x 100 | 0.04 | 0.08 |
| IC t-stat | 0.83 | 1.52 |
| P&L t-stat, gross, unsmoothed | -0.40 | -0.32 |
| Sharpe, gross, best-net half-life | -0.22 | -0.24 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.64 | -0.58 |
| best-net half-life | 60 | 60 |
| style R² | 0.34 | 0.39 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.13 | **-0.41** | -0.08 | 0.56 | 0.12 |
| unsmoothed (h0) | -0.13 | -0.41 | -0.08 | 0.56 | 0.12 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.16 | 0.18 | -0.05 | -0.08 | 0.04 | 0.12 | -0.47 | -0.17 | -0.18 | -0.15 | 0.29 | 0.26 | 0.26 | 0.23 | -0.17 | 0.34 | -1.03 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.86 | -0.13 | -11.26% | 10.20% | 81.0% |
| 2 | -1.52 | -0.31 | -6.23% | 4.71% | 37.4% |
| 5 | -1.25 | -0.29 | -3.83% | 2.70% | 21.4% |
| 10 | -0.96 | -0.20 | -2.41% | 1.65% | 13.1% |
| 20 | -0.74 | -0.16 | -1.61% | 1.02% | 8.1% |
| 40 | -0.65 | -0.18 | -1.29% | 0.68% | 5.4% |
| 60 | -0.64 | -0.22 | -1.26% | 0.58% | 4.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.04 | 0.03 | -0.04 | -0.04 | -0.04 | -0.04 | -0.01 | 0.00 | 0.03 | 0.03 | 0.03 | -0.07 | -0.13 | -0.11 | -0.11 | -0.03 | 0.05 | 0.06 | 0.04 | 0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.11 | -0.79 | -2.91 | -0.79 | -2.91 | 0.31 | -0.22 |
| 2013 | 0.07 | -0.93 | -3.49 | -0.93 | -3.49 | -1.63 | -2.20 |
| 2014 | 0.03 | -1.28 | -3.36 | -1.28 | -3.36 | -1.47 | -1.91 |
| 2015 | 0.03 | -0.09 | -1.67 | -0.09 | -1.67 | -2.14 | -2.57 |
| 2016 | 0.14 | 0.71 | -1.20 | 0.71 | -1.20 | 2.11 | 1.61 |
| 2017 | 0.08 | -1.11 | -3.06 | -1.11 | -3.06 | -2.29 | -2.80 |
| 2018 | 0.08 | -0.53 | -2.59 | -0.53 | -2.59 | 0.25 | -0.17 |
| 2019 | 0.07 | 0.53 | -1.14 | 0.53 | -1.14 | 1.33 | 0.85 |
| 2020 | 0.10 | 1.42 | 0.37 | 1.42 | 0.37 | 0.94 | 0.66 |
| 2021 | -0.08 | -1.04 | -2.81 | -1.04 | -2.81 | -0.96 | -1.39 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.13

- Top 1% of name-days: 305% of the gross P&L (14% of the absolute contributions); top 10 names: 168%.
- Returns clipped at ±30%: gross Sharpe -0.09 (return a year -0.53% against -0.81%).
- Against the market: long side -0.65% a year (Sharpe -0.13), short side -0.14% (Sharpe -0.03; positive = its names lagged the market); long share 83%. Raw: long 7.20%, short -8.01%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -185% | 1.50% | 0.47 | 0.20 |
| mid | 158% | -1.28% | -0.35 | 0.31 |
| high | 127% | -1.03% | -0.25 | 0.48 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ARCT@2017-11-16 | ARCT | -0.595% | 73.4% | 17 |
| SQ@2015-11-19 | SQ | -0.318% | 39.2% | 234 |
| HZNP@2011-07-28 | HZNP | -0.249% | 30.7% | 60 |
| TGI@2004-01-02 | TGI | 0.228% | -28.1% | 143 |
| FNSR@2004-01-02 | FNSR | -0.216% | 26.6% | 166 |
| LNKD@2011-05-19 | LNKD | -0.210% | 25.9% | 142 |
| CMRX@2013-04-11 | CMRX | -0.206% | 25.4% | 21 |
| ICPT@2012-10-11 | ICPT | 0.194% | -23.9% | 182 |
| BLOX@2012-04-20 | BLOX | 0.188% | -23.2% | 30 |
| ANGI@2011-11-17 | ANGI | -0.182% | 22.5% | 139 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-12-29 | ARCT@2017-11-16 | ARCT | 0.10764 | -54.2% | -5.8305% | 72.0% |  |
| 2021-10-01 | OMER@2009-10-08 | OMER | 0.05365 | -38.1% | -2.0424% | 25.2% |  |
| 2015-12-01 | BLOX@2012-04-20 | BLOX | 0.08480 | 22.0% | 1.8662% | -23.1% |  |
| 2015-12-01 | TERP@2014-07-18 | TERP | 0.05491 | 32.6% | 1.7905% | -22.1% |  |
| 2017-09-20 | ALNY@2004-05-28 | ALNY | 0.03417 | 51.7% | 1.7666% | -21.8% |  |
| 2019-09-09 | ACAD@2004-05-27 | ACAD | 0.02699 | 63.2% | 1.7067% | -21.1% |  |
| 2015-09-28 | HZNP@2011-07-28 | HZNP | 0.07806 | -21.0% | -1.6363% | 20.2% |  |
| 2017-06-19 | CLVS@2011-11-16 | CLVS | -0.03371 | 46.5% | -1.5691% | 19.4% |  |
| 2015-09-30 | CUDA@2013-11-06 | CUDA | 0.04622 | -33.8% | -1.5643% | 19.3% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | -0.02089 | 74.6% | -1.5584% | 19.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.08 | 0.09 | -0.01 |

## Trials

Trials in this window, every evaluation counted: **63,737**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
