# r2_pr20_semibeta_spread__mc_mm

Minus βM⁻ ⟂ β, exact window centring, monthly formation.

Family PX-R, catalogue idea PR20; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.27** |
| Sharpe, gross, unsmoothed | 0.27 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.48 / 0.48 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.29 / 0.29 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -27% / 12% / -35% |
| rank IC (1 session ahead), mean | 0.0025 |
| IC information ratio, annualised | 0.60 |
| IC t-stat (Newey-West, 10 lags) | 1.94 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0025 / 1.94 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.90 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.22 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.03 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.08 |
| Sharpe, net, traded one session later | -0.04 |
| Sharpe, net of the cost model ($100M) | -0.26 |
| annual return, net of 5 bps | -0.08% |
| daily turnover | 3.2% |
| cost-model cost a year | 1.02% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.08% / 0.63% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.72.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.27 | 0.04 |
| best-gross half-life | 0 | 60 |
| Sharpe, gross, unsmoothed | 0.27 | -0.01 |
| residual Sharpe after momentum and reversal | 0.48 | 0.21 |
| Sharpe, gross, returns clipped at ±30% | 0.29 | 0.13 |
| rank IC x 100 | 0.25 | 0.77 |
| IC t-stat | 1.94 | 4.14 |
| P&L t-stat, gross, unsmoothed | 0.90 | -0.02 |
| Sharpe, gross, best-net half-life | 0.22 | 0.04 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.03 | -0.07 |
| best-net half-life | 5 | 60 |
| style R² | 0.63 | 0.88 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.27 | **0.48** | -0.26 | 0.00 | 0.18 |
| unsmoothed (h0) | 0.27 | 0.48 | -0.26 | 0.00 | 0.18 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | -0.04 | -0.56 | 0.04 | 0.02 | -0.37 | -0.42 | 0.06 | -0.26 | 0.20 | 0.33 | 0.29 | 0.46 | 0.34 | -0.37 | 0.63 | -0.35 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.08 | 0.27 | -0.21% | 0.71% | 5.6% |
| 2 | -0.04 | 0.24 | -0.09% | 0.48% | 3.8% |
| 5 | -0.03 | 0.22 | -0.08% | 0.41% | 3.2% |
| 10 | -0.03 | 0.20 | -0.09% | 0.37% | 2.9% |
| 20 | -0.06 | 0.16 | -0.16% | 0.34% | 2.7% |
| 40 | -0.12 | 0.10 | -0.32% | 0.34% | 2.7% |
| 60 | -0.17 | 0.06 | -0.44% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.25 | 0.25 | 0.26 | 0.24 | 0.24 | 0.25 | 0.25 | 0.26 | 0.27 | 0.26 | 0.28 | 0.27 | 0.27 | 0.28 | 0.28 | 0.28 | 0.29 | 0.29 | 0.29 | 0.29 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.68 | 1.16 | 0.57 | 1.16 | 0.57 | 1.11 | 0.70 |
| 2013 | 0.44 | -0.96 | -1.65 | -0.96 | -1.65 | -1.18 | -1.65 |
| 2014 | 0.22 | 0.26 | -0.21 | 0.26 | -0.21 | 0.34 | 0.02 |
| 2015 | -0.02 | 0.45 | 0.07 | 0.45 | 0.07 | 0.58 | 0.32 |
| 2016 | 0.88 | 2.16 | 1.80 | 2.16 | 1.80 | 2.17 | 1.91 |
| 2017 | 0.33 | 0.28 | -0.19 | 0.28 | -0.19 | 0.24 | -0.09 |
| 2018 | -0.28 | -0.38 | -0.88 | -0.38 | -0.88 | -0.67 | -1.01 |
| 2019 | 0.16 | 0.60 | 0.21 | 0.60 | 0.21 | 0.50 | 0.22 |
| 2020 | -0.72 | -0.95 | -1.17 | -0.95 | -1.17 | -1.16 | -1.32 |
| 2021 | 0.80 | 0.91 | 0.66 | 0.91 | 0.66 | 0.95 | 0.77 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.27

- Top 1% of name-days: -27% of the gross P&L (12% of the absolute contributions); top 10 names: -35%.
- Returns clipped at ±30%: gross Sharpe 0.29 (return a year 0.78% against 0.75%).
- Against the market: long side -0.03% a year (Sharpe -0.02), short side 0.74% (Sharpe 0.42; positive = its names lagged the market); long share -4%. Raw: long 7.84%, short -7.10%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 132% | 0.98% | 0.83 | 0.34 |
| mid | 16% | 0.12% | 0.10 | 0.34 |
| high | -48% | -0.36% | -0.32 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.064% | -8.5% | 2517 |
| AMD@2004-01-02 | AMD | -0.047% | -6.3% | 1532 |
| NVDA@2004-01-02 | NVDA | -0.039% | -5.2% | 2517 |
| SHOP@2015-05-21 | SHOP | -0.037% | -5.0% | 1407 |
| GME@2004-01-02 | GME | 0.037% | 4.9% | 2285 |
| NAV@2004-01-02 |  | -0.037% | -4.9% | 2411 |
| ALNY@2004-05-28 | ALNY | -0.036% | -4.9% | 2517 |
| TRGP@2010-12-07 | TRGP | -0.036% | -4.9% | 2517 |
| NVAX@2004-01-02 | NVAX | 0.033% | 4.5% | 985 |
| ITCI@2014-01-31 | ITCI | -0.032% | -4.3% | 1595 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00085 | 199.7% | 0.1689% | 2.3% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | 0.00188 | 74.6% | 0.1406% | 1.9% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | 0.00159 | 83.0% | 0.1322% | 1.8% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00135 | 95.2% | 0.1282% | 1.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00073 | 171.6% | -0.1261% | -1.7% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | -0.00141 | 85.3% | -0.1206% | -1.6% |  |
| 2019-01-14 | PCG@2004-01-02 | PCG | 0.00205 | -52.4% | -0.1074% | -1.4% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00114 | -92.8% | 0.1056% | 1.4% | yes |
| 2020-04-16 | CODX@2017-07-12 | CODX | 0.00237 | 43.7% | 0.1037% | 1.4% |  |
| 2020-05-13 | CODX@2017-07-12 | CODX | 0.00273 | 37.8% | 0.1032% | 1.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.62 | 0.18 | 0.04 |

## Trials

Trials in this window, every evaluation counted: **10,096**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
