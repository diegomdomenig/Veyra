# r2_xs19_ea_drift_short_response__addflip_rev

As __addflip with S from revenue_sue only.

Family XS, catalogue idea XS19; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.78** |
| Sharpe, gross, unsmoothed | 0.58 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.65 / 0.40 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.85 / 0.63 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -3% / 14% / -3% |
| rank IC (1 session ahead), mean | 0.0025 |
| IC information ratio, annualised | 1.44 |
| IC t-stat (Newey-West, 10 lags) | 4.45 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0047 / 4.01 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.78 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.73 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.48 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.43 |
| Sharpe, net, traded one session later | 0.48 |
| Sharpe, net of the cost model ($100M) | 0.28 |
| annual return, net of 5 bps | 1.24% |
| daily turnover | 3.0% |
| cost-model cost a year | 0.91% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.95% / -0.09% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.78 | 0.58 |
| best-gross half-life | 20 | 20 |
| Sharpe, gross, unsmoothed | 0.58 | 0.52 |
| residual Sharpe after momentum and reversal | 0.65 | 0.62 |
| Sharpe, gross, returns clipped at ±30% | 0.85 | 0.62 |
| rank IC x 100 | 0.25 | 0.27 |
| IC t-stat | 4.45 | 4.26 |
| P&L t-stat, gross, unsmoothed | 1.78 | 1.64 |
| Sharpe, gross, best-net half-life | 0.73 | 0.54 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.48 | 0.35 |
| best-net half-life | 60 | 60 |
| style R² | 0.65 | 0.67 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.78 | **0.65** | 0.32 | 0.03 | 0.42 |
| unsmoothed (h0) | 0.58 | 0.40 | 0.28 | 0.04 | 0.23 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.06 | 0.26 | 0.06 | -0.09 | 0.14 | 0.60 | -0.07 | 0.51 | 0.01 | -0.42 | -0.39 | -0.32 | -0.31 | 0.53 | 0.65 | 0.39 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.54 | 0.58 | -1.44% | 2.72% | 21.6% |
| 2 | -0.20 | 0.58 | -0.50% | 1.73% | 13.7% |
| 5 | -0.01 | 0.60 | -0.02% | 1.16% | 9.2% |
| 10 | 0.27 | 0.73 | 0.58% | 0.76% | 6.0% |
| 20 | 0.43 | 0.78 | 0.96% | 0.54% | 4.3% |
| 40 | 0.48 | 0.76 | 1.16% | 0.42% | 3.4% |
| 60 | 0.48 | 0.73 | 1.24% | 0.38% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.25 | 0.27 | 0.25 | 0.28 | 0.25 | 0.24 | 0.23 | 0.22 | 0.21 | 0.23 | 0.22 | 0.21 | 0.19 | 0.19 | 0.18 | 0.19 | 0.20 | 0.19 | 0.16 | 0.17 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.00 | 1.05 | 0.53 | 0.75 | -0.54 | 0.68 | 0.30 |
| 2013 | -0.22 | -1.02 | -1.81 | -0.59 | -2.26 | -1.32 | -1.87 |
| 2014 | -0.07 | 2.00 | 1.37 | -0.07 | -1.76 | 1.99 | 1.53 |
| 2015 | 0.48 | 1.34 | 0.99 | 0.93 | -0.16 | 1.55 | 1.28 |
| 2016 | 0.23 | -1.10 | -1.51 | -1.28 | -2.62 | -1.28 | -1.55 |
| 2017 | 0.35 | 3.04 | 2.42 | 3.08 | 1.58 | 2.58 | 2.12 |
| 2018 | 0.50 | 2.07 | 1.64 | 1.58 | 0.27 | 2.28 | 1.99 |
| 2019 | 0.39 | 0.25 | -0.11 | 0.48 | -0.73 | 0.23 | -0.03 |
| 2020 | 0.44 | 1.28 | 1.07 | 1.41 | 0.67 | 1.53 | 1.38 |
| 2021 | 0.37 | 0.08 | -0.17 | -0.48 | -1.29 | -0.07 | -0.24 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.78

- Top 1% of name-days: -3% of the gross P&L (14% of the absolute contributions); top 10 names: -3%.
- Returns clipped at ±30%: gross Sharpe 0.85 (return a year 1.85% against 1.75%).
- Against the market: long side 1.77% a year (Sharpe 1.03), short side -0.04% (Sharpe -0.03; positive = its names lagged the market); long share 102%. Raw: long 9.64%, short -7.90%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 20% | 0.35% | 0.38 | 0.30 |
| mid | 67% | 1.18% | 1.00 | 0.34 |
| high | 12% | 0.22% | 0.18 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.178% | -10.2% | 2203 |
| HUBS@2014-10-09 | HUBS | 0.050% | 2.9% | 1546 |
| VEEV@2013-10-16 | VEEV | 0.047% | 2.7% | 1783 |
| FTNT@2009-11-18 | FTNT | 0.046% | 2.6% | 2371 |
| OMI@2004-01-02 | OMI | -0.041% | -2.4% | 2361 |
| SGMS@2004-01-02 | SGMS | -0.039% | -2.3% | 2517 |
| GOGO@2013-06-21 | GOGO | -0.039% | -2.2% | 1336 |
| FIVN@2014-04-04 | FIVN | 0.037% | 2.1% | 1296 |
| LAD@2004-01-02 | LAD | 0.036% | 2.1% | 2372 |
| LULU@2007-07-30 | LULU | 0.034% | 1.9% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.00522 | 134.8% | -0.7039% | -4.0% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00522 | 92.7% | -0.4837% | -2.8% |  |
| 2021-01-29 | GME@2004-01-02 | GME | -0.00514 | 67.9% | -0.3486% | -2.0% |  |
| 2021-02-02 | GME@2004-01-02 | GME | -0.00506 | -60.0% | 0.3035% | 1.7% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00267 | 103.9% | -0.2772% | -1.6% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00120 | 230.9% | 0.2761% | 1.6% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00281 | 98.0% | 0.2751% | 1.6% |  |
| 2021-01-13 | GME@2004-01-02 | GME | -0.00466 | 57.4% | -0.2672% | -1.5% |  |
| 2021-01-22 | GME@2004-01-02 | GME | -0.00517 | 51.1% | -0.2640% | -1.5% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00151 | 170.8% | 0.2573% | 1.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.58

- Top 1% of name-days: 40% of the gross P&L (20% of the absolute contributions); top 10 names: 10%.
- Returns clipped at ±30%: gross Sharpe 0.63 (return a year 1.64% against 1.53%).
- Against the market: long side 1.07% a year (Sharpe 0.44), short side 0.48% (Sharpe 0.23; positive = its names lagged the market); long share 69%. Raw: long 8.94%, short -7.41%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 39% | 0.60% | 0.45 | 0.30 |
| mid | 45% | 0.69% | 0.45 | 0.32 |
| high | 16% | 0.24% | 0.14 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.406% | -26.5% | 976 |
| LULU@2007-07-30 | LULU | 0.143% | 9.3% | 1188 |
| RECN@2004-01-02 | RGP | 0.139% | 9.1% | 1110 |
| FDS@2004-01-02 | FDS | 0.098% | 6.4% | 925 |
| ADBE@2004-01-02 | ADBE | 0.095% | 6.2% | 1201 |
| HOME@2016-08-04 | HOME | 0.088% | 5.7% | 302 |
| HELE@2004-01-02 | HELE | 0.088% | 5.7% | 1140 |
| PRGS@2004-01-02 | PRGS | -0.087% | -5.7% | 1200 |
| RAD@2004-01-02 | RAD | 0.084% | 5.5% | 671 |
| PDCO@2004-01-02 | PDCO | -0.083% | -5.4% | 1194 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-13 | GME@2004-01-02 | GME | -0.01809 | 57.4% | -1.0382% | -6.8% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00919 | 92.7% | -0.8522% | -5.6% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00486 | 134.8% | -0.6554% | -4.3% |  |
| 2021-01-22 | GME@2004-01-02 | GME | -0.01036 | 51.1% | -0.5294% | -3.5% |  |
| 2021-01-14 | GME@2004-01-02 | GME | -0.01773 | 27.1% | -0.4806% | -3.1% |  |
| 2012-04-24 | BLI@2004-01-02 | BIG | -0.01867 | -24.1% | 0.4493% | 2.9% |  |
| 2019-07-10 | SGH@2017-05-24 | SGH | -0.01755 | 24.8% | -0.4354% | -2.8% |  |
| 2015-10-27 | RAD@2004-01-02 | RAD | 0.01019 | 42.6% | 0.4342% | 2.8% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00397 | 98.0% | 0.3892% | 2.5% |  |
| 2012-01-18 | APOL@2004-01-02 | APOL | -0.06005 | -6.4% | 0.3819% | 2.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.27 | 0.22 | 0.25 |

## Trials

Trials in this window, every evaluation counted: **35,884**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
