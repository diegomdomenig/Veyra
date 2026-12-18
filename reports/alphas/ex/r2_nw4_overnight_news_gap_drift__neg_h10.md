# r2_nw4_overnight_news_gap_drift__neg_h10

Negative gaps only (variant b), a short of the bad-gap names: g[t] <= -1 held 10 sessions, against every other name at 0.

Family NW, catalogue idea NW4; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.51** |
| Sharpe, gross, unsmoothed | 0.28 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.54 / 0.34 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.48 / 0.26 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -117% / 18% / -51% |
| rank IC (1 session ahead), mean | -0.0030 |
| IC information ratio, annualised | -0.54 |
| IC t-stat (Newey-West, 10 lags) | -1.35 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | -0.0101 / -2.49 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.92 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.51 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.11 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.11 |
| Sharpe, net, traded one session later | 0.10 |
| Sharpe, net of the cost model ($100M) | -0.40 |
| annual return, net of 5 bps | 0.17% |
| daily turnover | 3.2% |
| cost-model cost a year | 1.23% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.13% / 0.72% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 66% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.51 | 0.53 |
| best-gross half-life | 60 | 20 |
| Sharpe, gross, unsmoothed | 0.28 | 0.27 |
| residual Sharpe after momentum and reversal | 0.54 | 0.60 |
| Sharpe, gross, returns clipped at ±30% | 0.48 | 0.46 |
| rank IC x 100 | -0.30 | -0.39 |
| IC t-stat | -1.35 | -2.01 |
| P&L t-stat, gross, unsmoothed | 0.92 | 0.91 |
| Sharpe, gross, best-net half-life | 0.51 | 0.50 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.11 | 0.15 |
| best-net half-life | 60 | 40 |
| style R² | 0.08 | 0.27 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.51 | **0.54** | 0.01 | -0.03 | 0.00 |
| unsmoothed (h0) | 0.28 | 0.34 | -0.01 | -0.05 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.00 | -0.07 | -0.11 | 0.07 | -0.08 | -0.14 | 0.03 | 0.05 | -0.04 | 0.02 | 0.01 | 0.04 | 0.18 | 0.08 | -0.08 | 0.08 | 0.12 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.86 | 0.28 | -2.29% | 2.88% | 22.8% |
| 2 | -0.52 | 0.29 | -1.30% | 1.84% | 14.6% |
| 5 | -0.32 | 0.37 | -0.75% | 1.39% | 11.0% |
| 10 | -0.14 | 0.41 | -0.29% | 0.89% | 7.1% |
| 20 | -0.05 | 0.43 | -0.08% | 0.61% | 4.8% |
| 40 | 0.08 | 0.50 | 0.13% | 0.45% | 3.6% |
| 60 | 0.11 | 0.51 | 0.17% | 0.40% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.30 | -0.35 | -0.44 | -0.44 | -0.45 | -0.39 | -0.22 | -0.33 | -0.33 | -0.30 | -0.19 | -0.15 | -0.16 | -0.28 | -0.26 | -0.13 | -0.07 | 0.02 | -0.00 | 0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.82 | -0.77 | -1.26 | -0.78 | -2.26 | -0.77 | -1.26 |
| 2013 | -0.80 | -0.54 | -1.06 | 0.96 | -0.23 | -0.54 | -1.06 |
| 2014 | 0.55 | -0.09 | -0.63 | -0.94 | -2.38 | -0.09 | -0.63 |
| 2015 | 0.79 | 0.94 | 0.45 | 0.27 | -1.21 | 0.94 | 0.45 |
| 2016 | -1.06 | 1.30 | 0.87 | -0.63 | -1.77 | 1.30 | 0.87 |
| 2017 | -0.54 | 0.90 | 0.46 | 1.11 | -0.16 | 0.90 | 0.46 |
| 2018 | 0.55 | 2.03 | 1.63 | 1.86 | 0.70 | 2.03 | 1.63 |
| 2019 | -1.90 | 0.01 | -0.31 | -1.56 | -2.52 | 0.01 | -0.31 |
| 2020 | 0.99 | 0.46 | 0.11 | 0.22 | -0.51 | 0.46 | 0.11 |
| 2021 | -1.20 | 0.50 | 0.20 | 1.28 | 0.37 | 0.50 | 0.20 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.51

- Top 1% of name-days: -117% of the gross P&L (18% of the absolute contributions); top 10 names: -51%.
- Returns clipped at ±30%: gross Sharpe 0.48 (return a year 0.74% against 0.83%).
- Against the market: long side 0.13% a year (Sharpe 0.12), short side 0.72% (Sharpe 0.38; positive = its names lagged the market); long share 15%. Raw: long 7.99%, short -7.16%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 68% | 0.56% | 0.63 | 0.27 |
| mid | 49% | 0.41% | 0.39 | 0.33 |
| high | -18% | -0.15% | -0.14 | 0.40 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FCEL@2004-01-02 | FCEL | -0.152% | -18.3% | 268 |
| CDLX@2018-02-09 | CDLX | -0.122% | -14.7% | 583 |
| PTCT@2013-06-20 | PTCT | -0.103% | -12.4% | 1826 |
| GME@2004-01-02 | GME | 0.086% | 10.4% | 2281 |
| TLRY@2018-07-19 | TLRY | 0.084% | 10.2% | 561 |
| TSLA@2010-06-29 | TSLA | -0.075% | -9.0% | 2517 |
| LLY@2004-01-02 | LLY | -0.073% | -8.8% | 2517 |
| MARA@2014-07-28 | MARA | -0.072% | -8.7% | 246 |
| APPY@2007-08-28 | RIOT | 0.068% | 8.3% | 432 |
| PBYI@2012-10-19 | PBYI | -0.068% | -8.1% | 1946 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-11-13 | CDLX@2018-02-09 | CDLX | -0.01406 | 42.9% | -0.6029% | -7.3% |  |
| 2020-09-23 | ACB@2018-10-23 | ACB | -0.01572 | -29.4% | 0.4618% | 5.6% |  |
| 2012-08-23 | ROSG@2007-02-27 | ROSG | -0.01327 | 34.5% | -0.4573% | -5.5% |  |
| 2020-12-23 | FCEL@2004-01-02 | FCEL | -0.01758 | 24.9% | -0.4378% | -5.3% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00138 | 295.4% | -0.4085% | -4.9% |  |
| 2021-02-08 | MARA@2014-07-28 | MARA | -0.00944 | 42.4% | -0.4004% | -4.8% |  |
| 2021-01-07 | FCEL@2004-01-02 | FCEL | -0.01757 | 21.9% | -0.3842% | -4.6% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00191 | 193.5% | -0.3695% | -4.5% |  |
| 2012-08-20 | ROSG@2007-02-27 | ROSG | -0.01430 | 23.4% | -0.3342% | -4.0% |  |
| 2017-12-28 | TACX@2004-01-27 | HMNY | -0.01165 | 28.0% | -0.3262% | -3.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.28

- Top 1% of name-days: -285% of the gross P&L (42% of the absolute contributions); top 10 names: 53%.
- Returns clipped at ±30%: gross Sharpe 0.26 (return a year 0.67% against 0.75%).
- Against the market: long side -0.93% a year (Sharpe -0.63), short side 1.68% (Sharpe 0.55; positive = its names lagged the market); long share -123%. Raw: long 3.90%, short -3.15%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 29% | 0.22% | 0.14 | 0.18 |
| mid | 60% | 0.45% | 0.25 | 0.21 |
| high | 11% | 0.08% | 0.05 | 0.27 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ARIA@2004-01-02 |  | 0.159% | 21.1% | 955 |
| MBI@2004-01-02 | MBI | -0.113% | -15.1% | 1658 |
| ATRA@2014-10-16 | ATRA | -0.109% | -14.5% | 927 |
| OSTK@2004-01-02 | OSTK | 0.106% | 14.1% | 1424 |
| CBI@2004-01-02 |  | -0.095% | -12.7% | 1182 |
| SNTA@2007-02-06 | MDGL | 0.094% | 12.6% | 787 |
| KOS@2011-05-11 | KOS | 0.093% | 12.4% | 1257 |
| FCX@2004-01-02 | FCX | 0.089% | 11.9% | 1638 |
| PTCT@2013-06-20 | PTCT | 0.089% | 11.9% | 1106 |
| MGNX@2013-10-10 | MGNX | 0.085% | 11.4% | 1030 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-10-09 | ARIA@2004-01-02 | ARIA | -0.01509 | -66.0% | 0.9958% | 13.3% |  |
| 2016-09-19 | AVII@2004-01-02 | SRPT | -0.01232 | 73.9% | -0.9097% | -12.1% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | -0.01151 | 74.6% | -0.8589% | -11.5% |  |
| 2013-05-06 | MBI@2004-01-02 | MBI | -0.01590 | 45.4% | -0.7212% | -9.6% |  |
| 2017-06-08 | NLNK@2011-11-11 | NLNK | -0.01578 | -41.2% | 0.6507% | 8.7% |  |
| 2016-10-06 | ALNY@2004-05-28 | ALNY | -0.01274 | -48.5% | 0.6179% | 8.2% |  |
| 2013-10-18 | ARIA@2004-01-02 | ARIA | -0.01487 | -40.7% | 0.6047% | 8.1% |  |
| 2019-01-14 | PCG@2004-01-02 | PCG | -0.01097 | -52.4% | 0.5746% | 7.7% |  |
| 2017-09-14 | PLSE@2016-05-18 | PLSE | -0.01242 | 45.9% | -0.5700% | -7.6% |  |
| 2018-06-19 | AVII@2004-01-02 | SRPT | -0.01503 | 36.8% | -0.5524% | -7.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.68 | -0.35 | -0.25 |

## Trials

Trials in this window, every evaluation counted: **41,596**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
