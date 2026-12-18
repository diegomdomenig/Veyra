# r2_fl31_voluntary_disclosure_abnormal__sil_mean

FL31 silence, ranked only among the firms it covers (others neutral): -min(sessions since the firm's last voluntary 8-K / its mean gap (504 / its count on rows t-504 .. t-1), 5), for firms with 6+ voluntary 8-Ks on rows t-504 .. t-1.

Family FL, catalogue idea FL31; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.81** |
| Sharpe, gross, unsmoothed | 0.17 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.80 / 0.17 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.72 / 0.17 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 19% / 17% / 2% |
| rank IC (1 session ahead), mean | 0.0004 |
| IC information ratio, annualised | 0.29 |
| IC t-stat (Newey-West, 10 lags) | 0.95 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0005 / 0.77 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.57 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.81 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.43 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.43 |
| Sharpe, net, traded one session later | 0.42 |
| Sharpe, net of the cost model ($100M) | 0.05 |
| annual return, net of 5 bps | 0.77% |
| daily turnover | 3.3% |
| cost-model cost a year | 1.10% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.36% / 1.08% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.97.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.81 | 0.66 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.17 | 0.02 |
| residual Sharpe after momentum and reversal | 0.80 | 0.73 |
| Sharpe, gross, returns clipped at ±30% | 0.72 | 0.56 |
| rank IC x 100 | 0.04 | 0.02 |
| IC t-stat | 0.95 | 0.39 |
| P&L t-stat, gross, unsmoothed | 0.57 | 0.05 |
| Sharpe, gross, best-net half-life | 0.81 | 0.66 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.43 | 0.31 |
| best-net half-life | 60 | 60 |
| style R² | 0.07 | 0.11 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.81 | **0.80** | 0.06 | -0.02 | 0.03 |
| unsmoothed (h0) | 0.17 | 0.17 | 0.05 | -0.03 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.07 | -0.02 | -0.02 | 0.07 | -0.18 | 0.15 | 0.01 | 0.05 | 0.07 | -0.05 | -0.07 | -0.02 | -0.10 | 0.04 | 0.07 | 0.49 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.00 | 0.17 | -1.56% | 1.58% | 12.6% |
| 2 | -0.54 | 0.33 | -0.82% | 1.08% | 8.5% |
| 5 | -0.29 | 0.44 | -0.45% | 0.87% | 6.9% |
| 10 | -0.06 | 0.55 | -0.10% | 0.72% | 5.7% |
| 20 | 0.18 | 0.69 | 0.30% | 0.58% | 4.6% |
| 40 | 0.35 | 0.77 | 0.61% | 0.47% | 3.7% |
| 60 | 0.43 | 0.81 | 0.77% | 0.42% | 3.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.04 | 0.08 | 0.09 | 0.11 | 0.14 | 0.12 | 0.11 | 0.11 | 0.09 | 0.10 | 0.09 | 0.11 | 0.11 | 0.13 | 0.10 | 0.13 | 0.12 | 0.13 | 0.12 | 0.10 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.13 | 1.25 | 0.88 | 0.40 | -0.92 | 1.25 | 0.88 |
| 2013 | -0.01 | 0.78 | 0.29 | -0.48 | -1.98 | 0.78 | 0.29 |
| 2014 | -0.03 | 0.90 | 0.49 | -0.97 | -2.46 | 0.90 | 0.49 |
| 2015 | 0.11 | 1.08 | 0.68 | 0.85 | -0.35 | 1.08 | 0.68 |
| 2016 | 0.04 | 1.13 | 0.74 | 0.69 | -0.51 | 1.13 | 0.74 |
| 2017 | -0.03 | -0.14 | -0.57 | -0.56 | -1.81 | -0.14 | -0.57 |
| 2018 | 0.25 | 1.51 | 1.12 | 1.10 | -0.04 | 1.51 | 1.12 |
| 2019 | -0.13 | 0.91 | 0.49 | 0.31 | -0.81 | 0.91 | 0.49 |
| 2020 | -0.09 | 0.22 | -0.10 | -0.66 | -1.62 | 0.22 | -0.10 |
| 2021 | 0.16 | 0.76 | 0.46 | 0.81 | -0.11 | 0.76 | 0.46 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.81

- Top 1% of name-days: 19% of the gross P&L (17% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe 0.72 (return a year 1.16% against 1.44%).
- Against the market: long side 0.36% a year (Sharpe 0.26), short side 1.08% (Sharpe 0.67; positive = its names lagged the market); long share 25%. Raw: long 8.21%, short -6.77%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 80% | 1.15% | 1.06 | 0.29 |
| mid | -1% | -0.01% | -0.01 | 0.32 |
| high | 21% | 0.30% | 0.25 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | 0.137% | 9.5% | 464 |
| AMC@2013-12-18 | AMC | -0.109% | -7.6% | 1305 |
| GME@2004-01-02 | GME | -0.103% | -7.1% | 2285 |
| PBYI@2012-10-19 | PBYI | 0.097% | 6.7% | 1951 |
| MARA@2014-07-28 | MARA | 0.079% | 5.5% | 251 |
| LCC@2005-09-27 | AAL | -0.078% | -5.4% | 2516 |
| OMI@2004-01-02 | OMI | 0.072% | 5.0% | 506 |
| WMS@2014-07-25 | WMS | -0.071% | -5.0% | 1365 |
| AXSM@2015-11-19 | AXSM | 0.068% | 4.8% | 695 |
| SEDG@2015-03-26 | SEDG | -0.064% | -4.5% | 755 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00377 | 295.4% | 1.1150% | 7.8% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00480 | 199.7% | 0.9578% | 6.7% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | -0.00520 | 92.5% | -0.4805% | -3.3% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | 0.00519 | 86.9% | 0.4508% | 3.1% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00256 | 171.6% | -0.4393% | -3.1% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00422 | 95.2% | -0.4015% | -2.8% |  |
| 2020-05-12 | NVAX@2004-01-02 | NVAX | 0.00501 | 62.5% | 0.3133% | 2.2% |  |
| 2020-07-21 | OMI@2004-01-02 | OMI | 0.00370 | 81.4% | 0.3008% | 2.1% |  |
| 2021-03-01 | CATS@2017-04-26 | OTRK | -0.00615 | -46.4% | 0.2849% | 2.0% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00206 | 134.8% | -0.2774% | -1.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.17

- Top 1% of name-days: -42% of the gross P&L (12% of the absolute contributions); top 10 names: 52%.
- Returns clipped at ±30%: gross Sharpe 0.17 (return a year 0.24% against 0.27%).
- Against the market: long side -0.68% a year (Sharpe -0.47), short side 0.95% (Sharpe 0.61; positive = its names lagged the market); long share -250%. Raw: long 7.18%, short -6.91%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 202% | 0.54% | 0.54 | 0.29 |
| mid | -106% | -0.28% | -0.26 | 0.32 |
| high | 4% | 0.01% | 0.01 | 0.40 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MGNX@2013-10-10 | MGNX | 0.094% | 35.0% | 713 |
| NLNK@2011-11-11 | NLNK | -0.074% | -27.5% | 1049 |
| SM@2004-01-02 | SM | 0.072% | 26.7% | 2307 |
| VIA.B@2004-01-02 | VIAC | 0.070% | 26.3% | 884 |
| ZGNX@2010-11-23 | ZGNX | -0.070% | -26.1% | 1574 |
| AMC@2013-12-18 | AMC | -0.057% | -21.4% | 1305 |
| X@2004-01-02 | X | 0.057% | 21.3% | 1415 |
| ATI@2004-01-02 | ATI | -0.057% | -21.2% | 2290 |
| ESPR@2013-06-26 | ESPR | 0.052% | 19.4% | 1599 |
| ZONA@2004-01-02 | RPRX | 0.052% | 19.4% | 674 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00335 | 230.9% | 0.7746% | 28.9% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00238 | 199.7% | 0.4753% | 17.8% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00252 | 172.2% | -0.4345% | -16.2% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00180 | 171.6% | -0.3088% | -11.5% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00176 | 170.8% | -0.3014% | -11.3% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00150 | 193.5% | -0.2904% | -10.9% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00266 | 95.2% | -0.2531% | -9.5% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | 0.00246 | 96.0% | 0.2358% | 8.8% |  |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | 0.00266 | -85.4% | -0.2274% | -8.5% | yes |
| 2015-06-01 | IMGN@2004-01-02 | IMGN | 0.00310 | 71.9% | 0.2229% | 8.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.15 | -0.01 | 0.01 |

## Trials

Trials in this window, every evaluation counted: **32,692**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
