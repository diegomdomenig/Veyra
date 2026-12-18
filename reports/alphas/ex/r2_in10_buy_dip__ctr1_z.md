# r2_in10_buy_dip__ctr1_z

IN10: a purchase after a sharp fall. Discretionary open-market purchase owner-days (IN1's EV_BUY: code P, no 10b5-1 flag, priced within 20% of the close, officers and directors who are people) of at least $25,000, known by 15:30; Z = the industry-adjusted log return over the L sessions before the first trade date / (sigma63 sqrt(L)); signed size ln((1 + bps of market cap at K-1) / 2) (IN1's scale: purchases above 1 bp count for, smaller ones against) on the events with Z <= -2, L = 10, decayed over 20 sessions, z-scored.

Family IN, catalogue idea IN10; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.41** |
| Sharpe, gross, unsmoothed | 0.29 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.48 / 0.38 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.44 / 0.29 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 259% / 48% / 62% |
| rank IC (1 session ahead), mean | 0.0019 |
| IC information ratio, annualised | 0.30 |
| IC t-stat (Newey-West, 10 lags) | 0.49 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | -0.0078 / -1.10 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.91 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.41 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.08 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.08 |
| Sharpe, net, traded one session later | -0.03 |
| Sharpe, net of the cost model ($100M) | -1.15 |
| annual return, net of 5 bps | 0.17% |
| daily turnover | 5.0% |
| cost-model cost a year | 3.68% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.09% / 0.85% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 29% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.41 | 0.53 |
| best-gross half-life | 10 | 10 |
| Sharpe, gross, unsmoothed | 0.29 | 0.41 |
| residual Sharpe after momentum and reversal | 0.48 | 0.52 |
| Sharpe, gross, returns clipped at ±30% | 0.44 | 0.52 |
| rank IC x 100 | 0.19 | 0.11 |
| IC t-stat | 0.49 | 0.35 |
| P&L t-stat, gross, unsmoothed | 0.91 | 1.39 |
| Sharpe, gross, best-net half-life | 0.41 | 0.53 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.08 | 0.27 |
| best-net half-life | 10 | 10 |
| style R² | 0.03 | 0.11 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.41 | **0.48** | -0.01 | -0.05 | 0.01 |
| unsmoothed (h0) | 0.29 | 0.38 | 0.00 | -0.06 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.02 | 0.01 | -0.03 | -0.01 | -0.06 | -0.01 | 0.08 | 0.01 | -0.03 | -0.03 | -0.03 | -0.10 | -0.03 | 0.01 | 0.03 | 0.26 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.19 | 0.29 | -0.38% | 0.89% | 7.0% |
| 2 | -0.13 | 0.24 | -0.28% | 0.69% | 5.5% |
| 5 | -0.03 | 0.31 | -0.07% | 0.64% | 5.1% |
| 10 | 0.08 | 0.41 | 0.17% | 0.63% | 5.0% |
| 20 | -0.14 | 0.13 | -0.38% | 0.53% | 4.2% |
| 40 | -0.26 | -0.03 | -0.67% | 0.39% | 3.1% |
| 60 | -0.21 | 0.02 | -0.53% | 0.36% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.19 | 0.16 | -0.09 | -0.20 | -0.24 | -0.50 | -0.44 | -0.51 | -0.56 | -0.44 | -0.22 | -0.24 | -0.31 | 0.13 | 0.36 | 0.55 | 0.61 | 0.71 | 0.57 | 0.52 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.21 | -0.07 | -0.43 | -1.24 | -1.75 | -0.07 | -0.43 |
| 2013 | 0.83 | 0.31 | 0.04 | 0.20 | -0.19 | 0.31 | 0.04 |
| 2014 | -0.48 | 0.94 | 0.59 | 0.09 | -0.46 | 0.94 | 0.59 |
| 2015 | 2.29 | 1.57 | 1.24 | 1.68 | 1.18 | 1.57 | 1.24 |
| 2016 | -2.38 | -0.78 | -1.18 | -0.02 | -0.62 | -0.78 | -1.18 |
| 2017 | -1.06 | -0.73 | -1.08 | -0.58 | -1.07 | -0.73 | -1.08 |
| 2018 | -0.38 | -0.45 | -0.90 | -1.01 | -1.66 | -0.45 | -0.90 |
| 2019 | 0.53 | 1.65 | 1.23 | 1.24 | 0.62 | 1.65 | 1.23 |
| 2020 | 2.94 | 0.57 | 0.36 | 1.32 | 1.09 | 0.57 | 0.36 |
| 2021 | 1.89 | 0.58 | 0.39 | 0.02 | -0.26 | 0.58 | 0.39 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.41

- Top 1% of name-days: 259% of the gross P&L (48% of the absolute contributions); top 10 names: 62%.
- Returns clipped at ±30%: gross Sharpe 0.44 (return a year 1.00% against 0.94%).
- Against the market: long side 0.09% a year (Sharpe 0.03), short side 0.85% (Sharpe 0.34; positive = its names lagged the market); long share 9%. Raw: long 3.85%, short -2.92%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 59% | 0.55% | 0.29 | 0.18 |
| mid | -32% | -0.30% | -0.18 | 0.17 |
| high | 73% | 0.68% | 0.43 | 0.18 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CRC@2014-12-01 | CRC | 0.163% | 17.3% | 624 |
| KMI@2011-02-11 | KMI | 0.142% | 15.1% | 1347 |
| FOSL@2004-01-02 | FOSL | 0.137% | 14.6% | 1223 |
| CRR@2004-01-02 | CRR | 0.135% | 14.4% | 973 |
| OAS@2010-06-17 | OAS | 0.128% | 13.6% | 1124 |
| MRC@2012-04-12 | MRC | -0.123% | -13.1% | 1099 |
| VVI@2004-01-02 | VVI | 0.117% | 12.5% | 1349 |
| SGMS@2004-01-02 | SGMS | -0.116% | -12.4% | 1349 |
| WAIR@2011-07-28 |  | 0.104% | 11.1% | 883 |
| EXTR@2004-01-02 | EXTR | -0.103% | -11.0% | 578 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-09 | MRC@2012-04-12 | MRC | 0.01868 | -51.4% | -0.9601% | -10.3% |  |
| 2020-03-19 | CNK@2007-04-24 | CNK | 0.00951 | 73.1% | 0.6950% | 7.4% |  |
| 2014-11-28 | OAS@2010-06-17 | OAS | -0.02527 | -27.2% | 0.6868% | 7.3% |  |
| 2015-12-16 | SCTY@2012-12-13 | SCTY | 0.01968 | 34.1% | 0.6702% | 7.2% |  |
| 2013-04-09 | ANV@2007-05-10 | ANV | -0.02188 | 30.2% | -0.6607% | -7.1% |  |
| 2019-11-13 | PRTY@2015-04-16 | PRTY | 0.02579 | -22.2% | -0.5731% | -6.1% |  |
| 2018-01-10 | AFSI@2006-11-13 | AFSI | -0.02231 | 25.0% | -0.5584% | -6.0% |  |
| 2013-04-26 | LOGM@2009-07-01 | LOGM | 0.02589 | 21.3% | 0.5524% | 5.9% |  |
| 2019-01-16 | UNFI@2004-01-02 | UNFI | 0.01940 | 28.3% | 0.5489% | 5.9% |  |
| 2021-12-13 | TRHC@2016-09-29 | TRHC | 0.03021 | 17.5% | 0.5301% | 5.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.29

- Top 1% of name-days: 193% of the gross P&L (51% of the absolute contributions); top 10 names: 94%.
- Returns clipped at ±30%: gross Sharpe 0.29 (return a year 0.58% against 0.58%).
- Against the market: long side 0.13% a year (Sharpe 0.06), short side 0.45% (Sharpe 0.20; positive = its names lagged the market); long share 22%. Raw: long 1.49%, short -0.91%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 23% | 0.13% | 0.08 | 0.10 |
| mid | 23% | 0.14% | 0.09 | 0.09 |
| high | 53% | 0.31% | 0.22 | 0.10 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MTDR@2012-02-02 | MTDR | 0.190% | 32.8% | 631 |
| OAS@2010-06-17 | OAS | 0.176% | 30.3% | 598 |
| SCTY@2012-12-13 |  | 0.147% | 25.4% | 247 |
| SM@2004-01-02 | SM | -0.133% | -22.9% | 716 |
| MRC@2012-04-12 | MRC | -0.131% | -22.6% | 594 |
| WPXw@2011-12-12 | WPX | 0.108% | 18.6% | 608 |
| WAIR@2011-07-28 | WAIR | 0.094% | 16.3% | 480 |
| CRC@2014-12-01 | CRC | 0.093% | 16.1% | 361 |
| AXK@2004-01-02 | AXDX | 0.092% | 16.0% | 408 |
| HEES@2006-01-31 | HEES | -0.092% | -15.9% | 717 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-09 | MTDR@2012-02-02 | MTDR | -0.01438 | -64.1% | 0.9224% | 16.0% |  |
| 2020-03-09 | MRC@2012-04-12 | MRC | 0.01538 | -51.4% | -0.7901% | -13.7% |  |
| 2014-12-17 | CRK@2004-01-02 | CRK | 0.02864 | 23.6% | 0.6773% | 11.7% |  |
| 2014-11-28 | OAS@2010-06-17 | OAS | -0.02386 | -27.2% | 0.6485% | 11.2% |  |
| 2019-11-13 | PRTY@2015-04-16 | PRTY | 0.02579 | -22.2% | -0.5731% | -9.9% |  |
| 2014-12-19 | CRK@2004-01-02 | CRK | 0.02511 | 22.5% | 0.5659% | 9.8% |  |
| 2021-12-13 | TRHC@2016-09-29 | TRHC | 0.02960 | 17.5% | 0.5195% | 9.0% |  |
| 2012-12-10 | MCP@2010-07-29 | MCP | 0.02603 | 19.7% | 0.5124% | 8.9% |  |
| 2016-12-20 | KNDI@2008-03-18 | KNDI | 0.04898 | 10.4% | 0.5102% | 8.8% |  |
| 2013-03-26 | LOGM@2009-07-01 | LOGM | 0.02593 | 19.6% | 0.5075% | 8.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.43 | -0.10 | 0.00 |

## Trials

Trials in this window, every evaluation counted: **40,910**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
