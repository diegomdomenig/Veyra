# r2_in10_buy_dip__ctr1_thr1p5

IN10: a purchase after a sharp fall. Discretionary open-market purchase owner-days (IN1's EV_BUY: code P, no 10b5-1 flag, priced within 20% of the close, officers and directors who are people) of at least $25,000, known by 15:30; Z = the industry-adjusted log return over the L sessions before the first trade date / (sigma63 sqrt(L)); signed size ln((1 + bps of market cap at K-1) / 2) (IN1's scale) on the events with Z <= -1.5, L = 10, decayed over 20 sessions.

Family IN, catalogue idea IN10; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.52** |
| Sharpe, gross, unsmoothed | 0.52 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.63 / 0.63 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.52 / 0.52 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 231% / 49% / 26% |
| rank IC (1 session ahead), mean | -0.0021 |
| IC information ratio, annualised | -0.36 |
| IC t-stat (Newey-West, 10 lags) | -0.71 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | 0.0029 / 0.51 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.73 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.18 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.12 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.14 |
| Sharpe, net, traded one session later | -0.14 |
| Sharpe, net of the cost model ($100M) | -0.58 |
| annual return, net of 5 bps | -0.24% |
| daily turnover | 2.8% |
| cost-model cost a year | 1.25% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.21% / 0.14% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 42% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.22.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.52 | 0.71 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.52 | 0.71 |
| residual Sharpe after momentum and reversal | 0.63 | 0.79 |
| Sharpe, gross, returns clipped at ±30% | 0.52 | 0.69 |
| rank IC x 100 | -0.21 | -0.11 |
| IC t-stat | -0.71 | -0.44 |
| P&L t-stat, gross, unsmoothed | 1.73 | 2.37 |
| Sharpe, gross, best-net half-life | 0.18 | 0.71 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.12 | 0.17 |
| best-net half-life | 60 | 0 |
| style R² | 0.08 | 0.06 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.52 | **0.63** | 0.02 | -0.09 | 0.03 |
| unsmoothed (h0) | 0.52 | 0.63 | 0.02 | -0.09 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.02 | 0.08 | -0.06 | 0.03 | -0.06 | 0.14 | 0.11 | 0.10 | -0.03 | -0.09 | -0.14 | -0.19 | -0.14 | 0.14 | 0.08 | 0.09 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.14 | 0.52 | -0.29% | 1.26% | 10.0% |
| 2 | -0.42 | 0.06 | -0.91% | 0.92% | 7.3% |
| 5 | -0.30 | 0.14 | -0.66% | 0.82% | 6.5% |
| 10 | -0.37 | 0.03 | -0.88% | 0.79% | 6.3% |
| 20 | -0.62 | -0.32 | -1.65% | 0.57% | 4.5% |
| 40 | -0.33 | -0.03 | -0.71% | 0.41% | 3.2% |
| 60 | -0.12 | 0.18 | -0.24% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.21 | -0.24 | -0.16 | -0.43 | -0.35 | -0.35 | -0.21 | -0.23 | -0.26 | -0.10 | -0.06 | -0.06 | 0.15 | 0.10 | 0.23 | 0.19 | 0.30 | 0.36 | 0.44 | 0.48 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.06 | -0.56 | -1.28 | -0.56 | -1.28 | 0.05 | -0.27 |
| 2013 | -0.99 | -0.14 | -0.76 | -0.14 | -0.76 | 0.55 | 0.25 |
| 2014 | 0.16 | 0.83 | 0.01 | 0.83 | 0.01 | 1.26 | 0.94 |
| 2015 | 0.94 | 1.56 | 0.97 | 1.56 | 0.97 | 0.43 | 0.15 |
| 2016 | -2.04 | -0.24 | -0.96 | -0.24 | -0.96 | -1.84 | -2.16 |
| 2017 | -0.33 | 0.97 | 0.30 | 0.97 | 0.30 | 0.65 | 0.31 |
| 2018 | -1.04 | -0.10 | -0.96 | -0.10 | -0.96 | 0.09 | -0.20 |
| 2019 | 0.43 | 1.02 | 0.18 | 1.02 | 0.18 | 0.14 | -0.21 |
| 2020 | -0.46 | 1.13 | 0.73 | 1.13 | 0.73 | 0.21 | -0.06 |
| 2021 | 1.71 | -0.29 | -0.92 | -0.29 | -0.92 | 0.37 | 0.04 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.52

- Top 1% of name-days: 231% of the gross P&L (49% of the absolute contributions); top 10 names: 26%.
- Returns clipped at ±30%: gross Sharpe 0.52 (return a year 1.08% against 1.07%).
- Against the market: long side 0.36% a year (Sharpe 0.16), short side 0.71% (Sharpe 0.29; positive = its names lagged the market); long share 34%. Raw: long 2.52%, short -1.45%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 16% | 0.18% | 0.11 | 0.14 |
| mid | 77% | 0.83% | 0.46 | 0.14 |
| high | 6% | 0.07% | 0.05 | 0.14 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CRC@2014-12-01 | CRC | 0.159% | 14.8% | 468 |
| MTDR@2012-02-02 | MTDR | 0.157% | 14.6% | 909 |
| MINI@2004-01-02 | MINI | -0.137% | -12.8% | 976 |
| HEES@2006-01-31 | HEES | -0.113% | -10.5% | 1050 |
| KMI@2011-02-11 | KMI | 0.110% | 10.3% | 1069 |
| CRK@2004-01-02 | CRK | -0.106% | -9.9% | 339 |
| OAS@2010-06-17 | OAS | 0.105% | 9.8% | 862 |
| ASPS@2009-08-10 | ASPS | 0.103% | 9.6% | 992 |
| CMN@2004-01-02 | CMD | -0.094% | -8.8% | 1015 |
| SGMS@2004-01-02 | SGMS | 0.092% | 8.6% | 1069 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-09-29 | OVAS@2013-04-30 | OVAS | 0.01810 | -41.0% | -0.7417% | -6.9% |  |
| 2017-09-25 | PLSE@2016-05-18 | PLSE | 0.02309 | 24.4% | 0.5641% | 5.3% |  |
| 2020-03-09 | MTDR@2012-02-02 | MTDR | -0.00836 | -64.1% | 0.5362% | 5.0% |  |
| 2020-04-27 | CMN@2004-01-02 | CMD | -0.02381 | 21.2% | -0.5047% | -4.7% |  |
| 2020-03-09 | SM@2004-01-02 | SM | -0.00812 | -61.3% | 0.4974% | 4.6% |  |
| 2019-09-16 | CRC@2014-12-01 | CRC | 0.01186 | 38.0% | 0.4503% | 4.2% |  |
| 2020-03-09 | CLR@2007-05-15 | CLR | 0.00821 | -52.5% | -0.4313% | -4.0% |  |
| 2019-11-13 | PRTY@2015-04-16 | PRTY | 0.01915 | -22.2% | -0.4256% | -4.0% |  |
| 2014-11-28 | OAS@2010-06-17 | OAS | -0.01506 | -27.2% | 0.4094% | 3.8% |  |
| 2020-03-09 | MRC@2012-04-12 | MRC | 0.00773 | -51.4% | -0.3971% | -3.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.10 | -0.33 | -0.47 |

## Trials

Trials in this window, every evaluation counted: **41,232**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
