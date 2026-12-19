# r2_fc33_accruals_at_filing__ctrl_c

Control on the main's book: SUR(cfo_q / assets[1]) (FC31's cash-flow surprise), held 20 sessions from the 10-Q.

Family FU-C, catalogue idea FC33; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.92** |
| Sharpe, gross, unsmoothed | 0.92 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.88 / 0.88 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.96 / 0.96 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 18% / 22% / 1% |
| rank IC (1 session ahead), mean | 0.0038 |
| IC information ratio, annualised | 2.59 |
| IC t-stat (Newey-West, 10 lags) | 6.92 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0084 / 5.40 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.78 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.47 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.03 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.54 |
| Sharpe, net, traded one session later | -0.01 |
| Sharpe, net of the cost model ($100M) | -0.32 |
| annual return, net of 5 bps | 0.05% |
| daily turnover | 3.4% |
| cost-model cost a year | 0.97% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.54% / 0.18% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 96% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.92 | 0.66 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.92 | 0.66 |
| residual Sharpe after momentum and reversal | 0.88 | 0.67 |
| Sharpe, gross, returns clipped at ±30% | 0.96 | 0.72 |
| rank IC x 100 | 0.38 | 0.36 |
| IC t-stat | 6.92 | 6.23 |
| P&L t-stat, gross, unsmoothed | 2.78 | 2.01 |
| Sharpe, gross, best-net half-life | 0.47 | 0.27 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.03 | -0.11 |
| best-net half-life | 60 | 60 |
| style R² | 0.32 | 0.36 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.92 | **0.88** | 0.13 | -0.02 | 0.05 |
| unsmoothed (h0) | 0.92 | 0.88 | 0.13 | -0.02 | 0.05 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.14 | 0.02 | -0.00 | -0.02 | -0.11 | 0.49 | -0.00 | 0.14 | 0.10 | -0.16 | -0.19 | -0.03 | -0.11 | 0.27 | 0.32 | -0.07 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.54 | 0.92 | -1.39% | 3.52% | 27.9% |
| 2 | -0.62 | 0.45 | -1.35% | 2.08% | 16.5% |
| 5 | -0.59 | 0.31 | -1.02% | 1.30% | 10.3% |
| 10 | -0.37 | 0.39 | -0.52% | 0.82% | 6.5% |
| 20 | -0.19 | 0.38 | -0.27% | 0.57% | 4.5% |
| 40 | -0.00 | 0.47 | -0.01% | 0.46% | 3.7% |
| 60 | 0.03 | 0.47 | 0.05% | 0.42% | 3.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.38 | 0.26 | 0.23 | 0.21 | 0.21 | 0.21 | 0.21 | 0.23 | 0.22 | 0.21 | 0.19 | 0.18 | 0.17 | 0.15 | 0.15 | 0.18 | 0.18 | 0.18 | 0.21 | 0.21 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.39 | 2.43 | 0.86 | 2.43 | 0.86 | 1.82 | 1.37 |
| 2013 | 0.30 | -0.25 | -1.79 | -0.25 | -1.79 | 0.63 | -0.05 |
| 2014 | 0.38 | 0.81 | -0.92 | 0.81 | -0.92 | 1.06 | 0.49 |
| 2015 | 0.60 | 2.02 | 0.27 | 2.02 | 0.27 | 2.11 | 1.61 |
| 2016 | 0.53 | 1.16 | -0.31 | 1.16 | -0.31 | -0.61 | -1.08 |
| 2017 | 0.51 | 2.36 | 0.72 | 2.36 | 0.72 | -0.08 | -0.51 |
| 2018 | 0.31 | 0.58 | -0.92 | 0.58 | -0.92 | 2.14 | 1.65 |
| 2019 | 0.21 | 0.09 | -1.64 | 0.09 | -1.64 | -1.29 | -1.81 |
| 2020 | 0.08 | 0.49 | -0.47 | 0.49 | -0.47 | -1.40 | -1.70 |
| 2021 | 0.47 | 0.52 | -0.99 | 0.52 | -0.99 | 2.05 | 1.65 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.92

- Top 1% of name-days: 18% of the gross P&L (22% of the absolute contributions); top 10 names: 1%.
- Returns clipped at ±30%: gross Sharpe 0.96 (return a year 2.47% against 2.36%).
- Against the market: long side 0.66% a year (Sharpe 0.26), short side 1.66% (Sharpe 0.65; positive = its names lagged the market); long share 28%. Raw: long 7.66%, short -5.29%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 47% | 1.12% | 0.68 | 0.27 |
| mid | -10% | -0.24% | -0.15 | 0.29 |
| high | 63% | 1.48% | 0.91 | 0.40 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RH@2012-11-02 | RH | 0.150% | 6.4% | 552 |
| MU@2004-01-02 | MU | -0.147% | -6.2% | 710 |
| JCP@2004-01-02 | JCP | 0.129% | 5.4% | 406 |
| GCO@2004-01-02 | GCO | -0.120% | -5.1% | 714 |
| LTD@2004-01-02 | LB | 0.120% | 5.1% | 750 |
| EXPR@2010-05-13 | EXPR | -0.120% | -5.1% | 443 |
| PLCE@2004-01-02 | PLCE | -0.118% | -5.0% | 786 |
| HPQ@2004-01-02 | HPQ | 0.115% | 4.8% | 777 |
| ADBE@2004-01-02 | ADBE | 0.113% | 4.8% | 734 |
| SPLK@2012-04-19 | SPLK | -0.107% | -4.5% | 619 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-10-09 | MW@2004-01-02 | MW | -0.04362 | 27.8% | -1.2118% | -5.1% |  |
| 2016-12-20 | FRED@2004-01-02 | FRED | -0.01060 | 81.1% | -0.8597% | -3.6% |  |
| 2021-01-28 | PETS@2004-01-23 | PETS | 0.03025 | -26.4% | -0.7977% | -3.4% |  |
| 2020-04-17 | LE@2014-04-07 | LE | 0.03288 | 18.8% | 0.6196% | 2.6% |  |
| 2018-01-05 | FRAN@2011-07-22 | FRAN | -0.02920 | -20.7% | 0.6036% | 2.6% |  |
| 2015-10-09 | SMCI@2007-03-29 | SMCI | -0.03724 | -15.5% | 0.5758% | 2.4% |  |
| 2020-04-06 | LE@2014-04-07 | LE | 0.02029 | 27.9% | 0.5659% | 2.4% |  |
| 2017-10-19 | ADBE@2004-01-02 | ADBE | 0.04310 | 12.2% | 0.5276% | 2.2% |  |
| 2018-10-22 | UNFI@2004-01-02 | UNFI | 0.05891 | -8.4% | -0.4976% | -2.1% |  |
| 2020-04-06 | DDS@2004-01-02 | DDS | 0.01278 | 38.4% | 0.4906% | 2.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.46 | 0.27 | 0.45 |

## Trials

Trials in this window, every evaluation counted: **80,978**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
