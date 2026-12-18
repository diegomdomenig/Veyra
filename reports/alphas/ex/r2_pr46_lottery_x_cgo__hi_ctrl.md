# r2_pr46_lottery_x_cgo__hi_ctrl

Control: xr(gain against the 252-session high) alone.

Family PX-R, catalogue idea PR46; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.37** |
| Sharpe, gross, unsmoothed | -0.16 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.26 / -0.08 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.35 / -0.16 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -78% / 13% / 22% |
| rank IC (1 session ahead), mean | 0.0064 |
| IC information ratio, annualised | 1.01 |
| IC t-stat (Newey-West, 10 lags) | 2.94 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0064 / 2.94 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.44 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.37 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.23 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.23 |
| Sharpe, net, traded one session later | 0.24 |
| Sharpe, net of the cost model ($100M) | 0.10 |
| annual return, net of 5 bps | 1.00% |
| daily turnover | 2.8% |
| cost-model cost a year | 0.94% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.29% / 0.35% |
| beta to the equal-weighted market | -0.03 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.70.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.37 | 0.07 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.16 | -0.18 |
| residual Sharpe after momentum and reversal | 0.26 | 0.21 |
| Sharpe, gross, returns clipped at ±30% | 0.35 | 0.13 |
| rank IC x 100 | 0.64 | 1.03 |
| IC t-stat | 2.94 | 3.22 |
| P&L t-stat, gross, unsmoothed | -0.44 | -0.56 |
| Sharpe, gross, best-net half-life | 0.37 | 0.07 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.23 | -0.01 |
| best-net half-life | 60 | 60 |
| style R² | 0.90 | 0.92 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.37 | **0.26** | 0.93 | -0.08 | 0.94 |
| unsmoothed (h0) | -0.16 | -0.08 | 0.68 | -0.57 | 0.75 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.12 | -0.22 | 0.10 | 0.04 | -0.04 | -0.10 | 0.89 | 0.05 | 0.36 | 0.29 | -0.35 | -0.37 | -0.26 | -0.27 | 0.25 | 0.90 | 0.11 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.71 | -0.16 | -3.08% | 2.16% | 17.1% |
| 2 | -0.34 | -0.06 | -1.42% | 0.94% | 7.4% |
| 5 | -0.18 | 0.03 | -0.76% | 0.64% | 5.1% |
| 10 | -0.05 | 0.13 | -0.23% | 0.50% | 4.0% |
| 20 | 0.07 | 0.23 | 0.30% | 0.42% | 3.3% |
| 40 | 0.17 | 0.32 | 0.74% | 0.37% | 2.9% |
| 60 | 0.23 | 0.37 | 1.00% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.64 | 0.65 | 0.67 | 0.71 | 0.72 | 0.73 | 0.75 | 0.76 | 0.76 | 0.74 | 0.73 | 0.77 | 0.79 | 0.81 | 0.80 | 0.80 | 0.81 | 0.84 | 0.87 | 0.87 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.18 | 0.12 | -0.06 | -0.96 | -1.60 | 0.12 | -0.06 |
| 2013 | 0.69 | 0.52 | 0.29 | 0.86 | -0.83 | 0.52 | 0.29 |
| 2014 | 0.76 | 0.64 | 0.40 | 1.46 | 0.42 | 0.64 | 0.40 |
| 2015 | 2.01 | 1.61 | 1.47 | 1.41 | 0.86 | 1.61 | 1.47 |
| 2016 | -0.14 | -1.14 | -1.30 | -1.11 | -1.77 | -1.14 | -1.30 |
| 2017 | 0.40 | 0.82 | 0.65 | 0.02 | -0.95 | 0.82 | 0.65 |
| 2018 | 0.99 | 1.21 | 1.05 | 1.04 | 0.32 | 1.21 | 1.05 |
| 2019 | 0.12 | -0.16 | -0.29 | -0.40 | -0.89 | -0.16 | -0.29 |
| 2020 | 0.48 | 0.03 | -0.06 | -1.15 | -1.39 | 0.03 | -0.06 |
| 2021 | 0.88 | 0.77 | 0.63 | -0.25 | -0.94 | 0.77 | 0.63 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.37

- Top 1% of name-days: -78% of the gross P&L (13% of the absolute contributions); top 10 names: 22%.
- Returns clipped at ±30%: gross Sharpe 0.35 (return a year 1.51% against 1.60%).
- Against the market: long side 1.29% a year (Sharpe 0.52), short side 0.35% (Sharpe 0.17; positive = its names lagged the market); long share 79%. Raw: long 9.13%, short -7.53%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 0% | 0.01% | 0.00 | 0.34 |
| mid | 68% | 1.10% | 0.60 | 0.34 |
| high | 31% | 0.50% | 0.25 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AXSM@2015-11-19 | AXSM | 0.058% | 3.6% | 695 |
| IMMU@2004-01-02 |  | 0.047% | 2.9% | 926 |
| AVII@2004-01-02 | SRPT | 0.043% | 2.7% | 2328 |
| NVAX@2004-01-02 | NVAX | 0.043% | 2.7% | 985 |
| CCw@2015-06-19 | CC | 0.042% | 2.6% | 1385 |
| AEGR@2010-10-22 | AEGR | 0.041% | 2.6% | 817 |
| BLUE@2013-06-19 | BLUE | 0.041% | 2.5% | 1868 |
| GME@2004-01-02 | GME | 0.038% | 2.3% | 2285 |
| ENPH@2012-03-30 | ENPH | 0.036% | 2.2% | 989 |
| MGNX@2013-10-10 | MGNX | -0.035% | -2.2% | 1742 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00304 | 199.7% | 0.6067% | 3.8% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00084 | 230.9% | -0.1948% | -1.2% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00112 | 171.6% | -0.1925% | -1.2% |  |
| 2020-03-02 | FTSV@2018-06-28 | FTSV | 0.00289 | 61.9% | 0.1792% | 1.1% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | 0.00243 | 70.5% | 0.1712% | 1.1% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00119 | 140.1% | 0.1664% | 1.0% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00162 | 98.0% | 0.1585% | 1.0% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | 0.00183 | 85.3% | 0.1562% | 1.0% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00102 | 134.8% | 0.1379% | 0.9% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | 0.00184 | 68.6% | 0.1259% | 0.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.16

- Top 1% of name-days: 255% of the gross P&L (13% of the absolute contributions); top 10 names: -30%.
- Returns clipped at ±30%: gross Sharpe -0.16 (return a year -0.71% against -0.68%).
- Against the market: long side 0.09% a year (Sharpe 0.03), short side -0.77% (Sharpe -0.39; positive = its names lagged the market); long share -13%. Raw: long 7.97%, short -8.65%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 47% | -0.32% | -0.24 | 0.34 |
| mid | 19% | -0.13% | -0.08 | 0.34 |
| high | 34% | -0.23% | -0.11 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| IMMU@2004-01-02 |  | 0.042% | -6.2% | 921 |
| BLUE@2013-06-19 | BLUE | 0.037% | -5.4% | 1868 |
| GME@2004-01-02 | GME | 0.035% | -5.2% | 2285 |
| INSM@2004-01-02 | INSM | -0.034% | 4.9% | 2054 |
| AXSM@2015-11-19 | AXSM | 0.032% | -4.8% | 695 |
| PENN@2004-01-02 | PENN | 0.031% | -4.6% | 2517 |
| OMER@2009-10-08 | OMER | -0.031% | 4.6% | 1742 |
| PCYC@2004-01-02 |  | 0.030% | -4.5% | 854 |
| MED@2004-01-02 | MED | 0.030% | -4.4% | 2517 |
| CCw@2015-06-19 | CC | 0.030% | -4.4% | 1385 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00224 | 199.7% | 0.4482% | -6.6% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00236 | 95.2% | 0.2252% | -3.3% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00105 | 171.6% | -0.1796% | 2.7% |  |
| 2020-03-02 | FTSV@2018-06-28 | FTSV | 0.00287 | 61.9% | 0.1775% | -2.6% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00075 | 230.9% | -0.1736% | 2.6% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00132 | 130.0% | -0.1714% | 2.5% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00106 | 146.0% | 0.1547% | -2.3% |  |
| 2020-09-08 | CRBP@2015-04-16 | CRBP | 0.00203 | -75.9% | -0.1540% | 2.3% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | 0.00168 | 85.3% | 0.1437% | -2.1% |  |
| 2017-08-30 | OTIC@2014-08-13 | OTIC | 0.00172 | -82.8% | -0.1426% | 2.1% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.54 | 0.57 | 0.89 |

## Trials

Trials in this window, every evaluation counted: **28,100**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
