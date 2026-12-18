# r2_al1_fda_decision_reaction_drift__ap_avol_d40

AL1: FDA material approvals and complete response letters, signed by the two-day industry-adjusted reaction RZ (ar[k-1] + ar[k] over sqrt 2 sigma63), from the session after; E_drug (approval or trial sponsor in the trailing 1,008 sessions) scores 0 without a live event; approvals only, volume-confirmed reactions (2x), x = clip(RZ, +-4), decayed over 40.

Family AL, catalogue idea AL1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.29** |
| Sharpe, gross, unsmoothed | -0.06 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.26 / -0.13 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.25 / -0.02 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 90% / 33% / 99% |
| rank IC (1 session ahead), mean | 0.0034 |
| IC information ratio, annualised | 0.32 |
| IC t-stat (Newey-West, 10 lags) | 0.75 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | n/a / n/a |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.17 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.29 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.20 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.20 |
| Sharpe, net, traded one session later | 0.22 |
| Sharpe, net of the cost model ($100M) | -0.14 |
| annual return, net of 5 bps | 1.59% |
| daily turnover | 4.1% |
| cost-model cost a year | 3.24% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.94% / 1.35% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 4% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.51.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.29 | 0.23 |
| best-gross half-life | 40 | 5 |
| Sharpe, gross, unsmoothed | -0.06 | -0.04 |
| residual Sharpe after momentum and reversal | 0.26 | 0.17 |
| Sharpe, gross, returns clipped at ±30% | 0.25 | 0.23 |
| rank IC x 100 | 0.34 | 0.23 |
| IC t-stat | 0.75 | 0.41 |
| P&L t-stat, gross, unsmoothed | -0.17 | -0.12 |
| Sharpe, gross, best-net half-life | 0.29 | 0.23 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.20 | 0.16 |
| best-net half-life | 40 | 5 |
| style R² | 0.01 | 0.01 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.29 | **0.26** | 0.05 | 0.05 | 0.00 |
| unsmoothed (h0) | -0.06 | -0.13 | 0.02 | 0.15 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.03 | -0.05 | 0.05 | -0.02 | -0.01 | 0.01 | -0.03 | 0.01 | 0.06 | -0.05 | 0.00 | 0.02 | 0.01 | -0.00 | 0.01 | 0.13 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.20 | -0.06 | -1.25% | 0.77% | 6.1% |
| 2 | -0.09 | 0.02 | -0.62% | 0.64% | 5.1% |
| 5 | 0.02 | 0.12 | 0.12% | 0.55% | 4.4% |
| 10 | 0.03 | 0.13 | 0.24% | 0.54% | 4.2% |
| 20 | -0.05 | 0.03 | -0.42% | 0.51% | 4.1% |
| 40 | 0.20 | 0.29 | 1.59% | 0.51% | 4.1% |
| 60 | 0.14 | 0.24 | 1.16% | 0.51% | 4.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.34 | 0.21 | 0.26 | 0.12 | 0.33 | 0.35 | 0.32 | 0.13 | -0.08 | 0.16 | 0.41 | 0.38 | 0.53 | 0.60 | 0.71 | 0.53 | 0.62 | 0.60 | 0.49 | 0.31 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 2.29 | 0.43 | 0.35 | 1.43 | 1.32 | 0.43 | 0.35 |
| 2013 | -7.64 | -0.08 | -0.15 | -1.68 | -1.72 | -0.08 | -0.15 |
| 2014 | -0.10 | -0.14 | -0.24 | -1.34 | -1.52 | -0.14 | -0.24 |
| 2015 | -0.77 | 1.93 | 1.81 | -0.03 | -0.20 | 1.93 | 1.81 |
| 2016 | 2.10 | 0.85 | 0.77 | 1.18 | 1.05 | 0.85 | 0.77 |
| 2017 | 1.40 | 0.58 | 0.47 | -0.32 | -0.51 | 0.58 | 0.47 |
| 2018 | 0.21 | -1.16 | -1.29 | 0.26 | 0.07 | -1.16 | -1.29 |
| 2019 | 0.42 | -0.51 | -0.57 | -0.68 | -0.81 | -0.51 | -0.57 |
| 2020 | 0.74 | 2.01 | 1.92 | 0.28 | 0.13 | 2.01 | 1.92 |
| 2021 | -1.56 | -0.93 | -1.02 | -0.95 | -1.10 | -0.93 | -1.02 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.29

- Top 1% of name-days: 90% of the gross P&L (33% of the absolute contributions); top 10 names: 99%.
- Returns clipped at ±30%: gross Sharpe 0.25 (return a year 1.92% against 2.31%).
- Against the market: long side 0.94% a year (Sharpe 0.10), short side 1.35% (Sharpe 0.16; positive = its names lagged the market); long share 41%. Raw: long 7.50%, short -5.19%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 44% | 1.02% | 0.26 | 0.16 |
| mid | -26% | -0.59% | -0.12 | 0.20 |
| high | 81% | 1.87% | 0.31 | 0.45 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| REGN@2004-01-02 | REGN | 1.044% | 45.2% | 2048 |
| ANAC@2010-11-24 |  | -1.032% | -44.7% | 353 |
| VVUS@2004-01-02 | VVUS | -0.946% | -41.0% | 433 |
| EXEL@2004-01-02 | EXEL | 0.799% | 34.6% | 1367 |
| VNDA@2006-04-12 | VNDA | 0.766% | 33.2% | 1755 |
| VRTX@2004-01-02 | VRTX | 0.683% | 29.6% | 2048 |
| PCYC@2004-01-02 |  | 0.568% | 24.6% | 662 |
| KPTI@2013-11-06 | KPTI | -0.512% | -22.2% | 1406 |
| IMMU@2004-01-02 |  | 0.501% | 21.7% | 363 |
| ALNY@2004-05-28 | ALNY | 0.414% | 17.9% | 2048 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-05-07 | VRTX@2004-01-02 | VRTX | 0.09735 | 55.4% | 5.3891% | 23.4% |  |
| 2012-11-06 | VVUS@2004-01-02 | VVUS | 0.14664 | -20.9% | -3.0700% | -13.3% |  |
| 2020-03-17 | BPMC@2015-04-30 | BPMC | 0.14945 | 20.1% | 3.0007% | 13.0% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.02820 | 98.0% | 2.7633% | 12.0% |  |
| 2014-01-07 | PCYC@2004-01-02 | PCYC | 0.13341 | 19.8% | 2.6464% | 11.5% |  |
| 2019-05-16 | EOLS@2018-02-08 | EOLS | 0.15178 | -17.4% | -2.6444% | -11.5% |  |
| 2021-06-07 | BIIB@2004-01-02 | BIIB | 0.06859 | 38.3% | 2.6299% | 11.4% |  |
| 2016-08-25 | VNDA@2006-04-12 | VNDA | 0.12374 | 20.6% | 2.5485% | 11.1% |  |
| 2019-06-05 | EOLS@2018-02-08 | EOLS | 0.15188 | 16.2% | 2.4611% | 10.7% |  |
| 2012-10-31 | VVUS@2004-01-02 | VVUS | 0.15846 | -15.1% | -2.3927% | -10.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.06

- Top 1% of name-days: -59% of the gross P&L (41% of the absolute contributions); top 10 names: 356%.
- Returns clipped at ±30%: gross Sharpe -0.02 (return a year -0.13% against -0.37%).
- Against the market: long side -0.80% a year (Sharpe -0.12), short side 0.42% (Sharpe 0.06; positive = its names lagged the market); long share 210%. Raw: long 2.44%, short -2.82%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 131% | -0.49% | -0.13 | 0.09 |
| mid | 234% | -0.87% | -0.22 | 0.10 |
| high | -265% | 0.99% | 0.23 | 0.23 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BPMC@2015-04-30 | BPMC | -0.678% | 181.5% | 361 |
| PCYC@2004-01-02 | PCYC | -0.605% | 161.8% | 215 |
| HRTX@2014-01-23 | HRTX | -0.592% | 158.4% | 841 |
| EPZM@2013-05-31 | EPZM | 0.538% | -144.0% | 869 |
| REGN@2004-01-02 | REGN | 0.481% | -128.8% | 1070 |
| RDUS@2014-06-06 | RDUS | -0.458% | 122.6% | 855 |
| EOLS@2018-02-08 | EOLS | -0.446% | 119.5% | 106 |
| SGEN@2004-01-02 | SGEN | 0.427% | -114.3% | 1070 |
| ALNY@2004-05-28 | ALNY | 0.395% | -105.6% | 1070 |
| ANAC@2010-11-24 |  | -0.391% | 104.8% | 135 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-02-24 | EPZM@2013-05-31 | EPZM | -0.19680 | -13.0% | 2.5629% | -68.7% |  |
| 2020-03-17 | EPZM@2013-05-31 | EPZM | -0.12109 | 20.6% | -2.4903% | 66.7% |  |
| 2020-03-16 | ESPR@2013-06-26 | ESPR | -0.12091 | -20.3% | 2.4547% | -65.8% |  |
| 2021-05-27 | APLS@2017-11-09 | APLS | 0.24061 | 10.1% | 2.4210% | -64.9% |  |
| 2020-03-12 | ESPR@2013-06-26 | ESPR | -0.11928 | -18.5% | 2.2090% | -59.2% |  |
| 2019-01-07 | CHRS@2014-11-06 | CHRS | -0.11908 | 18.2% | -2.1701% | 58.2% |  |
| 2020-12-03 | RYTM@2017-10-05 | RYTM | 0.20135 | -9.4% | -1.9002% | 50.9% |  |
| 2012-11-16 | REGN@2004-01-02 | REGN | -0.17569 | 10.7% | -1.8769% | 50.3% |  |
| 2018-11-09 | CHRS@2014-11-06 | CHRS | -0.11931 | -15.7% | 1.8752% | -50.2% |  |
| 2012-01-10 | REGN@2004-01-02 | REGN | 0.13650 | 13.7% | 1.8678% | -50.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.64 | 0.70 | 0.57 |

## Trials

Trials in this window, every evaluation counted: **18,300**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
