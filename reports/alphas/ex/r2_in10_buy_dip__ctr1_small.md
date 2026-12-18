# r2_in10_buy_dip__ctr1_small

IN10: a purchase after a sharp fall. Discretionary open-market purchase owner-days (IN1's EV_BUY: code P, no 10b5-1 flag, priced within 20% of the close, officers and directors who are people) of at least $25,000, known by 15:30; Z = the industry-adjusted log return over the L sessions before the first trade date / (sigma63 sqrt(L)); signed size ln((1 + bps of market cap at K-1) / 2) (IN1's scale: purchases above 1 bp count for, smaller ones against) on the events with Z <= -2, L = 10, decayed over 20 sessions, traded in the less liquid half only.

Family IN, catalogue idea IN10; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.21** |
| Sharpe, gross, unsmoothed | 0.15 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.23 / 0.19 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.28 / 0.18 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 276% / 41% / 106% |
| rank IC (1 session ahead), mean | 0.0027 |
| IC information ratio, annualised | 0.64 |
| IC t-stat (Newey-West, 10 lags) | 1.05 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | -0.0095 / -1.01 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.53 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.21 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.07 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.07 |
| Sharpe, net, traded one session later | -0.18 |
| Sharpe, net of the cost model ($100M) | -1.78 |
| annual return, net of 5 bps | -0.20% |
| daily turnover | 5.1% |
| cost-model cost a year | 6.17% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.71% / -0.13% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 29% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.21 | 0.26 |
| best-gross half-life | 10 | 10 |
| Sharpe, gross, unsmoothed | 0.15 | 0.17 |
| residual Sharpe after momentum and reversal | 0.23 | 0.20 |
| Sharpe, gross, returns clipped at ±30% | 0.28 | 0.29 |
| rank IC x 100 | 0.27 | 0.05 |
| IC t-stat | 1.05 | 0.22 |
| P&L t-stat, gross, unsmoothed | 0.53 | 0.65 |
| Sharpe, gross, best-net half-life | 0.21 | 0.26 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.07 | 0.04 |
| best-net half-life | 10 | 10 |
| style R² | 0.02 | 0.08 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.21 | **0.23** | -0.04 | 0.00 | 0.00 |
| unsmoothed (h0) | 0.15 | 0.19 | -0.01 | -0.03 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | -0.00 | -0.02 | -0.00 | -0.04 | -0.02 | -0.07 | -0.02 | -0.04 | -0.01 | 0.05 | 0.04 | -0.03 | 0.04 | -0.02 | 0.02 | -0.06 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.28 | 0.15 | -0.67% | 0.95% | 7.5% |
| 2 | -0.44 | -0.12 | -1.10% | 0.71% | 5.6% |
| 5 | -0.39 | -0.09 | -0.99% | 0.66% | 5.2% |
| 10 | -0.07 | 0.21 | -0.20% | 0.65% | 5.1% |
| 20 | -0.10 | 0.13 | -0.33% | 0.55% | 4.4% |
| 40 | -0.43 | -0.23 | -1.35% | 0.42% | 3.3% |
| 60 | -0.45 | -0.25 | -1.36% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.27 | 0.16 | 0.13 | -0.01 | 0.02 | -0.18 | -0.24 | -0.20 | -0.18 | -0.29 | -0.18 | -0.09 | -0.06 | 0.06 | 0.18 | 0.30 | 0.40 | 0.34 | 0.30 | 0.20 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.27 | -0.05 | -0.33 | -1.09 | -1.49 | -0.05 | -0.33 |
| 2013 | 0.18 | -0.04 | -0.23 | -1.13 | -1.40 | -0.04 | -0.23 |
| 2014 | 0.85 | -0.36 | -0.72 | 0.08 | -0.45 | -0.36 | -0.72 |
| 2015 | 1.39 | 0.59 | 0.30 | 0.81 | 0.33 | 0.59 | 0.30 |
| 2016 | -0.84 | -0.27 | -0.59 | 1.60 | 1.08 | -0.27 | -0.59 |
| 2017 | 0.44 | -0.19 | -0.52 | -0.43 | -0.88 | -0.19 | -0.52 |
| 2018 | 0.31 | 0.23 | -0.16 | -0.39 | -0.98 | 0.23 | -0.16 |
| 2019 | -0.55 | 1.09 | 0.77 | 0.28 | -0.26 | 1.09 | 0.77 |
| 2020 | 1.25 | 0.05 | -0.15 | 0.88 | 0.64 | 0.05 | -0.15 |
| 2021 | 0.53 | 0.65 | 0.50 | -0.21 | -0.45 | 0.65 | 0.50 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.21

- Top 1% of name-days: 276% of the gross P&L (41% of the absolute contributions); top 10 names: 106%.
- Returns clipped at ±30%: gross Sharpe 0.28 (return a year 0.78% against 0.58%).
- Against the market: long side 0.71% a year (Sharpe 0.22), short side -0.13% (Sharpe -0.05; positive = its names lagged the market); long share 122%. Raw: long 4.48%, short -3.90%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 76% | 0.44% | 0.17 | 0.36 |
| mid | 21% | 0.12% | 0.07 | 0.18 |
| high | 3% | 0.02% | 0.51 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| VVI@2004-01-02 | VVI | 0.230% | 39.6% | 1349 |
| EXTR@2004-01-02 | EXTR | -0.223% | -38.5% | 573 |
| AMRX@2018-05-07 | AMRX | 0.174% | 29.9% | 33 |
| CHGO@2004-01-02 | BJRI | -0.160% | -27.6% | 1349 |
| BGC@2004-01-02 |  | 0.153% | 26.3% | 844 |
| CRC@2014-12-01 | CRC | 0.152% | 26.1% | 203 |
| SGMS@2004-01-02 | SGMS | -0.150% | -25.8% | 924 |
| BZH@2004-01-02 | BZH | 0.150% | 25.8% | 1206 |
| KNw@2014-02-14 | KN | 0.148% | 25.5% | 946 |
| WBS@2004-01-02 | WBS | 0.144% | 24.8% | 1081 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-09 | MRC@2012-04-12 | MRC | 0.02418 | -51.4% | -1.2425% | -21.4% |  |
| 2019-07-22 | LCI@2004-01-02 | LCI | 0.02293 | 40.8% | 0.9355% | 16.1% |  |
| 2013-04-26 | LOGM@2009-07-01 | LOGM | 0.04104 | 21.3% | 0.8754% | 15.1% |  |
| 2016-12-27 | ELGX@2004-01-02 | ELGX | 0.03056 | -26.7% | -0.8161% | -14.1% |  |
| 2013-03-26 | LOGM@2009-07-01 | LOGM | 0.04079 | 19.6% | 0.7985% | 13.8% |  |
| 2019-07-10 | AMRX@2018-05-07 | AMRX | -0.02192 | -36.0% | 0.7887% | 13.6% |  |
| 2019-11-13 | PRTY@2015-04-16 | PRTY | 0.03030 | -22.2% | -0.6734% | -11.6% |  |
| 2018-01-10 | AFSI@2006-11-13 | AFSI | -0.02674 | 25.0% | -0.6691% | -11.5% |  |
| 2015-09-29 | OVAS@2013-04-30 | OVAS | 0.01557 | -41.0% | -0.6382% | -11.0% |  |
| 2021-12-13 | TRHC@2016-09-29 | TRHC | 0.03615 | 17.5% | 0.6343% | 10.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.15

- Top 1% of name-days: 171% of the gross P&L (44% of the absolute contributions); top 10 names: 35%.
- Returns clipped at ±30%: gross Sharpe 0.18 (return a year 0.42% against 0.35%).
- Against the market: long side 0.25% a year (Sharpe 0.09), short side 0.09% (Sharpe 0.04; positive = its names lagged the market); long share 73%. Raw: long 1.61%, short -1.27%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -46% | -0.16% | -0.07 | 0.19 |
| mid | 146% | 0.51% | 0.31 | 0.10 |
| high | -0% | -0.00% | -0.32 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| HEES@2006-01-31 | HEES | -0.236% | -67.8% | 716 |
| IVC@2004-01-02 | IVC | -0.190% | -54.7% | 549 |
| MINI@2004-01-02 | MINI | -0.184% | -52.8% | 693 |
| AXL@2004-01-02 | AXL | 0.170% | 49.0% | 526 |
| VVI@2004-01-02 | VVI | 0.167% | 47.9% | 731 |
| CRK@2004-01-02 | CRK | 0.159% | 45.9% | 69 |
| EXTR@2004-01-02 | EXTR | -0.147% | -42.3% | 326 |
| AXK@2004-01-02 | AXDX | 0.132% | 38.1% | 407 |
| LPI@2011-12-15 | LPI | 0.127% | 36.5% | 81 |
| BGC@2004-01-02 | BGC | 0.123% | 35.2% | 416 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-09 | SM@2004-01-02 | SM | -0.01834 | -61.3% | 1.1234% | 32.4% |  |
| 2014-12-17 | CRK@2004-01-02 | CRK | 0.04547 | 23.6% | 1.0753% | 31.0% |  |
| 2014-12-19 | CRK@2004-01-02 | CRK | 0.04000 | 22.5% | 0.9017% | 26.0% |  |
| 2020-03-09 | MRC@2012-04-12 | MRC | 0.01615 | -51.4% | -0.8300% | -23.9% |  |
| 2013-03-26 | LOGM@2009-07-01 | LOGM | 0.03708 | 19.6% | 0.7258% | 20.9% |  |
| 2014-12-17 | TTI@2004-01-02 | TTI | 0.04528 | 14.9% | 0.6743% | 19.4% |  |
| 2019-11-13 | PRTY@2015-04-16 | PRTY | 0.03030 | -22.2% | -0.6734% | -19.4% |  |
| 2018-12-26 | LE@2014-04-07 | LE | 0.04793 | 13.7% | 0.6569% | 18.9% |  |
| 2014-12-18 | CRK@2004-01-02 | CRK | 0.04534 | -13.9% | -0.6288% | -18.1% |  |
| 2021-12-13 | TRHC@2016-09-29 | TRHC | 0.03565 | 17.5% | 0.6256% | 18.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.60 | 0.16 | -3.84 |

## Trials

Trials in this window, every evaluation counted: **41,092**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
