# r2_ow1_skill_trade_follow__tb_h42_rank

13F trades of active filers (10-500 positions) weighted by point-in-time trade skill (SKT: buys minus sells, sector-relative return over the quarter after disclosure); skilled minus unskilled, live 42 sessions, rank transform.

Family OW, catalogue idea OW1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.74** |
| Sharpe, gross, unsmoothed | 0.62 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.78 / 0.66 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.81 / 0.69 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 33% / 12% / -10% |
| rank IC (1 session ahead), mean | 0.0012 |
| IC information ratio, annualised | 0.80 |
| IC t-stat (Newey-West, 10 lags) | 2.58 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 5% |
| event IC (scored names only), mean / t-stat | 0.0012 / 2.51 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.00 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.54 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.05 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.46 |
| Sharpe, net, traded one session later | -0.01 |
| Sharpe, net of the cost model ($100M) | -0.68 |
| annual return, net of 5 bps | -0.06% |
| daily turnover | 3.5% |
| cost-model cost a year | 1.18% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.30% / 0.31% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.74 | 0.53 |
| best-gross half-life | 5 | 10 |
| Sharpe, gross, unsmoothed | 0.62 | 0.31 |
| residual Sharpe after momentum and reversal | 0.78 | 0.53 |
| Sharpe, gross, returns clipped at ±30% | 0.81 | 0.59 |
| rank IC x 100 | 0.12 | 0.08 |
| IC t-stat | 2.58 | 1.57 |
| P&L t-stat, gross, unsmoothed | 2.00 | 1.02 |
| Sharpe, gross, best-net half-life | 0.54 | 0.33 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.05 | -0.23 |
| best-net half-life | 60 | 60 |
| style R² | 0.02 | 0.02 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.74 | **0.78** | -0.00 | -0.01 | 0.00 |
| unsmoothed (h0) | 0.62 | 0.66 | 0.00 | -0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | 0.01 | 0.01 | 0.00 | 0.02 | 0.00 | 0.05 | -0.04 | -0.00 | -0.00 | -0.03 | -0.02 | 0.04 | -0.08 | -0.03 | 0.02 | -0.12 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.40 | 0.62 | -1.41% | 1.77% | 14.1% |
| 2 | -0.84 | 0.64 | -0.84% | 1.22% | 9.7% |
| 5 | -0.46 | 0.74 | -0.46% | 0.95% | 7.5% |
| 10 | -0.25 | 0.74 | -0.25% | 0.76% | 6.0% |
| 20 | -0.16 | 0.63 | -0.17% | 0.60% | 4.7% |
| 40 | -0.10 | 0.55 | -0.12% | 0.49% | 3.9% |
| 60 | -0.05 | 0.54 | -0.06% | 0.44% | 3.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.12 | 0.11 | 0.12 | 0.13 | 0.13 | 0.14 | 0.15 | 0.16 | 0.17 | 0.18 | 0.18 | 0.14 | 0.15 | 0.15 | 0.12 | 0.11 | 0.11 | 0.13 | 0.14 | 0.15 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.11 | -0.53 | -1.80 | -0.55 | -2.82 | -0.13 | -0.72 |
| 2013 | 0.24 | 1.88 | 0.53 | 2.26 | -0.08 | 0.87 | 0.22 |
| 2014 | 0.42 | 2.67 | 1.42 | 2.26 | 0.05 | 1.10 | 0.42 |
| 2015 | 0.17 | 1.04 | -0.22 | 0.43 | -1.74 | 1.06 | 0.44 |
| 2016 | 0.11 | 0.66 | -0.55 | 0.42 | -1.47 | 1.37 | 0.74 |
| 2017 | 0.10 | -0.61 | -1.90 | -0.26 | -2.34 | -1.13 | -1.83 |
| 2018 | -0.03 | 0.56 | -0.79 | 0.51 | -1.80 | 0.69 | 0.08 |
| 2019 | 0.04 | 0.63 | -0.51 | 0.88 | -1.05 | 0.08 | -0.52 |
| 2020 | -0.03 | 0.69 | -0.32 | 0.05 | -1.59 | 1.02 | 0.54 |
| 2021 | 0.24 | 0.61 | -0.48 | 0.59 | -1.29 | 0.23 | -0.29 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.74

- Top 1% of name-days: 33% of the gross P&L (12% of the absolute contributions); top 10 names: -10%.
- Returns clipped at ±30%: gross Sharpe 0.81 (return a year 0.77% against 0.74%).
- Against the market: long side 0.47% a year (Sharpe 0.57), short side 0.26% (Sharpe 0.31; positive = its names lagged the market); long share 65%. Raw: long 8.34%, short -7.60%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 8% | 0.06% | 0.09 | 0.32 |
| mid | 61% | 0.45% | 0.66 | 0.35 |
| high | 30% | 0.22% | 0.40 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CRC@2014-12-01 | CRC | 0.038% | 5.1% | 943 |
| CSIQ@2006-11-09 | CSIQ | -0.038% | -5.1% | 2142 |
| BWS@2004-01-02 | CAL | -0.036% | -4.8% | 2517 |
| MGNX@2013-10-10 | MGNX | -0.036% | -4.8% | 1742 |
| INSM@2004-01-02 | INSM | 0.033% | 4.5% | 2055 |
| GPRE@2006-03-15 | GPRE | -0.033% | -4.5% | 1869 |
| VECO@2004-01-02 | VECO | 0.030% | 4.0% | 2517 |
| ZGNX@2010-11-23 | ZGNX | -0.029% | -3.9% | 1574 |
| PRTA@2012-12-21 | PRTA | -0.028% | -3.8% | 1911 |
| AMBA@2012-10-10 | AMBA | 0.028% | 3.7% | 2078 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00104 | 172.2% | -0.1799% | -2.4% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00068 | 230.9% | -0.1581% | -2.1% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00102 | 146.0% | -0.1490% | -2.0% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00086 | 171.6% | -0.1475% | -2.0% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00068 | 199.7% | -0.1350% | -1.8% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00069 | 193.5% | 0.1342% | 1.8% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.00135 | 85.8% | -0.1162% | -1.6% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | 0.00126 | 87.7% | 0.1103% | 1.5% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00097 | 112.4% | 0.1095% | 1.5% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | 0.00100 | 103.9% | 0.1042% | 1.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.62

- Top 1% of name-days: 40% of the gross P&L (12% of the absolute contributions); top 10 names: 10%.
- Returns clipped at ±30%: gross Sharpe 0.69 (return a year 0.65% against 0.61%).
- Against the market: long side 0.39% a year (Sharpe 0.47), short side 0.22% (Sharpe 0.26; positive = its names lagged the market); long share 64%. Raw: long 8.25%, short -7.63%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 38% | 0.23% | 0.34 | 0.32 |
| mid | 41% | 0.25% | 0.37 | 0.35 |
| high | 22% | 0.13% | 0.25 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| INSM@2004-01-02 | INSM | 0.038% | 6.2% | 2055 |
| CRC@2014-12-01 | CRC | 0.036% | 5.8% | 943 |
| CSIQ@2006-11-09 | CSIQ | -0.034% | -5.6% | 2142 |
| MGNX@2013-10-10 | MGNX | -0.034% | -5.5% | 1742 |
| RUBI@2014-04-02 | MGNI | 0.032% | 5.2% | 944 |
| BWS@2004-01-02 | CAL | -0.030% | -4.9% | 2517 |
| PAAS@2004-01-02 | PAAS | 0.029% | 4.8% | 2517 |
| GPRE@2006-03-15 | GPRE | -0.029% | -4.7% | 1869 |
| CD@2004-01-02 | CAR | 0.029% | 4.6% | 2517 |
| MAXR@2017-10-10 | MAXR | 0.027% | 4.4% | 756 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00101 | 172.2% | -0.1747% | -2.8% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00074 | 230.9% | -0.1702% | -2.8% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00077 | 199.7% | -0.1543% | -2.5% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00100 | 146.0% | -0.1465% | -2.4% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00069 | 193.5% | 0.1326% | 2.2% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00114 | 97.6% | -0.1113% | -1.8% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00088 | 119.6% | 0.1058% | 1.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00060 | 171.6% | -0.1038% | -1.7% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00091 | 112.4% | 0.1027% | 1.7% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.00119 | 85.8% | -0.1022% | -1.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.19 | 0.12 | 0.03 |

## Trials

Trials in this window, every evaluation counted: **18,496**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
