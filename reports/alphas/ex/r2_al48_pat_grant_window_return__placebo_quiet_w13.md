# r2_al48_pat_grant_window_return__placebo_quiet_w13

AL48: market verdict on grant days, r_g = 3-day industry-adjusted return from the grant Tuesday / (sqrt 3 * sigma63), clipped +-4, usable from g+3; E_pat (5+ patents in 3 years); names in E without a grant week score 0; G over 13 weeks, quiet windows only; PLACEBO: the company's non-grant Tuesdays in place of its grant weeks (quiet ones).

Family AL, catalogue idea AL48; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.33** |
| Sharpe, gross, unsmoothed | -0.42 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.16 / -0.46 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.23 / -0.53 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -195% / 13% / 40% |
| rank IC (1 session ahead), mean | 0.0023 |
| IC information ratio, annualised | 0.72 |
| IC t-stat (Newey-West, 10 lags) | 2.38 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 15% |
| event IC (scored names only), mean / t-stat | 0.0021 / 1.94 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.32 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.33 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.08 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.08 |
| Sharpe, net, traded one session later | 0.11 |
| Sharpe, net of the cost model ($100M) | -0.19 |
| annual return, net of 5 bps | 0.22% |
| daily turnover | 3.1% |
| cost-model cost a year | 1.10% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.81% / -0.94% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 35% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.33 | 0.20 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.42 | -0.52 |
| residual Sharpe after momentum and reversal | 0.16 | 0.23 |
| Sharpe, gross, returns clipped at ±30% | 0.23 | 0.15 |
| rank IC x 100 | 0.23 | 0.25 |
| IC t-stat | 2.38 | 2.25 |
| P&L t-stat, gross, unsmoothed | -1.32 | -1.70 |
| Sharpe, gross, best-net half-life | 0.33 | 0.20 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.08 | 0.00 |
| best-net half-life | 60 | 60 |
| style R² | 0.43 | 0.50 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.33 | **0.16** | 0.37 | -0.03 | 0.40 |
| unsmoothed (h0) | -0.42 | -0.46 | 0.20 | -0.13 | 0.21 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.11 | 0.09 | 0.07 | -0.07 | -0.06 | 0.59 | 0.03 | 0.34 | 0.16 | -0.31 | -0.27 | -0.23 | -0.21 | 0.23 | 0.43 | -0.09 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.04 | -0.42 | -2.32% | 1.13% | 9.0% |
| 2 | -0.75 | -0.26 | -1.67% | 0.84% | 6.7% |
| 5 | -0.49 | -0.09 | -1.11% | 0.66% | 5.2% |
| 10 | -0.29 | 0.06 | -0.67% | 0.55% | 4.4% |
| 20 | -0.12 | 0.18 | -0.29% | 0.48% | 3.8% |
| 40 | -0.00 | 0.26 | -0.00% | 0.42% | 3.3% |
| 60 | 0.08 | 0.33 | 0.22% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.23 | 0.28 | 0.27 | 0.30 | 0.29 | 0.29 | 0.32 | 0.35 | 0.39 | 0.38 | 0.40 | 0.41 | 0.41 | 0.43 | 0.44 | 0.40 | 0.40 | 0.43 | 0.44 | 0.46 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.39 | 0.39 | 0.09 | -2.57 | -3.35 | 0.39 | 0.09 |
| 2013 | -0.35 | -1.73 | -2.07 | -3.11 | -4.03 | -1.73 | -2.07 |
| 2014 | 0.18 | -0.36 | -0.75 | -0.11 | -0.89 | -0.36 | -0.75 |
| 2015 | 0.46 | 0.94 | 0.70 | -0.10 | -0.71 | 0.94 | 0.70 |
| 2016 | 0.25 | 0.62 | 0.34 | 0.05 | -0.62 | 0.62 | 0.34 |
| 2017 | 0.17 | 0.61 | 0.32 | -0.13 | -0.78 | 0.61 | 0.32 |
| 2018 | 0.72 | 0.61 | 0.39 | 0.34 | -0.22 | 0.61 | 0.39 |
| 2019 | 0.22 | 0.45 | 0.25 | 0.67 | 0.04 | 0.45 | 0.25 |
| 2020 | 0.64 | 0.68 | 0.50 | -0.42 | -0.85 | 0.68 | 0.50 |
| 2021 | 0.37 | 0.15 | -0.07 | -0.16 | -0.80 | 0.15 | -0.07 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.33

- Top 1% of name-days: -195% of the gross P&L (13% of the absolute contributions); top 10 names: 40%.
- Returns clipped at ±30%: gross Sharpe 0.23 (return a year 0.58% against 0.86%).
- Against the market: long side 1.81% a year (Sharpe 0.59), short side -0.94% (Sharpe -0.42; positive = its names lagged the market); long share 208%. Raw: long 9.66%, short -8.80%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -22% | -0.19% | -0.13 | 0.28 |
| mid | 103% | 0.89% | 0.57 | 0.32 |
| high | 19% | 0.16% | 0.14 | 0.40 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PCYC@2004-01-02 |  | 0.098% | 11.3% | 857 |
| AVII@2004-01-02 | SRPT | 0.092% | 10.7% | 2328 |
| ROKU@2017-09-28 | ROKU | -0.085% | -9.9% | 819 |
| STMP@2004-01-02 |  | 0.080% | 9.2% | 2475 |
| ANAC@2010-11-24 |  | 0.076% | 8.8% | 568 |
| DVAX@2004-02-19 | DVAX | 0.076% | 8.8% | 1029 |
| INHX@2004-06-04 |  | 0.076% | 8.8% | 40 |
| ICPT@2012-10-11 | ICPT | -0.075% | -8.7% | 2014 |
| LPSN@2004-01-02 | LPSN | 0.072% | 8.4% | 1861 |
| ALKS@2004-01-02 | ALKS | -0.068% | -7.8% | 2492 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00538 | 140.1% | 0.7535% | 8.8% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00365 | 199.7% | 0.7288% | 8.5% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00247 | 193.5% | 0.4781% | 5.6% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00156 | 295.4% | 0.4598% | 5.3% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00323 | 130.0% | -0.4206% | -4.9% |  |
| 2013-09-25 | MAKO@2008-02-14 | MAKO | -0.00507 | 82.2% | -0.4165% | -4.8% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00178 | 230.9% | 0.4108% | 4.8% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00330 | 120.1% | 0.3960% | 4.6% |  |
| 2016-01-20 | ZFGN@2014-06-19 | ZFGN | 0.00488 | 78.6% | 0.3838% | 4.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00246 | 145.0% | -0.3561% | -4.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.42

- Top 1% of name-days: 156% of the gross P&L (12% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe -0.53 (return a year -1.12% against -0.93%).
- Against the market: long side 0.80% a year (Sharpe 0.29), short side -1.73% (Sharpe -0.77; positive = its names lagged the market); long share -87%. Raw: long 8.66%, short -9.60%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 60% | -0.56% | -0.44 | 0.28 |
| mid | -26% | 0.24% | 0.19 | 0.32 |
| high | 66% | -0.61% | -0.60 | 0.40 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RDYN@2006-06-28 | CSII | -0.090% | 9.7% | 1616 |
| GBT@2015-08-12 | GBT | -0.071% | 7.6% | 1200 |
| ARM@2004-01-02 | MTOR | 0.070% | -7.5% | 2289 |
| NKTR@2004-01-02 | NKTR | 0.067% | -7.1% | 2517 |
| IRBT@2005-11-09 | IRBT | 0.064% | -6.9% | 2517 |
| CROX@2006-02-08 | CROX | -0.061% | 6.5% | 2517 |
| W@2014-10-02 | W | -0.060% | 6.4% | 473 |
| MNK@2013-07-01 | MNK | 0.058% | -6.2% | 1302 |
| WATT@2014-03-28 | WATT | 0.058% | -6.2% | 669 |
| MTSC@2004-01-02 |  | -0.057% | 6.1% | 2348 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00234 | 230.9% | 0.5408% | -5.8% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00304 | 172.2% | 0.5233% | -5.6% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00268 | 193.5% | 0.5182% | -5.6% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00157 | 295.4% | 0.4638% | -5.0% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00208 | 199.7% | 0.4158% | -4.5% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00228 | 168.1% | 0.3840% | -4.1% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00198 | 170.8% | 0.3383% | -3.6% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00225 | 140.1% | 0.3150% | -3.4% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00261 | 120.1% | 0.3134% | -3.4% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00296 | 97.6% | -0.2894% | 3.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.08 | 0.28 | 0.23 |

## Trials

Trials in this window, every evaluation counted: **45,404**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
