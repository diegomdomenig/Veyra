# r2_in10_buy_dip__bps1

IN10: a purchase after a sharp fall. Discretionary open-market purchase owner-days (IN1's EV_BUY: code P, no 10b5-1 flag, priced within 20% of the close, officers and directors who are people) of at least $25,000, known by 15:30; Z = the industry-adjusted log return over the L sessions before the first trade date / (sigma63 sqrt(L)); events with Z <= -2, x = min(-Z, 4) / 2, only purchases of at least 1 bp of market cap at K-1 (IN1's scale), L = 10, decayed over 20 sessions.

Family IN, catalogue idea IN10; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **-0.02** |
| Sharpe, gross, unsmoothed | -0.16 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.07 / -0.20 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.04 / -0.11 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -4273% / 33% / -1278% |
| rank IC (1 session ahead), mean | -0.0031 |
| IC information ratio, annualised | -0.38 |
| IC t-stat (Newey-West, 10 lags) | -0.41 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | -0.0098 / -0.66 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.54 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.02 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.17 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.17 |
| Sharpe, net, traded one session later | -0.27 |
| Sharpe, net of the cost model ($100M) | -0.58 |
| annual return, net of 5 bps | -0.47% |
| daily turnover | 2.1% |
| cost-model cost a year | 1.39% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.32% / -0.41% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 9% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.39.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.02 | 0.21 |
| best-gross half-life | 60 | 10 |
| Sharpe, gross, unsmoothed | -0.16 | -0.00 |
| residual Sharpe after momentum and reversal | 0.07 | 0.03 |
| Sharpe, gross, returns clipped at ±30% | 0.04 | 0.24 |
| rank IC x 100 | -0.31 | -0.20 |
| IC t-stat | -0.41 | -0.45 |
| P&L t-stat, gross, unsmoothed | -0.54 | -0.01 |
| Sharpe, gross, best-net half-life | -0.02 | 0.21 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.17 | 0.12 |
| best-net half-life | 60 | 10 |
| style R² | 0.17 | 0.30 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | -0.02 | **0.07** | -0.22 | 0.05 | 0.14 |
| unsmoothed (h0) | -0.16 | -0.20 | -0.03 | 0.04 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.13 | 0.16 | -0.10 | -0.07 | 0.05 | -0.00 | -0.33 | -0.08 | -0.16 | -0.05 | 0.22 | 0.24 | 0.19 | 0.21 | -0.13 | 0.17 | -0.32 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.39 | -0.16 | -0.52% | 0.29% | 2.3% |
| 2 | -0.51 | -0.32 | -0.74% | 0.24% | 1.9% |
| 5 | -0.43 | -0.26 | -0.68% | 0.24% | 1.9% |
| 10 | -0.21 | -0.04 | -0.37% | 0.25% | 2.0% |
| 20 | -0.19 | -0.03 | -0.44% | 0.29% | 2.3% |
| 40 | -0.23 | -0.08 | -0.60% | 0.27% | 2.1% |
| 60 | -0.17 | -0.02 | -0.47% | 0.27% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.31 | -0.45 | -0.24 | -0.32 | -0.77 | -1.05 | -0.46 | -0.19 | 0.27 | 0.03 | -0.04 | 0.34 | 0.10 | 0.22 | 0.75 | 0.31 | 0.07 | 0.19 | 0.29 | 0.33 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -2.92 | -0.07 | -0.27 | -1.13 | -1.42 | -0.07 | -0.27 |
| 2013 | nan | 1.53 | 1.39 | n/a | n/a | 1.53 | 1.39 |
| 2014 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2015 | -1.16 | -0.19 | -0.30 | 0.39 | 0.16 | -0.19 | -0.30 |
| 2016 | -0.88 | 0.32 | 0.13 | 0.92 | 0.54 | 0.32 | 0.13 |
| 2017 | -2.50 | -0.89 | -1.10 | -1.13 | -1.56 | -0.89 | -1.10 |
| 2018 | -0.84 | 0.03 | -0.14 | -0.95 | -1.30 | 0.03 | -0.14 |
| 2019 | 0.00 | 0.01 | -0.18 | 0.45 | 0.11 | 0.01 | -0.18 |
| 2020 | 3.70 | -0.46 | -0.65 | -0.66 | -0.85 | -0.46 | -0.65 |
| 2021 | nan | n/a | n/a | n/a | n/a | n/a | n/a |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe -0.02

- Top 1% of name-days: -4273% of the gross P&L (33% of the absolute contributions); top 10 names: -1278%.
- Returns clipped at ±30%: gross Sharpe 0.04 (return a year 0.10% against -0.06%).
- Against the market: long side 0.32% a year (Sharpe 0.09), short side -0.41% (Sharpe -0.23; positive = its names lagged the market); long share -345%. Raw: long 5.15%, short -5.20%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -1859% | 1.05% | 0.50 | 0.27 |
| mid | 1584% | -0.89% | -0.59 | 0.19 |
| high | 375% | -0.21% | -0.21 | 0.13 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| DCO@2004-01-02 | DCO | 0.213% | -377.3% | 434 |
| FOSL@2004-01-02 | FOSL | 0.211% | -374.2% | 1330 |
| SBGI@2004-01-02 | SBGI | 0.191% | -340.0% | 1486 |
| NFLX@2004-01-02 | NFLX | 0.149% | -264.1% | 1486 |
| LXU@2004-01-02 | LXU | -0.131% | 232.6% | 880 |
| DBD@2004-01-02 | DBD | -0.130% | 230.0% | 1173 |
| FTAI@2015-05-15 | FTAI | 0.125% | -221.3% | 134 |
| WFR@2004-01-02 | SUNE | -0.121% | 214.2% | 95 |
| RACK@2005-06-10 | SGI | 0.121% | -214.2% | 334 |
| CWH@2016-10-07 | CWH | 0.092% | -164.1% | 606 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-02-14 | FOSL@2004-01-02 | FOSL | 0.01890 | 87.7% | 1.6576% | -294.7% |  |
| 2012-07-10 | MAKO@2008-02-14 | MAKO | 0.01800 | -43.1% | -0.7752% | 137.8% |  |
| 2019-07-22 | LCI@2004-01-02 | LCI | 0.01883 | 40.8% | 0.7685% | -136.6% |  |
| 2015-11-06 | LXU@2004-01-02 | LXU | 0.01686 | -44.0% | -0.7424% | 132.0% |  |
| 2017-03-01 | BW@2015-07-01 | BW | 0.01967 | -37.4% | -0.7355% | 130.7% |  |
| 2016-01-19 | HDP@2014-12-12 | HDP | 0.01769 | -37.0% | -0.6543% | 116.3% |  |
| 2018-08-01 | DBD@2004-01-02 | DBD | 0.01698 | -37.9% | -0.6431% | 114.3% |  |
| 2019-07-31 | TWOU@2014-03-28 | TWOU | 0.00922 | -64.9% | -0.5989% | 106.5% |  |
| 2015-10-06 | UNT@2004-01-02 | UNT | 0.01845 | 31.4% | 0.5787% | -102.9% |  |
| 2018-08-08 | EXTR@2004-01-02 | EXTR | 0.01675 | -32.0% | -0.5366% | 95.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.16

- Top 1% of name-days: 152% of the gross P&L (41% of the absolute contributions); top 10 names: 159%.
- Returns clipped at ±30%: gross Sharpe -0.11 (return a year -0.14% against -0.21%).
- Against the market: long side -0.26% a year (Sharpe -0.12), short side 0.05% (Sharpe 0.04; positive = its names lagged the market); long share 123%. Raw: long -0.35%, short 0.15%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 9% | -0.02% | -0.02 | 0.04 |
| mid | 35% | -0.07% | -0.09 | 0.03 |
| high | 56% | -0.12% | -0.23 | 0.02 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MTDR@2012-02-02 | MTDR | -0.148% | 71.4% | 198 |
| CRC@2014-12-01 | CRC | 0.119% | -57.4% | 141 |
| RLGY@2012-10-11 | RLGY | -0.089% | 43.0% | 189 |
| SCTY@2012-12-13 |  | 0.081% | -39.3% | 67 |
| LPI@2011-12-15 | LPI | 0.080% | -38.4% | 123 |
| IVC@2004-01-02 | IVC | -0.077% | 37.0% | 154 |
| AMHC@2004-01-02 | TVTY | -0.076% | 36.8% | 232 |
| VVI@2004-01-02 | VVI | -0.075% | 36.1% | 232 |
| USCR@2011-02-01 | USCR | -0.073% | 35.1% | 192 |
| CHGO@2004-01-02 | BJRI | -0.072% | 34.7% | 232 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-09 | MTDR@2012-02-02 | MTDR | 0.01347 | -64.1% | -0.8638% | 41.7% |  |
| 2020-03-09 | CLR@2007-05-15 | CLR | 0.01389 | -52.5% | -0.7296% | 35.2% |  |
| 2020-03-09 | MRC@2012-04-12 | MRC | 0.01381 | -51.4% | -0.7096% | 34.3% |  |
| 2019-09-16 | CRC@2014-12-01 | CRC | 0.01659 | 38.0% | 0.6303% | -30.4% |  |
| 2020-03-06 | MTDR@2012-02-02 | MTDR | 0.01728 | -27.9% | -0.4829% | 23.3% |  |
| 2020-03-10 | CLR@2007-05-15 | CLR | 0.01333 | 33.2% | 0.4426% | -21.4% |  |
| 2019-11-25 | BXC@2004-12-14 | BXC | 0.01675 | -23.2% | -0.3891% | 18.8% |  |
| 2020-03-09 | UCO@2004-01-02 | AROC | 0.01413 | -26.2% | -0.3703% | 17.9% |  |
| 2020-03-19 | CNK@2007-04-24 | CNK | 0.00448 | 73.1% | 0.3276% | -15.8% |  |
| 2020-03-09 | ASIXw@2016-09-15 | ASIX | 0.01440 | -22.3% | -0.3208% | 15.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.41 | -0.87 | -0.36 |

## Trials

Trials in this window, every evaluation counted: **39,916**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
