# r2_pm6_id_mom_term__clip

T-stat of the industry-relative intraday return winsorised daily at 3 sd, 12-1.

Family PM, catalogue idea PM6; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.55** |
| Sharpe, gross, unsmoothed | 0.42 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.49 / 0.23 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.57 / 0.43 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -66% / 13% / 3% |
| rank IC (1 session ahead), mean | 0.0075 |
| IC information ratio, annualised | 1.48 |
| IC t-stat (Newey-West, 10 lags) | 4.86 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0075 / 4.86 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.36 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.55 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.39 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.39 |
| Sharpe, net, traded one session later | 0.40 |
| Sharpe, net of the cost model ($100M) | 0.24 |
| annual return, net of 5 bps | 1.32% |
| daily turnover | 2.3% |
| cost-model cost a year | 0.78% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.89% / 0.96% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.86.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.55 | 0.20 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.42 | 0.05 |
| residual Sharpe after momentum and reversal | 0.49 | 0.34 |
| Sharpe, gross, returns clipped at ±30% | 0.57 | 0.24 |
| rank IC x 100 | 0.75 | 0.89 |
| IC t-stat | 4.86 | 4.09 |
| P&L t-stat, gross, unsmoothed | 1.36 | 0.16 |
| Sharpe, gross, best-net half-life | 0.55 | 0.20 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.39 | 0.08 |
| best-net half-life | 60 | 60 |
| style R² | 0.81 | 0.80 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.55 | **0.49** | 0.67 | -0.01 | 0.80 |
| unsmoothed (h0) | 0.42 | 0.23 | 0.74 | -0.02 | 0.88 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.14 | 0.06 | 0.04 | -0.04 | -0.11 | 0.85 | 0.01 | 0.42 | 0.15 | -0.35 | -0.37 | -0.20 | -0.27 | 0.25 | 0.81 | 0.30 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.00 | 0.42 | 0.02% | 1.23% | 9.8% |
| 2 | 0.19 | 0.42 | 0.68% | 0.59% | 4.7% |
| 5 | 0.25 | 0.44 | 0.89% | 0.43% | 3.4% |
| 10 | 0.28 | 0.45 | 0.99% | 0.36% | 2.9% |
| 20 | 0.30 | 0.47 | 1.06% | 0.32% | 2.5% |
| 40 | 0.35 | 0.50 | 1.18% | 0.30% | 2.3% |
| 60 | 0.39 | 0.55 | 1.32% | 0.29% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.75 | 0.74 | 0.75 | 0.75 | 0.75 | 0.76 | 0.76 | 0.77 | 0.76 | 0.76 | 0.76 | 0.75 | 0.75 | 0.75 | 0.75 | 0.76 | 0.77 | 0.77 | 0.77 | 0.76 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.66 | 1.26 | 1.04 | 0.77 | 0.24 | 1.26 | 1.04 |
| 2013 | 0.61 | 1.57 | 1.32 | 1.11 | 0.43 | 1.57 | 1.32 |
| 2014 | 0.54 | 0.56 | 0.27 | 0.79 | 0.06 | 0.56 | 0.27 |
| 2015 | 1.74 | 1.58 | 1.44 | 1.61 | 1.24 | 1.58 | 1.44 |
| 2016 | 0.13 | -0.55 | -0.72 | -0.35 | -0.89 | -0.55 | -0.72 |
| 2017 | 0.74 | 1.28 | 1.07 | 1.21 | 0.68 | 1.28 | 1.07 |
| 2018 | 1.54 | 1.39 | 1.22 | 1.59 | 1.15 | 1.39 | 1.22 |
| 2019 | 0.31 | -0.59 | -0.73 | -0.43 | -0.83 | -0.59 | -0.73 |
| 2020 | 0.60 | 0.17 | 0.05 | -0.54 | -0.79 | 0.17 | 0.05 |
| 2021 | 0.67 | 0.33 | 0.19 | 0.07 | -0.34 | 0.33 | 0.19 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.55

- Top 1% of name-days: -66% of the gross P&L (13% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe 0.57 (return a year 1.91% against 1.86%).
- Against the market: long side 0.89% a year (Sharpe 0.49), short side 0.96% (Sharpe 0.56; positive = its names lagged the market); long share 48%. Raw: long 8.76%, short -6.90%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 45% | 0.83% | 0.70 | 0.34 |
| mid | 44% | 0.81% | 0.54 | 0.33 |
| high | 12% | 0.22% | 0.14 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | -0.044% | -2.4% | 985 |
| AMC@2013-12-18 | AMC | -0.043% | -2.3% | 1487 |
| ENPH@2012-03-30 | ENPH | 0.042% | 2.3% | 989 |
| TGH@2007-10-10 | TGH | 0.039% | 2.1% | 2517 |
| EHTH@2006-10-13 | EHTH | 0.034% | 1.8% | 1824 |
| CELH@2017-05-24 | CELH | 0.033% | 1.8% | 293 |
| MOXC@2016-11-15 | MOXC | -0.033% | -1.8% | 85 |
| MRNA@2018-12-07 | MRNA | -0.032% | -1.7% | 446 |
| MPWR@2004-11-19 | MPWR | 0.031% | 1.7% | 2517 |
| ZONA@2004-01-02 | RPRX | 0.031% | 1.7% | 674 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00113 | 230.9% | -0.2612% | -1.4% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00167 | 145.0% | 0.2415% | 1.3% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00220 | 95.2% | -0.2091% | -1.1% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00130 | 146.0% | -0.1891% | -1.0% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00099 | 171.6% | -0.1707% | -0.9% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00112 | 140.1% | 0.1564% | 0.8% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00078 | 170.8% | -0.1332% | -0.7% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00130 | 97.6% | -0.1271% | -0.7% |  |
| 2020-08-19 | MNTA@2004-06-22 | MNTA | 0.00182 | 69.2% | 0.1256% | 0.7% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | 0.00162 | 76.3% | 0.1235% | 0.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.42

- Top 1% of name-days: -95% of the gross P&L (13% of the absolute contributions); top 10 names: 8%.
- Returns clipped at ±30%: gross Sharpe 0.43 (return a year 1.52% against 1.50%).
- Against the market: long side 0.76% a year (Sharpe 0.42), short side 0.73% (Sharpe 0.39; positive = its names lagged the market); long share 51%. Raw: long 8.62%, short -7.13%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 39% | 0.59% | 0.48 | 0.34 |
| mid | 55% | 0.83% | 0.56 | 0.33 |
| high | 5% | 0.08% | 0.05 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ENPH@2012-03-30 | ENPH | 0.040% | 2.6% | 989 |
| TGH@2007-10-10 | TGH | 0.032% | 2.1% | 2517 |
| AVII@2004-01-02 | SRPT | -0.030% | -2.0% | 2328 |
| PCYC@2004-01-02 |  | 0.029% | 1.9% | 857 |
| VRX@2004-01-02 | BHC | -0.029% | -1.9% | 2517 |
| CAND@2004-01-02 | ICON | 0.028% | 1.9% | 1469 |
| SAM@2004-01-02 | SAM | 0.028% | 1.9% | 2517 |
| NVAX@2004-01-02 | NVAX | -0.028% | -1.9% | 985 |
| CONN@2004-01-02 | CONN | 0.028% | 1.8% | 1970 |
| CDLX@2018-02-09 | CDLX | 0.027% | 1.8% | 588 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00136 | 171.6% | -0.2334% | -1.6% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00151 | 146.0% | -0.2200% | -1.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00101 | 145.0% | 0.1467% | 1.0% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00146 | 97.6% | -0.1429% | -1.0% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00078 | 168.1% | -0.1307% | -0.9% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | -0.00150 | 83.0% | -0.1242% | -0.8% |  |
| 2020-08-19 | MNTA@2004-06-22 | MNTA | 0.00168 | 69.2% | 0.1163% | 0.8% |  |
| 2015-12-10 | BLT@2004-01-02 | BLT | -0.00137 | 84.2% | -0.1150% | -0.8% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00120 | 95.2% | -0.1142% | -0.8% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00080 | 140.1% | 0.1126% | 0.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.68 | 0.80 | 0.87 |

## Trials

Trials in this window, every evaluation counted: **4,664**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
