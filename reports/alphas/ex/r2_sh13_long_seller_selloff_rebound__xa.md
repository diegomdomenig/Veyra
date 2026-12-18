# r2_sh13_long_seller_selloff_rebound__xa

SH13: a fall that short sellers did not join reverses; raw = dn * max(-A, 0), dn = max(-RR_w / (sigma_63 sqrt w), 0) with RR_w the industry-relative (leave-one-out SIC2) log return over w sessions, A = mean over the same w sessions of the abnormal FINRA short ratio a = Z_63(q*) (as SH12); 0 where RR_w >= 0 or A >= 0; FINRA files and bars through t-1; w = 3, the pure interaction: raw residual on A, max(-A, 0), dn, RR_3 / sigma, RR_5 / sigma and RR_21 / sigma.

Family SH, catalogue idea SH13; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.22** |
| Sharpe, gross, unsmoothed | 0.22 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.25 / 0.25 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.24 / 0.24 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 44% / 16% / 3% |
| rank IC (1 session ahead), mean | 0.0000 |
| IC information ratio, annualised | 0.01 |
| IC t-stat (Newey-West, 10 lags) | 0.02 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0000 / 0.02 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.72 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.17 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.72 |
| Sharpe, net of 5 bps/side, best-gross half-life | -9.56 |
| Sharpe, net, traded one session later | -0.77 |
| Sharpe, net of the cost model ($100M) | -2.09 |
| annual return, net of 5 bps | -1.18% |
| daily turnover | 9.6% |
| cost-model cost a year | 3.51% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.20% / 0.03% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.22 | 0.26 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.22 | 0.26 |
| residual Sharpe after momentum and reversal | 0.25 | 0.34 |
| Sharpe, gross, returns clipped at ±30% | 0.24 | 0.30 |
| rank IC x 100 | 0.00 | 0.04 |
| IC t-stat | 0.02 | 0.70 |
| P&L t-stat, gross, unsmoothed | 0.72 | 0.86 |
| Sharpe, gross, best-net half-life | 0.17 | 0.19 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.72 | -0.54 |
| best-net half-life | 60 | 60 |
| style R² | 0.34 | 0.45 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.22 | **0.25** | 0.02 | -0.03 | 0.01 |
| unsmoothed (h0) | 0.22 | 0.25 | 0.02 | -0.03 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.10 | -0.03 | -0.08 | 0.02 | 0.01 | -0.22 | 0.44 | -0.01 | 0.33 | 0.05 | -0.20 | -0.19 | -0.09 | -0.13 | 0.05 | 0.34 | -1.23 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -9.56 | 0.22 | -12.32% | 12.36% | 98.1% |
| 2 | -5.41 | -0.15 | -6.85% | 6.41% | 50.9% |
| 5 | -3.52 | -0.14 | -4.52% | 4.08% | 32.4% |
| 10 | -2.41 | -0.08 | -3.20% | 2.85% | 22.6% |
| 20 | -1.57 | 0.02 | -2.23% | 2.00% | 15.9% |
| 40 | -0.99 | 0.10 | -1.53% | 1.44% | 11.4% |
| 60 | -0.72 | 0.17 | -1.18% | 1.22% | 9.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.00 | 0.06 | 0.03 | 0.03 | 0.03 | 0.03 | 0.16 | 0.11 | 0.12 | 0.05 | 0.00 | -0.02 | 0.04 | 0.09 | 0.08 | 0.01 | -0.06 | -0.05 | 0.00 | 0.10 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.01 | 0.66 | -10.74 | 0.66 | -10.74 | 0.11 | -1.04 |
| 2013 | 0.13 | 2.70 | -10.66 | 2.70 | -10.66 | 0.68 | -0.49 |
| 2014 | 0.01 | -0.16 | -13.11 | -0.16 | -13.11 | 0.01 | -1.20 |
| 2015 | 0.01 | -0.76 | -11.38 | -0.76 | -11.38 | 1.49 | 0.70 |
| 2016 | 0.27 | -0.05 | -11.01 | -0.05 | -11.01 | -0.45 | -1.45 |
| 2017 | 0.11 | 1.91 | -10.15 | 1.91 | -10.15 | 0.51 | -0.63 |
| 2018 | -0.08 | 0.06 | -10.16 | 0.06 | -10.16 | -0.24 | -1.34 |
| 2019 | 0.30 | 1.19 | -9.33 | 1.19 | -9.33 | 2.06 | 1.15 |
| 2020 | -0.38 | -0.37 | -6.23 | -0.37 | -6.23 | -1.38 | -2.05 |
| 2021 | -0.34 | -1.38 | -9.78 | -1.38 | -9.78 | -0.31 | -0.96 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.22

- Top 1% of name-days: 44% of the gross P&L (16% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe 0.24 (return a year 0.29% against 0.28%).
- Against the market: long side 0.75% a year (Sharpe 0.69), short side -0.48% (Sharpe -0.39; positive = its names lagged the market); long share 274%. Raw: long 8.64%, short -8.35%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 8% | 0.02% | 0.03 | 0.33 |
| mid | 26% | 0.07% | 0.09 | 0.34 |
| high | 66% | 0.19% | 0.28 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| EROS@2013-11-13 | EROS | 0.042% | 14.6% | 942 |
| MGNX@2013-10-10 | MGNX | 0.039% | 13.8% | 1721 |
| BWS@2004-01-02 | CAL | -0.038% | -13.3% | 2517 |
| GES@2004-01-02 | GES | 0.036% | 12.8% | 2517 |
| CDIS@2004-01-02 | HLX | -0.036% | -12.6% | 1905 |
| PBYI@2012-10-19 | PBYI | -0.035% | -12.3% | 1930 |
| BAS@2005-12-09 | BAS | -0.034% | -12.1% | 1362 |
| PCR@2004-01-02 | TPC | 0.033% | 11.8% | 2517 |
| MAT@2004-01-02 | MAT | 0.032% | 11.2% | 2517 |
| APYw@2018-04-27 |  | -0.032% | -11.2% | 257 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00227 | 121.7% | -0.2756% | -9.7% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | 0.00241 | -89.9% | -0.2169% | -7.6% | yes |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00215 | 99.8% | 0.2148% | 7.6% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00242 | -87.3% | 0.2113% | 7.4% | yes |
| 2012-02-23 | VVUS@2004-01-02 | VVUS | 0.00264 | 77.5% | 0.2047% | 7.2% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | 0.00219 | 87.3% | 0.1910% | 6.7% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | -0.00224 | 84.4% | -0.1891% | -6.7% |  |
| 2012-06-22 | HNR@2004-01-02 | HNR | 0.00201 | 86.9% | 0.1750% | 6.2% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00111 | 146.0% | -0.1616% | -5.7% |  |
| 2020-03-19 | NMRK@2017-12-15 | NMRK | 0.00238 | 66.0% | 0.1569% | 5.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.04 | 0.03 | 0.04 |

## Trials

Trials in this window, every evaluation counted: **42,408**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
