# r2_al48_pat_grant_window_return__diff_quiet2_rare_w13

AL48: market verdict on grant days, r_g = 3-day industry-adjusted return from the grant Tuesday / (sqrt 3 * sigma63), clipped +-4, usable from g+3; E_pat (5+ patents in 3 years); names in E without a grant week score 0; quiet grant weeks against quiet non-grant Tuesdays over 13 weeks; E_pat names with at most 26 grant weeks in the trailing 252 sessions only.

Family AL, catalogue idea AL48; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.57** |
| Sharpe, gross, unsmoothed | 0.23 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.51 / 0.24 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.58 / 0.15 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 50% / 13% / 14% |
| rank IC (1 session ahead), mean | -0.0003 |
| IC information ratio, annualised | -0.13 |
| IC t-stat (Newey-West, 10 lags) | -0.42 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 36% |
| event IC (scored names only), mean / t-stat | -0.0005 / -0.45 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.71 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.57 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.26 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.26 |
| Sharpe, net, traded one session later | 0.27 |
| Sharpe, net of the cost model ($100M) | -0.16 |
| annual return, net of 5 bps | 0.59% |
| daily turnover | 3.4% |
| cost-model cost a year | 1.36% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.28% / -1.03% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 24% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.57 | 0.61 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.23 | 0.24 |
| residual Sharpe after momentum and reversal | 0.51 | 0.60 |
| Sharpe, gross, returns clipped at ±30% | 0.58 | 0.63 |
| rank IC x 100 | -0.03 | 0.01 |
| IC t-stat | -0.42 | 0.11 |
| P&L t-stat, gross, unsmoothed | 0.71 | 0.75 |
| Sharpe, gross, best-net half-life | 0.57 | 0.61 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.26 | 0.33 |
| best-net half-life | 60 | 60 |
| style R² | 0.01 | 0.03 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.57 | **0.51** | 0.01 | 0.04 | 0.00 |
| unsmoothed (h0) | 0.23 | 0.24 | -0.01 | -0.00 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.00 | 0.00 | -0.02 | -0.03 | 0.02 | 0.03 | 0.00 | -0.05 | 0.00 | 0.02 | -0.02 | -0.00 | 0.01 | -0.01 | 0.01 | 0.01 | 0.17 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.49 | 0.23 | -1.02% | 1.25% | 9.9% |
| 2 | -0.27 | 0.29 | -0.56% | 0.93% | 7.4% |
| 5 | -0.26 | 0.21 | -0.55% | 0.74% | 5.9% |
| 10 | -0.19 | 0.21 | -0.42% | 0.62% | 5.0% |
| 20 | -0.10 | 0.26 | -0.22% | 0.53% | 4.2% |
| 40 | 0.13 | 0.46 | 0.29% | 0.46% | 3.6% |
| 60 | 0.26 | 0.57 | 0.59% | 0.43% | 3.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.03 | -0.03 | -0.02 | -0.02 | -0.00 | 0.03 | -0.01 | -0.04 | -0.03 | -0.02 | -0.06 | -0.07 | -0.12 | -0.12 | -0.10 | -0.12 | -0.10 | -0.11 | -0.08 | -0.13 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.44 | 0.41 | 0.09 | 0.15 | -0.59 | 0.41 | 0.09 |
| 2013 | 0.42 | 1.58 | 1.23 | 1.09 | 0.23 | 1.58 | 1.23 |
| 2014 | 0.08 | -0.09 | -0.42 | 0.53 | -0.30 | -0.09 | -0.42 |
| 2015 | -0.05 | 1.05 | 0.70 | 0.52 | -0.20 | 1.05 | 0.70 |
| 2016 | -0.29 | 0.48 | 0.17 | 0.41 | -0.24 | 0.48 | 0.17 |
| 2017 | 0.04 | -1.31 | -1.63 | -0.61 | -1.34 | -1.31 | -1.63 |
| 2018 | -0.23 | 0.19 | -0.10 | -1.39 | -2.07 | 0.19 | -0.10 |
| 2019 | 0.40 | 2.77 | 2.47 | 2.57 | 1.88 | 2.77 | 2.47 |
| 2020 | -0.08 | 1.05 | 0.79 | 0.16 | -0.46 | 1.05 | 0.79 |
| 2021 | -0.20 | -0.55 | -0.85 | -1.08 | -1.83 | -0.55 | -0.85 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.57

- Top 1% of name-days: 50% of the gross P&L (13% of the absolute contributions); top 10 names: 14%.
- Returns clipped at ±30%: gross Sharpe 0.58 (return a year 1.20% against 1.26%).
- Against the market: long side 2.28% a year (Sharpe 0.79), short side -1.03% (Sharpe -0.35; positive = its names lagged the market); long share 182%. Raw: long 10.15%, short -8.89%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 59% | 0.74% | 0.53 | 0.32 |
| mid | 6% | 0.08% | 0.05 | 0.35 |
| high | 35% | 0.44% | 0.37 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ARRY@2004-01-02 |  | -0.139% | -11.0% | 1023 |
| HUN@2005-02-11 | HUN | -0.114% | -9.0% | 2490 |
| ENPH@2012-03-30 | ENPH | 0.113% | 8.9% | 989 |
| TEX@2004-01-02 | TEX | -0.111% | -8.8% | 2517 |
| PTCT@2013-06-20 | PTCT | 0.111% | 8.8% | 1826 |
| ENDP@2004-01-02 | ENDP | 0.108% | 8.5% | 1948 |
| ONCE@2015-01-30 | ONCE | 0.106% | 8.4% | 209 |
| MNTA@2004-06-22 |  | 0.103% | 8.2% | 2224 |
| IVC@2004-01-02 | IVC | 0.102% | 8.1% | 1761 |
| GPRO@2014-06-26 | GPRO | -0.101% | -8.0% | 245 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00727 | 120.1% | 0.8731% | 6.9% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00366 | 168.1% | -0.6157% | -4.9% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00651 | 87.7% | -0.5709% | -4.5% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00333 | 170.8% | 0.5679% | 4.5% |  |
| 2018-09-27 | GERN@2004-01-02 | GERN | 0.00798 | -62.9% | -0.5023% | -4.0% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00283 | 171.6% | -0.4848% | -3.8% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | -0.00506 | 87.3% | -0.4416% | -3.5% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00319 | 130.4% | 0.4155% | 3.3% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.00373 | 99.8% | -0.3725% | -3.0% |  |
| 2012-11-01 | CMVT@2004-01-02 | CMVT | -0.00720 | -48.4% | 0.3488% | 2.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.23

- Top 1% of name-days: 164% of the gross P&L (12% of the absolute contributions); top 10 names: -37%.
- Returns clipped at ±30%: gross Sharpe 0.15 (return a year 0.29% against 0.48%).
- Against the market: long side 1.81% a year (Sharpe 0.66), short side -1.34% (Sharpe -0.48; positive = its names lagged the market); long share 388%. Raw: long 9.68%, short -9.20%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 96% | 0.46% | 0.32 | 0.32 |
| mid | -76% | -0.37% | -0.25 | 0.35 |
| high | 81% | 0.39% | 0.35 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ARWR@2004-09-03 | ARWR | 0.138% | 28.8% | 1338 |
| CCXI@2012-02-08 | CCXI | -0.129% | -26.8% | 483 |
| ENDP@2004-01-02 | ENDP | 0.117% | 24.3% | 1948 |
| ARRY@2004-01-02 |  | -0.110% | -23.0% | 1023 |
| TEX@2004-01-02 | TEX | -0.106% | -22.1% | 2517 |
| FLDM@2011-02-10 | FLDM | 0.097% | 20.2% | 881 |
| WATT@2014-03-28 | WATT | -0.096% | -19.9% | 367 |
| W@2014-10-02 | W | 0.095% | 19.8% | 473 |
| SGMS@2004-01-02 | SGMS | -0.092% | -19.2% | 2436 |
| SSYS@2004-01-02 | SSYS | -0.091% | -19.0% | 2264 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00277 | 295.4% | 0.8185% | 17.1% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00337 | 230.9% | -0.7786% | -16.2% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00439 | 168.1% | -0.7373% | -15.4% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00412 | 130.4% | 0.5375% | 11.2% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00273 | 193.5% | -0.5282% | -11.0% |  |
| 2015-12-10 | BLT@2004-01-02 | BLT | 0.00621 | 84.2% | 0.5229% | 10.9% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00559 | 87.7% | -0.4902% | -10.2% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00381 | 120.1% | 0.4577% | 9.5% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00371 | 119.6% | 0.4435% | 9.2% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00339 | 130.0% | 0.4406% | 9.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.05 | -0.16 | 0.04 |

## Trials

Trials in this window, every evaluation counted: **46,608**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
