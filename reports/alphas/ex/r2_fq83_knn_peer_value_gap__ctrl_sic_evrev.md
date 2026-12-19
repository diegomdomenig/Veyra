# r2_fq83_knn_peer_value_gap__ctrl_sic_evrev

Control (doubt test of __evrev): median ln(EV / revenue) of the 2-digit SIC industry less the firm's own.

Family FU-Q, catalogue idea FQ83; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.04** |
| Sharpe, gross, unsmoothed | 0.04 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.35 / 0.35 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.03 / 0.03 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 12% / 12% / -188% |
| rank IC (1 session ahead), mean | -0.0029 |
| IC information ratio, annualised | -0.46 |
| IC t-stat (Newey-West, 10 lags) | -1.36 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 1% |
| event IC (scored names only), mean / t-stat | -0.0028 / -1.34 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.12 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.04 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.12 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.12 |
| Sharpe, net, traded one session later | -0.14 |
| Sharpe, net of the cost model ($100M) | -0.30 |
| annual return, net of 5 bps | -0.51% |
| daily turnover | 3.4% |
| cost-model cost a year | 1.21% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.73% / -0.56% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 72% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.04 | 0.16 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.04 | 0.16 |
| residual Sharpe after momentum and reversal | 0.35 | 0.27 |
| Sharpe, gross, returns clipped at ±30% | 0.03 | 0.15 |
| rank IC x 100 | -0.29 | -0.35 |
| IC t-stat | -1.36 | -1.41 |
| P&L t-stat, gross, unsmoothed | 0.12 | 0.49 |
| Sharpe, gross, best-net half-life | 0.04 | 0.16 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.12 | 0.04 |
| best-net half-life | 0 | 0 |
| style R² | 0.81 | 0.80 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.04 | **0.35** | -0.62 | 0.04 | 0.44 |
| unsmoothed (h0) | 0.04 | 0.35 | -0.62 | 0.04 | 0.44 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.09 | 0.09 | -0.42 | -0.03 | 0.06 | -0.14 | -0.63 | -0.03 | -0.53 | 0.05 | 0.43 | 0.51 | 0.56 | 0.52 | -0.41 | 0.81 | -0.54 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.12 | 0.04 | -0.51% | 0.43% | 3.4% |
| 2 | -0.13 | 0.00 | -0.56% | 0.31% | 2.5% |
| 5 | -0.15 | -0.03 | -0.65% | 0.29% | 2.3% |
| 10 | -0.17 | -0.05 | -0.74% | 0.28% | 2.2% |
| 20 | -0.20 | -0.08 | -0.85% | 0.27% | 2.2% |
| 40 | -0.23 | -0.11 | -0.96% | 0.27% | 2.2% |
| 60 | -0.25 | -0.12 | -1.02% | 0.27% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.29 | -0.30 | -0.31 | -0.32 | -0.32 | -0.33 | -0.33 | -0.34 | -0.34 | -0.34 | -0.34 | -0.34 | -0.36 | -0.36 | -0.36 | -0.37 | -0.38 | -0.38 | -0.38 | -0.39 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.09 | 0.97 | 0.67 | 0.97 | 0.67 | 0.97 | 0.67 |
| 2013 | 0.61 | 1.14 | 0.83 | 1.14 | 0.83 | 1.14 | 0.83 |
| 2014 | 0.24 | 0.45 | 0.20 | 0.45 | 0.20 | 0.45 | 0.20 |
| 2015 | -0.97 | -0.78 | -0.94 | -0.78 | -0.94 | -0.78 | -0.94 |
| 2016 | 0.99 | 2.20 | 2.03 | 2.20 | 2.03 | 2.20 | 2.03 |
| 2017 | -0.72 | -1.05 | -1.24 | -1.05 | -1.24 | -1.05 | -1.24 |
| 2018 | -1.13 | -1.41 | -1.59 | -1.41 | -1.59 | -1.41 | -1.59 |
| 2019 | -0.67 | 0.13 | -0.02 | 0.13 | -0.02 | 0.13 | -0.02 |
| 2020 | -1.73 | -1.21 | -1.32 | -1.21 | -1.32 | -1.21 | -1.32 |
| 2021 | 0.44 | 1.28 | 1.15 | 1.28 | 1.15 | 1.28 | 1.15 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.04

- Top 1% of name-days: 12% of the gross P&L (12% of the absolute contributions); top 10 names: -188%.
- Returns clipped at ±30%: gross Sharpe 0.03 (return a year 0.14% against 0.17%).
- Against the market: long side 0.73% a year (Sharpe 0.40), short side -0.56% (Sharpe -0.19; positive = its names lagged the market); long share 424%. Raw: long 8.61%, short -8.44%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 502% | 0.85% | 0.59 | 0.32 |
| mid | -242% | -0.41% | -0.21 | 0.34 |
| high | -160% | -0.27% | -0.16 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STRP@2013-08-01 |  | -0.069% | -40.9% | 565 |
| IMMU@2004-01-02 |  | -0.064% | -37.9% | 781 |
| GME@2004-01-02 | GME | 0.051% | 30.3% | 2262 |
| MPWR@2004-11-19 | MPWR | -0.050% | -29.3% | 2468 |
| DXCM@2005-04-14 | DXCM | -0.049% | -28.7% | 2479 |
| EXAS@2004-01-02 | EXAS | -0.048% | -28.1% | 2468 |
| SPWRA@2008-09-30 | SPWR | 0.047% | 27.7% | 2331 |
| DPZ@2004-07-13 | DPZ | -0.046% | -27.0% | 2477 |
| ENPH@2012-03-30 | ENPH | -0.046% | -26.9% | 989 |
| NBIX@2004-01-02 | NBIX | -0.045% | -26.8% | 2338 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00174 | 168.1% | -0.2917% | -17.3% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00165 | 151.2% | -0.2492% | -14.7% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00115 | 172.2% | -0.1988% | -11.8% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00111 | 170.8% | -0.1900% | -11.2% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00120 | 146.0% | -0.1754% | -10.4% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | -0.00169 | 101.1% | -0.1712% | -10.1% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00145 | 114.4% | -0.1661% | -9.8% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.00168 | 98.0% | -0.1643% | -9.7% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.00164 | 99.8% | -0.1640% | -9.7% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00119 | 130.4% | 0.1550% | 9.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.18 | -0.35 | -0.64 |

## Trials

Trials in this window, every evaluation counted: **82,112**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
