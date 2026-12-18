# r2_pr46_lottery_x_cgo__vw_ctrl

Control: xr(gain against the dollar-volume-weighted 252-session price).

Family PX-R, catalogue idea PR46; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.44** |
| Sharpe, gross, unsmoothed | -0.05 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.45 / -0.07 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.43 / -0.06 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -72% / 14% / 18% |
| rank IC (1 session ahead), mean | 0.0079 |
| IC information ratio, annualised | 1.14 |
| IC t-stat (Newey-West, 10 lags) | 3.45 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0079 / 3.46 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.16 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.44 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.32 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.32 |
| Sharpe, net, traded one session later | 0.32 |
| Sharpe, net of the cost model ($100M) | 0.19 |
| annual return, net of 5 bps | 1.51% |
| daily turnover | 2.6% |
| cost-model cost a year | 0.93% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.52% / 0.59% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.44 | 0.22 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.05 | -0.10 |
| residual Sharpe after momentum and reversal | 0.45 | 0.54 |
| Sharpe, gross, returns clipped at ±30% | 0.43 | 0.25 |
| rank IC x 100 | 0.79 | 0.95 |
| IC t-stat | 3.45 | 3.31 |
| P&L t-stat, gross, unsmoothed | -0.16 | -0.31 |
| Sharpe, gross, best-net half-life | 0.44 | 0.22 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.32 | 0.13 |
| best-net half-life | 60 | 60 |
| style R² | 0.90 | 0.88 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.44 | **0.45** | 1.03 | -0.06 | 0.95 |
| unsmoothed (h0) | -0.05 | -0.07 | 0.84 | -0.53 | 0.79 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.09 | -0.20 | 0.10 | 0.04 | -0.04 | -0.09 | 0.90 | 0.02 | 0.37 | 0.26 | -0.37 | -0.37 | -0.26 | -0.26 | 0.27 | 0.90 | 0.24 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.38 | -0.05 | -1.84% | 1.34% | 10.6% |
| 2 | -0.15 | 0.04 | -0.73% | 0.66% | 5.2% |
| 5 | -0.03 | 0.13 | -0.15% | 0.49% | 3.9% |
| 10 | 0.07 | 0.21 | 0.34% | 0.42% | 3.3% |
| 20 | 0.18 | 0.31 | 0.83% | 0.37% | 2.9% |
| 40 | 0.26 | 0.39 | 1.25% | 0.34% | 2.7% |
| 60 | 0.32 | 0.44 | 1.51% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.79 | 0.79 | 0.80 | 0.85 | 0.85 | 0.85 | 0.87 | 0.89 | 0.89 | 0.88 | 0.87 | 0.90 | 0.92 | 0.94 | 0.93 | 0.94 | 0.95 | 0.96 | 0.99 | 1.00 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.21 | 0.21 | 0.04 | -0.95 | -1.41 | 0.21 | 0.04 |
| 2013 | 0.82 | 0.89 | 0.70 | 1.23 | 0.63 | 0.89 | 0.70 |
| 2014 | 0.52 | 0.45 | 0.25 | 0.80 | 0.23 | 0.45 | 0.25 |
| 2015 | 2.12 | 1.44 | 1.33 | 1.19 | 0.87 | 1.44 | 1.33 |
| 2016 | -0.11 | -1.33 | -1.47 | -1.29 | -1.75 | -1.33 | -1.47 |
| 2017 | 0.67 | 0.91 | 0.76 | 0.35 | -0.12 | 0.91 | 0.76 |
| 2018 | 1.36 | 1.14 | 0.99 | 1.20 | 0.77 | 1.14 | 0.99 |
| 2019 | 0.22 | -0.09 | -0.21 | -0.37 | -0.71 | -0.09 | -0.21 |
| 2020 | 0.76 | 0.25 | 0.17 | -0.87 | -1.04 | 0.25 | 0.17 |
| 2021 | 1.30 | 1.01 | 0.90 | -0.03 | -0.40 | 1.01 | 0.90 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.44

- Top 1% of name-days: -72% of the gross P&L (14% of the absolute contributions); top 10 names: 18%.
- Returns clipped at ±30%: gross Sharpe 0.43 (return a year 2.06% against 2.09%).
- Against the market: long side 1.52% a year (Sharpe 0.53), short side 0.59% (Sharpe 0.26; positive = its names lagged the market); long share 72%. Raw: long 9.37%, short -7.29%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 4% | 0.09% | 0.06 | 0.34 |
| mid | 68% | 1.42% | 0.70 | 0.35 |
| high | 28% | 0.58% | 0.28 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AXSM@2015-11-19 | AXSM | 0.064% | 3.1% | 695 |
| IMMU@2004-01-02 |  | 0.053% | 2.5% | 926 |
| PCYC@2004-01-02 |  | 0.047% | 2.2% | 857 |
| SHOP@2015-05-21 | SHOP | 0.046% | 2.2% | 1407 |
| MGNX@2013-10-10 | MGNX | -0.042% | -2.0% | 1742 |
| AEGR@2010-10-22 | AEGR | 0.042% | 2.0% | 817 |
| ENPH@2012-03-30 | ENPH | 0.041% | 2.0% | 989 |
| BLUE@2013-06-19 | BLUE | 0.041% | 2.0% | 1868 |
| CCw@2015-06-19 | CC | 0.040% | 1.9% | 1385 |
| SDRL@2010-04-15 | SDRL | 0.037% | 1.8% | 1151 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00191 | 199.7% | 0.3819% | 1.8% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00114 | 281.1% | 0.3194% | 1.5% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00110 | 230.9% | -0.2540% | -1.2% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00152 | 140.1% | 0.2130% | 1.0% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00064 | 295.4% | -0.1901% | -0.9% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | 0.00256 | 70.5% | 0.1807% | 0.9% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00169 | 98.0% | 0.1659% | 0.8% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00093 | 171.6% | -0.1596% | -0.8% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00187 | -81.2% | -0.1520% | -0.7% | yes |
| 2019-10-10 | RARX@2016-10-26 | RARX | 0.00146 | 101.1% | 0.1474% | 0.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.05

- Top 1% of name-days: 942% of the gross P&L (13% of the absolute contributions); top 10 names: -51%.
- Returns clipped at ±30%: gross Sharpe -0.06 (return a year -0.29% against -0.25%).
- Against the market: long side 0.22% a year (Sharpe 0.08), short side -0.48% (Sharpe -0.20; positive = its names lagged the market); long share -85%. Raw: long 8.10%, short -8.36%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 126% | -0.32% | -0.21 | 0.34 |
| mid | -81% | 0.21% | 0.11 | 0.34 |
| high | 55% | -0.14% | -0.07 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| IMMU@2004-01-02 |  | 0.040% | -15.7% | 921 |
| PCYC@2004-01-02 |  | 0.038% | -15.1% | 854 |
| INSM@2004-01-02 | INSM | -0.038% | 14.9% | 2054 |
| MGNX@2013-10-10 | MGNX | -0.037% | 14.6% | 1742 |
| BLUE@2013-06-19 | BLUE | 0.034% | -13.4% | 1868 |
| AXSM@2015-11-19 | AXSM | 0.032% | -12.4% | 695 |
| MED@2004-01-02 | MED | 0.031% | -12.4% | 2517 |
| AERI@2013-10-25 | AERI | -0.031% | 12.2% | 1723 |
| PENN@2004-01-02 | PENN | 0.031% | -12.2% | 2517 |
| UNFI@2004-01-02 | UNFI | 0.031% | -12.1% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00142 | 199.7% | 0.2838% | -11.2% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00093 | 281.1% | 0.2627% | -10.4% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00095 | 230.9% | -0.2195% | 8.7% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00069 | 295.4% | -0.2047% | 8.1% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00211 | 95.2% | 0.2012% | -7.9% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00147 | 130.0% | -0.1913% | 7.5% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00096 | 171.6% | -0.1648% | 6.5% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00130 | 103.9% | -0.1354% | 5.3% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00134 | 98.0% | 0.1315% | -5.2% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00100 | 119.6% | -0.1192% | 4.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.67 | 0.77 | 1.04 |

## Trials

Trials in this window, every evaluation counted: **28,170**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
