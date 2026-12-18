# r2_al48_pat_grant_window_return__placebo_posdm

AL48: market verdict on grant days, r_g = 3-day industry-adjusted return from the grant Tuesday / (sqrt 3 * sigma63), clipped +-4, usable from g+3; E_pat (5+ patents in 3 years); names in E without a grant week score 0; sum (max(r_g, 0) - 1 / sqrt(2 pi)) / sqrt(weeks) over 26 weeks; PLACEBO: the company's non-grant Tuesdays in place of its grant weeks.

Family AL, catalogue idea AL48; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.27** |
| Sharpe, gross, unsmoothed | -0.06 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.00 / -0.20 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.22 / -0.04 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -117% / 13% / 33% |
| rank IC (1 session ahead), mean | 0.0033 |
| IC information ratio, annualised | 0.89 |
| IC t-stat (Newey-West, 10 lags) | 2.94 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 10% |
| event IC (scored names only), mean / t-stat | 0.0032 / 2.70 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.20 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.27 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.07 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.07 |
| Sharpe, net, traded one session later | 0.06 |
| Sharpe, net of the cost model ($100M) | -0.14 |
| annual return, net of 5 bps | 0.20% |
| daily turnover | 2.7% |
| cost-model cost a year | 0.94% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.92% / -1.14% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 35% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.27 | 0.13 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.06 | -0.19 |
| residual Sharpe after momentum and reversal | -0.00 | 0.06 |
| Sharpe, gross, returns clipped at ±30% | 0.22 | 0.12 |
| rank IC x 100 | 0.33 | 0.39 |
| IC t-stat | 2.94 | 2.87 |
| P&L t-stat, gross, unsmoothed | -0.20 | -0.61 |
| Sharpe, gross, best-net half-life | 0.27 | 0.13 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.07 | -0.03 |
| best-net half-life | 60 | 60 |
| style R² | 0.58 | 0.65 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.27 | **-0.00** | 0.48 | -0.01 | 0.58 |
| unsmoothed (h0) | -0.06 | -0.20 | 0.34 | -0.12 | 0.42 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.09 | 0.13 | 0.04 | -0.08 | 0.00 | 0.73 | -0.03 | 0.29 | 0.18 | -0.27 | -0.24 | -0.24 | -0.17 | 0.21 | 0.58 | -0.28 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.52 | -0.06 | -1.31% | 0.90% | 7.2% |
| 2 | -0.36 | -0.01 | -0.90% | 0.62% | 4.9% |
| 5 | -0.22 | 0.07 | -0.56% | 0.50% | 3.9% |
| 10 | -0.13 | 0.14 | -0.33% | 0.43% | 3.4% |
| 20 | -0.04 | 0.20 | -0.11% | 0.38% | 3.0% |
| 40 | 0.02 | 0.24 | 0.05% | 0.35% | 2.8% |
| 60 | 0.07 | 0.27 | 0.20% | 0.33% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.33 | 0.34 | 0.34 | 0.34 | 0.35 | 0.34 | 0.36 | 0.38 | 0.38 | 0.38 | 0.38 | 0.39 | 0.39 | 0.40 | 0.39 | 0.37 | 0.38 | 0.37 | 0.39 | 0.38 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.01 | 1.29 | 1.02 | 0.23 | -0.44 | 1.29 | 1.02 |
| 2013 | 0.09 | 1.52 | 1.22 | 1.37 | 0.68 | 1.52 | 1.22 |
| 2014 | -0.16 | -0.84 | -1.13 | -1.61 | -2.20 | -0.84 | -1.13 |
| 2015 | 0.82 | 1.25 | 1.03 | 0.10 | -0.39 | 1.25 | 1.03 |
| 2016 | -0.16 | -2.52 | -2.80 | -1.87 | -2.44 | -2.52 | -2.80 |
| 2017 | 0.23 | 0.48 | 0.27 | 0.24 | -0.23 | 0.48 | 0.27 |
| 2018 | 0.79 | 0.58 | 0.37 | 1.12 | 0.69 | 0.58 | 0.37 |
| 2019 | 0.21 | -0.51 | -0.68 | -0.39 | -0.78 | -0.51 | -0.68 |
| 2020 | 1.01 | 0.84 | 0.69 | 0.32 | 0.01 | 0.84 | 0.69 |
| 2021 | 0.44 | 0.26 | 0.08 | -0.42 | -0.85 | 0.26 | 0.08 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.27

- Top 1% of name-days: -117% of the gross P&L (13% of the absolute contributions); top 10 names: 33%.
- Returns clipped at ±30%: gross Sharpe 0.22 (return a year 0.62% against 0.78%).
- Against the market: long side 1.92% a year (Sharpe 0.59), short side -1.14% (Sharpe -0.51; positive = its names lagged the market); long share 246%. Raw: long 9.78%, short -9.00%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -28% | -0.22% | -0.16 | 0.27 |
| mid | 120% | 0.94% | 0.57 | 0.32 |
| high | 8% | 0.06% | 0.04 | 0.41 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.136% | -17.4% | 2517 |
| PCYC@2004-01-02 |  | 0.124% | 15.8% | 857 |
| ESPR@2013-06-26 | ESPR | -0.087% | -11.1% | 1220 |
| ENPH@2012-03-30 | ENPH | 0.083% | 10.6% | 989 |
| MRNA@2018-12-07 | MRNA | -0.077% | -9.8% | 525 |
| TEX@2004-01-02 | TEX | 0.074% | 9.4% | 2517 |
| COUP@2016-10-06 | COUP | 0.073% | 9.4% | 788 |
| ARWR@2004-09-03 | ARWR | 0.072% | 9.2% | 1389 |
| RNG@2013-09-27 | RNG | 0.066% | 8.4% | 1616 |
| MPWR@2004-11-19 | MPWR | 0.065% | 8.4% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00328 | 199.7% | 0.6550% | 8.4% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00182 | 281.1% | 0.5121% | 6.6% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00245 | 172.2% | 0.4220% | 5.4% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00251 | 168.1% | 0.4219% | 5.4% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00278 | 130.0% | -0.3616% | -4.6% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00115 | 295.4% | -0.3400% | -4.4% |  |
| 2017-01-09 | ARIA@2004-01-02 | ARIA | 0.00385 | 72.9% | 0.2805% | 3.6% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00140 | 193.5% | 0.2714% | 3.5% |  |
| 2015-12-10 | BLT@2004-01-02 | BLT | -0.00301 | 84.2% | -0.2538% | -3.2% |  |
| 2020-09-08 | CRBP@2015-04-16 | CRBP | 0.00322 | -75.9% | -0.2442% | -3.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.06

- Top 1% of name-days: 827% of the gross P&L (12% of the absolute contributions); top 10 names: -35%.
- Returns clipped at ±30%: gross Sharpe -0.04 (return a year -0.10% against -0.16%).
- Against the market: long side 1.42% a year (Sharpe 0.47), short side -1.57% (Sharpe -0.69; positive = its names lagged the market); long share -953%. Raw: long 9.28%, short -9.43%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 299% | -0.47% | -0.39 | 0.27 |
| mid | -248% | 0.39% | 0.28 | 0.32 |
| high | 49% | -0.08% | -0.06 | 0.41 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PTCT@2013-06-20 | PTCT | -0.119% | 75.4% | 1826 |
| TSLA@2010-06-29 | TSLA | -0.086% | 54.1% | 2517 |
| PCYC@2004-01-02 |  | 0.076% | -48.1% | 857 |
| WVE@2015-11-11 | WVE | -0.068% | 43.0% | 632 |
| WATT@2014-03-28 | WATT | 0.064% | -40.3% | 669 |
| ANAC@2010-11-24 |  | 0.063% | -40.0% | 568 |
| AAOI@2013-09-26 | AAOI | 0.063% | -39.7% | 1553 |
| TASR@2004-01-02 | AXON | 0.062% | -39.4% | 2266 |
| FOSL@2004-01-02 | FOSL | 0.062% | -39.2% | 668 |
| INSM@2004-01-02 | INSM | -0.062% | 39.2% | 1963 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00239 | 295.4% | -0.7074% | 44.8% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00292 | 170.8% | -0.4993% | 31.6% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00296 | 168.1% | 0.4973% | -31.5% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00151 | 281.1% | 0.4239% | -26.9% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00210 | 199.7% | 0.4187% | -26.5% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00240 | 172.2% | 0.4137% | -26.2% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00220 | 171.6% | -0.3776% | 23.9% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00280 | 130.0% | -0.3647% | 23.1% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00235 | 130.4% | 0.3061% | -19.4% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | 0.00434 | 68.6% | 0.2976% | -18.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.21 | 0.45 | 0.31 |

## Trials

Trials in this window, every evaluation counted: **43,416**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
