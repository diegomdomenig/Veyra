# r2_lc59_own_rev_ctrl__w3

Control: minus own 3-session standardised residual move (no peers), same timing.

Family LC, catalogue idea LC59; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.99** |
| Sharpe, gross, unsmoothed | 0.99 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.70 / 0.70 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.01 / 1.01 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 50% / 12% / 2% |
| rank IC (1 session ahead), mean | 0.0016 |
| IC information ratio, annualised | 0.35 |
| IC t-stat (Newey-West, 10 lags) | 0.98 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0016 / 0.98 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.47 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.56 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.03 |
| Sharpe, net of 5 bps/side, best-gross half-life | -2.00 |
| Sharpe, net, traded one session later | -0.18 |
| Sharpe, net of the cost model ($100M) | -0.85 |
| annual return, net of 5 bps | -0.14% |
| daily turnover | 17.0% |
| cost-model cost a year | 5.41% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.45% / 0.82% |
| beta to the equal-weighted market | 0.07 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.99 | 0.75 |
| best-gross half-life | 0 | 2 |
| Sharpe, gross, unsmoothed | 0.99 | 0.71 |
| residual Sharpe after momentum and reversal | 0.70 | 0.44 |
| Sharpe, gross, returns clipped at ±30% | 1.01 | 0.77 |
| rank IC x 100 | 0.16 | 0.16 |
| IC t-stat | 0.98 | 0.83 |
| P&L t-stat, gross, unsmoothed | 2.47 | 2.02 |
| Sharpe, gross, best-net half-life | 0.56 | 0.43 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.03 | 0.01 |
| best-net half-life | 20 | 20 |
| style R² | 0.63 | 0.68 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.99 | **0.70** | -0.01 | 0.78 | 0.76 |
| unsmoothed (h0) | 0.99 | 0.70 | -0.01 | 0.78 | 0.76 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.34 | 0.36 | -0.00 | -0.11 | 0.06 | 0.20 | -0.47 | -0.53 | -0.16 | -0.30 | 0.20 | 0.32 | 0.23 | 0.10 | -0.11 | 0.63 | -0.93 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.00 | 0.99 | -6.74% | 9.83% | 78.0% |
| 2 | -0.70 | 0.93 | -2.56% | 5.69% | 45.1% |
| 5 | -0.26 | 0.86 | -0.98% | 3.96% | 31.4% |
| 10 | -0.04 | 0.78 | -0.17% | 2.92% | 23.2% |
| 20 | -0.03 | 0.56 | -0.14% | 2.14% | 17.0% |
| 40 | -0.16 | 0.26 | -0.69% | 1.59% | 12.6% |
| 60 | -0.24 | 0.11 | -1.09% | 1.36% | 10.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.16 | 0.06 | -0.07 | -0.14 | -0.03 | 0.04 | -0.14 | -0.17 | -0.13 | 0.04 | 0.20 | 0.05 | -0.09 | -0.11 | -0.05 | 0.05 | 0.02 | 0.07 | -0.13 | -0.16 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.79 | 4.02 | -2.29 | 4.02 | -2.29 | 2.05 | 1.12 |
| 2013 | 0.36 | 2.22 | -5.60 | 2.22 | -5.60 | 0.28 | -0.87 |
| 2014 | -0.09 | 0.10 | -4.75 | 0.10 | -4.75 | -0.63 | -1.41 |
| 2015 | 0.38 | 1.22 | -3.26 | 1.22 | -3.26 | -0.81 | -1.46 |
| 2016 | -0.37 | 0.09 | -4.43 | 0.09 | -4.43 | 1.21 | 0.34 |
| 2017 | 0.16 | 0.73 | -5.02 | 0.73 | -5.02 | 0.60 | -0.33 |
| 2018 | 0.26 | 1.64 | -3.36 | 1.64 | -3.36 | -0.37 | -1.20 |
| 2019 | -0.53 | -0.92 | -5.57 | -0.92 | -5.57 | 1.62 | 0.80 |
| 2020 | 0.92 | 2.17 | 0.88 | 2.17 | 0.88 | 0.83 | 0.55 |
| 2021 | -0.31 | 0.25 | -2.15 | 0.25 | -2.15 | 1.24 | 0.68 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.99

- Top 1% of name-days: 50% of the gross P&L (12% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe 1.01 (return a year 3.29% against 3.34%).
- Against the market: long side 1.68% a year (Sharpe 0.97), short side 1.66% (Sharpe 0.96; positive = its names lagged the market); long share 50%. Raw: long 9.53%, short -6.19%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 34% | 1.12% | 0.87 | 0.34 |
| mid | 36% | 1.21% | 0.89 | 0.34 |
| high | 30% | 1.01% | 0.72 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SLCA@2012-02-01 | SLCA | 0.035% | 1.1% | 1740 |
| PBYI@2012-10-19 | PBYI | 0.033% | 1.0% | 1972 |
| GME@2004-01-02 | GME | -0.031% | -0.9% | 2285 |
| VRX@2004-01-02 | BHC | 0.028% | 0.8% | 2517 |
| CENX@2004-01-02 | CENX | 0.028% | 0.8% | 2078 |
| CSTM@2013-05-23 | CSTM | 0.026% | 0.8% | 1702 |
| BAS@2005-12-09 | BAS | 0.026% | 0.8% | 1383 |
| SGMS@2004-01-02 | SGMS | -0.026% | -0.8% | 2517 |
| XONE@2013-02-07 |  | -0.025% | -0.8% | 1126 |
| AVII@2004-01-02 | SRPT | -0.025% | -0.7% | 2328 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00097 | 295.4% | 0.2877% | 0.9% |  |
| 2014-01-09 | ICPT@2004-01-02 | ICPT | -0.00068 | 281.1% | -0.1907% | -0.6% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00094 | 193.5% | 0.1821% | 0.5% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00075 | 230.9% | -0.1722% | -0.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00105 | 145.0% | 0.1525% | 0.5% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00099 | 140.1% | 0.1389% | 0.4% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00072 | 171.6% | 0.1241% | 0.4% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00100 | 121.7% | 0.1216% | 0.4% |  |
| 2021-08-23 | TRIL@2014-12-19 | TRIL | 0.00064 | 188.8% | 0.1214% | 0.4% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00116 | 99.8% | 0.1160% | 0.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.05 | 0.15 | 0.21 |

## Trials

Trials in this window, every evaluation counted: **562**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
