# r2_fl31_voluntary_disclosure_abnormal__level

FL31 level (no own baseline): the firm's count of voluntary 8-Ks (items within 7.01, 8.01, 9.01; non-earnings, non-M&A) known on rows t-63 .. t-1.

Family FL, catalogue idea FL31; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.52** |
| Sharpe, gross, unsmoothed | -0.52 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.48 / -0.48 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.59 / -0.59 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -11% / 11% / -34% |
| rank IC (1 session ahead), mean | -0.0011 |
| IC information ratio, annualised | -0.71 |
| IC t-stat (Newey-West, 10 lags) | -2.20 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 61% |
| event IC (scored names only), mean / t-stat | -0.0018 / -1.42 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.63 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.56 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.00 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.32 |
| Sharpe, net, traded one session later | -1.02 |
| Sharpe, net of the cost model ($100M) | -1.38 |
| annual return, net of 5 bps | -1.21% |
| daily turnover | 2.3% |
| cost-model cost a year | 0.74% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.55% / -0.13% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.52 | -0.38 |
| best-gross half-life | 0 | 60 |
| Sharpe, gross, unsmoothed | -0.52 | -0.40 |
| residual Sharpe after momentum and reversal | -0.48 | -0.39 |
| Sharpe, gross, returns clipped at ±30% | -0.59 | -0.46 |
| rank IC x 100 | -0.11 | -0.05 |
| IC t-stat | -2.20 | -0.90 |
| P&L t-stat, gross, unsmoothed | -1.63 | -1.27 |
| Sharpe, gross, best-net half-life | -0.56 | -0.38 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.00 | -0.80 |
| best-net half-life | 60 | 60 |
| style R² | 0.18 | 0.21 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.52 | **-0.48** | -0.06 | 0.01 | 0.06 |
| unsmoothed (h0) | -0.52 | -0.48 | -0.06 | 0.01 | 0.06 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.08 | 0.10 | -0.12 | -0.10 | 0.08 | 0.04 | -0.30 | -0.05 | -0.26 | -0.01 | 0.21 | 0.20 | 0.09 | 0.23 | -0.17 | 0.18 | -1.18 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.32 | -0.52 | -1.35% | 0.57% | 4.5% |
| 2 | -1.23 | -0.56 | -1.28% | 0.45% | 3.6% |
| 5 | -1.20 | -0.58 | -1.26% | 0.41% | 3.2% |
| 10 | -1.16 | -0.57 | -1.24% | 0.37% | 3.0% |
| 20 | -1.12 | -0.58 | -1.24% | 0.34% | 2.7% |
| 40 | -1.06 | -0.58 | -1.24% | 0.31% | 2.4% |
| 60 | -1.00 | -0.56 | -1.21% | 0.29% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.11 | -0.10 | -0.11 | -0.10 | -0.10 | -0.11 | -0.11 | -0.12 | -0.12 | -0.12 | -0.12 | -0.11 | -0.11 | -0.12 | -0.13 | -0.13 | -0.12 | -0.12 | -0.11 | -0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.08 | 1.21 | 0.34 | 1.21 | 0.34 | 1.27 | 0.80 |
| 2013 | -0.23 | -1.39 | -2.46 | -1.39 | -2.46 | 0.09 | -0.47 |
| 2014 | -0.17 | -0.28 | -1.24 | -0.28 | -1.24 | -0.99 | -1.50 |
| 2015 | -0.28 | -1.66 | -2.54 | -1.66 | -2.54 | -1.32 | -1.83 |
| 2016 | -0.07 | -0.87 | -1.70 | -0.87 | -1.70 | -0.13 | -0.59 |
| 2017 | 0.04 | -0.17 | -1.07 | -0.17 | -1.07 | -0.45 | -0.98 |
| 2018 | -0.30 | -1.57 | -2.43 | -1.57 | -2.43 | -1.97 | -2.45 |
| 2019 | 0.11 | -0.06 | -0.95 | -0.06 | -0.95 | 0.48 | -0.02 |
| 2020 | -0.14 | -0.59 | -1.20 | -0.59 | -1.20 | -1.89 | -2.24 |
| 2021 | -0.10 | -0.09 | -0.77 | -0.09 | -0.77 | -0.03 | -0.39 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.52

- Top 1% of name-days: -11% of the gross P&L (11% of the absolute contributions); top 10 names: -34%.
- Returns clipped at ±30%: gross Sharpe -0.59 (return a year -0.58% against -0.53%).
- Against the market: long side -0.30% a year (Sharpe -0.41), short side -0.20% (Sharpe -0.47; positive = its names lagged the market); long share 60%. Raw: long 7.55%, short -8.08%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 48% | -0.25% | -0.40 | 0.32 |
| mid | 53% | -0.28% | -0.43 | 0.33 |
| high | -1% | 0.00% | 0.01 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.040% | 7.6% | 2285 |
| OMI@2004-01-02 | OMI | 0.037% | -7.0% | 2367 |
| NVAX@2004-01-02 | NVAX | 0.034% | -6.5% | 985 |
| PCYC@2004-01-02 |  | 0.032% | -6.1% | 857 |
| DW@2004-01-02 | LCII | 0.029% | -5.6% | 2517 |
| PETS@2004-01-23 | PETS | 0.028% | -5.4% | 2517 |
| PRTA@2012-12-21 | PRTA | 0.028% | -5.3% | 1911 |
| BR.Tw@2007-03-22 | BR | 0.028% | -5.3% | 2517 |
| TPX@2004-01-02 | TPX | 0.028% | -5.2% | 2517 |
| TSLA@2010-06-29 | TSLA | -0.026% | 5.0% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00108 | 199.7% | 0.2158% | -4.1% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00059 | 281.1% | -0.1649% | 3.1% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00046 | 295.4% | 0.1371% | -2.6% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00053 | 230.9% | 0.1223% | -2.3% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00091 | 130.4% | 0.1185% | -2.2% |  |
| 2020-07-21 | OMI@2004-01-02 | OMI | 0.00131 | 81.4% | 0.1066% | -2.0% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | 0.00108 | 86.9% | 0.0935% | -1.8% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00091 | 98.0% | 0.0892% | -1.7% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | 0.00115 | 76.3% | 0.0875% | -1.7% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | 0.00119 | 70.5% | 0.0837% | -1.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.11 | -0.13 | -0.01 |

## Trials

Trials in this window, every evaluation counted: **31,670**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
