# r2_xs11_unfiled_news_move__base

Base of (ii): every such hard-article move, 8-K or not; -z[k] held 10 sessions from k+5.

Family XS, catalogue idea XS11; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.59** |
| Sharpe, gross, unsmoothed | 0.54 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.52 / 0.47 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.63 / 0.54 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 81% / 51% / 5% |
| rank IC (1 session ahead), mean | 0.0008 |
| IC information ratio, annualised | 0.56 |
| IC t-stat (Newey-West, 10 lags) | 1.83 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0035 / 1.53 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.74 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.58 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.04 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.04 |
| Sharpe, net, traded one session later | 0.05 |
| Sharpe, net of the cost model ($100M) | -1.32 |
| annual return, net of 5 bps | 0.18% |
| daily turnover | 16.8% |
| cost-model cost a year | 8.05% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.35% / 2.16% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.86.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.59 | 0.55 |
| best-gross half-life | 2 | 5 |
| Sharpe, gross, unsmoothed | 0.54 | 0.25 |
| residual Sharpe after momentum and reversal | 0.52 | 0.44 |
| Sharpe, gross, returns clipped at ±30% | 0.63 | 0.58 |
| rank IC x 100 | 0.08 | 0.06 |
| IC t-stat | 1.83 | 1.23 |
| P&L t-stat, gross, unsmoothed | 1.74 | 0.82 |
| Sharpe, gross, best-net half-life | 0.58 | 0.51 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.04 | 0.09 |
| best-net half-life | 5 | 10 |
| style R² | 0.06 | 0.09 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.59 | **0.52** | -0.05 | 0.16 | 0.01 |
| unsmoothed (h0) | 0.54 | 0.47 | -0.03 | 0.18 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.16 | 0.17 | 0.09 | -0.12 | 0.04 | 0.11 | -0.07 | -0.10 | -0.06 | -0.09 | 0.05 | 0.07 | 0.03 | 0.03 | 0.01 | 0.06 | -0.10 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.33 | 0.54 | -2.15% | 5.46% | 43.3% |
| 2 | -0.04 | 0.59 | -0.19% | 3.13% | 24.9% |
| 5 | 0.04 | 0.58 | 0.18% | 2.11% | 16.8% |
| 10 | 0.04 | 0.50 | 0.14% | 1.42% | 11.3% |
| 20 | -0.04 | 0.34 | -0.14% | 0.93% | 7.4% |
| 40 | -0.13 | 0.19 | -0.37% | 0.65% | 5.2% |
| 60 | -0.17 | 0.13 | -0.46% | 0.56% | 4.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.08 | 0.06 | 0.09 | 0.10 | 0.10 | 0.11 | 0.13 | 0.07 | 0.03 | 0.05 | 0.03 | 0.07 | 0.01 | 0.03 | 0.03 | 0.02 | 0.01 | 0.05 | 0.03 | 0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.21 | -0.04 | -0.91 | -0.06 | -1.18 | -0.04 | -0.78 |
| 2013 | -0.03 | -0.54 | -1.29 | -0.37 | -1.40 | -0.34 | -1.04 |
| 2014 | 0.31 | 1.99 | 1.13 | 1.58 | 0.39 | 1.89 | 1.17 |
| 2015 | 0.18 | 0.18 | -0.51 | 0.01 | -0.96 | 0.19 | -0.41 |
| 2016 | 0.01 | -0.30 | -0.91 | -0.47 | -1.33 | 0.48 | -0.04 |
| 2017 | 0.06 | -0.17 | -0.83 | 0.12 | -0.79 | -0.24 | -0.81 |
| 2018 | 0.15 | 0.47 | -0.13 | 0.69 | -0.19 | 0.37 | -0.15 |
| 2019 | 0.11 | 1.08 | 0.51 | 0.63 | -0.10 | 0.87 | 0.35 |
| 2020 | 0.15 | 2.12 | 1.67 | 2.18 | 1.47 | 2.11 | 1.74 |
| 2021 | 0.09 | 0.49 | -0.09 | 0.57 | -0.18 | -0.06 | -0.56 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.59

- Top 1% of name-days: 81% of the gross P&L (51% of the absolute contributions); top 10 names: 5%.
- Returns clipped at ±30%: gross Sharpe 0.63 (return a year 3.26% against 3.19%).
- Against the market: long side 0.26% a year (Sharpe 0.05), short side 2.89% (Sharpe 0.65; positive = its names lagged the market); long share 8%. Raw: long 8.13%, short -4.94%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 12% | 0.37% | 0.12 | 0.22 |
| mid | 35% | 1.11% | 0.31 | 0.31 |
| high | 54% | 1.71% | 0.51 | 0.47 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ALNY@2004-05-28 | ALNY | 0.467% | 14.6% | 2517 |
| PBYI@2012-10-19 | PBYI | 0.335% | 10.5% | 1715 |
| TSRO@2012-06-28 |  | 0.298% | 9.3% | 1203 |
| AVII@2004-01-02 | SRPT | -0.205% | -6.4% | 2100 |
| MDR@2004-01-02 | MDR | 0.203% | 6.4% | 893 |
| OCN@2004-01-02 | OCN | -0.199% | -6.2% | 1031 |
| RIMM@2004-01-02 | BB | -0.190% | -6.0% | 2304 |
| LC@2014-12-11 | LC | -0.182% | -5.7% | 353 |
| QURE@2014-02-05 | QURE | -0.178% | -5.6% | 1087 |
| APLS@2017-11-09 | APLS | -0.176% | -5.5% | 496 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-10-29 | PCG@2004-01-02 | PCG | 0.06351 | 32.4% | 2.0558% | 6.4% |  |
| 2018-12-03 | TSRO@2012-06-28 | TSRO | 0.02979 | 58.5% | 1.7418% | 5.5% |  |
| 2019-10-25 | PCG@2004-01-02 | PCG | 0.05452 | -30.6% | -1.6658% | -5.2% |  |
| 2020-11-09 | SABR@2014-04-17 | SABR | -0.03886 | 40.1% | -1.5586% | -4.9% |  |
| 2013-02-14 | STZ@2004-01-02 | STZ | 0.04172 | 37.2% | 1.5533% | 4.9% |  |
| 2019-10-28 | PCG@2004-01-02 | PCG | 0.06384 | -24.0% | -1.5321% | -4.8% |  |
| 2018-06-04 | NKTR@2004-01-02 | NKTR | 0.03570 | -41.8% | -1.4930% | -4.7% |  |
| 2020-05-29 | ARVN@2018-09-27 | ARVN | 0.05424 | -25.8% | -1.4006% | -4.4% |  |
| 2013-10-31 | ARIA@2004-01-02 | ARIA | 0.03040 | -44.4% | -1.3509% | -4.2% |  |
| 2019-08-01 | MYGN@2004-01-02 | MYGN | -0.02413 | 54.5% | -1.3141% | -4.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.54

- Top 1% of name-days: 51% of the gross P&L (14% of the absolute contributions); top 10 names: 33%.
- Returns clipped at ±30%: gross Sharpe 0.54 (return a year 3.40% against 3.55%).
- Against the market: long side -0.42% a year (Sharpe -0.07), short side 3.93% (Sharpe 0.80; positive = its names lagged the market); long share -12%. Raw: long 7.36%, short -3.80%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 1% | 0.04% | 0.01 | 0.22 |
| mid | 54% | 1.91% | 0.44 | 0.31 |
| high | 45% | 1.60% | 0.38 | 0.47 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ALNY@2004-05-28 | ALNY | 0.564% | 15.9% | 381 |
| AVII@2004-01-02 | SRPT | -0.544% | -15.3% | 287 |
| OCN@2004-01-02 | OCN | -0.384% | -10.8% | 63 |
| PBYI@2012-10-19 | PBYI | 0.374% | 10.5% | 223 |
| ALDR@2014-05-08 | ALDR | 0.326% | 9.2% | 116 |
| TSRO@2012-06-28 | TSRO | 0.324% | 9.1% | 147 |
| STZ@2004-01-02 | STZ | 0.258% | 7.2% | 126 |
| AERI@2013-10-25 | AERI | 0.249% | 7.0% | 167 |
| MMR@2004-01-02 | MMR | 0.232% | 6.5% | 27 |
| BPA@2004-01-02 | ANIP | -0.229% | -6.4% | 147 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-10-25 | PCG@2004-01-02 | PCG | 0.09256 | -30.6% | -2.8282% | -8.0% |  |
| 2015-01-13 | OCN@2004-01-02 | OCN | 0.07467 | -36.2% | -2.7014% | -7.6% |  |
| 2019-09-16 | ALDR@2014-05-08 | ALDR | 0.02971 | 83.9% | 2.4924% | 7.0% |  |
| 2013-02-14 | STZ@2004-01-02 | STZ | 0.06685 | 37.2% | 2.4890% | 7.0% |  |
| 2019-10-28 | PCG@2004-01-02 | PCG | 0.10023 | -24.0% | -2.4055% | -6.8% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | 0.02722 | 87.0% | 2.3680% | 6.7% |  |
| 2018-12-03 | TSRO@2012-06-28 | TSRO | 0.03198 | 58.5% | 1.8701% | 5.3% |  |
| 2018-06-04 | NKTR@2004-01-02 | NKTR | 0.04416 | -41.8% | -1.8466% | -5.2% |  |
| 2019-10-29 | PCG@2004-01-02 | PCG | 0.05661 | 32.4% | 1.8325% | 5.2% |  |
| 2019-08-09 | NKTR@2004-01-02 | NKTR | -0.05714 | -29.3% | 1.6714% | 4.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.01 | 0.06 | 0.15 |

## Trials

Trials in this window, every evaluation counted: **16,438**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
