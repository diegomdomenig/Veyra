# r2_fc31_cfo_resid_10q__fcf

The main with free cash flow: SUR((cfo_q - capex_q) / assets[1]) residualised on SUR(net_income_q / assets[1]); DECAY 20; other names neutral; no position on sessions with fewer than 50 live names (FC31 d).

Family FU-C, catalogue idea FC31; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.11** |
| Sharpe, gross, unsmoothed | 1.11 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.08 / 1.08 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.16 / 1.16 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 7% / 21% / 17% |
| rank IC (1 session ahead), mean | 0.0037 |
| IC information ratio, annualised | 2.59 |
| IC t-stat (Newey-West, 10 lags) | 6.71 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0091 / 5.91 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.56 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.64 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.16 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.34 |
| Sharpe, net, traded one session later | 0.11 |
| Sharpe, net of the cost model ($100M) | -0.26 |
| annual return, net of 5 bps | 0.22% |
| daily turnover | 3.4% |
| cost-model cost a year | 1.02% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.84% / 0.07% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 95% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.97.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.11 | 0.82 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.11 | 0.82 |
| residual Sharpe after momentum and reversal | 1.08 | 0.80 |
| Sharpe, gross, returns clipped at ±30% | 1.16 | 0.86 |
| rank IC x 100 | 0.37 | 0.34 |
| IC t-stat | 6.71 | 6.08 |
| P&L t-stat, gross, unsmoothed | 3.56 | 2.57 |
| Sharpe, gross, best-net half-life | 0.64 | 0.55 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.16 | 0.10 |
| best-net half-life | 60 | 60 |
| style R² | 0.12 | 0.12 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.11 | **1.08** | 0.05 | 0.00 | 0.01 |
| unsmoothed (h0) | 1.11 | 1.08 | 0.05 | 0.00 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.04 | -0.01 | -0.01 | -0.01 | -0.09 | 0.26 | -0.05 | 0.02 | 0.06 | -0.05 | -0.06 | 0.03 | -0.04 | 0.15 | 0.12 | 0.12 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.34 | 1.11 | -0.84% | 3.36% | 26.7% |
| 2 | -0.63 | 0.47 | -1.34% | 2.09% | 16.6% |
| 5 | -0.61 | 0.38 | -0.97% | 1.33% | 10.6% |
| 10 | -0.26 | 0.59 | -0.33% | 0.84% | 6.7% |
| 20 | -0.06 | 0.59 | -0.08% | 0.58% | 4.6% |
| 40 | 0.14 | 0.67 | 0.19% | 0.46% | 3.7% |
| 60 | 0.16 | 0.64 | 0.22% | 0.42% | 3.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.37 | 0.22 | 0.21 | 0.19 | 0.20 | 0.19 | 0.16 | 0.14 | 0.14 | 0.14 | 0.12 | 0.12 | 0.13 | 0.14 | 0.10 | 0.11 | 0.16 | 0.14 | 0.14 | 0.13 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.47 | 2.27 | 0.74 | 2.27 | 0.74 | 2.33 | 1.89 |
| 2013 | 0.40 | 1.28 | -0.77 | 1.28 | -0.77 | 0.39 | -0.24 |
| 2014 | 0.27 | 0.21 | -1.36 | 0.21 | -1.36 | 0.75 | 0.19 |
| 2015 | 0.50 | 1.24 | -0.42 | 1.24 | -0.42 | 1.24 | 0.65 |
| 2016 | 0.62 | 1.83 | 0.38 | 1.83 | 0.38 | 0.35 | -0.21 |
| 2017 | 0.68 | 3.23 | 1.56 | 3.23 | 1.56 | 0.56 | 0.02 |
| 2018 | 0.34 | 0.39 | -1.16 | 0.39 | -1.16 | 2.68 | 2.15 |
| 2019 | 0.23 | 1.03 | -0.53 | 1.03 | -0.53 | -0.50 | -1.00 |
| 2020 | -0.14 | 0.25 | -0.75 | 0.25 | -0.75 | -2.10 | -2.46 |
| 2021 | 0.31 | 0.65 | -0.69 | 0.65 | -0.69 | 2.30 | 1.88 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.11

- Top 1% of name-days: 7% of the gross P&L (21% of the absolute contributions); top 10 names: 17%.
- Returns clipped at ±30%: gross Sharpe 1.16 (return a year 2.84% against 2.76%).
- Against the market: long side 0.65% a year (Sharpe 0.26), short side 2.08% (Sharpe 0.84; positive = its names lagged the market); long share 24%. Raw: long 7.77%, short -5.01%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 44% | 1.22% | 0.75 | 0.28 |
| mid | 2% | 0.05% | 0.03 | 0.29 |
| high | 54% | 1.50% | 0.97 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AIR@2004-01-02 | AIR | 0.131% | 4.7% | 703 |
| DDS@2004-01-02 | DDS | 0.119% | 4.3% | 789 |
| CPAA@2016-09-15 | SMPL | -0.119% | -4.3% | 152 |
| RH@2012-11-02 | RH | 0.117% | 4.2% | 552 |
| JCP@2004-01-02 | JCP | 0.116% | 4.2% | 405 |
| EXPR@2010-05-13 | EXPR | -0.113% | -4.1% | 463 |
| RAD@2004-01-02 | RAD | 0.109% | 3.9% | 349 |
| LTD@2004-01-02 | LB | 0.107% | 3.9% | 748 |
| MW@2004-01-02 | TLRD | 0.107% | 3.9% | 606 |
| PLCE@2004-01-02 | PLCE | -0.106% | -3.8% | 784 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-12-20 | FRED@2004-01-02 | FRED | -0.01112 | 81.1% | -0.9018% | -3.3% |  |
| 2020-04-06 | LE@2014-04-07 | LE | 0.01999 | 27.9% | 0.5574% | 2.0% |  |
| 2020-06-30 | CTRN@2005-05-18 | CTRN | 0.02053 | 27.1% | 0.5562% | 2.0% |  |
| 2020-04-06 | DDS@2004-01-02 | DDS | 0.01334 | 38.4% | 0.5117% | 1.9% |  |
| 2020-04-17 | LE@2014-04-07 | LE | 0.02683 | 18.8% | 0.5055% | 1.8% |  |
| 2021-01-29 | AGYS@2004-01-02 | AGYS | 0.06753 | -7.4% | -0.4997% | -1.8% |  |
| 2017-10-19 | ADBE@2004-01-02 | ADBE | 0.04043 | 12.2% | 0.4950% | 1.8% |  |
| 2019-07-10 | SGH@2017-05-24 | SGH | 0.01934 | 24.8% | 0.4799% | 1.7% |  |
| 2021-01-28 | CVM@2004-01-02 | CVM | -0.01982 | -22.4% | 0.4439% | 1.6% |  |
| 2012-10-03 | HPQ@2004-01-02 | HPQ | 0.03202 | -13.0% | -0.4149% | -1.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.46 | 0.25 | 0.42 |

## Trials

Trials in this window, every evaluation counted: **73,523**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
