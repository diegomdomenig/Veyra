# r2_fl28_rare_item_reaction_drift__ctrl_intensity

FL28 control: minus the firm's count of sessions with a non-earnings 8-K over the prior 252 sessions (a frequent filer as a trait, not an event).

Family FL, catalogue idea FL28; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.75** |
| Sharpe, gross, unsmoothed | 0.74 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.73 / 0.73 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.67 / 0.66 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 38% / 12% / -5% |
| rank IC (1 session ahead), mean | 0.0020 |
| IC information ratio, annualised | 0.98 |
| IC t-stat (Newey-West, 10 lags) | 3.03 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 10% |
| event IC (scored names only), mean / t-stat | 0.0037 / 5.38 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.21 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.73 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.37 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.36 |
| Sharpe, net, traded one session later | 0.38 |
| Sharpe, net of the cost model ($100M) | 0.03 |
| annual return, net of 5 bps | 0.55% |
| daily turnover | 2.4% |
| cost-model cost a year | 0.80% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.36% / 0.73% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.75 | 0.45 |
| best-gross half-life | 2 | 0 |
| Sharpe, gross, unsmoothed | 0.74 | 0.45 |
| residual Sharpe after momentum and reversal | 0.73 | 0.51 |
| Sharpe, gross, returns clipped at ±30% | 0.67 | 0.33 |
| rank IC x 100 | 0.20 | 0.06 |
| IC t-stat | 3.03 | 0.83 |
| P&L t-stat, gross, unsmoothed | 2.21 | 1.39 |
| Sharpe, gross, best-net half-life | 0.73 | 0.44 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.37 | 0.11 |
| best-net half-life | 5 | 2 |
| style R² | 0.44 | 0.48 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.75 | **0.73** | 0.18 | -0.03 | 0.29 |
| unsmoothed (h0) | 0.74 | 0.73 | 0.18 | -0.04 | 0.29 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.07 | 0.30 | 0.06 | -0.09 | -0.03 | 0.52 | 0.07 | 0.32 | 0.03 | -0.25 | -0.34 | -0.27 | -0.43 | 0.22 | 0.44 | 0.75 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.28 | 0.74 | 0.42% | 0.43% | 3.4% |
| 2 | 0.36 | 0.75 | 0.54% | 0.34% | 2.7% |
| 5 | 0.37 | 0.73 | 0.55% | 0.30% | 2.4% |
| 10 | 0.35 | 0.70 | 0.53% | 0.28% | 2.2% |
| 20 | 0.31 | 0.65 | 0.47% | 0.27% | 2.1% |
| 40 | 0.25 | 0.58 | 0.39% | 0.26% | 2.1% |
| 60 | 0.23 | 0.55 | 0.36% | 0.26% | 2.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.20 | 0.20 | 0.21 | 0.21 | 0.20 | 0.20 | 0.20 | 0.21 | 0.20 | 0.20 | 0.20 | 0.19 | 0.19 | 0.19 | 0.19 | 0.20 | 0.19 | 0.19 | 0.19 | 0.20 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.06 | -0.36 | -0.85 | -0.38 | -0.95 | -0.40 | -0.87 |
| 2013 | -0.17 | -0.19 | -0.77 | -0.22 | -0.89 | -0.25 | -0.79 |
| 2014 | 0.03 | 0.45 | -0.00 | 0.42 | -0.10 | 0.46 | 0.03 |
| 2015 | 0.29 | 1.31 | 0.91 | 1.33 | 0.88 | 1.30 | 0.92 |
| 2016 | 0.12 | 0.05 | -0.38 | 0.10 | -0.40 | 0.02 | -0.39 |
| 2017 | 0.51 | 2.30 | 1.79 | 2.31 | 1.72 | 2.24 | 1.77 |
| 2018 | 0.52 | 1.60 | 1.14 | 1.66 | 1.13 | 1.55 | 1.12 |
| 2019 | 0.11 | 0.02 | -0.41 | 0.03 | -0.47 | 0.01 | -0.38 |
| 2020 | 0.54 | 1.69 | 1.40 | 1.54 | 1.20 | 1.74 | 1.46 |
| 2021 | 0.10 | 0.28 | -0.03 | 0.31 | -0.05 | 0.24 | -0.04 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.75

- Top 1% of name-days: 38% of the gross P&L (12% of the absolute contributions); top 10 names: -5%.
- Returns clipped at ±30%: gross Sharpe 0.67 (return a year 0.98% against 1.12%).
- Against the market: long side 0.36% a year (Sharpe 0.42), short side 0.75% (Sharpe 0.86; positive = its names lagged the market); long share 32%. Raw: long 8.23%, short -7.11%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 64% | 0.72% | 0.88 | 0.33 |
| mid | 47% | 0.53% | 0.61 | 0.34 |
| high | -12% | -0.13% | -0.15 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.045% | 4.0% | 2285 |
| PCYC@2004-01-02 |  | -0.039% | -3.5% | 857 |
| TDW@2004-01-02 | TDW | 0.033% | 3.0% | 1465 |
| CD@2004-01-02 | CAR | -0.032% | -2.9% | 2517 |
| CYTK@2004-04-29 | CYTK | -0.031% | -2.8% | 1155 |
| MED@2004-01-02 | MED | -0.031% | -2.8% | 2517 |
| TROX@2012-06-18 | TROX | 0.031% | 2.8% | 1658 |
| ICPT@2012-10-11 | ICPT | 0.031% | 2.8% | 2014 |
| BR.Tw@2007-03-22 | BR | -0.030% | -2.7% | 2517 |
| MU@2004-01-02 | MU | -0.030% | -2.7% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00109 | 281.1% | 0.3072% | 2.7% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00121 | 145.0% | 0.1758% | 1.6% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00083 | 199.7% | 0.1660% | 1.5% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00103 | 140.1% | 0.1448% | 1.3% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00110 | 110.5% | 0.1218% | 1.1% |  |
| 2016-06-27 | HTWR@2009-02-25 | HTWR | -0.00123 | 92.8% | -0.1138% | -1.0% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00059 | 172.2% | -0.1023% | -0.9% |  |
| 2020-07-21 | OMI@2004-01-02 | OMI | -0.00120 | 81.4% | -0.0974% | -0.9% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | 0.00095 | 95.9% | 0.0909% | 0.8% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00067 | 134.8% | 0.0905% | 0.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.74

- Top 1% of name-days: 33% of the gross P&L (12% of the absolute contributions); top 10 names: -5%.
- Returns clipped at ±30%: gross Sharpe 0.66 (return a year 0.96% against 1.10%).
- Against the market: long side 0.33% a year (Sharpe 0.39), short side 0.74% (Sharpe 0.87; positive = its names lagged the market); long share 31%. Raw: long 8.21%, short -7.11%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 65% | 0.72% | 0.87 | 0.33 |
| mid | 48% | 0.53% | 0.61 | 0.34 |
| high | -13% | -0.14% | -0.16 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.046% | 4.2% | 2285 |
| PCYC@2004-01-02 |  | -0.040% | -3.6% | 857 |
| TDW@2004-01-02 | TDW | 0.033% | 3.0% | 1465 |
| CD@2004-01-02 | CAR | -0.032% | -2.9% | 2517 |
| CYTK@2004-04-29 | CYTK | -0.031% | -2.8% | 1155 |
| TROX@2012-06-18 | TROX | 0.031% | 2.8% | 1658 |
| MED@2004-01-02 | MED | -0.030% | -2.8% | 2517 |
| BR.Tw@2007-03-22 | BR | -0.030% | -2.7% | 2517 |
| MU@2004-01-02 | MU | -0.030% | -2.7% | 2517 |
| ICPT@2012-10-11 | ICPT | 0.030% | 2.7% | 2014 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00109 | 281.1% | 0.3075% | 2.8% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00121 | 145.0% | 0.1755% | 1.6% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00086 | 199.7% | 0.1710% | 1.6% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00104 | 140.1% | 0.1458% | 1.3% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00112 | 110.5% | 0.1236% | 1.1% |  |
| 2016-06-27 | HTWR@2009-02-25 | HTWR | -0.00122 | 92.8% | -0.1131% | -1.0% |  |
| 2020-07-21 | OMI@2004-01-02 | OMI | -0.00119 | 81.4% | -0.0971% | -0.9% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00070 | 134.8% | 0.0948% | 0.9% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00053 | 172.2% | -0.0920% | -0.8% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | 0.00096 | 95.9% | 0.0917% | 0.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.25 | 0.28 | 0.13 |

## Trials

Trials in this window, every evaluation counted: **23,956**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
