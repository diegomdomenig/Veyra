# r2_sh1_svr_level_structural__vol

SH1: minus the persistent off-exchange short ratio net of where the stock trades: -(Q_w ⟂ K), Q_w the volume-weighted logit FINRA short ratio (SV/TV) over w sessions minus its daily median, K = 21-session off-exchange share and log trade size, log price, log 63-session dollar volume, log 63-session volatility; FINRA files and bars through t-1; w = 126; sized by volatility.

Family SH, catalogue idea SH1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.80** |
| Sharpe, gross, unsmoothed | 0.80 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.59 / 0.59 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.81 / 0.81 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 25% / 10% / -9% |
| rank IC (1 session ahead), mean | 0.0011 |
| IC information ratio, annualised | 0.53 |
| IC t-stat (Newey-West, 10 lags) | 1.52 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0011 / 1.52 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.27 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.79 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.34 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.25 |
| Sharpe, net, traded one session later | 0.32 |
| Sharpe, net of the cost model ($100M) | 0.05 |
| annual return, net of 5 bps | 0.50% |
| daily turnover | 3.3% |
| cost-model cost a year | 0.85% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.80% / 0.38% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.80 | 0.89 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.80 | 0.89 |
| residual Sharpe after momentum and reversal | 0.59 | 0.74 |
| Sharpe, gross, returns clipped at ±30% | 0.81 | 0.90 |
| rank IC x 100 | 0.11 | 0.17 |
| IC t-stat | 1.52 | 2.20 |
| P&L t-stat, gross, unsmoothed | 2.27 | 2.55 |
| Sharpe, gross, best-net half-life | 0.79 | 0.84 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.34 | 0.45 |
| best-net half-life | 2 | 5 |
| style R² | 0.22 | 0.25 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.80 | **0.59** | 0.06 | 0.09 | 0.08 |
| unsmoothed (h0) | 0.80 | 0.59 | 0.06 | 0.09 | 0.08 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | 0.01 | -0.09 | -0.05 | 0.11 | -0.09 | 0.15 | -0.35 | 0.12 | 0.08 | -0.13 | 0.04 | 0.06 | 0.06 | 0.08 | 0.22 | -0.12 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.25 | 0.80 | 0.37% | 0.55% | 4.4% |
| 2 | 0.34 | 0.79 | 0.50% | 0.41% | 3.3% |
| 5 | 0.33 | 0.75 | 0.50% | 0.37% | 2.9% |
| 10 | 0.32 | 0.72 | 0.47% | 0.34% | 2.7% |
| 20 | 0.30 | 0.69 | 0.44% | 0.33% | 2.6% |
| 40 | 0.25 | 0.63 | 0.36% | 0.31% | 2.5% |
| 60 | 0.20 | 0.58 | 0.30% | 0.30% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.11 | 0.11 | 0.10 | 0.10 | 0.09 | 0.10 | 0.09 | 0.09 | 0.09 | 0.08 | 0.08 | 0.07 | 0.07 | 0.07 | 0.07 | 0.06 | 0.06 | 0.06 | 0.05 | 0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.49 | 3.59 | 2.67 | 3.59 | 2.67 | 3.55 | 2.81 |
| 2013 | -0.05 | 0.73 | -0.32 | 0.73 | -0.32 | 0.58 | -0.27 |
| 2014 | 0.21 | 2.34 | 1.50 | 2.34 | 1.50 | 2.26 | 1.56 |
| 2015 | -0.00 | 1.46 | 0.65 | 1.46 | 0.65 | 1.42 | 0.75 |
| 2016 | 0.36 | 1.69 | 1.05 | 1.69 | 1.05 | 1.58 | 1.05 |
| 2017 | 0.18 | 2.68 | 1.89 | 2.68 | 1.89 | 2.52 | 1.87 |
| 2018 | -0.45 | -0.35 | -0.96 | -0.35 | -0.96 | -0.36 | -0.86 |
| 2019 | 0.27 | 2.39 | 1.60 | 2.39 | 1.60 | 2.28 | 1.63 |
| 2020 | -0.24 | -1.31 | -1.61 | -1.31 | -1.61 | -1.11 | -1.35 |
| 2021 | 0.38 | 1.09 | 0.63 | 1.09 | 0.63 | 1.08 | 0.71 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.80

- Top 1% of name-days: 25% of the gross P&L (10% of the absolute contributions); top 10 names: -9%.
- Returns clipped at ±30%: gross Sharpe 0.81 (return a year 1.17% against 1.17%).
- Against the market: long side 0.78% a year (Sharpe 0.55), short side 0.39% (Sharpe 0.26; positive = its names lagged the market); long share 67%. Raw: long 8.67%, short -7.49%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 99% | 1.16% | 0.94 | 0.32 |
| mid | -23% | -0.27% | -0.24 | 0.34 |
| high | 24% | 0.28% | 0.44 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CINF@2004-01-02 | CINF | -0.028% | -2.4% | 2517 |
| MTD@2004-01-02 | MTD | -0.027% | -2.3% | 2517 |
| WCN@2004-01-02 | WCN | 0.026% | 2.2% | 2517 |
| RMD@2004-01-02 | RMD | -0.026% | -2.2% | 2517 |
| KAR@2009-12-11 | KAR | 0.026% | 2.2% | 2225 |
| CD@2004-01-02 | CAR | -0.026% | -2.2% | 2517 |
| FDS@2004-01-02 | FDS | -0.025% | -2.2% | 2517 |
| TWP@2004-01-02 | TREX | -0.025% | -2.2% | 2517 |
| MAR@2004-01-02 | MAR | -0.025% | -2.1% | 2517 |
| WAL@2005-06-30 | WAL | 0.025% | 2.1% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00069 | 230.9% | 0.1591% | 1.4% |  |
| 2019-01-07 | LXFT@2013-06-26 | LXFT | 0.00089 | 82.0% | 0.0731% | 0.6% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | -0.00064 | 110.5% | -0.0710% | -0.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00039 | 171.6% | -0.0665% | -0.6% |  |
| 2020-03-19 | ANK@2004-01-02 | ATNI | 0.00104 | 62.9% | 0.0654% | 0.6% |  |
| 2015-11-20 | MENT@2004-01-02 | MENT | -0.00173 | -35.7% | 0.0619% | 0.5% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00031 | 193.5% | -0.0603% | -0.5% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | 0.00067 | -89.9% | -0.0602% | -0.5% | yes |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | 0.00057 | 106.0% | 0.0600% | 0.5% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00051 | 112.2% | -0.0574% | -0.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.06 | 0.14 | 0.26 |

## Trials

Trials in this window, every evaluation counted: **15,556**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
