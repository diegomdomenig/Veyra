# r2_nw8_soft_news_reversal__anaonly_dn_hold21_vsall

Variant c on the down leg: ANAONLY drops (z[k] <= -1), held 21, against every other name at 0.

Family NW, catalogue idea NW8; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.29** |
| Sharpe, gross, unsmoothed | 0.29 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.08 / 0.08 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.43 / 0.43 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 537% / 21% / 12% |
| rank IC (1 session ahead), mean | -0.0021 |
| IC information ratio, annualised | -0.49 |
| IC t-stat (Newey-West, 10 lags) | -1.64 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 91% |
| event IC (scored names only), mean / t-stat | 0.0034 / 1.99 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.89 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.23 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.25 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.74 |
| Sharpe, net, traded one session later | -0.26 |
| Sharpe, net of the cost model ($100M) | -0.65 |
| annual return, net of 5 bps | -0.36% |
| daily turnover | 3.4% |
| cost-model cost a year | 0.98% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.16% / 0.15% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.73.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.29 | 0.25 |
| best-gross half-life | 0 | 20 |
| Sharpe, gross, unsmoothed | 0.29 | 0.25 |
| residual Sharpe after momentum and reversal | 0.08 | 0.16 |
| Sharpe, gross, returns clipped at ±30% | 0.43 | 0.39 |
| rank IC x 100 | -0.21 | 0.04 |
| IC t-stat | -1.64 | 0.37 |
| P&L t-stat, gross, unsmoothed | 0.89 | 0.82 |
| Sharpe, gross, best-net half-life | 0.23 | 0.22 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.25 | -0.13 |
| best-net half-life | 60 | 60 |
| style R² | 0.34 | 0.52 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.29 | **0.08** | -0.05 | 0.16 | 0.14 |
| unsmoothed (h0) | 0.29 | 0.08 | -0.05 | 0.16 | 0.14 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.17 | 0.19 | -0.17 | 0.03 | -0.08 | 0.21 | -0.43 | -0.02 | -0.22 | -0.05 | 0.21 | 0.24 | 0.26 | 0.30 | -0.15 | 0.34 | -0.61 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.74 | 0.29 | -1.29% | 1.54% | 12.2% |
| 2 | -0.65 | 0.19 | -1.05% | 1.10% | 8.8% |
| 5 | -0.61 | 0.16 | -0.93% | 0.93% | 7.4% |
| 10 | -0.47 | 0.24 | -0.68% | 0.77% | 6.1% |
| 20 | -0.33 | 0.28 | -0.46% | 0.61% | 4.8% |
| 40 | -0.27 | 0.26 | -0.37% | 0.48% | 3.8% |
| 60 | -0.25 | 0.23 | -0.36% | 0.42% | 3.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.21 | -0.22 | -0.22 | -0.16 | -0.15 | -0.17 | -0.20 | -0.24 | -0.25 | -0.25 | -0.22 | -0.22 | -0.22 | -0.23 | -0.19 | -0.16 | -0.20 | -0.17 | -0.15 | -0.17 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.21 | -0.02 | -1.27 | -0.02 | -1.27 | 0.95 | 0.40 |
| 2013 | 0.44 | -1.38 | -2.84 | -1.38 | -2.84 | -0.87 | -1.50 |
| 2014 | -0.04 | 0.67 | -0.34 | 0.67 | -0.34 | -0.87 | -1.34 |
| 2015 | -0.01 | -1.11 | -2.11 | -1.11 | -2.11 | -2.30 | -2.73 |
| 2016 | 0.08 | -0.72 | -1.88 | -0.72 | -1.88 | 1.04 | 0.55 |
| 2017 | -0.64 | 0.16 | -1.10 | 0.16 | -1.10 | -0.63 | -1.17 |
| 2018 | -0.49 | 1.11 | -0.08 | 1.11 | -0.08 | 2.76 | 2.17 |
| 2019 | -0.71 | 0.79 | -0.27 | 0.79 | -0.27 | 2.02 | 1.49 |
| 2020 | -0.12 | 1.70 | 1.05 | 1.70 | 1.05 | 0.47 | 0.12 |
| 2021 | -0.80 | 0.19 | -1.13 | 0.19 | -1.13 | 0.23 | -0.28 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.29

- Top 1% of name-days: 537% of the gross P&L (21% of the absolute contributions); top 10 names: 12%.
- Returns clipped at ±30%: gross Sharpe 0.43 (return a year 0.70% against 0.50%).
- Against the market: long side 0.37% a year (Sharpe 0.19), short side 0.12% (Sharpe 0.13; positive = its names lagged the market); long share 76%. Raw: long 8.24%, short -7.74%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -20% | -0.10% | -0.10 | 0.22 |
| mid | 40% | 0.20% | 0.17 | 0.32 |
| high | 80% | 0.40% | 0.35 | 0.46 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SOLR@2008-07-24 |  | -0.069% | -13.7% | 506 |
| MRO@2004-01-02 | MRO | -0.062% | -12.4% | 2454 |
| SIG@2004-11-16 | SIG | 0.054% | 10.8% | 2517 |
| LL@2007-11-09 | LL | 0.051% | 10.1% | 2075 |
| OIS@2004-01-02 | OIS | -0.050% | -10.0% | 2075 |
| GMCR@2004-01-02 |  | 0.044% | 8.8% | 1068 |
| THC@2004-01-02 | THC | 0.044% | 8.8% | 2472 |
| IMMU@2004-01-02 |  | 0.044% | 8.8% | 926 |
| DSW@2005-06-29 | DBI | 0.043% | 8.6% | 2075 |
| GPRO@2014-06-26 | GPRO | -0.041% | -8.2% | 1244 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-10-06 | SOLR@2008-07-24 | GTAT | 0.00448 | -92.8% | -0.4157% | -8.3% | yes |
| 2015-12-28 | CMRX@2013-04-11 | CMRX | 0.00428 | -81.4% | -0.3484% | -7.0% | yes |
| 2015-12-07 | GMCR@2004-01-02 | GMCR | 0.00453 | 71.9% | 0.3258% | 6.5% |  |
| 2016-09-19 | AVII@2004-01-02 | SRPT | 0.00406 | 73.9% | 0.2997% | 6.0% |  |
| 2017-03-02 | ADPT@2014-06-25 | ADPT | 0.00510 | -57.4% | -0.2928% | -5.8% |  |
| 2019-09-09 | ACAD@2004-05-27 | ACAD | 0.00437 | 63.2% | 0.2765% | 5.5% |  |
| 2015-10-02 | FOLD@2007-05-31 | FOLD | 0.00510 | -53.5% | -0.2730% | -5.4% |  |
| 2018-04-23 | PRTA@2012-12-21 | PRTA | 0.00392 | -68.8% | -0.2695% | -5.4% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | 0.00294 | -84.5% | -0.2483% | -5.0% | yes |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00247 | 99.8% | 0.2460% | 4.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.06 | -0.04 | -0.06 |

## Trials

Trials in this window, every evaluation counted: **65,424**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
