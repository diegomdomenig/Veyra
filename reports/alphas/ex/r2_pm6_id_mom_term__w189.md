# r2_pm6_id_mom_term__w189

T-stat of the industry-relative intraday return over 9-1 months.

Family PM, catalogue idea PM6; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.58** |
| Sharpe, gross, unsmoothed | 0.44 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.62 / 0.30 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.58 / 0.42 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -40% / 13% / 3% |
| rank IC (1 session ahead), mean | 0.0064 |
| IC information ratio, annualised | 1.31 |
| IC t-stat (Newey-West, 10 lags) | 4.23 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0064 / 4.23 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.42 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.58 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.42 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.42 |
| Sharpe, net, traded one session later | 0.42 |
| Sharpe, net of the cost model ($100M) | 0.27 |
| annual return, net of 5 bps | 1.47% |
| daily turnover | 2.4% |
| cost-model cost a year | 0.82% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.94% / 1.07% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.58 | 0.21 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.44 | 0.08 |
| residual Sharpe after momentum and reversal | 0.62 | 0.39 |
| Sharpe, gross, returns clipped at ±30% | 0.58 | 0.24 |
| rank IC x 100 | 0.64 | 0.75 |
| IC t-stat | 4.23 | 3.50 |
| P&L t-stat, gross, unsmoothed | 1.42 | 0.25 |
| Sharpe, gross, best-net half-life | 0.58 | 0.21 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.42 | 0.10 |
| best-net half-life | 60 | 60 |
| style R² | 0.84 | 0.82 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.58 | **0.62** | 0.72 | -0.01 | 0.86 |
| unsmoothed (h0) | 0.44 | 0.30 | 0.70 | -0.03 | 0.83 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.13 | 0.09 | 0.02 | -0.04 | -0.10 | 0.88 | 0.00 | 0.37 | 0.18 | -0.34 | -0.36 | -0.23 | -0.27 | 0.23 | 0.84 | 0.46 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.03 | 0.44 | -0.12% | 1.41% | 11.2% |
| 2 | 0.22 | 0.48 | 0.76% | 0.66% | 5.3% |
| 5 | 0.29 | 0.50 | 1.02% | 0.48% | 3.8% |
| 10 | 0.33 | 0.52 | 1.14% | 0.40% | 3.2% |
| 20 | 0.35 | 0.52 | 1.23% | 0.35% | 2.7% |
| 40 | 0.38 | 0.54 | 1.33% | 0.31% | 2.5% |
| 60 | 0.42 | 0.58 | 1.47% | 0.30% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.64 | 0.64 | 0.66 | 0.67 | 0.68 | 0.67 | 0.68 | 0.69 | 0.68 | 0.68 | 0.69 | 0.69 | 0.68 | 0.68 | 0.68 | 0.69 | 0.69 | 0.69 | 0.69 | 0.68 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.38 | 1.22 | 1.01 | 0.37 | -0.25 | 1.22 | 1.01 |
| 2013 | 0.57 | 1.32 | 1.06 | 0.97 | 0.20 | 1.32 | 1.06 |
| 2014 | 0.43 | 0.57 | 0.29 | 0.80 | -0.06 | 0.57 | 0.29 |
| 2015 | 1.36 | 1.56 | 1.42 | 1.31 | 0.88 | 1.56 | 1.42 |
| 2016 | 0.03 | -0.58 | -0.76 | -0.38 | -0.96 | -0.58 | -0.76 |
| 2017 | 0.29 | 1.22 | 1.02 | 0.70 | 0.11 | 1.22 | 1.02 |
| 2018 | 1.54 | 1.59 | 1.42 | 1.70 | 1.20 | 1.59 | 1.42 |
| 2019 | 0.50 | -0.36 | -0.50 | 0.11 | -0.36 | -0.36 | -0.50 |
| 2020 | 0.65 | 0.12 | -0.00 | -0.29 | -0.57 | 0.12 | -0.00 |
| 2021 | 0.67 | 0.37 | 0.23 | 0.38 | -0.13 | 0.37 | 0.23 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.58

- Top 1% of name-days: -40% of the gross P&L (13% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe 0.58 (return a year 2.02% against 2.02%).
- Against the market: long side 0.94% a year (Sharpe 0.48), short side 1.07% (Sharpe 0.62; positive = its names lagged the market); long share 47%. Raw: long 8.81%, short -6.79%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 36% | 0.74% | 0.61 | 0.34 |
| mid | 56% | 1.13% | 0.74 | 0.34 |
| high | 8% | 0.16% | 0.10 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MRNA@2018-12-07 | MRNA | -0.046% | -2.3% | 525 |
| ENPH@2012-03-30 | ENPH | 0.042% | 2.1% | 989 |
| AMC@2013-12-18 | AMC | -0.041% | -2.0% | 1491 |
| CVNA@2017-04-28 | CVNA | 0.037% | 1.8% | 903 |
| MOXC@2016-11-15 | MOXC | -0.036% | -1.8% | 85 |
| TGH@2007-10-10 | TGH | 0.034% | 1.7% | 2517 |
| PCYC@2004-01-02 |  | 0.034% | 1.7% | 857 |
| CDLX@2018-02-09 | CDLX | 0.032% | 1.6% | 588 |
| MAXR@2017-10-10 | MAXR | 0.032% | 1.6% | 756 |
| FSLR@2006-11-17 | FSLR | -0.031% | -1.5% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00180 | 145.0% | 0.2614% | 1.3% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00138 | 171.6% | -0.2366% | -1.2% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00090 | 230.9% | -0.2070% | -1.0% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00203 | 95.2% | -0.1933% | -1.0% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00118 | 146.0% | -0.1719% | -0.9% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00104 | 140.1% | 0.1452% | 0.7% |  |
| 2020-08-19 | MNTA@2004-06-22 | MNTA | 0.00201 | 69.2% | 0.1390% | 0.7% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00049 | 281.1% | 0.1389% | 0.7% |  |
| 2020-09-03 | AKBA@2014-03-20 | AKBA | 0.00182 | -73.5% | -0.1339% | -0.7% |  |
| 2021-01-26 | VIR@2019-10-11 | VIR | -0.00178 | 74.3% | -0.1321% | -0.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.44

- Top 1% of name-days: -67% of the gross P&L (13% of the absolute contributions); top 10 names: 12%.
- Returns clipped at ±30%: gross Sharpe 0.42 (return a year 1.47% against 1.54%).
- Against the market: long side 0.78% a year (Sharpe 0.43), short side 0.74% (Sharpe 0.42; positive = its names lagged the market); long share 51%. Raw: long 8.64%, short -7.11%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 32% | 0.49% | 0.43 | 0.33 |
| mid | 64% | 0.98% | 0.69 | 0.34 |
| high | 4% | 0.06% | 0.04 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ENPH@2012-03-30 | ENPH | 0.039% | 2.6% | 989 |
| PCYC@2004-01-02 |  | 0.034% | 2.2% | 857 |
| CVNA@2017-04-28 | CVNA | 0.034% | 2.2% | 903 |
| MAXR@2017-10-10 | MAXR | 0.032% | 2.1% | 756 |
| RUBI@2014-04-02 | MGNI | -0.030% | -2.0% | 944 |
| APA@2004-01-02 | APA | -0.029% | -1.9% | 2496 |
| TREE@2008-08-21 | TREE | 0.029% | 1.9% | 1742 |
| SCST@2004-01-02 | SAIA | 0.028% | 1.8% | 2517 |
| UNFI@2004-01-02 | UNFI | 0.028% | 1.8% | 2517 |
| SEDG@2015-03-26 | SEDG | 0.027% | 1.8% | 1449 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00165 | 171.6% | -0.2829% | -1.8% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00108 | 146.0% | -0.1577% | -1.0% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00102 | 145.0% | 0.1475% | 1.0% |  |
| 2021-11-02 | CD@2004-01-02 | CAR | 0.00134 | 108.3% | 0.1448% | 0.9% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00105 | 124.5% | 0.1309% | 0.9% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00124 | 97.6% | -0.1215% | -0.8% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00043 | 281.1% | 0.1204% | 0.8% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | -0.00143 | 83.0% | -0.1189% | -0.8% |  |
| 2020-08-19 | MNTA@2004-06-22 | MNTA | 0.00169 | 69.2% | 0.1171% | 0.8% |  |
| 2020-09-03 | AKBA@2014-03-20 | AKBA | 0.00158 | -73.5% | -0.1159% | -0.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.59 | 0.68 | 0.75 |

## Trials

Trials in this window, every evaluation counted: **5,308**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
