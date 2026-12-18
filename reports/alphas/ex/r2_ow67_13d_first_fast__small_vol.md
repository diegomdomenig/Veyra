# r2_ow67_13d_first_fast__small_vol

First 13D of a stake (non-index holder, pct >= 5, no pure deal 13D), v = 1 + clip((pct - 5) / 5, 0, 2) held H sessions from the entry row; less liquid half, scale = vol.

Family OW, catalogue idea OW67; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.11** |
| Sharpe, gross, unsmoothed | 0.11 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.16 / 0.16 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.12 / 0.12 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 277% / 51% / -86% |
| rank IC (1 session ahead), mean | 0.0052 |
| IC information ratio, annualised | 0.74 |
| IC t-stat (Newey-West, 10 lags) | 1.69 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 100% |
| event IC (scored names only), mean / t-stat | n/a / n/a |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.34 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.11 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.37 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.37 |
| Sharpe, net, traded one session later | -0.50 |
| Sharpe, net of the cost model ($100M) | -5.38 |
| annual return, net of 5 bps | -2.71% |
| daily turnover | 26.9% |
| cost-model cost a year | 52.75% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.45% / 0.41% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 57% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.11 | 0.11 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.11 | 0.11 |
| residual Sharpe after momentum and reversal | 0.16 | 0.13 |
| Sharpe, gross, returns clipped at ±30% | 0.12 | 0.11 |
| rank IC x 100 | 0.52 | -0.15 |
| IC t-stat | 1.69 | -0.74 |
| P&L t-stat, gross, unsmoothed | 0.34 | 0.33 |
| Sharpe, gross, best-net half-life | 0.11 | 0.11 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.37 | -0.18 |
| best-net half-life | 0 | 0 |
| style R² | 0.01 | 0.02 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.11 | **0.16** | -0.05 | -0.10 | 0.00 |
| unsmoothed (h0) | 0.11 | 0.16 | -0.05 | -0.10 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.03 | 0.03 | 0.01 | 0.00 | 0.00 | -0.03 | 0.02 | -0.02 | -0.01 | 0.01 | -0.01 | -0.03 | -0.02 | 0.02 | 0.01 | -0.30 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.37 | 0.11 | -2.71% | 3.39% | 26.9% |
| 2 | -0.71 | -0.36 | -5.25% | 2.42% | 19.2% |
| 5 | -0.79 | -0.52 | -5.46% | 1.63% | 12.9% |
| 10 | -0.99 | -0.74 | -5.27% | 1.08% | 8.5% |
| 20 | -0.97 | -0.72 | -3.76% | 0.70% | 5.6% |
| 40 | -0.91 | -0.66 | -3.00% | 0.57% | 4.5% |
| 60 | -0.86 | -0.61 | -2.64% | 0.52% | 4.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.52 | 0.59 | 0.40 | 0.38 | 0.25 | 0.20 | 0.04 | 0.30 | 0.66 | 0.47 | 0.46 | 0.58 | 0.73 | 0.89 | 0.92 | 0.88 | 0.78 | 0.94 | 0.78 | 0.88 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.18 | -1.37 | -1.84 | -1.37 | -1.84 | -1.37 | -1.84 |
| 2013 | -0.08 | 1.02 | 0.36 | 1.02 | 0.36 | 1.02 | 0.36 |
| 2014 | 1.25 | -1.13 | -1.86 | -1.13 | -1.86 | -1.13 | -1.86 |
| 2015 | 0.65 | 0.61 | -0.03 | 0.61 | -0.03 | 0.61 | -0.03 |
| 2016 | 0.60 | 0.09 | -0.50 | 0.09 | -0.50 | 0.09 | -0.50 |
| 2017 | -0.31 | 0.66 | 0.18 | 0.66 | 0.18 | 0.66 | 0.18 |
| 2018 | -0.88 | 1.44 | 0.83 | 1.44 | 0.83 | 1.44 | 0.83 |
| 2019 | 0.08 | -0.48 | -1.07 | -0.48 | -1.07 | -0.48 | -1.07 |
| 2020 | 0.77 | -0.74 | -1.00 | -0.74 | -1.00 | -0.74 | -1.00 |
| 2021 | 3.49 | 1.24 | 0.82 | 1.24 | 0.82 | 1.24 | 0.82 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.11

- Top 1% of name-days: 277% of the gross P&L (51% of the absolute contributions); top 10 names: -86%.
- Returns clipped at ±30%: gross Sharpe 0.12 (return a year 0.88% against 0.82%).
- Against the market: long side 0.45% a year (Sharpe 0.06), short side 0.41% (Sharpe 0.19; positive = its names lagged the market); long share 52%. Raw: long 5.22%, short -4.40%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -16% | -0.13% | -0.02 | 0.23 |
| mid | 25% | 0.20% | 0.04 | 0.19 |
| high | 91% | 0.74% | 0.52 | 0.16 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PDX@2004-01-02 | MD | -0.920% | -112.5% | 1443 |
| GEF@2004-01-02 | GEF | -0.552% | -67.5% | 1443 |
| BNFT@2013-09-18 | BNFT | -0.496% | -60.6% | 824 |
| CUTR@2004-03-31 | CUTR | 0.462% | 56.5% | 570 |
| KNL@2004-12-14 |  | 0.439% | 53.7% | 1380 |
| MGLN@2004-01-06 | MGLN | -0.431% | -52.7% | 1443 |
| STAY@2013-11-13 |  | 0.423% | 51.7% | 978 |
| CRSP@2016-10-19 | CRSP | 0.404% | 49.4% | 539 |
| GORO@2010-08-30 | GORO | -0.384% | -46.9% | 274 |
| AXON@2015-06-11 | AXON | 0.348% | 42.6% | 126 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-02-20 | PDX@2004-01-02 | MD | 0.30331 | -21.2% | -6.4221% | -78.6% |  |
| 2020-11-16 | GMS@2016-05-26 | GMS | 0.30623 | 17.3% | 5.2916% | 64.8% |  |
| 2020-06-11 | BNFT@2013-09-18 | BNFT | 0.27083 | -19.4% | -5.2498% | -64.3% |  |
| 2017-05-16 | VRTU@2007-08-03 | VRTU | 0.30818 | -15.5% | -4.7843% | -58.6% |  |
| 2020-04-24 | GTT@2013-06-17 | GTT | 0.27339 | 15.3% | 4.1775% | 51.1% |  |
| 2021-02-23 | CDXS@2010-04-22 | CDXS | 0.29959 | -11.6% | -3.4761% | -42.6% |  |
| 2012-08-01 | DRIV@2004-01-02 | DRIV | 0.17093 | -20.1% | -3.4302% | -42.0% |  |
| 2017-03-01 | TRCO@2014-12-05 | TRCO | 0.38846 | 8.3% | 3.2184% | 39.4% |  |
| 2013-04-15 | GORO@2010-08-30 | GORO | 0.27204 | -9.9% | -2.7052% | -33.1% |  |
| 2012-08-22 | CAS@2004-01-02 | CAS | 0.22424 | 11.5% | 2.5704% | 31.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.23 | 0.15 | 0.49 |

## Trials

Trials in this window, every evaluation counted: **54,728**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
