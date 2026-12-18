# r2_al48_pat_grant_window_return__diff_w13

AL48: market verdict on grant days, r_g = 3-day industry-adjusted return from the grant Tuesday / (sqrt 3 * sigma63), clipped +-4, usable from g+3; E_pat (5+ patents in 3 years); names in E without a grant week score 0; grant weeks against the company's own non-grant Tuesdays over 13 weeks, (mean_g - mean_p) / sqrt(1/n_g + 1/n_p).

Family AL, catalogue idea AL48; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.19** |
| Sharpe, gross, unsmoothed | 0.19 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.21 / 0.21 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.22 / 0.22 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 29% / 12% / -48% |
| rank IC (1 session ahead), mean | 0.0003 |
| IC information ratio, annualised | 0.13 |
| IC t-stat (Newey-West, 10 lags) | 0.45 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 28% |
| event IC (scored names only), mean / t-stat | 0.0004 / 0.50 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.62 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.01 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.37 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.65 |
| Sharpe, net, traded one session later | -0.37 |
| Sharpe, net of the cost model ($100M) | -0.75 |
| annual return, net of 5 bps | -0.66% |
| daily turnover | 3.2% |
| cost-model cost a year | 1.09% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.75% / -1.77% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 35% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.19 | 0.24 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.19 | 0.24 |
| residual Sharpe after momentum and reversal | 0.21 | 0.23 |
| Sharpe, gross, returns clipped at ±30% | 0.22 | 0.26 |
| rank IC x 100 | 0.03 | 0.06 |
| IC t-stat | 0.45 | 0.83 |
| P&L t-stat, gross, unsmoothed | 0.62 | 0.79 |
| Sharpe, gross, best-net half-life | -0.01 | 0.09 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.37 | -0.25 |
| best-net half-life | 60 | 60 |
| style R² | 0.02 | 0.07 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.19 | **0.21** | -0.02 | 0.00 | 0.00 |
| unsmoothed (h0) | 0.19 | 0.21 | -0.02 | 0.00 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.00 | -0.06 | 0.01 | 0.01 | -0.02 | -0.14 | 0.03 | -0.08 | 0.01 | 0.03 | 0.06 | 0.04 | 0.04 | -0.05 | 0.02 | -0.30 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.65 | 0.19 | -1.06% | 1.12% | 8.9% |
| 2 | -0.50 | 0.16 | -0.84% | 0.86% | 6.8% |
| 5 | -0.50 | 0.05 | -0.84% | 0.68% | 5.4% |
| 10 | -0.53 | -0.04 | -0.89% | 0.57% | 4.6% |
| 20 | -0.52 | -0.08 | -0.88% | 0.49% | 3.9% |
| 40 | -0.39 | 0.00 | -0.68% | 0.43% | 3.4% |
| 60 | -0.37 | -0.01 | -0.66% | 0.40% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.03 | 0.01 | -0.01 | -0.04 | -0.03 | 0.01 | 0.00 | -0.00 | -0.03 | -0.00 | -0.01 | -0.03 | -0.03 | -0.04 | -0.06 | -0.07 | -0.03 | -0.03 | -0.02 | -0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.03 | 0.70 | -0.27 | 0.70 | -0.27 | 0.37 | -0.03 |
| 2013 | 0.55 | 1.64 | 0.61 | 1.64 | 0.61 | 0.92 | 0.53 |
| 2014 | 0.26 | 1.28 | 0.24 | 1.28 | 0.24 | 0.62 | 0.22 |
| 2015 | -0.13 | 0.16 | -0.66 | 0.16 | -0.66 | -2.20 | -2.60 |
| 2016 | 0.02 | 0.42 | -0.40 | 0.42 | -0.40 | 0.98 | 0.59 |
| 2017 | -0.13 | -0.91 | -1.75 | -0.91 | -1.75 | -1.73 | -2.08 |
| 2018 | -0.10 | -0.38 | -1.18 | -0.38 | -1.18 | 0.83 | 0.51 |
| 2019 | 0.38 | 0.40 | -0.37 | 0.40 | -0.37 | 0.82 | 0.50 |
| 2020 | -0.37 | -0.63 | -1.35 | -0.63 | -1.35 | -0.22 | -0.56 |
| 2021 | -0.15 | 0.01 | -0.80 | 0.01 | -0.80 | -0.51 | -0.87 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.19

- Top 1% of name-days: 29% of the gross P&L (12% of the absolute contributions); top 10 names: -48%.
- Returns clipped at ±30%: gross Sharpe 0.22 (return a year 0.33% against 0.31%).
- Against the market: long side 1.63% a year (Sharpe 0.67), short side -1.33% (Sharpe -0.53; positive = its names lagged the market); long share 539%. Raw: long 9.50%, short -9.19%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 27% | 0.09% | 0.08 | 0.26 |
| mid | 55% | 0.17% | 0.15 | 0.33 |
| high | 18% | 0.06% | 0.06 | 0.42 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TEX@2004-01-02 | TEX | -0.078% | -24.7% | 2517 |
| ARRY@2004-01-02 |  | -0.073% | -23.3% | 1023 |
| SNTA@2007-02-06 | MDGL | 0.071% | 22.8% | 1319 |
| CCXI@2012-02-08 | CCXI | -0.070% | -22.3% | 483 |
| AAOI@2013-09-26 | AAOI | -0.070% | -22.3% | 1553 |
| NDSN@2004-01-02 | NDSN | 0.069% | 22.0% | 2517 |
| TEN@2004-01-02 | TEN | -0.069% | -22.0% | 1191 |
| FLDM@2011-02-10 | FLDM | 0.068% | 21.6% | 881 |
| OSTK@2004-01-02 | OSTK | -0.064% | -20.6% | 1818 |
| ENDP@2004-01-02 | ENDP | 0.064% | 20.5% | 1948 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00197 | 295.4% | 0.5812% | 18.5% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00246 | 230.9% | -0.5673% | -18.1% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00229 | 193.5% | -0.4427% | -14.1% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00240 | 168.1% | -0.4039% | -12.9% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00281 | 130.4% | 0.3667% | 11.7% |  |
| 2015-12-10 | BLT@2004-01-02 | BLT | 0.00365 | 84.2% | 0.3073% | 9.8% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00195 | 130.0% | 0.2530% | 8.1% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00211 | 119.6% | -0.2522% | -8.0% |  |
| 2013-09-25 | MAKO@2008-02-14 | MAKO | 0.00307 | 82.2% | 0.2521% | 8.0% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00278 | 87.7% | -0.2443% | -7.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.14 | -0.13 | 0.07 |

## Trials

Trials in this window, every evaluation counted: **43,682**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
