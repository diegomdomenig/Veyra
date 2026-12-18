# r2_ps42_extreme_day_info_split__1530_ts_c15

__1530_ts with the low-info cut at 0.15.

Family PS, catalogue idea PS42; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.69** |
| Sharpe, gross, unsmoothed | 0.68 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.74 / 0.68 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.62 / 0.65 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 71% / 33% / 17% |
| rank IC (1 session ahead), mean | 0.0005 |
| IC information ratio, annualised | 0.27 |
| IC t-stat (Newey-West, 10 lags) | 0.54 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0029 / 0.71 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.02 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.42 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.02 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.38 |
| Sharpe, net, traded one session later | -0.29 |
| Sharpe, net of the cost model ($100M) | -0.69 |
| annual return, net of 5 bps | -0.03% |
| daily turnover | 4.1% |
| cost-model cost a year | 1.67% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.64% / 0.10% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 61% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.82.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.69 | 0.87 |
| best-gross half-life | 2 | 0 |
| Sharpe, gross, unsmoothed | 0.68 | 0.87 |
| residual Sharpe after momentum and reversal | 0.74 | 0.83 |
| Sharpe, gross, returns clipped at ±30% | 0.62 | 0.83 |
| rank IC x 100 | 0.05 | 0.11 |
| IC t-stat | 0.54 | 1.04 |
| P&L t-stat, gross, unsmoothed | 2.02 | 2.75 |
| Sharpe, gross, best-net half-life | 0.42 | 0.73 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.02 | 0.44 |
| best-net half-life | 60 | 60 |
| style R² | 0.06 | 0.13 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.69 | **0.74** | 0.01 | -0.09 | 0.00 |
| unsmoothed (h0) | 0.68 | 0.68 | -0.02 | 0.03 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.07 | 0.05 | -0.05 | -0.00 | -0.04 | 0.01 | 0.17 | 0.02 | 0.09 | 0.04 | -0.09 | -0.04 | 0.00 | 0.01 | -0.01 | 0.06 | -0.20 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.83 | 0.68 | -7.28% | 13.11% | 104.0% |
| 2 | -0.38 | 0.69 | -1.93% | 5.22% | 41.4% |
| 5 | -0.38 | 0.45 | -1.34% | 2.69% | 21.4% |
| 10 | -0.35 | 0.37 | -0.84% | 1.48% | 11.7% |
| 20 | -0.32 | 0.26 | -0.60% | 0.85% | 6.7% |
| 40 | -0.06 | 0.42 | -0.10% | 0.58% | 4.6% |
| 60 | -0.02 | 0.42 | -0.03% | 0.52% | 4.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.05 | 0.09 | 0.02 | 0.02 | 0.02 | 0.10 | 0.13 | 0.01 | 0.03 | -0.07 | 0.15 | 0.07 | 0.09 | -0.05 | 0.04 | 0.05 | 0.02 | 0.03 | 0.01 | -0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.22 | 1.32 | 0.12 | 0.81 | -0.87 | 1.21 | 0.67 |
| 2013 | 0.14 | 2.64 | 0.91 | 2.21 | -0.15 | 0.38 | -0.22 |
| 2014 | -0.42 | 0.74 | -0.60 | -1.28 | -3.29 | 0.39 | -0.03 |
| 2015 | 0.08 | 1.56 | 0.33 | 2.08 | 0.51 | -0.29 | -0.80 |
| 2016 | 0.01 | 0.45 | -0.54 | -0.09 | -1.33 | -0.31 | -0.87 |
| 2017 | -0.08 | 0.68 | -0.68 | 1.58 | -0.26 | 0.99 | 0.55 |
| 2018 | -0.16 | -1.93 | -3.31 | -1.66 | -3.42 | 0.49 | -0.01 |
| 2019 | -0.16 | -0.24 | -1.35 | 0.43 | -1.01 | -0.27 | -0.71 |
| 2020 | 1.08 | 0.06 | -0.63 | 0.65 | -0.34 | 1.19 | 0.86 |
| 2021 | 0.13 | 1.67 | 1.04 | 1.68 | 0.69 | 0.11 | -0.30 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.69

- Top 1% of name-days: 71% of the gross P&L (33% of the absolute contributions); top 10 names: 17%.
- Returns clipped at ±30%: gross Sharpe 0.62 (return a year 2.90% against 3.49%).
- Against the market: long side 0.36% a year (Sharpe 0.09), short side 3.12% (Sharpe 0.81; positive = its names lagged the market); long share 10%. Raw: long 5.52%, short -2.03%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 13% | 0.45% | 0.15 | 0.28 |
| mid | 54% | 1.89% | 0.63 | 0.28 |
| high | 33% | 1.15% | 0.42 | 0.25 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.488% | 14.0% | 415 |
| OVAS@2013-04-30 | OVAS | 0.194% | 5.6% | 117 |
| BBBY@2004-01-02 | BBBY | -0.192% | -5.5% | 540 |
| INSY@2013-05-02 | INSY | -0.184% | -5.3% | 353 |
| AMTD@2004-01-02 | AMTD | -0.175% | -5.0% | 606 |
| ICPT@2012-10-11 | ICPT | 0.164% | 4.7% | 588 |
| FXCM@2010-12-02 | FXCM | 0.163% | 4.7% | 134 |
| RECN@2004-01-02 | RGP | -0.156% | -4.5% | 630 |
| PBYI@2012-10-19 | PBYI | 0.155% | 4.4% | 593 |
| LE@2014-04-07 | LE | 0.149% | 4.3% | 120 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-06-03 | BBBY@2004-01-02 | BBBY | 0.09428 | -27.8% | -2.6221% | -7.5% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.01880 | 134.8% | 2.5348% | 7.3% |  |
| 2021-12-27 | BBIO@2019-06-27 | BBIO | -0.02592 | -72.0% | 1.8660% | 5.4% |  |
| 2019-07-23 | LCI@2004-01-02 | LCI | 0.08514 | -19.5% | -1.6583% | -4.8% |  |
| 2016-09-19 | AVII@2004-01-02 | SRPT | 0.02201 | 73.9% | 1.6258% | 4.7% |  |
| 2019-10-01 | AMTD@2004-01-02 | AMTD | 0.06200 | -25.8% | -1.5971% | -4.6% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.01718 | -87.3% | 1.5005% | 4.3% | yes |
| 2021-12-03 | ESPR@2013-06-26 | ESPR | -0.03100 | -41.5% | 1.2854% | 3.7% |  |
| 2021-01-26 | GME@2004-01-02 | GME | 0.01332 | 92.7% | 1.2349% | 3.5% |  |
| 2018-06-19 | PTCT@2013-06-20 | PTCT | 0.04002 | -30.6% | -1.2237% | -3.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.68

- Top 1% of name-days: 99% of the gross P&L (17% of the absolute contributions); top 10 names: 22%.
- Returns clipped at ±30%: gross Sharpe 0.65 (return a year 5.33% against 5.99%).
- Against the market: long side -0.64% a year (Sharpe -0.10), short side 6.62% (Sharpe 1.00; positive = its names lagged the market); long share -11%. Raw: long 2.70%, short 3.28%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 29% | 1.71% | 0.31 | 0.22 |
| mid | 73% | 4.38% | 0.85 | 0.21 |
| high | -2% | -0.10% | -0.02 | 0.18 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.469% | 7.8% | 15 |
| LE@2014-04-07 | LE | 0.337% | 5.6% | 18 |
| ICPT@2012-10-11 | ICPT | 0.302% | 5.0% | 41 |
| BBBY@2004-01-02 | BBBY | -0.297% | -5.0% | 20 |
| DCPH@2017-09-28 | DCPH | -0.280% | -4.7% | 24 |
| ALNY@2004-05-28 | ALNY | 0.271% | 4.5% | 39 |
| MOV@2004-01-02 | MOV | -0.263% | -4.4% | 34 |
| THOR@2004-01-02 | THOR | 0.257% | 4.3% | 30 |
| FXCM@2010-12-02 | FXCM | 0.254% | 4.3% | 9 |
| IPOC@2020-06-12 | CLOV | 0.250% | 4.2% | 3 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | 0.02797 | 134.8% | 3.7713% | 6.3% |  |
| 2019-08-13 | DCPH@2017-09-28 | DCPH | -0.04096 | 79.9% | -3.2751% | -5.5% |  |
| 2019-07-23 | LCI@2004-01-02 | LCI | 0.15020 | -19.5% | -2.9255% | -4.9% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | 0.03323 | 85.8% | 2.8522% | 4.8% |  |
| 2019-09-05 | LE@2014-04-07 | LE | 0.08109 | 35.2% | 2.8511% | 4.8% |  |
| 2015-08-18 | OMER@2009-10-08 | OMER | 0.03904 | 72.0% | 2.8117% | 4.7% |  |
| 2021-06-03 | BBBY@2004-01-02 | BBBY | 0.09428 | -27.8% | -2.6221% | -4.4% |  |
| 2016-03-03 | CWEI@2004-01-02 | CWEI | -0.09136 | 25.6% | -2.3399% | -3.9% |  |
| 2021-01-27 | AMCXV@2011-06-16 | AMCX | -0.12049 | -19.3% | 2.3281% | 3.9% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.02040 | 108.0% | -2.2029% | -3.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.00 | 0.10 | 0.04 |

## Trials

Trials in this window, every evaluation counted: **37,732**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
