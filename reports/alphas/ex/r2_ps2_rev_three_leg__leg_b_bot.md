# r2_ps2_rev_three_leg__leg_b_bot

Minus the open -> VWAP leg (3 days, close panel, d = t-1) within the less liquid half.

Family PS, catalogue idea PS2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.57** |
| Sharpe, gross, unsmoothed | 0.53 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | -0.27 / -0.16 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.58 / 0.56 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 113% / 13% / -1% |
| rank IC (1 session ahead), mean | -0.0007 |
| IC information ratio, annualised | -0.29 |
| IC t-stat (Newey-West, 10 lags) | -0.81 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0012 / -0.89 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.37 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.47 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.24 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.22 |
| Sharpe, net, traded one session later | -0.32 |
| Sharpe, net of the cost model ($100M) | -2.14 |
| annual return, net of 5 bps | -0.79% |
| daily turnover | 16.4% |
| cost-model cost a year | 8.15% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.22% / 0.31% |
| beta to the equal-weighted market | 0.05 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.57 | 0.50 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.53 | 0.40 |
| residual Sharpe after momentum and reversal | -0.27 | -0.19 |
| Sharpe, gross, returns clipped at ±30% | 0.58 | 0.51 |
| rank IC x 100 | -0.07 | -0.06 |
| IC t-stat | -0.81 | -0.59 |
| P&L t-stat, gross, unsmoothed | 1.37 | 1.15 |
| Sharpe, gross, best-net half-life | 0.47 | 0.44 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.24 | -0.08 |
| best-net half-life | 20 | 20 |
| style R² | 0.50 | 0.59 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.57 | **-0.27** | 0.01 | 0.79 | 0.78 |
| unsmoothed (h0) | 0.53 | -0.16 | 0.02 | 0.64 | 0.63 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.34 | 0.34 | 0.06 | -0.13 | 0.07 | 0.24 | -0.27 | -0.57 | -0.06 | -0.28 | 0.14 | 0.24 | 0.13 | 0.17 | -0.00 | 0.50 | -1.23 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.90 | 0.53 | -8.81% | 10.18% | 80.8% |
| 2 | -1.22 | 0.57 | -4.07% | 5.74% | 45.5% |
| 5 | -0.70 | 0.56 | -2.32% | 3.94% | 31.3% |
| 10 | -0.38 | 0.57 | -1.26% | 2.87% | 22.8% |
| 20 | -0.24 | 0.47 | -0.79% | 2.07% | 16.4% |
| 40 | -0.27 | 0.28 | -0.86% | 1.51% | 12.0% |
| 60 | -0.33 | 0.14 | -1.07% | 1.28% | 10.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.07 | -0.07 | -0.12 | -0.16 | -0.13 | -0.02 | -0.11 | -0.11 | -0.22 | -0.00 | 0.16 | 0.09 | 0.02 | -0.07 | -0.11 | -0.00 | 0.02 | 0.02 | -0.04 | -0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.41 | 2.09 | -1.32 | 3.84 | -2.65 | 1.76 | 0.66 |
| 2013 | 0.01 | 1.16 | -2.80 | 1.36 | -6.02 | -0.65 | -1.97 |
| 2014 | -0.15 | -0.46 | -3.12 | -0.75 | -5.82 | -0.66 | -1.47 |
| 2015 | -0.09 | -0.00 | -2.41 | -0.21 | -4.85 | -0.70 | -1.51 |
| 2016 | -0.52 | -1.15 | -3.62 | -0.91 | -5.57 | 0.43 | -0.43 |
| 2017 | -0.06 | 0.62 | -2.08 | 0.44 | -4.52 | 0.51 | -0.52 |
| 2018 | 0.35 | 1.13 | -1.74 | 2.04 | -3.23 | -0.48 | -1.48 |
| 2019 | -0.55 | -1.43 | -4.01 | -2.21 | -7.12 | 0.83 | -0.14 |
| 2020 | 0.11 | 1.80 | 1.01 | 1.59 | 0.05 | 1.12 | 0.77 |
| 2021 | -0.22 | 0.84 | -0.75 | 0.28 | -2.75 | 1.75 | 1.04 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.57

- Top 1% of name-days: 113% of the gross P&L (13% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe 0.58 (return a year 1.87% against 1.91%).
- Against the market: long side 1.24% a year (Sharpe 0.50), short side 0.68% (Sharpe 0.30; positive = its names lagged the market); long share 65%. Raw: long 9.12%, short -7.20%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 36% | 0.68% | 0.30 | 0.66 |
| mid | 64% | 1.23% | 0.77 | 0.34 |
| high | -0% | -0.00% | -0.02 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CWEI@2004-01-02 |  | -0.073% | -3.8% | 1340 |
| BZH@2004-01-02 | BZH | 0.058% | 3.0% | 2209 |
| BTE@2006-03-27 | BTE | -0.054% | -2.8% | 982 |
| INSM@2004-01-02 | INSM | 0.053% | 2.8% | 2054 |
| CTRN@2005-05-18 | CTRN | -0.051% | -2.7% | 2517 |
| ICPT@2012-10-11 | ICPT | -0.049% | -2.6% | 592 |
| CHRS@2014-11-06 | CHRS | 0.047% | 2.4% | 1490 |
| GCO@2004-01-02 | GCO | 0.046% | 2.4% | 2517 |
| SGMS@2004-01-02 | SGMS | -0.045% | -2.4% | 2340 |
| SPPI@2004-01-02 | SPPI | 0.044% | 2.3% | 1591 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00138 | 281.1% | -0.3867% | -2.0% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00221 | 145.0% | 0.3202% | 1.7% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00294 | 95.1% | -0.2795% | -1.5% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00193 | 119.6% | 0.2306% | 1.2% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00119 | 193.5% | 0.2300% | 1.2% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00201 | 109.7% | 0.2208% | 1.2% |  |
| 2012-10-22 | OSG@2004-01-02 | OSG | 0.00345 | -62.2% | -0.2142% | -1.1% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00181 | 112.4% | -0.2038% | -1.1% |  |
| 2015-08-18 | OMER@2009-10-08 | OMER | 0.00276 | 72.0% | 0.1989% | 1.0% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00116 | 170.8% | 0.1984% | 1.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.53

- Top 1% of name-days: 67% of the gross P&L (12% of the absolute contributions); top 10 names: 12%.
- Returns clipped at ±30%: gross Sharpe 0.56 (return a year 1.61% against 1.62%).
- Against the market: long side 0.95% a year (Sharpe 0.41), short side 0.68% (Sharpe 0.30; positive = its names lagged the market); long share 58%. Raw: long 8.83%, short -7.21%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 53% | 0.86% | 0.41 | 0.66 |
| mid | 47% | 0.76% | 0.50 | 0.34 |
| high | -0% | -0.00% | -0.33 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BZH@2004-01-02 | BZH | 0.057% | 3.5% | 2135 |
| GCO@2004-01-02 | GCO | 0.052% | 3.2% | 2249 |
| CTRN@2005-05-18 | CTRN | -0.050% | -3.1% | 2517 |
| CWEI@2004-01-02 | CWEI | -0.046% | -2.8% | 1187 |
| WATT@2014-03-28 | WATT | 0.044% | 2.7% | 595 |
| ZAGG@2009-11-10 | ZAGG | 0.043% | 2.7% | 1085 |
| KOP@2006-02-01 | KOP | 0.043% | 2.7% | 2517 |
| HOLI@2008-08-01 | HOLI | 0.042% | 2.6% | 2390 |
| WNC@2004-01-02 | WNC | 0.042% | 2.6% | 2517 |
| AMBC@2013-05-01 | AMBC | -0.041% | -2.6% | 1931 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00129 | 230.9% | -0.2975% | -1.8% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00145 | 193.5% | 0.2801% | 1.7% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00191 | 145.0% | 0.2766% | 1.7% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00231 | 109.7% | 0.2532% | 1.6% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00205 | 121.7% | 0.2495% | 1.5% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00128 | 168.1% | 0.2154% | 1.3% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00221 | 95.1% | -0.2102% | -1.3% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00069 | 281.1% | -0.1953% | -1.2% |  |
| 2021-12-27 | BBIO@2019-06-27 | BBIO | 0.00269 | -72.0% | -0.1935% | -1.2% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00163 | 112.4% | -0.1832% | -1.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.15 | -0.06 | -3.85 |

## Trials

Trials in this window, every evaluation counted: **76,288**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
