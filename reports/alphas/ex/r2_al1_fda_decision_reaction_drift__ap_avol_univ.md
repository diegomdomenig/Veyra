# r2_al1_fda_decision_reaction_drift__ap_avol_univ

AL1: FDA material approvals and complete response letters, signed by the two-day industry-adjusted reaction RZ (ar[k-1] + ar[k] over sqrt 2 sigma63), from the session after; E_drug (approval or trial sponsor in the trailing 1,008 sessions) scores 0 without a live event; approvals only, volume-confirmed reactions (2x), x = clip(RZ, +-4), decayed over 20, the whole universe as the control group.

Family AL, catalogue idea AL1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.52** |
| Sharpe, gross, unsmoothed | 0.24 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.46 / 0.14 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.48 / 0.22 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 84% / 59% / 128% |
| rank IC (1 session ahead), mean | -0.0038 |
| IC information ratio, annualised | -0.41 |
| IC t-stat (Newey-West, 10 lags) | -0.56 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 100% |
| event IC (scored names only), mean / t-stat | n/a / n/a |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.87 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.52 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.43 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.43 |
| Sharpe, net, traded one session later | 0.45 |
| Sharpe, net of the cost model ($100M) | 0.23 |
| annual return, net of 5 bps | 2.84% |
| daily turnover | 3.1% |
| cost-model cost a year | 1.74% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.65% / 0.73% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 16% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.52 | 0.41 |
| best-gross half-life | 60 | 0 |
| Sharpe, gross, unsmoothed | 0.24 | 0.41 |
| residual Sharpe after momentum and reversal | 0.46 | 0.38 |
| Sharpe, gross, returns clipped at ±30% | 0.48 | 0.41 |
| rank IC x 100 | -0.38 | 0.59 |
| IC t-stat | -0.56 | 1.13 |
| P&L t-stat, gross, unsmoothed | 0.87 | 1.40 |
| Sharpe, gross, best-net half-life | 0.52 | 0.40 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.43 | 0.35 |
| best-net half-life | 60 | 60 |
| style R² | 0.02 | 0.02 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.52 | **0.46** | 0.10 | 0.08 | 0.01 |
| unsmoothed (h0) | 0.24 | 0.14 | 0.02 | 0.11 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | 0.03 | -0.07 | 0.01 | 0.04 | -0.04 | 0.05 | -0.04 | 0.04 | 0.03 | -0.03 | -0.01 | 0.01 | -0.02 | 0.01 | 0.02 | 0.33 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.10 | 0.24 | 0.40% | 0.48% | 3.8% |
| 2 | 0.05 | 0.16 | 0.23% | 0.42% | 3.3% |
| 5 | 0.03 | 0.13 | 0.14% | 0.41% | 3.2% |
| 10 | 0.01 | 0.10 | 0.06% | 0.39% | 3.1% |
| 20 | 0.07 | 0.16 | 0.42% | 0.39% | 3.1% |
| 40 | 0.25 | 0.33 | 1.57% | 0.38% | 3.0% |
| 60 | 0.43 | 0.52 | 2.84% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.38 | 0.14 | 0.43 | 0.78 | 0.90 | 0.65 | 0.12 | -0.27 | -0.87 | -0.70 | -0.44 | -0.39 | -0.19 | 0.15 | 0.53 | 0.81 | 0.86 | 0.44 | 0.78 | 0.37 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.91 | 1.20 | 1.09 | 0.87 | 0.77 | 1.20 | 1.09 |
| 2013 | nan | 0.80 | 0.74 | n/a | n/a | 0.80 | 0.74 |
| 2014 | 0.11 | -0.38 | -0.45 | -2.14 | -2.24 | -0.38 | -0.45 |
| 2015 | 0.60 | 0.64 | 0.57 | 0.09 | 0.01 | 0.64 | 0.57 |
| 2016 | 5.22 | 1.33 | 1.26 | 2.04 | 2.00 | 1.33 | 1.26 |
| 2017 | -1.34 | 0.45 | 0.37 | 1.11 | 0.93 | 0.45 | 0.37 |
| 2018 | -0.36 | -0.36 | -0.50 | 0.05 | -0.19 | -0.36 | -0.50 |
| 2019 | -2.74 | -1.54 | -1.63 | -0.72 | -0.79 | -1.54 | -1.63 |
| 2020 | 0.09 | 1.22 | 1.13 | 0.09 | -0.06 | 1.22 | 1.13 |
| 2021 | -2.49 | 0.41 | 0.30 | -0.05 | -0.28 | 0.41 | 0.30 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.52

- Top 1% of name-days: 84% of the gross P&L (59% of the absolute contributions); top 10 names: 128%.
- Returns clipped at ±30%: gross Sharpe 0.48 (return a year 3.05% against 3.40%).
- Against the market: long side 2.65% a year (Sharpe 0.39), short side 0.73% (Sharpe 0.12; positive = its names lagged the market); long share 78%. Raw: long 8.41%, short -5.00%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 48% | 1.63% | 0.51 | 0.17 |
| mid | 2% | 0.07% | 0.02 | 0.18 |
| high | 50% | 1.71% | 0.33 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| REGN@2004-01-02 | REGN | 1.768% | 52.0% | 1767 |
| ANAC@2010-11-24 |  | -1.549% | -45.5% | 278 |
| PCYC@2004-01-02 |  | 1.083% | 31.8% | 538 |
| EXEL@2004-01-02 | EXEL | 1.003% | 29.5% | 1292 |
| GILD@2004-01-02 | GILD | -0.824% | -24.2% | 1767 |
| EPZM@2013-05-31 | EPZM | 0.699% | 20.5% | 1273 |
| VNDA@2006-04-12 | VNDA | 0.672% | 19.8% | 1442 |
| VRTX@2004-01-02 | VRTX | 0.532% | 15.6% | 1767 |
| ACRS@2015-10-07 | ACRS | 0.512% | 15.1% | 485 |
| IMMU@2004-01-02 |  | 0.464% | 13.7% | 754 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-07-13 | ANAC@2010-11-24 | ANAC | -0.06048 | 55.9% | -3.3827% | -10.0% |  |
| 2012-05-07 | VRTX@2004-01-02 | VRTX | 0.05032 | 55.4% | 2.7856% | 8.2% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.02708 | 98.0% | 2.6533% | 7.8% |  |
| 2014-12-22 | GILD@2004-01-02 | GILD | -0.18496 | -14.3% | 2.6520% | 7.8% |  |
| 2015-01-13 | PCYC@2004-01-02 | PCYC | 0.15442 | 16.4% | 2.5327% | 7.5% |  |
| 2021-06-07 | BIIB@2004-01-02 | BIIB | 0.06605 | 38.3% | 2.5323% | 7.5% |  |
| 2020-03-13 | BIIB@2004-01-02 | BIIB | 0.18661 | 13.5% | 2.5214% | 7.4% |  |
| 2016-08-25 | VNDA@2006-04-12 | VNDA | 0.12196 | 20.6% | 2.5119% | 7.4% |  |
| 2013-04-19 | VRTX@2004-01-02 | VRTX | 0.03852 | 61.9% | 2.3844% | 7.0% |  |
| 2020-03-16 | ESPR@2013-06-26 | ESPR | -0.10587 | -20.3% | 2.1495% | 6.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.24

- Top 1% of name-days: 202% of the gross P&L (54% of the absolute contributions); top 10 names: 25%.
- Returns clipped at ±30%: gross Sharpe 0.22 (return a year 0.87% against 0.92%).
- Against the market: long side 0.39% a year (Sharpe 0.11), short side 0.53% (Sharpe 0.13; positive = its names lagged the market); long share 42%. Raw: long 0.45%, short 0.47%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 55% | 0.51% | 0.21 | 0.04 |
| mid | 106% | 0.97% | 0.39 | 0.04 |
| high | -61% | -0.56% | -0.20 | 0.08 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GILD@2004-01-02 | GILD | -0.548% | -59.6% | 402 |
| ESPR@2013-06-26 | ESPR | 0.457% | 49.7% | 353 |
| ALNY@2004-05-28 | ALNY | -0.336% | -36.5% | 402 |
| BIIB@2004-01-02 | BIIB | -0.288% | -31.3% | 402 |
| HZNP@2011-07-28 | HZNP | 0.256% | 27.8% | 384 |
| JNJ@2004-01-02 | JNJ | 0.252% | 27.4% | 402 |
| IMMU@2004-01-02 | IMMU | 0.231% | 25.1% | 248 |
| TGTX@2013-05-30 | TGTX | -0.218% | -23.7% | 331 |
| VVUS@2004-01-02 | VVUS | 0.213% | 23.2% | 34 |
| EXEL@2004-01-02 | EXEL | 0.213% | 23.2% | 368 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-16 | ESPR@2013-06-26 | ESPR | -0.20424 | -20.3% | 4.1465% | 45.1% |  |
| 2020-06-16 | LLY@2004-01-02 | LLY | 0.17411 | 15.7% | 2.7300% | 29.7% |  |
| 2020-02-24 | EPZM@2013-05-31 | EPZM | -0.20669 | -13.0% | 2.6916% | 29.3% |  |
| 2020-03-17 | ESPR@2013-06-26 | ESPR | -0.20523 | 12.8% | -2.6177% | -28.5% |  |
| 2020-03-09 | ESPR@2013-06-26 | ESPR | -0.21642 | -11.1% | 2.4061% | 26.2% |  |
| 2018-11-09 | CHRS@2014-11-06 | CHRS | -0.14540 | -15.7% | 2.2852% | 24.9% |  |
| 2016-06-28 | ICPT@2012-10-11 | ICPT | 0.15003 | 14.3% | 2.1470% | 23.4% |  |
| 2020-03-02 | GILD@2004-01-02 | GILD | -0.23319 | 8.7% | -2.0306% | -22.1% |  |
| 2020-03-19 | ESPR@2013-06-26 | ESPR | -0.20199 | 10.0% | -2.0271% | -22.1% |  |
| 2020-03-13 | PFE@2004-01-02 | PFE | -0.21339 | 9.0% | -1.9121% | -20.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.08 | -0.16 | -0.29 |

## Trials

Trials in this window, every evaluation counted: **18,370**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
