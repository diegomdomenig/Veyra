# r2_ma4_credit_leads_equity__mkt_k1

Credit leads equity: stocks' within-industry exposure to the market-purged credit return (HYG - IEF) times the credit shock: IMP_orth(CRD; 1), un-demeaned exposure, market (and style) neutral.

Family MA, catalogue idea MA4; neutralisation: market+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.89** |
| Sharpe, gross, unsmoothed | 0.48 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.91 / 0.52 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.93 / 0.51 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 39% / 10% / 15% |
| rank IC (1 session ahead), mean | 0.0017 |
| IC information ratio, annualised | 0.26 |
| IC t-stat (Newey-West, 10 lags) | 0.36 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0017 / 0.36 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.69 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.46 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.15 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.06 |
| Sharpe, net, traded one session later | -0.37 |
| Sharpe, net of the cost model ($100M) | -1.47 |
| annual return, net of 5 bps | -0.58% |
| daily turnover | 16.5% |
| cost-model cost a year | 7.16% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.41% / 0.30% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 84% |

## Two neutralisations

Headline: **market+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: market. Correlation of their daily gross P&L: 0.96.

| metric | **market+style** (headline) | market |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.89 | 0.69 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.48 | 0.46 |
| residual Sharpe after momentum and reversal | 0.91 | 0.85 |
| Sharpe, gross, returns clipped at ±30% | 0.93 | 0.71 |
| rank IC x 100 | 0.17 | 0.24 |
| IC t-stat | 0.36 | 0.48 |
| P&L t-stat, gross, unsmoothed | 0.69 | 0.66 |
| Sharpe, gross, best-net half-life | 0.46 | 0.26 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.15 | -0.29 |
| best-net half-life | 60 | 60 |
| style R² | 0.39 | 0.44 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (market+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.89 | **0.91** | -0.03 | -0.13 | 0.03 |
| unsmoothed (h0) | 0.48 | 0.52 | -0.07 | -0.09 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.11 | -0.23 | -0.15 | -0.06 | -0.21 | -0.11 | 0.32 | -0.05 | 0.01 | 0.23 | 0.22 | 0.43 | 0.35 | 0.46 | -0.03 | 0.39 | -0.62 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.50 | 0.48 | -10.89% | 12.68% | 100.7% |
| 2 | -1.06 | 0.89 | -4.44% | 7.92% | 62.9% |
| 5 | -1.24 | 0.22 | -5.26% | 5.94% | 47.2% |
| 10 | -1.62 | -0.29 | -6.57% | 5.17% | 41.0% |
| 20 | -1.32 | -0.24 | -4.99% | 3.85% | 30.6% |
| 40 | -0.45 | 0.31 | -1.69% | 2.59% | 20.5% |
| 60 | -0.15 | 0.46 | -0.58% | 2.07% | 16.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.17 | 0.58 | 0.38 | -0.16 | 0.18 | 0.26 | -0.90 | -0.45 | 0.03 | 0.45 | 0.11 | -0.69 | -0.38 | -0.48 | -0.13 | 0.50 | 0.44 | -0.49 | 0.13 | 0.72 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.06 | 1.11 | -0.59 | 0.45 | -2.16 | 0.14 | -0.53 |
| 2023 | 0.28 | 0.62 | -1.68 | 0.54 | -3.00 | 0.87 | 0.32 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.89

- Top 1% of name-days: 39% of the gross P&L (10% of the absolute contributions); top 10 names: 15%.
- Returns clipped at ±30%: gross Sharpe 0.93 (return a year 3.81% against 3.73%).
- Against the market: long side 2.49% a year (Sharpe 1.06), short side 1.18% (Sharpe 0.51; positive = its names lagged the market); long share 68%. Raw: long 3.46%, short 0.27%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 26% | 0.96% | 0.57 | 0.32 |
| mid | 45% | 1.69% | 0.96 | 0.32 |
| high | 29% | 1.08% | 0.58 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SNTA@2007-02-06 | MDGL | -0.234% | -6.3% | 501 |
| MNDL@2013-06-12 | APPS | 0.195% | 5.2% | 461 |
| IPI@2008-04-22 | IPI | 0.184% | 4.9% | 418 |
| TWST@2018-10-31 | TWST | 0.183% | 4.9% | 501 |
| ADPT@2019-06-27 | ADPT | 0.121% | 3.3% | 461 |
| SI@2019-11-07 | SI | 0.121% | 3.2% | 227 |
| AMC@2013-12-18 | AMC | -0.120% | -3.2% | 417 |
| CYRX@2015-07-24 | CYRX | 0.118% | 3.2% | 501 |
| CTRN@2005-05-18 | CTRN | -0.118% | -3.2% | 501 |
| TGTX@2013-05-30 | TGTX | 0.106% | 2.8% | 416 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-05-03 | IPI@2008-04-22 | IPI | 0.04662 | 10.0% | 0.4646% | 6.3% |  |
| 2022-12-19 | SNTA@2007-02-06 | MDGL | -0.00157 | 268.1% | -0.4213% | -5.7% |  |
| 2022-05-03 | SLCA@2012-02-01 | SLCA | 0.03775 | 5.2% | 0.1967% | 2.7% |  |
| 2023-03-13 | PRVB@2018-07-24 | PRVB | 0.00066 | 259.7% | 0.1727% | 2.3% |  |
| 2022-09-15 | RYTM@2017-10-05 | RYTM | -0.00651 | -24.4% | 0.1591% | 2.1% |  |
| 2023-07-05 | BTAI@2018-03-08 | BTAI | 0.00323 | 42.3% | 0.1364% | 1.8% |  |
| 2023-03-01 | RETA@2016-05-26 | RETA | -0.00068 | 198.9% | -0.1353% | -1.8% |  |
| 2022-02-23 | TEN@2004-01-02 | TEN | -0.00114 | 93.9% | -0.1075% | -1.4% |  |
| 2022-08-04 | CCXI@2012-02-08 | CCXI | 0.00087 | 109.2% | 0.0945% | 1.3% |  |
| 2023-01-05 | SI@2019-11-07 | SI | -0.00219 | -42.7% | 0.0934% | 1.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.48

- Top 1% of name-days: 57% of the gross P&L (9% of the absolute contributions); top 10 names: 6%.
- Returns clipped at ±30%: gross Sharpe 0.51 (return a year 2.14% against 2.05%).
- Against the market: long side 1.70% a year (Sharpe 0.75), short side 0.34% (Sharpe 0.14; positive = its names lagged the market); long share 84%. Raw: long 2.64%, short -0.59%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -13% | -0.28% | -0.16 | 0.32 |
| mid | 80% | 1.64% | 0.98 | 0.32 |
| high | 33% | 0.68% | 0.37 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SNTA@2007-02-06 | MDGL | -0.125% | -6.1% | 501 |
| PRVB@2018-07-24 |  | 0.094% | 4.6% | 81 |
| TWST@2018-10-31 | TWST | 0.093% | 4.5% | 501 |
| CTRN@2005-05-18 | CTRN | -0.083% | -4.1% | 501 |
| USM@2004-01-02 | USM | 0.071% | 3.5% | 501 |
| TDS@2004-01-02 | TDS | 0.070% | 3.4% | 501 |
| CYRX@2015-07-24 | CYRX | 0.070% | 3.4% | 501 |
| EVH@2015-06-05 | EVH | 0.068% | 3.3% | 501 |
| HIBB@2004-01-02 | HIBB | -0.068% | -3.3% | 501 |
| TEN@2004-01-02 |  | -0.068% | -3.3% | 224 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-12-19 | SNTA@2007-02-06 | MDGL | -0.00082 | 268.1% | -0.2189% | -5.4% |  |
| 2023-03-13 | PRVB@2018-07-24 | PRVB | 0.00062 | 259.7% | 0.1614% | 4.0% |  |
| 2023-03-01 | RETA@2016-05-26 | RETA | -0.00064 | 198.9% | -0.1270% | -3.1% |  |
| 2022-02-23 | TEN@2004-01-02 | TEN | -0.00111 | 93.9% | -0.1044% | -2.6% |  |
| 2022-08-04 | CCXI@2012-02-08 | CCXI | -0.00084 | 109.2% | -0.0920% | -2.3% |  |
| 2023-08-04 | USM@2004-01-02 | USM | 0.00081 | 92.9% | 0.0749% | 1.8% |  |
| 2022-12-16 | MAXR@2017-10-10 | MAXR | -0.00057 | 124.8% | -0.0715% | -1.8% |  |
| 2023-08-04 | TDS@2004-01-02 | TDS | 0.00077 | 87.8% | 0.0680% | 1.7% |  |
| 2022-11-10 | MNDL@2013-06-12 | APPS | 0.00108 | 60.9% | 0.0659% | 1.6% |  |
| 2023-05-05 | FCBP@2004-01-02 | PACW | -0.00078 | 81.7% | -0.0638% | -1.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.18 | 0.48 | 0.26 |

## Trials

Trials in this window, every evaluation counted: **974**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
