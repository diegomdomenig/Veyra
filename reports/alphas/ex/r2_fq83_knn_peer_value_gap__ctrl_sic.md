# r2_fq83_knn_peer_value_gap__ctrl_sic

Control (doubt test): median ln(EV / gross profit) of the 2-digit SIC industry (at least 8 names, else the 1-digit group) less the firm's own.

Family FU-Q, catalogue idea FQ83; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.16** |
| Sharpe, gross, unsmoothed | 0.16 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.52 / 0.52 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.15 / 0.15 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 156% / 12% / -125% |
| rank IC (1 session ahead), mean | -0.0041 |
| IC information ratio, annualised | -0.73 |
| IC t-stat (Newey-West, 10 lags) | -2.08 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 1% |
| event IC (scored names only), mean / t-stat | -0.0041 / -2.07 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.46 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.16 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.04 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.04 |
| Sharpe, net, traded one session later | -0.08 |
| Sharpe, net of the cost model ($100M) | -0.29 |
| annual return, net of 5 bps | -0.17% |
| daily turnover | 4.0% |
| cost-model cost a year | 1.43% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.51% / -0.92% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 51% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.16 | 0.21 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.16 | 0.21 |
| residual Sharpe after momentum and reversal | 0.52 | 0.34 |
| Sharpe, gross, returns clipped at ±30% | 0.15 | 0.20 |
| rank IC x 100 | -0.41 | -0.55 |
| IC t-stat | -2.08 | -2.31 |
| P&L t-stat, gross, unsmoothed | 0.46 | 0.67 |
| Sharpe, gross, best-net half-life | 0.16 | 0.21 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.04 | 0.06 |
| best-net half-life | 0 | 0 |
| style R² | 0.73 | 0.78 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.16 | **0.52** | -0.57 | 0.05 | 0.48 |
| unsmoothed (h0) | 0.16 | 0.52 | -0.57 | 0.05 | 0.48 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.05 | 0.07 | -0.38 | -0.07 | 0.10 | -0.08 | -0.67 | -0.03 | -0.51 | -0.01 | 0.42 | 0.42 | 0.50 | 0.41 | -0.38 | 0.73 | -0.17 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.04 | 0.16 | -0.17% | 0.50% | 4.0% |
| 2 | -0.08 | 0.08 | -0.29% | 0.34% | 2.7% |
| 5 | -0.12 | 0.03 | -0.45% | 0.31% | 2.5% |
| 10 | -0.14 | 0.00 | -0.54% | 0.30% | 2.4% |
| 20 | -0.17 | -0.02 | -0.61% | 0.29% | 2.3% |
| 40 | -0.19 | -0.04 | -0.68% | 0.28% | 2.3% |
| 60 | -0.20 | -0.05 | -0.70% | 0.28% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.41 | -0.43 | -0.44 | -0.46 | -0.46 | -0.46 | -0.47 | -0.48 | -0.49 | -0.49 | -0.49 | -0.49 | -0.51 | -0.51 | -0.51 | -0.51 | -0.52 | -0.52 | -0.52 | -0.53 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.03 | 0.90 | 0.56 | 0.90 | 0.56 | 0.90 | 0.56 |
| 2013 | 0.39 | 0.91 | 0.55 | 0.91 | 0.55 | 0.91 | 0.55 |
| 2014 | 0.49 | 1.20 | 0.87 | 1.20 | 0.87 | 1.20 | 0.87 |
| 2015 | -0.89 | -0.24 | -0.49 | -0.24 | -0.49 | -0.24 | -0.49 |
| 2016 | 0.74 | 2.32 | 2.05 | 2.32 | 2.05 | 2.32 | 2.05 |
| 2017 | -0.94 | -1.19 | -1.45 | -1.19 | -1.45 | -1.19 | -1.45 |
| 2018 | -1.16 | -1.09 | -1.31 | -1.09 | -1.31 | -1.09 | -1.31 |
| 2019 | -1.12 | 0.06 | -0.12 | 0.06 | -0.12 | 0.06 | -0.12 |
| 2020 | -1.90 | -1.24 | -1.37 | -1.24 | -1.37 | -1.24 | -1.37 |
| 2021 | 0.29 | 1.56 | 1.43 | 1.56 | 1.43 | 1.56 | 1.43 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.16

- Top 1% of name-days: 156% of the gross P&L (12% of the absolute contributions); top 10 names: -125%.
- Returns clipped at ±30%: gross Sharpe 0.15 (return a year 0.56% against 0.58%).
- Against the market: long side 1.51% a year (Sharpe 0.86), short side -0.92% (Sharpe -0.32; positive = its names lagged the market); long share 257%. Raw: long 9.40%, short -8.81%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 222% | 1.30% | 1.07 | 0.33 |
| mid | -25% | -0.15% | -0.08 | 0.34 |
| high | -97% | -0.57% | -0.32 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STRP@2013-08-01 |  | -0.114% | -19.5% | 565 |
| DXCM@2005-04-14 | DXCM | -0.076% | -13.0% | 2479 |
| ENPH@2012-03-30 | ENPH | -0.076% | -12.9% | 989 |
| EXAS@2004-01-02 | EXAS | -0.075% | -12.9% | 1882 |
| UBNT@2011-10-14 | UI | -0.068% | -11.6% | 2307 |
| IMMU@2004-01-02 | IMMU | -0.067% | -11.5% | 662 |
| MPWR@2004-11-19 | MPWR | -0.067% | -11.4% | 2468 |
| DPZ@2004-07-13 | DPZ | -0.064% | -10.9% | 2477 |
| AAON@2004-01-02 | AAON | -0.063% | -10.7% | 2466 |
| ZGNX@2010-11-23 | ZGNX | -0.061% | -10.4% | 287 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00260 | 172.2% | -0.4479% | -7.7% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00265 | 151.2% | -0.4006% | -6.9% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00150 | 170.8% | -0.2567% | -4.4% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.00233 | 99.8% | -0.2321% | -4.0% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00234 | 97.6% | -0.2288% | -3.9% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00156 | 114.4% | -0.1782% | -3.1% |  |
| 2021-07-20 | ARDX@2014-06-19 | ARDX | -0.00237 | -73.9% | 0.1749% | 3.0% |  |
| 2020-09-03 | AKBA@2014-03-20 | AKBA | -0.00223 | -73.5% | 0.1642% | 2.8% |  |
| 2012-02-03 | ZOLT@2004-01-02 | ZOLT | -0.00412 | 38.4% | -0.1585% | -2.7% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | 0.00165 | 92.5% | 0.1530% | 2.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.06 | -0.48 | -0.80 |

## Trials

Trials in this window, every evaluation counted: **80,572**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
