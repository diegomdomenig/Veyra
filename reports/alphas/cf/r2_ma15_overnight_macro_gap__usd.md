# r2_ma15_overnight_macro_gap__usd

Overnight macro gap: the move a stock's within-industry joint exposures to market-purged DUR, CRD, OIL, GLD and USD imply from today's overnight ETF moves, the part not in its own open: the USD term alone (joint exposure), orthogonal to e_on.

Family MA, catalogue idea MA15; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.31** |
| Sharpe, gross, unsmoothed | -0.31 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.31 / -0.29 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.05 / -0.34 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 143% / 11% / 99% |
| rank IC (1 session ahead), mean | -0.0011 |
| IC information ratio, annualised | -0.36 |
| IC t-stat (Newey-West, 10 lags) | -0.57 |
| years with positive IC | 0% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0011 / -0.57 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.55 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.24 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.99 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.37 |
| Sharpe, net, traded one session later | -0.94 |
| Sharpe, net of the cost model ($100M) | -2.87 |
| annual return, net of 5 bps | -1.85% |
| daily turnover | 16.3% |
| cost-model cost a year | 5.72% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.26% / -0.81% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 84% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.71.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.31 | 0.69 |
| best-gross half-life | 20 | 40 |
| Sharpe, gross, unsmoothed | -0.31 | 0.11 |
| residual Sharpe after momentum and reversal | 0.31 | 0.80 |
| Sharpe, gross, returns clipped at ±30% | 0.05 | 0.54 |
| rank IC x 100 | -0.11 | -0.01 |
| IC t-stat | -0.57 | -0.04 |
| P&L t-stat, gross, unsmoothed | -0.55 | 0.18 |
| Sharpe, gross, best-net half-life | 0.24 | 0.69 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.99 | -0.19 |
| best-net half-life | 40 | 40 |
| style R² | 0.12 | 0.25 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.31 | **0.31** | 0.02 | -0.03 | 0.01 |
| unsmoothed (h0) | -0.31 | -0.29 | -0.02 | -0.02 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | 0.02 | 0.19 | -0.04 | 0.07 | -0.05 | 0.05 | 0.04 | 0.14 | 0.01 | -0.14 | -0.22 | -0.14 | -0.22 | 0.05 | 0.12 | -0.57 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -6.52 | -0.31 | -13.57% | 12.72% | 101.0% |
| 2 | -4.18 | 0.22 | -9.05% | 9.27% | 73.5% |
| 5 | -3.24 | 0.15 | -6.54% | 6.58% | 52.3% |
| 10 | -2.47 | 0.04 | -5.11% | 4.95% | 39.3% |
| 20 | -1.37 | 0.31 | -2.82% | 3.20% | 25.4% |
| 40 | -0.99 | 0.24 | -1.85% | 2.05% | 16.3% |
| 60 | -1.30 | -0.18 | -2.42% | 1.84% | 14.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.11 | -0.03 | -0.12 | 0.48 | 0.12 | 0.02 | -0.21 | 0.25 | 0.05 | -0.06 | 0.39 | -0.15 | 0.49 | -0.08 | -0.32 | 0.19 | -0.09 | 0.13 | 0.23 | -0.18 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -0.09 | 0.39 | -1.14 | -0.44 | -6.44 | 0.26 | -0.51 |
| 2023 | -0.14 | 0.23 | -1.60 | -0.15 | -6.64 | 0.22 | -1.50 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.31

- Top 1% of name-days: 143% of the gross P&L (11% of the absolute contributions); top 10 names: 99%.
- Returns clipped at ±30%: gross Sharpe 0.05 (return a year 0.10% against 0.63%).
- Against the market: long side 1.23% a year (Sharpe 0.73), short side -0.58% (Sharpe -0.34; positive = its names lagged the market); long share 189%. Raw: long 2.14%, short -1.50%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 337% | 2.13% | 1.81 | 0.31 |
| mid | -155% | -0.98% | -0.98 | 0.32 |
| high | -82% | -0.51% | -0.47 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| IMGN@2004-01-02 | IMGN | 0.607% | 96.2% | 210 |
| AAOI@2013-09-26 | AAOI | -0.133% | -21.1% | 82 |
| COIN@2021-04-14 | COIN | -0.123% | -19.4% | 120 |
| VIR@2019-10-11 | VIR | -0.117% | -18.5% | 498 |
| GDRX@2020-09-23 | GDRX | 0.116% | 18.5% | 22 |
| CENX@2004-01-02 | CENX | 0.097% | 15.3% | 480 |
| SI@2019-11-07 | SI | 0.086% | 13.7% | 227 |
| AFRM@2021-01-13 | AFRM | 0.085% | 13.4% | 183 |
| GGI@2004-01-21 | GEO | 0.083% | 13.2% | 270 |
| CATS@2017-04-26 | OTRK | -0.078% | -12.4% | 18 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-05-03 | IMGN@2004-01-02 | IMGN | 0.00809 | 135.8% | 1.0982% | 87.5% |  |
| 2023-07-13 | COIN@2021-04-14 | COIN | -0.01038 | 24.5% | -0.2543% | -20.3% |  |
| 2022-01-20 | PTON@2019-09-26 | PTON | 0.01025 | -23.9% | -0.2453% | -19.5% |  |
| 2023-10-03 | GDRX@2020-09-23 | GDRX | -0.03592 | -5.7% | 0.2060% | 16.4% |  |
| 2023-05-10 | HCAT@2019-07-25 | HCAT | -0.01157 | -17.5% | 0.2023% | 16.1% |  |
| 2022-02-07 | PTON@2019-09-26 | PTON | 0.00700 | 20.9% | 0.1465% | 11.7% |  |
| 2023-11-08 | HOOD@2021-07-29 | HOOD | 0.01002 | -14.3% | -0.1432% | -11.4% |  |
| 2022-02-03 | INFN@2007-06-07 | INFN | -0.04271 | -3.1% | 0.1343% | 10.7% |  |
| 2022-02-03 | EXTR@2004-01-02 | EXTR | 0.03344 | -3.8% | -0.1282% | -10.2% |  |
| 2023-10-17 | METC@2017-02-03 | METC | -0.00444 | 28.8% | -0.1280% | -10.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.31

- Top 1% of name-days: 25% of the gross P&L (9% of the absolute contributions); top 10 names: -15%.
- Returns clipped at ±30%: gross Sharpe -0.34 (return a year -0.66% against -0.59%).
- Against the market: long side 0.66% a year (Sharpe 0.38), short side -1.26% (Sharpe -0.76; positive = its names lagged the market); long share -111%. Raw: long 1.59%, short -2.19%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -106% | 0.63% | 0.71 | 0.31 |
| mid | 91% | -0.54% | -0.57 | 0.32 |
| high | 114% | -0.68% | -0.63 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BAND@2017-11-10 | BAND | 0.120% | -20.2% | 501 |
| SI@2019-11-07 | SI | 0.118% | -19.9% | 227 |
| CF@2005-08-11 | CF | 0.093% | -15.7% | 501 |
| ZION@2004-01-02 | ZION | -0.084% | 14.2% | 501 |
| CVNA@2017-04-28 | CVNA | -0.079% | 13.3% | 481 |
| TRUP@2014-07-18 | TRUP | -0.074% | 12.5% | 501 |
| BOOM@2004-01-02 | BOOM | -0.073% | 12.3% | 501 |
| DXC@2017-04-03 | DXC | -0.072% | 12.2% | 501 |
| EVBG@2016-09-16 | EVBG | 0.070% | -11.8% | 501 |
| CREE@2004-01-02 | WOLF | 0.069% | -11.7% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-12-08 | MBI@2004-01-02 | MBI | 0.00121 | 81.8% | 0.0988% | -8.4% |  |
| 2023-03-01 | RETA@2016-05-26 | RETA | 0.00050 | 198.9% | 0.0987% | -8.4% |  |
| 2023-03-13 | PRVB@2018-07-24 | PRVB | 0.00034 | 259.7% | 0.0875% | -7.4% |  |
| 2023-12-27 | CYTK@2004-04-29 | CYTK | -0.00101 | 82.5% | -0.0834% | 7.1% |  |
| 2023-08-28 | HE@2004-01-02 | HE | -0.00163 | 44.6% | -0.0727% | 6.2% |  |
| 2022-12-19 | SNTA@2007-02-06 | MDGL | 0.00026 | 268.1% | 0.0700% | -5.9% |  |
| 2022-12-16 | MAXR@2017-10-10 | MAXR | -0.00051 | 124.8% | -0.0641% | 5.4% |  |
| 2023-03-24 | SI@2019-11-07 | SI | 0.00112 | 52.2% | 0.0586% | -5.0% |  |
| 2022-01-19 | ZGNX@2010-11-23 | ZGNX | -0.00085 | 65.7% | -0.0558% | 4.7% |  |
| 2022-02-23 | KOD@2018-10-04 | KOD | 0.00065 | -80.4% | -0.0522% | 4.4% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.18 | -0.20 | -0.34 |

## Trials

Trials in this window, every evaluation counted: **1,744**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
