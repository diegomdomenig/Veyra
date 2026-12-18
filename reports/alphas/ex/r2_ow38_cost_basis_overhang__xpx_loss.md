# r2_ow38_cost_basis_overhang__xpx_loss

Institutional capital-gains overhang: ACT 13F filers' (10-500 positions) average cost rebuilt from quarterly share changes (13 quarters), share-weighted RP, CGO = 1 - RP / P; __xpx, loss side only.

Family OW, catalogue idea OW38; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.93** |
| Sharpe, gross, unsmoothed | 0.72 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.86 / 0.56 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 1.02 / 0.75 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -95% / 17% / -5% |
| rank IC (1 session ahead), mean | 0.0017 |
| IC information ratio, annualised | 0.48 |
| IC t-stat (Newey-West, 10 lags) | 1.57 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 56% |
| event IC (scored names only), mean / t-stat | 0.0073 / 6.11 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.98 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.93 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.69 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.69 |
| Sharpe, net, traded one session later | 0.70 |
| Sharpe, net of the cost model ($100M) | 0.37 |
| annual return, net of 5 bps | 1.71% |
| daily turnover | 2.6% |
| cost-model cost a year | 1.13% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.48% / 1.81% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.71.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.93 | 0.41 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.72 | 0.26 |
| residual Sharpe after momentum and reversal | 0.86 | 0.56 |
| Sharpe, gross, returns clipped at ±30% | 1.02 | 0.53 |
| rank IC x 100 | 0.17 | 0.49 |
| IC t-stat | 1.57 | 4.53 |
| P&L t-stat, gross, unsmoothed | 1.98 | 0.73 |
| Sharpe, gross, best-net half-life | 0.93 | 0.41 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.69 | 0.28 |
| best-net half-life | 60 | 60 |
| style R² | 0.61 | 0.83 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.93 | **0.86** | 0.25 | -0.01 | 0.22 |
| unsmoothed (h0) | 0.72 | 0.56 | 0.27 | 0.04 | 0.23 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.15 | -0.08 | 0.09 | -0.01 | -0.20 | 0.44 | -0.01 | 0.65 | 0.14 | -0.34 | -0.32 | -0.10 | -0.25 | 0.23 | 0.61 | 0.49 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.11 | 0.72 | 0.29% | 1.27% | 10.1% |
| 2 | 0.36 | 0.71 | 0.91% | 0.64% | 5.1% |
| 5 | 0.44 | 0.72 | 1.11% | 0.48% | 3.8% |
| 10 | 0.51 | 0.77 | 1.30% | 0.41% | 3.2% |
| 20 | 0.60 | 0.84 | 1.50% | 0.36% | 2.9% |
| 40 | 0.66 | 0.90 | 1.64% | 0.34% | 2.7% |
| 60 | 0.69 | 0.93 | 1.71% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.17 | 0.17 | 0.18 | 0.17 | 0.19 | 0.20 | 0.20 | 0.20 | 0.19 | 0.19 | 0.18 | 0.17 | 0.17 | 0.17 | 0.19 | 0.19 | 0.19 | 0.19 | 0.21 | 0.21 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.01 | 0.66 | 0.36 | -0.28 | -1.08 | 0.66 | 0.36 |
| 2013 | 0.03 | -0.00 | -0.32 | 0.21 | -0.56 | -0.00 | -0.32 |
| 2014 | -0.07 | 2.17 | 1.88 | 2.05 | 1.21 | 2.17 | 1.88 |
| 2015 | -0.30 | 2.09 | 1.80 | 1.59 | 0.81 | 2.09 | 1.80 |
| 2016 | 0.15 | -0.04 | -0.24 | 0.45 | -0.07 | -0.04 | -0.24 |
| 2017 | 0.44 | 1.35 | 1.11 | 1.37 | 0.75 | 1.35 | 1.11 |
| 2018 | 0.29 | 0.04 | -0.19 | 0.30 | -0.29 | 0.04 | -0.19 |
| 2019 | 0.46 | 1.09 | 0.84 | 0.75 | 0.11 | 1.09 | 0.84 |
| 2020 | 0.78 | 1.60 | 1.38 | 1.48 | 0.97 | 1.60 | 1.38 |
| 2021 | -0.05 | 0.76 | 0.58 | -0.36 | -0.82 | 0.76 | 0.58 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.93

- Top 1% of name-days: -95% of the gross P&L (17% of the absolute contributions); top 10 names: -5%.
- Returns clipped at ±30%: gross Sharpe 1.02 (return a year 2.44% against 2.29%).
- Against the market: long side 0.48% a year (Sharpe 0.32), short side 1.81% (Sharpe 0.66; positive = its names lagged the market); long share 21%. Raw: long 8.35%, short -6.05%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 23% | 0.52% | 0.41 | 0.39 |
| mid | 50% | 1.15% | 0.89 | 0.34 |
| high | 27% | 0.63% | 0.49 | 0.27 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.066% | 2.9% | 2285 |
| MAXR@2017-10-10 | MAXR | -0.062% | -2.7% | 748 |
| ITMN@2004-01-02 |  | -0.059% | -2.6% | 691 |
| EBIX@2004-01-02 | EBIX | -0.054% | -2.4% | 2517 |
| AXSM@2015-11-19 | AXSM | -0.053% | -2.3% | 695 |
| SM@2004-01-02 | SM | 0.051% | 2.2% | 2307 |
| TGTX@2013-05-30 | TGTX | -0.050% | -2.2% | 1579 |
| ENDP@2004-01-02 | ENDP | 0.046% | 2.0% | 1948 |
| ADNT@2016-10-31 | ADNT | -0.045% | -2.0% | 1048 |
| RLGY@2012-10-11 | RLGY | 0.045% | 2.0% | 1711 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00241 | 170.8% | -0.4108% | -1.8% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00272 | 145.0% | -0.3940% | -1.7% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00190 | 193.5% | -0.3682% | -1.6% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00159 | 199.7% | 0.3182% | 1.4% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00244 | 112.4% | -0.2740% | -1.2% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00096 | 281.1% | 0.2704% | 1.2% |  |
| 2016-06-14 | DPII@2004-01-02 | INFI | -0.00324 | -69.2% | 0.2237% | 1.0% |  |
| 2020-07-21 | OMI@2004-01-02 | OMI | -0.00263 | 81.4% | -0.2140% | -0.9% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00091 | 230.9% | -0.2094% | -0.9% |  |
| 2020-03-19 | NCMI@2007-02-08 | NCMI | -0.00322 | 62.4% | -0.2007% | -0.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.72

- Top 1% of name-days: -149% of the gross P&L (18% of the absolute contributions); top 10 names: 11%.
- Returns clipped at ±30%: gross Sharpe 0.75 (return a year 1.85% against 1.81%).
- Against the market: long side 0.36% a year (Sharpe 0.21), short side 1.45% (Sharpe 0.48; positive = its names lagged the market); long share 20%. Raw: long 8.25%, short -6.43%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 31% | 0.56% | 0.42 | 0.39 |
| mid | 52% | 0.94% | 0.68 | 0.34 |
| high | 17% | 0.31% | 0.22 | 0.27 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MAXR@2017-10-10 | MAXR | -0.067% | -3.7% | 748 |
| ICPT@2012-10-11 | ICPT | 0.060% | 3.3% | 2011 |
| OVAS@2013-04-30 | OVAS | 0.060% | 3.3% | 463 |
| ENDP@2004-01-02 | ENDP | 0.059% | 3.2% | 1948 |
| AXSM@2015-11-19 | AXSM | -0.057% | -3.1% | 695 |
| OCN@2004-01-02 | OCN | 0.054% | 3.0% | 1125 |
| FOSL@2004-01-02 | FOSL | 0.050% | 2.7% | 2053 |
| ZFGN@2014-06-19 | ZFGN | 0.049% | 2.7% | 251 |
| CCXI@2012-02-08 | CCXI | -0.048% | -2.6% | 481 |
| SM@2004-01-02 | SM | 0.046% | 2.6% | 2307 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00226 | 170.8% | -0.3861% | -2.1% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00242 | 145.0% | -0.3505% | -1.9% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00216 | 130.4% | -0.2817% | -1.6% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00261 | 96.0% | -0.2507% | -1.4% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00118 | 199.7% | 0.2347% | 1.3% |  |
| 2020-07-21 | OMI@2004-01-02 | OMI | -0.00270 | 81.4% | -0.2200% | -1.2% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00077 | 281.1% | 0.2152% | 1.2% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00145 | 146.0% | 0.2110% | 1.2% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00070 | 295.4% | 0.2067% | 1.1% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | -0.00243 | 84.4% | -0.2054% | -1.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.19 | 0.17 | 0.28 |

## Trials

Trials in this window, every evaluation counted: **35,744**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
