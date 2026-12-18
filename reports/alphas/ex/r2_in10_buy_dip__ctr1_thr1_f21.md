# r2_in10_buy_dip__ctr1_thr1_f21

IN10: a purchase after a sharp fall. Discretionary open-market purchase owner-days (IN1's EV_BUY: code P, no 10b5-1 flag, priced within 20% of the close, officers and directors who are people) of at least $25,000, known by 15:30; Z = the industry-adjusted log return over the L sessions before the first trade date / (sigma63 sqrt(L)); signed size ln((1 + bps of market cap at K-1) / 2) (IN1's scale) on the events with Z <= -1, L = 21, decayed over 20 sessions.

Family IN, catalogue idea IN10; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.59** |
| Sharpe, gross, unsmoothed | 0.42 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.75 / 0.58 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.57 / 0.46 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 145% / 46% / 67% |
| rank IC (1 session ahead), mean | -0.0016 |
| IC information ratio, annualised | -0.28 |
| IC t-stat (Newey-West, 10 lags) | -0.70 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | -0.0042 / -0.83 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.22 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.45 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.14 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.04 |
| Sharpe, net, traded one session later | 0.11 |
| Sharpe, net of the cost model ($100M) | -0.32 |
| annual return, net of 5 bps | 0.29% |
| daily turnover | 2.9% |
| cost-model cost a year | 1.29% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.73% / 0.17% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 59% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.36.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.59 | 0.72 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.42 | 0.61 |
| residual Sharpe after momentum and reversal | 0.75 | 0.82 |
| Sharpe, gross, returns clipped at ±30% | 0.57 | 0.67 |
| rank IC x 100 | -0.16 | -0.19 |
| IC t-stat | -0.70 | -0.97 |
| P&L t-stat, gross, unsmoothed | 1.22 | 1.83 |
| Sharpe, gross, best-net half-life | 0.45 | 0.72 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.14 | 0.26 |
| best-net half-life | 60 | 2 |
| style R² | 0.10 | 0.09 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.59 | **0.75** | 0.00 | -0.12 | 0.03 |
| unsmoothed (h0) | 0.42 | 0.58 | 0.00 | -0.12 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.02 | 0.13 | -0.05 | 0.01 | -0.05 | 0.17 | 0.14 | 0.11 | -0.03 | -0.10 | -0.15 | -0.20 | -0.15 | 0.13 | 0.10 | 0.41 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.33 | 0.42 | -0.79% | 1.64% | 13.0% |
| 2 | 0.04 | 0.59 | 0.11% | 1.22% | 9.7% |
| 5 | -0.02 | 0.48 | -0.04% | 1.05% | 8.3% |
| 10 | -0.00 | 0.41 | -0.01% | 0.88% | 7.0% |
| 20 | -0.14 | 0.18 | -0.36% | 0.59% | 4.7% |
| 40 | 0.11 | 0.42 | 0.23% | 0.41% | 3.2% |
| 60 | 0.14 | 0.45 | 0.29% | 0.37% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.16 | -0.22 | -0.12 | -0.09 | -0.03 | 0.00 | 0.01 | 0.09 | -0.03 | 0.08 | 0.05 | 0.22 | 0.32 | 0.36 | 0.42 | 0.42 | 0.53 | 0.51 | 0.56 | 0.62 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.22 | 0.27 | -0.37 | 0.19 | -0.68 | -0.45 | -0.79 |
| 2013 | 0.32 | 1.19 | 0.62 | 0.73 | 0.00 | 0.72 | 0.38 |
| 2014 | 0.56 | 2.36 | 1.71 | 1.77 | 0.88 | 1.21 | 0.89 |
| 2015 | 0.46 | 1.03 | 0.47 | 1.68 | 0.95 | 0.35 | 0.07 |
| 2016 | -1.80 | -0.33 | -0.88 | -0.93 | -1.75 | -0.47 | -0.81 |
| 2017 | -0.95 | 0.78 | 0.12 | 0.56 | -0.34 | 0.84 | 0.52 |
| 2018 | -0.88 | -1.42 | -2.20 | -1.40 | -2.37 | 0.52 | 0.20 |
| 2019 | 0.38 | 0.46 | -0.27 | 0.71 | -0.23 | 1.11 | 0.77 |
| 2020 | -0.32 | 1.21 | 0.88 | 0.88 | 0.42 | 0.60 | 0.34 |
| 2021 | 0.75 | -0.13 | -0.61 | -0.75 | -1.39 | 0.04 | -0.25 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.59

- Top 1% of name-days: 145% of the gross P&L (46% of the absolute contributions); top 10 names: 67%.
- Returns clipped at ±30%: gross Sharpe 0.57 (return a year 1.37% against 1.49%).
- Against the market: long side 0.65% a year (Sharpe 0.24), short side 0.85% (Sharpe 0.31; positive = its names lagged the market); long share 43%. Raw: long 5.43%, short -3.94%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 41% | 0.62% | 0.32 | 0.22 |
| mid | 41% | 0.61% | 0.32 | 0.21 |
| high | 18% | 0.27% | 0.17 | 0.23 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ARVN@2018-09-27 | ARVN | 0.354% | 23.7% | 285 |
| ASPS@2009-08-10 | ASPS | 0.161% | 10.8% | 1513 |
| MTDR@2012-02-02 | MTDR | 0.137% | 9.2% | 1347 |
| SM@2004-01-02 | SM | -0.127% | -8.5% | 1550 |
| HTI@2004-11-01 | HALO | 0.121% | 8.1% | 1659 |
| QDEL@2004-01-02 | QDEL | 0.121% | 8.1% | 1659 |
| RLYP@2013-11-15 |  | 0.120% | 8.1% | 329 |
| DXPE@2004-01-02 | DXPE | -0.117% | -7.9% | 1494 |
| CRR@2004-01-02 | CRR | 0.117% | 7.8% | 1155 |
| AVII@2004-01-02 | SRPT | 0.113% | 7.6% | 1539 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-12-14 | ARVN@2018-09-27 | ARVN | 0.02395 | 95.1% | 2.2765% | 15.3% |  |
| 2016-04-07 | RLYP@2013-11-15 | RLYP | 0.01795 | 67.6% | 1.2139% | 8.1% |  |
| 2020-11-09 | CCL@2004-01-02 | CCL | -0.02088 | 39.3% | -0.8202% | -5.5% |  |
| 2020-12-15 | ARVN@2018-09-27 | ARVN | 0.02390 | 27.2% | 0.6496% | 4.4% |  |
| 2019-01-07 | LOXO@2014-08-01 | LOXO | -0.00848 | 66.3% | -0.5623% | -3.8% |  |
| 2016-12-27 | ELGX@2004-01-02 | ELGX | 0.01899 | -26.7% | -0.5072% | -3.4% |  |
| 2012-09-21 | HTI@2004-11-01 | HALO | 0.02088 | 24.0% | 0.5017% | 3.4% |  |
| 2015-10-06 | UNT@2004-01-02 | UNT | 0.01567 | 31.4% | 0.4915% | 3.3% |  |
| 2015-09-29 | OVAS@2013-04-30 | OVAS | 0.01072 | -41.0% | -0.4391% | -2.9% |  |
| 2016-01-11 | BLUE@2013-06-19 | BLUE | 0.02223 | -19.5% | -0.4330% | -2.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.42

- Top 1% of name-days: 184% of the gross P&L (47% of the absolute contributions); top 10 names: 49%.
- Returns clipped at ±30%: gross Sharpe 0.46 (return a year 1.09% against 1.00%).
- Against the market: long side 0.66% a year (Sharpe 0.26), short side 0.35% (Sharpe 0.13; positive = its names lagged the market); long share 66%. Raw: long 4.91%, short -3.91%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 55% | 0.55% | 0.32 | 0.20 |
| mid | 54% | 0.53% | 0.29 | 0.19 |
| high | -9% | -0.09% | -0.06 | 0.20 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | 0.147% | 14.8% | 1388 |
| ASPS@2009-08-10 | ASPS | 0.135% | 13.5% | 1364 |
| DXPE@2004-01-02 | DXPE | -0.124% | -12.5% | 1345 |
| CRC@2014-12-01 | CRC | 0.121% | 12.2% | 605 |
| BAS@2005-12-09 | BAS | -0.119% | -11.9% | 843 |
| MTDR@2012-02-02 | MTDR | 0.113% | 11.3% | 1220 |
| PLCE@2004-01-02 | PLCE | 0.113% | 11.3% | 1492 |
| AXK@2004-01-02 | AXDX | 0.110% | 11.1% | 783 |
| MINI@2004-01-02 | MINI | -0.109% | -10.9% | 1334 |
| ATRO@2004-01-02 | ATRO | 0.102% | 10.2% | 1159 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-11-09 | CCL@2004-01-02 | CCL | -0.02088 | 39.3% | -0.8202% | -8.2% |  |
| 2015-10-06 | UNT@2004-01-02 | UNT | 0.01893 | 31.4% | 0.5940% | 6.0% |  |
| 2016-12-27 | ELGX@2004-01-02 | ELGX | 0.02190 | -26.7% | -0.5848% | -5.9% |  |
| 2019-01-07 | LOXO@2014-08-01 | LOXO | -0.00866 | 66.3% | -0.5744% | -5.8% |  |
| 2015-09-29 | OVAS@2013-04-30 | OVAS | 0.01301 | -41.0% | -0.5333% | -5.4% |  |
| 2016-01-11 | BLUE@2013-06-19 | BLUE | 0.02464 | -19.5% | -0.4800% | -4.8% |  |
| 2020-03-09 | MTDR@2012-02-02 | MTDR | -0.00712 | -64.1% | 0.4565% | 4.6% |  |
| 2021-03-25 | ICPT@2012-10-11 | ICPT | 0.01985 | 22.0% | 0.4359% | 4.4% |  |
| 2020-06-05 | ATRO@2004-01-02 | ATRO | 0.01944 | 22.3% | 0.4332% | 4.4% |  |
| 2020-03-09 | SM@2004-01-02 | SM | -0.00692 | -61.3% | 0.4239% | 4.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.13 | -0.16 | -0.28 |

## Trials

Trials in this window, every evaluation counted: **41,288**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
