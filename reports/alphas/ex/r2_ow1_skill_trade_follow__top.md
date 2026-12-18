# r2_ow1_skill_trade_follow__top

13F trades of active filers (10-500 positions) weighted by point-in-time trade skill (SKT: buys minus sells, sector-relative return over the quarter after disclosure); only filers with sk >= 0.8, sum tau (variant c).

Family OW, catalogue idea OW1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.39** |
| Sharpe, gross, unsmoothed | 0.39 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.49 / 0.49 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.41 / 0.41 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 45% / 20% / 40% |
| rank IC (1 session ahead), mean | 0.0013 |
| IC information ratio, annualised | 0.75 |
| IC t-stat (Newey-West, 10 lags) | 2.42 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 2% |
| event IC (scored names only), mean / t-stat | 0.0013 / 2.50 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.28 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.32 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.06 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.23 |
| Sharpe, net, traded one session later | -0.04 |
| Sharpe, net of the cost model ($100M) | -0.55 |
| annual return, net of 5 bps | -0.10% |
| daily turnover | 3.0% |
| cost-model cost a year | 1.22% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.06% / 0.48% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.39 | 0.34 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.39 | 0.34 |
| residual Sharpe after momentum and reversal | 0.49 | 0.42 |
| Sharpe, gross, returns clipped at ±30% | 0.41 | 0.35 |
| rank IC x 100 | 0.13 | 0.07 |
| IC t-stat | 2.42 | 1.35 |
| P&L t-stat, gross, unsmoothed | 1.28 | 1.11 |
| Sharpe, gross, best-net half-life | 0.32 | 0.23 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.06 | -0.12 |
| best-net half-life | 60 | 60 |
| style R² | 0.04 | 0.10 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.39 | **0.49** | -0.01 | -0.06 | 0.02 |
| unsmoothed (h0) | 0.39 | 0.49 | -0.01 | -0.06 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.03 | 0.10 | 0.01 | -0.04 | 0.05 | 0.08 | 0.03 | 0.10 | -0.03 | -0.08 | -0.06 | -0.12 | -0.11 | 0.09 | 0.04 | 0.01 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.23 | 0.39 | -0.40% | 0.83% | 6.6% |
| 2 | -0.20 | 0.32 | -0.35% | 0.65% | 5.2% |
| 5 | -0.16 | 0.32 | -0.27% | 0.57% | 4.5% |
| 10 | -0.16 | 0.28 | -0.27% | 0.51% | 4.1% |
| 20 | -0.20 | 0.23 | -0.33% | 0.46% | 3.6% |
| 40 | -0.14 | 0.26 | -0.23% | 0.41% | 3.2% |
| 60 | -0.06 | 0.32 | -0.10% | 0.38% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.13 | 0.13 | 0.12 | 0.13 | 0.13 | 0.12 | 0.15 | 0.14 | 0.14 | 0.14 | 0.14 | 0.13 | 0.12 | 0.14 | 0.13 | 0.13 | 0.13 | 0.13 | 0.15 | 0.16 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.24 | -0.77 | -1.63 | -0.77 | -1.63 | -0.36 | -0.83 |
| 2013 | 0.02 | 0.47 | -0.24 | 0.47 | -0.24 | -0.82 | -1.22 |
| 2014 | 0.36 | 1.65 | 0.93 | 1.65 | 0.93 | 0.07 | -0.36 |
| 2015 | 0.30 | -0.39 | -1.06 | -0.39 | -1.06 | -0.17 | -0.54 |
| 2016 | 0.35 | -0.77 | -1.42 | -0.77 | -1.42 | 0.15 | -0.24 |
| 2017 | -0.09 | -0.41 | -1.08 | -0.41 | -1.08 | 0.12 | -0.32 |
| 2018 | 0.19 | 1.55 | 0.94 | 1.55 | 0.94 | 2.15 | 1.77 |
| 2019 | 0.27 | 1.24 | 0.70 | 1.24 | 0.70 | 1.83 | 1.48 |
| 2020 | 0.11 | 1.13 | 0.66 | 1.13 | 0.66 | 0.50 | 0.15 |
| 2021 | -0.01 | -0.34 | -0.90 | -0.34 | -0.90 | -0.60 | -0.93 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.39

- Top 1% of name-days: 45% of the gross P&L (20% of the absolute contributions); top 10 names: 40%.
- Returns clipped at ±30%: gross Sharpe 0.41 (return a year 0.67% against 0.68%).
- Against the market: long side 0.18% a year (Sharpe 0.09), short side 0.50% (Sharpe 0.27; positive = its names lagged the market); long share 26%. Raw: long 8.02%, short -7.35%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 2% | 0.01% | 0.01 | 0.34 |
| mid | 81% | 0.55% | 0.49 | 0.37 |
| high | 16% | 0.11% | 0.13 | 0.29 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SM@2004-01-02 | SM | 0.095% | 14.0% | 2307 |
| MGNX@2013-10-10 | MGNX | -0.070% | -10.4% | 1742 |
| RUBI@2014-04-02 | MGNI | 0.065% | 9.7% | 944 |
| HTI@2004-11-01 | HALO | 0.061% | 9.0% | 2517 |
| NNBR@2004-02-06 | NNBR | 0.061% | 9.0% | 1153 |
| OSTK@2004-01-02 | OSTK | 0.058% | 8.5% | 2181 |
| SFIX@2017-11-17 | SFIX | 0.057% | 8.4% | 796 |
| GPRE@2006-03-15 | GPRE | -0.057% | -8.4% | 1869 |
| ZGNX@2010-11-23 | ZGNX | -0.055% | -8.2% | 1574 |
| CUTR@2004-03-31 | CUTR | 0.054% | 7.9% | 1007 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00291 | 172.2% | -0.5005% | -7.4% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00278 | 146.0% | -0.4066% | -6.0% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00286 | 130.4% | -0.3724% | -5.5% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00296 | 110.5% | 0.3276% | 4.8% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | -0.00305 | 92.5% | -0.2819% | -4.2% |  |
| 2019-06-05 | IFRX@2017-11-08 | IFRX | 0.00303 | -91.8% | -0.2782% | -4.1% | yes |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | 0.00263 | 103.9% | 0.2728% | 4.0% |  |
| 2016-06-27 | HTWR@2009-02-25 | HTWR | 0.00283 | 92.8% | 0.2628% | 3.9% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00235 | 108.0% | 0.2542% | 3.8% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | 0.00285 | 87.7% | 0.2496% | 3.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.11 | 0.17 | 0.08 |

## Trials

Trials in this window, every evaluation counted: **15,850**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
