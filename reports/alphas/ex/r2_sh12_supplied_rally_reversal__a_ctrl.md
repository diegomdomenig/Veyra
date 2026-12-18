# r2_sh12_supplied_rally_reversal__a_ctrl

SH12: a rise that short sellers leaned against reverses; raw = -up * A, up = max(RR_w / (sigma_63 sqrt w), 0) with RR_w the industry-relative (leave-one-out SIC2) log return over w sessions, A = mean over the same w sessions of the abnormal FINRA short ratio a = Z_63(q*) (q* = logit SV/TV minus its daily median, against the stock's previous 63 sessions); 0 where RR_w <= 0; FINRA files and bars through t-1; Control: -A alone (w = 3; the abnormal short ratio with no price condition, SH9's form).

Family SH, catalogue idea SH12; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.17** |
| Sharpe, gross, unsmoothed | 1.17 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.07 / 1.07 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.38 / 1.38 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 41% / 11% / -5% |
| rank IC (1 session ahead), mean | 0.0005 |
| IC information ratio, annualised | 0.30 |
| IC t-stat (Newey-West, 10 lags) | 0.85 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0005 / 0.85 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.42 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.51 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.35 |
| Sharpe, net of 5 bps/side, best-gross half-life | -5.31 |
| Sharpe, net, traded one session later | -0.42 |
| Sharpe, net of the cost model ($100M) | -1.55 |
| annual return, net of 5 bps | -0.56% |
| daily turnover | 8.8% |
| cost-model cost a year | 3.00% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.77% / 0.04% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.17 | 1.03 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.17 | 1.03 |
| residual Sharpe after momentum and reversal | 1.07 | 0.97 |
| Sharpe, gross, returns clipped at ±30% | 1.38 | 1.19 |
| rank IC x 100 | 0.05 | 0.05 |
| IC t-stat | 0.85 | 0.83 |
| P&L t-stat, gross, unsmoothed | 3.42 | 3.15 |
| Sharpe, gross, best-net half-life | 0.51 | 0.39 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.35 | -0.32 |
| best-net half-life | 60 | 60 |
| style R² | 0.12 | 0.18 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.17 | **1.07** | 0.01 | 0.04 | 0.02 |
| unsmoothed (h0) | 1.17 | 1.07 | 0.01 | 0.04 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.19 | -0.22 | -0.06 | 0.02 | 0.00 | -0.00 | 0.02 | -0.14 | -0.07 | 0.19 | -0.03 | -0.04 | -0.01 | -0.02 | 0.02 | 0.12 | -0.52 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -5.31 | 1.17 | -5.59% | 6.57% | 52.2% |
| 2 | -2.92 | 0.54 | -3.24% | 3.59% | 28.5% |
| 5 | -1.88 | 0.44 | -2.15% | 2.40% | 19.1% |
| 10 | -1.25 | 0.45 | -1.50% | 1.79% | 14.2% |
| 20 | -0.85 | 0.44 | -1.09% | 1.41% | 11.2% |
| 40 | -0.52 | 0.48 | -0.75% | 1.19% | 9.4% |
| 60 | -0.35 | 0.51 | -0.56% | 1.11% | 8.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.05 | -0.04 | -0.12 | -0.11 | -0.06 | -0.06 | -0.07 | -0.09 | -0.03 | -0.01 | 0.01 | 0.00 | 0.03 | 0.04 | 0.03 | -0.01 | -0.01 | -0.02 | -0.00 | -0.00 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.09 | 1.47 | -6.07 | 1.47 | -6.07 | 0.96 | -0.03 |
| 2013 | 0.28 | 2.08 | -6.60 | 2.08 | -6.60 | 1.13 | -0.10 |
| 2014 | 0.44 | 2.97 | -3.94 | 2.97 | -3.94 | 0.86 | 0.10 |
| 2015 | 0.43 | 2.43 | -4.86 | 2.43 | -4.86 | -0.76 | -1.81 |
| 2016 | -0.07 | 1.22 | -5.59 | 1.22 | -5.59 | 0.99 | -0.10 |
| 2017 | 0.30 | 2.84 | -5.55 | 2.84 | -5.55 | 0.11 | -0.94 |
| 2018 | -0.25 | 0.30 | -6.40 | 0.30 | -6.40 | 1.04 | 0.06 |
| 2019 | -0.18 | -0.93 | -7.64 | -0.93 | -7.64 | -0.09 | -0.98 |
| 2020 | -0.10 | 0.55 | -3.75 | 0.55 | -3.75 | -0.09 | -0.67 |
| 2021 | -0.30 | 0.18 | -5.05 | 0.18 | -5.05 | 1.16 | 0.50 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.17

- Top 1% of name-days: 41% of the gross P&L (11% of the absolute contributions); top 10 names: -5%.
- Returns clipped at ±30%: gross Sharpe 1.38 (return a year 1.39% against 1.24%).
- Against the market: long side 0.95% a year (Sharpe 1.62), short side 0.29% (Sharpe 0.49; positive = its names lagged the market); long share 76%. Raw: long 8.83%, short -7.59%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -5% | -0.06% | -0.09 | 0.33 |
| mid | 47% | 0.58% | 0.83 | 0.34 |
| high | 59% | 0.72% | 1.28 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MGNX@2013-10-10 | MGNX | -0.037% | -3.0% | 1742 |
| SNTA@2007-02-06 | MDGL | -0.033% | -2.7% | 1319 |
| GME@2004-01-02 | GME | 0.033% | 2.7% | 2285 |
| ZGNX@2010-11-23 | ZGNX | -0.032% | -2.6% | 1574 |
| HP@2004-01-02 | HP | 0.032% | 2.6% | 2517 |
| YELL@2004-01-02 | YRCW | -0.027% | -2.2% | 1386 |
| AGIO@2013-07-24 | AGIO | 0.027% | 2.2% | 1868 |
| LXU@2004-01-02 | LXU | -0.026% | -2.1% | 1592 |
| ESPR@2013-06-26 | ESPR | -0.026% | -2.1% | 1762 |
| MEOH@2004-01-02 | MEOH | 0.026% | 2.1% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00090 | 281.1% | -0.2526% | -2.0% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00090 | 230.9% | -0.2082% | -1.7% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00117 | 151.2% | -0.1774% | -1.4% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00105 | 145.0% | -0.1529% | -1.2% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00076 | 193.5% | -0.1479% | -1.2% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00072 | 199.7% | -0.1445% | -1.2% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00108 | 130.4% | -0.1407% | -1.1% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00100 | 140.1% | 0.1399% | 1.1% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00081 | 146.0% | -0.1184% | -1.0% |  |
| 2021-01-26 | GME@2004-01-02 | GME | 0.00116 | 92.7% | 0.1076% | 0.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.26 | 0.20 | 0.23 |

## Trials

Trials in this window, every evaluation counted: **33,882**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
