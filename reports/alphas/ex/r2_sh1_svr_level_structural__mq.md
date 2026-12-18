# r2_sh1_svr_level_structural__mq

SH1: minus the persistent off-exchange short ratio net of where the stock trades: -(Q_w ⟂ K), Q_w the volume-weighted logit FINRA short ratio (SV/TV) over w sessions minus its daily median, K = 21-session off-exchange share and log trade size, log price, log 63-session dollar volume, log 63-session volatility; FINRA files and bars through t-1; w = 126; mean of the daily logit ratios q* instead of the volume-weighted Q (variant b).

Family SH, catalogue idea SH1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.86** |
| Sharpe, gross, unsmoothed | 0.85 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.62 / 0.65 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.85 / 0.86 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 11% / 11% / -9% |
| rank IC (1 session ahead), mean | 0.0007 |
| IC information ratio, annualised | 0.34 |
| IC t-stat (Newey-West, 10 lags) | 0.97 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0007 / 0.97 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.47 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.85 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.52 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.51 |
| Sharpe, net, traded one session later | 0.49 |
| Sharpe, net of the cost model ($100M) | 0.24 |
| annual return, net of 5 bps | 0.85% |
| daily turnover | 2.3% |
| cost-model cost a year | 0.75% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.73% / 0.68% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.86 | 0.90 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.85 | 0.88 |
| residual Sharpe after momentum and reversal | 0.62 | 0.75 |
| Sharpe, gross, returns clipped at ±30% | 0.85 | 0.91 |
| rank IC x 100 | 0.07 | 0.12 |
| IC t-stat | 0.97 | 1.57 |
| P&L t-stat, gross, unsmoothed | 2.47 | 2.60 |
| Sharpe, gross, best-net half-life | 0.85 | 0.88 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.52 | 0.59 |
| best-net half-life | 10 | 20 |
| style R² | 0.25 | 0.27 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.86 | **0.62** | 0.10 | 0.10 | 0.13 |
| unsmoothed (h0) | 0.85 | 0.65 | 0.10 | 0.07 | 0.10 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | 0.01 | -0.07 | -0.00 | 0.08 | -0.09 | 0.27 | -0.33 | 0.19 | 0.08 | -0.16 | 0.00 | 0.03 | 0.02 | 0.11 | 0.25 | 0.05 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.38 | 0.85 | 0.61% | 0.50% | 4.0% |
| 2 | 0.48 | 0.86 | 0.79% | 0.35% | 2.8% |
| 5 | 0.51 | 0.86 | 0.84% | 0.31% | 2.5% |
| 10 | 0.52 | 0.85 | 0.85% | 0.29% | 2.3% |
| 20 | 0.52 | 0.84 | 0.84% | 0.27% | 2.2% |
| 40 | 0.46 | 0.78 | 0.75% | 0.26% | 2.1% |
| 60 | 0.41 | 0.72 | 0.68% | 0.25% | 2.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.07 | 0.07 | 0.06 | 0.06 | 0.06 | 0.07 | 0.07 | 0.07 | 0.06 | 0.06 | 0.06 | 0.05 | 0.05 | 0.05 | 0.05 | 0.04 | 0.04 | 0.04 | 0.04 | 0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.31 | 2.72 | 2.18 | 2.73 | 1.98 | 2.68 | 2.17 |
| 2013 | -0.14 | -0.10 | -0.71 | -0.01 | -0.83 | -0.08 | -0.65 |
| 2014 | 0.17 | 2.23 | 1.75 | 2.42 | 1.78 | 2.09 | 1.65 |
| 2015 | -0.03 | 1.21 | 0.72 | 1.08 | 0.45 | 1.29 | 0.82 |
| 2016 | 0.28 | 1.23 | 0.86 | 1.33 | 0.85 | 1.19 | 0.83 |
| 2017 | 0.21 | 2.42 | 2.00 | 2.57 | 2.01 | 2.36 | 1.95 |
| 2018 | -0.47 | -0.23 | -0.61 | -0.29 | -0.77 | -0.24 | -0.60 |
| 2019 | 0.20 | 2.17 | 1.72 | 2.34 | 1.75 | 2.13 | 1.69 |
| 2020 | -0.23 | -0.83 | -1.05 | -1.22 | -1.51 | -0.77 | -0.98 |
| 2021 | 0.44 | 1.31 | 1.04 | 1.30 | 0.93 | 1.34 | 1.07 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.86

- Top 1% of name-days: 11% of the gross P&L (11% of the absolute contributions); top 10 names: -9%.
- Returns clipped at ±30%: gross Sharpe 0.85 (return a year 1.36% against 1.40%).
- Against the market: long side 0.75% a year (Sharpe 0.89), short side 0.67% (Sharpe 0.75; positive = its names lagged the market); long share 53%. Raw: long 8.61%, short -7.21%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 77% | 1.08% | 0.79 | 0.34 |
| mid | -0% | -0.00% | -0.00 | 0.34 |
| high | 23% | 0.32% | 0.47 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CD@2004-01-02 | CAR | -0.040% | -2.8% | 2517 |
| TWP@2004-01-02 | TREX | -0.033% | -2.3% | 2517 |
| W@2014-10-02 | W | -0.031% | -2.2% | 1573 |
| AMD@2004-01-02 | AMD | -0.030% | -2.2% | 1531 |
| ICPT@2012-10-11 | ICPT | 0.030% | 2.1% | 2013 |
| EXAS@2004-01-02 | EXAS | -0.029% | -2.1% | 2517 |
| NXPI@2010-08-06 | NXPI | 0.029% | 2.1% | 2517 |
| WAL@2005-06-30 | WAL | 0.029% | 2.1% | 2517 |
| SGMS@2004-01-02 | SGMS | -0.028% | -2.0% | 2517 |
| LOGI@2004-01-02 | LOGI | -0.027% | -1.9% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00099 | 230.9% | 0.2285% | 1.6% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00066 | 281.1% | 0.1854% | 1.3% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00107 | 112.2% | -0.1199% | -0.9% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00059 | 199.7% | 0.1175% | 0.8% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | -0.00104 | 110.5% | -0.1152% | -0.8% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00039 | 295.4% | 0.1152% | 0.8% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00091 | 121.7% | -0.1106% | -0.8% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | 0.00098 | 106.0% | 0.1042% | 0.7% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00073 | 140.1% | 0.1025% | 0.7% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00091 | 112.4% | -0.1020% | -0.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.85

- Top 1% of name-days: 5% of the gross P&L (11% of the absolute contributions); top 10 names: -6%.
- Returns clipped at ±30%: gross Sharpe 0.86 (return a year 1.34% against 1.36%).
- Against the market: long side 0.71% a year (Sharpe 0.85), short side 0.65% (Sharpe 0.75; positive = its names lagged the market); long share 52%. Raw: long 8.59%, short -7.24%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 76% | 1.03% | 0.76 | 0.34 |
| mid | -0% | -0.00% | -0.00 | 0.34 |
| high | 24% | 0.33% | 0.49 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CD@2004-01-02 | CAR | -0.040% | -2.9% | 2517 |
| TWP@2004-01-02 | TREX | -0.033% | -2.4% | 2517 |
| AMD@2004-01-02 | AMD | -0.031% | -2.3% | 1531 |
| W@2014-10-02 | W | -0.031% | -2.3% | 1573 |
| ICPT@2012-10-11 | ICPT | 0.029% | 2.2% | 2012 |
| SGMS@2004-01-02 | SGMS | -0.029% | -2.1% | 2517 |
| NXPI@2010-08-06 | NXPI | 0.029% | 2.1% | 2517 |
| WAL@2005-06-30 | WAL | 0.029% | 2.1% | 2517 |
| LOGI@2004-01-02 | LOGI | -0.027% | -2.0% | 2517 |
| CTRN@2005-05-18 | CTRN | 0.026% | 1.9% | 2498 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00097 | 230.9% | 0.2235% | 1.6% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00064 | 281.1% | 0.1812% | 1.3% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00042 | 295.4% | 0.1228% | 0.9% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00108 | 112.2% | -0.1208% | -0.9% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00070 | 171.6% | -0.1205% | -0.9% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00097 | 121.7% | -0.1176% | -0.9% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | -0.00105 | 110.5% | -0.1160% | -0.9% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00057 | 199.7% | 0.1141% | 0.8% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | 0.00100 | 106.0% | 0.1058% | 0.8% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00093 | 112.4% | -0.1045% | -0.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.06 | 0.10 | 0.28 |

## Trials

Trials in this window, every evaluation counted: **15,304**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
