# r2_fs78_opinc_reclass_shift__down_t50

Downward leg only, threshold 0.5% of revenue.

Family FU-S, catalogue idea FS78; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.14** |
| Sharpe, gross, unsmoothed | 0.00 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.10 / -0.04 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.14 / 0.00 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 838% / 48% / 269% |
| rank IC (1 session ahead), mean | 0.0007 |
| IC information ratio, annualised | 0.13 |
| IC t-stat (Newey-West, 10 lags) | 0.28 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | 0.0180 / 2.17 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.01 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.14 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.01 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.01 |
| Sharpe, net, traded one session later | -0.03 |
| Sharpe, net of the cost model ($100M) | -0.23 |
| annual return, net of 5 bps | 0.04% |
| daily turnover | 2.0% |
| cost-model cost a year | 1.07% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.30% / 0.13% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 36% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.14 | 0.20 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.00 | 0.04 |
| residual Sharpe after momentum and reversal | 0.10 | 0.13 |
| Sharpe, gross, returns clipped at ±30% | 0.14 | 0.21 |
| rank IC x 100 | 0.07 | 0.21 |
| IC t-stat | 0.28 | 0.77 |
| P&L t-stat, gross, unsmoothed | 0.01 | 0.12 |
| Sharpe, gross, best-net half-life | 0.14 | 0.20 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.01 | 0.12 |
| best-net half-life | 60 | 60 |
| style R² | 0.02 | 0.04 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.14 | **0.10** | -0.03 | 0.06 | 0.01 |
| unsmoothed (h0) | 0.00 | -0.04 | -0.01 | 0.05 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.05 | 0.06 | -0.02 | 0.00 | 0.01 | 0.05 | -0.02 | -0.06 | 0.00 | -0.02 | 0.02 | 0.04 | 0.06 | 0.06 | -0.06 | 0.02 | -0.12 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.14 | 0.00 | -0.39% | 0.28% | 2.2% |
| 2 | -0.04 | 0.09 | -0.12% | 0.25% | 2.0% |
| 5 | -0.13 | -0.00 | -0.37% | 0.24% | 1.9% |
| 10 | -0.16 | -0.03 | -0.48% | 0.25% | 2.0% |
| 20 | -0.08 | 0.05 | -0.24% | 0.24% | 1.9% |
| 40 | -0.12 | 0.01 | -0.38% | 0.24% | 1.9% |
| 60 | 0.01 | 0.14 | 0.04% | 0.26% | 2.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.07 | 0.07 | 0.07 | 0.07 | 0.08 | 0.08 | 0.06 | 0.00 | -0.02 | -0.01 | 0.01 | 0.04 | 0.08 | 0.06 | 0.06 | 0.01 | -0.01 | -0.00 | 0.04 | 0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | 0.51 | -0.64 | -0.81 | -0.70 | -0.91 | -0.64 | -0.81 |
| 2014 | 0.89 | -0.17 | -0.34 | -1.20 | -1.42 | -0.17 | -0.34 |
| 2015 | -0.84 | -0.59 | -0.75 | -0.58 | -0.82 | -0.59 | -0.75 |
| 2016 | 2.37 | -0.36 | -0.48 | 0.60 | 0.50 | -0.36 | -0.48 |
| 2017 | -0.14 | 0.88 | 0.75 | 0.61 | 0.46 | 0.88 | 0.75 |
| 2018 | -0.76 | 1.76 | 1.59 | 2.05 | 1.87 | 1.76 | 1.59 |
| 2019 | 4.22 | 0.84 | 0.73 | 0.85 | 0.72 | 0.84 | 0.73 |
| 2020 | 0.66 | -0.16 | -0.27 | -1.71 | -1.82 | -0.16 | -0.27 |
| 2021 | -0.69 | -0.42 | -0.55 | 0.87 | 0.77 | -0.42 | -0.55 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.14

- Top 1% of name-days: 838% of the gross P&L (48% of the absolute contributions); top 10 names: 269%.
- Returns clipped at ±30%: gross Sharpe 0.14 (return a year 0.45% against 0.46%).
- Against the market: long side 0.30% a year (Sharpe 0.08), short side 0.13% (Sharpe 0.07; positive = its names lagged the market); long share 71%. Raw: long 5.18%, short -4.72%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 130% | 0.60% | 0.25 | 0.22 |
| mid | 34% | 0.15% | 0.07 | 0.21 |
| high | -63% | -0.29% | -0.13 | 0.24 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| COHU@2004-01-02 | COHU | 0.454% | 98.9% | 503 |
| CAS@2004-01-02 | CAS | -0.441% | -96.1% | 419 |
| ENDP@2004-01-02 | ENDP | -0.389% | -84.6% | 1345 |
| BEAT@2008-03-19 | BEAT | 0.353% | 76.9% | 799 |
| PDX@2004-01-02 | MD | 0.352% | 76.7% | 1703 |
| REGI@2012-01-19 | REGI | 0.324% | 70.6% | 1659 |
| EB@2018-09-20 | EB | 0.319% | 69.4% | 332 |
| REZI@2018-10-29 | REZI | -0.313% | -68.2% | 22 |
| KITE@2014-06-20 |  | 0.307% | 66.9% | 423 |
| PH@2004-01-02 | PH | 0.270% | 58.9% | 1703 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-08-01 | MYGN@2004-01-02 | MYGN | 0.03387 | 54.5% | 1.8446% | 40.2% |  |
| 2020-03-09 | WPXw@2011-12-12 | WPX | 0.03850 | -45.8% | -1.7649% | -38.5% |  |
| 2020-03-19 | WPXw@2011-12-12 | WPX | 0.03997 | 37.4% | 1.4966% | 32.6% |  |
| 2020-03-13 | WPXw@2011-12-12 | WPX | 0.03978 | 36.0% | 1.4303% | 31.2% |  |
| 2016-05-06 | ENDP@2004-01-02 | ENDP | 0.03573 | -39.2% | -1.4001% | -30.5% |  |
| 2015-02-27 | CAS@2004-01-02 | CAS | 0.03762 | -36.0% | -1.3538% | -29.5% |  |
| 2018-02-12 | CSRA@2015-11-30 | CSRA | 0.04068 | 31.1% | 1.2633% | 27.5% |  |
| 2020-03-18 | AQUA@2017-11-02 | AQUA | 0.04216 | -28.9% | -1.2183% | -26.6% |  |
| 2020-11-09 | EB@2018-09-20 | EB | 0.03532 | 32.2% | 1.1379% | 24.8% |  |
| 2020-03-18 | WPXw@2011-12-12 | WPX | 0.03995 | -27.5% | -1.0982% | -23.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.00

- Top 1% of name-days: 27757% of the gross P&L (50% of the absolute contributions); top 10 names: -13020%.
- Returns clipped at ±30%: gross Sharpe 0.00 (return a year 0.01% against 0.01%).
- Against the market: long side -0.10% a year (Sharpe -0.03), short side 0.08% (Sharpe 0.05; positive = its names lagged the market); long share 674%. Raw: long 1.79%, short -1.78%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 3916% | 0.24% | 0.12 | 0.15 |
| mid | 4785% | 0.29% | 0.15 | 0.15 |
| high | -8601% | -0.52% | -0.28 | 0.17 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| REGI@2012-01-19 | REGI | 0.398% | 6556.9% | 1123 |
| DVN@2004-01-02 | DVN | -0.390% | -6428.5% | 843 |
| REZI@2018-10-29 | REZI | -0.316% | -5210.8% | 22 |
| KITE@2014-06-20 |  | 0.291% | 4798.8% | 303 |
| BEAT@2008-03-19 | BEAT | 0.268% | 4411.9% | 538 |
| VOG@2011-03-01 | EOX | -0.246% | -4055.3% | 108 |
| ENDP@2004-01-02 | ENDP | -0.221% | -3643.6% | 1036 |
| WPXw@2011-12-12 | WPX | -0.202% | -3318.9% | 1092 |
| CAS@2004-01-02 | CAS | -0.188% | -3093.9% | 302 |
| CXO@2007-08-03 | CXO | -0.184% | -3036.8% | 1102 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-09 | WPXw@2011-12-12 | WPX | 0.03860 | -45.8% | -1.7697% | -2917.2% |  |
| 2020-03-19 | WPXw@2011-12-12 | WPX | 0.04058 | 37.4% | 1.5195% | 2504.6% |  |
| 2021-09-09 | GEVO@2011-02-09 | GEVO | 0.04010 | 37.1% | 1.4891% | 2454.5% |  |
| 2020-03-13 | WPXw@2011-12-12 | WPX | 0.04004 | 36.0% | 1.4397% | 2373.0% |  |
| 2020-03-18 | AQUA@2017-11-02 | AQUA | 0.04286 | -28.9% | -1.2386% | -2041.6% |  |
| 2018-02-12 | CSRA@2015-11-30 | CSRA | 0.03838 | 31.1% | 1.1917% | 1964.4% |  |
| 2020-03-18 | WPXw@2011-12-12 | WPX | 0.04053 | -27.5% | -1.1142% | -1836.6% |  |
| 2020-03-18 | COHU@2004-01-02 | COHU | 0.04170 | -25.5% | -1.0644% | -1754.6% |  |
| 2017-05-18 | LJPC@2004-01-02 | LJPC | 0.04290 | 23.9% | 1.0243% | 1688.4% |  |
| 2020-05-18 | EB@2018-09-20 | EB | 0.04030 | 24.6% | 0.9903% | 1632.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.21 | -0.13 | 0.33 |

## Trials

Trials in this window, every evaluation counted: **40,644**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
