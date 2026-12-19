# r2_fc33_accruals_at_filing__sur

FC10's standardised accrual change -SUR((net_income_q - cfo_q) / assets[1]) (own-history scaled), held 20 sessions; other names neutral; no position on sessions with fewer than 50 live names.

Family FU-C, catalogue idea FC33; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.75** |
| Sharpe, gross, unsmoothed | 0.75 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.79 / 0.79 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.75 / 0.75 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 16% / 22% / 11% |
| rank IC (1 session ahead), mean | 0.0017 |
| IC information ratio, annualised | 1.26 |
| IC t-stat (Newey-West, 10 lags) | 3.78 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0041 / 2.80 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.46 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.74 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.17 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.76 |
| Sharpe, net, traded one session later | 0.12 |
| Sharpe, net of the cost model ($100M) | -0.32 |
| annual return, net of 5 bps | 0.20% |
| daily turnover | 3.5% |
| cost-model cost a year | 1.03% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.74% / 0.15% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 97% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.75 | 0.65 |
| best-gross half-life | 0 | 60 |
| Sharpe, gross, unsmoothed | 0.75 | 0.46 |
| residual Sharpe after momentum and reversal | 0.79 | 0.68 |
| Sharpe, gross, returns clipped at ±30% | 0.75 | 0.73 |
| rank IC x 100 | 0.17 | 0.16 |
| IC t-stat | 3.78 | 3.36 |
| P&L t-stat, gross, unsmoothed | 2.46 | 1.47 |
| Sharpe, gross, best-net half-life | 0.74 | 0.65 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.17 | 0.14 |
| best-net half-life | 60 | 60 |
| style R² | 0.07 | 0.12 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.75 | **0.79** | -0.05 | 0.00 | 0.01 |
| unsmoothed (h0) | 0.75 | 0.79 | -0.05 | 0.00 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.07 | 0.09 | -0.05 | -0.01 | 0.02 | -0.11 | -0.15 | 0.01 | -0.13 | -0.06 | 0.14 | 0.11 | 0.04 | 0.06 | -0.13 | 0.07 | 0.34 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.76 | 0.75 | -1.89% | 3.51% | 27.9% |
| 2 | -0.79 | 0.30 | -1.68% | 2.08% | 16.5% |
| 5 | -0.78 | 0.22 | -1.20% | 1.29% | 10.3% |
| 10 | -0.42 | 0.51 | -0.48% | 0.82% | 6.5% |
| 20 | -0.16 | 0.60 | -0.17% | 0.58% | 4.6% |
| 40 | 0.11 | 0.74 | 0.13% | 0.48% | 3.8% |
| 60 | 0.17 | 0.74 | 0.20% | 0.44% | 3.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.17 | 0.11 | 0.10 | 0.08 | 0.10 | 0.10 | 0.08 | 0.10 | 0.11 | 0.08 | 0.08 | 0.05 | 0.07 | 0.03 | 0.08 | 0.10 | 0.05 | 0.08 | 0.09 | 0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.14 | 1.21 | -0.25 | 1.21 | -0.25 | 1.06 | 0.53 |
| 2013 | 0.24 | 0.68 | -1.25 | 0.68 | -1.25 | 1.56 | 0.76 |
| 2014 | 0.12 | 0.14 | -1.68 | 0.14 | -1.68 | 0.09 | -0.62 |
| 2015 | -0.04 | 0.12 | -1.71 | 0.12 | -1.71 | 0.08 | -0.55 |
| 2016 | 0.36 | 0.48 | -1.06 | 0.48 | -1.06 | 3.27 | 2.61 |
| 2017 | 0.17 | 1.28 | -0.24 | 1.28 | -0.24 | 0.98 | 0.39 |
| 2018 | 0.18 | 0.98 | -0.61 | 0.98 | -0.61 | 2.77 | 2.11 |
| 2019 | 0.38 | 1.80 | 0.11 | 1.80 | 0.11 | 0.86 | 0.22 |
| 2020 | 0.10 | 0.68 | -0.39 | 0.68 | -0.39 | -2.38 | -2.80 |
| 2021 | 0.06 | 0.26 | -1.13 | 0.26 | -1.13 | 1.75 | 1.23 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.75

- Top 1% of name-days: 16% of the gross P&L (22% of the absolute contributions); top 10 names: 11%.
- Returns clipped at ±30%: gross Sharpe 0.75 (return a year 1.84% against 1.87%).
- Against the market: long side 0.11% a year (Sharpe 0.04), short side 1.74% (Sharpe 0.71; positive = its names lagged the market); long share 6%. Raw: long 7.19%, short -5.32%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 74% | 1.38% | 0.87 | 0.28 |
| mid | -5% | -0.09% | -0.06 | 0.30 |
| high | 31% | 0.58% | 0.38 | 0.40 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PLCE@2004-01-02 | PLCE | -0.136% | -7.3% | 787 |
| CAMP@2004-01-02 | CAMP | 0.120% | 6.4% | 497 |
| SFIX@2017-11-17 | SFIX | 0.118% | 6.3% | 171 |
| ADBE@2004-01-02 | ADBE | 0.117% | 6.3% | 741 |
| SPLK@2012-04-19 | SPLK | -0.112% | -6.0% | 619 |
| RH@2012-11-02 | RH | 0.109% | 5.8% | 552 |
| DRI@2004-01-02 | DRI | -0.106% | -5.7% | 673 |
| PAY@2005-04-29 | PAY | 0.105% | 5.6% | 440 |
| MU@2004-01-02 | MU | -0.104% | -5.6% | 740 |
| PDCO@2004-01-02 | PDCO | 0.104% | 5.6% | 730 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00627 | 151.2% | 0.9474% | 5.1% |  |
| 2012-10-03 | HPQ@2004-01-02 | HPQ | 0.04762 | -13.0% | -0.6171% | -3.3% |  |
| 2019-07-10 | SGH@2017-05-24 | SGH | 0.02128 | 24.8% | 0.5279% | 2.8% |  |
| 2021-06-21 | RAVN@2004-01-02 | RAVN | -0.01030 | 49.3% | -0.5076% | -2.7% |  |
| 2013-01-23 | KBH@2004-01-02 | KBH | 0.05281 | 8.9% | 0.4692% | 2.5% |  |
| 2020-04-22 | LTD@2004-01-02 | LB | 0.03017 | -15.5% | -0.4678% | -2.5% |  |
| 2012-07-26 | BKS@2004-01-02 | BKS | -0.05594 | -8.1% | 0.4550% | 2.4% |  |
| 2020-06-30 | CTRN@2005-05-18 | CTRN | 0.01615 | 27.1% | 0.4374% | 2.3% |  |
| 2020-04-17 | LE@2014-04-07 | LE | 0.02280 | 18.8% | 0.4296% | 2.3% |  |
| 2015-10-09 | SMCI@2007-03-29 | SMCI | -0.02751 | -15.5% | 0.4254% | 2.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.37 | 0.05 | 0.15 |

## Trials

Trials in this window, every evaluation counted: **80,866**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
