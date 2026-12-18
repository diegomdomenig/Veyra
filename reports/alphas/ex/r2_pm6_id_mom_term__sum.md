# r2_pm6_id_mom_term__sum

Unscaled industry-relative intraday sum, 12-1 (is the vol scaling what matters?).

Family PM, catalogue idea PM6; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.61** |
| Sharpe, gross, unsmoothed | 0.54 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.57 / 0.53 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.62 / 0.54 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -57% / 17% / 8% |
| rank IC (1 session ahead), mean | 0.0072 |
| IC information ratio, annualised | 1.45 |
| IC t-stat (Newey-West, 10 lags) | 4.85 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0072 / 4.85 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.73 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.61 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.46 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.46 |
| Sharpe, net, traded one session later | 0.47 |
| Sharpe, net of the cost model ($100M) | 0.27 |
| annual return, net of 5 bps | 1.86% |
| daily turnover | 2.6% |
| cost-model cost a year | 1.09% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.99% / 1.45% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.61 | 0.27 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.54 | 0.14 |
| residual Sharpe after momentum and reversal | 0.57 | 0.44 |
| Sharpe, gross, returns clipped at ±30% | 0.62 | 0.30 |
| rank IC x 100 | 0.72 | 0.82 |
| IC t-stat | 4.85 | 3.87 |
| P&L t-stat, gross, unsmoothed | 1.73 | 0.44 |
| Sharpe, gross, best-net half-life | 0.61 | 0.27 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.46 | 0.16 |
| best-net half-life | 60 | 60 |
| style R² | 0.80 | 0.79 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.61 | **0.57** | 0.78 | 0.01 | 0.77 |
| unsmoothed (h0) | 0.54 | 0.53 | 0.87 | -0.01 | 0.86 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.12 | 0.07 | 0.02 | -0.03 | -0.10 | 0.85 | -0.01 | 0.42 | 0.15 | -0.33 | -0.36 | -0.18 | -0.28 | 0.24 | 0.80 | 0.42 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.19 | 0.54 | 0.82% | 1.21% | 9.6% |
| 2 | 0.34 | 0.54 | 1.44% | 0.60% | 4.8% |
| 5 | 0.39 | 0.56 | 1.63% | 0.46% | 3.7% |
| 10 | 0.41 | 0.56 | 1.70% | 0.40% | 3.2% |
| 20 | 0.42 | 0.57 | 1.73% | 0.36% | 2.8% |
| 40 | 0.44 | 0.59 | 1.78% | 0.33% | 2.7% |
| 60 | 0.46 | 0.61 | 1.86% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.72 | 0.71 | 0.71 | 0.71 | 0.72 | 0.72 | 0.73 | 0.74 | 0.72 | 0.72 | 0.73 | 0.71 | 0.70 | 0.70 | 0.70 | 0.72 | 0.72 | 0.73 | 0.73 | 0.72 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.68 | 1.43 | 1.24 | 1.13 | 0.68 | 1.43 | 1.24 |
| 2013 | 0.54 | 1.37 | 1.16 | 1.16 | 0.63 | 1.37 | 1.16 |
| 2014 | 0.52 | 1.15 | 0.92 | 1.57 | 1.01 | 1.15 | 0.92 |
| 2015 | 1.66 | 1.37 | 1.25 | 1.50 | 1.21 | 1.37 | 1.25 |
| 2016 | 0.16 | -0.46 | -0.61 | -0.32 | -0.76 | -0.46 | -0.61 |
| 2017 | 0.66 | 1.16 | 0.98 | 1.24 | 0.82 | 1.16 | 0.98 |
| 2018 | 1.39 | 1.08 | 0.92 | 1.36 | 0.99 | 1.08 | 0.92 |
| 2019 | 0.25 | -0.17 | -0.29 | -0.11 | -0.44 | -0.17 | -0.29 |
| 2020 | 0.58 | 0.20 | 0.08 | -0.51 | -0.72 | 0.20 | 0.08 |
| 2021 | 0.76 | 0.37 | 0.24 | 0.19 | -0.15 | 0.37 | 0.24 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.61

- Top 1% of name-days: -57% of the gross P&L (17% of the absolute contributions); top 10 names: 8%.
- Returns clipped at ±30%: gross Sharpe 0.62 (return a year 2.44% against 2.44%).
- Against the market: long side 0.99% a year (Sharpe 0.35), short side 1.45% (Sharpe 0.56; positive = its names lagged the market); long share 41%. Raw: long 8.85%, short -6.41%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 41% | 1.00% | 0.61 | 0.37 |
| mid | 51% | 1.25% | 0.66 | 0.34 |
| high | 8% | 0.19% | 0.11 | 0.29 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | -0.079% | -3.3% | 985 |
| MRNA@2018-12-07 | MRNA | -0.076% | -3.1% | 525 |
| IMMU@2004-01-02 |  | 0.062% | 2.6% | 926 |
| ENPH@2012-03-30 | ENPH | 0.062% | 2.5% | 989 |
| ARWR@2004-09-03 | ARWR | 0.062% | 2.5% | 1429 |
| CVNA@2017-04-28 | CVNA | 0.061% | 2.5% | 903 |
| ZONA@2004-01-02 | RPRX | 0.054% | 2.2% | 674 |
| AMC@2013-12-18 | AMC | -0.048% | -2.0% | 1491 |
| WLT@2004-01-02 | WLT | 0.047% | 1.9% | 670 |
| TGH@2007-10-10 | TGH | 0.047% | 1.9% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00186 | 230.9% | -0.4295% | -1.8% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00241 | 145.0% | 0.3490% | 1.4% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00173 | 199.7% | -0.3463% | -1.4% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00179 | 171.6% | -0.3071% | -1.3% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00095 | 295.4% | 0.2797% | 1.1% |  |
| 2021-01-26 | VIR@2019-10-11 | VIR | -0.00371 | 74.3% | -0.2761% | -1.1% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00186 | 140.1% | 0.2603% | 1.1% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00162 | 146.0% | -0.2360% | -1.0% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00083 | 281.1% | 0.2320% | 1.0% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00242 | 95.2% | -0.2302% | -0.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.54

- Top 1% of name-days: -79% of the gross P&L (16% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 0.54 (return a year 2.26% against 2.28%).
- Against the market: long side 0.99% a year (Sharpe 0.38), short side 1.27% (Sharpe 0.46; positive = its names lagged the market); long share 44%. Raw: long 8.86%, short -6.58%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 32% | 0.73% | 0.44 | 0.36 |
| mid | 57% | 1.30% | 0.69 | 0.34 |
| high | 11% | 0.25% | 0.14 | 0.29 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ENPH@2012-03-30 | ENPH | 0.067% | 2.9% | 989 |
| NVAX@2004-01-02 | NVAX | -0.061% | -2.7% | 985 |
| MRNA@2018-12-07 | MRNA | -0.057% | -2.5% | 525 |
| CVNA@2017-04-28 | CVNA | 0.053% | 2.3% | 903 |
| TDSC@2004-01-02 | DDD | -0.049% | -2.2% | 2434 |
| ARIA@2004-01-02 |  | 0.045% | 2.0% | 1257 |
| AEGR@2010-10-22 | AEGR | 0.043% | 1.9% | 817 |
| TROX@2012-06-18 | TROX | 0.043% | 1.9% | 1658 |
| AVII@2004-01-02 | SRPT | -0.042% | -1.8% | 2328 |
| IMMU@2004-01-02 |  | 0.042% | 1.8% | 926 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00220 | 171.6% | -0.3774% | -1.7% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00183 | 168.1% | -0.3072% | -1.4% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00204 | 146.0% | -0.2979% | -1.3% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00146 | 199.7% | -0.2926% | -1.3% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00195 | 145.0% | 0.2827% | 1.2% |  |
| 2021-01-26 | VIR@2019-10-11 | VIR | -0.00313 | 74.3% | -0.2325% | -1.0% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00078 | 281.1% | 0.2185% | 1.0% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00138 | 140.1% | 0.1929% | 0.8% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00191 | 97.6% | -0.1869% | -0.8% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00118 | 151.2% | -0.1788% | -0.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.72 | 0.75 | 0.80 |

## Trials

Trials in this window, every evaluation counted: **4,608**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
