# r2_al1_fda_decision_reaction_drift__ap_avol

AL1: FDA material approvals and complete response letters, signed by the two-day industry-adjusted reaction RZ (ar[k-1] + ar[k] over sqrt 2 sigma63), from the session after; E_drug (approval or trial sponsor in the trailing 1,008 sessions) scores 0 without a live event; approvals only, x = clip(RZ, +-4) for reactions with at least double the 63-session mean dollar volume on k-1 or k (the market noticed), decayed over 20.

Family AL, catalogue idea AL1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.41** |
| Sharpe, gross, unsmoothed | 0.33 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.34 / 0.26 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.35 / 0.31 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 140% / 34% / 131% |
| rank IC (1 session ahead), mean | 0.0042 |
| IC information ratio, annualised | 0.35 |
| IC t-stat (Newey-West, 10 lags) | 0.44 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | n/a / n/a |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.15 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.41 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.33 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.33 |
| Sharpe, net, traded one session later | 0.36 |
| Sharpe, net of the cost model ($100M) | 0.04 |
| annual return, net of 5 bps | 2.49% |
| daily turnover | 3.3% |
| cost-model cost a year | 2.63% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 3.09% / -0.03% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 2% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.22.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.41 | 0.43 |
| best-gross half-life | 60 | 0 |
| Sharpe, gross, unsmoothed | 0.33 | 0.43 |
| residual Sharpe after momentum and reversal | 0.34 | 0.40 |
| Sharpe, gross, returns clipped at ±30% | 0.35 | 0.43 |
| rank IC x 100 | 0.42 | 1.33 |
| IC t-stat | 0.44 | 1.29 |
| P&L t-stat, gross, unsmoothed | 1.15 | 1.42 |
| Sharpe, gross, best-net half-life | 0.41 | 0.43 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.33 | 0.35 |
| best-net half-life | 60 | 0 |
| style R² | 0.02 | 0.02 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.41 | **0.34** | 0.11 | 0.11 | 0.01 |
| unsmoothed (h0) | 0.33 | 0.26 | -0.01 | 0.11 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | 0.03 | -0.06 | 0.03 | 0.01 | -0.02 | 0.05 | -0.05 | 0.02 | 0.04 | -0.03 | 0.00 | 0.02 | -0.01 | 0.01 | 0.02 | 0.21 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.21 | 0.33 | 0.89% | 0.48% | 3.8% |
| 2 | 0.18 | 0.28 | 0.87% | 0.42% | 3.3% |
| 5 | 0.18 | 0.28 | 0.96% | 0.41% | 3.3% |
| 10 | 0.08 | 0.16 | 0.44% | 0.40% | 3.1% |
| 20 | 0.06 | 0.14 | 0.37% | 0.41% | 3.3% |
| 40 | 0.14 | 0.22 | 1.06% | 0.42% | 3.3% |
| 60 | 0.33 | 0.41 | 2.49% | 0.42% | 3.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.42 | 1.11 | 1.62 | 1.46 | 1.24 | 0.97 | 0.31 | -0.03 | -0.75 | -0.42 | -0.31 | -0.29 | -0.43 | -0.13 | 0.24 | 0.98 | 0.76 | 0.97 | 1.36 | 1.22 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 4.40 | 1.23 | 1.13 | 0.91 | 0.82 | 1.23 | 1.13 |
| 2013 | nan | 0.01 | -0.04 | n/a | n/a | 0.01 | -0.04 |
| 2014 | 1.36 | -1.12 | -1.19 | -2.00 | -2.09 | -1.12 | -1.19 |
| 2015 | -4.91 | 0.03 | -0.05 | -0.25 | -0.31 | 0.03 | -0.05 |
| 2016 | 10.84 | 1.73 | 1.67 | 2.61 | 2.58 | 1.73 | 1.67 |
| 2017 | -1.78 | 0.38 | 0.31 | 0.99 | 0.81 | 0.38 | 0.31 |
| 2018 | -0.56 | -0.66 | -0.78 | -0.10 | -0.31 | -0.66 | -0.78 |
| 2019 | 1.62 | -0.88 | -0.96 | -0.48 | -0.53 | -0.88 | -0.96 |
| 2020 | 1.14 | 1.45 | 1.37 | 0.39 | 0.24 | 1.45 | 1.37 |
| 2021 | -1.64 | 0.20 | 0.11 | 0.24 | 0.04 | 0.20 | 0.11 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.41

- Top 1% of name-days: 140% of the gross P&L (34% of the absolute contributions); top 10 names: 131%.
- Returns clipped at ±30%: gross Sharpe 0.35 (return a year 2.50% against 3.09%).
- Against the market: long side 3.09% a year (Sharpe 0.36), short side -0.03% (Sharpe -0.00; positive = its names lagged the market); long share 101%. Raw: long 8.84%, short -5.76%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 65% | 1.99% | 0.50 | 0.14 |
| mid | -32% | -0.98% | -0.21 | 0.17 |
| high | 67% | 2.07% | 0.35 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| REGN@2004-01-02 | REGN | 2.193% | 71.1% | 1767 |
| ANAC@2010-11-24 |  | -1.573% | -51.0% | 278 |
| EXEL@2004-01-02 | EXEL | 1.104% | 35.8% | 1292 |
| GILD@2004-01-02 | GILD | -0.968% | -31.4% | 1767 |
| VNDA@2006-04-12 | VNDA | 0.881% | 28.5% | 1442 |
| EPZM@2013-05-31 | EPZM | 0.799% | 25.9% | 1273 |
| PCYC@2004-01-02 |  | 0.770% | 25.0% | 538 |
| VRTX@2004-01-02 | VRTX | 0.714% | 23.1% | 1767 |
| ACRS@2015-10-07 | ACRS | 0.629% | 20.4% | 485 |
| KPTI@2013-11-06 | KPTI | -0.517% | -16.8% | 1264 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-05-07 | VRTX@2004-01-02 | VRTX | 0.07870 | 55.4% | 4.3566% | 14.1% |  |
| 2016-08-25 | VNDA@2006-04-12 | VNDA | 0.15361 | 20.6% | 3.1637% | 10.3% |  |
| 2021-06-07 | BIIB@2004-01-02 | BIIB | 0.08225 | 38.3% | 3.1536% | 10.2% |  |
| 2015-07-13 | ANAC@2010-11-24 | ANAC | -0.05568 | 55.9% | -3.1138% | -10.1% |  |
| 2014-12-22 | GILD@2004-01-02 | GILD | -0.21534 | -14.3% | 3.0876% | 10.0% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.03117 | 98.0% | 3.0543% | 9.9% |  |
| 2013-04-19 | VRTX@2004-01-02 | VRTX | 0.04801 | 61.9% | 2.9721% | 9.6% |  |
| 2020-03-13 | BIIB@2004-01-02 | BIIB | 0.19630 | 13.5% | 2.6523% | 8.6% |  |
| 2016-11-03 | ICPT@2012-10-11 | ICPT | 0.15436 | -16.5% | -2.5409% | -8.2% |  |
| 2013-03-13 | SPPI@2004-01-02 | SPPI | 0.06754 | -37.3% | -2.5212% | -8.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.33

- Top 1% of name-days: 112% of the gross P&L (45% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 0.31 (return a year 1.32% against 1.42%).
- Against the market: long side 0.38% a year (Sharpe 0.08), short side 1.03% (Sharpe 0.20; positive = its names lagged the market); long share 27%. Raw: long 0.44%, short 0.97%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 59% | 0.83% | 0.31 | 0.04 |
| mid | 68% | 0.96% | 0.35 | 0.03 |
| high | -27% | -0.38% | -0.12 | 0.09 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GILD@2004-01-02 | GILD | -0.654% | -46.2% | 402 |
| ESPR@2013-06-26 | ESPR | 0.478% | 33.7% | 353 |
| ALNY@2004-05-28 | ALNY | -0.427% | -30.1% | 402 |
| BIIB@2004-01-02 | BIIB | -0.332% | -23.4% | 402 |
| JNJ@2004-01-02 | JNJ | 0.294% | 20.8% | 402 |
| TGTX@2013-05-30 | TGTX | -0.261% | -18.4% | 331 |
| EXEL@2004-01-02 | EXEL | 0.258% | 18.2% | 368 |
| MRK@2004-01-02 | MRK | 0.238% | 16.8% | 402 |
| IMMU@2004-01-02 | IMMU | 0.234% | 16.5% | 90 |
| BMRN@2004-01-02 | BMRN | 0.232% | 16.4% | 402 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-16 | ESPR@2013-06-26 | ESPR | -0.22989 | -20.3% | 4.6673% | 33.0% |  |
| 2020-06-16 | LLY@2004-01-02 | LLY | 0.21197 | 15.7% | 3.3237% | 23.5% |  |
| 2020-03-17 | ESPR@2013-06-26 | ESPR | -0.23278 | 12.8% | -2.9692% | -21.0% |  |
| 2020-02-24 | EPZM@2013-05-31 | EPZM | -0.22167 | -13.0% | 2.8867% | 20.4% |  |
| 2018-11-09 | CHRS@2014-11-06 | CHRS | -0.17293 | -15.7% | 2.7179% | 19.2% |  |
| 2020-03-09 | ESPR@2013-06-26 | ESPR | -0.23920 | -11.1% | 2.6593% | 18.8% |  |
| 2016-06-28 | ICPT@2012-10-11 | ICPT | 0.17877 | 14.3% | 2.5583% | 18.1% |  |
| 2020-03-19 | ESPR@2013-06-26 | ESPR | -0.22943 | 10.0% | -2.3025% | -16.3% |  |
| 2020-03-13 | PFE@2004-01-02 | PFE | -0.23743 | 9.0% | -2.1276% | -15.0% |  |
| 2018-08-27 | ALNY@2004-05-28 | ALNY | -0.13093 | 16.2% | -2.1247% | -15.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.93 | -0.22 | -0.12 |

## Trials

Trials in this window, every evaluation counted: **74,986**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
