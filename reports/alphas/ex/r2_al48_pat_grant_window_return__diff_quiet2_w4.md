# r2_al48_pat_grant_window_return__diff_quiet2_w4

AL48: market verdict on grant days, r_g = 3-day industry-adjusted return from the grant Tuesday / (sqrt 3 * sigma63), clipped +-4, usable from g+3; E_pat (5+ patents in 3 years); names in E without a grant week score 0; quiet grant weeks against quiet non-grant Tuesdays over the latest 4 weeks.

Family AL, catalogue idea AL48; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.32** |
| Sharpe, gross, unsmoothed | 0.04 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.30 / 0.17 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.26 / -0.16 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 52% / 16% / 54% |
| rank IC (1 session ahead), mean | -0.0008 |
| IC information ratio, annualised | -0.25 |
| IC t-stat (Newey-West, 10 lags) | -0.88 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 71% |
| event IC (scored names only), mean / t-stat | -0.0006 / -0.49 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.13 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.32 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.09 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.09 |
| Sharpe, net, traded one session later | -0.08 |
| Sharpe, net of the cost model ($100M) | -0.66 |
| annual return, net of 5 bps | -0.19% |
| daily turnover | 4.8% |
| cost-model cost a year | 1.75% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.91% / -1.27% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 35% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.32 | 0.36 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.04 | 0.03 |
| residual Sharpe after momentum and reversal | 0.30 | 0.34 |
| Sharpe, gross, returns clipped at ±30% | 0.26 | 0.31 |
| rank IC x 100 | -0.08 | -0.07 |
| IC t-stat | -0.88 | -0.73 |
| P&L t-stat, gross, unsmoothed | 0.13 | 0.08 |
| Sharpe, gross, best-net half-life | 0.32 | 0.36 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.09 | -0.02 |
| best-net half-life | 60 | 60 |
| style R² | 0.01 | 0.03 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.32 | **0.30** | -0.01 | 0.02 | 0.00 |
| unsmoothed (h0) | 0.04 | 0.17 | -0.00 | -0.10 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | 0.02 | -0.02 | -0.01 | 0.03 | 0.09 | -0.02 | -0.02 | 0.01 | -0.02 | 0.03 | 0.01 | 0.02 | 0.03 | -0.01 | 0.01 | -0.22 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.23 | 0.04 | -3.02% | 2.88% | 22.8% |
| 2 | -0.86 | 0.09 | -2.05% | 2.01% | 16.0% |
| 5 | -0.75 | 0.03 | -1.71% | 1.52% | 12.1% |
| 10 | -0.67 | -0.00 | -1.43% | 1.18% | 9.3% |
| 20 | -0.54 | 0.02 | -1.09% | 0.88% | 7.0% |
| 40 | -0.23 | 0.24 | -0.45% | 0.68% | 5.4% |
| 60 | -0.09 | 0.32 | -0.19% | 0.60% | 4.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.08 | -0.06 | -0.08 | -0.07 | -0.10 | -0.07 | -0.03 | -0.09 | -0.13 | -0.12 | -0.11 | -0.11 | -0.08 | -0.11 | -0.18 | -0.16 | -0.14 | -0.13 | -0.08 | -0.10 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.36 | -1.41 | -1.87 | -0.84 | -2.32 | -1.41 | -1.87 |
| 2013 | -0.12 | 2.05 | 1.55 | 0.45 | -1.34 | 2.05 | 1.55 |
| 2014 | 0.17 | 0.41 | -0.02 | 1.03 | -0.43 | 0.41 | -0.02 |
| 2015 | -0.50 | -0.73 | -1.22 | -1.01 | -2.35 | -0.73 | -1.22 |
| 2016 | -0.06 | 0.70 | 0.30 | -0.11 | -1.45 | 0.70 | 0.30 |
| 2017 | -0.29 | -0.31 | -0.75 | 0.64 | -0.91 | -0.31 | -0.75 |
| 2018 | -0.08 | -0.22 | -0.59 | -1.52 | -2.82 | -0.22 | -0.59 |
| 2019 | -0.08 | 2.92 | 2.53 | 1.32 | -0.10 | 2.92 | 2.53 |
| 2020 | 0.25 | -0.20 | -0.55 | -0.19 | -0.95 | -0.20 | -0.55 |
| 2021 | 0.27 | -0.06 | -0.49 | 1.14 | -0.21 | -0.06 | -0.49 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.32

- Top 1% of name-days: 52% of the gross P&L (16% of the absolute contributions); top 10 names: 54%.
- Returns clipped at ±30%: gross Sharpe 0.26 (return a year 0.51% against 0.66%).
- Against the market: long side 1.91% a year (Sharpe 0.73), short side -1.27% (Sharpe -0.48; positive = its names lagged the market); long share 297%. Raw: long 9.78%, short -9.13%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 70% | 0.46% | 0.36 | 0.27 |
| mid | -23% | -0.15% | -0.11 | 0.33 |
| high | 53% | 0.35% | 0.31 | 0.40 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ARWR@2004-09-03 | ARWR | 0.124% | 18.8% | 1389 |
| TEX@2004-01-02 | TEX | -0.104% | -15.9% | 2517 |
| ARRY@2004-01-02 |  | -0.103% | -15.6% | 1023 |
| ONCE@2015-01-30 | ONCE | 0.100% | 15.2% | 209 |
| ENDP@2004-01-02 | ENDP | 0.089% | 13.5% | 1948 |
| ACHN@2006-10-26 |  | 0.089% | 13.5% | 1029 |
| DPII@2004-01-02 | INFI | -0.087% | -13.2% | 962 |
| MMSI@2004-01-02 | MMSI | 0.085% | 12.9% | 2517 |
| INGN@2014-02-14 | INGN | 0.084% | 12.7% | 1041 |
| TSLA@2010-06-29 | TSLA | 0.080% | 12.2% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-09-18 | VKTX@2015-04-29 | VKTX | -0.00884 | 87.3% | -0.7720% | -11.8% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00608 | 120.1% | 0.7301% | 11.1% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00220 | 295.4% | 0.6486% | 9.9% |  |
| 2019-08-13 | BE@2018-07-25 | BE | 0.01253 | -42.5% | -0.5326% | -8.1% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00372 | 130.4% | 0.4855% | 7.4% |  |
| 2014-12-02 | DGLY@2008-01-02 | DGLY | 0.00948 | 45.2% | 0.4285% | 6.5% |  |
| 2014-03-26 | EXEL@2004-01-02 | EXEL | 0.01034 | -39.4% | -0.4070% | -6.2% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00234 | 168.1% | -0.3938% | -6.0% |  |
| 2017-11-02 | PI@2016-07-21 | PI | 0.01133 | -34.3% | -0.3887% | -5.9% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00403 | 96.0% | -0.3864% | -5.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.04

- Top 1% of name-days: 427% of the gross P&L (18% of the absolute contributions); top 10 names: 239%.
- Returns clipped at ±30%: gross Sharpe -0.16 (return a year -0.37% against 0.10%).
- Against the market: long side 2.04% a year (Sharpe 0.74), short side -1.94% (Sharpe -0.72; positive = its names lagged the market); long share 1970%. Raw: long 9.92%, short -9.81%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 202% | 0.21% | 0.13 | 0.26 |
| mid | 122% | 0.13% | 0.07 | 0.33 |
| high | -224% | -0.23% | -0.18 | 0.41 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ARM@2004-01-02 | MTOR | -0.153% | -148.9% | 2289 |
| PBYI@2012-10-19 | PBYI | 0.143% | 138.8% | 1924 |
| AVII@2004-01-02 | SRPT | 0.120% | 116.9% | 2328 |
| CPS@2013-10-17 | CPS | 0.118% | 114.5% | 1428 |
| MGNX@2013-10-10 | MGNX | 0.117% | 113.2% | 1742 |
| ISIS@2004-01-02 | IONS | 0.112% | 108.7% | 2517 |
| FOLD@2007-05-31 | FOLD | -0.107% | -104.4% | 1783 |
| MODI@2004-01-02 | MOD | 0.107% | 104.4% | 2075 |
| AXSM@2015-11-19 | AXSM | -0.107% | -103.7% | 695 |
| AMBA@2012-10-10 | AMBA | -0.103% | -100.2% | 2078 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00386 | 295.4% | 1.1399% | 110.9% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00426 | 230.9% | 0.9845% | 95.8% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00404 | 145.0% | 0.5855% | 57.0% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00391 | 130.0% | 0.5084% | 49.5% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | 0.00559 | 88.3% | 0.4939% | 48.1% |  |
| 2020-03-24 | BE@2018-07-25 | BE | 0.01101 | 44.5% | 0.4897% | 47.6% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00393 | 119.6% | 0.4705% | 45.8% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00480 | 96.0% | -0.4606% | -44.8% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | 0.00431 | 97.6% | 0.4211% | 41.0% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | 0.00441 | 95.1% | 0.4188% | 40.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.07 | -0.12 | -0.10 |

## Trials

Trials in this window, every evaluation counted: **45,698**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
