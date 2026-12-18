# r2_xs19_ea_drift_short_response__chg

As main with conf from rk(AS - AS_pre): the abnormal short ratio over a .. a+2 minus its mean over a-5 .. a-1 (the response net of the pre-release flow).

Family XS, catalogue idea XS19; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.52** |
| Sharpe, gross, unsmoothed | 0.09 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.32 / -0.22 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.61 / 0.18 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -81% / 15% / 17% |
| rank IC (1 session ahead), mean | 0.0026 |
| IC information ratio, annualised | 1.31 |
| IC t-stat (Newey-West, 10 lags) | 3.80 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0042 / 3.17 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.29 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.52 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.30 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.30 |
| Sharpe, net, traded one session later | 0.31 |
| Sharpe, net of the cost model ($100M) | 0.11 |
| annual return, net of 5 bps | 0.85% |
| daily turnover | 2.9% |
| cost-model cost a year | 0.89% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.43% / 0.03% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.52 | 0.33 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.09 | -0.00 |
| residual Sharpe after momentum and reversal | 0.32 | 0.34 |
| Sharpe, gross, returns clipped at ±30% | 0.61 | 0.39 |
| rank IC x 100 | 0.26 | 0.30 |
| IC t-stat | 3.80 | 3.89 |
| P&L t-stat, gross, unsmoothed | 0.29 | -0.01 |
| Sharpe, gross, best-net half-life | 0.52 | 0.33 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.30 | 0.16 |
| best-net half-life | 60 | 60 |
| style R² | 0.72 | 0.72 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.52 | **0.32** | 0.49 | 0.03 | 0.61 |
| unsmoothed (h0) | 0.09 | -0.22 | 0.44 | 0.04 | 0.38 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.10 | -0.19 | 0.17 | 0.03 | -0.04 | 0.05 | 0.70 | -0.05 | 0.44 | 0.13 | -0.39 | -0.40 | -0.21 | -0.29 | 0.53 | 0.72 | -0.01 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.84 | 0.09 | -2.74% | 2.79% | 22.2% |
| 2 | -0.39 | 0.25 | -1.22% | 1.76% | 14.0% |
| 5 | -0.14 | 0.35 | -0.40% | 1.17% | 9.3% |
| 10 | 0.03 | 0.40 | 0.09% | 0.76% | 6.1% |
| 20 | 0.16 | 0.44 | 0.45% | 0.53% | 4.2% |
| 40 | 0.26 | 0.50 | 0.74% | 0.41% | 3.2% |
| 60 | 0.30 | 0.52 | 0.85% | 0.36% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.26 | 0.26 | 0.26 | 0.31 | 0.31 | 0.30 | 0.28 | 0.30 | 0.27 | 0.28 | 0.27 | 0.26 | 0.24 | 0.23 | 0.25 | 0.26 | 0.26 | 0.24 | 0.29 | 0.28 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.19 | 0.36 | 0.03 | -0.11 | -1.49 | 0.36 | 0.03 |
| 2013 | -0.13 | -0.68 | -1.13 | -1.67 | -3.18 | -0.68 | -1.13 |
| 2014 | 0.27 | 1.62 | 1.15 | 0.13 | -1.42 | 1.62 | 1.15 |
| 2015 | 0.57 | 1.58 | 1.34 | 0.82 | -0.23 | 1.58 | 1.34 |
| 2016 | 0.09 | -1.18 | -1.40 | -1.44 | -2.57 | -1.18 | -1.40 |
| 2017 | 0.73 | 1.37 | 1.09 | 0.98 | -0.11 | 1.37 | 1.09 |
| 2018 | 0.37 | 1.21 | 0.90 | 0.69 | -0.73 | 1.21 | 0.90 |
| 2019 | 0.30 | -0.49 | -0.74 | -0.08 | -1.15 | -0.49 | -0.74 |
| 2020 | 0.12 | 0.89 | 0.76 | 0.57 | 0.08 | 0.89 | 0.76 |
| 2021 | 0.47 | 0.84 | 0.65 | 0.04 | -0.74 | 0.84 | 0.65 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.52

- Top 1% of name-days: -81% of the gross P&L (15% of the absolute contributions); top 10 names: 17%.
- Returns clipped at ±30%: gross Sharpe 0.61 (return a year 1.70% against 1.47%).
- Against the market: long side 1.43% a year (Sharpe 0.76), short side 0.03% (Sharpe 0.02; positive = its names lagged the market); long share 98%. Raw: long 9.30%, short -7.83%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 19% | 0.28% | 0.28 | 0.31 |
| mid | 50% | 0.74% | 0.58 | 0.34 |
| high | 31% | 0.45% | 0.29 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.071% | -4.9% | 2256 |
| DXCM@2005-04-14 | DXCM | 0.053% | 3.6% | 2429 |
| STRP@2013-08-01 |  | -0.052% | -3.6% | 555 |
| ANET@2014-06-06 | ANET | 0.050% | 3.4% | 1609 |
| SQ@2015-11-19 | SQ | 0.050% | 3.4% | 1171 |
| ENPH@2012-03-30 | ENPH | 0.045% | 3.1% | 958 |
| VEEV@2013-10-16 | VEEV | 0.044% | 3.0% | 1783 |
| EPAM@2012-02-08 | EPAM | 0.043% | 2.9% | 2047 |
| COUP@2016-10-06 | COUP | 0.041% | 2.8% | 1022 |
| ETSY@2015-04-16 | ETSY | 0.041% | 2.8% | 1423 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.00461 | 68.6% | -0.3164% | -2.2% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00185 | 151.2% | -0.2801% | -1.9% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00236 | 108.0% | -0.2546% | -1.7% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00073 | 295.4% | -0.2149% | -1.5% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00154 | 134.8% | -0.2077% | -1.4% |  |
| 2014-06-10 | RCPT@2013-05-09 | RCPT | 0.00518 | 36.8% | 0.1904% | 1.3% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00157 | 121.7% | -0.1904% | -1.3% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00206 | 87.7% | -0.1811% | -1.2% |  |
| 2020-12-07 | KODK@2013-11-01 | KODK | -0.00301 | 59.9% | -0.1803% | -1.2% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | -0.00187 | -89.9% | 0.1677% | 1.1% | yes |

### Book at the unsmoothed (h=0), gross Sharpe 0.09

- Top 1% of name-days: -423% of the gross P&L (23% of the absolute contributions); top 10 names: -137%.
- Returns clipped at ±30%: gross Sharpe 0.18 (return a year 0.57% against 0.30%).
- Against the market: long side 1.28% a year (Sharpe 0.47), short side -1.02% (Sharpe -0.39; positive = its names lagged the market); long share 503%. Raw: long 9.17%, short -8.87%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 34% | 0.10% | 0.06 | 0.30 |
| mid | -21% | -0.06% | -0.04 | 0.33 |
| high | 87% | 0.26% | 0.13 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STRP@2013-08-01 | STRP | -0.200% | -66.6% | 200 |
| MU@2004-01-02 | MU | -0.153% | -51.0% | 1202 |
| GME@2004-01-02 | GME | -0.144% | -47.9% | 976 |
| ADBE@2004-01-02 | ADBE | 0.128% | 42.5% | 1201 |
| RECN@2004-01-02 | RGP | -0.120% | -39.8% | 1110 |
| DBRN@2004-01-02 | ASNA | -0.115% | -38.3% | 597 |
| JBL@2004-01-02 | JBL | 0.097% | 32.1% | 1204 |
| THO@2004-01-02 | THO | 0.096% | 32.1% | 1183 |
| BBBY@2004-01-02 | BBBY | -0.092% | -30.5% | 932 |
| SPWH@2014-04-17 | SPWH | 0.092% | 30.5% | 222 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00844 | 151.2% | -1.2755% | -42.5% |  |
| 2021-01-27 | CVM@2004-01-02 | CVM | -0.01041 | 72.5% | -0.7550% | -25.1% |  |
| 2020-01-21 | CVM@2004-01-02 | CVM | 0.02806 | 22.9% | 0.6435% | 21.4% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00673 | 92.7% | -0.6241% | -20.8% |  |
| 2020-01-13 | CVM@2004-01-02 | CVM | 0.02936 | 20.1% | 0.5888% | 19.6% |  |
| 2014-09-29 | TIBX@2004-01-02 | TIBX | -0.02739 | 21.2% | -0.5812% | -19.4% |  |
| 2016-10-18 | RECN@2004-01-02 | RECN | -0.04629 | 11.7% | -0.5423% | -18.1% |  |
| 2015-01-07 | AMBA@2012-10-10 | AMBA | 0.03940 | 13.5% | 0.5305% | 17.7% |  |
| 2012-04-24 | BLI@2004-01-02 | BIG | -0.02106 | -24.1% | 0.5069% | 16.9% |  |
| 2021-10-19 | RIMM@2004-01-02 | BB | -0.03459 | 14.1% | -0.4863% | -16.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.22 | 0.24 | 0.35 |

## Trials

Trials in this window, every evaluation counted: **34,428**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
