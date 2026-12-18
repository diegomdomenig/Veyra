# r2_pm6_id_mom_term__w378

T-stat of the industry-relative intraday return over 18-1 months.

Family PM, catalogue idea PM6; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.58** |
| Sharpe, gross, unsmoothed | 0.52 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.52 / 0.43 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.60 / 0.53 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -59% / 13% / -2% |
| rank IC (1 session ahead), mean | 0.0071 |
| IC information ratio, annualised | 1.48 |
| IC t-stat (Newey-West, 10 lags) | 4.75 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0071 / 4.75 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.64 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.58 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.41 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.41 |
| Sharpe, net, traded one session later | 0.42 |
| Sharpe, net of the cost model ($100M) | 0.26 |
| annual return, net of 5 bps | 1.26% |
| daily turnover | 2.2% |
| cost-model cost a year | 0.74% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.89% / 0.89% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.81.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.58 | 0.16 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.52 | 0.12 |
| residual Sharpe after momentum and reversal | 0.52 | 0.29 |
| Sharpe, gross, returns clipped at ±30% | 0.60 | 0.21 |
| rank IC x 100 | 0.71 | 0.93 |
| IC t-stat | 4.75 | 4.20 |
| P&L t-stat, gross, unsmoothed | 1.64 | 0.35 |
| Sharpe, gross, best-net half-life | 0.58 | 0.16 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.41 | 0.05 |
| best-net half-life | 60 | 60 |
| style R² | 0.78 | 0.81 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.58 | **0.52** | 0.57 | -0.02 | 0.69 |
| unsmoothed (h0) | 0.52 | 0.43 | 0.67 | -0.01 | 0.80 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.14 | 0.06 | 0.06 | -0.04 | -0.13 | 0.79 | 0.04 | 0.53 | 0.13 | -0.37 | -0.39 | -0.21 | -0.31 | 0.27 | 0.78 | 0.39 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.15 | 0.52 | 0.52% | 1.00% | 7.9% |
| 2 | 0.30 | 0.53 | 1.03% | 0.50% | 4.0% |
| 5 | 0.34 | 0.53 | 1.14% | 0.39% | 3.1% |
| 10 | 0.35 | 0.53 | 1.16% | 0.33% | 2.6% |
| 20 | 0.36 | 0.53 | 1.18% | 0.30% | 2.4% |
| 40 | 0.38 | 0.55 | 1.21% | 0.28% | 2.2% |
| 60 | 0.41 | 0.58 | 1.26% | 0.27% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.71 | 0.71 | 0.73 | 0.72 | 0.73 | 0.72 | 0.74 | 0.75 | 0.74 | 0.74 | 0.74 | 0.72 | 0.72 | 0.72 | 0.72 | 0.73 | 0.74 | 0.73 | 0.73 | 0.72 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.67 | 1.10 | 0.88 | 0.79 | 0.35 | 1.10 | 0.88 |
| 2013 | 0.59 | 1.33 | 1.09 | 1.38 | 0.82 | 1.33 | 1.09 |
| 2014 | 0.51 | 1.23 | 0.94 | 1.39 | 0.73 | 1.23 | 0.94 |
| 2015 | 1.44 | 1.67 | 1.48 | 1.62 | 1.25 | 1.67 | 1.48 |
| 2016 | 0.04 | -0.57 | -0.74 | -0.41 | -0.83 | -0.57 | -0.74 |
| 2017 | 0.59 | 1.26 | 1.03 | 1.16 | 0.65 | 1.26 | 1.03 |
| 2018 | 1.26 | 1.33 | 1.15 | 1.40 | 1.02 | 1.33 | 1.15 |
| 2019 | 0.36 | -0.49 | -0.63 | -0.34 | -0.65 | -0.49 | -0.63 |
| 2020 | 0.85 | 0.51 | 0.39 | -0.17 | -0.40 | 0.51 | 0.39 |
| 2021 | 0.83 | 0.12 | -0.03 | 0.26 | -0.10 | 0.12 | -0.03 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.58

- Top 1% of name-days: -59% of the gross P&L (13% of the absolute contributions); top 10 names: -2%.
- Returns clipped at ±30%: gross Sharpe 0.60 (return a year 1.84% against 1.79%).
- Against the market: long side 0.89% a year (Sharpe 0.51), short side 0.89% (Sharpe 0.58; positive = its names lagged the market); long share 50%. Raw: long 8.76%, short -6.97%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 46% | 0.82% | 0.76 | 0.33 |
| mid | 44% | 0.79% | 0.56 | 0.33 |
| high | 10% | 0.17% | 0.12 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | -0.058% | -3.3% | 985 |
| MRNA@2018-12-07 | MRNA | -0.058% | -3.2% | 465 |
| ENPH@2012-03-30 | ENPH | 0.051% | 2.9% | 989 |
| IMMU@2004-01-02 |  | 0.040% | 2.2% | 926 |
| ICPT@2012-10-11 | ICPT | 0.039% | 2.2% | 2013 |
| AMC@2013-12-18 | AMC | -0.038% | -2.1% | 1491 |
| MGNX@2013-10-10 | MGNX | -0.038% | -2.1% | 1742 |
| ITMN@2004-01-02 |  | -0.036% | -2.0% | 691 |
| KRNT@2015-04-02 | KRNT | 0.035% | 1.9% | 610 |
| WLT@2004-01-02 | WLT | 0.034% | 1.9% | 670 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00160 | 230.9% | -0.3705% | -2.1% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00112 | 281.1% | 0.3160% | 1.8% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00203 | 145.0% | 0.2943% | 1.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00148 | 171.6% | -0.2533% | -1.4% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00219 | 95.2% | -0.2083% | -1.2% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00119 | 170.8% | -0.2027% | -1.1% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.00222 | 68.6% | -0.1520% | -0.9% |  |
| 2021-01-26 | VIR@2019-10-11 | VIR | -0.00180 | 74.3% | -0.1337% | -0.7% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00090 | 140.1% | 0.1263% | 0.7% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00054 | 199.7% | -0.1087% | -0.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.52

- Top 1% of name-days: -71% of the gross P&L (13% of the absolute contributions); top 10 names: 6%.
- Returns clipped at ±30%: gross Sharpe 0.53 (return a year 1.78% against 1.77%).
- Against the market: long side 0.85% a year (Sharpe 0.47), short side 0.90% (Sharpe 0.52; positive = its names lagged the market); long share 49%. Raw: long 8.72%, short -6.95%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 44% | 0.77% | 0.67 | 0.33 |
| mid | 51% | 0.90% | 0.61 | 0.33 |
| high | 5% | 0.10% | 0.06 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MRNA@2018-12-07 | MRNA | -0.051% | -2.9% | 465 |
| NVAX@2004-01-02 | NVAX | -0.048% | -2.7% | 985 |
| ENPH@2012-03-30 | ENPH | 0.047% | 2.6% | 989 |
| AMC@2013-12-18 | AMC | -0.039% | -2.2% | 1491 |
| ICPT@2012-10-11 | ICPT | 0.038% | 2.1% | 2013 |
| CVNA@2017-04-28 | CVNA | 0.033% | 1.9% | 871 |
| TGH@2007-10-10 | TGH | 0.032% | 1.8% | 2517 |
| MPWR@2004-11-19 | MPWR | 0.032% | 1.8% | 2517 |
| IMMU@2004-01-02 |  | 0.031% | 1.8% | 926 |
| SCST@2004-01-02 | SAIA | 0.030% | 1.7% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00099 | 281.1% | 0.2791% | 1.6% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00118 | 230.9% | -0.2735% | -1.5% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00156 | 171.6% | -0.2685% | -1.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00176 | 145.0% | 0.2558% | 1.4% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00210 | 95.2% | -0.1998% | -1.1% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00121 | 146.0% | -0.1760% | -1.0% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00104 | 124.5% | 0.1298% | 0.7% |  |
| 2021-01-26 | VIR@2019-10-11 | VIR | -0.00169 | 74.3% | -0.1259% | -0.7% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00128 | 97.6% | -0.1250% | -0.7% |  |
| 2020-08-19 | MNTA@2004-06-22 | MNTA | 0.00174 | 69.2% | 0.1204% | 0.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.70 | 0.71 | 0.83 |

## Trials

Trials in this window, every evaluation counted: **5,350**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
