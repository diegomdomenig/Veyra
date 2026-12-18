# r2_xs18_ea_drift_news_silence__rev_large_hold63

As __rev_large, held flat 63 sessions.

Family XS, catalogue idea XS18; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.82** |
| Sharpe, gross, unsmoothed | 0.66 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.74 / 0.50 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.84 / 0.66 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 1% / 16% / 29% |
| rank IC (1 session ahead), mean | 0.0032 |
| IC information ratio, annualised | 1.36 |
| IC t-stat (Newey-West, 10 lags) | 4.21 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0073 / 5.23 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.04 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.81 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.62 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.61 |
| Sharpe, net, traded one session later | 0.62 |
| Sharpe, net of the cost model ($100M) | 0.60 |
| annual return, net of 5 bps | 1.76% |
| daily turnover | 2.3% |
| cost-model cost a year | 0.36% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.06% / 0.24% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.82 | 0.60 |
| best-gross half-life | 20 | 20 |
| Sharpe, gross, unsmoothed | 0.66 | 0.46 |
| residual Sharpe after momentum and reversal | 0.74 | 0.62 |
| Sharpe, gross, returns clipped at ±30% | 0.84 | 0.60 |
| rank IC x 100 | 0.32 | 0.21 |
| IC t-stat | 4.21 | 2.61 |
| P&L t-stat, gross, unsmoothed | 2.04 | 1.46 |
| Sharpe, gross, best-net half-life | 0.81 | 0.59 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.62 | 0.46 |
| best-net half-life | 40 | 40 |
| style R² | 0.64 | 0.67 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.82 | **0.74** | 0.44 | 0.03 | 0.50 |
| unsmoothed (h0) | 0.66 | 0.50 | 0.45 | 0.04 | 0.48 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.13 | 0.24 | 0.02 | -0.03 | 0.08 | 0.63 | -0.04 | 0.49 | 0.04 | -0.43 | -0.41 | -0.32 | -0.34 | 0.48 | 0.64 | 0.68 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.27 | 0.66 | 0.78% | 0.89% | 7.0% |
| 2 | 0.40 | 0.69 | 1.17% | 0.58% | 4.6% |
| 5 | 0.49 | 0.74 | 1.43% | 0.46% | 3.7% |
| 10 | 0.56 | 0.78 | 1.62% | 0.39% | 3.1% |
| 20 | 0.61 | 0.82 | 1.75% | 0.33% | 2.6% |
| 40 | 0.62 | 0.81 | 1.76% | 0.29% | 2.3% |
| 60 | 0.61 | 0.80 | 1.72% | 0.27% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.32 | 0.32 | 0.31 | 0.32 | 0.32 | 0.32 | 0.33 | 0.33 | 0.32 | 0.33 | 0.32 | 0.29 | 0.29 | 0.28 | 0.27 | 0.29 | 0.31 | 0.31 | 0.31 | 0.31 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.27 | 0.77 | 0.50 | 0.83 | 0.28 | 0.72 | 0.46 |
| 2013 | -0.11 | -0.92 | -1.28 | -0.52 | -1.20 | -1.35 | -1.68 |
| 2014 | 0.38 | 1.05 | 0.72 | 1.29 | 0.59 | 1.05 | 0.74 |
| 2015 | 0.63 | 1.68 | 1.46 | 1.45 | 1.06 | 1.67 | 1.45 |
| 2016 | 0.01 | -1.16 | -1.36 | -1.11 | -1.48 | -1.21 | -1.40 |
| 2017 | 0.52 | 2.66 | 2.38 | 3.12 | 2.55 | 2.53 | 2.28 |
| 2018 | 0.44 | 2.75 | 2.51 | 2.06 | 1.49 | 2.82 | 2.61 |
| 2019 | 0.28 | -0.04 | -0.24 | 0.03 | -0.34 | -0.07 | -0.26 |
| 2020 | 0.07 | 0.67 | 0.54 | 0.26 | 0.03 | 0.83 | 0.70 |
| 2021 | 0.67 | 1.22 | 1.05 | 0.71 | 0.39 | 1.21 | 1.05 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.82

- Top 1% of name-days: 1% of the gross P&L (16% of the absolute contributions); top 10 names: 29%.
- Returns clipped at ±30%: gross Sharpe 0.84 (return a year 2.37% against 2.33%).
- Against the market: long side 2.07% a year (Sharpe 0.64), short side 0.26% (Sharpe 0.12; positive = its names lagged the market); long share 89%. Raw: long 9.94%, short -7.60%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 3% | 0.08% | 0.35 | 0.03 |
| mid | 35% | 0.82% | 0.80 | 0.31 |
| high | 61% | 1.43% | 0.62 | 0.66 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FTNT@2009-11-18 | FTNT | 0.137% | 5.9% | 2372 |
| PANW@2012-07-20 | PANW | 0.129% | 5.6% | 2036 |
| NOW@2012-06-29 | NOW | 0.115% | 5.0% | 2118 |
| HUBS@2014-10-09 | HUBS | 0.106% | 4.6% | 975 |
| NFLX@2004-01-02 | NFLX | 0.096% | 4.1% | 2517 |
| VEEV@2013-10-16 | VEEV | 0.092% | 4.0% | 1784 |
| EPAM@2012-02-08 | EPAM | 0.077% | 3.3% | 1674 |
| CSC@2004-01-02 |  | -0.074% | -3.2% | 1340 |
| ADSK@2004-01-02 | ADSK | -0.069% | -3.0% | 2517 |
| DXCM@2005-04-14 | DXCM | 0.068% | 2.9% | 1978 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00513 | 98.0% | 0.5028% | 2.2% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.00465 | 68.6% | -0.3188% | -1.4% |  |
| 2020-03-18 | ESNT@2013-10-31 | ESNT | 0.00630 | -42.9% | -0.2700% | -1.2% |  |
| 2020-03-19 | ESNT@2013-10-31 | ESNT | 0.00629 | 38.8% | 0.2438% | 1.0% |  |
| 2021-01-29 | NVAX@2004-01-02 | NVAX | 0.00354 | 64.9% | 0.2299% | 1.0% |  |
| 2016-05-25 | CSC@2004-01-02 | CSC | -0.00506 | 42.1% | -0.2129% | -0.9% |  |
| 2018-02-13 | TACX@2004-01-27 | HMNY | -0.00650 | -32.0% | 0.2084% | 0.9% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00210 | 95.2% | -0.2004% | -0.9% |  |
| 2016-02-05 | LNKD@2011-05-19 | LNKD | 0.00450 | -43.6% | -0.1965% | -0.8% |  |
| 2016-06-13 | LNKD@2011-05-19 | LNKD | 0.00409 | 46.6% | 0.1909% | 0.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.66

- Top 1% of name-days: -5% of the gross P&L (15% of the absolute contributions); top 10 names: 51%.
- Returns clipped at ±30%: gross Sharpe 0.66 (return a year 1.93% against 1.92%).
- Against the market: long side 1.75% a year (Sharpe 0.51), short side 0.18% (Sharpe 0.08; positive = its names lagged the market); long share 91%. Raw: long 9.61%, short -7.69%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -2% | -0.04% | -0.14 | 0.03 |
| mid | 50% | 0.96% | 0.90 | 0.31 |
| high | 52% | 1.00% | 0.43 | 0.66 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FTNT@2009-11-18 | FTNT | 0.141% | 7.3% | 2321 |
| PANW@2012-07-20 | PANW | 0.126% | 6.6% | 1979 |
| NOW@2012-06-29 | NOW | 0.119% | 6.2% | 2076 |
| NFLX@2004-01-02 | NFLX | 0.101% | 5.2% | 2454 |
| HUBS@2014-10-09 | HUBS | 0.093% | 4.8% | 957 |
| IMMU@2004-01-02 |  | 0.092% | 4.8% | 286 |
| ULTI@2004-01-02 |  | 0.081% | 4.2% | 1681 |
| SQ@2015-11-19 | SQ | 0.080% | 4.2% | 1102 |
| VEEV@2013-10-16 | VEEV | 0.079% | 4.1% | 1750 |
| ALXN@2004-01-02 |  | 0.076% | 3.9% | 2292 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00736 | 98.0% | 0.7212% | 3.8% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.00589 | 68.6% | -0.4040% | -2.1% |  |
| 2021-01-29 | NVAX@2004-01-02 | NVAX | 0.00440 | 64.9% | 0.2857% | 1.5% |  |
| 2018-02-13 | TACX@2004-01-27 | HMNY | -0.00741 | -32.0% | 0.2375% | 1.2% |  |
| 2015-10-27 | RAD@2004-01-02 | RAD | 0.00546 | 42.6% | 0.2328% | 1.2% |  |
| 2020-03-18 | ESNT@2013-10-31 | ESNT | 0.00543 | -42.9% | -0.2327% | -1.2% |  |
| 2016-06-13 | LNKD@2011-05-19 | LNKD | 0.00456 | 46.6% | 0.2125% | 1.1% |  |
| 2020-03-19 | ESNT@2013-10-31 | ESNT | 0.00541 | 38.8% | 0.2100% | 1.1% |  |
| 2018-06-07 | FIVE@2012-07-19 | FIVE | 0.00945 | 21.9% | 0.2067% | 1.1% |  |
| 2021-12-07 | NVAX@2004-01-02 | NVAX | -0.00701 | 28.9% | -0.2025% | -1.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.16 | 0.32 | 0.49 |

## Trials

Trials in this window, every evaluation counted: **28,226**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
