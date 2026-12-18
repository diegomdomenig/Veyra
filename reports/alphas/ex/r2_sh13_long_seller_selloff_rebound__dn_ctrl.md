# r2_sh13_long_seller_selloff_rebound__dn_ctrl

SH13: a fall that short sellers did not join reverses; raw = dn * max(-A, 0), dn = max(-RR_w / (sigma_63 sqrt w), 0) with RR_w the industry-relative (leave-one-out SIC2) log return over w sessions, A = mean over the same w sessions of the abnormal FINRA short ratio a = Z_63(q*) (as SH12); 0 where RR_w >= 0 or A >= 0; FINRA files and bars through t-1; Control: dn alone (w = 3; the fall reversal with no short flow, 0 where RR_3 >= 0, z transform), on the same names as the main.

Family SH, catalogue idea SH13; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.87** |
| Sharpe, gross, unsmoothed | 0.80 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.42 / 0.28 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.89 / 0.83 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 119% / 15% / -2% |
| rank IC (1 session ahead), mean | -0.0003 |
| IC information ratio, annualised | -0.08 |
| IC t-stat (Newey-West, 10 lags) | -0.21 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 50% |
| event IC (scored names only), mean / t-stat | -0.0011 / -1.01 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.09 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.70 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.03 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.63 |
| Sharpe, net, traded one session later | -0.17 |
| Sharpe, net of the cost model ($100M) | -1.10 |
| annual return, net of 5 bps | -0.12% |
| daily turnover | 20.1% |
| cost-model cost a year | 6.60% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.75% / 0.94% |
| beta to the equal-weighted market | 0.07 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.87 | 0.71 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.80 | 0.63 |
| residual Sharpe after momentum and reversal | 0.42 | 0.24 |
| Sharpe, gross, returns clipped at ±30% | 0.89 | 0.74 |
| rank IC x 100 | -0.03 | 0.21 |
| IC t-stat | -0.21 | 1.18 |
| P&L t-stat, gross, unsmoothed | 2.09 | 1.90 |
| Sharpe, gross, best-net half-life | 0.70 | 0.49 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.03 | -0.04 |
| best-net half-life | 10 | 10 |
| style R² | 0.62 | 0.55 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.87 | **0.42** | -0.04 | 0.94 | 0.86 |
| unsmoothed (h0) | 0.80 | 0.28 | -0.01 | 0.80 | 0.70 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.35 | 0.37 | 0.17 | -0.13 | 0.05 | 0.34 | -0.22 | -0.66 | -0.07 | -0.23 | 0.11 | 0.25 | 0.12 | 0.16 | 0.03 | 0.62 | -1.22 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.03 | 0.80 | -7.25% | 9.87% | 78.3% |
| 2 | -0.63 | 0.87 | -2.38% | 5.41% | 43.0% |
| 5 | -0.21 | 0.79 | -0.81% | 3.57% | 28.3% |
| 10 | -0.03 | 0.70 | -0.12% | 2.54% | 20.1% |
| 20 | -0.04 | 0.49 | -0.16% | 1.80% | 14.3% |
| 40 | -0.17 | 0.22 | -0.68% | 1.30% | 10.4% |
| 60 | -0.27 | 0.07 | -1.08% | 1.10% | 8.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.03 | -0.07 | -0.14 | -0.11 | -0.07 | -0.02 | -0.18 | -0.15 | -0.09 | 0.02 | 0.12 | -0.05 | -0.13 | -0.09 | -0.07 | -0.05 | -0.03 | -0.02 | -0.14 | -0.12 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.53 | 2.27 | -0.78 | 3.37 | -2.31 | 1.93 | 0.68 |
| 2013 | -0.01 | 1.62 | -1.93 | 1.46 | -5.20 | 0.22 | -1.29 |
| 2014 | -0.37 | -0.53 | -2.56 | -0.63 | -4.91 | -1.09 | -1.96 |
| 2015 | -0.06 | -0.09 | -2.06 | 0.30 | -3.55 | -1.02 | -1.79 |
| 2016 | -0.42 | -0.41 | -2.60 | -0.37 | -4.47 | 0.94 | -0.08 |
| 2017 | -0.11 | 0.93 | -1.73 | 0.42 | -4.54 | 1.18 | -0.06 |
| 2018 | 0.22 | 1.90 | -0.86 | 2.12 | -2.66 | 0.60 | -0.66 |
| 2019 | -0.80 | -0.25 | -2.53 | -1.07 | -5.48 | 1.13 | 0.05 |
| 2020 | 0.74 | 2.13 | 1.46 | 2.24 | 0.97 | 1.63 | 1.28 |
| 2021 | 0.01 | 1.03 | -0.16 | 0.20 | -2.07 | 1.29 | 0.67 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.87

- Top 1% of name-days: 119% of the gross P&L (15% of the absolute contributions); top 10 names: -2%.
- Returns clipped at ±30%: gross Sharpe 0.89 (return a year 3.22% against 3.29%).
- Against the market: long side 2.21% a year (Sharpe 0.81), short side 1.09% (Sharpe 0.79; positive = its names lagged the market); long share 67%. Raw: long 10.07%, short -6.79%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 19% | 0.64% | 0.43 | 0.34 |
| mid | 45% | 1.49% | 0.97 | 0.34 |
| high | 35% | 1.16% | 0.77 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| OSG@2004-01-02 | OSG | -0.042% | -1.3% | 210 |
| GME@2004-01-02 | GME | -0.038% | -1.2% | 2279 |
| PCR@2004-01-02 | TPC | 0.038% | 1.2% | 2517 |
| ACAT@2004-01-02 |  | 0.034% | 1.0% | 1242 |
| UNFI@2004-01-02 | UNFI | -0.034% | -1.0% | 2517 |
| INSM@2004-01-02 | INSM | 0.033% | 1.0% | 2052 |
| MXWL@2004-01-02 | MXWL | -0.032% | -1.0% | 901 |
| BTE@2006-03-27 | BTE | -0.032% | -1.0% | 978 |
| ICPT@2012-10-11 | ICPT | -0.028% | -0.9% | 2011 |
| TGI@2004-01-02 | TGI | 0.028% | 0.8% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00191 | 140.1% | 0.2677% | 0.8% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00205 | 121.7% | 0.2491% | 0.8% |  |
| 2012-10-22 | OSG@2004-01-02 | OSG | 0.00396 | -62.2% | -0.2460% | -0.7% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00158 | 134.8% | -0.2129% | -0.6% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | 0.00244 | 84.4% | 0.2058% | 0.6% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00071 | 281.1% | -0.1998% | -0.6% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00130 | 145.0% | 0.1883% | 0.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00109 | 171.6% | 0.1872% | 0.6% |  |
| 2021-02-02 | GME@2004-01-02 | GME | -0.00267 | -60.0% | 0.1604% | 0.5% |  |
| 2019-09-09 | ACAD@2004-05-27 | ACAD | 0.00251 | 63.2% | 0.1588% | 0.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.80

- Top 1% of name-days: 115% of the gross P&L (15% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe 0.83 (return a year 2.78% against 2.87%).
- Against the market: long side 1.78% a year (Sharpe 0.64), short side 1.09% (Sharpe 0.91; positive = its names lagged the market); long share 62%. Raw: long 9.66%, short -6.79%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 25% | 0.70% | 0.50 | 0.34 |
| mid | 46% | 1.33% | 0.88 | 0.34 |
| high | 29% | 0.84% | 0.59 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.055% | -1.9% | 2279 |
| SLCA@2012-02-01 | SLCA | 0.044% | 1.5% | 1734 |
| PBYI@2012-10-19 | PBYI | 0.041% | 1.4% | 1948 |
| PCR@2004-01-02 | TPC | 0.039% | 1.3% | 2517 |
| ACAT@2004-01-02 |  | 0.035% | 1.2% | 1238 |
| OSG@2004-01-02 | OSG | -0.035% | -1.2% | 210 |
| FSLR@2006-11-17 | FSLR | -0.033% | -1.1% | 2517 |
| GCO@2004-01-02 | GCO | 0.033% | 1.1% | 2517 |
| MXWL@2004-01-02 | MXWL | -0.032% | -1.1% | 901 |
| ACAD@2004-05-27 | ACAD | 0.032% | 1.1% | 2239 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00121 | 295.4% | 0.3577% | 1.3% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00230 | 121.7% | 0.2794% | 1.0% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00098 | 230.9% | -0.2268% | -0.8% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00149 | 145.0% | 0.2157% | 0.8% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | 0.00241 | -87.3% | -0.2108% | -0.7% | yes |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00209 | 99.8% | 0.2088% | 0.7% |  |
| 2012-02-23 | VVUS@2004-01-02 | VVUS | 0.00248 | 77.5% | 0.1926% | 0.7% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | 0.00216 | 84.4% | 0.1821% | 0.6% |  |
| 2012-10-22 | OSG@2004-01-02 | OSG | 0.00284 | -62.2% | -0.1766% | -0.6% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00119 | 146.0% | 0.1734% | 0.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.21 | 0.04 | -0.06 |

## Trials

Trials in this window, every evaluation counted: **41,694**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
