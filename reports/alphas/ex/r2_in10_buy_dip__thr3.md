# r2_in10_buy_dip__thr3

IN10: a purchase after a sharp fall. Discretionary open-market purchase owner-days (IN1's EV_BUY: code P, no 10b5-1 flag, priced within 20% of the close, officers and directors who are people) of at least $25,000, known by 15:30; Z = the industry-adjusted log return over the L sessions before the first trade date / (sigma63 sqrt(L)); events with Z <= -3 (variant b), x = min(-Z, 4) / 2, L = 10, decayed over 20 sessions.

Family IN, catalogue idea IN10; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **-0.03** |
| Sharpe, gross, unsmoothed | -0.03 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | -0.14 / -0.17 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.03 / -0.03 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -3222% / 38% / 662% |
| rank IC (1 session ahead), mean | 0.0048 |
| IC information ratio, annualised | 0.72 |
| IC t-stat (Newey-West, 10 lags) | 0.79 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | -0.0053 / -0.37 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.11 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | -0.03 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.21 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.21 |
| Sharpe, net, traded one session later | -0.27 |
| Sharpe, net of the cost model ($100M) | -0.95 |
| annual return, net of 5 bps | -0.37% |
| daily turnover | 2.0% |
| cost-model cost a year | 1.64% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.06% / -0.12% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 10% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.81.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.03 | 0.24 |
| best-gross half-life | 10 | 10 |
| Sharpe, gross, unsmoothed | -0.03 | 0.03 |
| residual Sharpe after momentum and reversal | -0.14 | 0.03 |
| Sharpe, gross, returns clipped at ±30% | 0.03 | 0.25 |
| rank IC x 100 | 0.48 | 0.22 |
| IC t-stat | 0.79 | 0.56 |
| P&L t-stat, gross, unsmoothed | -0.11 | 0.09 |
| Sharpe, gross, best-net half-life | -0.03 | 0.24 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.21 | 0.14 |
| best-net half-life | 10 | 10 |
| style R² | 0.13 | 0.30 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | -0.03 | **-0.14** | -0.07 | 0.10 | 0.08 |
| unsmoothed (h0) | -0.03 | -0.17 | -0.03 | 0.08 | 0.06 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.13 | 0.12 | -0.10 | -0.04 | 0.04 | 0.07 | -0.17 | -0.23 | -0.07 | 0.01 | 0.11 | 0.14 | 0.21 | 0.14 | -0.06 | 0.13 | -0.67 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.29 | -0.03 | -0.37% | 0.31% | 2.4% |
| 2 | -0.34 | -0.14 | -0.47% | 0.25% | 2.0% |
| 5 | -0.37 | -0.17 | -0.54% | 0.25% | 2.0% |
| 10 | -0.21 | -0.03 | -0.37% | 0.26% | 2.0% |
| 20 | -0.39 | -0.22 | -0.87% | 0.29% | 2.3% |
| 40 | -0.27 | -0.11 | -0.67% | 0.27% | 2.1% |
| 60 | -0.39 | -0.23 | -1.04% | 0.27% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.48 | 0.18 | -0.01 | 0.04 | -0.02 | -0.05 | -0.24 | 0.22 | 0.34 | 0.35 | 0.36 | 0.23 | 0.23 | 0.34 | 0.34 | 0.50 | 0.33 | 0.58 | 0.60 | 0.68 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 1.10 | -0.73 | -0.92 | 0.01 | -0.35 | -0.73 | -0.92 |
| 2013 | nan | 1.00 | 0.84 | n/a | n/a | 1.00 | 0.84 |
| 2014 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2015 | 0.18 | 0.26 | 0.07 | -0.13 | -0.44 | 0.26 | 0.07 |
| 2016 | -0.59 | 1.32 | 1.06 | 0.95 | 0.62 | 1.32 | 1.06 |
| 2017 | -1.06 | 0.69 | 0.47 | 0.57 | 0.33 | 0.69 | 0.47 |
| 2018 | 0.78 | -0.47 | -0.75 | -0.67 | -1.07 | -0.47 | -0.75 |
| 2019 | 0.22 | -0.68 | -0.96 | 0.13 | -0.38 | -0.68 | -0.96 |
| 2020 | 2.56 | -0.37 | -0.51 | -0.52 | -0.72 | -0.37 | -0.51 |
| 2021 | nan | n/a | n/a | n/a | n/a | n/a | n/a |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe -0.03

- Top 1% of name-days: -3222% of the gross P&L (38% of the absolute contributions); top 10 names: 662%.
- Returns clipped at ±30%: gross Sharpe 0.03 (return a year 0.05% against -0.05%).
- Against the market: long side 0.06% a year (Sharpe 0.03), short side -0.12% (Sharpe -0.09; positive = its names lagged the market); long share -96%. Raw: long 2.36%, short -2.41%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 105% | -0.06% | -0.05 | 0.08 |
| mid | 78% | -0.04% | -0.04 | 0.08 |
| high | -84% | 0.04% | 0.05 | 0.06 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SCTY@2012-12-13 |  | 0.162% | -308.6% | 129 |
| AMRX@2018-05-07 | AMRX | -0.119% | 226.0% | 28 |
| AMHC@2004-01-02 | TVTY | -0.111% | 212.0% | 554 |
| TPGE@2017-06-29 | MGY | -0.101% | 192.6% | 130 |
| USCR@2011-02-01 | USCR | -0.097% | 184.1% | 458 |
| RLGY@2012-10-11 | RLGY | -0.092% | 174.8% | 440 |
| LPI@2011-12-15 | LPI | 0.090% | -170.6% | 310 |
| VVI@2004-01-02 | VVI | -0.088% | 167.9% | 554 |
| FOSL@2004-01-02 | FOSL | 0.086% | -162.6% | 499 |
| RDYN@2006-06-28 | CSII | -0.077% | 146.9% | 502 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-09 | CLR@2007-05-15 | CLR | 0.01509 | -52.5% | -0.7924% | 150.9% |  |
| 2019-07-10 | AMRX@2018-05-07 | AMRX | 0.01789 | -36.0% | -0.6437% | 122.6% |  |
| 2015-10-06 | UNT@2004-01-02 | UNT | 0.01825 | 31.4% | 0.5724% | -109.0% |  |
| 2015-12-16 | SCTY@2012-12-13 | SCTY | 0.01552 | 34.1% | 0.5286% | -100.6% |  |
| 2020-03-12 | AMHC@2004-01-02 | TVTY | 0.01350 | -37.6% | -0.5075% | 96.6% |  |
| 2020-03-10 | CLR@2007-05-15 | CLR | 0.01492 | 33.2% | 0.4951% | -94.3% |  |
| 2019-11-25 | BXC@2004-12-14 | BXC | 0.01787 | -23.2% | -0.4152% | 79.1% |  |
| 2020-03-09 | NGVT@2016-05-16 | NGVT | 0.02055 | -19.6% | -0.4032% | 76.8% |  |
| 2020-03-19 | UCO@2004-01-02 | AROC | 0.00559 | 66.2% | 0.3698% | -70.4% |  |
| 2020-03-19 | EBIX@2004-01-02 | EBIX | 0.00622 | 58.6% | 0.3647% | -69.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.03

- Top 1% of name-days: 124% of the gross P&L (39% of the absolute contributions); top 10 names: 611%.
- Returns clipped at ±30%: gross Sharpe -0.03 (return a year -0.04% against -0.04%).
- Against the market: long side -0.21% a year (Sharpe -0.11), short side 0.17% (Sharpe 0.15; positive = its names lagged the market); long share 476%. Raw: long 0.07%, short -0.11%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 229% | -0.10% | -0.12 | 0.04 |
| mid | -345% | 0.14% | 0.19 | 0.04 |
| high | 216% | -0.09% | -0.13 | 0.03 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| LPI@2011-12-15 | LPI | 0.101% | -241.5% | 150 |
| SCTY@2012-12-13 |  | 0.088% | -210.0% | 69 |
| AMHC@2004-01-02 | TVTY | -0.083% | 198.7% | 253 |
| TPGE@2017-06-29 | MGY | -0.077% | 184.9% | 69 |
| USCR@2011-02-01 | USCR | -0.077% | 183.6% | 217 |
| VVI@2004-01-02 | VVI | -0.072% | 171.2% | 253 |
| CLR@2007-05-15 | CLR | -0.071% | 168.6% | 253 |
| TSE@2014-06-12 | TSE | 0.070% | -167.7% | 194 |
| RLGY@2012-10-11 | RLGY | -0.068% | 162.3% | 219 |
| UNT@2004-01-02 | UNT | -0.067% | 160.7% | 202 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-09 | CLR@2007-05-15 | CLR | 0.01600 | -52.5% | -0.8403% | 201.1% |  |
| 2020-03-10 | CLR@2007-05-15 | CLR | 0.01404 | 33.2% | 0.4661% | -111.5% |  |
| 2020-03-09 | UCO@2004-01-02 | AROC | 0.01618 | -26.2% | -0.4240% | 101.4% |  |
| 2019-11-25 | BXC@2004-12-14 | BXC | 0.01787 | -23.2% | -0.4152% | 99.3% |  |
| 2016-03-15 | ENDP@2004-01-02 | ENDP | 0.01534 | -22.6% | -0.3468% | 83.0% |  |
| 2015-11-30 | ACTY@2004-02-05 | PEIX | 0.01600 | 21.1% | 0.3379% | -80.8% |  |
| 2020-03-09 | NGVT@2016-05-16 | NGVT | 0.01667 | -19.6% | -0.3270% | 78.2% |  |
| 2020-03-06 | CLR@2007-05-15 | CLR | 0.01964 | -15.1% | -0.2964% | 70.9% |  |
| 2017-11-21 | OSUR@2004-01-02 | OSUR | 0.01589 | 18.6% | 0.2947% | -70.5% |  |
| 2016-11-30 | CRR@2004-01-02 | CRR | 0.01362 | 21.4% | 0.2913% | -69.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.71 | 0.06 | 0.56 |

## Trials

Trials in this window, every evaluation counted: **39,650**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
