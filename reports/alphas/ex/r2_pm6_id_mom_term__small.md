# r2_pm6_id_mom_term__small

Main, only the less liquid half of the universe.

Family PM, catalogue idea PM6; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.65** |
| Sharpe, gross, unsmoothed | 0.43 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.66 / 0.25 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.66 / 0.43 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -23% / 15% / 18% |
| rank IC (1 session ahead), mean | 0.0033 |
| IC information ratio, annualised | 1.09 |
| IC t-stat (Newey-West, 10 lags) | 3.52 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0049 / 3.50 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.36 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.65 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.46 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.46 |
| Sharpe, net, traded one session later | 0.47 |
| Sharpe, net of the cost model ($100M) | 0.17 |
| annual return, net of 5 bps | 1.41% |
| daily turnover | 2.5% |
| cost-model cost a year | 1.19% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.11% / 0.87% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.65 | 0.36 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.43 | 0.12 |
| residual Sharpe after momentum and reversal | 0.66 | 0.57 |
| Sharpe, gross, returns clipped at ±30% | 0.66 | 0.39 |
| rank IC x 100 | 0.33 | 0.47 |
| IC t-stat | 3.52 | 3.60 |
| P&L t-stat, gross, unsmoothed | 1.36 | 0.36 |
| Sharpe, gross, best-net half-life | 0.65 | 0.36 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.46 | 0.22 |
| best-net half-life | 60 | 60 |
| style R² | 0.69 | 0.74 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.65 | **0.66** | 0.55 | -0.04 | 0.67 |
| unsmoothed (h0) | 0.43 | 0.25 | 0.62 | -0.03 | 0.74 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.14 | 0.02 | -0.01 | 0.03 | -0.14 | 0.79 | 0.06 | 0.32 | 0.13 | -0.28 | -0.34 | -0.14 | -0.26 | 0.15 | 0.69 | 0.49 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.05 | 0.43 | -0.16% | 1.31% | 10.4% |
| 2 | 0.17 | 0.45 | 0.55% | 0.65% | 5.2% |
| 5 | 0.26 | 0.49 | 0.84% | 0.49% | 3.9% |
| 10 | 0.32 | 0.52 | 1.01% | 0.41% | 3.3% |
| 20 | 0.36 | 0.56 | 1.14% | 0.36% | 2.8% |
| 40 | 0.42 | 0.60 | 1.29% | 0.33% | 2.6% |
| 60 | 0.46 | 0.65 | 1.41% | 0.31% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.33 | 0.33 | 0.33 | 0.34 | 0.33 | 0.33 | 0.35 | 0.33 | 0.35 | 0.36 | 0.35 | 0.34 | 0.34 | 0.32 | 0.34 | 0.36 | 0.35 | 0.38 | 0.38 | 0.36 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.18 | 1.54 | 1.30 | 0.69 | 0.08 | 1.54 | 1.30 |
| 2013 | 0.21 | 1.83 | 1.57 | 0.97 | 0.25 | 1.83 | 1.57 |
| 2014 | 0.27 | 0.80 | 0.51 | 0.99 | 0.22 | 0.80 | 0.51 |
| 2015 | 0.85 | 1.43 | 1.27 | 1.74 | 1.34 | 1.43 | 1.27 |
| 2016 | 0.06 | -0.60 | -0.79 | -0.21 | -0.79 | -0.60 | -0.79 |
| 2017 | 0.46 | 1.10 | 0.90 | 1.16 | 0.62 | 1.10 | 0.90 |
| 2018 | 0.87 | 2.12 | 1.92 | 1.90 | 1.40 | 2.12 | 1.92 |
| 2019 | -0.05 | -0.59 | -0.76 | -0.69 | -1.15 | -0.59 | -0.76 |
| 2020 | -0.05 | -0.67 | -0.82 | -1.27 | -1.57 | -0.67 | -0.82 |
| 2021 | 0.49 | 1.38 | 1.20 | 0.80 | 0.27 | 1.38 | 1.20 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.65

- Top 1% of name-days: -23% of the gross P&L (15% of the absolute contributions); top 10 names: 18%.
- Returns clipped at ±30%: gross Sharpe 0.66 (return a year 1.99% against 1.98%).
- Against the market: long side 1.11% a year (Sharpe 0.52), short side 0.87% (Sharpe 0.40; positive = its names lagged the market); long share 56%. Raw: long 8.97%, short -7.00%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 75% | 1.48% | 0.70 | 0.65 |
| mid | 22% | 0.44% | 0.29 | 0.34 |
| high | 3% | 0.06% | 0.37 | 0.01 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TGH@2007-10-10 | TGH | 0.080% | 4.1% | 2517 |
| SCST@2004-01-02 | SAIA | 0.067% | 3.4% | 2517 |
| KRNT@2015-04-02 | KRNT | 0.059% | 3.0% | 609 |
| VET@2013-03-12 | VET | 0.054% | 2.8% | 333 |
| LPSN@2004-01-02 | LPSN | 0.052% | 2.6% | 2517 |
| MGNX@2013-10-10 | MGNX | -0.049% | -2.5% | 1741 |
| OYOG@2004-01-02 | GEOS | 0.049% | 2.5% | 1298 |
| ITMN@2004-01-02 |  | -0.048% | -2.4% | 691 |
| TBK@2014-11-07 | TBK | 0.046% | 2.3% | 755 |
| SNTS@2004-04-01 |  | 0.046% | 2.3% | 376 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00224 | 230.9% | -0.5173% | -2.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00248 | 171.6% | -0.4250% | -2.2% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00275 | 145.0% | 0.3991% | 2.0% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00229 | 146.0% | -0.3339% | -1.7% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00155 | 170.8% | -0.2653% | -1.3% |  |
| 2016-01-29 | TMSTw@2014-06-19 | TMST | -0.00307 | 75.0% | -0.2304% | -1.2% |  |
| 2019-09-12 | AAVL@2014-07-31 | ADVM | 0.00412 | -50.3% | -0.2074% | -1.1% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | -0.00241 | 83.0% | -0.1999% | -1.0% |  |
| 2021-01-26 | PRTS@2007-02-09 | PRTS | 0.00390 | 48.2% | 0.1877% | 1.0% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | 0.00241 | 76.3% | 0.1840% | 0.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.43

- Top 1% of name-days: -73% of the gross P&L (13% of the absolute contributions); top 10 names: 33%.
- Returns clipped at ±30%: gross Sharpe 0.43 (return a year 1.40% against 1.40%).
- Against the market: long side 0.77% a year (Sharpe 0.36), short side 0.63% (Sharpe 0.25; positive = its names lagged the market); long share 55%. Raw: long 8.64%, short -7.24%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 82% | 1.15% | 0.51 | 0.66 |
| mid | 18% | 0.25% | 0.15 | 0.34 |
| high | -0% | -0.00% | -0.31 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SCST@2004-01-02 | SAIA | 0.066% | 4.7% | 2393 |
| TGH@2007-10-10 | TGH | 0.065% | 4.6% | 2517 |
| MAXR@2017-10-10 | MAXR | 0.062% | 4.4% | 524 |
| ADPT@2014-06-25 | ADPT | 0.055% | 4.0% | 226 |
| MED@2004-01-02 | MED | 0.055% | 3.9% | 2059 |
| AIMT@2015-08-06 | AIMT | -0.053% | -3.8% | 802 |
| OYOG@2004-01-02 | GEOS | 0.052% | 3.7% | 1298 |
| EDMC@2009-10-02 | EDMC | 0.052% | 3.7% | 147 |
| TROX@2012-06-18 | TROX | 0.052% | 3.7% | 1487 |
| WOR@2004-01-02 | WOR | 0.049% | 3.5% | 2419 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00345 | 171.6% | -0.5921% | -4.2% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00262 | 145.0% | 0.3802% | 2.7% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00246 | 146.0% | -0.3588% | -2.6% |  |
| 2021-01-26 | VIR@2019-10-11 | VIR | -0.00360 | 74.3% | -0.2674% | -1.9% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | -0.00321 | 83.0% | -0.2661% | -1.9% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | -0.00272 | 91.1% | -0.2480% | -1.8% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00120 | 168.1% | -0.2025% | -1.5% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | 0.00230 | -87.3% | -0.2011% | -1.4% | yes |
| 2018-11-27 | GSM@2009-07-30 | GSM | -0.00312 | -62.3% | 0.1940% | 1.4% |  |
| 2013-09-25 | MAKO@2008-02-14 | MAKO | -0.00234 | 82.2% | -0.1924% | -1.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.48 | 0.37 | -1.36 |

## Trials

Trials in this window, every evaluation counted: **4,902**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
