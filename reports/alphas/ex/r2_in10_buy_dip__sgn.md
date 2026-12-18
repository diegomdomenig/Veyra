# r2_in10_buy_dip__sgn

IN10: a purchase after a sharp fall. Discretionary open-market purchase owner-days (IN1's EV_BUY: code P, no 10b5-1 flag, priced within 20% of the close, officers and directors who are people) of at least $25,000, known by 15:30; Z = the industry-adjusted log return over the L sessions before the first trade date / (sigma63 sqrt(L)); every purchase, x = clip(-Z, -4, 4) / 2 (after a fall for, after a rise against), L = 10, decayed over 20 sessions.

Family IN, catalogue idea IN10; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **-0.15** |
| Sharpe, gross, unsmoothed | -0.25 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.02 / -0.29 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | -0.01 / -0.11 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -249% / 21% / 77% |
| rank IC (1 session ahead), mean | 0.0018 |
| IC information ratio, annualised | 0.33 |
| IC t-stat (Newey-West, 10 lags) | 1.12 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 95% |
| event IC (scored names only), mean / t-stat | -0.0002 / -0.08 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.78 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.15 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.46 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.46 |
| Sharpe, net, traded one session later | -0.43 |
| Sharpe, net of the cost model ($100M) | -0.87 |
| annual return, net of 5 bps | -1.04% |
| daily turnover | 3.5% |
| cost-model cost a year | 1.38% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.07% / -0.43% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 96% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.15 | 0.02 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.25 | -0.19 |
| residual Sharpe after momentum and reversal | -0.02 | -0.07 |
| Sharpe, gross, returns clipped at ±30% | -0.01 | 0.10 |
| rank IC x 100 | 0.18 | -0.02 |
| IC t-stat | 1.12 | -0.14 |
| P&L t-stat, gross, unsmoothed | -0.78 | -0.60 |
| Sharpe, gross, best-net half-life | -0.15 | 0.02 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.46 | -0.19 |
| best-net half-life | 60 | 60 |
| style R² | 0.40 | 0.55 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | -0.15 | **-0.02** | -0.30 | 0.07 | 0.36 |
| unsmoothed (h0) | -0.25 | -0.29 | -0.14 | 0.11 | 0.08 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.15 | 0.19 | -0.16 | -0.05 | 0.03 | 0.04 | -0.55 | -0.10 | -0.25 | -0.09 | 0.30 | 0.34 | 0.28 | 0.30 | -0.17 | 0.40 | -0.77 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.29 | -0.25 | -3.41% | 2.50% | 19.9% |
| 2 | -0.97 | -0.23 | -2.52% | 1.69% | 13.4% |
| 5 | -0.80 | -0.20 | -1.98% | 1.22% | 9.7% |
| 10 | -0.67 | -0.19 | -1.59% | 0.90% | 7.2% |
| 20 | -0.60 | -0.20 | -1.39% | 0.67% | 5.3% |
| 40 | -0.51 | -0.18 | -1.16% | 0.51% | 4.0% |
| 60 | -0.46 | -0.15 | -1.04% | 0.45% | 3.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.18 | 0.11 | 0.03 | 0.07 | 0.14 | 0.09 | 0.08 | 0.09 | 0.20 | 0.26 | 0.24 | 0.24 | 0.33 | 0.32 | 0.33 | 0.25 | 0.22 | 0.21 | 0.31 | 0.36 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.85 | -0.68 | -0.90 | 0.16 | -0.62 | -0.68 | -0.90 |
| 2013 | 0.65 | -1.15 | -1.61 | -0.05 | -1.40 | -1.15 | -1.61 |
| 2014 | 0.34 | -0.07 | -0.48 | -0.56 | -1.76 | -0.07 | -0.48 |
| 2015 | 0.19 | -1.98 | -2.25 | -1.65 | -2.56 | -1.98 | -2.25 |
| 2016 | -0.30 | 1.10 | 0.78 | -0.01 | -1.08 | 1.10 | 0.78 |
| 2017 | -0.10 | 0.88 | 0.47 | -0.32 | -1.53 | 0.88 | 0.47 |
| 2018 | -0.31 | -0.99 | -1.33 | -1.35 | -2.52 | -0.99 | -1.33 |
| 2019 | 0.81 | 0.21 | -0.12 | -0.44 | -1.65 | 0.21 | -0.12 |
| 2020 | -0.55 | 0.37 | 0.12 | -0.24 | -1.11 | 0.37 | 0.12 |
| 2021 | 0.13 | 0.93 | 0.61 | 1.79 | 0.75 | 0.93 | 0.61 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe -0.15

- Top 1% of name-days: -249% of the gross P&L (21% of the absolute contributions); top 10 names: 77%.
- Returns clipped at ±30%: gross Sharpe -0.01 (return a year -0.01% against -0.35%).
- Against the market: long side 0.07% a year (Sharpe 0.03), short side -0.43% (Sharpe -0.29; positive = its names lagged the market); long share -20%. Raw: long 7.95%, short -8.30%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 64% | -0.22% | -0.19 | 0.35 |
| mid | 72% | -0.25% | -0.18 | 0.33 |
| high | -37% | 0.13% | 0.13 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | -0.189% | 54.6% | 2328 |
| AXSM@2015-11-19 | AXSM | -0.102% | 29.4% | 695 |
| BLNK@2018-02-14 | BLNK | 0.101% | -29.1% | 336 |
| GMCR@2004-01-02 |  | -0.073% | 20.9% | 1068 |
| TROX@2012-06-18 | TROX | -0.068% | 19.7% | 1656 |
| CLF@2004-01-02 | CLF | 0.064% | -18.3% | 2223 |
| PETD@2004-01-02 | PDCE | -0.063% | 18.1% | 2517 |
| ESPR@2013-06-26 | ESPR | 0.061% | -17.7% | 1762 |
| AXK@2004-01-02 | AXDX | 0.057% | -16.6% | 1302 |
| CPE@2004-01-02 | CPE | -0.055% | 16.0% | 1425 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.01215 | 199.7% | -2.4277% | 70.0% |  |
| 2018-03-28 | SRNE@2013-10-25 | SRNE | -0.01134 | -27.0% | 0.3059% | -8.8% |  |
| 2019-11-19 | ATNX@2017-06-14 | ATNX | 0.00856 | 35.7% | 0.3052% | -8.8% |  |
| 2021-04-13 | DFBH@2018-05-24 | AHCO | -0.01471 | -19.7% | 0.2904% | -8.4% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | -0.00350 | -81.2% | 0.2844% | -8.2% | yes |
| 2021-04-29 | AAVL@2014-07-31 | ADVM | 0.00450 | -62.3% | -0.2802% | 8.1% |  |
| 2021-11-02 | CD@2004-01-02 | CAR | -0.00245 | 108.3% | -0.2656% | 7.7% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | -0.00351 | 70.5% | -0.2473% | 7.1% |  |
| 2020-03-17 | DBD@2004-01-02 | DBD | 0.00501 | 49.4% | 0.2472% | -7.1% |  |
| 2016-11-04 | MDCA@2004-01-02 | MDCA | 0.00415 | -59.5% | -0.2468% | 7.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.25

- Top 1% of name-days: 11% of the gross P&L (38% of the absolute contributions); top 10 names: 135%.
- Returns clipped at ±30%: gross Sharpe -0.11 (return a year -0.27% against -0.67%).
- Against the market: long side -0.20% a year (Sharpe -0.07), short side -0.47% (Sharpe -0.21; positive = its names lagged the market); long share 30%. Raw: long 7.82%, short -8.49%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 119% | -0.79% | -0.49 | 0.32 |
| mid | 52% | -0.35% | -0.20 | 0.31 |
| high | -71% | 0.48% | 0.33 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | -0.218% | 32.6% | 2231 |
| OPK@2007-06-13 | OPK | -0.206% | 30.8% | 1279 |
| OFG@2004-01-02 | OFG | -0.147% | 22.1% | 2420 |
| MTDR@2012-02-02 | MTDR | -0.123% | 18.4% | 1900 |
| ARVN@2018-09-27 | ARVN | -0.108% | 16.2% | 479 |
| SCH@2004-01-02 | SCHW | 0.106% | -15.9% | 2420 |
| KOD@2018-10-04 | KOD | -0.103% | 15.5% | 458 |
| VCG@2005-02-09 | WIN | -0.099% | 14.8% | 1308 |
| EQT@2004-01-02 | EQT | -0.095% | 14.2% | 2420 |
| COTY@2013-06-13 | COTY | 0.091% | -13.7% | 1704 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.01350 | 199.7% | -2.6961% | 40.4% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00977 | 95.1% | -0.9288% | 13.9% |  |
| 2015-04-27 | VCG@2005-02-09 | WIN | -0.01789 | 35.5% | -0.6351% | 9.5% |  |
| 2016-04-07 | RLYP@2013-11-15 | RLYP | 0.00816 | 67.6% | 0.5519% | -8.3% |  |
| 2020-11-09 | CCL@2004-01-02 | CCL | 0.01205 | 39.3% | 0.4733% | -7.1% |  |
| 2021-11-05 | ANVS@2020-01-29 | ANVS | 0.02286 | 18.1% | 0.4145% | -6.2% |  |
| 2020-07-27 | OMAM@2014-10-09 | BSIG | -0.02526 | 16.2% | -0.4090% | 6.1% |  |
| 2021-06-30 | CVM@2004-01-02 | CVM | -0.01156 | -32.3% | 0.3738% | -5.6% |  |
| 2015-08-03 | BKS@2004-01-02 | BKS | 0.01086 | -34.4% | -0.3738% | 5.6% |  |
| 2015-11-02 | CONN@2004-01-02 | CONN | -0.01866 | 19.3% | -0.3601% | 5.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.08 | 0.21 | 0.30 |

## Trials

Trials in this window, every evaluation counted: **40,084**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
