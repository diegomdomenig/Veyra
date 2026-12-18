# r2_ps31_ats_signed_move__big

PS31 main counting only days with |z| > 1.

Family PS, catalogue idea PS31; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.38** |
| Sharpe, gross, unsmoothed | 0.38 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.39 / 0.39 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.27 / 0.27 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 147% / 13% / 22% |
| rank IC (1 session ahead), mean | 0.0007 |
| IC information ratio, annualised | 0.43 |
| IC t-stat (Newey-West, 10 lags) | 1.37 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 48% |
| event IC (scored names only), mean / t-stat | 0.0003 / 0.43 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.12 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.05 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.93 |
| Sharpe, net of 5 bps/side, best-gross half-life | -6.69 |
| Sharpe, net, traded one session later | -1.04 |
| Sharpe, net of the cost model ($100M) | -2.27 |
| annual return, net of 5 bps | -1.45% |
| daily turnover | 10.1% |
| cost-model cost a year | 3.41% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.31% / -0.23% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.83.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.38 | 0.37 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.38 | 0.37 |
| residual Sharpe after momentum and reversal | 0.39 | 0.39 |
| Sharpe, gross, returns clipped at ±30% | 0.27 | 0.26 |
| rank IC x 100 | 0.07 | 0.03 |
| IC t-stat | 1.37 | 0.64 |
| P&L t-stat, gross, unsmoothed | 1.12 | 1.14 |
| Sharpe, gross, best-net half-life | 0.05 | 0.10 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.93 | -0.58 |
| best-net half-life | 60 | 60 |
| style R² | 0.34 | 0.55 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.38 | **0.39** | 0.03 | -0.02 | 0.01 |
| unsmoothed (h0) | 0.38 | 0.39 | 0.03 | -0.02 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.00 | -0.01 | 0.31 | 0.01 | -0.09 | 0.10 | 0.45 | -0.03 | 0.15 | 0.18 | -0.19 | -0.12 | -0.23 | -0.15 | 0.21 | 0.34 | -1.25 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -6.69 | 0.38 | -8.64% | 8.88% | 70.5% |
| 2 | -4.41 | 0.25 | -5.53% | 5.59% | 44.4% |
| 5 | -3.15 | 0.09 | -3.98% | 3.84% | 30.5% |
| 10 | -2.47 | -0.08 | -3.14% | 2.79% | 22.1% |
| 20 | -1.85 | -0.14 | -2.45% | 2.02% | 16.0% |
| 40 | -1.26 | -0.07 | -1.84% | 1.49% | 11.8% |
| 60 | -0.93 | 0.05 | -1.45% | 1.28% | 10.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.07 | 0.03 | 0.02 | -0.05 | -0.02 | -0.03 | -0.07 | -0.07 | -0.02 | 0.06 | 0.02 | 0.00 | -0.04 | -0.08 | -0.06 | -0.03 | 0.05 | 0.06 | -0.01 | 0.00 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.08 | -1.20 | -10.45 | -1.20 | -10.45 | -1.61 | -2.83 |
| 2013 | 0.24 | 1.30 | -8.02 | 1.30 | -8.02 | 0.58 | -0.70 |
| 2014 | 0.02 | 0.14 | -8.50 | 0.14 | -8.50 | -0.21 | -1.25 |
| 2015 | -0.13 | 0.68 | -7.31 | 0.68 | -7.31 | 0.41 | -0.77 |
| 2016 | 0.03 | 1.36 | -5.64 | 1.36 | -5.64 | 0.76 | -0.31 |
| 2017 | 0.33 | 2.15 | -5.97 | 2.15 | -5.97 | 0.11 | -0.99 |
| 2018 | 0.28 | -0.08 | -9.14 | -0.08 | -9.14 | 0.64 | -0.46 |
| 2019 | 0.02 | -0.66 | -8.90 | -0.66 | -8.90 | -0.83 | -1.80 |
| 2020 | 0.05 | -0.08 | -4.32 | -0.08 | -4.32 | -0.53 | -1.26 |
| 2021 | -0.03 | 0.47 | -5.50 | 0.47 | -5.50 | 0.98 | 0.27 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.38

- Top 1% of name-days: 147% of the gross P&L (13% of the absolute contributions); top 10 names: 22%.
- Returns clipped at ±30%: gross Sharpe 0.27 (return a year 0.32% against 0.49%).
- Against the market: long side 0.45% a year (Sharpe 0.48), short side 0.04% (Sharpe 0.06; positive = its names lagged the market); long share 91%. Raw: long 8.33%, short -7.84%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -35% | -0.17% | -0.21 | 0.34 |
| mid | 56% | 0.28% | 0.36 | 0.33 |
| high | 79% | 0.39% | 0.56 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ITCI@2014-01-31 | ITCI | -0.056% | -11.3% | 1593 |
| PBYI@2012-10-19 | PBYI | 0.038% | 7.7% | 1949 |
| UNFI@2004-01-02 | UNFI | -0.034% | -6.9% | 2517 |
| GME@2004-01-02 | GME | 0.033% | 6.8% | 2281 |
| WLL@2004-01-02 | WLL | 0.033% | 6.7% | 2069 |
| ICPT@2012-10-11 | ICPT | 0.033% | 6.7% | 2011 |
| RIMM@2004-01-02 | BB | 0.031% | 6.3% | 2305 |
| NVAX@2004-01-02 | NVAX | -0.029% | -5.9% | 976 |
| KMRT@2004-01-02 | SHLD | 0.029% | 5.8% | 1490 |
| OSTK@2004-01-02 | OSTK | 0.029% | 5.8% | 2176 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00112 | 281.1% | 0.3157% | 6.4% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00091 | 295.4% | 0.2694% | 5.5% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00139 | 193.5% | -0.2687% | -5.4% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00120 | 168.1% | -0.2010% | -4.1% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00111 | 172.2% | 0.1918% | 3.9% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00110 | 145.0% | -0.1589% | -3.2% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | -0.00152 | 84.4% | -0.1280% | -2.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00073 | 171.6% | 0.1254% | 2.5% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00086 | 146.0% | 0.1251% | 2.5% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00103 | 119.6% | 0.1235% | 2.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.02 | 0.10 | 0.12 |

## Trials

Trials in this window, every evaluation counted: **26,868**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
