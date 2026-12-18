# r2_ow1_skill_trade_follow__tb_rank

13F trades of active filers (10-500 positions) weighted by point-in-time trade skill (SKT: buys minus sells, sector-relative return over the quarter after disclosure); skilled minus unskilled, rank transform.

Family OW, catalogue idea OW1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.68** |
| Sharpe, gross, unsmoothed | 0.68 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.72 / 0.72 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.66 / 0.66 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 22% / 12% / 9% |
| rank IC (1 session ahead), mean | 0.0014 |
| IC information ratio, annualised | 0.97 |
| IC t-stat (Newey-West, 10 lags) | 3.13 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0014 / 3.10 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.24 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.54 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.22 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.31 |
| Sharpe, net, traded one session later | -0.22 |
| Sharpe, net of the cost model ($100M) | -1.06 |
| annual return, net of 5 bps | -0.23% |
| daily turnover | 4.3% |
| cost-model cost a year | 1.42% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.29% / 0.25% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.68 | 0.44 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.68 | 0.44 |
| residual Sharpe after momentum and reversal | 0.72 | 0.44 |
| Sharpe, gross, returns clipped at ±30% | 0.66 | 0.41 |
| rank IC x 100 | 0.14 | 0.12 |
| IC t-stat | 3.13 | 2.41 |
| P&L t-stat, gross, unsmoothed | 2.24 | 1.50 |
| Sharpe, gross, best-net half-life | 0.54 | 0.33 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.22 | -0.38 |
| best-net half-life | 5 | 5 |
| style R² | 0.01 | 0.04 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.68 | **0.72** | -0.00 | -0.01 | 0.00 |
| unsmoothed (h0) | 0.68 | 0.72 | -0.00 | -0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | 0.02 | -0.00 | 0.06 | -0.02 | 0.03 | 0.00 | 0.06 | 0.02 | -0.00 | -0.02 | -0.01 | -0.03 | -0.04 | -0.02 | 0.01 | -0.21 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.31 | 0.68 | -0.32% | 0.78% | 6.2% |
| 2 | -0.27 | 0.57 | -0.29% | 0.63% | 5.0% |
| 5 | -0.22 | 0.54 | -0.23% | 0.55% | 4.3% |
| 10 | -0.25 | 0.45 | -0.27% | 0.49% | 3.9% |
| 20 | -0.32 | 0.31 | -0.35% | 0.44% | 3.5% |
| 40 | -0.30 | 0.26 | -0.34% | 0.39% | 3.1% |
| 60 | -0.24 | 0.28 | -0.29% | 0.37% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.14 | 0.13 | 0.12 | 0.13 | 0.12 | 0.12 | 0.14 | 0.16 | 0.15 | 0.16 | 0.15 | 0.14 | 0.14 | 0.13 | 0.10 | 0.09 | 0.07 | 0.08 | 0.10 | 0.10 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.15 | -0.12 | -1.33 | -0.12 | -1.33 | -0.00 | -0.87 |
| 2013 | 0.18 | 1.88 | 0.71 | 1.88 | 0.71 | 1.53 | 0.70 |
| 2014 | 0.29 | 1.66 | 0.55 | 1.66 | 0.55 | 1.52 | 0.68 |
| 2015 | 0.29 | 0.34 | -0.75 | 0.34 | -0.75 | 0.27 | -0.52 |
| 2016 | 0.15 | 0.29 | -0.72 | 0.29 | -0.72 | 0.20 | -0.59 |
| 2017 | -0.11 | -1.20 | -2.23 | -1.20 | -2.23 | -1.25 | -2.07 |
| 2018 | 0.17 | 0.99 | -0.05 | 0.99 | -0.05 | 0.61 | -0.20 |
| 2019 | 0.16 | 0.19 | -0.76 | 0.19 | -0.76 | 0.05 | -0.68 |
| 2020 | 0.21 | 1.87 | 1.07 | 1.87 | 1.07 | 1.55 | 0.92 |
| 2021 | 0.22 | 0.61 | -0.28 | 0.61 | -0.28 | 0.53 | -0.17 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.68

- Top 1% of name-days: 22% of the gross P&L (12% of the absolute contributions); top 10 names: 9%.
- Returns clipped at ±30%: gross Sharpe 0.66 (return a year 0.65% against 0.71%).
- Against the market: long side 0.40% a year (Sharpe 0.43), short side 0.30% (Sharpe 0.33; positive = its names lagged the market); long share 57%. Raw: long 8.26%, short -7.55%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 16% | 0.11% | 0.16 | 0.33 |
| mid | 57% | 0.40% | 0.60 | 0.35 |
| high | 27% | 0.19% | 0.35 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | 0.040% | 5.6% | 985 |
| PRTA@2012-12-21 | PRTA | -0.039% | -5.5% | 1911 |
| INSM@2004-01-02 | INSM | 0.037% | 5.2% | 2055 |
| GPRE@2006-03-15 | GPRE | -0.034% | -4.9% | 1869 |
| CSIQ@2006-11-09 | CSIQ | -0.034% | -4.8% | 2142 |
| CD@2004-01-02 | CAR | 0.034% | 4.8% | 2517 |
| SM@2004-01-02 | SM | 0.033% | 4.7% | 2307 |
| TSLA@2010-06-29 | TSLA | -0.026% | -3.6% | 2517 |
| RUBI@2014-04-02 | MGNI | 0.025% | 3.5% | 944 |
| VECO@2004-01-02 | VECO | 0.025% | 3.5% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00090 | 230.9% | 0.2072% | 2.9% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00103 | 172.2% | -0.1777% | -2.5% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00052 | 295.4% | 0.1543% | 2.2% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00100 | 146.0% | -0.1456% | -2.1% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00073 | 193.5% | 0.1421% | 2.0% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00090 | 130.4% | -0.1175% | -1.7% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00090 | 130.0% | 0.1170% | 1.7% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00102 | 114.4% | 0.1166% | 1.6% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00099 | 110.5% | 0.1090% | 1.5% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00053 | 199.7% | -0.1054% | -1.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.13 | 0.21 | 0.05 |

## Trials

Trials in this window, every evaluation counted: **17,824**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
