# r2_in10_buy_dip__z

IN10: a purchase after a sharp fall. Discretionary open-market purchase owner-days (IN1's EV_BUY: code P, no 10b5-1 flag, priced within 20% of the close, officers and directors who are people) of at least $25,000, known by 15:30; Z = the industry-adjusted log return over the L sessions before the first trade date / (sigma63 sqrt(L)); events with Z <= -2, x = min(-Z, 4) / 2, L = 10, decayed over 20 sessions, z-scored.

Family IN, catalogue idea IN10; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **-0.11** |
| Sharpe, gross, unsmoothed | -0.21 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.00 / -0.33 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | -0.08 / -0.15 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -462% / 25% / -187% |
| rank IC (1 session ahead), mean | 0.0009 |
| IC information ratio, annualised | 0.14 |
| IC t-stat (Newey-West, 10 lags) | 0.26 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | 0.0088 / 1.21 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.67 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.11 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.32 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.32 |
| Sharpe, net, traded one session later | -0.31 |
| Sharpe, net of the cost model ($100M) | -0.66 |
| annual return, net of 5 bps | -0.88% |
| daily turnover | 2.8% |
| cost-model cost a year | 1.32% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.54% / 0.21% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 29% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.63.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.11 | 0.00 |
| best-gross half-life | 60 | 20 |
| Sharpe, gross, unsmoothed | -0.21 | -0.08 |
| residual Sharpe after momentum and reversal | -0.00 | -0.17 |
| Sharpe, gross, returns clipped at ±30% | -0.08 | 0.05 |
| rank IC x 100 | 0.09 | -0.31 |
| IC t-stat | 0.26 | -1.20 |
| P&L t-stat, gross, unsmoothed | -0.67 | -0.28 |
| Sharpe, gross, best-net half-life | -0.11 | 0.00 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.32 | -0.15 |
| best-net half-life | 60 | 20 |
| style R² | 0.38 | 0.46 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | -0.11 | **-0.00** | -0.31 | 0.07 | 0.26 |
| unsmoothed (h0) | -0.21 | -0.33 | -0.07 | 0.11 | 0.07 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.15 | 0.14 | -0.23 | -0.06 | 0.03 | -0.02 | -0.47 | -0.11 | -0.28 | 0.01 | 0.30 | 0.35 | 0.34 | 0.36 | -0.22 | 0.38 | -0.72 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.65 | -0.21 | -1.29% | 0.80% | 6.4% |
| 2 | -0.68 | -0.34 | -1.45% | 0.64% | 5.1% |
| 5 | -0.79 | -0.47 | -1.75% | 0.60% | 4.8% |
| 10 | -0.71 | -0.41 | -1.75% | 0.60% | 4.8% |
| 20 | -0.38 | -0.14 | -1.09% | 0.51% | 4.1% |
| 40 | -0.38 | -0.17 | -1.09% | 0.38% | 3.0% |
| 60 | -0.32 | -0.11 | -0.88% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.09 | 0.20 | 0.27 | 0.04 | -0.09 | -0.18 | -0.04 | 0.08 | 0.08 | 0.18 | 0.12 | 0.08 | 0.23 | 0.31 | 0.50 | 0.63 | 0.76 | 0.68 | 0.56 | 0.64 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.13 | 0.58 | 0.32 | -1.23 | -1.75 | 0.58 | 0.32 |
| 2013 | 1.80 | 1.08 | 0.74 | -0.60 | -0.98 | 1.08 | 0.74 |
| 2014 | 0.58 | -0.90 | -1.15 | 0.22 | -0.25 | -0.90 | -1.15 |
| 2015 | 0.53 | -0.53 | -0.73 | -0.67 | -1.18 | -0.53 | -0.73 |
| 2016 | -1.81 | 0.72 | 0.50 | 0.71 | 0.14 | 0.72 | 0.50 |
| 2017 | 0.46 | -0.98 | -1.24 | 0.57 | 0.16 | -0.98 | -1.24 |
| 2018 | -0.93 | -0.31 | -0.55 | 0.02 | -0.62 | -0.31 | -0.55 |
| 2019 | 0.36 | -0.04 | -0.24 | -0.78 | -1.48 | -0.04 | -0.24 |
| 2020 | 0.73 | -0.92 | -1.09 | -0.98 | -1.17 | -0.92 | -1.09 |
| 2021 | 2.05 | 0.82 | 0.73 | 0.70 | 0.42 | 0.82 | 0.73 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe -0.11

- Top 1% of name-days: -462% of the gross P&L (25% of the absolute contributions); top 10 names: -187%.
- Returns clipped at ±30%: gross Sharpe -0.08 (return a year -0.22% against -0.31%).
- Against the market: long side -0.54% a year (Sharpe -0.17), short side 0.21% (Sharpe 0.12; positive = its names lagged the market); long share 164%. Raw: long 5.45%, short -5.76%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -193% | 0.59% | 0.38 | 0.34 |
| mid | 135% | -0.41% | -0.29 | 0.30 |
| high | 159% | -0.49% | -0.42 | 0.26 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AMHC@2004-01-02 | TVTY | 0.155% | -50.4% | 2272 |
| DRNA@2014-01-30 |  | 0.152% | -49.6% | 545 |
| FTAI@2015-05-15 | FTAI | 0.143% | -46.7% | 231 |
| FOSL@2004-01-02 | FOSL | 0.118% | -38.4% | 2019 |
| ARNA@2004-01-02 | ARNA | 0.107% | -34.7% | 1305 |
| COMM@2013-10-25 | COMM | -0.105% | 34.3% | 1586 |
| EXXI@2007-08-01 | EXXI | -0.098% | 32.0% | 699 |
| INSY@2013-05-02 | INSY | 0.097% | -31.5% | 1166 |
| IG@2004-01-02 | TLGT | 0.086% | -28.0% | 221 |
| AVP@2004-01-02 | AVP | -0.081% | 26.5% | 1032 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-11-18 | DRNA@2014-01-30 | DRNA | 0.01843 | 78.7% | 1.4505% | -47.3% |  |
| 2021-12-13 | ARNA@2004-01-02 | ARNA | 0.01041 | 80.4% | 0.8370% | -27.3% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | 0.00704 | 87.7% | 0.6177% | -20.1% |  |
| 2021-10-28 | CREE@2004-01-02 | WOLF | 0.01315 | 33.2% | 0.4366% | -14.2% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | 0.00438 | 97.6% | 0.4274% | -13.9% |  |
| 2014-01-16 | AVII@2004-01-02 | SRPT | 0.01020 | 40.1% | 0.4096% | -13.3% |  |
| 2017-08-10 | BW@2015-07-01 | BW | 0.00566 | -72.3% | -0.4090% | 13.3% |  |
| 2015-07-24 | IG@2004-01-02 | IG | 0.02118 | 19.0% | 0.4030% | -13.1% |  |
| 2014-04-21 | AVII@2004-01-02 | SRPT | 0.01019 | 39.3% | 0.4002% | -13.0% |  |
| 2017-03-01 | BW@2015-07-01 | BW | 0.01060 | -37.4% | -0.3965% | 12.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.21

- Top 1% of name-days: -69% of the gross P&L (41% of the absolute contributions); top 10 names: 58%.
- Returns clipped at ±30%: gross Sharpe -0.15 (return a year -0.29% against -0.41%).
- Against the market: long side -0.47% a year (Sharpe -0.17), short side 0.06% (Sharpe 0.04; positive = its names lagged the market); long share 115%. Raw: long 0.85%, short -1.27%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 20% | -0.08% | -0.07 | 0.10 |
| mid | 44% | -0.18% | -0.14 | 0.10 |
| high | 36% | -0.15% | -0.16 | 0.09 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MTDR@2012-02-02 | MTDR | -0.140% | 33.8% | 631 |
| VVI@2004-01-02 | VVI | -0.108% | 26.0% | 732 |
| LPI@2011-12-15 | LPI | 0.095% | -22.8% | 505 |
| GTT@2013-06-17 | GTT | 0.086% | -20.8% | 325 |
| MRC@2012-04-12 | MRC | -0.085% | 20.4% | 594 |
| MW@2004-01-02 | TLRD | -0.083% | 20.0% | 621 |
| RLGY@2012-10-11 | RLGY | -0.076% | 18.4% | 619 |
| APC@2004-01-02 |  | -0.076% | 18.2% | 617 |
| CRC@2014-12-01 | CRC | 0.073% | -17.7% | 361 |
| SCTY@2012-12-13 |  | 0.072% | -17.4% | 247 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-09 | MTDR@2012-02-02 | MTDR | 0.00985 | -64.1% | -0.6313% | 15.2% |  |
| 2020-03-09 | SM@2004-01-02 | SM | 0.00972 | -61.3% | -0.5956% | 14.4% |  |
| 2020-03-09 | CLR@2007-05-15 | CLR | 0.01001 | -52.5% | -0.5258% | 12.7% |  |
| 2020-03-09 | MRC@2012-04-12 | MRC | 0.01014 | -51.4% | -0.5210% | 12.6% |  |
| 2014-12-17 | CRK@2004-01-02 | CRK | 0.02143 | 23.6% | 0.5067% | -12.2% |  |
| 2019-11-13 | PRTY@2015-04-16 | PRTY | 0.01953 | -22.2% | -0.4339% | 10.5% |  |
| 2014-12-19 | CRK@2004-01-02 | CRK | 0.01919 | 22.5% | 0.4325% | -10.4% |  |
| 2014-12-17 | BCEI@2011-12-15 | BCEI | 0.02150 | 17.5% | 0.3757% | -9.1% |  |
| 2014-11-28 | OAS@2010-06-17 | OAS | 0.01381 | -27.2% | -0.3754% | 9.1% |  |
| 2012-12-10 | MCP@2010-07-29 | MCP | 0.01840 | 19.7% | 0.3622% | -8.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.08 | -0.05 | 0.18 |

## Trials

Trials in this window, every evaluation counted: **40,014**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
