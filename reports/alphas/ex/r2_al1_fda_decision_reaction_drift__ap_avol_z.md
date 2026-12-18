# r2_al1_fda_decision_reaction_drift__ap_avol_z

AL1: FDA material approvals and complete response letters, signed by the two-day industry-adjusted reaction RZ (ar[k-1] + ar[k] over sqrt 2 sigma63), from the session after; E_drug (approval or trial sponsor in the trailing 1,008 sessions) scores 0 without a live event; approvals only, volume-confirmed reactions (2x), x = clip(RZ, +-4), decayed over 20, z-scored.

Family AL, catalogue idea AL1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.59** |
| Sharpe, gross, unsmoothed | 0.34 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.53 / 0.27 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.53 / 0.33 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 102% / 34% / 134% |
| rank IC (1 session ahead), mean | 0.0101 |
| IC information ratio, annualised | 0.93 |
| IC t-stat (Newey-West, 10 lags) | 1.12 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | n/a / n/a |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.29 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.59 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.52 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.52 |
| Sharpe, net, traded one session later | 0.54 |
| Sharpe, net of the cost model ($100M) | 0.22 |
| annual return, net of 5 bps | 4.14% |
| daily turnover | 3.4% |
| cost-model cost a year | 2.81% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 4.41% / 0.29% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 2% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.59 | 0.51 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.34 | 0.42 |
| residual Sharpe after momentum and reversal | 0.53 | 0.44 |
| Sharpe, gross, returns clipped at ±30% | 0.53 | 0.45 |
| rank IC x 100 | 1.01 | 0.76 |
| IC t-stat | 1.12 | 0.73 |
| P&L t-stat, gross, unsmoothed | 1.29 | 1.50 |
| Sharpe, gross, best-net half-life | 0.59 | 0.51 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.52 | 0.46 |
| best-net half-life | 60 | 60 |
| style R² | 0.02 | 0.02 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.59 | **0.53** | 0.13 | 0.10 | 0.01 |
| unsmoothed (h0) | 0.34 | 0.27 | -0.01 | 0.12 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | 0.05 | -0.06 | 0.04 | 0.00 | -0.04 | 0.06 | -0.04 | 0.04 | 0.04 | -0.02 | 0.01 | 0.02 | -0.01 | 0.02 | 0.02 | 0.41 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.22 | 0.34 | 1.02% | 0.50% | 3.9% |
| 2 | 0.20 | 0.30 | 0.98% | 0.43% | 3.4% |
| 5 | 0.21 | 0.30 | 1.14% | 0.42% | 3.3% |
| 10 | 0.18 | 0.26 | 1.06% | 0.41% | 3.2% |
| 20 | 0.17 | 0.25 | 1.11% | 0.42% | 3.4% |
| 40 | 0.30 | 0.38 | 2.29% | 0.42% | 3.4% |
| 60 | 0.52 | 0.59 | 4.14% | 0.43% | 3.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 1.01 | 1.49 | 1.73 | 1.06 | 1.02 | 1.02 | 0.38 | 0.19 | -0.23 | -0.24 | 0.11 | 0.15 | -0.14 | -0.10 | 0.07 | 0.39 | 0.20 | 0.37 | 0.69 | 0.48 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 4.50 | 1.34 | 1.25 | 0.88 | 0.79 | 1.34 | 1.25 |
| 2013 | nan | 0.33 | 0.29 | n/a | n/a | 0.33 | 0.29 |
| 2014 | -0.06 | -0.85 | -0.93 | -0.64 | -0.77 | -0.85 | -0.93 |
| 2015 | -2.59 | 1.26 | 1.17 | -0.14 | -0.21 | 1.26 | 1.17 |
| 2016 | 10.79 | 1.67 | 1.60 | 2.62 | 2.59 | 1.67 | 1.60 |
| 2017 | -0.07 | 0.40 | 0.33 | 0.36 | 0.19 | 0.40 | 0.33 |
| 2018 | 0.25 | -0.56 | -0.68 | 0.02 | -0.19 | -0.56 | -0.68 |
| 2019 | 1.48 | -0.49 | -0.57 | -0.20 | -0.25 | -0.49 | -0.57 |
| 2020 | 1.30 | 1.29 | 1.22 | 0.25 | 0.11 | 1.29 | 1.22 |
| 2021 | -0.82 | 0.35 | 0.26 | 0.19 | -0.01 | 0.35 | 0.26 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.59

- Top 1% of name-days: 102% of the gross P&L (34% of the absolute contributions); top 10 names: 134%.
- Returns clipped at ±30%: gross Sharpe 0.53 (return a year 4.01% against 4.74%).
- Against the market: long side 4.41% a year (Sharpe 0.50), short side 0.29% (Sharpe 0.04; positive = its names lagged the market); long share 94%. Raw: long 10.18%, short -5.43%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 55% | 2.59% | 0.65 | 0.15 |
| mid | -15% | -0.71% | -0.14 | 0.17 |
| high | 60% | 2.86% | 0.46 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| REGN@2004-01-02 | REGN | 2.495% | 52.6% | 1767 |
| EXEL@2004-01-02 | EXEL | 1.060% | 22.4% | 1292 |
| PCYC@2004-01-02 |  | 0.980% | 20.7% | 538 |
| VRTX@2004-01-02 | VRTX | 0.932% | 19.7% | 1767 |
| ANAC@2010-11-24 |  | -0.901% | -19.0% | 278 |
| VNDA@2006-04-12 | VNDA | 0.897% | 18.9% | 1442 |
| GILD@2004-01-02 | GILD | -0.761% | -16.0% | 1767 |
| EPZM@2013-05-31 | EPZM | 0.581% | 12.3% | 1273 |
| IMMU@2004-01-02 |  | 0.562% | 11.9% | 222 |
| ONXX@2004-01-02 | ONXX | 0.520% | 11.0% | 178 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-05-07 | VRTX@2004-01-02 | VRTX | 0.10768 | 55.4% | 5.9613% | 12.6% |  |
| 2013-04-19 | VRTX@2004-01-02 | VRTX | 0.06369 | 61.9% | 3.9429% | 8.3% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.03710 | 98.0% | 3.6352% | 7.7% |  |
| 2016-08-25 | VNDA@2006-04-12 | VNDA | 0.15539 | 20.6% | 3.2003% | 6.8% |  |
| 2020-03-13 | BIIB@2004-01-02 | BIIB | 0.23093 | 13.5% | 3.1203% | 6.6% |  |
| 2015-01-13 | PCYC@2004-01-02 | PCYC | 0.17877 | 16.4% | 2.9321% | 6.2% |  |
| 2017-06-05 | RDUS@2014-06-06 | RDUS | -0.27609 | 10.5% | -2.8884% | -6.1% |  |
| 2020-03-16 | ESPR@2013-06-26 | ESPR | -0.13745 | -20.3% | 2.7906% | 5.9% |  |
| 2016-11-03 | ICPT@2012-10-11 | ICPT | 0.15863 | -16.5% | -2.6113% | -5.5% |  |
| 2013-03-13 | SPPI@2004-01-02 | SPPI | 0.06730 | -37.3% | -2.5122% | -5.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.34

- Top 1% of name-days: 110% of the gross P&L (43% of the absolute contributions); top 10 names: 58%.
- Returns clipped at ±30%: gross Sharpe 0.33 (return a year 1.48% against 1.55%).
- Against the market: long side 0.47% a year (Sharpe 0.11), short side 1.08% (Sharpe 0.21; positive = its names lagged the market); long share 30%. Raw: long 0.53%, short 1.02%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 69% | 1.07% | 0.39 | 0.04 |
| mid | 42% | 0.66% | 0.21 | 0.04 |
| high | -11% | -0.17% | -0.05 | 0.09 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GILD@2004-01-02 | GILD | -0.518% | -33.4% | 402 |
| ESPR@2013-06-26 | ESPR | 0.504% | 32.5% | 353 |
| ALNY@2004-05-28 | ALNY | -0.430% | -27.7% | 402 |
| HZNP@2011-07-28 | HZNP | 0.312% | 20.1% | 384 |
| PFE@2004-01-02 | PFE | 0.295% | 19.0% | 402 |
| ABT@2004-01-02 | ABT | 0.252% | 16.2% | 402 |
| PBYI@2012-10-19 | PBYI | 0.243% | 15.6% | 346 |
| TGTX@2013-05-30 | TGTX | -0.242% | -15.6% | 331 |
| EXEL@2004-01-02 | EXEL | 0.239% | 15.4% | 368 |
| IMMU@2004-01-02 | IMMU | 0.238% | 15.3% | 90 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-16 | ESPR@2013-06-26 | ESPR | -0.32541 | -20.3% | 6.6066% | 42.6% |  |
| 2020-03-17 | ESPR@2013-06-26 | ESPR | -0.33135 | 12.8% | -4.2264% | -27.2% |  |
| 2020-03-09 | ESPR@2013-06-26 | ESPR | -0.32789 | -11.1% | 3.6454% | 23.5% |  |
| 2020-03-19 | ESPR@2013-06-26 | ESPR | -0.32327 | 10.0% | -3.2443% | -20.9% |  |
| 2020-03-18 | ESPR@2013-06-26 | ESPR | -0.32758 | 8.5% | -2.7952% | -18.0% |  |
| 2016-06-28 | ICPT@2012-10-11 | ICPT | 0.17824 | 14.3% | 2.5507% | 16.4% |  |
| 2020-03-20 | ESPR@2013-06-26 | ESPR | -0.32489 | -7.6% | 2.4532% | 15.8% |  |
| 2020-06-16 | LLY@2004-01-02 | LLY | 0.15390 | 15.7% | 2.4131% | 15.6% |  |
| 2020-03-02 | GILD@2004-01-02 | GILD | -0.24335 | 8.7% | -2.1191% | -13.7% |  |
| 2018-01-18 | LJPC@2004-01-02 | LJPC | 0.29507 | 7.2% | 2.1151% | 13.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 1.39 | 0.08 | 0.76 |

## Trials

Trials in this window, every evaluation counted: **18,482**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
