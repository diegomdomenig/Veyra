# r2_ps6_rev_ex_jump

Minus the sum of z over ordinary days of the last 5 (over sqrt 5) plus 0.5 x the sum of z over jump days (|z| > 3 on dollar volume > 2x norm): catalogue main.

Family PS, catalogue idea PS6; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.94** |
| Sharpe, gross, unsmoothed | 0.94 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.71 / 0.71 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.96 / 0.96 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 67% / 12% / 2% |
| rank IC (1 session ahead), mean | 0.0003 |
| IC information ratio, annualised | 0.07 |
| IC t-stat (Newey-West, 10 lags) | 0.20 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0003 / 0.20 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.30 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.53 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.04 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.54 |
| Sharpe, net, traded one session later | -0.15 |
| Sharpe, net of the cost model ($100M) | -0.74 |
| annual return, net of 5 bps | -0.13% |
| daily turnover | 13.3% |
| cost-model cost a year | 4.04% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.07% / 0.74% |
| beta to the equal-weighted market | 0.05 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.94 | 0.76 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.94 | 0.76 |
| residual Sharpe after momentum and reversal | 0.71 | 0.63 |
| Sharpe, gross, returns clipped at ±30% | 0.96 | 0.78 |
| rank IC x 100 | 0.03 | 0.14 |
| IC t-stat | 0.20 | 0.76 |
| P&L t-stat, gross, unsmoothed | 2.30 | 1.95 |
| Sharpe, gross, best-net half-life | 0.53 | 0.40 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.04 | 0.01 |
| best-net half-life | 20 | 20 |
| style R² | 0.54 | 0.55 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.94 | **0.71** | 0.02 | 0.78 | 0.91 |
| unsmoothed (h0) | 0.94 | 0.71 | 0.02 | 0.78 | 0.91 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.30 | 0.34 | 0.02 | -0.12 | 0.06 | 0.20 | -0.42 | -0.49 | -0.16 | -0.28 | 0.19 | 0.29 | 0.22 | 0.08 | -0.11 | 0.54 | -0.75 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.54 | 0.94 | -4.75% | 7.38% | 58.6% |
| 2 | -0.58 | 0.84 | -1.79% | 4.16% | 33.0% |
| 5 | -0.24 | 0.78 | -0.76% | 2.99% | 23.7% |
| 10 | -0.05 | 0.72 | -0.17% | 2.25% | 17.8% |
| 20 | -0.04 | 0.53 | -0.13% | 1.67% | 13.3% |
| 40 | -0.13 | 0.29 | -0.45% | 1.25% | 9.9% |
| 60 | -0.19 | 0.17 | -0.71% | 1.07% | 8.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.03 | 0.07 | 0.03 | -0.04 | -0.08 | -0.08 | -0.06 | -0.02 | 0.03 | 0.12 | 0.07 | 0.05 | 0.01 | -0.04 | -0.05 | -0.05 | -0.13 | -0.15 | -0.16 | -0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.03 | 1.98 | -3.25 | 1.98 | -3.25 | 1.61 | 0.70 |
| 2013 | 0.44 | 3.40 | -2.47 | 3.40 | -2.47 | 0.66 | -0.50 |
| 2014 | -0.17 | -0.32 | -4.37 | -0.32 | -4.37 | -0.95 | -1.67 |
| 2015 | -0.17 | 0.70 | -2.82 | 0.70 | -2.82 | -0.73 | -1.34 |
| 2016 | -0.48 | -0.60 | -4.23 | -0.60 | -4.23 | 1.15 | 0.30 |
| 2017 | 0.38 | 1.69 | -2.71 | 1.69 | -2.71 | 1.56 | 0.60 |
| 2018 | 0.02 | 0.59 | -3.42 | 0.59 | -3.42 | -0.26 | -1.08 |
| 2019 | -0.49 | -0.34 | -4.04 | -0.34 | -4.04 | 2.08 | 1.29 |
| 2020 | 0.57 | 2.23 | 1.16 | 2.23 | 1.16 | 0.59 | 0.33 |
| 2021 | 0.14 | 0.61 | -1.50 | 0.61 | -1.50 | 0.98 | 0.43 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.94

- Top 1% of name-days: 67% of the gross P&L (12% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe 0.96 (return a year 2.86% against 2.88%).
- Against the market: long side 1.48% a year (Sharpe 0.90), short side 1.41% (Sharpe 0.91; positive = its names lagged the market); long share 51%. Raw: long 9.33%, short -6.45%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 20% | 0.58% | 0.47 | 0.34 |
| mid | 42% | 1.22% | 0.96 | 0.34 |
| high | 38% | 1.08% | 0.86 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TLRY@2018-07-19 | TLRY | -0.037% | -1.3% | 588 |
| ICPT@2004-01-02 | ICPT | -0.034% | -1.2% | 2013 |
| MGNX@2013-10-10 | MGNX | 0.034% | 1.2% | 1742 |
| BWS@2004-01-02 | CAL | 0.029% | 1.0% | 2517 |
| NAHC@2005-04-21 | HOLI | 0.029% | 1.0% | 2390 |
| GME@2004-01-02 | GME | -0.029% | -1.0% | 2285 |
| CLVS@2011-11-16 | CLVS | 0.028% | 1.0% | 1913 |
| LRN@2007-12-13 | LRN | -0.026% | -0.9% | 2517 |
| CHRS@2014-11-06 | CHRS | 0.026% | 0.9% | 1491 |
| BZH@2004-01-02 | BZH | 0.026% | 0.9% | 2307 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2004-01-02 | ICPT | -0.00079 | 281.1% | -0.2232% | -0.8% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00145 | 121.7% | -0.1762% | -0.6% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.00161 | 99.8% | -0.1603% | -0.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00092 | 171.6% | 0.1586% | 0.6% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00090 | 140.1% | 0.1264% | 0.4% |  |
| 2014-06-09 | IDIX@2004-07-22 | IDIX | -0.00055 | 229.0% | -0.1249% | -0.4% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00128 | 95.2% | -0.1221% | -0.4% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00060 | 199.7% | -0.1190% | -0.4% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00079 | 145.0% | 0.1139% | 0.4% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00099 | 109.7% | 0.1087% | 0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.26 | 0.06 | 0.28 |

## Trials

Trials in this window, every evaluation counted: **2,088**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
