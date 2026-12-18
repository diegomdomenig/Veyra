# r2_al48_pat_grant_window_return__diff_quiet

AL48: market verdict on grant days, r_g = 3-day industry-adjusted return from the grant Tuesday / (sqrt 3 * sigma63), clipped +-4, usable from g+3; E_pat (5+ patents in 3 years); names in E without a grant week score 0; quiet grant weeks (mean dollar volume of g .. g+2 at or below the 63-session mean) against non-grant Tuesdays over 26 weeks.

Family AL, catalogue idea AL48; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.32** |
| Sharpe, gross, unsmoothed | 0.23 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.42 / 0.22 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.32 / 0.13 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -0% / 12% / -27% |
| rank IC (1 session ahead), mean | 0.0003 |
| IC information ratio, annualised | 0.14 |
| IC t-stat (Newey-West, 10 lags) | 0.43 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 23% |
| event IC (scored names only), mean / t-stat | 0.0002 / 0.28 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.70 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.32 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.02 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.02 |
| Sharpe, net, traded one session later | -0.01 |
| Sharpe, net of the cost model ($100M) | -0.33 |
| annual return, net of 5 bps | -0.03% |
| daily turnover | 2.7% |
| cost-model cost a year | 0.89% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.97% / -1.42% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 35% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.32 | 0.42 |
| best-gross half-life | 40 | 40 |
| Sharpe, gross, unsmoothed | 0.23 | 0.32 |
| residual Sharpe after momentum and reversal | 0.42 | 0.53 |
| Sharpe, gross, returns clipped at ±30% | 0.32 | 0.42 |
| rank IC x 100 | 0.03 | 0.09 |
| IC t-stat | 0.43 | 1.14 |
| P&L t-stat, gross, unsmoothed | 0.70 | 1.03 |
| Sharpe, gross, best-net half-life | 0.32 | 0.42 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.02 | 0.13 |
| best-net half-life | 40 | 40 |
| style R² | 0.11 | 0.21 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.32 | **0.42** | -0.12 | 0.03 | 0.10 |
| unsmoothed (h0) | 0.23 | 0.22 | -0.09 | 0.06 | 0.08 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | 0.06 | -0.11 | 0.00 | 0.01 | 0.01 | -0.31 | -0.02 | -0.09 | -0.05 | 0.09 | 0.12 | 0.12 | 0.13 | -0.08 | 0.11 | -0.04 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.42 | 0.23 | -0.70% | 0.83% | 6.5% |
| 2 | -0.24 | 0.27 | -0.41% | 0.61% | 4.8% |
| 5 | -0.15 | 0.28 | -0.26% | 0.49% | 3.9% |
| 10 | -0.11 | 0.29 | -0.18% | 0.43% | 3.4% |
| 20 | -0.07 | 0.29 | -0.13% | 0.38% | 3.0% |
| 40 | -0.02 | 0.32 | -0.03% | 0.34% | 2.7% |
| 60 | -0.04 | 0.28 | -0.07% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.03 | 0.02 | 0.03 | 0.01 | 0.02 | 0.01 | 0.01 | -0.00 | 0.01 | 0.00 | 0.00 | -0.01 | -0.01 | -0.01 | -0.01 | -0.01 | -0.01 | 0.01 | 0.01 | 0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.11 | 0.56 | 0.19 | 0.46 | -0.25 | 0.56 | 0.19 |
| 2013 | 0.69 | -0.04 | -0.42 | 0.69 | -0.09 | -0.04 | -0.42 |
| 2014 | 0.05 | -0.12 | -0.51 | 0.65 | -0.08 | -0.12 | -0.51 |
| 2015 | -0.17 | 0.52 | 0.16 | 0.12 | -0.58 | 0.52 | 0.16 |
| 2016 | 0.03 | 2.19 | 1.84 | 0.89 | 0.29 | 2.19 | 1.84 |
| 2017 | 0.09 | -1.22 | -1.57 | -0.17 | -0.87 | -1.22 | -1.57 |
| 2018 | -0.00 | 0.44 | 0.13 | -1.30 | -1.87 | 0.44 | 0.13 |
| 2019 | 0.18 | 1.63 | 1.31 | 1.55 | 0.94 | 1.63 | 1.31 |
| 2020 | -0.25 | 0.30 | -0.01 | 0.51 | -0.04 | 0.30 | -0.01 |
| 2021 | -0.19 | -1.06 | -1.37 | -0.91 | -1.51 | -1.06 | -1.37 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.32

- Top 1% of name-days: -0% of the gross P&L (12% of the absolute contributions); top 10 names: -27%.
- Returns clipped at ±30%: gross Sharpe 0.32 (return a year 0.54% against 0.57%).
- Against the market: long side 1.97% a year (Sharpe 0.85), short side -1.42% (Sharpe -0.54; positive = its names lagged the market); long share 355%. Raw: long 9.84%, short -9.27%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 106% | 0.60% | 0.57 | 0.26 |
| mid | -23% | -0.13% | -0.12 | 0.31 |
| high | 17% | 0.10% | 0.10 | 0.43 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PTCT@2013-06-20 | PTCT | 0.108% | 19.0% | 1826 |
| TEX@2004-01-02 | TEX | -0.090% | -16.0% | 2517 |
| PCYC@2004-01-02 |  | -0.084% | -14.9% | 857 |
| MRNA@2018-12-07 | MRNA | 0.083% | 14.6% | 525 |
| ARRY@2004-01-02 |  | -0.082% | -14.4% | 1023 |
| SGMS@2004-01-02 | SGMS | -0.079% | -14.0% | 2517 |
| HUN@2005-02-11 | HUN | -0.077% | -13.5% | 2517 |
| AVGO@2009-08-06 | AVGO | -0.071% | -12.6% | 2517 |
| MMSI@2004-01-02 | MMSI | 0.071% | 12.6% | 2517 |
| CPS@2013-10-17 | CPS | 0.070% | 12.3% | 1428 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00356 | 120.1% | 0.4272% | 7.6% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00213 | 199.7% | 0.4248% | 7.5% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00127 | 295.4% | 0.3754% | 6.6% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00185 | 168.1% | -0.3113% | -5.5% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.00280 | 99.8% | -0.2793% | -4.9% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00156 | 170.8% | 0.2666% | 4.7% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00275 | 95.1% | -0.2617% | -4.6% |  |
| 2015-04-24 | AERI@2013-10-25 | AERI | 0.00403 | -63.6% | -0.2568% | -4.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00174 | 145.0% | -0.2527% | -4.5% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00127 | 193.5% | 0.2460% | 4.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.23

- Top 1% of name-days: 19% of the gross P&L (11% of the absolute contributions); top 10 names: 44%.
- Returns clipped at ±30%: gross Sharpe 0.13 (return a year 0.21% against 0.38%).
- Against the market: long side 1.86% a year (Sharpe 0.80), short side -1.50% (Sharpe -0.59; positive = its names lagged the market); long share 511%. Raw: long 9.73%, short -9.35%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 136% | 0.52% | 0.49 | 0.25 |
| mid | -48% | -0.18% | -0.16 | 0.32 |
| high | 12% | 0.05% | 0.05 | 0.43 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PTCT@2013-06-20 | PTCT | 0.101% | 26.6% | 1826 |
| SGMS@2004-01-02 | SGMS | -0.093% | -24.5% | 2517 |
| CPS@2013-10-17 | CPS | 0.087% | 22.9% | 1428 |
| PANL@2004-01-02 | OLED | 0.072% | 18.9% | 2517 |
| ARRY@2004-01-02 |  | -0.069% | -18.2% | 1023 |
| AVII@2004-01-02 | SRPT | 0.069% | 18.2% | 2328 |
| MNK@2013-07-01 | MNK | -0.067% | -17.8% | 1302 |
| MMSI@2004-01-02 | MMSI | 0.067% | 17.8% | 2517 |
| EXAS@2004-01-02 | EXAS | 0.067% | 17.8% | 2511 |
| TEX@2004-01-02 | TEX | -0.066% | -17.3% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00212 | 295.4% | 0.6250% | 16.5% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00223 | 193.5% | 0.4324% | 11.4% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00219 | 168.1% | -0.3683% | -9.7% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00156 | 230.9% | -0.3604% | -9.5% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00269 | 130.4% | 0.3513% | 9.3% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00200 | 170.8% | 0.3411% | 9.0% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00166 | 199.7% | 0.3317% | 8.8% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00273 | 119.6% | 0.3266% | 8.6% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00236 | 130.0% | 0.3073% | 8.1% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00248 | 120.1% | 0.2980% | 7.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.07 | -0.06 | 0.09 |

## Trials

Trials in this window, every evaluation counted: **44,620**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
