# r2_an34_pt_against_price__mkt_h21

As mkt, DECAY over 21 sessions.

Family AN, catalogue idea AN34; neutralisation: market+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.45** |
| Sharpe, gross, unsmoothed | 0.34 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.37 / 0.26 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.45 / 0.37 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -1% / 33% / 31% |
| rank IC (1 session ahead), mean | 0.0012 |
| IC information ratio, annualised | 0.76 |
| IC t-stat (Newey-West, 10 lags) | 1.69 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0069 / 1.37 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.12 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.45 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.28 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.28 |
| Sharpe, net, traded one session later | 0.28 |
| Sharpe, net of the cost model ($100M) | -0.33 |
| annual return, net of 5 bps | 1.49% |
| daily turnover | 6.0% |
| cost-model cost a year | 4.04% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.26% / 1.09% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 42% |

## Two neutralisations

Headline: **market+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: market. Correlation of their daily gross P&L: 0.88.

| metric | **market+style** (headline) | market |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.45 | 0.29 |
| best-gross half-life | 5 | 0 |
| Sharpe, gross, unsmoothed | 0.34 | 0.29 |
| residual Sharpe after momentum and reversal | 0.37 | 0.21 |
| Sharpe, gross, returns clipped at ±30% | 0.45 | 0.32 |
| rank IC x 100 | 0.12 | 0.18 |
| IC t-stat | 1.69 | 2.34 |
| P&L t-stat, gross, unsmoothed | 1.12 | 1.02 |
| Sharpe, gross, best-net half-life | 0.45 | 0.29 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.28 | 0.15 |
| best-net half-life | 5 | 5 |
| style R² | 0.04 | 0.04 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (market+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.45 | **0.37** | 0.11 | 0.04 | 0.02 |
| unsmoothed (h0) | 0.34 | 0.26 | 0.11 | 0.07 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | -0.04 | 0.12 | -0.07 | 0.03 | 0.04 | 0.11 | -0.05 | 0.04 | -0.03 | -0.07 | -0.08 | -0.06 | -0.08 | 0.09 | 0.04 | 0.21 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.08 | 0.34 | 0.49% | 1.52% | 12.1% |
| 2 | 0.20 | 0.39 | 1.16% | 0.99% | 7.8% |
| 5 | 0.28 | 0.45 | 1.49% | 0.75% | 6.0% |
| 10 | 0.25 | 0.39 | 1.17% | 0.58% | 4.6% |
| 20 | 0.01 | 0.14 | 0.04% | 0.45% | 3.5% |
| 40 | -0.34 | -0.21 | -1.37% | 0.37% | 2.9% |
| 60 | -0.29 | -0.16 | -1.11% | 0.33% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.12 | 0.13 | 0.13 | 0.16 | 0.19 | 0.17 | 0.14 | 0.13 | 0.09 | 0.12 | 0.10 | 0.10 | 0.11 | 0.07 | 0.07 | 0.13 | 0.18 | 0.21 | 0.21 | 0.17 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.45 | -0.02 | -0.17 | -0.26 | -0.50 | -0.02 | -0.17 |
| 2013 | 0.09 | 0.62 | 0.34 | 1.08 | 0.56 | 0.62 | 0.34 |
| 2014 | 0.34 | 1.25 | 1.08 | 0.35 | 0.07 | 1.25 | 1.08 |
| 2015 | -0.48 | -1.28 | -1.40 | -1.49 | -1.66 | -1.28 | -1.40 |
| 2016 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2017 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2018 | -0.07 | -0.24 | -0.35 | -1.30 | -1.57 | -0.24 | -0.35 |
| 2019 | 0.03 | -0.19 | -0.35 | -0.01 | -0.32 | -0.19 | -0.35 |
| 2020 | 0.30 | 1.32 | 1.07 | 1.79 | 1.41 | 1.32 | 1.07 |
| 2021 | 0.13 | 0.99 | 0.77 | 0.17 | -0.13 | 0.99 | 0.77 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.45

- Top 1% of name-days: -1% of the gross P&L (33% of the absolute contributions); top 10 names: 31%.
- Returns clipped at ±30%: gross Sharpe 0.45 (return a year 2.25% against 2.36%).
- Against the market: long side 1.26% a year (Sharpe 0.28), short side 1.09% (Sharpe 0.30; positive = its names lagged the market); long share 54%. Raw: long 7.26%, short -4.89%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 16% | 0.38% | 0.16 | 0.07 |
| mid | 103% | 2.42% | 0.70 | 0.14 |
| high | -19% | -0.45% | -0.12 | 0.26 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| WAGE@2012-05-10 | WAGE | 0.453% | 19.2% | 78 |
| CLR@2007-05-15 | CLR | 0.322% | 13.6% | 538 |
| EXPE@2005-08-09 | EXPE | -0.308% | -13.0% | 474 |
| HAQ.U@2005-07-29 | ALT | -0.292% | -12.3% | 138 |
| DLTH@2015-11-20 | DLTH | 0.284% | 12.0% | 78 |
| FANG@2012-10-12 | FANG | 0.254% | 10.7% | 658 |
| SNTA@2007-02-06 | MDGL | 0.230% | 9.7% | 344 |
| NFLX@2004-01-02 | NFLX | -0.217% | -9.2% | 728 |
| ALLK@2018-07-19 | ALLK | -0.214% | -9.0% | 13 |
| IRTC@2016-10-20 | IRTC | 0.209% | 8.8% | 592 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-03-14 | WAGE@2012-05-10 | WAGE | 0.11387 | 30.5% | 3.4768% | 14.7% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | 0.03049 | -89.9% | -2.7404% | -11.6% | yes |
| 2019-04-05 | DLTH@2015-11-20 | DLTH | -0.10627 | -25.2% | 2.6817% | 11.4% |  |
| 2021-01-26 | VIR@2019-10-11 | VIR | 0.03427 | 74.3% | 2.5471% | 10.8% |  |
| 2021-06-30 | HAQ.U@2005-07-29 | ALT | 0.05798 | -38.1% | -2.2063% | -9.4% |  |
| 2013-04-19 | VRTX@2004-01-02 | VRTX | 0.03419 | 61.9% | 2.1164% | 9.0% |  |
| 2019-08-07 | WTW@2004-01-02 | WW | 0.04620 | 42.6% | 1.9702% | 8.4% |  |
| 2013-06-03 | SNTA@2007-02-06 | SNTA | -0.04654 | -34.0% | 1.5829% | 6.7% |  |
| 2019-04-11 | ICPT@2012-10-11 | ICPT | 0.11299 | -13.2% | -1.4915% | -6.3% |  |
| 2012-01-05 | ACOM@2009-11-05 | ACOM | 0.07263 | 20.1% | 1.4608% | 6.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.34

- Top 1% of name-days: 20% of the gross P&L (12% of the absolute contributions); top 10 names: -49%.
- Returns clipped at ±30%: gross Sharpe 0.37 (return a year 2.17% against 2.11%).
- Against the market: long side 0.32% a year (Sharpe 0.06), short side 1.78% (Sharpe 0.43; positive = its names lagged the market); long share 15%. Raw: long 5.42%, short -3.30%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -37% | -0.79% | -0.31 | 0.06 |
| mid | 125% | 2.65% | 0.62 | 0.13 |
| high | 12% | 0.25% | 0.06 | 0.23 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| VIR@2019-10-11 | VIR | 0.408% | 19.3% | 84 |
| WAGE@2012-05-10 | WAGE | 0.335% | 15.8% | 12 |
| ARCT@2017-11-16 | ARCT | -0.313% | -14.8% | 20 |
| HAQ.U@2005-07-29 | ALT | -0.301% | -14.3% | 31 |
| AVII@2004-01-02 | SRPT | -0.300% | -14.2% | 123 |
| EXPE@2005-08-09 | EXPE | -0.291% | -13.8% | 63 |
| ALLK@2018-07-19 | ALLK | -0.286% | -13.6% | 13 |
| NFLX@2004-01-02 | NFLX | -0.279% | -13.2% | 245 |
| RLGY@2012-10-11 | RLGY | -0.255% | -12.1% | 16 |
| IPOA@2017-09-29 | SPCE | 0.253% | 12.0% | 21 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-26 | VIR@2019-10-11 | VIR | 0.07976 | 74.3% | 5.9273% | 28.1% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | 0.04380 | -89.9% | -3.9366% | -18.6% | yes |
| 2019-03-14 | WAGE@2012-05-10 | WAGE | 0.11848 | 30.5% | 3.6175% | 17.1% |  |
| 2021-06-30 | HAQ.U@2005-07-29 | ALT | 0.07522 | -38.1% | -2.8621% | -13.6% |  |
| 2021-01-07 | ARCT@2017-11-16 | ARCT | -0.07193 | 35.6% | -2.5641% | -12.1% |  |
| 2021-04-07 | FGEN@2014-11-14 | FGEN | 0.05231 | -43.0% | -2.2501% | -10.7% |  |
| 2021-01-11 | AVII@2004-01-02 | SRPT | -0.19478 | 9.1% | -1.7681% | -8.4% |  |
| 2021-01-28 | VIR@2019-10-11 | VIR | 0.05384 | -29.3% | -1.5776% | -7.5% |  |
| 2012-02-21 | DALw@2007-04-26 | DAL | -0.21681 | -7.2% | 1.5615% | 7.4% |  |
| 2019-08-07 | WTW@2004-01-02 | WW | 0.03378 | 42.6% | 1.4408% | 6.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.01 | 0.22 | 0.07 |

## Trials

Trials in this window, every evaluation counted: **92,227**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
