# r2_nw73_stale_news_fade__spread0

Post-hoc: as __spread on ST0 (articles without an earlier article count as fresh).

Family NW, catalogue idea NW73; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.76** |
| Sharpe, gross, unsmoothed | 0.66 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 1.06 / 0.91 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.80 / 0.76 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 100% / 40% / 23% |
| rank IC (1 session ahead), mean | 0.0006 |
| IC information ratio, annualised | 0.38 |
| IC t-stat (Newey-West, 10 lags) | 1.19 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0025 / 1.50 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.17 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.70 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.15 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.70 |
| Sharpe, net, traded one session later | 0.07 |
| Sharpe, net of the cost model ($100M) | -0.57 |
| annual return, net of 5 bps | 0.24% |
| daily turnover | 5.0% |
| cost-model cost a year | 1.79% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.47% / 0.67% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.76 | 0.67 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.66 | 0.61 |
| residual Sharpe after momentum and reversal | 1.06 | 1.08 |
| Sharpe, gross, returns clipped at ±30% | 0.80 | 0.69 |
| rank IC x 100 | 0.06 | 0.05 |
| IC t-stat | 1.19 | 0.98 |
| P&L t-stat, gross, unsmoothed | 2.17 | 2.03 |
| Sharpe, gross, best-net half-life | 0.70 | 0.56 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.15 | 0.08 |
| best-net half-life | 60 | 60 |
| style R² | 0.15 | 0.16 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.76 | **1.06** | 0.03 | -0.29 | 0.10 |
| unsmoothed (h0) | 0.66 | 0.91 | 0.01 | -0.35 | 0.08 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.13 | -0.14 | 0.02 | 0.05 | 0.00 | -0.06 | 0.31 | 0.09 | 0.13 | 0.19 | -0.14 | -0.14 | -0.13 | -0.10 | 0.06 | 0.15 | 0.19 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.43 | 0.66 | -6.80% | 9.68% | 76.8% |
| 2 | -0.70 | 0.76 | -2.33% | 4.62% | 36.7% |
| 5 | -0.52 | 0.68 | -1.29% | 2.71% | 21.5% |
| 10 | -0.39 | 0.61 | -0.76% | 1.69% | 13.4% |
| 20 | -0.14 | 0.65 | -0.24% | 1.07% | 8.5% |
| 40 | 0.04 | 0.66 | 0.06% | 0.74% | 5.9% |
| 60 | 0.15 | 0.70 | 0.24% | 0.63% | 5.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.06 | 0.01 | 0.03 | -0.01 | -0.01 | -0.03 | -0.02 | 0.01 | 0.02 | -0.02 | 0.04 | -0.02 | 0.00 | 0.01 | -0.04 | -0.01 | -0.01 | -0.00 | -0.02 | -0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.15 | 1.49 | -0.33 | 1.48 | -0.99 | -0.03 | -0.69 |
| 2013 | 0.03 | 0.47 | -1.44 | 0.13 | -2.68 | 1.59 | 0.96 |
| 2014 | -0.01 | 0.62 | -1.32 | 1.35 | -1.51 | 0.86 | 0.22 |
| 2015 | 0.12 | 0.06 | -1.48 | 0.03 | -2.39 | 0.82 | 0.25 |
| 2016 | -0.09 | 0.08 | -1.37 | -0.29 | -2.51 | -0.64 | -1.26 |
| 2017 | 0.09 | 0.79 | -0.85 | 0.18 | -2.11 | 1.82 | 1.31 |
| 2018 | -0.10 | 0.14 | -1.46 | 0.10 | -2.22 | 0.38 | -0.14 |
| 2019 | -0.08 | 0.52 | -0.87 | 0.49 | -1.47 | 0.09 | -0.43 |
| 2020 | 0.41 | 1.42 | 0.31 | 1.10 | -0.26 | -0.56 | -1.05 |
| 2021 | 0.05 | 1.66 | 0.56 | 1.77 | -0.01 | 2.68 | 2.18 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.76

- Top 1% of name-days: 100% of the gross P&L (40% of the absolute contributions); top 10 names: 23%.
- Returns clipped at ±30%: gross Sharpe 0.80 (return a year 2.52% against 2.54%).
- Against the market: long side 1.48% a year (Sharpe 0.55), short side 1.06% (Sharpe 0.38; positive = its names lagged the market); long share 58%. Raw: long 9.34%, short -6.80%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 20% | 0.51% | 0.27 | 0.22 |
| mid | 49% | 1.25% | 0.57 | 0.30 |
| high | 31% | 0.79% | 0.40 | 0.48 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RETA@2016-05-26 | RETA | 0.196% | 7.7% | 753 |
| ALNY@2004-05-28 | ALNY | 0.146% | 5.8% | 2517 |
| PLUG@2004-01-02 | PLUG | 0.125% | 4.9% | 422 |
| TSRO@2012-06-28 |  | 0.121% | 4.8% | 1284 |
| HTI@2004-11-01 | HALO | 0.114% | 4.5% | 2495 |
| BKS@2004-01-02 | BKS | -0.108% | -4.3% | 1634 |
| AIMT@2015-08-06 |  | -0.103% | -4.1% | 848 |
| MYGN@2004-01-02 | MYGN | 0.102% | 4.0% | 2517 |
| CCXI@2012-02-08 | CCXI | -0.102% | -4.0% | 409 |
| NKTR@2004-01-02 | NKTR | 0.094% | 3.7% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00596 | 171.6% | -1.0232% | -4.0% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00941 | 96.0% | -0.9029% | -3.6% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00719 | 121.7% | 0.8750% | 3.4% |  |
| 2019-03-14 | WAGE@2012-05-10 | WAGE | 0.02610 | 30.5% | 0.7968% | 3.1% |  |
| 2015-11-24 | WFR@2004-01-02 | SUNE | -0.02006 | 37.3% | -0.7491% | -3.0% |  |
| 2019-10-15 | RETA@2016-05-26 | RETA | 0.01304 | 57.0% | 0.7433% | 2.9% |  |
| 2012-04-30 | BKS@2004-01-02 | BKS | -0.01411 | 51.7% | -0.7291% | -2.9% |  |
| 2021-08-03 | ARCT@2017-11-16 | ARCT | 0.01051 | 68.1% | 0.7150% | 2.8% |  |
| 2015-12-07 | GMCR@2004-01-02 | GMCR | -0.00972 | 71.9% | -0.6990% | -2.8% |  |
| 2016-03-01 | PTCT@2013-06-20 | PTCT | -0.02122 | -30.5% | 0.6462% | 2.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.66

- Top 1% of name-days: 81% of the gross P&L (15% of the absolute contributions); top 10 names: 0%.
- Returns clipped at ±30%: gross Sharpe 0.76 (return a year 3.34% against 3.13%).
- Against the market: long side 1.87% a year (Sharpe 0.52), short side 1.27% (Sharpe 0.32; positive = its names lagged the market); long share 60%. Raw: long 9.72%, short -6.59%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 6% | 0.20% | 0.07 | 0.21 |
| mid | 50% | 1.56% | 0.49 | 0.29 |
| high | 44% | 1.37% | 0.50 | 0.50 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AIMT@2015-08-06 | AIMT | -0.354% | -11.3% | 56 |
| RETA@2016-05-26 | RETA | 0.295% | 9.4% | 54 |
| ALNY@2004-05-28 | ALNY | 0.250% | 8.0% | 332 |
| F@2004-01-02 | F | -0.172% | -5.5% | 986 |
| GOGO@2013-06-21 | GOGO | -0.158% | -5.1% | 252 |
| FB@2012-05-18 | FB | -0.154% | -4.9% | 1160 |
| PLUG@2004-01-02 | PLUG | 0.154% | 4.9% | 81 |
| AMD@2004-01-02 | AMD | 0.152% | 4.9% | 511 |
| MSTR@2004-01-02 | MSTR | 0.141% | 4.5% | 143 |
| ENDP@2004-01-02 | ENDP | -0.141% | -4.5% | 310 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.01980 | 171.6% | -3.3977% | -10.9% |  |
| 2017-12-29 | WATT@2014-03-28 | WATT | 0.03770 | -38.4% | -1.4475% | -4.6% |  |
| 2019-10-15 | RETA@2016-05-26 | RETA | 0.02160 | 57.0% | 1.2309% | 3.9% |  |
| 2021-02-11 | APHA@2018-11-02 | APHA | 0.03342 | -35.8% | -1.1970% | -3.8% |  |
| 2019-01-02 | WATT@2014-03-28 | WATT | 0.06219 | 18.7% | 1.1601% | 3.7% |  |
| 2021-08-03 | ARCT@2017-11-16 | ARCT | 0.01628 | 68.1% | 1.1083% | 3.5% |  |
| 2015-12-01 | BLOX@2012-04-20 | BLOX | -0.04993 | 22.0% | -1.0988% | -3.5% |  |
| 2012-08-03 | NITE@2004-01-02 | KCG | -0.01919 | 57.0% | -1.0932% | -3.5% |  |
| 2016-11-04 | MDCA@2004-01-02 | MDCA | 0.01818 | -59.5% | -1.0821% | -3.5% |  |
| 2020-12-10 | SGMO@2004-01-02 | SGMO | -0.02035 | 53.0% | -1.0783% | -3.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.02 | 0.11 | 0.06 |

## Trials

Trials in this window, every evaluation counted: **84,163**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
