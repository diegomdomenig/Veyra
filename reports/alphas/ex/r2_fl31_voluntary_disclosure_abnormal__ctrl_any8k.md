# r2_fl31_voluntary_disclosure_abnormal__ctrl_any8k

FL31 control (the filing effect found in FL28): the number of non-earnings, non-M&A 8-Ks with an item other than 9.01 known on rows t-10 .. t-1.

Family FL, catalogue idea FL31; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.86** |
| Sharpe, gross, unsmoothed | -0.86 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.80 / -0.80 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.91 / -0.91 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -81% / 13% / -3% |
| rank IC (1 session ahead), mean | -0.0016 |
| IC information ratio, annualised | -0.69 |
| IC t-stat (Newey-West, 10 lags) | -2.37 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 77% |
| event IC (scored names only), mean / t-stat | 0.0020 / 1.29 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -3.02 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.94 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.50 |
| Sharpe, net of 5 bps/side, best-gross half-life | -3.23 |
| Sharpe, net, traded one session later | -1.50 |
| Sharpe, net of the cost model ($100M) | -2.11 |
| annual return, net of 5 bps | -2.12% |
| daily turnover | 4.3% |
| cost-model cost a year | 1.40% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.99% / -0.33% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.83.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.86 | -0.57 |
| best-gross half-life | 0 | 60 |
| Sharpe, gross, unsmoothed | -0.86 | -0.72 |
| residual Sharpe after momentum and reversal | -0.80 | -0.69 |
| Sharpe, gross, returns clipped at ±30% | -0.91 | -0.68 |
| rank IC x 100 | -0.16 | -0.22 |
| IC t-stat | -2.37 | -3.07 |
| P&L t-stat, gross, unsmoothed | -3.02 | -2.60 |
| Sharpe, gross, best-net half-life | -0.94 | -0.57 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.50 | -1.01 |
| best-net half-life | 60 | 60 |
| style R² | 0.18 | 0.41 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.86 | **-0.80** | -0.02 | -0.01 | 0.01 |
| unsmoothed (h0) | -0.86 | -0.80 | -0.02 | -0.01 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.13 | 0.14 | -0.03 | -0.14 | 0.04 | 0.18 | -0.20 | -0.05 | -0.21 | -0.02 | 0.18 | 0.16 | 0.04 | 0.22 | -0.12 | 0.18 | -1.84 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.23 | -0.86 | -3.48% | 2.30% | 18.3% |
| 2 | -2.86 | -0.97 | -3.10% | 1.80% | 14.3% |
| 5 | -2.67 | -1.10 | -2.96% | 1.50% | 11.9% |
| 10 | -2.39 | -1.15 | -2.78% | 1.19% | 9.5% |
| 20 | -2.04 | -1.12 | -2.55% | 0.90% | 7.1% |
| 40 | -1.68 | -1.02 | -2.28% | 0.65% | 5.1% |
| 60 | -1.50 | -0.94 | -2.12% | 0.54% | 4.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.16 | -0.14 | -0.10 | -0.06 | -0.02 | -0.09 | -0.02 | -0.05 | -0.08 | -0.03 | -0.07 | -0.03 | -0.05 | -0.10 | -0.14 | -0.10 | -0.12 | -0.11 | -0.09 | -0.10 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.16 | 0.26 | -2.32 | 0.26 | -2.32 | -0.09 | -0.60 |
| 2013 | 0.12 | -0.73 | -3.68 | -0.73 | -3.68 | -0.54 | -1.22 |
| 2014 | -0.33 | -0.38 | -3.10 | -0.38 | -3.10 | 0.49 | -0.04 |
| 2015 | -0.34 | -1.35 | -3.90 | -1.35 | -3.90 | -1.92 | -2.58 |
| 2016 | -0.12 | -1.24 | -3.91 | -1.24 | -3.91 | -0.87 | -1.51 |
| 2017 | 0.09 | 0.07 | -2.71 | 0.07 | -2.71 | -1.24 | -1.99 |
| 2018 | -0.57 | -2.52 | -5.09 | -2.52 | -5.09 | -3.52 | -4.15 |
| 2019 | -0.02 | -1.05 | -3.50 | -1.05 | -3.50 | 0.24 | -0.39 |
| 2020 | -0.22 | -1.26 | -2.87 | -1.26 | -2.87 | -1.37 | -1.81 |
| 2021 | -0.41 | -0.31 | -2.43 | -0.31 | -2.43 | -0.96 | -1.42 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.86

- Top 1% of name-days: -81% of the gross P&L (13% of the absolute contributions); top 10 names: -3%.
- Returns clipped at ±30%: gross Sharpe -0.91 (return a year -0.92% against -0.92%).
- Against the market: long side -0.52% a year (Sharpe -0.57), short side -0.40% (Sharpe -0.81; positive = its names lagged the market); long share 57%. Raw: long 7.34%, short -8.27%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 30% | -0.28% | -0.43 | 0.31 |
| mid | 64% | -0.59% | -0.83 | 0.33 |
| high | 6% | -0.05% | -0.09 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | 0.078% | -8.4% | 2014 |
| BLUE@2013-06-19 | BLUE | -0.040% | 4.3% | 1868 |
| AAOI@2013-09-26 | AAOI | -0.033% | 3.6% | 1553 |
| MWK@2019-06-12 | ATER | -0.033% | 3.6% | 169 |
| NAV@2004-01-02 |  | 0.030% | -3.3% | 2411 |
| ACTG@2004-01-02 | ACTG | -0.028% | 3.1% | 1007 |
| DW@2004-01-02 | LCII | 0.028% | -3.1% | 2517 |
| MGNX@2013-10-10 | MGNX | 0.028% | -3.0% | 1742 |
| GME@2004-01-02 | GME | 0.028% | -3.0% | 2285 |
| TGI@2004-01-02 | TGI | -0.028% | 3.0% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00143 | 281.1% | 0.4028% | -4.4% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00149 | 199.7% | 0.2972% | -3.2% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00098 | 230.9% | 0.2263% | -2.4% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00131 | 130.4% | 0.1713% | -1.9% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00099 | 172.2% | 0.1708% | -1.8% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00049 | 295.4% | -0.1440% | 1.6% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00094 | 134.8% | 0.1263% | -1.4% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | 0.00118 | 103.9% | 0.1229% | -1.3% |  |
| 2020-07-21 | OMI@2004-01-02 | OMI | 0.00148 | 81.4% | 0.1202% | -1.3% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00142 | -81.2% | -0.1156% | 1.3% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.09 | -0.18 | -0.10 |

## Trials

Trials in this window, every evaluation counted: **31,124**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
