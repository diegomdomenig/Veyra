# r2_fc6_sue_streak__blend_fs

Mean of the centred ranks of the 12-quarter track record (state) and the release-day streak score (main, held 60): the slow trait plus the fresh news.

Family FU-C, catalogue idea FC6; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.37** |
| Sharpe, gross, unsmoothed | 0.18 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.28 / 0.03 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.61 / 0.43 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -238% / 11% / 24% |
| rank IC (1 session ahead), mean | 0.0050 |
| IC information ratio, annualised | 1.62 |
| IC t-stat (Newey-West, 10 lags) | 2.20 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0050 / 2.20 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.24 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.37 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.12 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.12 |
| Sharpe, net, traded one session later | 0.07 |
| Sharpe, net of the cost model ($100M) | -0.11 |
| annual return, net of 5 bps | 0.25% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.82% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.11% / 0.88% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 88% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.81.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.37 | 0.39 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.18 | 0.26 |
| residual Sharpe after momentum and reversal | 0.28 | 0.37 |
| Sharpe, gross, returns clipped at ±30% | 0.61 | 0.56 |
| rank IC x 100 | 0.50 | 0.88 |
| IC t-stat | 2.20 | 2.95 |
| P&L t-stat, gross, unsmoothed | 0.24 | 0.41 |
| Sharpe, gross, best-net half-life | 0.37 | 0.39 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.12 | 0.24 |
| best-net half-life | 60 | 60 |
| style R² | 0.58 | 0.84 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.37 | **0.28** | 0.23 | 0.03 | 0.29 |
| unsmoothed (h0) | 0.18 | 0.03 | 0.27 | 0.02 | 0.40 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.12 | -0.24 | -0.16 | -0.05 | -0.08 | -0.25 | 0.51 | 0.01 | 0.24 | 0.25 | -0.03 | 0.02 | 0.48 | 0.07 | 0.17 | 0.58 | -0.15 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.24 | 0.18 | -0.52% | 0.65% | 5.2% |
| 2 | -0.11 | 0.23 | -0.25% | 0.49% | 3.9% |
| 5 | -0.05 | 0.26 | -0.10% | 0.42% | 3.4% |
| 10 | -0.01 | 0.28 | -0.02% | 0.38% | 3.0% |
| 20 | 0.02 | 0.29 | 0.04% | 0.35% | 2.8% |
| 40 | 0.10 | 0.36 | 0.22% | 0.32% | 2.6% |
| 60 | 0.12 | 0.37 | 0.25% | 0.32% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.50 | 0.54 | 0.56 | 0.58 | 0.59 | 0.57 | 0.59 | 0.60 | 0.59 | 0.61 | 0.61 | 0.61 | 0.61 | 0.58 | 0.58 | 0.58 | 0.57 | 0.55 | 0.53 | 0.55 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.61 | 0.46 | 0.21 | 0.87 | 0.49 | 0.46 | 0.21 |
| 2023 | 0.39 | 0.27 | -0.01 | -0.70 | -1.15 | 0.27 | -0.01 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.37

- Top 1% of name-days: -238% of the gross P&L (11% of the absolute contributions); top 10 names: 24%.
- Returns clipped at ±30%: gross Sharpe 0.61 (return a year 1.30% against 0.82%).
- Against the market: long side -0.11% a year (Sharpe -0.09), short side 0.88% (Sharpe 0.60; positive = its names lagged the market); long share -15%. Raw: long 0.80%, short 0.02%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 133% | 1.09% | 1.04 | 0.34 |
| mid | -17% | -0.14% | -0.12 | 0.32 |
| high | -16% | -0.13% | -0.12 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SI@2019-11-07 | SI | -0.283% | -34.6% | 314 |
| CVNA@2017-04-28 | CVNA | 0.274% | 33.4% | 255 |
| SMCI@2007-03-29 | SMCI | 0.161% | 19.6% | 376 |
| SNTA@2007-02-06 | MDGL | -0.125% | -15.3% | 501 |
| ELF@2016-09-22 | ELF | 0.114% | 14.0% | 501 |
| RETA@2016-05-26 |  | -0.114% | -13.9% | 439 |
| MGNX@2013-10-10 | MGNX | -0.105% | -12.8% | 104 |
| AEHR@2004-01-02 | AEHR | 0.104% | 12.7% | 501 |
| INGN@2014-02-14 | INGN | 0.086% | 10.4% | 461 |
| EHTH@2006-10-13 | EHTH | 0.085% | 10.4% | 189 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-12-19 | SNTA@2007-02-06 | MDGL | -0.00088 | 268.1% | -0.2357% | -14.5% |  |
| 2023-09-26 | ICPT@2012-10-11 | ICPT | 0.00165 | 79.2% | 0.1305% | 8.0% |  |
| 2023-03-01 | RETA@2016-05-26 | RETA | -0.00064 | 198.9% | -0.1280% | -7.9% |  |
| 2023-03-02 | SI@2019-11-07 | SI | 0.00201 | -57.7% | -0.1161% | -7.1% |  |
| 2022-12-06 | GOSS@2019-02-08 | GOSS | 0.00145 | -74.6% | -0.1083% | -6.6% |  |
| 2023-03-24 | SI@2019-11-07 | SI | 0.00201 | 52.2% | 0.1051% | 6.4% |  |
| 2023-09-26 | HSAC@2019-06-21 | IMVT | -0.00106 | 97.0% | -0.1030% | -6.3% |  |
| 2022-10-19 | OLPX@2021-09-30 | OLPX | 0.00163 | -56.7% | -0.0921% | -5.7% |  |
| 2022-08-04 | CCXI@2012-02-08 | CCXI | -0.00082 | 109.2% | -0.0897% | -5.5% |  |
| 2023-08-04 | USM@2004-01-02 | USM | -0.00096 | 92.9% | -0.0890% | -5.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.18

- Top 1% of name-days: -368% of the gross P&L (11% of the absolute contributions); top 10 names: 101%.
- Returns clipped at ±30%: gross Sharpe 0.43 (return a year 0.91% against 0.38%).
- Against the market: long side 0.14% a year (Sharpe 0.12), short side 0.18% (Sharpe 0.14; positive = its names lagged the market); long share 45%. Raw: long 1.07%, short -0.68%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 204% | 0.78% | 0.76 | 0.34 |
| mid | -50% | -0.19% | -0.17 | 0.32 |
| high | -54% | -0.20% | -0.18 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SI@2019-11-07 | SI | -0.238% | -62.5% | 314 |
| SNTA@2007-02-06 | MDGL | -0.125% | -32.8% | 501 |
| ELF@2016-09-22 | ELF | 0.112% | 29.4% | 501 |
| SMCI@2007-03-29 | SMCI | 0.108% | 28.4% | 376 |
| NVAX@2004-01-02 | NVAX | 0.105% | 27.6% | 501 |
| TGTX@2013-05-30 | TGTX | 0.090% | 23.7% | 416 |
| CVNA@2017-04-28 | CVNA | 0.088% | 23.0% | 155 |
| SFIX@2017-11-17 | SFIX | 0.083% | 21.9% | 188 |
| EHTH@2006-10-13 | EHTH | 0.083% | 21.7% | 189 |
| RDFN@2017-07-28 | RDFN | 0.079% | 20.8% | 420 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-12-19 | SNTA@2007-02-06 | MDGL | -0.00083 | 268.1% | -0.2233% | -29.5% |  |
| 2023-03-13 | PRVB@2018-07-24 | PRVB | -0.00058 | 259.7% | -0.1501% | -19.8% |  |
| 2022-12-06 | GOSS@2019-02-08 | GOSS | 0.00146 | -74.6% | -0.1090% | -14.4% |  |
| 2022-08-04 | CCXI@2012-02-08 | CCXI | -0.00091 | 109.2% | -0.0997% | -13.2% |  |
| 2023-03-02 | SI@2019-11-07 | SI | 0.00168 | -57.7% | -0.0967% | -12.8% |  |
| 2023-09-26 | ICPT@2012-10-11 | ICPT | 0.00122 | 79.2% | 0.0966% | 12.8% |  |
| 2023-05-03 | IMGN@2004-01-02 | IMGN | -0.00069 | 135.8% | -0.0936% | -12.4% |  |
| 2023-05-05 | FCBP@2004-01-02 | PACW | -0.00105 | 81.7% | -0.0858% | -11.3% |  |
| 2023-09-26 | HSAC@2019-06-21 | IMVT | -0.00087 | 97.0% | -0.0842% | -11.1% |  |
| 2023-08-04 | USM@2004-01-02 | USM | -0.00090 | 92.9% | -0.0837% | -11.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.74 | 0.20 | 0.63 |

## Trials

Trials in this window, every evaluation counted: **2,178**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
