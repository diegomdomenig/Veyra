# r2_pa25_cluster_rel_rev__c4_insic

__c4 only for names whose cluster lies within one sic2 (the complement of __c4_xsic); flat otherwise.

Family PX-A, catalogue idea PA25; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.73** |
| Sharpe, gross, unsmoothed | 0.73 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.48 / 0.48 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.75 / 0.75 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 19% / 12% / 30% |
| rank IC (1 session ahead), mean | 0.0005 |
| IC information ratio, annualised | 0.41 |
| IC t-stat (Newey-West, 10 lags) | 1.24 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0016 / 1.06 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.24 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.09 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.41 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.47 |
| Sharpe, net, traded one session later | -0.44 |
| Sharpe, net of the cost model ($100M) | -0.78 |
| annual return, net of 5 bps | -0.64% |
| daily turnover | 4.2% |
| cost-model cost a year | 1.11% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.21% / 0.34% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.83.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.73 | 0.85 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.73 | 0.85 |
| residual Sharpe after momentum and reversal | 0.48 | 0.66 |
| Sharpe, gross, returns clipped at ±30% | 0.75 | 0.87 |
| rank IC x 100 | 0.05 | 0.04 |
| IC t-stat | 1.24 | 1.06 |
| P&L t-stat, gross, unsmoothed | 2.24 | 2.70 |
| Sharpe, gross, best-net half-life | 0.09 | 0.41 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.41 | -0.14 |
| best-net half-life | 60 | 20 |
| style R² | 0.16 | 0.19 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.73 | **0.48** | -0.02 | 0.28 | 0.14 |
| unsmoothed (h0) | 0.73 | 0.48 | -0.02 | 0.28 | 0.14 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.11 | 0.14 | -0.02 | -0.07 | 0.02 | 0.09 | -0.32 | -0.11 | -0.09 | -0.16 | 0.18 | 0.19 | 0.12 | 0.15 | -0.08 | 0.16 | -0.53 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.47 | 0.73 | -4.08% | 5.84% | 46.4% |
| 2 | -0.60 | 0.59 | -1.50% | 2.73% | 21.6% |
| 5 | -0.46 | 0.45 | -1.04% | 1.81% | 14.4% |
| 10 | -0.44 | 0.32 | -0.88% | 1.29% | 10.2% |
| 20 | -0.43 | 0.21 | -0.77% | 0.89% | 7.1% |
| 40 | -0.42 | 0.12 | -0.68% | 0.63% | 5.0% |
| 60 | -0.41 | 0.09 | -0.64% | 0.53% | 4.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.05 | -0.01 | -0.01 | -0.02 | -0.00 | 0.03 | -0.05 | -0.01 | -0.04 | -0.01 | -0.01 | -0.04 | 0.00 | -0.01 | 0.00 | 0.01 | -0.00 | -0.03 | -0.02 | -0.00 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.03 | -0.30 | -3.03 | -0.30 | -3.03 | 1.23 | 0.67 |
| 2013 | 0.02 | 0.56 | -1.93 | 0.56 | -1.93 | -0.25 | -0.75 |
| 2014 | -0.02 | -0.34 | -3.16 | -0.34 | -3.16 | 1.22 | 0.69 |
| 2015 | 0.18 | 1.67 | -0.96 | 1.67 | -0.96 | -0.56 | -1.12 |
| 2016 | 0.06 | -0.79 | -3.06 | -0.79 | -3.06 | -1.57 | -2.06 |
| 2017 | 0.23 | 1.54 | -1.30 | 1.54 | -1.30 | 1.38 | 0.81 |
| 2018 | -0.14 | -0.45 | -3.06 | -0.45 | -3.06 | -1.26 | -1.80 |
| 2019 | 0.12 | 2.03 | -0.23 | 2.03 | -0.23 | -0.10 | -0.56 |
| 2020 | 0.18 | 1.73 | 0.51 | 1.73 | 0.51 | 1.39 | 1.00 |
| 2021 | -0.17 | 0.76 | -1.73 | 0.76 | -1.73 | -0.96 | -1.50 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.73

- Top 1% of name-days: 19% of the gross P&L (12% of the absolute contributions); top 10 names: 30%.
- Returns clipped at ±30%: gross Sharpe 0.75 (return a year 2.05% against 2.01%).
- Against the market: long side 0.05% a year (Sharpe 0.02), short side 1.97% (Sharpe 0.63; positive = its names lagged the market); long share 3%. Raw: long 7.93%, short -5.92%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -13% | -0.27% | -0.17 | 0.21 |
| mid | 35% | 0.71% | 0.38 | 0.33 |
| high | 78% | 1.57% | 0.79 | 0.46 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PHM@2004-01-02 | PHM | 0.192% | 9.5% | 1425 |
| DATA@2013-05-17 | DATA | 0.178% | 8.8% | 210 |
| HA@2004-01-02 | HA | -0.147% | -7.3% | 873 |
| KBH@2004-01-02 | KBH | -0.144% | -7.2% | 1606 |
| RYL@2004-01-02 | RYL | 0.135% | 6.7% | 504 |
| SPF@2004-01-02 |  | 0.134% | 6.7% | 942 |
| RRGB@2004-01-02 | RRGB | 0.132% | 6.5% | 697 |
| SKYW@2004-01-02 | SKYW | -0.131% | -6.5% | 944 |
| SJI@2004-01-02 | SJI | 0.128% | 6.4% | 797 |
| AEOS@2004-01-02 | AEO | 0.123% | 6.1% | 572 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | WPXw@2011-12-12 | WPX | 0.02564 | 37.4% | 0.9601% | 4.8% |  |
| 2020-03-19 | AMBC@2013-05-01 | AMBC | 0.02564 | 34.8% | 0.8932% | 4.4% |  |
| 2013-04-05 | RIGL@2004-01-02 | RIGL | -0.01908 | -40.2% | 0.7680% | 3.8% |  |
| 2020-03-18 | AMBC@2013-05-01 | AMBC | 0.02116 | -35.1% | -0.7435% | -3.7% |  |
| 2020-02-05 | PBYI@2012-10-19 | PBYI | -0.01784 | 37.7% | -0.6718% | -3.3% |  |
| 2020-03-18 | FANG@2012-10-12 | FANG | 0.02779 | -23.1% | -0.6416% | -3.2% |  |
| 2020-03-13 | WPXw@2011-12-12 | WPX | 0.01766 | 36.0% | 0.6348% | 3.2% |  |
| 2020-03-16 | WPXw@2011-12-12 | WPX | 0.02520 | -24.2% | -0.6103% | -3.0% |  |
| 2016-02-05 | DATA@2013-05-17 | DATA | -0.01214 | -49.4% | 0.6002% | 3.0% |  |
| 2020-03-16 | LGIH@2013-11-07 | LGIH | -0.01988 | -29.8% | 0.5923% | 2.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.06 | 0.09 | 0.10 |

## Trials

Trials in this window, every evaluation counted: **48,344**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
