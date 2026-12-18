# r2_ps55_rev_gate_illiq_shock__1530_gate_volume

The volume gate term alone at 15:30: -Z_3 * 2 R(-av_5).

Family PS, catalogue idea PS55; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.13** |
| Sharpe, gross, unsmoothed | 1.13 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.32 / 1.32 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.09 / 1.09 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 52% / 12% / 14% |
| rank IC (1 session ahead), mean | 0.0018 |
| IC information ratio, annualised | 1.17 |
| IC t-stat (Newey-West, 10 lags) | 3.42 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0018 / 3.42 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.51 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.62 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.38 |
| Sharpe, net of 5 bps/side, best-gross half-life | -7.49 |
| Sharpe, net, traded one session later | -0.54 |
| Sharpe, net of the cost model ($100M) | -1.94 |
| annual return, net of 5 bps | -0.65% |
| daily turnover | 11.7% |
| cost-model cost a year | 4.15% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.45% / 0.64% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.13 | 1.05 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.13 | 1.05 |
| residual Sharpe after momentum and reversal | 1.32 | 1.25 |
| Sharpe, gross, returns clipped at ±30% | 1.09 | 1.00 |
| rank IC x 100 | 0.18 | 0.17 |
| IC t-stat | 3.42 | 2.95 |
| P&L t-stat, gross, unsmoothed | 3.51 | 3.13 |
| Sharpe, gross, best-net half-life | 0.62 | 0.39 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.38 | -0.45 |
| best-net half-life | 60 | 60 |
| style R² | 0.20 | 0.27 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.13 | **1.32** | -0.01 | -0.06 | 0.04 |
| unsmoothed (h0) | 1.13 | 1.32 | -0.01 | -0.06 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.09 | -0.14 | 0.22 | -0.05 | -0.04 | -0.02 | 0.32 | 0.13 | 0.01 | 0.15 | -0.11 | -0.12 | -0.18 | -0.10 | 0.07 | 0.20 | -0.20 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -7.49 | 1.13 | -9.26% | 10.42% | 82.7% |
| 2 | -4.29 | 0.71 | -5.61% | 6.29% | 49.9% |
| 5 | -3.07 | 0.38 | -4.10% | 4.36% | 34.6% |
| 10 | -2.28 | 0.22 | -3.15% | 3.20% | 25.4% |
| 20 | -1.46 | 0.29 | -2.15% | 2.33% | 18.5% |
| 40 | -0.72 | 0.51 | -1.16% | 1.72% | 13.7% |
| 60 | -0.38 | 0.62 | -0.65% | 1.47% | 11.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.18 | 0.10 | -0.08 | -0.10 | -0.09 | -0.05 | -0.08 | -0.12 | -0.03 | -0.09 | -0.03 | -0.04 | -0.00 | -0.05 | -0.08 | -0.08 | -0.04 | -0.07 | -0.09 | -0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.20 | 0.24 | -10.34 | 0.24 | -10.34 | 0.04 | -1.03 |
| 2013 | 0.33 | 2.73 | -9.30 | 2.73 | -9.30 | 1.19 | -0.19 |
| 2014 | -0.14 | 0.50 | -10.32 | 0.50 | -10.32 | 1.86 | 0.94 |
| 2015 | 0.18 | 0.25 | -9.03 | 0.25 | -9.03 | -0.44 | -1.61 |
| 2016 | 0.18 | 0.71 | -8.52 | 0.71 | -8.52 | 1.80 | 0.58 |
| 2017 | 0.32 | 1.97 | -8.72 | 1.97 | -8.72 | 0.36 | -0.86 |
| 2018 | -0.33 | -1.18 | -12.00 | -1.18 | -12.00 | 1.41 | 0.30 |
| 2019 | 0.25 | 1.92 | -8.23 | 1.92 | -8.23 | -0.28 | -1.38 |
| 2020 | 0.44 | 1.96 | -3.52 | 1.96 | -3.52 | -0.17 | -0.97 |
| 2021 | 0.34 | 1.79 | -4.47 | 1.79 | -4.47 | 0.83 | 0.11 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.13

- Top 1% of name-days: 52% of the gross P&L (12% of the absolute contributions); top 10 names: 14%.
- Returns clipped at ±30%: gross Sharpe 1.09 (return a year 1.30% against 1.40%).
- Against the market: long side 0.69% a year (Sharpe 0.92), short side 0.71% (Sharpe 0.98; positive = its names lagged the market); long share 49%. Raw: long 8.58%, short -7.17%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 61% | 0.85% | 1.10 | 0.33 |
| mid | 8% | 0.11% | 0.15 | 0.34 |
| high | 31% | 0.44% | 0.62 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CLVS@2011-11-16 | CLVS | 0.048% | 3.4% | 1913 |
| TMSTw@2014-06-19 | TMST | -0.032% | -2.3% | 1174 |
| GLNG@2004-01-02 | GLNG | 0.032% | 2.3% | 2517 |
| BCEI@2011-12-15 |  | 0.031% | 2.2% | 1570 |
| OSTK@2004-01-02 | OSTK | 0.029% | 2.1% | 2180 |
| TSLA@2010-06-29 | TSLA | 0.027% | 1.9% | 2517 |
| WWE@2004-01-02 | WWE | 0.027% | 1.9% | 2517 |
| CLF@2004-01-02 | CLF | 0.027% | 1.9% | 2223 |
| SAVE@2011-05-26 | SAVE | 0.027% | 1.9% | 2412 |
| ITCI@2014-01-31 | ITCI | -0.026% | -1.8% | 1595 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00076 | 281.1% | 0.2131% | 1.5% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00091 | 193.5% | -0.1759% | -1.3% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00119 | 146.0% | 0.1739% | 1.2% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00112 | 124.5% | 0.1400% | 1.0% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00107 | 130.0% | -0.1388% | -1.0% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00085 | 130.4% | -0.1113% | -0.8% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00091 | 121.7% | -0.1111% | -0.8% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.00075 | 140.1% | -0.1057% | -0.8% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.00102 | 99.8% | -0.1021% | -0.7% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00070 | 145.0% | -0.1008% | -0.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.30 | 0.13 | 0.12 |

## Trials

Trials in this window, every evaluation counted: **59,390**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
