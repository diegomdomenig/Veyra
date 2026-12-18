# r2_lc11_passenger_rev__both_xsic

As both, movers in another SIC2 only.

Family LC, catalogue idea LC11; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.04** |
| Sharpe, gross, unsmoothed | 0.04 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.05 / -0.05 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.10 / 0.10 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -72% / 55% / -48% |
| rank IC (1 session ahead), mean | 0.0013 |
| IC information ratio, annualised | 0.18 |
| IC t-stat (Newey-West, 10 lags) | 0.54 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 100% |
| event IC (scored names only), mean / t-stat | 0.0190 / 0.91 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.11 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | -0.27 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.67 |
| Sharpe, net of 5 bps/side, best-gross half-life | -2.05 |
| Sharpe, net, traded one session later | -0.66 |
| Sharpe, net of the cost model ($100M) | -1.38 |
| annual return, net of 5 bps | -1.90% |
| daily turnover | 7.1% |
| cost-model cost a year | 3.00% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.65% / -0.11% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 89% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.04 | -0.00 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.04 | -0.00 |
| residual Sharpe after momentum and reversal | -0.05 | -0.08 |
| Sharpe, gross, returns clipped at ±30% | 0.10 | 0.05 |
| rank IC x 100 | 0.13 | 0.10 |
| IC t-stat | 0.54 | 0.62 |
| P&L t-stat, gross, unsmoothed | 0.11 | -0.01 |
| Sharpe, gross, best-net half-life | -0.27 | -0.26 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.67 | -0.56 |
| best-net half-life | 40 | 40 |
| style R² | 0.06 | 0.13 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.04 | **-0.05** | 0.04 | 0.26 | 0.01 |
| unsmoothed (h0) | 0.04 | -0.05 | 0.04 | 0.26 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.06 | 0.09 | -0.07 | 0.08 | 0.00 | -0.04 | -0.11 | -0.13 | 0.06 | -0.06 | 0.03 | 0.05 | 0.07 | 0.06 | 0.01 | 0.06 | -0.81 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.05 | 0.04 | -19.22% | 19.33% | 153.5% |
| 2 | -1.58 | -0.31 | -8.65% | 6.73% | 53.4% |
| 5 | -1.17 | -0.28 | -4.89% | 3.47% | 27.5% |
| 10 | -0.89 | -0.22 | -3.10% | 2.08% | 16.5% |
| 20 | -0.71 | -0.20 | -2.16% | 1.30% | 10.3% |
| 40 | -0.67 | -0.27 | -1.90% | 0.89% | 7.1% |
| 60 | -0.69 | -0.33 | -1.96% | 0.76% | 6.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.13 | -0.01 | 0.05 | -0.17 | 0.13 | 0.06 | -0.04 | 0.25 | 0.30 | 0.36 | -0.28 | -0.26 | -0.23 | 0.46 | 0.14 | 0.00 | 0.26 | 0.07 | 0.29 | -0.22 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.97 | -1.01 | -2.75 | -1.01 | -2.75 | 1.26 | 0.72 |
| 2013 | -0.46 | 0.60 | -1.29 | 0.60 | -1.29 | 0.30 | -0.21 |
| 2014 | -0.41 | 0.69 | -2.72 | 0.69 | -2.72 | -0.44 | -1.19 |
| 2015 | -0.03 | -1.30 | -3.78 | -1.30 | -3.78 | -0.14 | -0.62 |
| 2016 | 0.42 | -0.93 | -4.17 | -0.93 | -4.17 | 0.19 | -0.44 |
| 2017 | 2.23 | 2.49 | 0.04 | 2.49 | 0.04 | 1.47 | 0.90 |
| 2018 | 0.88 | 0.59 | -1.82 | 0.59 | -1.82 | -0.57 | -1.13 |
| 2019 | -0.34 | -0.51 | -2.97 | -0.51 | -2.97 | -0.43 | -0.87 |
| 2020 | -1.79 | 1.02 | -0.33 | 1.02 | -0.33 | -0.48 | -0.84 |
| 2021 | -0.52 | -1.16 | -2.71 | -1.16 | -2.71 | -1.56 | -1.76 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.04

- Top 1% of name-days: -72% of the gross P&L (55% of the absolute contributions); top 10 names: -48%.
- Returns clipped at ±30%: gross Sharpe 0.10 (return a year 0.91% against 0.34%).
- Against the market: long side 1.91% a year (Sharpe 0.28), short side -1.26% (Sharpe -0.17; positive = its names lagged the market); long share 295%. Raw: long 8.96%, short -8.61%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -218% | -0.74% | -0.17 | 0.23 |
| mid | -339% | -1.16% | -0.18 | 0.24 |
| high | 657% | 2.24% | 0.37 | 0.42 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MLNX@2007-02-08 |  | -0.847% | -248.1% | 1898 |
| YELP@2012-03-02 | YELP | 0.767% | 224.9% | 1969 |
| SNX@2004-01-02 | SNX | -0.659% | -193.2% | 2231 |
| CGC@2018-05-24 | CGC | 0.599% | 175.7% | 518 |
| NRG@2004-03-25 | NRG | 0.455% | 133.3% | 2231 |
| APO@2011-03-30 | APO | -0.413% | -121.0% | 452 |
| CAS@2004-01-02 | CAS | -0.389% | -114.1% | 753 |
| AMC@2013-12-18 | AMC | -0.362% | -106.0% | 1301 |
| SEAS@2013-04-19 | SEAS | 0.346% | 101.5% | 1686 |
| CACC@2004-01-02 | CACC | 0.339% | 99.5% | 1889 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-04-19 | MLNX@2007-02-08 | MLNX | -0.16629 | 52.1% | -8.6658% | -254.3% |  |
| 2013-05-02 | YELP@2012-03-02 | YELP | 0.31435 | 27.4% | 8.5980% | 252.3% |  |
| 2017-07-12 | NRG@2004-03-25 | NRG | 0.15709 | 29.4% | 4.6163% | 135.5% |  |
| 2020-01-16 | AA@2016-11-01 | AA | -0.34914 | -11.9% | 4.1523% | 121.9% |  |
| 2020-10-19 | CGC@2018-05-24 | CGC | 0.34714 | 11.5% | 4.0069% | 117.6% |  |
| 2019-01-11 | SNX@2004-01-02 | SNX | -0.32179 | 12.3% | -3.9469% | -115.8% |  |
| 2015-02-27 | CAS@2004-01-02 | CAS | 0.10963 | -36.0% | -3.9449% | -115.8% |  |
| 2021-02-02 | CACC@2004-01-02 | CACC | -0.37104 | -10.5% | 3.9007% | 114.5% |  |
| 2020-04-01 | APO@2011-03-30 | APO | 0.35829 | -10.6% | -3.7862% | -111.1% |  |
| 2018-11-12 | IIVI@2004-01-02 | IIVI | -0.27121 | -12.5% | 3.3964% | 99.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.07 | 0.15 | 0.05 |

## Trials

Trials in this window, every evaluation counted: **14,646**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
