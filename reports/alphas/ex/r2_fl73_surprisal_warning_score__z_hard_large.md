# r2_fl73_surprisal_warning_score__z_hard_large

FL73 surprisal warning score: minus the sum over the firm's warning events (post hoc hard set: 8-K items 4.02, 4.01, 3.01; NT 10-K/10-Q; known by 15:30, member on the known day, same kind within 5 sessions counted once) of w_k x 0.5^((t - t0)/h), w_k = -ln(share of member firm-years with an event of kind k over the prior four years), kernel cut at 1,003 sessions (952 for bursts); others 0; half-life 126 sessions; z transform (the weights size the bets); the more liquid half only (ranks 1-1,000 by 63-session dollar volume through t-1; others neutral).

Family FL, catalogue idea FL73; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.84** |
| Sharpe, gross, unsmoothed | 0.84 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.85 / 0.85 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.79 / 0.79 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -44% / 26% / -28% |
| rank IC (1 session ahead), mean | 0.0020 |
| IC information ratio, annualised | 0.51 |
| IC t-stat (Newey-West, 10 lags) | 1.67 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 86% |
| event IC (scored names only), mean / t-stat | 0.0032 / 2.05 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.66 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.73 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.48 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.47 |
| Sharpe, net, traded one session later | 0.48 |
| Sharpe, net of the cost model ($100M) | 0.36 |
| annual return, net of 5 bps | 1.08% |
| daily turnover | 2.3% |
| cost-model cost a year | 0.57% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.19% / 1.40% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.84.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.84 | 0.63 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.84 | 0.63 |
| residual Sharpe after momentum and reversal | 0.85 | 0.73 |
| Sharpe, gross, returns clipped at ±30% | 0.79 | 0.63 |
| rank IC x 100 | 0.20 | 0.39 |
| IC t-stat | 1.67 | 2.42 |
| P&L t-stat, gross, unsmoothed | 2.66 | 1.94 |
| Sharpe, gross, best-net half-life | 0.73 | 0.58 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.48 | 0.41 |
| best-net half-life | 60 | 60 |
| style R² | 0.05 | 0.28 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.84 | **0.85** | 0.05 | -0.03 | 0.01 |
| unsmoothed (h0) | 0.84 | 0.85 | 0.05 | -0.03 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.02 | 0.00 | 0.06 | -0.08 | -0.08 | 0.13 | 0.06 | 0.08 | 0.07 | -0.07 | -0.10 | -0.12 | -0.08 | 0.00 | 0.05 | 0.61 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.47 | 0.84 | 1.20% | 0.69% | 5.5% |
| 2 | 0.47 | 0.77 | 1.19% | 0.51% | 4.1% |
| 5 | 0.45 | 0.73 | 1.13% | 0.44% | 3.5% |
| 10 | 0.46 | 0.73 | 1.14% | 0.39% | 3.1% |
| 20 | 0.47 | 0.72 | 1.13% | 0.34% | 2.7% |
| 40 | 0.48 | 0.72 | 1.10% | 0.31% | 2.5% |
| 60 | 0.48 | 0.73 | 1.08% | 0.30% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.20 | 0.20 | 0.20 | 0.18 | 0.16 | 0.17 | 0.19 | 0.19 | 0.22 | 0.22 | 0.23 | 0.22 | 0.23 | 0.25 | 0.24 | 0.25 | 0.24 | 0.23 | 0.22 | 0.23 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.03 | 2.46 | 2.02 | 2.46 | 2.02 | 1.76 | 1.49 |
| 2013 | -0.12 | -0.97 | -1.41 | -0.97 | -1.41 | -1.31 | -1.59 |
| 2014 | 0.41 | 0.55 | 0.19 | 0.55 | 0.19 | 0.75 | 0.52 |
| 2015 | 0.06 | -0.95 | -1.38 | -0.95 | -1.38 | -0.92 | -1.18 |
| 2016 | -0.14 | 1.82 | 1.42 | 1.82 | 1.42 | 1.55 | 1.30 |
| 2017 | 0.60 | 0.74 | 0.27 | 0.74 | 0.27 | 0.50 | 0.23 |
| 2018 | 0.18 | 2.27 | 1.89 | 2.27 | 1.89 | 2.71 | 2.48 |
| 2019 | 0.46 | 1.20 | 0.76 | 1.20 | 0.76 | 0.19 | -0.08 |
| 2020 | 1.01 | 1.82 | 1.52 | 1.82 | 1.52 | 1.69 | 1.46 |
| 2021 | -0.46 | -0.29 | -0.56 | -0.29 | -0.56 | -0.05 | -0.25 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.84

- Top 1% of name-days: -44% of the gross P&L (26% of the absolute contributions); top 10 names: -28%.
- Returns clipped at ±30%: gross Sharpe 0.79 (return a year 1.93% against 2.14%).
- Against the market: long side 0.28% a year (Sharpe 0.13), short side 1.38% (Sharpe 0.45; positive = its names lagged the market); long share 17%. Raw: long 8.16%, short -6.02%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 0% | 0.00% | n/a | 0.00 |
| mid | 26% | 0.55% | 0.31 | 0.37 |
| high | 74% | 1.59% | 0.74 | 0.63 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.237% | -11.1% | 2517 |
| SOLR@2008-07-24 |  | 0.158% | 7.4% | 390 |
| MRVL@2004-01-02 | MRVL | -0.152% | -7.1% | 2517 |
| CSC@2004-01-02 |  | -0.146% | -6.8% | 1340 |
| WTW@2004-01-02 | WW | 0.125% | 5.9% | 1676 |
| HTZ@2006-11-16 | HTZ | 0.124% | 5.8% | 2096 |
| ERI@2014-09-22 | CZR | -0.118% | -5.5% | 877 |
| SAVE@2011-05-26 | SAVE | -0.117% | -5.5% | 2121 |
| IPOA@2017-09-29 | SPCE | -0.116% | -5.4% | 518 |
| NVAX@2004-01-02 | NVAX | -0.113% | -5.3% | 906 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | FLR@2004-01-02 | FLR | -0.00916 | 76.2% | -0.6974% | -3.3% |  |
| 2021-01-29 | NVAX@2004-01-02 | NVAX | -0.01040 | 64.9% | -0.6748% | -3.2% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00696 | -92.8% | 0.6457% | 3.0% | yes |
| 2014-10-16 | SOLR@2008-07-24 |  | -0.01136 | -55.0% | 0.6250% | 2.9% |  |
| 2016-03-15 | VRX@2004-01-02 | VRX | -0.01094 | -51.5% | 0.5632% | 2.6% |  |
| 2016-02-01 | IMA@2004-01-02 | ALR | -0.01210 | 45.5% | -0.5498% | -2.6% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00177 | 295.4% | 0.5243% | 2.5% |  |
| 2016-05-25 | CSC@2004-01-02 | CSC | -0.01183 | 42.1% | -0.4977% | -2.3% |  |
| 2017-05-22 | PBYI@2012-10-19 | PBYI | -0.01218 | 39.2% | -0.4769% | -2.2% |  |
| 2021-01-27 | SRNE@2013-10-25 | SRNE | -0.01024 | 46.2% | -0.4727% | -2.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| nan | -0.00 | 0.08 |

## Trials

Trials in this window, every evaluation counted: **63,933**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
