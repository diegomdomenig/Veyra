# r2_nw7_large_move_no_news_reversal__up_hold42

Up leg held flat for 42 sessions (the event study's up-move reversal runs through k+63), against every other name at 0.

Family NW, catalogue idea NW7; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **-0.39** |
| Sharpe, gross, unsmoothed | -0.83 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | -0.44 / -1.00 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | -0.33 / -0.64 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 309% / 13% / 119% |
| rank IC (1 session ahead), mean | -0.0026 |
| IC information ratio, annualised | -0.64 |
| IC t-stat (Newey-West, 10 lags) | -0.94 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 82% |
| event IC (scored names only), mean / t-stat | -0.0058 / -1.20 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.21 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.45 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.86 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.87 |
| Sharpe, net, traded one session later | -0.83 |
| Sharpe, net of the cost model ($100M) | -1.32 |
| annual return, net of 5 bps | -1.41% |
| daily turnover | 3.4% |
| cost-model cost a year | 1.18% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.67% / -0.05% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.74.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.39 | -0.12 |
| best-gross half-life | 10 | 20 |
| Sharpe, gross, unsmoothed | -0.83 | -0.43 |
| residual Sharpe after momentum and reversal | -0.44 | -0.41 |
| Sharpe, gross, returns clipped at ±30% | -0.33 | -0.05 |
| rank IC x 100 | -0.26 | 0.07 |
| IC t-stat | -0.94 | 0.30 |
| P&L t-stat, gross, unsmoothed | -1.21 | -0.66 |
| Sharpe, gross, best-net half-life | -0.45 | -0.12 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.86 | -0.48 |
| best-net half-life | 60 | 20 |
| style R² | 0.23 | 0.29 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | -0.39 | **-0.44** | -0.02 | 0.12 | 0.09 |
| unsmoothed (h0) | -0.83 | -1.00 | 0.02 | 0.20 | 0.16 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.24 | 0.17 | -0.09 | -0.04 | 0.00 | 0.22 | -0.29 | -0.21 | 0.10 | -0.25 | 0.03 | 0.00 | 0.12 | 0.05 | 0.06 | 0.23 | -1.11 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.44 | -0.83 | -2.89% | 0.97% | 7.7% |
| 2 | -1.08 | -0.56 | -2.07% | 0.74% | 5.9% |
| 5 | -0.90 | -0.40 | -1.66% | 0.66% | 5.3% |
| 10 | -0.87 | -0.39 | -1.54% | 0.60% | 4.8% |
| 20 | -0.91 | -0.44 | -1.52% | 0.53% | 4.2% |
| 40 | -0.90 | -0.45 | -1.44% | 0.46% | 3.7% |
| 60 | -0.86 | -0.45 | -1.41% | 0.43% | 3.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.26 | -0.20 | -0.18 | -0.08 | -0.07 | -0.02 | -0.06 | -0.07 | -0.10 | -0.09 | -0.11 | -0.10 | -0.10 | -0.12 | -0.17 | -0.26 | -0.43 | -0.45 | -0.44 | -0.42 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.02 | -0.12 | -0.58 | -0.53 | -1.15 | -0.64 | -1.03 |
| 2023 | -0.55 | -0.69 | -1.19 | -1.13 | -1.73 | -0.21 | -0.67 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe -0.39

- Top 1% of name-days: 309% of the gross P&L (13% of the absolute contributions); top 10 names: 119%.
- Returns clipped at ±30%: gross Sharpe -0.33 (return a year -0.56% against -0.68%).
- Against the market: long side -0.39% a year (Sharpe -0.43), short side -0.27% (Sharpe -0.17; positive = its names lagged the market); long share 59%. Raw: long 0.51%, short -1.20%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -11% | 0.08% | 0.08 | 0.38 |
| mid | -45% | 0.31% | 0.32 | 0.35 |
| high | 157% | -1.07% | -1.28 | 0.28 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PRVB@2018-07-24 |  | -0.198% | 28.9% | 81 |
| DMYI@2021-01-04 | IONQ | -0.164% | 24.0% | 418 |
| MSTR@2004-01-02 | MSTR | -0.151% | 22.2% | 501 |
| PTGX@2016-08-11 | PTGX | -0.121% | 17.6% | 480 |
| PRTA@2012-12-21 | PRTA | -0.108% | 15.7% | 501 |
| INGN@2014-02-14 | INGN | 0.106% | -15.4% | 461 |
| WTW@2004-01-02 | WW | 0.095% | -13.9% | 335 |
| RDFN@2017-07-28 | RDFN | -0.094% | 13.7% | 420 |
| RETA@2016-05-26 |  | -0.092% | 13.4% | 439 |
| TWST@2018-10-31 | TWST | -0.091% | 13.3% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-13 | PRVB@2018-07-24 | PRVB | -0.00166 | 259.7% | -0.4315% | 31.7% |  |
| 2022-09-28 | PRTA@2012-12-21 | PRTA | -0.00159 | 87.5% | -0.1390% | 10.2% |  |
| 2023-03-07 | PTGX@2016-08-11 | PTGX | -0.00260 | 51.9% | -0.1351% | 9.9% |  |
| 2023-05-05 | FCBP@2004-01-02 | PACW | 0.00162 | 81.7% | 0.1322% | -9.7% |  |
| 2023-03-01 | RETA@2016-05-26 | RETA | -0.00063 | 198.9% | -0.1260% | 9.3% |  |
| 2023-08-02 | DRVN@2021-01-15 | DRVN | -0.00213 | -41.2% | 0.0878% | -6.5% |  |
| 2023-11-30 | IMGN@2004-01-02 | IMGN | -0.00103 | 82.8% | -0.0853% | 6.3% |  |
| 2023-03-06 | BBIO@2019-06-27 | BBIO | -0.00161 | 52.0% | -0.0837% | 6.2% |  |
| 2022-10-17 | JWS@2020-07-06 | CANO | -0.00196 | -42.5% | 0.0835% | -6.1% |  |
| 2023-05-04 | FCBP@2004-01-02 | PACW | 0.00161 | -50.6% | -0.0814% | 6.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.83

- Top 1% of name-days: 174% of the gross P&L (14% of the absolute contributions); top 10 names: 73%.
- Returns clipped at ±30%: gross Sharpe -0.64 (return a year -1.18% against -1.67%).
- Against the market: long side -0.60% a year (Sharpe -0.56), short side -1.03% (Sharpe -0.56; positive = its names lagged the market); long share 37%. Raw: long 0.30%, short -1.97%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 24% | -0.41% | -0.37 | 0.39 |
| mid | 23% | -0.38% | -0.34 | 0.35 |
| high | 53% | -0.89% | -0.97 | 0.27 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RETA@2016-05-26 |  | -0.217% | 13.0% | 439 |
| PRVB@2018-07-24 |  | -0.215% | 12.9% | 81 |
| SNTA@2007-02-06 | MDGL | -0.185% | 11.1% | 501 |
| DMYI@2021-01-04 | IONQ | -0.148% | 8.9% | 418 |
| PTGX@2016-08-11 | PTGX | -0.120% | 7.2% | 480 |
| AI@2020-12-09 | AI | -0.118% | 7.1% | 501 |
| PRTA@2012-12-21 | PRTA | -0.114% | 6.9% | 501 |
| INGN@2014-02-14 | INGN | 0.106% | -6.3% | 461 |
| TWST@2018-10-31 | TWST | -0.103% | 6.2% | 501 |
| RCL@2004-01-02 | RCL | -0.101% | 6.1% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-01 | RETA@2016-05-26 | RETA | -0.00262 | 198.9% | -0.5212% | 15.7% |  |
| 2023-03-13 | PRVB@2018-07-24 | PRVB | -0.00196 | 259.7% | -0.5096% | 15.4% |  |
| 2022-12-19 | SNTA@2007-02-06 | MDGL | -0.00102 | 268.1% | -0.2746% | 8.3% |  |
| 2022-09-28 | PRTA@2012-12-21 | PRTA | -0.00229 | 87.5% | -0.2008% | 6.1% |  |
| 2023-12-27 | CYTK@2004-04-29 | CYTK | -0.00204 | 82.5% | -0.1686% | 5.1% |  |
| 2023-05-05 | FCBP@2004-01-02 | PACW | 0.00160 | 81.7% | 0.1307% | -3.9% |  |
| 2022-08-23 | INDO@2019-12-19 | INDO | -0.00227 | 49.4% | -0.1120% | 3.4% |  |
| 2023-03-07 | PTGX@2016-08-11 | PTGX | -0.00216 | 51.9% | -0.1119% | 3.4% |  |
| 2023-09-21 | RTRX@2014-01-10 | TVTX | -0.00240 | -40.7% | 0.0977% | -2.9% |  |
| 2023-08-02 | DRVN@2021-01-15 | DRVN | -0.00229 | -41.2% | 0.0942% | -2.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.12 | -0.00 | -0.65 |

## Trials

Trials in this window, every evaluation counted: **4,096**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
