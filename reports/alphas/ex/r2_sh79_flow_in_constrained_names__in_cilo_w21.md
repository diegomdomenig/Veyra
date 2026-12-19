# r2_sh79_flow_in_constrained_names__in_cilo_w21

SH79: abnormal short flow says more where shorting is costly; raw = -M_w(a) * (xr(CI) + 1), a = Z_63(q*) the abnormal FINRA short ratio (SH12; files through t-1), CI = SH77's constraint index known at t (weight 0.5 in the least to 1.5 in the most constrained stock); w = 10 unless stated; -M_21(a) inside CI's bottom third only (gated; window plateau).

Family SH, catalogue idea SH79; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.14** |
| Sharpe, gross, unsmoothed | 1.14 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.99 / 0.99 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.17 / 1.17 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 33% / 11% / 6% |
| rank IC (1 session ahead), mean | 0.0007 |
| IC information ratio, annualised | 0.58 |
| IC t-stat (Newey-West, 10 lags) | 1.77 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0019 / 2.46 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.67 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.88 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.12 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.93 |
| Sharpe, net, traded one session later | 0.07 |
| Sharpe, net of the cost model ($100M) | -0.39 |
| annual return, net of 5 bps | 0.13% |
| daily turnover | 5.0% |
| cost-model cost a year | 1.21% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.24% / -0.24% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.14 | 0.85 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.14 | 0.85 |
| residual Sharpe after momentum and reversal | 0.99 | 0.75 |
| Sharpe, gross, returns clipped at ±30% | 1.17 | 0.87 |
| rank IC x 100 | 0.07 | 0.06 |
| IC t-stat | 1.77 | 1.42 |
| P&L t-stat, gross, unsmoothed | 3.67 | 2.66 |
| Sharpe, gross, best-net half-life | 0.88 | 0.64 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.12 | -0.05 |
| best-net half-life | 40 | 40 |
| style R² | 0.08 | 0.10 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.14 | **0.99** | 0.02 | 0.05 | 0.03 |
| unsmoothed (h0) | 1.14 | 0.99 | 0.02 | 0.05 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.08 | -0.07 | -0.05 | 0.03 | 0.00 | -0.03 | -0.19 | -0.04 | 0.11 | -0.01 | 0.02 | 0.07 | 0.01 | -0.03 | 0.08 | -0.11 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.93 | 1.14 | -1.09% | 2.16% | 17.2% |
| 2 | -0.37 | 1.04 | -0.42% | 1.37% | 10.9% |
| 5 | -0.21 | 0.97 | -0.24% | 1.11% | 8.8% |
| 10 | -0.02 | 0.99 | -0.03% | 0.93% | 7.4% |
| 20 | 0.10 | 0.98 | 0.12% | 0.77% | 6.1% |
| 40 | 0.12 | 0.88 | 0.13% | 0.63% | 5.0% |
| 60 | 0.10 | 0.81 | 0.11% | 0.56% | 4.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.07 | 0.10 | 0.06 | 0.05 | 0.07 | 0.07 | 0.07 | 0.06 | 0.05 | 0.06 | 0.06 | 0.04 | 0.07 | 0.07 | 0.08 | 0.06 | 0.04 | 0.01 | 0.05 | 0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.09 | 2.07 | -0.16 | 2.07 | -0.16 | 1.65 | 0.81 |
| 2013 | 0.29 | 2.76 | -0.18 | 2.76 | -0.18 | 1.80 | 0.76 |
| 2014 | 0.23 | 1.43 | -0.93 | 1.43 | -0.93 | 1.06 | 0.12 |
| 2015 | -0.04 | 0.50 | -1.82 | 0.50 | -1.82 | 0.58 | -0.23 |
| 2016 | -0.00 | 1.06 | -0.91 | 1.06 | -0.91 | 1.13 | 0.28 |
| 2017 | 0.05 | 1.96 | -0.37 | 1.96 | -0.37 | -0.17 | -1.04 |
| 2018 | 0.04 | 1.22 | -1.10 | 1.22 | -1.10 | 1.00 | 0.17 |
| 2019 | 0.17 | 0.95 | -1.09 | 0.95 | -1.09 | 0.81 | 0.03 |
| 2020 | -0.01 | 0.01 | -1.33 | 0.01 | -1.33 | -0.41 | -0.90 |
| 2021 | -0.09 | 0.70 | -1.30 | 0.70 | -1.30 | 2.92 | 2.10 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.14

- Top 1% of name-days: 33% of the gross P&L (11% of the absolute contributions); top 10 names: 6%.
- Returns clipped at ±30%: gross Sharpe 1.17 (return a year 1.34% against 1.32%).
- Against the market: long side 1.49% a year (Sharpe 0.64), short side -0.19% (Sharpe -0.08; positive = its names lagged the market); long share 114%. Raw: long 9.38%, short -8.06%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 58% | 0.76% | 0.90 | 0.34 |
| mid | 29% | 0.38% | 0.51 | 0.26 |
| high | 13% | 0.17% | 0.23 | 0.40 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| COP@2004-01-02 | COP | -0.048% | -3.7% | 1829 |
| FLS@2004-01-02 | FLS | 0.047% | 3.5% | 890 |
| DXPE@2004-01-02 | DXPE | -0.045% | -3.4% | 873 |
| AMTD@2004-01-02 | AMTD | 0.044% | 3.4% | 1501 |
| ENSG@2007-11-09 | ENSG | 0.044% | 3.3% | 1754 |
| GCA@2005-09-23 | EVRI | 0.040% | 3.0% | 695 |
| SEM@2009-09-25 | SEM | 0.039% | 2.9% | 788 |
| MLI@2004-01-02 | MLI | -0.038% | -2.9% | 2280 |
| MSA@2004-01-02 | MSA | 0.037% | 2.8% | 1848 |
| ARC@2004-02-12 | HTH | -0.036% | -2.8% | 1710 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | NMRK@2017-12-15 | NMRK | 0.00353 | 66.0% | 0.2329% | 1.8% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | -0.00278 | 83.0% | -0.2308% | -1.7% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.00229 | 92.6% | -0.2117% | -1.6% |  |
| 2019-07-12 | TOWR@2010-10-15 | TOWR | -0.00293 | 69.6% | -0.2039% | -1.5% |  |
| 2020-03-18 | NMRK@2017-12-15 | NMRK | 0.00328 | -45.4% | -0.1488% | -1.1% |  |
| 2015-12-10 | BLT@2004-01-02 | BLT | -0.00166 | 84.2% | -0.1402% | -1.1% |  |
| 2020-11-04 | BIIB@2004-01-02 | BIIB | 0.00277 | 44.0% | 0.1218% | 0.9% |  |
| 2015-08-04 | TNET@2014-03-27 | TNET | -0.00307 | -38.8% | 0.1190% | 0.9% |  |
| 2020-07-08 | NGHC@2014-02-20 | NGHC | 0.00180 | 65.8% | 0.1182% | 0.9% |  |
| 2013-01-31 | HHS@2004-01-02 | HHS | -0.00420 | 28.0% | -0.1175% | -0.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.09 | 0.11 | 0.03 |

## Trials

Trials in this window, every evaluation counted: **82,280**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
