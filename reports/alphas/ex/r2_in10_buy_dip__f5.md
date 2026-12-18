# r2_in10_buy_dip__f5

IN10: a purchase after a sharp fall. Discretionary open-market purchase owner-days (IN1's EV_BUY: code P, no 10b5-1 flag, priced within 20% of the close, officers and directors who are people) of at least $25,000, known by 15:30; Z = the industry-adjusted log return over the L sessions before the first trade date / (sigma63 sqrt(L)); events with Z <= -2, x = min(-Z, 4) / 2, L = 5 (variant a), decayed over 20 sessions.

Family IN, catalogue idea IN10; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.01** |
| Sharpe, gross, unsmoothed | -0.44 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.16 / -0.57 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.03 / -0.39 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 8746% / 24% / 3835% |
| rank IC (1 session ahead), mean | 0.0016 |
| IC information ratio, annualised | 0.25 |
| IC t-stat (Newey-West, 10 lags) | 0.44 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | 0.0064 / 0.83 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.29 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.01 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.21 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.21 |
| Sharpe, net, traded one session later | -0.23 |
| Sharpe, net of the cost model ($100M) | -0.56 |
| annual return, net of 5 bps | -0.55% |
| daily turnover | 2.7% |
| cost-model cost a year | 1.26% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.29% / -0.28% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 28% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.81.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.01 | 0.24 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.44 | -0.31 |
| residual Sharpe after momentum and reversal | 0.16 | 0.23 |
| Sharpe, gross, returns clipped at ±30% | 0.03 | 0.22 |
| rank IC x 100 | 0.16 | -0.29 |
| IC t-stat | 0.44 | -1.09 |
| P&L t-stat, gross, unsmoothed | -1.29 | -0.99 |
| Sharpe, gross, best-net half-life | 0.01 | 0.24 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.21 | 0.09 |
| best-net half-life | 60 | 60 |
| style R² | 0.39 | 0.59 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.01 | **0.16** | -0.28 | 0.05 | 0.25 |
| unsmoothed (h0) | -0.44 | -0.57 | -0.06 | 0.10 | 0.07 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.17 | 0.14 | -0.23 | -0.04 | 0.02 | -0.04 | -0.46 | -0.09 | -0.29 | 0.00 | 0.31 | 0.35 | 0.33 | 0.40 | -0.23 | 0.39 | -0.55 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.00 | -0.44 | -1.71% | 0.89% | 7.1% |
| 2 | -0.70 | -0.31 | -1.33% | 0.66% | 5.2% |
| 5 | -0.83 | -0.49 | -1.75% | 0.62% | 4.9% |
| 10 | -0.81 | -0.48 | -1.88% | 0.62% | 4.9% |
| 20 | -0.47 | -0.21 | -1.29% | 0.51% | 4.1% |
| 40 | -0.39 | -0.17 | -1.08% | 0.38% | 3.0% |
| 60 | -0.21 | 0.01 | -0.55% | 0.35% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.16 | 0.03 | -0.04 | -0.04 | -0.05 | -0.37 | -0.21 | -0.12 | -0.22 | -0.29 | -0.13 | 0.04 | 0.24 | 0.48 | 0.45 | 0.33 | 0.34 | 0.39 | 0.26 | 0.36 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.12 | 0.61 | 0.32 | -2.51 | -3.15 | 0.61 | 0.32 |
| 2013 | 1.83 | 1.52 | 1.19 | 0.75 | 0.11 | 1.52 | 1.19 |
| 2014 | 1.90 | -0.31 | -0.58 | -1.34 | -2.11 | -0.31 | -0.58 |
| 2015 | 0.96 | -0.90 | -1.12 | -0.99 | -1.61 | -0.90 | -1.12 |
| 2016 | -2.15 | 1.48 | 1.23 | 1.83 | 1.28 | 1.48 | 1.23 |
| 2017 | 0.25 | -0.76 | -1.04 | 0.18 | -0.44 | -0.76 | -1.04 |
| 2018 | -0.20 | -0.53 | -0.77 | -0.34 | -1.11 | -0.53 | -0.77 |
| 2019 | -0.19 | 0.41 | 0.20 | -0.67 | -1.37 | 0.41 | 0.20 |
| 2020 | 1.51 | -1.02 | -1.21 | -1.71 | -1.98 | -1.02 | -1.21 |
| 2021 | -0.14 | 0.53 | 0.41 | 0.78 | 0.43 | 0.53 | 0.41 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.01

- Top 1% of name-days: 8746% of the gross P&L (24% of the absolute contributions); top 10 names: 3835%.
- Returns clipped at ±30%: gross Sharpe 0.03 (return a year 0.09% against 0.03%).
- Against the market: long side 0.29% a year (Sharpe 0.10), short side -0.28% (Sharpe -0.17; positive = its names lagged the market); long share 6236%. Raw: long 7.60%, short -7.58%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 1429% | 0.37% | 0.24 | 0.35 |
| mid | -541% | -0.14% | -0.10 | 0.31 |
| high | -788% | -0.20% | -0.17 | 0.27 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| DRNA@2014-01-30 |  | 0.151% | 591.6% | 635 |
| AMHC@2004-01-02 | TVTY | 0.150% | 586.0% | 2353 |
| AVII@2004-01-02 | SRPT | 0.129% | 502.1% | 2138 |
| FTAI@2015-05-15 | FTAI | 0.127% | 497.9% | 321 |
| DCO@2004-01-02 | DCO | 0.119% | 466.0% | 787 |
| AMRX@2018-05-07 | AMRX | -0.119% | -465.1% | 42 |
| FOSL@2004-01-02 | FOSL | 0.113% | 440.8% | 2010 |
| ARNA@2004-01-02 | ARNA | 0.111% | 433.4% | 1400 |
| COWN@2006-07-13 | COWN | 0.109% | 425.3% | 360 |
| TASR@2004-01-02 | AXON | 0.092% | 357.4% | 2054 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-11-18 | DRNA@2014-01-30 | DRNA | 0.01851 | 78.7% | 1.4572% | 569.8% |  |
| 2021-12-13 | ARNA@2004-01-02 | ARNA | 0.01158 | 80.4% | 0.9306% | 363.9% |  |
| 2014-01-16 | AVII@2004-01-02 | SRPT | 0.01711 | 40.1% | 0.6869% | 268.6% |  |
| 2019-07-10 | AMRX@2018-05-07 | AMRX | 0.01670 | -36.0% | -0.6006% | -234.9% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | 0.00646 | 87.7% | 0.5663% | 221.5% |  |
| 2016-01-19 | HDP@2014-12-12 | HDP | 0.01310 | -37.0% | -0.4847% | -189.5% |  |
| 2020-03-17 | DBD@2004-01-02 | DBD | 0.00867 | 49.4% | 0.4279% | 167.3% |  |
| 2017-03-01 | BW@2015-07-01 | BW | 0.01095 | -37.4% | -0.4094% | -160.1% |  |
| 2018-02-02 | PI@2016-07-21 | PI | 0.00781 | -46.8% | -0.3655% | -142.9% |  |
| 2012-05-31 | END@2004-06-15 | END | 0.00498 | 70.5% | 0.3510% | 137.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.44

- Top 1% of name-days: 92% of the gross P&L (40% of the absolute contributions); top 10 names: 8%.
- Returns clipped at ±30%: gross Sharpe -0.39 (return a year -0.65% against -0.75%).
- Against the market: long side -0.91% a year (Sharpe -0.39), short side 0.16% (Sharpe 0.12; positive = its names lagged the market); long share 122%. Raw: long -0.08%, short -0.67%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 52% | -0.39% | -0.36 | 0.10 |
| mid | -0% | 0.00% | 0.00 | 0.10 |
| high | 48% | -0.36% | -0.38 | 0.09 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| OAS@2010-06-17 | OAS | -0.122% | 16.3% | 579 |
| ASPS@2009-08-10 | ASPS | 0.107% | -14.3% | 681 |
| OVAS@2013-04-30 | OVAS | -0.102% | 13.7% | 169 |
| CRK@2004-01-02 | CRK | -0.099% | 13.3% | 157 |
| SM@2004-01-02 | SM | 0.097% | -13.0% | 693 |
| QDEL@2004-01-02 | QDEL | -0.090% | 12.1% | 713 |
| MTSC@2004-01-02 | MTSC | -0.088% | 11.8% | 681 |
| CRC@2014-12-01 | CRC | 0.081% | -10.9% | 379 |
| LPI@2011-12-15 | LPI | 0.080% | -10.7% | 482 |
| CLF@2004-01-02 | CLF | 0.078% | -10.5% | 596 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-09-29 | OVAS@2013-04-30 | OVAS | 0.02136 | -41.0% | -0.8751% | 11.8% |  |
| 2020-08-27 | QDEL@2004-01-02 | QDEL | 0.02179 | -21.7% | -0.4729% | 6.4% |  |
| 2020-03-09 | CLR@2007-05-15 | CLR | 0.00756 | -52.5% | -0.3973% | 5.3% |  |
| 2014-11-28 | OAS@2010-06-17 | OAS | 0.01431 | -27.2% | -0.3890% | 5.2% |  |
| 2019-11-13 | PRTY@2015-04-16 | PRTY | 0.01706 | -22.2% | -0.3791% | 5.1% |  |
| 2020-03-09 | MRC@2012-04-12 | MRC | 0.00634 | -51.4% | -0.3255% | 4.4% |  |
| 2017-06-16 | SN@2011-12-14 | SN | 0.02174 | 13.3% | 0.2886% | -3.9% |  |
| 2019-11-25 | BXC@2004-12-14 | BXC | 0.01228 | -23.2% | -0.2852% | 3.8% |  |
| 2021-12-02 | EHTH@2006-10-13 | EHTH | 0.01775 | 15.8% | 0.2806% | -3.8% |  |
| 2015-10-01 | OVAS@2013-04-30 | OVAS | 0.02377 | 11.5% | 0.2743% | -3.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.16 | -0.08 | 0.32 |

## Trials

Trials in this window, every evaluation counted: **39,566**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
