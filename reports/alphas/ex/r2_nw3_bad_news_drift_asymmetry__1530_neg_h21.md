# r2_nw3_bad_news_drift_asymmetry__1530_neg_h21

[1530] negative leg held 21 sessions, against every other name at 0.

Family NW, catalogue idea NW3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.67** |
| Sharpe, gross, unsmoothed | 0.67 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.91 / 0.91 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.68 / 0.68 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -102% / 26% / -8% |
| rank IC (1 session ahead), mean | 0.0001 |
| IC information ratio, annualised | 0.01 |
| IC t-stat (Newey-West, 10 lags) | 0.04 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 93% |
| event IC (scored names only), mean / t-stat | 0.0012 / 0.69 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.26 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.33 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.08 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.19 |
| Sharpe, net, traded one session later | -0.13 |
| Sharpe, net of the cost model ($100M) | -0.45 |
| annual return, net of 5 bps | -0.12% |
| daily turnover | 3.2% |
| cost-model cost a year | 0.97% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.23% / 0.28% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.32.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.67 | 0.68 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.67 | 0.68 |
| residual Sharpe after momentum and reversal | 0.91 | 0.96 |
| Sharpe, gross, returns clipped at ±30% | 0.68 | 0.67 |
| rank IC x 100 | 0.01 | -0.22 |
| IC t-stat | 0.04 | -1.73 |
| P&L t-stat, gross, unsmoothed | 2.26 | 2.37 |
| Sharpe, gross, best-net half-life | 0.33 | 0.68 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.08 | -0.04 |
| best-net half-life | 60 | 0 |
| style R² | 0.28 | 0.24 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.67 | **0.91** | 0.04 | -0.16 | 0.09 |
| unsmoothed (h0) | 0.67 | 0.91 | 0.04 | -0.16 | 0.09 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.08 | -0.01 | 0.22 | -0.26 | -0.11 | 0.41 | 0.04 | 0.15 | 0.11 | -0.13 | -0.10 | -0.00 | -0.07 | 0.07 | 0.28 | -0.16 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.19 | 0.67 | -0.40% | 1.56% | 12.4% |
| 2 | -0.22 | 0.47 | -0.43% | 1.08% | 8.6% |
| 5 | -0.26 | 0.38 | -0.47% | 0.91% | 7.2% |
| 10 | -0.25 | 0.33 | -0.43% | 0.75% | 6.0% |
| 20 | -0.18 | 0.33 | -0.29% | 0.58% | 4.6% |
| 40 | -0.09 | 0.35 | -0.14% | 0.45% | 3.6% |
| 60 | -0.08 | 0.33 | -0.12% | 0.40% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.01 | 0.01 | 0.02 | 0.00 | 0.03 | 0.04 | 0.03 | 0.05 | 0.06 | 0.12 | 0.16 | 0.18 | 0.18 | 0.22 | 0.22 | 0.24 | 0.27 | 0.29 | 0.28 | 0.25 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.05 | -0.19 | -1.21 | -0.19 | -1.21 | -0.96 | -1.44 |
| 2013 | -0.25 | 0.54 | -0.57 | 0.54 | -0.57 | -2.19 | -2.76 |
| 2014 | 0.43 | -0.22 | -1.42 | -0.22 | -1.42 | 0.25 | -0.27 |
| 2015 | 0.43 | 0.97 | 0.01 | 0.97 | 0.01 | 0.74 | 0.29 |
| 2016 | -1.28 | -0.61 | -1.48 | -0.61 | -1.48 | -0.80 | -1.21 |
| 2017 | 0.18 | 1.90 | 0.83 | 1.90 | 0.83 | 2.96 | 2.51 |
| 2018 | 0.51 | 1.23 | 0.19 | 1.23 | 0.19 | 1.14 | 0.72 |
| 2019 | 0.52 | 0.16 | -0.75 | 0.16 | -0.75 | 0.67 | 0.24 |
| 2020 | 0.29 | 1.59 | 1.04 | 1.59 | 1.04 | 0.40 | 0.07 |
| 2021 | -0.72 | 0.87 | 0.13 | 0.87 | 0.13 | 0.50 | 0.18 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.67

- Top 1% of name-days: -102% of the gross P&L (26% of the absolute contributions); top 10 names: -8%.
- Returns clipped at ±30%: gross Sharpe 0.68 (return a year 1.34% against 1.41%).
- Against the market: long side -0.44% a year (Sharpe -0.33), short side 1.83% (Sharpe 0.75; positive = its names lagged the market); long share -32%. Raw: long 7.43%, short -6.02%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 19% | 0.27% | 0.24 | 0.22 |
| mid | 49% | 0.69% | 0.55 | 0.30 |
| high | 32% | 0.45% | 0.34 | 0.48 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MNK@2013-07-01 | MNK | 0.094% | 6.7% | 1302 |
| AVII@2004-01-02 | SRPT | -0.079% | -5.6% | 2328 |
| ALNY@2004-05-28 | ALNY | -0.068% | -4.9% | 2517 |
| NKTR@2004-01-02 | NKTR | 0.068% | 4.9% | 2517 |
| BCEI@2011-12-15 |  | -0.065% | -4.6% | 1590 |
| TSLA@2010-06-29 | TSLA | -0.064% | -4.6% | 2517 |
| CRBP@2015-04-16 | CRBP | -0.058% | -4.1% | 859 |
| CSIQ@2006-11-09 | CSIQ | -0.057% | -4.1% | 2142 |
| BXC@2004-12-14 | BXC | 0.057% | 4.0% | 314 |
| ARWR@2004-09-03 | ARWR | 0.056% | 4.0% | 1429 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | GES@2004-01-02 | GES | -0.00404 | 124.5% | -0.5026% | -3.6% |  |
| 2016-09-19 | AVII@2004-01-02 | SRPT | -0.00567 | 73.9% | -0.4189% | -3.0% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | -0.00470 | 88.3% | -0.4149% | -3.0% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | -0.00472 | 87.0% | -0.4102% | -2.9% |  |
| 2019-09-16 | ALDR@2014-05-08 | ALDR | -0.00477 | 83.9% | -0.3998% | -2.8% |  |
| 2012-02-23 | VVUS@2004-01-02 | VVUS | -0.00502 | 77.5% | -0.3893% | -2.8% |  |
| 2021-05-07 | CCXI@2012-02-08 | CCXI | -0.00577 | -61.9% | 0.3573% | 2.5% |  |
| 2012-08-02 | NITE@2004-01-02 | KCG | -0.00564 | -62.8% | 0.3542% | 2.5% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.00347 | 99.8% | -0.3466% | -2.5% |  |
| 2012-08-03 | NITE@2004-01-02 | KCG | -0.00536 | 57.0% | -0.3054% | -2.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.23 | -0.08 | -0.12 |

## Trials

Trials in this window, every evaluation counted: **33,700**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
