# r2_xs110_hf_pressure_in_funding_stress__nfci

Hedge-fund holder pressure in funding stress: P = OW46's ORTH(HP[HF, LEV, w]); C = OWC5, log(1 + HF value price-updated to t-1 / 63-session dollar volume) ranked within market-cap deciles; S = mean z (own trailing 252 sessions) of the 21-session change in BAA10Y, VIX and VIX / VIX3M, closes to t-1; (a) with S = z of the first-print NFCI against its trailing 52 prints.

Family XS, catalogue idea XS110; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.98** |
| Sharpe, gross, unsmoothed | 0.98 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.15 / 1.15 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.04 / 1.04 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 57% / 16% / 1% |
| rank IC (1 session ahead), mean | 0.0023 |
| IC information ratio, annualised | 1.03 |
| IC t-stat (Newey-West, 10 lags) | 3.06 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0023 / 3.06 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.82 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.38 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.02 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.98 |
| Sharpe, net, traded one session later | -0.06 |
| Sharpe, net of the cost model ($100M) | -0.60 |
| annual return, net of 5 bps | -0.04% |
| daily turnover | 4.5% |
| cost-model cost a year | 1.73% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.62% / 0.15% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 92% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.85.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.98 | 0.83 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.98 | 0.83 |
| residual Sharpe after momentum and reversal | 1.15 | 1.13 |
| Sharpe, gross, returns clipped at ±30% | 1.04 | 0.87 |
| rank IC x 100 | 0.23 | 0.25 |
| IC t-stat | 3.06 | 2.75 |
| P&L t-stat, gross, unsmoothed | 2.82 | 2.54 |
| Sharpe, gross, best-net half-life | 0.38 | 0.22 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.02 | -0.09 |
| best-net half-life | 60 | 60 |
| style R² | 0.13 | 0.24 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.98 | **1.15** | 0.01 | -0.11 | 0.04 |
| unsmoothed (h0) | 0.98 | 1.15 | 0.01 | -0.11 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.09 | -0.08 | 0.05 | 0.04 | -0.04 | 0.03 | 0.30 | 0.08 | 0.15 | 0.07 | -0.17 | -0.18 | -0.19 | -0.19 | 0.11 | 0.13 | 0.04 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.98 | 0.98 | -2.10% | 3.95% | 31.3% |
| 2 | -0.39 | 0.60 | -0.82% | 1.84% | 14.6% |
| 5 | -0.33 | 0.42 | -0.68% | 1.31% | 10.4% |
| 10 | -0.26 | 0.37 | -0.53% | 1.03% | 8.2% |
| 20 | -0.17 | 0.35 | -0.35% | 0.80% | 6.4% |
| 40 | -0.07 | 0.37 | -0.15% | 0.63% | 5.0% |
| 60 | -0.02 | 0.38 | -0.04% | 0.56% | 4.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.23 | 0.16 | 0.13 | 0.14 | 0.09 | 0.10 | 0.09 | 0.08 | 0.08 | 0.05 | 0.07 | 0.07 | 0.06 | 0.07 | 0.02 | 0.01 | 0.03 | 0.05 | 0.05 | 0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.28 | 1.99 | -1.14 | 1.99 | -1.14 | 0.46 | -0.16 |
| 2013 | -0.26 | -1.54 | -5.15 | -1.54 | -5.15 | 0.02 | -0.59 |
| 2014 | 0.34 | 1.00 | -1.35 | 1.00 | -1.35 | 0.72 | 0.15 |
| 2015 | 0.33 | 0.73 | -0.95 | 0.73 | -0.95 | 0.79 | 0.43 |
| 2016 | 0.34 | 0.68 | -0.94 | 0.68 | -0.94 | -0.10 | -0.53 |
| 2017 | 0.06 | 0.68 | -1.77 | 0.68 | -1.77 | 0.16 | -0.29 |
| 2018 | 0.57 | 1.48 | -0.90 | 1.48 | -0.90 | 1.04 | 0.64 |
| 2019 | 0.30 | 0.63 | -1.42 | 0.63 | -1.42 | -1.25 | -1.71 |
| 2020 | 0.23 | 1.49 | 0.12 | 1.49 | 0.12 | 1.28 | 1.00 |
| 2021 | 0.04 | 2.02 | 0.34 | 2.02 | 0.34 | 0.08 | -0.25 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.98

- Top 1% of name-days: 57% of the gross P&L (16% of the absolute contributions); top 10 names: 1%.
- Returns clipped at ±30%: gross Sharpe 1.04 (return a year 2.15% against 2.10%).
- Against the market: long side 1.43% a year (Sharpe 0.89), short side 0.68% (Sharpe 0.37; positive = its names lagged the market); long share 68%. Raw: long 9.31%, short -7.21%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 27% | 0.56% | 0.45 | 0.37 |
| mid | 38% | 0.80% | 0.65 | 0.33 |
| high | 35% | 0.75% | 0.80 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TRGP@2010-12-07 | TRGP | 0.071% | 3.4% | 2517 |
| OMER@2009-10-08 | OMER | -0.067% | -3.2% | 1742 |
| AXSM@2015-11-19 | AXSM | 0.055% | 2.6% | 685 |
| DXPE@2004-01-02 | DXPE | 0.055% | 2.6% | 2161 |
| THC@2004-01-02 | THC | -0.054% | -2.6% | 2472 |
| ZGNX@2010-11-23 | ZGNX | 0.052% | 2.4% | 1574 |
| SNTA@2007-02-06 | MDGL | 0.051% | 2.4% | 1309 |
| PBYI@2012-10-19 | PBYI | -0.051% | -2.4% | 1941 |
| MXWL@2004-01-02 | MXWL | -0.048% | -2.3% | 901 |
| LCI@2004-01-02 | LCI | -0.047% | -2.2% | 1629 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00190 | 295.4% | -0.5620% | -2.7% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00217 | 172.2% | 0.3732% | 1.8% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00230 | 151.2% | 0.3484% | 1.7% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00204 | 170.8% | -0.3476% | -1.7% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00125 | 193.5% | -0.2416% | -1.2% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00190 | 121.7% | -0.2312% | -1.1% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00190 | 120.1% | -0.2278% | -1.1% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | -0.00219 | 101.1% | -0.2216% | -1.1% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | 0.00208 | 106.0% | 0.2206% | 1.1% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00221 | 96.0% | -0.2120% | -1.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.15 | 0.26 | 0.35 |

## Trials

Trials in this window, every evaluation counted: **71,815**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
