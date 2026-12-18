# r2_ma15_overnight_macro_gap__fin_k3

Overnight macro gap: the move a stock's within-industry joint exposures to market-purged DUR, CRD, OIL, GLD and USD imply from today's overnight ETF moves, the part not in its own open: the DUR, CRD and USD terms summed over the last 3 sessions' overnight moves, orthogonal to the own residual move over the same span.

Family MA, catalogue idea MA15; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.46** |
| Sharpe, gross, unsmoothed | 0.15 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.35 / 0.19 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.45 / 0.15 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 63% / 12% / 22% |
| rank IC (1 session ahead), mean | 0.0005 |
| IC information ratio, annualised | 0.16 |
| IC t-stat (Newey-West, 10 lags) | 0.53 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0005 / 0.53 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.49 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.46 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.32 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.32 |
| Sharpe, net, traded one session later | -0.25 |
| Sharpe, net of the cost model ($100M) | -1.17 |
| annual return, net of 5 bps | -0.56% |
| daily turnover | 8.8% |
| cost-model cost a year | 2.62% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.00% / -0.19% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 84% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.82.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.46 | 0.45 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.15 | 0.11 |
| residual Sharpe after momentum and reversal | 0.35 | 0.60 |
| Sharpe, gross, returns clipped at ±30% | 0.45 | 0.47 |
| rank IC x 100 | 0.05 | 0.01 |
| IC t-stat | 0.53 | 0.08 |
| P&L t-stat, gross, unsmoothed | 0.49 | 0.36 |
| Sharpe, gross, best-net half-life | 0.46 | 0.45 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.32 | -0.11 |
| best-net half-life | 60 | 60 |
| style R² | 0.22 | 0.35 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.46 | **0.35** | 0.16 | -0.01 | 0.17 |
| unsmoothed (h0) | 0.15 | 0.19 | 0.03 | -0.03 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.17 | -0.20 | 0.07 | 0.04 | 0.03 | 0.02 | 0.31 | -0.01 | 0.22 | 0.06 | -0.24 | -0.28 | -0.24 | -0.24 | 0.23 | 0.22 | -0.37 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -4.87 | 0.15 | -8.76% | 8.78% | 69.7% |
| 2 | -3.44 | 0.14 | -5.97% | 5.96% | 47.3% |
| 5 | -2.37 | 0.22 | -4.05% | 4.18% | 33.2% |
| 10 | -1.60 | 0.20 | -2.76% | 2.86% | 22.7% |
| 20 | -0.91 | 0.34 | -1.58% | 1.91% | 15.1% |
| 40 | -0.48 | 0.42 | -0.85% | 1.32% | 10.5% |
| 60 | -0.32 | 0.46 | -0.56% | 1.11% | 8.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.05 | 0.04 | 0.05 | -0.04 | -0.01 | -0.00 | 0.05 | -0.04 | -0.03 | 0.04 | -0.02 | -0.02 | -0.01 | 0.05 | 0.09 | 0.03 | -0.02 | -0.06 | -0.06 | -0.20 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.04 | -0.03 | -1.05 | -0.33 | -7.67 | -0.03 | -1.05 |
| 2013 | 0.10 | 0.81 | -0.68 | 0.91 | -7.94 | 0.81 | -0.68 |
| 2014 | 0.34 | 1.25 | 0.17 | 1.58 | -7.35 | 1.25 | 0.17 |
| 2015 | 0.13 | 1.71 | 0.96 | 0.51 | -5.78 | 1.71 | 0.96 |
| 2016 | -0.28 | -1.01 | -1.89 | -0.56 | -6.59 | -1.01 | -1.89 |
| 2017 | -0.09 | -1.87 | -3.44 | 0.18 | -7.60 | -1.87 | -3.44 |
| 2018 | -0.03 | 0.48 | -0.54 | -0.78 | -7.70 | 0.48 | -0.54 |
| 2019 | 0.17 | 0.62 | 0.14 | 0.67 | -3.55 | 0.62 | 0.14 |
| 2020 | 0.13 | 1.52 | 1.22 | 0.00 | -2.78 | 1.52 | 1.22 |
| 2021 | 0.07 | 0.35 | -0.67 | 0.02 | -3.63 | 0.35 | -0.67 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.46

- Top 1% of name-days: 63% of the gross P&L (12% of the absolute contributions); top 10 names: 22%.
- Returns clipped at ±30%: gross Sharpe 0.45 (return a year 0.79% against 0.80%).
- Against the market: long side 1.00% a year (Sharpe 0.95), short side -0.19% (Sharpe -0.15; positive = its names lagged the market); long share 124%. Raw: long 8.86%, short -8.06%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -56% | -0.45% | -0.51 | 0.31 |
| mid | 94% | 0.75% | 0.82 | 0.33 |
| high | 62% | 0.50% | 0.49 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| WLL@2004-01-02 | WLL | -0.047% | -5.9% | 2077 |
| CLNE@2007-05-25 | CLNE | 0.037% | 4.6% | 1136 |
| GME@2004-01-02 | GME | 0.034% | 4.2% | 2285 |
| NVTA@2015-02-12 | NVTA | 0.033% | 4.2% | 501 |
| XENT@2014-07-24 | XENT | 0.033% | 4.1% | 1299 |
| ENDP@2004-01-02 | ENDP | -0.031% | -3.8% | 1948 |
| PHM@2004-01-02 | PHM | 0.030% | 3.7% | 2517 |
| AR@2013-10-10 | AR | 0.029% | 3.7% | 1150 |
| RCL@2004-01-02 | RCL | 0.029% | 3.6% | 1891 |
| HRIw@2016-06-20 | HRI | 0.029% | 3.6% | 816 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-02-08 | CLNE@2007-05-25 | CLNE | 0.01239 | 37.8% | 0.4680% | 5.8% |  |
| 2017-08-03 | CZN@2004-01-02 | FTR | -0.01548 | -14.7% | 0.2279% | 2.8% |  |
| 2021-02-03 | CLNE@2007-05-25 | CLNE | 0.00973 | 22.5% | 0.2193% | 2.7% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00198 | 96.0% | -0.1903% | -2.4% |  |
| 2021-07-20 | ARDX@2014-06-19 | ARDX | 0.00237 | -73.9% | -0.1751% | -2.2% |  |
| 2021-06-14 | ALEC@2019-02-07 | ALEC | -0.01991 | 8.0% | -0.1594% | -2.0% |  |
| 2017-08-30 | OTIC@2014-08-13 | OTIC | 0.00191 | -82.8% | -0.1582% | -2.0% | yes |
| 2018-02-06 | LTRPA@2014-08-28 | LTRPA | -0.00757 | 20.0% | -0.1515% | -1.9% |  |
| 2017-12-18 | BETR@2015-08-05 | BETR | 0.00210 | 71.6% | 0.1502% | 1.9% |  |
| 2021-03-01 | ATNX@2017-06-14 | ATNX | -0.00260 | -54.9% | 0.1428% | 1.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.15

- Top 1% of name-days: 39% of the gross P&L (11% of the absolute contributions); top 10 names: -43%.
- Returns clipped at ±30%: gross Sharpe 0.15 (return a year 0.27% against 0.27%).
- Against the market: long side 0.76% a year (Sharpe 0.61), short side -0.49% (Sharpe -0.39; positive = its names lagged the market); long share 278%. Raw: long 8.64%, short -8.37%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -202% | -0.54% | -0.69 | 0.30 |
| mid | 170% | 0.46% | 0.54 | 0.33 |
| high | 132% | 0.36% | 0.36 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| OIS@2004-01-02 | OIS | -0.032% | -11.8% | 2075 |
| GME@2004-01-02 | GME | -0.031% | -11.5% | 2285 |
| FLR@2004-01-02 | FLR | 0.029% | 10.9% | 2517 |
| WLL@2004-01-02 | WLL | -0.029% | -10.9% | 2077 |
| OKE@2004-01-02 | OKE | -0.028% | -10.2% | 2517 |
| GT@2004-01-02 | GT | 0.027% | 10.0% | 2517 |
| OMER@2009-10-08 | OMER | -0.027% | -9.9% | 1425 |
| MOV@2004-01-02 | MOV | -0.027% | -9.9% | 2517 |
| FEYE@2013-09-20 | MNDT | 0.026% | 9.6% | 1509 |
| ZBRA@2004-01-02 | ZBRA | -0.025% | -9.1% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-26 | GME@2004-01-02 | GME | -0.00120 | 92.7% | -0.1108% | -4.1% |  |
| 2020-03-09 | SM@2004-01-02 | SM | 0.00163 | -61.3% | -0.0997% | -3.7% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00074 | 130.0% | 0.0961% | 3.6% |  |
| 2020-03-19 | PCR@2004-01-02 | TPC | 0.00146 | 65.2% | 0.0952% | 3.5% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.00097 | 98.0% | -0.0952% | -3.5% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00053 | 171.6% | 0.0914% | 3.4% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00062 | 146.0% | 0.0905% | 3.4% |  |
| 2020-03-09 | MTDR@2012-02-02 | MTDR | 0.00139 | -64.1% | -0.0893% | -3.3% |  |
| 2019-09-16 | ALDR@2014-05-08 | ALDR | 0.00102 | 83.9% | 0.0859% | 3.2% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00101 | -84.5% | 0.0855% | 3.2% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.25 | 0.22 | 0.18 |

## Trials

Trials in this window, every evaluation counted: **25,622**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
