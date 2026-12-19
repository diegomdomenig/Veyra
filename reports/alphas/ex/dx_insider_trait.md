# dx_insider_trait

Insider trades (P/S, no plan flag) signed and weighted by the trader's past pre-earnings skill (mean signed 2-session abnormal announcement return after their trades in the 21 sessions before announcements, trades of the last 966 sessions, shrunk by 3); summed over trades known in the last w sessions [w=21, rank].

Family D, catalogue idea IN5; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.13** |
| Sharpe, gross, unsmoothed | 0.13 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.12 / 0.12 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.21 / 0.21 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 256% / 34% / 164% |
| rank IC (1 session ahead), mean | -0.0034 |
| IC information ratio, annualised | -0.79 |
| IC t-stat (Newey-West, 10 lags) | -2.63 |
| years with positive IC | 10% |
| share of names scored exactly 0 (sparse above 50%) | 93% |
| event IC (scored names only), mean / t-stat | -0.0002 / -0.14 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.44 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | -0.01 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.39 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.84 |
| Sharpe, net, traded one session later | -0.37 |
| Sharpe, net of the cost model ($100M) | -0.76 |
| annual return, net of 5 bps | -0.71% |
| daily turnover | 3.5% |
| cost-model cost a year | 1.12% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.52% / -0.54% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.13 | **0.12** | 0.05 | -0.02 | 0.01 |
| unsmoothed (h0) | 0.13 | 0.12 | 0.05 | -0.02 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.08 | 0.02 | 0.09 | -0.02 | 0.01 | 0.16 | 0.03 | 0.17 | 0.01 | -0.15 | -0.15 | -0.12 | -0.12 | 0.16 | 0.08 | -0.47 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.84 | 0.13 | -1.82% | 1.86% | 14.7% |
| 2 | -0.70 | 0.02 | -1.49% | 1.30% | 10.3% |
| 5 | -0.66 | -0.04 | -1.36% | 1.03% | 8.2% |
| 10 | -0.58 | -0.05 | -1.14% | 0.80% | 6.3% |
| 20 | -0.47 | -0.03 | -0.89% | 0.58% | 4.6% |
| 40 | -0.39 | -0.01 | -0.71% | 0.43% | 3.5% |
| 60 | -0.40 | -0.05 | -0.72% | 0.38% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.34 | -0.39 | -0.38 | -0.31 | -0.32 | -0.27 | -0.28 | -0.26 | -0.26 | -0.26 | -0.15 | -0.16 | -0.15 | -0.13 | -0.17 | -0.14 | -0.08 | -0.08 | -0.07 | 0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.23 | 1.14 | -0.11 | 1.14 | -0.11 | -0.31 | -0.72 |
| 2013 | -0.23 | -0.31 | -2.02 | -0.31 | -2.02 | -0.64 | -1.21 |
| 2014 | -0.53 | -1.93 | -3.03 | -1.93 | -3.03 | 0.10 | -0.24 |
| 2015 | 0.49 | 1.56 | 0.47 | 1.56 | 0.47 | 1.56 | 1.12 |
| 2016 | -0.21 | -0.30 | -1.34 | -0.30 | -1.34 | -1.44 | -1.92 |
| 2017 | -0.65 | 0.68 | -0.64 | 0.68 | -0.64 | 1.43 | 0.95 |
| 2018 | -0.40 | -0.22 | -1.08 | -0.22 | -1.08 | -0.34 | -0.70 |
| 2019 | -1.07 | -0.63 | -1.48 | -0.63 | -1.48 | -0.93 | -1.27 |
| 2020 | -0.29 | 0.44 | -0.24 | 0.44 | -0.24 | 0.02 | -0.26 |
| 2021 | -0.28 | 0.88 | 0.06 | 0.88 | 0.06 | 0.50 | 0.16 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.13

- Top 1% of name-days: 256% of the gross P&L (34% of the absolute contributions); top 10 names: 164%.
- Returns clipped at ±30%: gross Sharpe 0.21 (return a year 0.44% against 0.28%).
- Against the market: long side 0.05% a year (Sharpe 0.03), short side 0.23% (Sharpe 0.12; positive = its names lagged the market); long share 19%. Raw: long 7.94%, short -7.66%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -61% | -0.17% | -0.13 | 0.30 |
| mid | 58% | 0.16% | 0.10 | 0.33 |
| high | 103% | 0.29% | 0.22 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CDLX@2018-02-09 | CDLX | 0.171% | 60.6% | 588 |
| ICPT@2012-10-11 | ICPT | -0.155% | -55.1% | 2013 |
| NTRA@2015-07-02 | NTRA | 0.144% | 51.1% | 838 |
| MPWR@2004-11-19 | MPWR | 0.137% | 48.5% | 2517 |
| CLVS@2011-11-16 | CLVS | -0.117% | -41.6% | 1913 |
| PETD@2004-01-02 | PDCE | -0.104% | -36.9% | 2517 |
| SNAP@2017-03-02 | SNAP | 0.103% | 36.5% | 967 |
| ZS@2018-03-16 | ZS | 0.098% | 34.9% | 716 |
| GILD@2004-01-02 | GILD | 0.098% | 34.8% | 2517 |
| UMBF@2004-01-02 | UMBF | 0.087% | 30.7% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00428 | 281.1% | -1.2040% | -42.8% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00377 | 199.7% | -0.7521% | -26.7% |  |
| 2016-02-08 | BCRX@2004-01-02 | BCRX | -0.00819 | -71.0% | 0.5819% | 20.7% |  |
| 2021-04-29 | AAVL@2014-07-31 | ADVM | -0.00839 | -62.3% | 0.5225% | 18.6% |  |
| 2020-11-05 | UPWK@2018-10-03 | UPWK | -0.01041 | 43.6% | -0.4535% | -16.1% |  |
| 2018-11-07 | TWLO@2016-06-23 | TWLO | 0.01076 | 35.4% | 0.3814% | 13.5% |  |
| 2015-04-24 | AERI@2013-10-25 | AERI | -0.00594 | -63.6% | 0.3780% | 13.4% |  |
| 2018-10-26 | FLEX@2004-01-02 | FLEX | -0.01074 | -35.0% | 0.3759% | 13.3% |  |
| 2020-02-05 | PBYI@2012-10-19 | PBYI | 0.00949 | 37.7% | 0.3575% | 12.7% |  |
| 2019-11-13 | CDLX@2018-02-09 | CDLX | 0.00818 | 42.9% | 0.3509% | 12.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.35 | -0.20 | -0.31 |

## Trials

Trials in this window, every evaluation counted: **88,034**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
