# r2_nw78_same_article_laggard__wide_ctrl_own

Control: the laggards of __wide score their own reversal, -z_own / 2.

Family NW, catalogue idea NW78; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.66** |
| Sharpe, gross, unsmoothed | 0.35 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.64 / 0.21 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.70 / 0.40 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 111% / 25% / 81% |
| rank IC (1 session ahead), mean | 0.0004 |
| IC information ratio, annualised | 0.08 |
| IC t-stat (Newey-West, 10 lags) | 0.25 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | 0.0071 / 1.58 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.00 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.66 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.13 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.13 |
| Sharpe, net, traded one session later | 0.03 |
| Sharpe, net of the cost model ($100M) | -0.35 |
| annual return, net of 5 bps | 0.23% |
| daily turnover | 5.7% |
| cost-model cost a year | 1.57% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.83% / 0.36% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.66 | 0.67 |
| best-gross half-life | 60 | 10 |
| Sharpe, gross, unsmoothed | 0.35 | 0.47 |
| residual Sharpe after momentum and reversal | 0.64 | 0.53 |
| Sharpe, gross, returns clipped at ±30% | 0.70 | 0.69 |
| rank IC x 100 | 0.04 | 0.32 |
| IC t-stat | 0.25 | 2.15 |
| P&L t-stat, gross, unsmoothed | 1.00 | 1.40 |
| Sharpe, gross, best-net half-life | 0.66 | 0.55 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.13 | 0.09 |
| best-net half-life | 60 | 60 |
| style R² | 0.03 | 0.05 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.66 | **0.64** | -0.04 | 0.04 | 0.01 |
| unsmoothed (h0) | 0.35 | 0.21 | 0.07 | 0.17 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.10 | 0.11 | -0.02 | 0.00 | 0.01 | 0.02 | -0.08 | -0.08 | 0.03 | -0.10 | 0.01 | 0.02 | 0.01 | 0.01 | -0.02 | 0.03 | 0.05 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.10 | 0.35 | -9.09% | 10.37% | 82.3% |
| 2 | -1.39 | 0.31 | -4.63% | 5.41% | 43.0% |
| 5 | -0.77 | 0.50 | -2.08% | 3.18% | 25.2% |
| 10 | -0.35 | 0.62 | -0.82% | 2.01% | 15.9% |
| 20 | -0.10 | 0.66 | -0.19% | 1.28% | 10.1% |
| 40 | 0.06 | 0.66 | 0.10% | 0.86% | 6.8% |
| 60 | 0.13 | 0.66 | 0.23% | 0.72% | 5.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.04 | -0.13 | 0.03 | -0.10 | -0.08 | 0.26 | 0.14 | 0.11 | -0.15 | -0.07 | -0.33 | -0.52 | -0.29 | -0.15 | 0.05 | 0.19 | 0.39 | 0.16 | 0.05 | -0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.13 | 0.88 | 0.24 | 1.34 | -1.88 | 0.88 | 0.24 |
| 2013 | 0.40 | 1.09 | 0.31 | 0.66 | -2.82 | 1.09 | 0.31 |
| 2014 | -0.02 | 0.31 | -0.42 | 0.19 | -3.26 | 0.31 | -0.42 |
| 2015 | 0.65 | 0.77 | 0.16 | 1.31 | -1.01 | 0.77 | 0.16 |
| 2016 | 0.48 | 0.40 | -0.14 | 0.43 | -2.04 | 0.40 | -0.14 |
| 2017 | 0.58 | 1.05 | 0.52 | 0.23 | -2.48 | 1.05 | 0.52 |
| 2018 | -0.72 | 1.37 | 0.82 | 1.67 | -0.80 | 1.37 | 0.82 |
| 2019 | 0.01 | 0.89 | 0.40 | 0.36 | -2.08 | 0.89 | 0.40 |
| 2020 | -0.93 | 1.53 | 1.11 | 0.18 | -1.70 | 1.53 | 1.11 |
| 2021 | 0.13 | -1.36 | -1.87 | -1.78 | -3.62 | -1.36 | -1.87 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.66

- Top 1% of name-days: 111% of the gross P&L (25% of the absolute contributions); top 10 names: 81%.
- Returns clipped at ±30%: gross Sharpe 0.70 (return a year 1.21% against 1.19%).
- Against the market: long side 0.83% a year (Sharpe 0.46), short side 0.36% (Sharpe 0.19; positive = its names lagged the market); long share 70%. Raw: long 8.69%, short -7.50%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 22% | 0.26% | 0.31 | 0.17 |
| mid | 29% | 0.35% | 0.36 | 0.23 |
| high | 49% | 0.58% | 0.35 | 0.60 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| LYFT@2019-03-29 | LYFT | 0.188% | 15.8% | 442 |
| AAPL@2004-01-02 | AAPL | 0.151% | 12.6% | 2517 |
| ZM@2019-04-18 | ZM | 0.145% | 12.2% | 442 |
| GM@2010-11-18 | GM | 0.101% | 8.5% | 2517 |
| NVAX@2004-01-02 | NVAX | 0.099% | 8.3% | 985 |
| WFR@2004-01-02 | SUNE | 0.097% | 8.2% | 671 |
| TSLA@2010-06-29 | TSLA | 0.096% | 8.1% | 2517 |
| BAC@2004-01-02 | BAC | 0.091% | 7.6% | 2517 |
| FCAU@2014-10-13 | STLA | -0.089% | -7.5% | 1574 |
| GEB@2004-01-02 | INO | 0.080% | 6.7% | 1305 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-04-06 | LYFT@2019-03-29 | LYFT | 0.05911 | 17.0% | 1.0021% | 8.4% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | -0.00728 | 74.6% | -0.5433% | -4.6% |  |
| 2016-05-31 | CLF@2004-01-02 | CLF | 0.01356 | 39.4% | 0.5343% | 4.5% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00354 | 134.8% | -0.4778% | -4.0% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00480 | 95.2% | -0.4573% | -3.8% |  |
| 2018-11-08 | ROKU@2017-09-28 | ROKU | -0.02044 | -22.3% | 0.4557% | 3.8% |  |
| 2020-04-07 | LYFT@2019-03-29 | LYFT | 0.06486 | 6.9% | 0.4462% | 3.7% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | 0.00470 | 92.6% | 0.4350% | 3.7% |  |
| 2017-12-22 | RXDX@2014-03-14 | RXDX | 0.00583 | 72.7% | 0.4236% | 3.6% |  |
| 2020-04-08 | LYFT@2019-03-29 | LYFT | 0.05307 | 7.8% | 0.4130% | 3.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.35

- Top 1% of name-days: 28% of the gross P&L (52% of the absolute contributions); top 10 names: -64%.
- Returns clipped at ±30%: gross Sharpe 0.40 (return a year 1.60% against 1.52%).
- Against the market: long side -0.05% a year (Sharpe -0.01), short side 1.58% (Sharpe 0.44; positive = its names lagged the market); long share -3%. Raw: long 7.81%, short -6.29%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 12% | 0.18% | 0.10 | 0.19 |
| mid | 87% | 1.32% | 0.61 | 0.22 |
| high | 2% | 0.03% | 0.01 | 0.60 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.558% | -36.7% | 2285 |
| TSLA@2010-06-29 | TSLA | -0.401% | -26.4% | 2517 |
| WFR@2004-01-02 | SUNE | 0.322% | 21.1% | 671 |
| PCG@2004-01-02 | PCG | -0.311% | -20.4% | 2517 |
| AMD@2004-01-02 | AMD | -0.275% | -18.1% | 1532 |
| UAUA@2006-02-02 | UAL | 0.248% | 16.3% | 2517 |
| NVAX@2004-01-02 | NVAX | -0.229% | -15.0% | 985 |
| AAPL@2004-01-02 | AAPL | 0.222% | 14.6% | 2517 |
| TCB@2004-01-02 |  | 0.215% | 14.1% | 2390 |
| NCLH@2013-01-18 | NCLH | -0.203% | -13.3% | 2014 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.02010 | 134.8% | -2.7106% | -17.8% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.02480 | 92.7% | -2.2992% | -15.1% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | 0.02401 | 92.6% | 2.2233% | 14.6% |  |
| 2015-11-24 | WFR@2004-01-02 | SUNE | 0.04786 | 37.3% | 1.7869% | 11.7% |  |
| 2015-11-02 | HPQ@2004-01-02 | HPQ | 0.03320 | -48.7% | -1.6167% | -10.6% |  |
| 2016-05-31 | CLF@2004-01-02 | CLF | 0.04074 | 39.4% | 1.6056% | 10.6% |  |
| 2020-03-12 | RCL@2004-01-02 | RCL | -0.04680 | -31.8% | 1.4874% | 9.8% |  |
| 2018-05-01 | PNR@2004-01-02 | PNR | -0.03966 | -33.4% | 1.3241% | 8.7% |  |
| 2020-03-12 | NCLH@2013-01-18 | NCLH | 0.03663 | -35.8% | -1.3110% | -8.6% |  |
| 2017-09-01 | HPEw@2015-10-19 | HPE | 0.06233 | -20.8% | -1.2943% | -8.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.19 | 0.25 | 0.15 |

## Trials

Trials in this window, every evaluation counted: **86,823**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
