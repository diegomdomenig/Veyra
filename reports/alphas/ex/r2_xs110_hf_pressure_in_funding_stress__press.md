# r2_xs110_hf_pressure_in_funding_stress__press

Hedge-fund holder pressure in funding stress: P = OW46's ORTH(HP[HF, LEV, w]); C = OWC5, log(1 + HF value price-updated to t-1 / 63-session dollar volume) ranked within market-cap deciles; S = mean z (own trailing 252 sessions) of the 21-session change in BAA10Y, VIX and VIX / VIX3M, closes to t-1; (b) pressure term only P (1 + max(S, 0)): trades as P (per-row scaling).

Family XS, catalogue idea XS110; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.96** |
| Sharpe, gross, unsmoothed | 0.96 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.12 / 1.12 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.02 / 1.02 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 54% / 16% / 5% |
| rank IC (1 session ahead), mean | 0.0023 |
| IC information ratio, annualised | 1.04 |
| IC t-stat (Newey-West, 10 lags) | 3.09 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0023 / 3.09 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.80 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.40 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.01 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.01 |
| Sharpe, net, traded one session later | -0.03 |
| Sharpe, net of the cost model ($100M) | -0.58 |
| annual return, net of 5 bps | 0.01% |
| daily turnover | 4.5% |
| cost-model cost a year | 1.79% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.68% / 0.15% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 92% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.85.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.96 | 0.79 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.96 | 0.79 |
| residual Sharpe after momentum and reversal | 1.12 | 1.11 |
| Sharpe, gross, returns clipped at ±30% | 1.02 | 0.84 |
| rank IC x 100 | 0.23 | 0.26 |
| IC t-stat | 3.09 | 2.76 |
| P&L t-stat, gross, unsmoothed | 2.80 | 2.47 |
| Sharpe, gross, best-net half-life | 0.40 | 0.21 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.01 | -0.10 |
| best-net half-life | 60 | 60 |
| style R² | 0.16 | 0.27 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.96 | **1.12** | 0.02 | -0.11 | 0.04 |
| unsmoothed (h0) | 0.96 | 1.12 | 0.02 | -0.11 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.11 | -0.10 | 0.06 | 0.04 | -0.04 | 0.02 | 0.33 | 0.07 | 0.17 | 0.08 | -0.19 | -0.20 | -0.21 | -0.20 | 0.13 | 0.16 | 0.05 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.01 | 0.96 | -2.15% | 3.95% | 31.4% |
| 2 | -0.40 | 0.58 | -0.86% | 1.84% | 14.6% |
| 5 | -0.32 | 0.42 | -0.68% | 1.32% | 10.5% |
| 10 | -0.24 | 0.38 | -0.50% | 1.03% | 8.2% |
| 20 | -0.14 | 0.37 | -0.30% | 0.81% | 6.4% |
| 40 | -0.05 | 0.37 | -0.11% | 0.64% | 5.1% |
| 60 | 0.01 | 0.40 | 0.01% | 0.57% | 4.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.23 | 0.16 | 0.13 | 0.15 | 0.09 | 0.11 | 0.10 | 0.08 | 0.08 | 0.05 | 0.07 | 0.08 | 0.06 | 0.07 | 0.02 | 0.02 | 0.03 | 0.06 | 0.06 | 0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.27 | 1.98 | -1.15 | 1.98 | -1.15 | 0.49 | -0.13 |
| 2013 | -0.26 | -1.54 | -5.15 | -1.54 | -5.15 | 0.02 | -0.59 |
| 2014 | 0.36 | 1.07 | -1.28 | 1.07 | -1.28 | 1.07 | 0.53 |
| 2015 | 0.36 | 0.76 | -0.92 | 0.76 | -0.92 | 1.00 | 0.65 |
| 2016 | 0.31 | 0.60 | -1.03 | 0.60 | -1.03 | -0.34 | -0.79 |
| 2017 | 0.06 | 0.68 | -1.77 | 0.68 | -1.77 | 0.17 | -0.28 |
| 2018 | 0.58 | 1.45 | -0.91 | 1.45 | -0.91 | 1.05 | 0.65 |
| 2019 | 0.25 | 0.51 | -1.55 | 0.51 | -1.55 | -1.13 | -1.59 |
| 2020 | 0.25 | 1.34 | -0.02 | 1.34 | -0.02 | 1.05 | 0.80 |
| 2021 | 0.07 | 2.11 | 0.42 | 2.11 | 0.42 | 0.09 | -0.25 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.96

- Top 1% of name-days: 54% of the gross P&L (16% of the absolute contributions); top 10 names: 5%.
- Returns clipped at ±30%: gross Sharpe 1.02 (return a year 2.10% against 2.05%).
- Against the market: long side 1.40% a year (Sharpe 0.88), short side 0.65% (Sharpe 0.35; positive = its names lagged the market); long share 68%. Raw: long 9.29%, short -7.24%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 27% | 0.56% | 0.45 | 0.37 |
| mid | 38% | 0.78% | 0.63 | 0.33 |
| high | 34% | 0.70% | 0.77 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TRGP@2010-12-07 | TRGP | 0.071% | 3.4% | 2517 |
| OMER@2009-10-08 | OMER | -0.068% | -3.3% | 1732 |
| AXSM@2015-11-19 | AXSM | 0.055% | 2.7% | 685 |
| THC@2004-01-02 | THC | -0.054% | -2.7% | 2472 |
| DXPE@2004-01-02 | DXPE | 0.054% | 2.6% | 2161 |
| ZGNX@2010-11-23 | ZGNX | 0.052% | 2.5% | 1564 |
| SNTA@2007-02-06 | MDGL | 0.051% | 2.5% | 1309 |
| PBYI@2012-10-19 | PBYI | -0.051% | -2.5% | 1941 |
| AXK@2004-01-02 | AXDX | 0.048% | 2.3% | 1292 |
| MXWL@2004-01-02 | MXWL | -0.048% | -2.3% | 901 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00190 | 295.4% | -0.5620% | -2.7% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00217 | 172.2% | 0.3732% | 1.8% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00230 | 151.2% | 0.3484% | 1.7% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00204 | 170.8% | -0.3476% | -1.7% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00125 | 193.5% | -0.2416% | -1.2% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00190 | 121.7% | -0.2312% | -1.1% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00190 | 120.1% | -0.2278% | -1.1% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | -0.00224 | 101.1% | -0.2265% | -1.1% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | 0.00208 | 106.0% | 0.2206% | 1.1% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00221 | 96.0% | -0.2120% | -1.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.15 | 0.26 | 0.35 |

## Trials

Trials in this window, every evaluation counted: **71,773**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
