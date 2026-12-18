# r2_xs110_hf_pressure_in_funding_stress__neg_s0

Hedge-fund holder pressure in funding stress: P = OW46's ORTH(HP[HF, LEV, w]); C = OWC5, log(1 + HF value price-updated to t-1 / 63-session dollar volume) ranked within market-cap deciles; S = mean z (own trailing 252 sessions) of the 21-session change in BAA10Y, VIX and VIX / VIX3M, closes to t-1; losing HF holders' pressure (w = 21) on sessions with S > 0 only.

Family XS, catalogue idea XS110; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.34** |
| Sharpe, gross, unsmoothed | 0.34 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.48 / 0.48 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.42 / 0.42 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 20% / 17% / -17% |
| rank IC (1 session ahead), mean | 0.0018 |
| IC information ratio, annualised | 0.65 |
| IC t-stat (Newey-West, 10 lags) | 1.26 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0018 / 1.26 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.99 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.22 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.54 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.68 |
| Sharpe, net, traded one session later | -0.54 |
| Sharpe, net of the cost model ($100M) | -1.00 |
| annual return, net of 5 bps | -1.07% |
| daily turnover | 3.1% |
| cost-model cost a year | 1.29% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.02% / -0.42% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 33% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.70.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.34 | 0.08 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.34 | 0.08 |
| residual Sharpe after momentum and reversal | 0.48 | 0.31 |
| Sharpe, gross, returns clipped at ±30% | 0.42 | 0.14 |
| rank IC x 100 | 0.18 | 0.09 |
| IC t-stat | 1.26 | 0.54 |
| P&L t-stat, gross, unsmoothed | 0.99 | 0.26 |
| Sharpe, gross, best-net half-life | -0.22 | -0.28 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.54 | -0.46 |
| best-net half-life | 60 | 60 |
| style R² | 0.10 | 0.62 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.34 | **0.48** | -0.02 | -0.05 | 0.02 |
| unsmoothed (h0) | 0.34 | 0.48 | -0.02 | -0.05 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.09 | -0.12 | -0.11 | 0.01 | 0.02 | -0.19 | 0.01 | 0.18 | -0.05 | 0.04 | 0.09 | 0.01 | 0.09 | -0.05 | -0.14 | 0.10 | -0.35 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.68 | 0.34 | -2.44% | 2.84% | 22.5% |
| 2 | -0.83 | 0.14 | -1.35% | 1.45% | 11.5% |
| 5 | -0.80 | -0.10 | -1.38% | 1.05% | 8.3% |
| 10 | -0.86 | -0.29 | -1.49% | 0.80% | 6.3% |
| 20 | -0.61 | -0.19 | -1.17% | 0.59% | 4.7% |
| 40 | -0.59 | -0.25 | -1.17% | 0.43% | 3.4% |
| 60 | -0.54 | -0.22 | -1.07% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.18 | 0.01 | 0.09 | 0.15 | 0.06 | 0.16 | 0.14 | 0.15 | 0.04 | -0.03 | -0.01 | 0.10 | 0.15 | 0.15 | -0.02 | 0.09 | 0.13 | 0.11 | 0.18 | 0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.22 | 0.41 | -2.31 | 0.41 | -2.31 | -1.38 | -1.86 |
| 2013 | -0.09 | -0.36 | -4.11 | -0.36 | -4.11 | -0.30 | -0.78 |
| 2014 | 0.45 | 0.48 | -2.33 | 0.48 | -2.33 | -0.57 | -1.02 |
| 2015 | 0.48 | 0.80 | -1.37 | 0.80 | -1.37 | 0.80 | 0.41 |
| 2016 | 0.85 | 0.91 | -0.20 | 0.91 | -0.20 | 1.51 | 1.27 |
| 2017 | -0.21 | -0.42 | -2.52 | -0.42 | -2.52 | -0.33 | -0.60 |
| 2018 | 0.40 | 0.66 | -2.30 | 0.66 | -2.30 | -0.11 | -0.45 |
| 2019 | -0.04 | -0.55 | -2.68 | -0.55 | -2.68 | -1.55 | -1.90 |
| 2020 | -0.03 | 1.43 | -0.10 | 1.43 | -0.10 | 0.72 | 0.46 |
| 2021 | -1.27 | -1.23 | -2.51 | -1.23 | -2.51 | -2.29 | -2.59 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.34

- Top 1% of name-days: 20% of the gross P&L (17% of the absolute contributions); top 10 names: -17%.
- Returns clipped at ±30%: gross Sharpe 0.42 (return a year 0.57% against 0.49%).
- Against the market: long side 0.54% a year (Sharpe 0.54), short side -0.05% (Sharpe -0.03; positive = its names lagged the market); long share 111%. Raw: long 4.72%, short -4.23%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 113% | 0.55% | 0.66 | 0.13 |
| mid | -16% | -0.08% | -0.09 | 0.12 |
| high | 2% | 0.01% | 0.02 | 0.11 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ITMN@2004-01-02 |  | -0.047% | -9.7% | 196 |
| PBYI@2012-10-19 | PBYI | -0.045% | -9.2% | 728 |
| GPRE@2006-03-15 | GPRE | 0.041% | 8.5% | 749 |
| SAGE@2014-07-18 | SAGE | -0.031% | -6.4% | 580 |
| ASPS@2009-08-10 | ASPS | 0.031% | 6.3% | 838 |
| THC@2004-01-02 | THC | -0.030% | -6.3% | 884 |
| PVAC@2016-12-28 | PVAC | 0.029% | 6.0% | 195 |
| EPZM@2013-05-31 | EPZM | -0.029% | -5.9% | 663 |
| VVI@2004-01-02 | VVI | 0.028% | 5.8% | 894 |
| RARX@2016-10-26 |  | -0.028% | -5.8% | 108 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00187 | 295.4% | -0.5520% | -11.4% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00284 | 170.8% | -0.4858% | -10.0% |  |
| 2012-12-11 | TNS@2004-03-16 | TNS | -0.00606 | 42.6% | -0.2578% | -5.3% |  |
| 2020-11-06 | VTUS@2010-12-17 | ASMB | -0.00371 | -69.4% | 0.2576% | 5.3% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00190 | 121.7% | -0.2314% | -4.8% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | -0.00224 | 101.1% | -0.2265% | -4.7% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00201 | 108.0% | -0.2169% | -4.5% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00210 | 96.0% | -0.2019% | -4.2% |  |
| 2018-02-02 | PI@2016-07-21 | PI | -0.00384 | -46.8% | 0.1799% | 3.7% |  |
| 2015-05-20 | AVII@2004-01-02 | SRPT | -0.00281 | 60.2% | -0.1691% | -3.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.36 | 0.03 | 0.31 |

## Trials

Trials in this window, every evaluation counted: **72,774**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
