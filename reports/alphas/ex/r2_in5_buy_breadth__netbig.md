# r2_in5_buy_breadth__netbig

IN5: how many insiders are buying. NB = distinct officers and directors (people) with a discretionary open-market purchase owner-day of at least $10,000 (IN1's EV_BUY: code P, no 10b5-1 flag, priced within 20% of the close) known in the last W sessions, CEO, CFO, COO, president or chair counted twice; ROSTER = officers and directors with a Form 3/4/5 known in the 400 days up to t; signed breadth: distinct buyers of at least 1 bp of market cap minus distinct buyers of less (IN1's scale), TOP twice; W = 30 sessions.

Family IN, catalogue idea IN5; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.74** |
| Sharpe, gross, unsmoothed | 0.69 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.80 / 0.78 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.71 / 0.68 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 133% / 20% / 18% |
| rank IC (1 session ahead), mean | 0.0046 |
| IC information ratio, annualised | 0.98 |
| IC t-stat (Newey-West, 10 lags) | 3.15 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 93% |
| event IC (scored names only), mean / t-stat | 0.0006 / 0.32 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.20 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.74 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.35 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.35 |
| Sharpe, net, traded one session later | 0.32 |
| Sharpe, net of the cost model ($100M) | -0.09 |
| annual return, net of 5 bps | 0.56% |
| daily turnover | 2.9% |
| cost-model cost a year | 1.06% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.72% / 0.46% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.78.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.74 | 0.57 |
| best-gross half-life | 60 | 0 |
| Sharpe, gross, unsmoothed | 0.69 | 0.57 |
| residual Sharpe after momentum and reversal | 0.80 | 0.60 |
| Sharpe, gross, returns clipped at ±30% | 0.71 | 0.50 |
| rank IC x 100 | 0.46 | 0.03 |
| IC t-stat | 3.15 | 0.29 |
| P&L t-stat, gross, unsmoothed | 2.20 | 1.83 |
| Sharpe, gross, best-net half-life | 0.74 | 0.46 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.35 | 0.16 |
| best-net half-life | 60 | 60 |
| style R² | 0.17 | 0.41 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.74 | **0.80** | 0.10 | -0.07 | 0.10 |
| unsmoothed (h0) | 0.69 | 0.78 | 0.07 | -0.08 | 0.05 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.12 | -0.06 | 0.15 | 0.01 | -0.03 | 0.02 | 0.24 | 0.15 | 0.17 | 0.03 | -0.19 | -0.21 | -0.27 | -0.21 | 0.15 | 0.17 | 0.68 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.28 | 0.69 | -0.55% | 1.65% | 13.1% |
| 2 | -0.13 | 0.61 | -0.25% | 1.13% | 9.0% |
| 5 | -0.06 | 0.58 | -0.10% | 0.88% | 7.0% |
| 10 | 0.05 | 0.60 | 0.09% | 0.69% | 5.4% |
| 20 | 0.21 | 0.68 | 0.35% | 0.53% | 4.2% |
| 40 | 0.31 | 0.72 | 0.49% | 0.41% | 3.3% |
| 60 | 0.35 | 0.74 | 0.56% | 0.37% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.46 | 0.46 | 0.44 | 0.45 | 0.41 | 0.36 | 0.36 | 0.37 | 0.41 | 0.42 | 0.44 | 0.47 | 0.50 | 0.50 | 0.55 | 0.55 | 0.55 | 0.58 | 0.58 | 0.54 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.58 | 0.86 | 0.49 | 1.45 | 0.52 | 0.86 | 0.49 |
| 2013 | 0.28 | -0.88 | -1.36 | 0.14 | -0.96 | -0.88 | -1.36 |
| 2014 | 1.10 | 0.93 | 0.45 | 0.92 | -0.26 | 0.93 | 0.45 |
| 2015 | 0.71 | 1.65 | 1.25 | 0.87 | -0.20 | 1.65 | 1.25 |
| 2016 | -0.06 | -0.27 | -0.69 | 0.02 | -0.88 | -0.27 | -0.69 |
| 2017 | 0.44 | 1.11 | 0.70 | 1.67 | 0.55 | 1.11 | 0.70 |
| 2018 | -0.17 | 0.54 | 0.11 | -0.12 | -1.19 | 0.54 | 0.11 |
| 2019 | 0.30 | 1.12 | 0.78 | 0.74 | -0.29 | 1.12 | 0.78 |
| 2020 | -0.05 | 1.65 | 1.35 | 1.60 | 0.84 | 1.65 | 1.35 |
| 2021 | 1.43 | -0.13 | -0.53 | -0.38 | -1.24 | -0.13 | -0.53 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.74

- Top 1% of name-days: 133% of the gross P&L (20% of the absolute contributions); top 10 names: 18%.
- Returns clipped at ±30%: gross Sharpe 0.71 (return a year 1.06% against 1.17%).
- Against the market: long side 0.72% a year (Sharpe 0.51), short side 0.46% (Sharpe 0.26; positive = its names lagged the market); long share 61%. Raw: long 8.59%, short -7.42%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 62% | 0.73% | 0.59 | 0.33 |
| mid | -12% | -0.14% | -0.11 | 0.31 |
| high | 50% | 0.58% | 0.64 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | 0.126% | 10.8% | 2328 |
| MNK@2013-07-01 | MNK | 0.092% | 7.9% | 1302 |
| LC@2014-12-11 | LC | -0.076% | -6.4% | 819 |
| BLNK@2018-02-14 | BLNK | 0.071% | 6.1% | 336 |
| ORI@2004-01-02 | ORI | -0.062% | -5.3% | 2517 |
| OPK@2007-06-13 | OPK | 0.060% | 5.1% | 1321 |
| MDCO@2004-01-02 |  | 0.060% | 5.1% | 2034 |
| FAST@2004-01-02 | FAST | -0.057% | -4.9% | 2517 |
| CAS@2004-01-02 | CAS | -0.053% | -4.5% | 794 |
| ITCI@2014-01-31 | ITCI | 0.052% | 4.4% | 1595 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00584 | 199.7% | 1.1659% | 10.0% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00508 | -81.2% | -0.4123% | -3.5% | yes |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00208 | 193.5% | 0.4018% | 3.4% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | -0.00465 | 76.3% | -0.3552% | -3.0% |  |
| 2013-11-12 | AVII@2004-01-02 | SRPT | 0.00444 | -64.0% | -0.2842% | -2.4% |  |
| 2021-07-29 | LC@2014-12-11 | LC | -0.00553 | 47.8% | -0.2646% | -2.3% |  |
| 2012-06-18 | BODY@2010-10-15 | BODY | -0.00535 | -48.6% | 0.2598% | 2.2% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | 0.00294 | 87.7% | 0.2577% | 2.2% |  |
| 2020-03-09 | MTDR@2012-02-02 | MTDR | -0.00335 | -64.1% | 0.2151% | 1.8% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00179 | 119.6% | 0.2145% | 1.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.69

- Top 1% of name-days: 62% of the gross P&L (30% of the absolute contributions); top 10 names: 25%.
- Returns clipped at ±30%: gross Sharpe 0.68 (return a year 1.26% against 1.35%).
- Against the market: long side 0.64% a year (Sharpe 0.32), short side 0.72% (Sharpe 0.31; positive = its names lagged the market); long share 47%. Raw: long 8.51%, short -7.17%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 76% | 1.02% | 0.72 | 0.32 |
| mid | 24% | 0.32% | 0.21 | 0.31 |
| high | 0% | 0.00% | 0.00 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MTDR@2012-02-02 | MTDR | -0.097% | -7.2% | 1992 |
| UNT@2004-01-02 | UNT | 0.090% | 6.7% | 1929 |
| ARVN@2018-09-27 | ARVN | 0.090% | 6.7% | 525 |
| AVII@2004-01-02 | SRPT | 0.085% | 6.3% | 2328 |
| SGMS@2004-01-02 | SGMS | 0.085% | 6.3% | 2517 |
| AXK@2004-01-02 | AXDX | 0.084% | 6.3% | 1302 |
| AAVL@2014-07-31 | ADVM | -0.081% | -6.0% | 650 |
| TROX@2012-06-18 | TROX | 0.074% | 5.5% | 1658 |
| CRR@2004-01-02 | CRR | 0.074% | 5.5% | 1721 |
| CLR@2007-05-15 | CLR | -0.071% | -5.3% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00610 | 199.7% | 1.2174% | 9.1% |  |
| 2021-04-29 | AAVL@2014-07-31 | ADVM | 0.01456 | -62.3% | -0.9072% | -6.7% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | 0.00502 | 95.1% | 0.4770% | 3.5% |  |
| 2021-05-04 | MAXR@2017-10-10 | MAXR | -0.01824 | -25.9% | 0.4718% | 3.5% |  |
| 2013-10-23 | ZONA@2004-01-02 | RPRX | -0.01198 | -27.7% | 0.3323% | 2.5% |  |
| 2020-07-29 | LTD@2004-01-02 | LB | -0.00879 | 35.4% | -0.3107% | -2.3% |  |
| 2016-04-21 | AVII@2004-01-02 | SRPT | 0.00665 | -44.1% | -0.2933% | -2.2% |  |
| 2021-05-07 | EPZM@2013-05-31 | EPZM | 0.01329 | 21.7% | 0.2888% | 2.1% |  |
| 2015-04-27 | VCG@2005-02-09 | WIN | -0.00810 | 35.5% | -0.2876% | -2.1% |  |
| 2012-02-03 | ZOLT@2004-01-02 | ZOLT | 0.00748 | 38.4% | 0.2875% | 2.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.50 | 0.18 | 0.17 |

## Trials

Trials in this window, every evaluation counted: **32,510**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
