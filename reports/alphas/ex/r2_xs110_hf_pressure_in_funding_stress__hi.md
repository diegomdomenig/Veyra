# r2_xs110_hf_pressure_in_funding_stress__hi

Hedge-fund holder pressure in funding stress: P = OW46's ORTH(HP[HF, LEV, w]); C = OWC5, log(1 + HF value price-updated to t-1 / 63-session dollar volume) ranked within market-cap deciles; S = mean z (own trailing 252 sessions) of the 21-session change in BAA10Y, VIX and VIX / VIX3M, closes to t-1; P on sessions with S > 0 only (stress above its trailing norm).

Family XS, catalogue idea XS110; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.56** |
| Sharpe, gross, unsmoothed | 0.56 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.70 / 0.70 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.65 / 0.65 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 43% / 16% / 5% |
| rank IC (1 session ahead), mean | 0.0029 |
| IC information ratio, annualised | 1.30 |
| IC t-stat (Newey-West, 10 lags) | 2.30 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0029 / 2.30 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.61 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.23 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.16 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.20 |
| Sharpe, net, traded one session later | -0.17 |
| Sharpe, net of the cost model ($100M) | -0.78 |
| annual return, net of 5 bps | -0.34% |
| daily turnover | 4.8% |
| cost-model cost a year | 1.93% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.49% / 0.01% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 33% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.85.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.56 | 0.27 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.56 | 0.27 |
| residual Sharpe after momentum and reversal | 0.70 | 0.53 |
| Sharpe, gross, returns clipped at ±30% | 0.65 | 0.34 |
| rank IC x 100 | 0.29 | 0.21 |
| IC t-stat | 2.30 | 1.33 |
| P&L t-stat, gross, unsmoothed | 1.61 | 0.88 |
| Sharpe, gross, best-net half-life | 0.23 | 0.08 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.16 | -0.21 |
| best-net half-life | 20 | 20 |
| style R² | 0.09 | 0.24 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.56 | **0.70** | 0.01 | -0.07 | 0.03 |
| unsmoothed (h0) | 0.56 | 0.70 | 0.01 | -0.07 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.13 | -0.13 | 0.00 | 0.03 | 0.00 | -0.02 | 0.20 | 0.11 | 0.05 | 0.11 | -0.12 | -0.13 | -0.13 | -0.15 | 0.05 | 0.09 | -0.07 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.20 | 0.56 | -1.72% | 2.43% | 19.3% |
| 2 | -0.58 | 0.31 | -0.94% | 1.30% | 10.3% |
| 5 | -0.55 | 0.10 | -0.96% | 0.98% | 7.8% |
| 10 | -0.48 | 0.04 | -0.90% | 0.79% | 6.2% |
| 20 | -0.16 | 0.23 | -0.34% | 0.61% | 4.8% |
| 40 | -0.27 | 0.05 | -0.60% | 0.47% | 3.7% |
| 60 | -0.21 | 0.09 | -0.48% | 0.42% | 3.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.29 | 0.22 | 0.20 | 0.17 | 0.07 | 0.11 | 0.02 | -0.03 | 0.04 | 0.03 | 0.09 | 0.15 | 0.18 | 0.13 | -0.10 | 0.03 | 0.03 | 0.01 | 0.06 | -0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.47 | 1.40 | -1.39 | 1.40 | -1.39 | -0.27 | -1.01 |
| 2013 | 0.10 | 0.33 | -3.87 | 0.33 | -3.87 | -0.35 | -0.97 |
| 2014 | 0.33 | -0.45 | -2.93 | -0.45 | -2.93 | -0.23 | -0.79 |
| 2015 | 0.74 | 0.80 | -1.09 | 0.80 | -1.09 | 0.39 | -0.03 |
| 2016 | 0.51 | 0.97 | -0.09 | 0.97 | -0.09 | 0.69 | 0.31 |
| 2017 | -0.03 | -0.43 | -2.22 | -0.43 | -2.22 | 0.88 | 0.35 |
| 2018 | 0.86 | 1.93 | -0.57 | 1.93 | -0.57 | 0.57 | 0.07 |
| 2019 | -0.36 | -0.41 | -2.58 | -0.41 | -2.58 | -0.85 | -1.25 |
| 2020 | 0.30 | 1.75 | 0.67 | 1.75 | 0.67 | 0.54 | 0.32 |
| 2021 | -1.02 | -1.20 | -2.56 | -1.20 | -2.56 | 0.14 | -0.23 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.56

- Top 1% of name-days: 43% of the gross P&L (16% of the absolute contributions); top 10 names: 5%.
- Returns clipped at ±30%: gross Sharpe 0.65 (return a year 0.87% against 0.79%).
- Against the market: long side 0.55% a year (Sharpe 0.56), short side 0.24% (Sharpe 0.19; positive = its names lagged the market); long share 69%. Raw: long 4.57%, short -3.77%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 63% | 0.50% | 0.62 | 0.13 |
| mid | 10% | 0.08% | 0.10 | 0.12 |
| high | 27% | 0.21% | 0.35 | 0.11 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PBYI@2012-10-19 | PBYI | -0.051% | -6.5% | 730 |
| ITMN@2004-01-02 |  | -0.044% | -5.5% | 197 |
| GPRE@2006-03-15 | GPRE | 0.042% | 5.3% | 750 |
| TRGP@2010-12-07 | TRGP | 0.033% | 4.2% | 897 |
| HMHC@2013-11-14 | HMHC | 0.032% | 4.1% | 569 |
| HTI@2004-11-01 | HALO | -0.032% | -4.0% | 897 |
| VVI@2004-01-02 | VVI | 0.031% | 4.0% | 897 |
| DXPE@2004-01-02 | DXPE | 0.031% | 3.9% | 839 |
| MPET@2004-01-02 | TELL | -0.030% | -3.8% | 273 |
| AUXL@2004-07-23 |  | 0.029% | 3.7% | 258 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00190 | 295.4% | -0.5620% | -7.1% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00204 | 170.8% | -0.3476% | -4.4% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00190 | 121.7% | -0.2312% | -2.9% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | -0.00224 | 101.1% | -0.2265% | -2.9% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00221 | 96.0% | -0.2120% | -2.7% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00196 | 108.0% | -0.2114% | -2.7% |  |
| 2019-08-05 | GLYC@2014-01-10 | GLYC | -0.00235 | -69.3% | 0.1627% | 2.1% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | 0.00184 | -84.5% | -0.1559% | -2.0% | yes |
| 2018-04-09 | AVXS@2016-02-11 | AVXS | -0.00190 | 81.6% | -0.1549% | -2.0% |  |
| 2020-02-28 | MPET@2004-01-02 | TELL | 0.00296 | -51.0% | -0.1511% | -1.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.37 | 0.24 | 0.41 |

## Trials

Trials in this window, every evaluation counted: **72,004**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
