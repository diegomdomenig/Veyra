# r2_fs29_cover_vs_bs_gap__bb_cont

Among known buybackers (the quarter's cash buybacks >= 0.1% of market cap, from the same 10-Q): 1 where the count kept falling after the quarter end (X < -0.1%), 0 where it did not; other names out.

Family FU-S, catalogue idea FS29; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.86** |
| Sharpe, gross, unsmoothed | 0.33 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.91 / 0.37 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.82 / 0.34 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 113% / 12% / 70% |
| rank IC (1 session ahead), mean | -0.0011 |
| IC information ratio, annualised | -0.23 |
| IC t-stat (Newey-West, 10 lags) | -0.69 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 64% |
| event IC (scored names only), mean / t-stat | 0.0081 / 2.49 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.04 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.86 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.47 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.47 |
| Sharpe, net, traded one session later | 0.43 |
| Sharpe, net of the cost model ($100M) | 0.11 |
| annual return, net of 5 bps | 0.79% |
| daily turnover | 3.1% |
| cost-model cost a year | 0.99% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.05% / -0.63% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 11% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.81.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.86 | 0.70 |
| best-gross half-life | 60 | 40 |
| Sharpe, gross, unsmoothed | 0.33 | 0.18 |
| residual Sharpe after momentum and reversal | 0.91 | 0.72 |
| Sharpe, gross, returns clipped at ±30% | 0.82 | 0.70 |
| rank IC x 100 | -0.11 | 0.07 |
| IC t-stat | -0.69 | 0.43 |
| P&L t-stat, gross, unsmoothed | 1.04 | 0.62 |
| Sharpe, gross, best-net half-life | 0.86 | 0.70 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.47 | 0.35 |
| best-net half-life | 60 | 40 |
| style R² | 0.09 | 0.16 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.86 | **0.91** | -0.05 | 0.00 | 0.02 |
| unsmoothed (h0) | 0.33 | 0.37 | -0.05 | -0.00 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | 0.02 | -0.09 | 0.03 | -0.02 | 0.09 | -0.14 | 0.03 | -0.18 | 0.05 | 0.09 | 0.14 | 0.17 | 0.16 | -0.13 | 0.09 | 0.41 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.63 | 0.33 | -1.51% | 2.04% | 16.2% |
| 2 | -0.59 | 0.27 | -1.32% | 1.67% | 13.3% |
| 5 | -0.24 | 0.58 | -0.49% | 1.43% | 11.4% |
| 10 | -0.11 | 0.52 | -0.21% | 0.92% | 7.3% |
| 20 | 0.27 | 0.68 | 0.49% | 0.50% | 4.0% |
| 40 | 0.45 | 0.85 | 0.77% | 0.44% | 3.5% |
| 60 | 0.47 | 0.86 | 0.79% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.11 | -0.04 | -0.04 | -0.10 | -0.08 | -0.03 | -0.04 | -0.02 | 0.01 | 0.02 | -0.02 | -0.05 | -0.11 | -0.12 | -0.12 | -0.08 | -0.09 | 0.02 | -0.02 | -0.07 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.85 | 0.18 | -0.19 | 0.00 | -0.94 | 0.18 | -0.19 |
| 2013 | 0.01 | 2.44 | 2.01 | -0.37 | -1.52 | 2.44 | 2.01 |
| 2014 | 0.10 | 1.22 | 0.78 | 0.07 | -0.98 | 1.22 | 0.78 |
| 2015 | -0.83 | 0.97 | 0.57 | 0.43 | -0.50 | 0.97 | 0.57 |
| 2016 | -0.07 | 2.18 | 1.74 | 0.63 | -0.37 | 2.18 | 1.74 |
| 2017 | 0.25 | -0.69 | -1.12 | -0.45 | -1.50 | -0.69 | -1.12 |
| 2018 | 0.39 | 0.39 | -0.05 | -0.10 | -1.04 | 0.39 | -0.05 |
| 2019 | -0.29 | 1.46 | 1.02 | -0.05 | -1.25 | 1.46 | 1.02 |
| 2020 | -0.16 | 0.00 | -0.36 | 1.04 | 0.25 | 0.00 | -0.36 |
| 2021 | 0.43 | 1.00 | 0.72 | 1.37 | 0.48 | 1.00 | 0.72 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.86

- Top 1% of name-days: 113% of the gross P&L (12% of the absolute contributions); top 10 names: 70%.
- Returns clipped at ±30%: gross Sharpe 0.82 (return a year 1.32% against 1.43%).
- Against the market: long side 2.05% a year (Sharpe 0.93), short side -0.63% (Sharpe -0.34; positive = its names lagged the market); long share 144%. Raw: long 9.92%, short -8.50%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 18% | 0.25% | 0.24 | 0.26 |
| mid | 64% | 0.91% | 0.90 | 0.31 |
| high | 19% | 0.27% | 0.23 | 0.43 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.181% | 12.7% | 1687 |
| AZPN@2004-01-02 | AZPN | 0.117% | 8.2% | 2334 |
| TER@2004-01-02 | TER | 0.098% | 6.9% | 2003 |
| MXIM@2004-01-02 | MXIM | 0.095% | 6.6% | 1560 |
| IDTI@2004-01-02 |  | 0.094% | 6.6% | 1499 |
| AGO@2004-04-23 | AGO | 0.089% | 6.2% | 2176 |
| VRSN@2004-01-02 | VRSN | 0.088% | 6.1% | 2517 |
| AVY@2004-01-02 | AVY | 0.082% | 5.7% | 2384 |
| LOW@2004-01-02 | LOW | 0.081% | 5.7% | 2495 |
| KFY@2004-01-02 | KFY | 0.080% | 5.6% | 1503 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | 0.00282 | 134.8% | 0.3797% | 2.7% |  |
| 2021-01-27 | WRLD@2004-01-02 | WRLD | 0.01013 | 31.5% | 0.3191% | 2.2% |  |
| 2021-01-26 | GME@2004-01-02 | GME | 0.00285 | 92.7% | 0.2640% | 1.9% |  |
| 2021-01-13 | GME@2004-01-02 | GME | 0.00426 | 57.4% | 0.2447% | 1.7% |  |
| 2020-03-09 | FANG@2012-10-12 | FANG | 0.00535 | -44.6% | -0.2386% | -1.7% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00229 | 103.9% | 0.2379% | 1.7% |  |
| 2014-04-21 | CBEY@2005-11-02 | CBEY | 0.00608 | 38.6% | 0.2345% | 1.6% |  |
| 2021-12-27 | BBIO@2019-06-27 | BBIO | -0.00308 | -72.0% | 0.2217% | 1.6% |  |
| 2020-03-09 | GPRE@2006-03-15 | GPRE | 0.00482 | -43.2% | -0.2081% | -1.5% |  |
| 2012-12-20 | NYX@2006-03-08 | NYX | 0.00609 | 34.1% | 0.2076% | 1.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.33

- Top 1% of name-days: 139% of the gross P&L (15% of the absolute contributions); top 10 names: 202%.
- Returns clipped at ±30%: gross Sharpe 0.34 (return a year 0.81% against 0.78%).
- Against the market: long side 2.05% a year (Sharpe 0.72), short side -1.31% (Sharpe -0.50; positive = its names lagged the market); long share 275%. Raw: long 9.96%, short -9.18%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 45% | 0.35% | 0.23 | 0.23 |
| mid | -29% | -0.23% | -0.13 | 0.31 |
| high | 84% | 0.65% | 0.36 | 0.46 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| KFY@2004-01-02 | KFY | 0.366% | 46.9% | 640 |
| PLCE@2004-01-02 | PLCE | 0.196% | 25.1% | 1511 |
| WRLD@2004-01-02 | WRLD | 0.185% | 23.7% | 733 |
| LAKE@2004-01-02 | LAKE | 0.182% | 23.4% | 162 |
| LOW@2004-01-02 | LOW | 0.168% | 21.6% | 1477 |
| BBY@2004-01-02 | BBY | 0.162% | 20.8% | 915 |
| FLEX@2004-01-02 | FLEX | 0.161% | 20.7% | 1475 |
| LRCX@2004-01-02 | LRCX | 0.156% | 20.1% | 1511 |
| TTC@2004-01-02 | TTC | -0.145% | -18.6% | 1347 |
| KMX@2004-01-02 | KMX | 0.143% | 18.4% | 1253 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-10-29 | RHAT@2004-01-02 | RHT | -0.01860 | 45.4% | -0.8443% | -10.8% |  |
| 2020-10-26 | JBL@2004-01-02 | JBL | 0.17148 | -4.5% | -0.7725% | -9.9% |  |
| 2020-10-16 | UBNT@2011-10-14 | UI | 0.20727 | 3.7% | 0.7661% | 9.8% |  |
| 2012-07-27 | DHX@2007-07-18 | DHX | 0.07367 | 9.9% | 0.7263% | 9.3% |  |
| 2013-01-15 | EXPR@2010-05-13 | EXPR | -0.02878 | 23.8% | -0.6836% | -8.8% |  |
| 2015-10-28 | CAB@2004-06-25 | CAB | 0.03896 | 17.5% | 0.6808% | 8.7% |  |
| 2021-02-01 | KFY@2004-01-02 | KFY | 0.10821 | 6.0% | 0.6526% | 8.4% |  |
| 2020-10-22 | GES@2004-01-02 | GES | 0.08759 | 7.3% | 0.6378% | 8.2% |  |
| 2020-10-02 | AGO@2004-04-23 | AGO | 0.03644 | 16.4% | 0.5979% | 7.7% |  |
| 2020-07-15 | ABMD@2004-01-02 | ABMD | 0.12712 | 4.6% | 0.5880% | 7.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.15 | -0.14 | 0.01 |

## Trials

Trials in this window, every evaluation counted: **12,574**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
