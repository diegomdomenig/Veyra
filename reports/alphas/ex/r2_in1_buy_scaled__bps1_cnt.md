# r2_in1_buy_scaled__bps1_cnt

IN1: discretionary open-market purchases (code P, no 10b5-1 flag, priced within 20% of the close) by officers and directors who are people, per owner and known session, of at least $10,000; only purchases of at least 1 bp of market cap, 1 per owner-day, decayed over 40 sessions.

Family IN, catalogue idea IN1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.31** |
| Sharpe, gross, unsmoothed | 0.29 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.54 / 0.41 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.40 / 0.45 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 427% / 22% / 87% |
| rank IC (1 session ahead), mean | 0.0081 |
| IC information ratio, annualised | 1.16 |
| IC t-stat (Newey-West, 10 lags) | 3.83 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 97% |
| event IC (scored names only), mean / t-stat | 0.0078 / 2.39 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.90 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.31 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.04 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.04 |
| Sharpe, net, traded one session later | 0.02 |
| Sharpe, net of the cost model ($100M) | -0.43 |
| annual return, net of 5 bps | 0.09% |
| daily turnover | 2.9% |
| cost-model cost a year | 1.42% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.41% / 0.26% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.73.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.31 | 0.27 |
| best-gross half-life | 60 | 0 |
| Sharpe, gross, unsmoothed | 0.29 | 0.27 |
| residual Sharpe after momentum and reversal | 0.54 | 0.20 |
| Sharpe, gross, returns clipped at ±30% | 0.40 | 0.32 |
| rank IC x 100 | 0.81 | 0.20 |
| IC t-stat | 3.83 | 1.62 |
| P&L t-stat, gross, unsmoothed | 0.90 | 0.80 |
| Sharpe, gross, best-net half-life | 0.31 | 0.26 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.04 | 0.11 |
| best-net half-life | 60 | 60 |
| style R² | 0.24 | 0.67 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.31 | **0.54** | -0.21 | -0.02 | 0.17 |
| unsmoothed (h0) | 0.29 | 0.41 | -0.17 | 0.00 | 0.08 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.15 | 0.17 | -0.11 | -0.09 | 0.04 | -0.02 | -0.38 | 0.00 | -0.23 | -0.06 | 0.25 | 0.27 | 0.16 | 0.30 | -0.16 | 0.24 | 0.04 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.24 | 0.29 | -0.64% | 1.17% | 9.3% |
| 2 | -0.21 | 0.19 | -0.56% | 0.83% | 6.6% |
| 5 | -0.21 | 0.15 | -0.54% | 0.68% | 5.4% |
| 10 | -0.16 | 0.17 | -0.40% | 0.56% | 4.5% |
| 20 | -0.09 | 0.21 | -0.21% | 0.47% | 3.7% |
| 40 | 0.00 | 0.28 | 0.01% | 0.40% | 3.1% |
| 60 | 0.04 | 0.31 | 0.09% | 0.37% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.81 | 0.81 | 0.79 | 0.81 | 0.80 | 0.79 | 0.80 | 0.77 | 0.79 | 0.74 | 0.78 | 0.82 | 0.88 | 0.83 | 0.84 | 0.83 | 0.82 | 0.79 | 0.81 | 0.82 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.46 | 0.31 | 0.05 | -0.46 | -0.98 | 0.31 | 0.05 |
| 2013 | 0.86 | 0.34 | 0.06 | 0.10 | -0.41 | 0.34 | 0.06 |
| 2014 | 1.57 | -0.60 | -0.92 | -0.88 | -1.48 | -0.60 | -0.92 |
| 2015 | 0.55 | -0.42 | -0.66 | -0.28 | -0.76 | -0.42 | -0.66 |
| 2016 | -0.15 | 1.83 | 1.54 | 1.11 | 0.61 | 1.83 | 1.54 |
| 2017 | 1.12 | 0.44 | 0.10 | 1.23 | 0.66 | 0.44 | 0.10 |
| 2018 | 0.44 | -0.45 | -0.75 | 0.47 | -0.11 | -0.45 | -0.75 |
| 2019 | 1.00 | 2.64 | 2.38 | 1.66 | 1.12 | 2.64 | 2.38 |
| 2020 | 0.72 | -0.27 | -0.52 | 0.44 | -0.05 | -0.27 | -0.52 |
| 2021 | 1.58 | -0.58 | -0.88 | -0.43 | -0.95 | -0.58 | -0.88 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.31

- Top 1% of name-days: 427% of the gross P&L (22% of the absolute contributions); top 10 names: 87%.
- Returns clipped at ±30%: gross Sharpe 0.40 (return a year 0.84% against 0.70%).
- Against the market: long side 0.41% a year (Sharpe 0.15), short side 0.26% (Sharpe 0.15; positive = its names lagged the market); long share 61%. Raw: long 8.30%, short -7.59%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 85% | 0.60% | 0.33 | 0.46 |
| mid | 39% | 0.28% | 0.18 | 0.33 |
| high | -24% | -0.17% | -0.21 | 0.21 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | 0.162% | 23.0% | 2328 |
| BLNK@2018-02-14 | BLNK | 0.112% | 16.0% | 336 |
| CD@2004-01-02 | CAR | 0.092% | 13.1% | 2517 |
| MDCO@2004-01-02 |  | 0.087% | 12.3% | 2034 |
| AXSM@2015-11-19 | AXSM | 0.086% | 12.3% | 695 |
| TROX@2012-06-18 | TROX | -0.082% | -11.6% | 1658 |
| ESPR@2013-06-26 | ESPR | 0.078% | 11.2% | 1762 |
| CAS@2004-01-02 | CAS | -0.078% | -11.1% | 794 |
| TDG@2006-03-15 | TDG | 0.076% | 10.9% | 2517 |
| UPWK@2018-10-03 | UPWK | 0.076% | 10.8% | 568 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00686 | 199.7% | 1.3711% | 19.5% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00707 | -81.2% | -0.5739% | -8.2% | yes |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00284 | 193.5% | 0.5489% | 7.8% |  |
| 2013-11-12 | AVII@2004-01-02 | SRPT | 0.00829 | -64.0% | -0.5305% | -7.6% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | 0.00466 | 87.7% | 0.4090% | 5.8% |  |
| 2014-01-16 | AVII@2004-01-02 | SRPT | 0.00941 | 40.1% | 0.3776% | 5.4% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00291 | 119.6% | 0.3486% | 5.0% |  |
| 2016-01-29 | TMSTw@2014-06-19 | TMST | 0.00410 | 75.0% | 0.3076% | 4.4% |  |
| 2012-08-02 | HTI@2004-11-01 | HALO | 0.00613 | -49.8% | -0.3049% | -4.3% |  |
| 2021-08-12 | IPOB@2020-06-18 | OPEN | 0.01231 | 24.0% | 0.2956% | 4.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.29

- Top 1% of name-days: 567% of the gross P&L (32% of the absolute contributions); top 10 names: 45%.
- Returns clipped at ±30%: gross Sharpe 0.45 (return a year 1.16% against 0.78%).
- Against the market: long side 0.45% a year (Sharpe 0.13), short side 0.32% (Sharpe 0.15; positive = its names lagged the market); long share 58%. Raw: long 8.30%, short -7.53%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 144% | 1.12% | 0.56 | 0.45 |
| mid | -2% | -0.02% | -0.01 | 0.33 |
| high | -42% | -0.33% | -0.30 | 0.22 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AXK@2004-01-02 | AXDX | 0.172% | 22.2% | 1292 |
| ARVN@2018-09-27 | ARVN | 0.168% | 21.7% | 513 |
| ASPS@2009-08-10 | ASPS | 0.122% | 15.7% | 2223 |
| AAVL@2014-07-31 | ADVM | -0.119% | -15.3% | 640 |
| KOD@2018-10-04 | KOD | 0.113% | 14.5% | 492 |
| REXX@2007-07-25 | REXX | -0.111% | -14.3% | 839 |
| AVEO@2010-03-12 | AVEO | -0.110% | -14.2% | 355 |
| ZOLT@2004-01-02 |  | 0.109% | 14.0% | 543 |
| MDCO@2004-01-02 |  | 0.101% | 13.0% | 2034 |
| CLN@2004-01-02 | CLSN | -0.099% | -12.7% | 21 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00544 | 199.7% | 1.0865% | 14.0% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | 0.00991 | 95.1% | 0.9422% | 12.1% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.01092 | -81.2% | -0.8860% | -11.4% | yes |
| 2013-11-12 | AVII@2004-01-02 | SRPT | 0.01293 | -64.0% | -0.8279% | -10.7% |  |
| 2021-04-29 | AAVL@2014-07-31 | ADVM | 0.01276 | -62.3% | -0.7947% | -10.2% |  |
| 2021-06-02 | BBBY@2004-01-02 | BBBY | 0.01007 | 62.1% | 0.6255% | 8.1% |  |
| 2012-11-06 | SREV@2011-03-25 | SREV | 0.01336 | -37.9% | -0.5068% | -6.5% |  |
| 2013-05-02 | AVEO@2010-03-12 | AVEO | 0.01006 | -49.6% | -0.4993% | -6.4% |  |
| 2012-02-03 | ZOLT@2004-01-02 | ZOLT | 0.01181 | 38.4% | 0.4538% | 5.8% |  |
| 2012-08-02 | HTI@2004-11-01 | HALO | 0.00822 | -49.8% | -0.4090% | -5.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.73 | 0.70 | 0.69 |

## Trials

Trials in this window, every evaluation counted: **13,974**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
