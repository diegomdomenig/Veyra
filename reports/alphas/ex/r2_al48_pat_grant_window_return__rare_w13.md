# r2_al48_pat_grant_window_return__rare_w13

AL48: market verdict on grant days, r_g = 3-day industry-adjusted return from the grant Tuesday / (sqrt 3 * sigma63), clipped +-4, usable from g+3; E_pat (5+ patents in 3 years); names in E without a grant week score 0; G over 13 weeks; E_pat names with at most 26 grant weeks in the trailing 252 sessions only.

Family AL, catalogue idea AL48; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.43** |
| Sharpe, gross, unsmoothed | 0.01 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.32 / 0.05 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.39 / -0.00 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -13% / 13% / 22% |
| rank IC (1 session ahead), mean | 0.0010 |
| IC information ratio, annualised | 0.30 |
| IC t-stat (Newey-West, 10 lags) | 1.01 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 23% |
| event IC (scored names only), mean / t-stat | 0.0013 / 1.15 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.05 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.43 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.17 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.17 |
| Sharpe, net, traded one session later | 0.19 |
| Sharpe, net of the cost model ($100M) | -0.19 |
| annual return, net of 5 bps | 0.45% |
| daily turnover | 3.3% |
| cost-model cost a year | 1.37% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.30% / -1.17% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 24% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.43 | 0.32 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.01 | -0.09 |
| residual Sharpe after momentum and reversal | 0.32 | 0.31 |
| Sharpe, gross, returns clipped at ±30% | 0.39 | 0.30 |
| rank IC x 100 | 0.10 | 0.12 |
| IC t-stat | 1.01 | 1.19 |
| P&L t-stat, gross, unsmoothed | 0.05 | -0.29 |
| Sharpe, gross, best-net half-life | 0.43 | 0.32 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.17 | 0.10 |
| best-net half-life | 60 | 60 |
| style R² | 0.22 | 0.30 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.43 | **0.32** | 0.26 | -0.02 | 0.21 |
| unsmoothed (h0) | 0.01 | 0.05 | 0.12 | -0.10 | 0.08 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.09 | 0.10 | 0.02 | -0.01 | -0.02 | 0.42 | 0.03 | 0.16 | 0.16 | -0.19 | -0.16 | -0.18 | -0.17 | 0.14 | 0.22 | 0.12 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.55 | 0.01 | -1.28% | 1.06% | 8.4% |
| 2 | -0.42 | 0.02 | -0.99% | 0.80% | 6.3% |
| 5 | -0.32 | 0.06 | -0.76% | 0.66% | 5.2% |
| 10 | -0.21 | 0.13 | -0.51% | 0.58% | 4.6% |
| 20 | -0.10 | 0.21 | -0.25% | 0.51% | 4.0% |
| 40 | 0.06 | 0.34 | 0.16% | 0.45% | 3.5% |
| 60 | 0.17 | 0.43 | 0.45% | 0.42% | 3.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.10 | 0.10 | 0.07 | 0.05 | 0.06 | 0.09 | 0.08 | 0.10 | 0.10 | 0.13 | 0.14 | 0.14 | 0.14 | 0.13 | 0.13 | 0.13 | 0.16 | 0.17 | 0.16 | 0.15 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.22 | 0.25 | -0.05 | 0.18 | -0.47 | 0.25 | -0.05 |
| 2013 | 0.33 | 1.70 | 1.38 | 1.05 | 0.33 | 1.70 | 1.38 |
| 2014 | 0.15 | 0.50 | 0.19 | 0.63 | -0.05 | 0.50 | 0.19 |
| 2015 | 0.57 | -0.03 | -0.32 | 1.50 | 0.87 | -0.03 | -0.32 |
| 2016 | -0.06 | 0.52 | 0.22 | -0.08 | -0.60 | 0.52 | 0.22 |
| 2017 | -0.35 | -1.74 | -2.02 | -2.28 | -2.86 | -1.74 | -2.02 |
| 2018 | 0.18 | 1.29 | 1.04 | -0.09 | -0.60 | 1.29 | 1.04 |
| 2019 | 0.19 | 0.77 | 0.55 | 0.18 | -0.38 | 0.77 | 0.55 |
| 2020 | 0.27 | 0.54 | 0.33 | -0.07 | -0.50 | 0.54 | 0.33 |
| 2021 | -0.11 | 0.36 | 0.11 | -0.54 | -1.07 | 0.36 | 0.11 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.43

- Top 1% of name-days: -13% of the gross P&L (13% of the absolute contributions); top 10 names: 22%.
- Returns clipped at ±30%: gross Sharpe 0.39 (return a year 0.95% against 1.12%).
- Against the market: long side 2.30% a year (Sharpe 0.70), short side -1.17% (Sharpe -0.43; positive = its names lagged the market); long share 203%. Raw: long 10.15%, short -9.04%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 18% | 0.20% | 0.14 | 0.32 |
| mid | 44% | 0.49% | 0.32 | 0.35 |
| high | 38% | 0.43% | 0.31 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ENPH@2012-03-30 | ENPH | 0.144% | 12.9% | 989 |
| RNG@2013-09-27 | RNG | 0.123% | 11.0% | 1616 |
| NVAX@2004-01-02 | NVAX | -0.114% | -10.2% | 924 |
| TEX@2004-01-02 | TEX | -0.110% | -9.8% | 2517 |
| EXAS@2004-01-02 | EXAS | 0.107% | 9.6% | 2517 |
| ICPT@2012-10-11 | ICPT | 0.099% | 8.8% | 2014 |
| AMRS@2010-09-28 | AMRS | 0.098% | 8.8% | 296 |
| ARRY@2004-01-02 |  | -0.097% | -8.7% | 1023 |
| AVAN@2008-04-07 | CLDX | 0.097% | 8.7% | 841 |
| MNK@2013-07-01 | MNK | -0.096% | -8.6% | 1302 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00590 | 120.1% | 0.7091% | 6.4% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00611 | 95.1% | -0.5803% | -5.2% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00203 | 281.1% | 0.5712% | 5.1% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00332 | 168.1% | -0.5585% | -5.0% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | 0.00681 | 76.3% | 0.5196% | 4.7% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00407 | 112.2% | -0.4561% | -4.1% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00313 | 145.0% | -0.4538% | -4.1% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00347 | 130.4% | 0.4522% | 4.1% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | 0.00615 | 68.6% | 0.4222% | 3.8% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00245 | 170.8% | 0.4188% | 3.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.01

- Top 1% of name-days: -659% of the gross P&L (12% of the absolute contributions); top 10 names: -61%.
- Returns clipped at ±30%: gross Sharpe -0.00 (return a year -0.01% against 0.03%).
- Against the market: long side 1.11% a year (Sharpe 0.38), short side -1.08% (Sharpe -0.39; positive = its names lagged the market); long share 3715%. Raw: long 8.98%, short -8.94%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 61% | 0.02% | 0.01 | 0.32 |
| mid | -381% | -0.13% | -0.09 | 0.35 |
| high | 420% | 0.14% | 0.12 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TEX@2004-01-02 | TEX | -0.115% | -333.7% | 2517 |
| ARM@2004-01-02 | MTOR | -0.103% | -299.7% | 2181 |
| MNTA@2004-06-22 |  | 0.103% | 297.8% | 2224 |
| LPSN@2004-01-02 | LPSN | 0.103% | 297.5% | 1861 |
| AAOI@2013-09-26 | AAOI | -0.100% | -289.0% | 1553 |
| ENDP@2004-01-02 | ENDP | 0.095% | 276.7% | 1948 |
| MGNX@2013-10-10 | MGNX | -0.089% | -258.1% | 1742 |
| ARWR@2004-09-03 | ARWR | 0.084% | 244.9% | 1338 |
| RNG@2013-09-27 | RNG | 0.084% | 244.4% | 1609 |
| BRKS@2004-01-02 | AZTA | -0.084% | -242.1% | 2271 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00297 | 295.4% | 0.8772% | 254.5% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00350 | 230.9% | -0.8078% | -234.4% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00470 | 130.4% | 0.6128% | 177.8% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00299 | 168.1% | -0.5029% | -145.9% |  |
| 2015-12-10 | BLT@2004-01-02 | BLT | 0.00585 | 84.2% | 0.4927% | 142.9% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00388 | 119.6% | -0.4644% | -134.7% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00370 | 120.1% | 0.4449% | 129.1% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00350 | 112.2% | -0.3922% | -113.8% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00189 | 193.5% | -0.3666% | -106.4% |  |
| 2019-08-15 | PVTL@2018-04-20 | PVTL | -0.00518 | 68.7% | -0.3559% | -103.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.09 | -0.12 | 0.37 |

## Trials

Trials in this window, every evaluation counted: **46,314**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
