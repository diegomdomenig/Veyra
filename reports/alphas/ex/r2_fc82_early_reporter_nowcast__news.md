# r2_fc82_early_reporter_nowcast__news

The news in the nowcast: the same KNN peers' mean of (clipped revenue_sue minus their previous quarter's, public by their release); while the firm waits for its own release of that quarter (at most 10 sessions after its expected release date); other names neutral; no position on sessions with fewer than 30 live names (FC82 d).

Family FU-C, catalogue idea FC82; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.15** |
| Sharpe, gross, unsmoothed | -0.17 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.31 / 0.01 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.18 / -0.13 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 137% / 41% / 299% |
| rank IC (1 session ahead), mean | -0.0005 |
| IC information ratio, annualised | -0.35 |
| IC t-stat (Newey-West, 10 lags) | -0.88 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0030 / -1.27 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.59 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.15 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.37 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.37 |
| Sharpe, net, traded one session later | -0.50 |
| Sharpe, net of the cost model ($100M) | -2.33 |
| annual return, net of 5 bps | -2.02% |
| daily turnover | 21.2% |
| cost-model cost a year | 14.03% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.02% / -1.18% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 66% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.15 | 0.11 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | -0.17 | -0.09 |
| residual Sharpe after momentum and reversal | 0.31 | 0.19 |
| Sharpe, gross, returns clipped at ±30% | 0.18 | 0.11 |
| rank IC x 100 | -0.05 | -0.10 |
| IC t-stat | -0.88 | -1.54 |
| P&L t-stat, gross, unsmoothed | -0.59 | -0.28 |
| Sharpe, gross, best-net half-life | 0.15 | 0.11 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.37 | -0.37 |
| best-net half-life | 2 | 2 |
| style R² | 0.08 | 0.06 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.15 | **0.31** | -0.03 | -0.27 | 0.03 |
| unsmoothed (h0) | -0.17 | 0.01 | -0.03 | -0.40 | 0.05 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.00 | 0.03 | -0.02 | 0.06 | -0.05 | 0.00 | -0.00 | 0.21 | -0.09 | 0.04 | 0.03 | 0.03 | -0.03 | 0.08 | -0.11 | 0.08 | -0.16 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.85 | -0.17 | -5.73% | 4.40% | 34.9% |
| 2 | -0.37 | 0.15 | -2.02% | 2.67% | 21.2% |
| 5 | -0.70 | -0.09 | -2.45% | 1.93% | 15.3% |
| 10 | -0.81 | -0.17 | -2.11% | 1.44% | 11.4% |
| 20 | -0.65 | -0.23 | -1.45% | 0.68% | 5.4% |
| 40 | -0.59 | -0.23 | -1.29% | 0.53% | 4.2% |
| 60 | -0.50 | -0.17 | -1.11% | 0.48% | 3.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.05 | -0.12 | -0.06 | -0.04 | 0.05 | 0.04 | 0.00 | -0.03 | -0.01 | 0.03 | 0.06 | 0.07 | -0.02 | 0.05 | -0.01 | 0.01 | 0.06 | 0.07 | 0.06 | 0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.39 | -2.69 | -3.34 | -2.83 | -3.65 | -2.69 | -3.34 |
| 2013 | 0.00 | 1.01 | 0.25 | 0.63 | -0.38 | 1.01 | 0.25 |
| 2014 | 0.05 | 1.00 | 0.42 | -0.33 | -1.14 | 1.00 | 0.42 |
| 2015 | 0.05 | -1.35 | -2.03 | -1.17 | -1.93 | -1.35 | -2.03 |
| 2016 | -0.04 | 1.69 | 1.20 | 1.43 | 0.71 | 1.69 | 1.20 |
| 2017 | -0.25 | 0.35 | -0.25 | 0.24 | -0.60 | 0.35 | -0.25 |
| 2018 | 0.00 | 0.12 | -0.52 | 0.68 | -0.16 | 0.12 | -0.52 |
| 2019 | 0.09 | 1.17 | 0.58 | 0.33 | -0.36 | 1.17 | 0.58 |
| 2020 | 0.10 | -1.00 | -1.34 | -1.17 | -1.57 | -1.00 | -1.34 |
| 2021 | -0.22 | 0.80 | 0.41 | 0.68 | 0.10 | 0.80 | 0.41 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.15

- Top 1% of name-days: 137% of the gross P&L (41% of the absolute contributions); top 10 names: 299%.
- Returns clipped at ±30%: gross Sharpe 0.18 (return a year 0.88% against 0.84%).
- Against the market: long side 2.02% a year (Sharpe 0.46), short side -1.18% (Sharpe -0.23; positive = its names lagged the market); long share 242%. Raw: long 7.42%, short -6.58%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -24% | -0.20% | -0.07 | 0.22 |
| mid | 5% | 0.04% | 0.01 | 0.23 |
| high | 119% | 1.00% | 0.32 | 0.28 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.699% | 83.5% | 1245 |
| CONN@2004-01-02 | CONN | 0.570% | 68.1% | 982 |
| PIR@2004-01-02 | PIR | 0.511% | 61.0% | 424 |
| CIEN@2004-01-02 | CIEN | 0.364% | 43.4% | 1477 |
| AHC@2004-01-02 | HES | -0.350% | -41.8% | 996 |
| METH@2004-01-09 | MEI | -0.341% | -40.8% | 1196 |
| CVI@2007-10-23 | CVI | 0.307% | 36.6% | 1239 |
| RAD@2004-01-02 | RAD | 0.274% | 32.8% | 332 |
| NAV@2004-01-02 |  | 0.248% | 29.6% | 1399 |
| MFRM@2011-11-18 | MFRM | 0.217% | 26.0% | 500 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | GES@2004-01-02 | GES | -0.05393 | 124.5% | -6.7131% | -80.3% |  |
| 2021-03-25 | GME@2004-01-02 | GME | 0.06735 | 52.7% | 3.5490% | 42.4% |  |
| 2016-01-11 | SHLM@2004-01-02 | SHLM | -0.11013 | -24.9% | 2.7409% | 32.8% |  |
| 2020-04-17 | AHC@2004-01-02 | HES | -0.16608 | 14.8% | -2.4550% | -29.4% |  |
| 2020-03-19 | GIII@2004-01-02 | GIII | 0.03326 | 69.1% | 2.2988% | 27.5% |  |
| 2021-03-24 | GME@2004-01-02 | GME | 0.06694 | -33.8% | -2.2618% | -27.0% |  |
| 2020-04-17 | CVI@2007-10-23 | CVI | 0.16608 | 13.4% | 2.2186% | 26.5% |  |
| 2020-03-18 | GES@2004-01-02 | GES | -0.04890 | -38.1% | 1.8617% | 22.3% |  |
| 2014-09-18 | RAD@2004-01-02 | RAD | -0.09757 | -18.5% | 1.8075% | 21.6% |  |
| 2016-12-15 | PIR@2004-01-02 | PIR | 0.04726 | 32.3% | 1.5243% | 18.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.17

- Top 1% of name-days: -32% of the gross P&L (28% of the absolute contributions); top 10 names: -30%.
- Returns clipped at ±30%: gross Sharpe -0.13 (return a year -0.79% against -1.16%).
- Against the market: long side 0.89% a year (Sharpe 0.18), short side -2.05% (Sharpe -0.34; positive = its names lagged the market); long share -77%. Raw: long 4.48%, short -5.63%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 56% | -0.64% | -0.17 | 0.20 |
| mid | 67% | -0.78% | -0.16 | 0.21 |
| high | -23% | 0.27% | 0.08 | 0.26 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.619% | -53.4% | 865 |
| METH@2004-01-09 | MEI | -0.444% | 38.3% | 887 |
| CONN@2004-01-02 | CONN | 0.438% | -37.8% | 771 |
| NAV@2004-01-02 |  | 0.416% | -35.9% | 1060 |
| PIR@2004-01-02 | PIR | 0.363% | -31.3% | 260 |
| PVH@2004-01-02 | PVH | -0.345% | 29.7% | 1079 |
| TCS@2013-11-01 | TCS | -0.341% | 29.4% | 21 |
| DLTH@2015-11-20 | DLTH | -0.341% | 29.4% | 128 |
| RH@2012-11-02 | RH | -0.341% | 29.4% | 718 |
| CIEN@2004-01-02 | CIEN | 0.318% | -27.4% | 1098 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | GES@2004-01-02 | GES | -0.07210 | 124.5% | -8.9753% | 77.5% |  |
| 2015-12-11 | TCS@2013-11-01 | TCS | 0.17335 | -19.6% | -3.3983% | 29.4% |  |
| 2020-03-19 | GIII@2004-01-02 | GIII | 0.04359 | 69.1% | 3.0125% | -26.0% |  |
| 2020-03-18 | GES@2004-01-02 | GES | -0.07221 | -38.1% | 2.7493% | -23.8% |  |
| 2016-01-11 | SHLM@2004-01-02 | SHLM | -0.11013 | -24.9% | 2.7409% | -23.7% |  |
| 2020-04-17 | AHC@2004-01-02 | HES | -0.16608 | 14.8% | -2.4550% | 21.2% |  |
| 2020-04-17 | CVI@2007-10-23 | CVI | 0.16608 | 13.4% | 2.2186% | -19.2% |  |
| 2020-03-16 | FIVE@2012-07-19 | FIVE | -0.08465 | -25.3% | 2.1439% | -18.5% |  |
| 2012-09-07 | JVA@2005-05-03 | JVA | -0.08964 | 23.5% | -2.1029% | 18.2% |  |
| 2021-03-08 | GME@2004-01-02 | GME | 0.04870 | 41.2% | 2.0070% | -17.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.03 | -0.12 | -0.04 |

## Trials

Trials in this window, every evaluation counted: **89,735**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
