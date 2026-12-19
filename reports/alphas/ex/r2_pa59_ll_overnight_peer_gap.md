# r2_pa59_ll_overnight_peer_gap

Overnight peer gap (ON-t): (b x the P_10 peers' overnight market residual into t - the stock's own) / sd of its overnight residual; b = 252-session slope of own on peers' overnight residual, clipped to [0, 2].

Family PX-A, catalogue idea PA59; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.67** |
| Sharpe, gross, unsmoothed | 0.67 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.65 / 0.65 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.72 / 0.72 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -41% / 12% / 5% |
| rank IC (1 session ahead), mean | 0.0040 |
| IC information ratio, annualised | 1.60 |
| IC t-stat (Newey-West, 10 lags) | 4.81 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0040 / 4.81 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.98 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.23 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.11 |
| Sharpe, net of 5 bps/side, best-gross half-life | -9.96 |
| Sharpe, net, traded one session later | -1.26 |
| Sharpe, net of the cost model ($100M) | -2.53 |
| annual return, net of 5 bps | -2.40% |
| daily turnover | 13.1% |
| cost-model cost a year | 4.74% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.46% / -0.03% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 95% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.67 | 0.44 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.67 | 0.44 |
| residual Sharpe after momentum and reversal | 0.65 | 0.47 |
| Sharpe, gross, returns clipped at ±30% | 0.72 | 0.49 |
| rank IC x 100 | 0.40 | 0.41 |
| IC t-stat | 4.81 | 4.12 |
| P&L t-stat, gross, unsmoothed | 1.98 | 1.44 |
| Sharpe, gross, best-net half-life | -0.23 | -0.14 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.11 | -0.77 |
| best-net half-life | 60 | 60 |
| style R² | 0.52 | 0.62 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.67 | **0.65** | -0.01 | 0.02 | 0.00 |
| unsmoothed (h0) | 0.67 | 0.65 | -0.01 | 0.02 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.06 | 0.10 | -0.20 | -0.02 | 0.04 | -0.10 | -0.64 | -0.09 | -0.35 | -0.16 | 0.29 | 0.32 | 0.27 | 0.31 | -0.28 | 0.52 | -1.37 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -9.96 | 0.67 | -15.76% | 16.57% | 131.5% |
| 2 | -5.60 | 0.20 | -9.35% | 9.44% | 74.9% |
| 5 | -3.88 | -0.11 | -6.58% | 6.14% | 48.7% |
| 10 | -2.78 | -0.19 | -4.85% | 4.27% | 33.9% |
| 20 | -1.91 | -0.22 | -3.59% | 2.92% | 23.2% |
| 40 | -1.35 | -0.25 | -2.78% | 2.01% | 16.0% |
| 60 | -1.11 | -0.23 | -2.40% | 1.65% | 13.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.40 | 0.04 | -0.02 | 0.04 | -0.12 | -0.09 | -0.16 | -0.12 | -0.06 | -0.01 | -0.08 | -0.02 | 0.05 | 0.04 | -0.23 | -0.10 | -0.11 | 0.03 | -0.06 | 0.12 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.07 | -1.10 | -16.87 | -1.10 | -16.87 | 0.79 | -0.58 |
| 2013 | 0.28 | -0.49 | -17.58 | -0.49 | -17.58 | -0.54 | -1.93 |
| 2014 | 0.68 | 0.74 | -12.90 | 0.74 | -12.90 | 0.16 | -1.05 |
| 2015 | 0.74 | 0.76 | -11.24 | 0.76 | -11.24 | -0.84 | -1.58 |
| 2016 | 0.64 | 2.06 | -9.55 | 2.06 | -9.55 | 1.80 | 0.79 |
| 2017 | 0.73 | 2.70 | -11.60 | 2.70 | -11.60 | -0.13 | -1.31 |
| 2018 | 0.14 | 0.45 | -13.17 | 0.45 | -13.17 | 1.82 | 0.58 |
| 2019 | 0.28 | 1.02 | -11.86 | 1.02 | -11.86 | 0.42 | -0.70 |
| 2020 | 0.73 | 0.85 | -4.64 | 0.85 | -4.64 | -1.68 | -2.21 |
| 2021 | -0.11 | -0.24 | -9.79 | -0.24 | -9.79 | -1.51 | -2.32 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.67

- Top 1% of name-days: -41% of the gross P&L (12% of the absolute contributions); top 10 names: 5%.
- Returns clipped at ±30%: gross Sharpe 0.72 (return a year 1.12% against 1.06%).
- Against the market: long side 0.48% a year (Sharpe 0.55), short side 0.58% (Sharpe 0.64; positive = its names lagged the market); long share 45%. Raw: long 8.36%, short -7.30%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 27% | 0.29% | 0.30 | 0.34 |
| mid | 38% | 0.40% | 0.42 | 0.33 |
| high | 34% | 0.36% | 0.48 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ZGNX@2010-11-23 | ZGNX | 0.032% | 3.0% | 1446 |
| BLUE@2013-06-19 | BLUE | 0.031% | 2.9% | 1740 |
| ACAD@2004-05-27 | ACAD | -0.031% | -2.9% | 2112 |
| OMER@2009-10-08 | OMER | -0.030% | -2.8% | 1614 |
| PCG@2004-01-02 | PCG | -0.030% | -2.8% | 2517 |
| SSYS@2004-01-02 | SSYS | 0.028% | 2.6% | 2517 |
| WATT@2014-03-28 | WATT | 0.027% | 2.6% | 542 |
| IMMU@2004-01-02 | IMMU | 0.026% | 2.5% | 774 |
| GIII@2004-01-02 | GIII | 0.026% | 2.5% | 2517 |
| SKX@2004-01-02 | SKX | -0.025% | -2.4% | 2514 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00148 | 172.2% | 0.2543% | 2.4% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00105 | 193.5% | -0.2036% | -1.9% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00141 | 124.5% | 0.1757% | 1.7% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00103 | 170.8% | -0.1754% | -1.7% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00130 | 99.8% | 0.1301% | 1.2% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00120 | 108.0% | 0.1292% | 1.2% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00043 | 295.4% | -0.1268% | -1.2% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00065 | 168.1% | 0.1088% | 1.0% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | -0.00101 | 106.0% | -0.1070% | -1.0% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00087 | 120.1% | 0.1046% | 1.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.33 | 0.33 | 0.51 |

## Trials

Trials in this window, every evaluation counted: **87,257**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
