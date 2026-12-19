# r2_al1_fda_decision_reaction_drift__ap_avol_nomap

AL1: FDA material approvals and complete response letters, signed by the two-day industry-adjusted reaction RZ (ar[k-1] + ar[k] over sqrt 2 sigma63), from the session after; E_drug (approval or trial sponsor in the trailing 1,008 sessions) scores 0 without a live event; approvals only, volume-confirmed reactions (2x), x = clip(RZ, +-4), decayed over 20, on the sponsor mapping without the abbreviation rule.

Family AL, catalogue idea AL1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.58** |
| Sharpe, gross, unsmoothed | 0.26 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.52 / 0.22 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.52 / 0.24 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 99% / 36% / 103% |
| rank IC (1 session ahead), mean | 0.0037 |
| IC information ratio, annualised | 0.32 |
| IC t-stat (Newey-West, 10 lags) | 0.36 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | n/a / n/a |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.81 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.58 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.51 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.51 |
| Sharpe, net, traded one session later | 0.52 |
| Sharpe, net of the cost model ($100M) | 0.25 |
| annual return, net of 5 bps | 3.80% |
| daily turnover | 3.0% |
| cost-model cost a year | 2.32% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 3.26% / 1.00% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 1% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.58 | 0.56 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.26 | 0.23 |
| residual Sharpe after momentum and reversal | 0.52 | 0.49 |
| Sharpe, gross, returns clipped at ±30% | 0.52 | 0.48 |
| rank IC x 100 | 0.37 | 0.24 |
| IC t-stat | 0.36 | 0.22 |
| P&L t-stat, gross, unsmoothed | 0.81 | 0.74 |
| Sharpe, gross, best-net half-life | 0.58 | 0.56 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.51 | 0.51 |
| best-net half-life | 60 | 60 |
| style R² | 0.02 | 0.02 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.58 | **0.52** | 0.08 | 0.12 | 0.01 |
| unsmoothed (h0) | 0.26 | 0.22 | -0.01 | 0.05 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | 0.03 | -0.07 | 0.04 | -0.01 | -0.01 | 0.03 | -0.05 | 0.02 | 0.05 | -0.04 | 0.01 | 0.03 | 0.04 | 0.01 | 0.02 | 0.39 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.14 | 0.26 | 0.48% | 0.38% | 3.0% |
| 2 | 0.09 | 0.19 | 0.36% | 0.34% | 2.7% |
| 5 | 0.24 | 0.33 | 1.06% | 0.34% | 2.7% |
| 10 | 0.24 | 0.31 | 1.25% | 0.34% | 2.7% |
| 20 | 0.04 | 0.12 | 0.24% | 0.34% | 2.7% |
| 40 | 0.29 | 0.36 | 1.97% | 0.36% | 2.8% |
| 60 | 0.51 | 0.58 | 3.80% | 0.38% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.37 | 0.72 | 1.54 | 1.35 | 1.06 | 0.47 | -0.08 | -0.32 | -0.97 | -0.93 | -0.59 | -0.90 | -0.72 | -0.49 | -0.03 | 0.52 | 0.56 | 0.60 | 1.05 | 0.85 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 4.25 | 1.19 | 1.10 | 0.01 | -0.09 | 1.19 | 1.10 |
| 2013 | nan | 0.48 | 0.41 | n/a | n/a | 0.48 | 0.41 |
| 2014 | 1.36 | -1.12 | -1.19 | -2.00 | -2.09 | -1.12 | -1.19 |
| 2015 | nan | 0.27 | 0.23 | n/a | n/a | 0.27 | 0.23 |
| 2016 | 11.13 | 1.74 | 1.67 | 2.63 | 2.60 | 1.74 | 1.67 |
| 2017 | -2.52 | 0.38 | 0.31 | 1.02 | 0.86 | 0.38 | 0.31 |
| 2018 | 0.03 | -0.25 | -0.36 | -0.37 | -0.56 | -0.25 | -0.36 |
| 2019 | nan | -0.50 | -0.57 | n/a | n/a | -0.50 | -0.57 |
| 2020 | 0.09 | 1.57 | 1.49 | 0.42 | 0.23 | 1.57 | 1.49 |
| 2021 | -1.46 | 0.68 | 0.59 | 0.27 | 0.10 | 0.68 | 0.59 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.58

- Top 1% of name-days: 99% of the gross P&L (36% of the absolute contributions); top 10 names: 103%.
- Returns clipped at ±30%: gross Sharpe 0.52 (return a year 3.69% against 4.33%).
- Against the market: long side 3.26% a year (Sharpe 0.41), short side 1.00% (Sharpe 0.12; positive = its names lagged the market); long share 77%. Raw: long 8.68%, short -4.35%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 40% | 1.73% | 0.45 | 0.13 |
| mid | 25% | 1.07% | 0.26 | 0.13 |
| high | 35% | 1.53% | 0.26 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| EXEL@2004-01-02 | EXEL | 1.139% | 26.3% | 1242 |
| REGN@2004-01-02 | REGN | 0.947% | 21.9% | 1571 |
| EPZM@2013-05-31 | EPZM | 0.869% | 20.1% | 1109 |
| VNDA@2006-04-12 | VNDA | 0.858% | 19.8% | 1291 |
| ANAC@2010-11-24 |  | -0.849% | -19.6% | 162 |
| ACRS@2015-10-07 | ACRS | 0.740% | 17.1% | 485 |
| GILD@2004-01-02 | GILD | -0.738% | -17.0% | 1571 |
| IMMU@2004-01-02 |  | 0.611% | 14.1% | 187 |
| VRTX@2004-01-02 | VRTX | 0.464% | 10.7% | 1571 |
| PCYC@2004-01-02 | PCYC | 0.411% | 9.5% | 420 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-05-07 | VRTX@2004-01-02 | VRTX | 0.07870 | 55.4% | 4.3566% | 10.1% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.03907 | 98.0% | 3.8282% | 8.9% |  |
| 2021-06-07 | BIIB@2004-01-02 | BIIB | 0.09339 | 38.3% | 3.5807% | 8.3% |  |
| 2020-03-17 | EPZM@2013-05-31 | EPZM | -0.16675 | 20.6% | -3.4294% | -7.9% |  |
| 2016-08-25 | VNDA@2006-04-12 | VNDA | 0.15350 | 20.6% | 3.1614% | 7.3% |  |
| 2014-12-22 | GILD@2004-01-02 | GILD | -0.21534 | -14.3% | 3.0876% | 7.1% |  |
| 2020-03-13 | BIIB@2004-01-02 | BIIB | 0.21938 | 13.5% | 2.9642% | 6.9% |  |
| 2020-02-24 | EPZM@2013-05-31 | EPZM | -0.22008 | -13.0% | 2.8661% | 6.6% |  |
| 2016-11-03 | ICPT@2012-10-11 | ICPT | 0.15447 | -16.5% | -2.5428% | -5.9% |  |
| 2020-11-06 | EPZM@2013-05-31 | EPZM | -0.10374 | -23.7% | 2.4576% | 5.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.26

- Top 1% of name-days: 99% of the gross P&L (42% of the absolute contributions); top 10 names: 40%.
- Returns clipped at ±30%: gross Sharpe 0.24 (return a year 0.83% against 0.90%).
- Against the market: long side 0.16% a year (Sharpe 0.04), short side 0.73% (Sharpe 0.19; positive = its names lagged the market); long share 18%. Raw: long 0.94%, short -0.04%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 71% | 0.63% | 0.29 | 0.03 |
| mid | 11% | 0.10% | 0.05 | 0.03 |
| high | 19% | 0.17% | 0.06 | 0.08 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| JNJ@2004-01-02 | JNJ | 0.488% | 54.2% | 335 |
| GILD@2004-01-02 | GILD | -0.483% | -53.8% | 335 |
| ALNY@2004-05-28 | ALNY | -0.390% | -43.4% | 335 |
| BMRN@2004-01-02 | BMRN | 0.268% | 29.8% | 335 |
| PFE@2004-01-02 | PFE | -0.261% | -29.0% | 335 |
| EXEL@2004-01-02 | EXEL | 0.252% | 28.0% | 310 |
| MRK@2004-01-02 | MRK | 0.250% | 27.8% | 335 |
| IMMU@2004-01-02 | IMMU | 0.240% | 26.7% | 71 |
| BIIB@2004-01-02 | BIIB | -0.208% | -23.1% | 335 |
| EPZM@2013-05-31 | EPZM | 0.207% | 23.0% | 287 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-06-16 | LLY@2004-01-02 | LLY | 0.21218 | 15.7% | 3.3269% | 37.0% |  |
| 2020-02-24 | EPZM@2013-05-31 | EPZM | -0.22182 | -13.0% | 2.8886% | 32.2% |  |
| 2018-11-09 | CHRS@2014-11-06 | CHRS | -0.17305 | -15.7% | 2.7198% | 30.3% |  |
| 2016-06-28 | ICPT@2012-10-11 | ICPT | 0.17868 | 14.3% | 2.5571% | 28.5% |  |
| 2018-08-27 | ALNY@2004-05-28 | ALNY | -0.13102 | 16.2% | -2.1262% | -23.7% |  |
| 2020-02-14 | EPZM@2013-05-31 | EPZM | -0.21993 | 9.1% | -2.0083% | -22.4% |  |
| 2020-06-19 | REGN@2004-01-02 | REGN | -0.23828 | 7.8% | -1.8577% | -20.7% |  |
| 2018-11-15 | CHRS@2014-11-06 | CHRS | -0.18062 | 10.2% | -1.8457% | -20.5% |  |
| 2020-03-30 | JNJ@2004-01-02 | JNJ | 0.20972 | 8.0% | 1.6772% | 18.7% |  |
| 2020-03-24 | JNJ@2004-01-02 | JNJ | 0.21371 | 7.2% | 1.5460% | 17.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.62 | -1.12 | 0.79 |

## Trials

Trials in this window, every evaluation counted: **75,196**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
