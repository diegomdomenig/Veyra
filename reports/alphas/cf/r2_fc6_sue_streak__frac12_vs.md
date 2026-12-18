# r2_fc6_sue_streak__frac12_vs

__frac12 sized by inverse volatility.

Family FU-C, catalogue idea FC6; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.71** |
| Sharpe, gross, unsmoothed | 0.65 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.67 / 0.59 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.89 / 0.78 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -61% / 9% / -13% |
| rank IC (1 session ahead), mean | 0.0053 |
| IC information ratio, annualised | 1.77 |
| IC t-stat (Newey-West, 10 lags) | 2.41 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 18% |
| event IC (scored names only), mean / t-stat | 0.0059 / 2.42 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.90 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.71 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.35 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.35 |
| Sharpe, net, traded one session later | 0.30 |
| Sharpe, net of the cost model ($100M) | 0.14 |
| annual return, net of 5 bps | 0.57% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.67% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.67% / 0.40% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 78% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.71.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.71 | 0.50 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.65 | 0.43 |
| residual Sharpe after momentum and reversal | 0.67 | 0.52 |
| Sharpe, gross, returns clipped at ±30% | 0.89 | 0.65 |
| rank IC x 100 | 0.53 | 0.86 |
| IC t-stat | 2.41 | 2.97 |
| P&L t-stat, gross, unsmoothed | 0.90 | 0.69 |
| Sharpe, gross, best-net half-life | 0.71 | 0.50 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.35 | 0.28 |
| best-net half-life | 60 | 60 |
| style R² | 0.49 | 0.78 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.71 | **0.67** | 0.06 | 0.02 | 0.04 |
| unsmoothed (h0) | 0.65 | 0.59 | 0.11 | 0.04 | 0.11 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.05 | -0.10 | -0.19 | -0.02 | -0.06 | -0.20 | 0.20 | 0.02 | 0.45 | 0.09 | -0.06 | -0.09 | 0.40 | -0.02 | 0.08 | 0.49 | 0.74 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.06 | 0.65 | -0.09% | 0.93% | 7.4% |
| 2 | -0.16 | 0.32 | -0.26% | 0.55% | 4.4% |
| 5 | 0.05 | 0.46 | 0.09% | 0.44% | 3.5% |
| 10 | 0.16 | 0.51 | 0.26% | 0.35% | 2.7% |
| 20 | 0.16 | 0.51 | 0.27% | 0.33% | 2.6% |
| 40 | 0.25 | 0.60 | 0.40% | 0.32% | 2.6% |
| 60 | 0.35 | 0.71 | 0.57% | 0.32% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.53 | 0.54 | 0.56 | 0.52 | 0.55 | 0.56 | 0.56 | 0.55 | 0.55 | 0.53 | 0.53 | 0.49 | 0.53 | 0.54 | 0.56 | 0.57 | 0.59 | 0.58 | 0.56 | 0.52 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.27 | 0.60 | 0.25 | 0.33 | -0.37 | 0.60 | 0.25 |
| 2023 | 0.80 | 0.83 | 0.47 | 0.99 | 0.28 | 0.83 | 0.47 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.71

- Top 1% of name-days: -61% of the gross P&L (9% of the absolute contributions); top 10 names: -13%.
- Returns clipped at ±30%: gross Sharpe 0.89 (return a year 1.39% against 1.14%).
- Against the market: long side 0.67% a year (Sharpe 0.30), short side 0.40% (Sharpe 0.20; positive = its names lagged the market); long share 62%. Raw: long 1.59%, short -0.45%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 124% | 1.40% | 1.72 | 0.32 |
| mid | 3% | 0.03% | 0.04 | 0.30 |
| high | -26% | -0.30% | -0.37 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SI@2019-11-07 | SI | -0.096% | -8.4% | 314 |
| SNTA@2007-02-06 | MDGL | -0.091% | -8.0% | 501 |
| FIC@2004-01-02 | FICO | 0.088% | 7.8% | 501 |
| BRBR@2019-10-17 | BRBR | 0.081% | 7.1% | 418 |
| HAIN@2004-01-02 | HAIN | -0.080% | -7.0% | 501 |
| SMCI@2007-03-29 | SMCI | 0.073% | 6.4% | 376 |
| HMST@2012-02-10 | HMST | -0.068% | -6.0% | 461 |
| ELF@2016-09-22 | ELF | 0.067% | 5.9% | 501 |
| CTL@2004-01-02 | LUMN | -0.063% | -5.5% | 291 |
| RETA@2016-05-26 |  | -0.063% | -5.5% | 439 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-12-19 | SNTA@2007-02-06 | MDGL | -0.00066 | 268.1% | -0.1765% | -7.8% |  |
| 2023-09-26 | ICPT@2012-10-11 | ICPT | 0.00138 | 79.2% | 0.1090% | 4.8% |  |
| 2022-12-06 | GOSS@2019-02-08 | GOSS | 0.00112 | -74.6% | -0.0834% | -3.7% |  |
| 2022-02-09 | ECOL@2004-01-02 | ECOL | -0.00096 | 67.7% | -0.0648% | -2.9% |  |
| 2023-03-01 | RETA@2016-05-26 | RETA | -0.00033 | 198.9% | -0.0648% | -2.9% |  |
| 2022-08-04 | CCXI@2012-02-08 | CCXI | -0.00059 | 109.2% | -0.0640% | -2.8% |  |
| 2023-11-24 | IRBT@2005-11-09 | IRBT | -0.00150 | 39.1% | -0.0585% | -2.6% |  |
| 2022-03-11 | POSTw@2012-01-27 | POST | -0.00172 | -33.5% | 0.0577% | 2.6% |  |
| 2023-03-13 | WAL@2005-06-30 | WAL | 0.00118 | -47.1% | -0.0554% | -2.5% |  |
| 2022-05-10 | BHVN@2017-05-04 | BHVN | -0.00080 | 68.4% | -0.0549% | -2.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.65

- Top 1% of name-days: -71% of the gross P&L (8% of the absolute contributions); top 10 names: -13%.
- Returns clipped at ±30%: gross Sharpe 0.78 (return a year 1.29% against 1.08%).
- Against the market: long side 1.32% a year (Sharpe 0.53), short side -0.33% (Sharpe -0.15; positive = its names lagged the market); long share 133%. Raw: long 2.24%, short -1.16%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 122% | 1.32% | 1.75 | 0.32 |
| mid | 15% | 0.17% | 0.19 | 0.30 |
| high | -37% | -0.40% | -0.51 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RETA@2016-05-26 |  | -0.085% | -7.8% | 401 |
| ELF@2016-09-22 | ELF | 0.076% | 7.0% | 453 |
| SNTA@2007-02-06 | MDGL | -0.074% | -6.8% | 461 |
| BRBR@2019-10-17 | BRBR | 0.073% | 6.7% | 380 |
| CTLT@2014-07-31 | CTLT | -0.067% | -6.2% | 394 |
| SI@2019-11-07 | SI | -0.065% | -6.0% | 249 |
| GOSS@2019-02-08 | GOSS | -0.060% | -5.5% | 230 |
| SMCI@2007-03-29 | SMCI | 0.058% | 5.3% | 358 |
| ACLS@2004-01-02 | ACLS | 0.056% | 5.2% | 478 |
| LLY@2004-01-02 | LLY | -0.056% | -5.1% | 469 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-12-19 | SNTA@2007-02-06 | MDGL | -0.00059 | 268.1% | -0.1579% | -7.3% |  |
| 2023-09-26 | ICPT@2012-10-11 | ICPT | 0.00129 | 79.2% | 0.1021% | 4.7% |  |
| 2023-03-01 | RETA@2016-05-26 | RETA | -0.00040 | 198.9% | -0.0790% | -3.7% |  |
| 2022-12-06 | GOSS@2019-02-08 | GOSS | 0.00100 | -74.6% | -0.0744% | -3.5% |  |
| 2022-03-11 | POSTw@2012-01-27 | POST | -0.00188 | -33.5% | 0.0631% | 2.9% |  |
| 2022-02-25 | KAR@2009-12-11 | KAR | -0.00155 | 38.3% | -0.0595% | -2.8% |  |
| 2023-02-16 | FRHC@2019-10-15 | FRHC | 0.00245 | 23.9% | 0.0585% | 2.7% |  |
| 2023-11-24 | IRBT@2005-11-09 | IRBT | -0.00137 | 39.1% | -0.0536% | -2.5% |  |
| 2022-08-03 | ALNY@2004-05-28 | ALNY | -0.00107 | 49.3% | -0.0528% | -2.5% |  |
| 2023-05-03 | IMGN@2004-01-02 | IMGN | -0.00038 | 135.8% | -0.0522% | -2.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 1.04 | 0.35 | 0.23 |

## Trials

Trials in this window, every evaluation counted: **3,172**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
