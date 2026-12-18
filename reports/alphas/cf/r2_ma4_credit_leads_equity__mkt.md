# r2_ma4_credit_leads_equity__mkt

Credit leads equity: stocks' within-industry exposure to the market-purged credit return (HYG - IEF) times the credit shock: IMP_orth(CRD; 3) with the un-demeaned exposure, neutralised to the market (and styles) only, so industries that load on credit can lag it too.

Family MA, catalogue idea MA4; neutralisation: market+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.72** |
| Sharpe, gross, unsmoothed | 1.72 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.76 / 1.76 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.74 / 1.74 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 19% / 9% / 15% |
| rank IC (1 session ahead), mean | 0.0081 |
| IC information ratio, annualised | 1.23 |
| IC t-stat (Newey-West, 10 lags) | 1.47 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0081 / 1.47 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.17 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 1.38 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.21 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.05 |
| Sharpe, net, traded one session later | -0.62 |
| Sharpe, net of the cost model ($100M) | -2.30 |
| annual return, net of 5 bps | 0.90% |
| daily turnover | 37.0% |
| cost-model cost a year | 16.09% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 3.59% / 2.17% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 84% |

## Two neutralisations

Headline: **market+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: market. Correlation of their daily gross P&L: 0.97.

| metric | **market+style** (headline) | market |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.72 | 1.64 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.72 | 1.64 |
| residual Sharpe after momentum and reversal | 1.76 | 1.72 |
| Sharpe, gross, returns clipped at ±30% | 1.74 | 1.64 |
| rank IC x 100 | 0.81 | 0.80 |
| IC t-stat | 1.47 | 1.41 |
| P&L t-stat, gross, unsmoothed | 2.17 | 2.10 |
| Sharpe, gross, best-net half-life | 1.38 | 1.22 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.21 | 0.11 |
| best-net half-life | 2 | 2 |
| style R² | 0.09 | 0.08 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (market+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.72 | **1.76** | -0.04 | -0.13 | 0.03 |
| unsmoothed (h0) | 1.72 | 1.76 | -0.04 | -0.13 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.10 | -0.08 | -0.04 | -0.07 | 0.03 | 0.01 | -0.02 | 0.19 | -0.15 | -0.06 | 0.09 | -0.06 | 0.04 | -0.01 | -0.05 | 0.09 | 0.16 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.05 | 1.72 | 0.21% | 6.75% | 53.6% |
| 2 | 0.21 | 1.38 | 0.90% | 4.66% | 37.0% |
| 5 | -0.13 | 0.70 | -0.55% | 3.17% | 25.2% |
| 10 | -0.35 | 0.42 | -1.40% | 2.80% | 22.3% |
| 20 | -0.15 | 0.48 | -0.58% | 2.20% | 17.5% |
| 40 | -0.09 | 0.42 | -0.37% | 1.74% | 13.8% |
| 60 | 0.14 | 0.60 | 0.53% | 1.51% | 12.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.81 | 0.36 | 0.01 | 0.29 | 0.06 | -0.62 | -0.14 | -0.01 | 0.22 | -0.17 | -0.18 | -0.69 | -0.98 | -0.05 | 0.47 | 0.32 | 0.67 | 0.34 | 0.93 | 0.43 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 2.07 | 3.22 | 1.56 | 3.22 | 1.56 | 2.04 | 0.88 |
| 2023 | -0.46 | -0.13 | -1.87 | -0.13 | -1.87 | 0.54 | -0.66 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.72

- Top 1% of name-days: 19% of the gross P&L (9% of the absolute contributions); top 10 names: 15%.
- Returns clipped at ±30%: gross Sharpe 1.74 (return a year 7.16% against 7.21%).
- Against the market: long side 4.24% a year (Sharpe 1.81), short side 2.96% (Sharpe 1.28; positive = its names lagged the market); long share 59%. Raw: long 5.18%, short 2.03%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 26% | 1.86% | 1.09 | 0.32 |
| mid | 45% | 3.23% | 1.94 | 0.32 |
| high | 29% | 2.12% | 1.16 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MNDL@2013-06-12 | APPS | 0.168% | 2.3% | 461 |
| TWST@2018-10-31 | TWST | 0.133% | 1.8% | 501 |
| TGTX@2013-05-30 | TGTX | 0.113% | 1.6% | 416 |
| PACB@2010-10-27 | PACB | 0.100% | 1.4% | 458 |
| PRVB@2018-07-24 |  | 0.098% | 1.4% | 81 |
| RCM@2017-03-15 | RCM | 0.096% | 1.3% | 501 |
| AXSM@2015-11-19 | AXSM | 0.095% | 1.3% | 501 |
| NVAX@2004-01-02 | NVAX | 0.091% | 1.3% | 498 |
| GSHD@2018-04-27 | GSHD | 0.088% | 1.2% | 501 |
| YETI@2018-10-25 | YETI | 0.084% | 1.2% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-13 | PRVB@2018-07-24 | PRVB | 0.00072 | 259.7% | 0.1871% | 1.3% |  |
| 2022-12-19 | SNTA@2007-02-06 | MDGL | 0.00055 | 268.1% | 0.1479% | 1.0% |  |
| 2022-02-23 | TEN@2004-01-02 | TEN | -0.00111 | 93.9% | -0.1041% | -0.7% |  |
| 2022-08-04 | CCXI@2012-02-08 | CCXI | -0.00085 | 109.2% | -0.0924% | -0.6% |  |
| 2023-08-04 | USM@2004-01-02 | USM | 0.00082 | 92.9% | 0.0764% | 0.5% |  |
| 2023-08-04 | TDS@2004-01-02 | TDS | 0.00078 | 87.8% | 0.0689% | 0.5% |  |
| 2023-03-01 | RETA@2016-05-26 | RETA | -0.00034 | 198.9% | -0.0681% | -0.5% |  |
| 2022-12-16 | MAXR@2017-10-10 | MAXR | -0.00054 | 124.8% | -0.0673% | -0.5% |  |
| 2022-11-10 | MNDL@2013-06-12 | APPS | 0.00104 | 60.9% | 0.0633% | 0.4% |  |
| 2023-05-05 | FCBP@2004-01-02 | PACW | -0.00071 | 81.7% | -0.0580% | -0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.42 | 1.43 | 0.53 |

## Trials

Trials in this window, every evaluation counted: **1,002**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
