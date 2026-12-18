# r2_al48_pat_grant_window_return__w13

AL48: market verdict on grant days, r_g = 3-day industry-adjusted return from the grant Tuesday / (sqrt 3 * sigma63), clipped +-4, usable from g+3; E_pat (5+ patents in 3 years); names in E without a grant week score 0; G over 13 weeks (variant e).

Family AL, catalogue idea AL48; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.24** |
| Sharpe, gross, unsmoothed | 0.06 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.02 / 0.11 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.20 / 0.04 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -138% / 13% / 92% |
| rank IC (1 session ahead), mean | 0.0015 |
| IC information ratio, annualised | 0.45 |
| IC t-stat (Newey-West, 10 lags) | 1.48 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 16% |
| event IC (scored names only), mean / t-stat | 0.0015 / 1.31 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.19 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.24 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.01 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.01 |
| Sharpe, net, traded one session later | 0.01 |
| Sharpe, net of the cost model ($100M) | -0.24 |
| annual return, net of 5 bps | -0.03% |
| daily turnover | 3.1% |
| cost-model cost a year | 0.98% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.20% / -1.58% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 35% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.24 | 0.10 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.06 | -0.12 |
| residual Sharpe after momentum and reversal | 0.02 | 0.02 |
| Sharpe, gross, returns clipped at ±30% | 0.20 | 0.09 |
| rank IC x 100 | 0.15 | 0.14 |
| IC t-stat | 1.48 | 1.13 |
| P&L t-stat, gross, unsmoothed | 0.19 | -0.39 |
| Sharpe, gross, best-net half-life | 0.24 | 0.10 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.01 | -0.09 |
| best-net half-life | 60 | 60 |
| style R² | 0.45 | 0.50 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.24 | **0.02** | 0.37 | -0.02 | 0.44 |
| unsmoothed (h0) | 0.06 | 0.11 | 0.19 | -0.14 | 0.21 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.11 | 0.10 | 0.07 | -0.03 | -0.04 | 0.61 | 0.03 | 0.26 | 0.19 | -0.30 | -0.22 | -0.26 | -0.20 | 0.20 | 0.45 | -0.17 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.55 | 0.06 | -1.19% | 1.06% | 8.4% |
| 2 | -0.44 | 0.04 | -0.95% | 0.79% | 6.3% |
| 5 | -0.35 | 0.05 | -0.78% | 0.64% | 5.1% |
| 10 | -0.29 | 0.06 | -0.66% | 0.55% | 4.3% |
| 20 | -0.21 | 0.10 | -0.49% | 0.47% | 3.8% |
| 40 | -0.06 | 0.21 | -0.15% | 0.41% | 3.3% |
| 60 | -0.01 | 0.24 | -0.03% | 0.38% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.15 | 0.15 | 0.14 | 0.14 | 0.15 | 0.18 | 0.15 | 0.16 | 0.16 | 0.18 | 0.19 | 0.21 | 0.22 | 0.24 | 0.22 | 0.19 | 0.21 | 0.23 | 0.25 | 0.25 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.40 | -0.46 | -0.78 | -0.72 | -1.46 | -0.46 | -0.78 |
| 2013 | 0.49 | 1.79 | 1.45 | 1.70 | 0.83 | 1.79 | 1.45 |
| 2014 | 0.08 | 0.41 | 0.08 | 0.80 | -0.00 | 0.41 | 0.08 |
| 2015 | 0.39 | -0.40 | -0.69 | 1.14 | 0.43 | -0.40 | -0.69 |
| 2016 | -0.23 | -0.03 | -0.34 | -0.12 | -0.77 | -0.03 | -0.34 |
| 2017 | -0.16 | -0.97 | -1.23 | -1.84 | -2.50 | -0.97 | -1.23 |
| 2018 | 0.55 | 1.02 | 0.80 | 0.17 | -0.39 | 1.02 | 0.80 |
| 2019 | 0.15 | -0.02 | -0.23 | -0.50 | -1.16 | -0.02 | -0.23 |
| 2020 | 0.49 | 0.70 | 0.53 | 0.24 | -0.17 | 0.70 | 0.53 |
| 2021 | 0.18 | 0.17 | -0.08 | 0.04 | -0.48 | 0.17 | -0.08 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.24

- Top 1% of name-days: -138% of the gross P&L (13% of the absolute contributions); top 10 names: 92%.
- Returns clipped at ±30%: gross Sharpe 0.20 (return a year 0.50% against 0.61%).
- Against the market: long side 2.20% a year (Sharpe 0.72), short side -1.58% (Sharpe -0.72; positive = its names lagged the market); long share 356%. Raw: long 10.06%, short -9.45%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 10% | 0.06% | 0.06 | 0.24 |
| mid | 46% | 0.28% | 0.23 | 0.30 |
| high | 44% | 0.27% | 0.16 | 0.47 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SQ@2015-11-19 | SQ | 0.131% | 21.7% | 1279 |
| ENPH@2012-03-30 | ENPH | 0.106% | 17.5% | 989 |
| TSLA@2010-06-29 | TSLA | 0.086% | 14.2% | 2517 |
| NVDA@2004-01-02 | NVDA | 0.086% | 14.2% | 2517 |
| MNK@2013-07-01 | MNK | -0.081% | -13.3% | 1302 |
| TEX@2004-01-02 | TEX | -0.080% | -13.2% | 2517 |
| RNG@2013-09-27 | RNG | 0.079% | 13.0% | 1616 |
| MU@2004-01-02 | MU | 0.078% | 12.9% | 2517 |
| AMRS@2010-09-28 | AMRS | 0.078% | 12.9% | 296 |
| EXAS@2004-01-02 | EXAS | 0.075% | 12.4% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00379 | 120.1% | 0.4555% | 7.5% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00434 | 95.1% | -0.4126% | -6.8% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | 0.00496 | 76.3% | 0.3787% | 6.3% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00120 | 281.1% | 0.3361% | 5.6% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | 0.00457 | 68.6% | 0.3136% | 5.2% |  |
| 2019-08-01 | MYGN@2004-01-02 | MYGN | 0.00542 | 54.5% | 0.2953% | 4.9% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00223 | 130.4% | 0.2910% | 4.8% |  |
| 2015-12-10 | BLT@2004-01-02 | BLT | 0.00333 | 84.2% | 0.2802% | 4.6% |  |
| 2020-12-09 | ITEK@2015-02-18 | RCKT | 0.00331 | 83.4% | 0.2761% | 4.6% |  |
| 2020-11-06 | VTUS@2010-12-17 | ASMB | -0.00394 | -69.4% | 0.2735% | 4.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.06

- Top 1% of name-days: -240% of the gross P&L (11% of the absolute contributions); top 10 names: 183%.
- Returns clipped at ±30%: gross Sharpe 0.04 (return a year 0.08% against 0.12%).
- Against the market: long side 1.53% a year (Sharpe 0.57), short side -1.41% (Sharpe -0.63; positive = its names lagged the market); long share 1340%. Raw: long 9.39%, short -9.27%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 22% | 0.03% | 0.03 | 0.23 |
| mid | -20% | -0.02% | -0.02 | 0.29 |
| high | 97% | 0.12% | 0.08 | 0.48 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TEX@2004-01-02 | TEX | -0.074% | -60.0% | 2517 |
| AAOI@2013-09-26 | AAOI | -0.071% | -56.9% | 1553 |
| MU@2004-01-02 | MU | 0.069% | 55.7% | 2517 |
| LPSN@2004-01-02 | LPSN | 0.066% | 52.9% | 1861 |
| ENDP@2004-01-02 | ENDP | 0.064% | 51.6% | 1948 |
| MNTA@2004-06-22 |  | 0.064% | 51.5% | 2224 |
| NDSN@2004-01-02 | NDSN | 0.060% | 48.4% | 2517 |
| RDUS@2014-06-06 | RDUS | -0.059% | -47.2% | 1660 |
| EXAS@2004-01-02 | EXAS | 0.054% | 43.8% | 2511 |
| REGN@2004-01-02 | REGN | 0.054% | 43.7% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00161 | 295.4% | 0.4758% | 38.4% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00198 | 230.9% | -0.4566% | -36.8% |  |
| 2015-12-10 | BLT@2004-01-02 | BLT | 0.00461 | 84.2% | 0.3881% | 31.3% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00289 | 130.4% | 0.3772% | 30.4% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00237 | 119.6% | -0.2837% | -22.9% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00231 | 120.1% | 0.2776% | 22.4% |  |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | -0.00281 | -85.4% | 0.2402% | 19.4% | yes |
| 2014-11-06 | SZYM@2011-05-27 | SZYM | -0.00391 | -58.1% | 0.2273% | 18.3% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00202 | 112.2% | -0.2267% | -18.3% |  |
| 2016-06-14 | DPII@2004-01-02 | INFI | -0.00319 | -69.2% | 0.2204% | 17.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.10 | -0.09 | 0.39 |

## Trials

Trials in this window, every evaluation counted: **42,730**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
