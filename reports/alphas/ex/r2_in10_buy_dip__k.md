# r2_in10_buy_dip__k

IN10: a purchase after a sharp fall. Discretionary open-market purchase owner-days (IN1's EV_BUY: code P, no 10b5-1 flag, priced within 20% of the close, officers and directors who are people) of at least $25,000, known by 15:30; Z = the industry-adjusted log return over the L sessions before the first trade date / (sigma63 sqrt(L)); events with Z <= -2, x = min(-Z, 4) / 2, the fall measured over the 10 sessions before K (the fall the market sees at disclosure) instead of before the trade; decayed over 20 sessions.

Family IN, catalogue idea IN10; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.02** |
| Sharpe, gross, unsmoothed | -0.27 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.15 / -0.44 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.05 / -0.24 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 4035% / 23% / 1406% |
| rank IC (1 session ahead), mean | 0.0024 |
| IC information ratio, annualised | 0.35 |
| IC t-stat (Newey-West, 10 lags) | 0.66 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | -0.0112 / -1.40 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.86 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.02 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.19 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.19 |
| Sharpe, net, traded one session later | -0.21 |
| Sharpe, net of the cost model ($100M) | -0.51 |
| annual return, net of 5 bps | -0.51% |
| daily turnover | 2.6% |
| cost-model cost a year | 1.19% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.12% / 0.15% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 27% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.80.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.02 | 0.07 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.27 | -0.13 |
| residual Sharpe after momentum and reversal | 0.15 | -0.04 |
| Sharpe, gross, returns clipped at ±30% | 0.05 | 0.05 |
| rank IC x 100 | 0.24 | -0.13 |
| IC t-stat | 0.66 | -0.49 |
| P&L t-stat, gross, unsmoothed | -0.86 | -0.45 |
| Sharpe, gross, best-net half-life | 0.02 | 0.07 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.19 | -0.07 |
| best-net half-life | 60 | 60 |
| style R² | 0.37 | 0.55 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.02 | **0.15** | -0.29 | 0.07 | 0.25 |
| unsmoothed (h0) | -0.27 | -0.44 | -0.06 | 0.13 | 0.09 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.14 | 0.14 | -0.22 | -0.04 | 0.03 | -0.02 | -0.46 | -0.11 | -0.28 | 0.02 | 0.29 | 0.36 | 0.34 | 0.37 | -0.22 | 0.37 | -0.54 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.75 | -0.27 | -1.38% | 0.82% | 6.5% |
| 2 | -0.64 | -0.28 | -1.27% | 0.63% | 5.0% |
| 5 | -0.68 | -0.36 | -1.42% | 0.57% | 4.6% |
| 10 | -0.67 | -0.37 | -1.58% | 0.58% | 4.6% |
| 20 | -0.46 | -0.21 | -1.30% | 0.51% | 4.0% |
| 40 | -0.29 | -0.08 | -0.84% | 0.38% | 3.0% |
| 60 | -0.19 | 0.02 | -0.51% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.24 | 0.19 | 0.10 | -0.04 | -0.07 | 0.02 | -0.15 | 0.00 | -0.05 | 0.03 | 0.11 | 0.18 | 0.30 | 0.41 | 0.61 | 0.68 | 0.45 | 0.59 | 0.31 | 0.49 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.89 | 0.54 | 0.28 | -1.08 | -1.56 | 0.54 | 0.28 |
| 2013 | 0.55 | 1.47 | 1.15 | -0.02 | -0.61 | 1.47 | 1.15 |
| 2014 | 1.20 | -0.70 | -0.98 | -0.80 | -1.45 | -0.70 | -0.98 |
| 2015 | 0.83 | -0.21 | -0.42 | -1.63 | -2.11 | -0.21 | -0.42 |
| 2016 | -1.00 | 1.22 | 1.00 | 1.76 | 1.18 | 1.22 | 1.00 |
| 2017 | -0.82 | -1.17 | -1.41 | -0.08 | -0.60 | -1.17 | -1.41 |
| 2018 | -0.46 | -0.20 | -0.44 | -0.39 | -1.10 | -0.20 | -0.44 |
| 2019 | 0.46 | -0.42 | -0.62 | -0.51 | -1.22 | -0.42 | -0.62 |
| 2020 | 1.27 | -0.62 | -0.79 | -0.65 | -0.84 | -0.62 | -0.79 |
| 2021 | 1.04 | 0.73 | 0.63 | 1.12 | 0.85 | 0.73 | 0.63 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.02

- Top 1% of name-days: 4035% of the gross P&L (23% of the absolute contributions); top 10 names: 1406%.
- Returns clipped at ±30%: gross Sharpe 0.05 (return a year 0.12% against 0.05%).
- Against the market: long side -0.12% a year (Sharpe -0.04), short side 0.15% (Sharpe 0.10; positive = its names lagged the market); long share -413%. Raw: long 6.03%, short -5.98%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 1299% | 0.63% | 0.43 | 0.34 |
| mid | -198% | -0.10% | -0.07 | 0.31 |
| high | -1001% | -0.48% | -0.43 | 0.27 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| DRNA@2014-01-30 |  | 0.169% | 349.3% | 543 |
| AMRX@2018-05-07 | AMRX | -0.133% | -275.7% | 42 |
| TASR@2004-01-02 | AXON | 0.115% | 237.0% | 2008 |
| INSY@2013-05-02 | INSY | 0.113% | 232.6% | 1165 |
| MKTG@2011-04-21 |  | 0.109% | 224.6% | 438 |
| IG@2004-01-02 | TLGT | 0.108% | 223.3% | 222 |
| DCO@2004-01-02 | DCO | 0.104% | 215.2% | 740 |
| COMM@2013-10-25 | COMM | -0.099% | -204.1% | 1584 |
| ARNA@2004-01-02 | ARNA | 0.098% | 203.0% | 1400 |
| FTAI@2015-05-15 | FTAI | 0.097% | 200.8% | 229 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-11-18 | DRNA@2014-01-30 | DRNA | 0.02079 | 78.7% | 1.6368% | 338.5% |  |
| 2021-12-13 | ARNA@2004-01-02 | ARNA | 0.00941 | 80.4% | 0.7567% | 156.5% |  |
| 2019-07-10 | AMRX@2018-05-07 | AMRX | 0.01908 | -36.0% | -0.6866% | -142.0% |  |
| 2017-08-10 | BW@2015-07-01 | BW | 0.00817 | -72.3% | -0.5904% | -122.1% |  |
| 2019-07-22 | LCI@2004-01-02 | LCI | 0.01424 | 40.8% | 0.5811% | 120.2% |  |
| 2017-03-01 | BW@2015-07-01 | BW | 0.01291 | -37.4% | -0.4828% | -99.9% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | 0.00487 | 97.6% | 0.4752% | 98.3% |  |
| 2015-07-24 | IG@2004-01-02 | IG | 0.02291 | 19.0% | 0.4360% | 90.2% |  |
| 2018-02-02 | PI@2016-07-21 | PI | 0.00903 | -46.8% | -0.4226% | -87.4% |  |
| 2017-08-02 | VRTV@2014-07-02 | VRTV | 0.01961 | -18.4% | -0.3612% | -74.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.27

- Top 1% of name-days: 56% of the gross P&L (40% of the absolute contributions); top 10 names: 46%.
- Returns clipped at ±30%: gross Sharpe -0.24 (return a year -0.42% against -0.49%).
- Against the market: long side -0.60% a year (Sharpe -0.24), short side 0.10% (Sharpe 0.07; positive = its names lagged the market); long share 120%. Raw: long 0.12%, short -0.61%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 35% | -0.17% | -0.16 | 0.09 |
| mid | -8% | 0.04% | 0.03 | 0.09 |
| high | 73% | -0.36% | -0.36 | 0.08 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| OAS@2010-06-17 | OAS | -0.136% | 27.6% | 539 |
| VVI@2004-01-02 | VVI | -0.104% | 21.0% | 673 |
| MDCA@2004-01-02 | MDCA | 0.098% | -19.9% | 236 |
| LPI@2011-12-15 | LPI | 0.096% | -19.4% | 476 |
| HEES@2006-01-31 | HEES | -0.090% | 18.2% | 659 |
| NGVT@2016-05-16 | NGVT | -0.084% | 17.0% | 350 |
| MRC@2012-04-12 | MRC | -0.082% | 16.5% | 566 |
| X@2004-01-02 | X | -0.079% | 16.0% | 673 |
| ASPS@2009-08-10 | ASPS | 0.078% | -15.7% | 636 |
| MCP@2010-07-29 | MCP | 0.073% | -14.8% | 89 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-09 | SM@2004-01-02 | SM | 0.00753 | -61.3% | -0.4611% | 9.3% |  |
| 2014-11-28 | OAS@2010-06-17 | OAS | 0.01640 | -27.2% | -0.4458% | 9.0% |  |
| 2019-11-13 | PRTY@2015-04-16 | PRTY | 0.01944 | -22.2% | -0.4319% | 8.7% |  |
| 2020-03-09 | CLR@2007-05-15 | CLR | 0.00778 | -52.5% | -0.4087% | 8.3% |  |
| 2020-03-09 | MRC@2012-04-12 | MRC | 0.00770 | -51.4% | -0.3956% | 8.0% |  |
| 2012-12-10 | MCP@2010-07-29 | MCP | 0.01908 | 19.7% | 0.3755% | -7.6% |  |
| 2013-03-26 | LOGM@2009-07-01 | LOGM | 0.01867 | 19.6% | 0.3655% | -7.4% |  |
| 2019-01-14 | MW@2004-01-02 | TLRD | 0.01861 | -17.8% | -0.3308% | 6.7% |  |
| 2021-12-13 | TRHC@2016-09-29 | TRHC | 0.01728 | 17.5% | 0.3033% | -6.1% |  |
| 2016-11-09 | ALNY@2004-05-28 | ALNY | 0.01821 | 15.7% | 0.2865% | -5.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.29 | -0.03 | 0.30 |

## Trials

Trials in this window, every evaluation counted: **39,860**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
