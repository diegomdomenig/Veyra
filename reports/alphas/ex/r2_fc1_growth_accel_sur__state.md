# r2_fc1_growth_accel_sur__state

The main score kept until the next quarter replaces it (no 60-session hold).

Family FU-C, catalogue idea FC1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.59** |
| Sharpe, gross, unsmoothed | 0.59 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.53 / 0.53 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.59 / 0.59 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -45% / 12% / 16% |
| rank IC (1 session ahead), mean | 0.0034 |
| IC information ratio, annualised | 1.59 |
| IC t-stat (Newey-West, 10 lags) | 4.64 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 1% |
| event IC (scored names only), mean / t-stat | 0.0034 / 4.66 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.69 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.45 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.11 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.07 |
| Sharpe, net, traded one session later | 0.12 |
| Sharpe, net of the cost model ($100M) | -0.21 |
| annual return, net of 5 bps | 0.21% |
| daily turnover | 3.0% |
| cost-model cost a year | 0.98% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.87% / -0.05% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 80% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.59 | 0.43 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.59 | 0.43 |
| residual Sharpe after momentum and reversal | 0.53 | 0.49 |
| Sharpe, gross, returns clipped at ±30% | 0.59 | 0.44 |
| rank IC x 100 | 0.34 | 0.38 |
| IC t-stat | 4.64 | 4.45 |
| P&L t-stat, gross, unsmoothed | 1.69 | 1.21 |
| Sharpe, gross, best-net half-life | 0.45 | 0.23 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.11 | -0.04 |
| best-net half-life | 60 | 60 |
| style R² | 0.42 | 0.45 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.59 | **0.53** | 0.14 | -0.02 | 0.21 |
| unsmoothed (h0) | 0.59 | 0.53 | 0.14 | -0.02 | 0.21 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | -0.11 | 0.07 | -0.03 | 0.01 | -0.06 | 0.59 | -0.05 | 0.07 | 0.18 | -0.18 | -0.19 | -0.13 | -0.07 | 0.17 | 0.42 | -0.14 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.07 | 0.59 | -0.09% | 0.66% | 5.2% |
| 2 | -0.19 | 0.37 | -0.27% | 0.55% | 4.4% |
| 5 | -0.25 | 0.25 | -0.38% | 0.51% | 4.1% |
| 10 | -0.22 | 0.24 | -0.35% | 0.48% | 3.8% |
| 20 | -0.06 | 0.35 | -0.11% | 0.44% | 3.5% |
| 40 | 0.09 | 0.45 | 0.16% | 0.40% | 3.2% |
| 60 | 0.11 | 0.45 | 0.21% | 0.38% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.34 | 0.31 | 0.29 | 0.29 | 0.29 | 0.29 | 0.26 | 0.27 | 0.27 | 0.28 | 0.28 | 0.27 | 0.28 | 0.28 | 0.26 | 0.27 | 0.26 | 0.26 | 0.27 | 0.27 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.23 | 0.88 | 0.13 | 0.88 | 0.13 | 2.11 | 1.68 |
| 2013 | 0.40 | 0.85 | -0.07 | 0.85 | -0.07 | 0.59 | 0.06 |
| 2014 | 0.25 | 0.72 | -0.24 | 0.72 | -0.24 | 1.16 | 0.65 |
| 2015 | 0.48 | 1.37 | 0.69 | 1.37 | 0.69 | 0.89 | 0.54 |
| 2016 | 0.43 | 0.34 | -0.46 | 0.34 | -0.46 | -0.91 | -1.32 |
| 2017 | 0.25 | 1.41 | 0.64 | 1.41 | 0.64 | 1.37 | 0.95 |
| 2018 | 0.47 | 0.67 | -0.10 | 0.67 | -0.10 | -1.26 | -1.70 |
| 2019 | 0.24 | 0.81 | 0.13 | 0.81 | 0.13 | -0.22 | -0.55 |
| 2020 | 0.08 | -0.69 | -1.12 | -0.69 | -1.12 | -0.49 | -0.69 |
| 2021 | 0.60 | 1.16 | 0.55 | 1.16 | 0.55 | 2.45 | 2.14 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.59

- Top 1% of name-days: -45% of the gross P&L (12% of the absolute contributions); top 10 names: 16%.
- Returns clipped at ±30%: gross Sharpe 0.59 (return a year 0.79% against 0.82%).
- Against the market: long side 0.91% a year (Sharpe 0.95), short side -0.09% (Sharpe -0.10; positive = its names lagged the market); long share 111%. Raw: long 8.77%, short -7.96%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 60% | 0.49% | 0.67 | 0.31 |
| mid | 33% | 0.27% | 0.37 | 0.33 |
| high | 7% | 0.05% | 0.07 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CWEI@2004-01-02 |  | 0.037% | 4.5% | 1133 |
| SQ@2015-11-19 | SQ | 0.035% | 4.2% | 1111 |
| UNFI@2004-01-02 | UNFI | -0.033% | -4.0% | 2473 |
| BBBY@2004-01-02 | BBBY | -0.032% | -3.9% | 2496 |
| MDCA@2004-01-02 | MDCA | 0.032% | 3.9% | 692 |
| OLG@2004-01-02 | BRS | 0.032% | 3.9% | 1742 |
| GMCR@2004-01-02 |  | -0.031% | -3.8% | 1068 |
| EDMC@2009-10-02 | EDMC | 0.031% | 3.8% | 125 |
| WTW@2004-01-02 | WW | 0.031% | 3.7% | 2411 |
| MRO@2004-01-02 | MRO | 0.030% | 3.7% | 2454 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00139 | 151.2% | 0.2100% | 2.6% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00172 | 98.0% | 0.1682% | 2.1% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00097 | 168.1% | -0.1633% | -2.0% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00093 | 172.2% | 0.1595% | 2.0% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00116 | 114.4% | 0.1327% | 1.6% |  |
| 2021-11-02 | CD@2004-01-02 | CAR | 0.00103 | 108.3% | 0.1120% | 1.4% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00117 | 95.1% | -0.1113% | -1.4% |  |
| 2020-03-19 | DSW@2005-06-29 | DBI | -0.00127 | 85.2% | -0.1080% | -1.3% |  |
| 2020-03-19 | GES@2004-01-02 | GES | -0.00082 | 124.5% | -0.1025% | -1.3% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | -0.00111 | 91.1% | -0.1009% | -1.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.30 | 0.39 | 0.35 |

## Trials

Trials in this window, every evaluation counted: **11,664**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
