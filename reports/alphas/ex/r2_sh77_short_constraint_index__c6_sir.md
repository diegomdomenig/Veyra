# r2_sh77_short_constraint_index__c6_sir

SH77: a short-constraint index CI = mean of the available xz components (fd_42(0.05%) persistent fails; ln(fm_126 + 0.001%) fails level; 1(frun_42 >= 5) rebuilt threshold status; max(-M_21(a), 0) * 1(fd_42 > 0) shorting fell while fails present; a young-stock flag (< 252 sessions since the first bar); from 2018 ln(sir + 0.001)); raw = -CI; SEC fails files and FINRA short interest used from their known session; component 6 alone: -xz(ln(sir + 0.001)), short interest over shares (2018 on; doubt test).

Family SH, catalogue idea SH77; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.21** |
| Sharpe, gross, unsmoothed | -0.21 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.25 / -0.25 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.17 / -0.17 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 49% / 12% / 50% |
| rank IC (1 session ahead), mean | -0.0010 |
| IC information ratio, annualised | -0.26 |
| IC t-stat (Newey-West, 10 lags) | -0.47 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0010 / -0.47 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.62 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.22 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.36 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.39 |
| Sharpe, net, traded one session later | -0.36 |
| Sharpe, net of the cost model ($100M) | -0.51 |
| annual return, net of 5 bps | -0.58% |
| daily turnover | 1.0% |
| cost-model cost a year | 0.38% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.01% / -0.37% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 37% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.52.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.21 | -0.08 |
| best-gross half-life | 0 | 60 |
| Sharpe, gross, unsmoothed | -0.21 | -0.12 |
| residual Sharpe after momentum and reversal | -0.25 | 0.07 |
| Sharpe, gross, returns clipped at ±30% | -0.17 | -0.01 |
| rank IC x 100 | -0.10 | 0.51 |
| IC t-stat | -0.47 | 1.39 |
| P&L t-stat, gross, unsmoothed | -0.62 | -0.34 |
| Sharpe, gross, best-net half-life | -0.22 | -0.08 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.36 | -0.15 |
| best-net half-life | 60 | 60 |
| style R² | 0.35 | 0.54 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.21 | **-0.25** | -0.08 | 0.07 | 0.06 |
| unsmoothed (h0) | -0.21 | -0.25 | -0.08 | 0.07 | 0.06 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.12 | 0.07 | -0.28 | -0.04 | 0.14 | -0.44 | -0.14 | -0.13 | -0.14 | 0.03 | 0.19 | 0.22 | 0.21 | 0.15 | -0.27 | 0.35 | -0.50 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.39 | -0.21 | -0.72% | 0.24% | 1.9% |
| 2 | -0.40 | -0.25 | -0.73% | 0.18% | 1.4% |
| 5 | -0.41 | -0.26 | -0.73% | 0.15% | 1.2% |
| 10 | -0.40 | -0.26 | -0.70% | 0.14% | 1.1% |
| 20 | -0.39 | -0.26 | -0.67% | 0.13% | 1.0% |
| 40 | -0.37 | -0.23 | -0.61% | 0.13% | 1.0% |
| 60 | -0.36 | -0.22 | -0.58% | 0.13% | 1.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.10 | -0.12 | -0.13 | -0.15 | -0.14 | -0.14 | -0.13 | -0.12 | -0.11 | -0.11 | -0.10 | -0.09 | -0.09 | -0.09 | -0.11 | -0.10 | -0.10 | -0.09 | -0.09 | -0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2014 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2015 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2016 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2017 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2018 | -0.45 | -0.30 | -0.74 | -0.30 | -0.74 | -0.48 | -0.79 |
| 2019 | 0.19 | 1.57 | 1.09 | 1.57 | 1.09 | 1.36 | 1.01 |
| 2020 | -1.03 | -2.20 | -2.42 | -2.20 | -2.42 | -2.38 | -2.56 |
| 2021 | 0.89 | 1.12 | 0.85 | 1.12 | 0.85 | 1.49 | 1.29 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.21

- Top 1% of name-days: 49% of the gross P&L (12% of the absolute contributions); top 10 names: 50%.
- Returns clipped at ±30%: gross Sharpe -0.17 (return a year -0.31% against -0.38%).
- Against the market: long side -0.01% a year (Sharpe -0.01), short side -0.38% (Sharpe -0.41; positive = its names lagged the market); long share 2%. Raw: long 3.25%, short -3.63%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -283% | 1.08% | 0.37 | 0.15 |
| mid | 228% | -0.87% | -0.52 | 0.13 |
| high | 155% | -0.59% | -0.57 | 0.12 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.044% | 11.6% | 1000 |
| PRTA@2012-12-21 | PRTA | 0.033% | -8.7% | 1000 |
| AMD@2004-01-02 | AMD | -0.033% | 8.6% | 1000 |
| CD@2004-01-02 | CAR | -0.032% | 8.4% | 1000 |
| NTN@2004-01-02 | BTX | -0.032% | 8.4% | 124 |
| ENPH@2012-03-30 | ENPH | -0.029% | 7.5% | 758 |
| TRUP@2014-07-18 | TRUP | -0.028% | 7.4% | 946 |
| TWP@2004-01-02 | TREX | -0.028% | 7.4% | 1000 |
| GME@2004-01-02 | GME | 0.027% | -7.1% | 745 |
| MODI@2004-01-02 | MOD | -0.026% | 6.9% | 558 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00089 | 171.6% | -0.1529% | 4.0% |  |
| 2019-08-15 | PVTL@2018-04-20 | PVTL | 0.00176 | 68.7% | 0.1209% | -3.2% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00059 | 193.5% | -0.1138% | 3.0% |  |
| 2020-03-19 | ANK@2004-01-02 | ATNI | 0.00169 | 62.9% | 0.1062% | -2.8% |  |
| 2019-07-12 | TOWR@2010-10-15 | TOWR | 0.00147 | 69.6% | 0.1023% | -2.7% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | 0.00148 | 68.6% | 0.1019% | -2.7% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.00103 | 98.0% | -0.1008% | 2.6% |  |
| 2021-02-12 | PRTA@2012-12-21 | PRTA | 0.00195 | 45.5% | 0.0890% | -2.3% |  |
| 2021-11-02 | CD@2004-01-02 | CAR | -0.00082 | 108.3% | -0.0884% | 2.3% |  |
| 2020-03-19 | PFGC@2015-10-01 | PFGC | 0.00147 | 59.1% | 0.0871% | -2.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.13 | -0.06 | 0.01 |

## Trials

Trials in this window, every evaluation counted: **75,952**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
