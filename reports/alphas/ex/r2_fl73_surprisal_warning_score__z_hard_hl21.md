# r2_fl73_surprisal_warning_score__z_hard_hl21

FL73 surprisal warning score: minus the sum over the firm's warning events (post hoc hard set: 8-K items 4.02, 4.01, 3.01; NT 10-K/10-Q; known by 15:30, member on the known day, same kind within 5 sessions counted once) of w_k x 0.5^((t - t0)/h), w_k = -ln(share of member firm-years with an event of kind k over the prior four years), kernel cut at 1,003 sessions (952 for bursts); others 0; half-life 21 sessions (short-hold reading); z transform (the weights size the bets).

Family FL, catalogue idea FL73; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.12** |
| Sharpe, gross, unsmoothed | 1.12 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.11 / 1.11 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.14 / 1.14 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -49% / 37% / -20% |
| rank IC (1 session ahead), mean | -0.0032 |
| IC information ratio, annualised | -0.61 |
| IC t-stat (Newey-West, 10 lags) | -1.98 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 89% |
| event IC (scored names only), mean / t-stat | 0.0028 / 2.06 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.64 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 1.08 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.82 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.74 |
| Sharpe, net, traded one session later | 0.81 |
| Sharpe, net of the cost model ($100M) | 0.42 |
| annual return, net of 5 bps | 2.19% |
| daily turnover | 3.5% |
| cost-model cost a year | 1.50% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.10% / 2.58% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.82.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.12 | 1.00 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.12 | 1.00 |
| residual Sharpe after momentum and reversal | 1.11 | 1.05 |
| Sharpe, gross, returns clipped at ±30% | 1.14 | 1.05 |
| rank IC x 100 | -0.32 | 0.12 |
| IC t-stat | -1.98 | 0.97 |
| P&L t-stat, gross, unsmoothed | 3.64 | 3.09 |
| Sharpe, gross, best-net half-life | 1.08 | 1.00 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.82 | 0.72 |
| best-net half-life | 20 | 0 |
| style R² | 0.05 | 0.16 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.12 | **1.11** | 0.03 | -0.00 | 0.00 |
| unsmoothed (h0) | 1.12 | 1.11 | 0.03 | -0.00 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | 0.00 | -0.06 | 0.07 | -0.02 | -0.13 | 0.07 | 0.07 | 0.03 | 0.05 | -0.04 | -0.05 | -0.08 | -0.03 | -0.02 | 0.05 | 0.94 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.74 | 1.12 | 2.21% | 0.86% | 6.8% |
| 2 | 0.75 | 1.07 | 2.19% | 0.68% | 5.4% |
| 5 | 0.76 | 1.06 | 2.21% | 0.60% | 4.7% |
| 10 | 0.80 | 1.08 | 2.27% | 0.52% | 4.1% |
| 20 | 0.82 | 1.08 | 2.19% | 0.44% | 3.5% |
| 40 | 0.74 | 1.00 | 1.83% | 0.38% | 3.0% |
| 60 | 0.68 | 0.94 | 1.59% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.32 | -0.36 | -0.38 | -0.39 | -0.37 | -0.34 | -0.35 | -0.29 | -0.28 | -0.28 | -0.31 | -0.33 | -0.32 | -0.29 | -0.28 | -0.22 | -0.24 | -0.23 | -0.21 | -0.18 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.31 | 1.06 | 0.62 | 1.06 | 0.62 | 0.48 | 0.16 |
| 2013 | -0.38 | 2.11 | 1.62 | 2.11 | 1.62 | 1.32 | 0.98 |
| 2014 | -0.61 | 1.71 | 1.24 | 1.71 | 1.24 | 1.73 | 1.38 |
| 2015 | -0.14 | 0.68 | 0.25 | 0.68 | 0.25 | 0.67 | 0.38 |
| 2016 | 0.38 | 1.24 | 0.86 | 1.24 | 0.86 | 1.07 | 0.79 |
| 2017 | -0.50 | 2.36 | 1.96 | 2.36 | 1.96 | 2.26 | 1.99 |
| 2018 | 0.19 | 2.25 | 1.81 | 2.25 | 1.81 | 2.97 | 2.69 |
| 2019 | -0.26 | 2.79 | 2.32 | 2.79 | 2.32 | 1.69 | 1.40 |
| 2020 | -0.20 | 0.61 | 0.33 | 0.61 | 0.33 | 0.95 | 0.74 |
| 2021 | -1.38 | -1.04 | -1.29 | -1.04 | -1.29 | -0.79 | -0.98 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.12

- Top 1% of name-days: -49% of the gross P&L (37% of the absolute contributions); top 10 names: -20%.
- Returns clipped at ±30%: gross Sharpe 1.14 (return a year 3.22% against 3.32%).
- Against the market: long side -0.00% a year (Sharpe -0.00), short side 2.59% (Sharpe 0.81; positive = its names lagged the market); long share -0%. Raw: long 7.88%, short -4.56%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 64% | 2.13% | 1.09 | 0.41 |
| mid | 27% | 0.88% | 0.48 | 0.33 |
| high | 9% | 0.30% | 0.19 | 0.26 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BE@2018-07-25 | BE | -0.196% | -5.9% | 547 |
| MARA@2014-07-28 | MARA | -0.178% | -5.4% | 251 |
| IPOA@2017-09-29 | SPCE | -0.147% | -4.4% | 545 |
| CVM@2004-01-02 | CVM | -0.144% | -4.3% | 588 |
| APPY@2007-08-28 | RIOT | 0.143% | 4.3% | 439 |
| PUMP@2017-03-17 | PUMP | 0.143% | 4.3% | 525 |
| NVAX@2004-01-02 | NVAX | -0.140% | -4.2% | 985 |
| CWEI@2004-01-02 |  | -0.139% | -4.2% | 1340 |
| TWGP@2004-10-21 | TWGP | 0.139% | 4.2% | 462 |
| DXPE@2004-01-02 | DXPE | -0.134% | -4.0% | 2161 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-11-02 | CD@2004-01-02 | CAR | -0.01107 | 108.3% | -1.1992% | -3.6% |  |
| 2021-01-27 | CVM@2004-01-02 | CVM | -0.01150 | 72.5% | -0.8340% | -2.5% |  |
| 2017-09-26 | AXON@2015-06-11 | AXON | -0.01087 | -73.9% | 0.8031% | 2.4% |  |
| 2012-05-31 | END@2004-06-15 | END | -0.01014 | 70.5% | -0.7150% | -2.2% |  |
| 2020-03-19 | FLR@2004-01-02 | FLR | -0.00896 | 76.2% | -0.6828% | -2.1% |  |
| 2021-01-29 | NVAX@2004-01-02 | NVAX | -0.01014 | 64.9% | -0.6578% | -2.0% |  |
| 2014-10-16 | SOLR@2008-07-24 |  | -0.01143 | -55.0% | 0.6286% | 1.9% |  |
| 2020-10-01 | AVM@2004-01-02 | AMAG | -0.01358 | 45.2% | -0.6140% | -1.9% |  |
| 2017-10-30 | CAND@2004-01-02 | ICON | -0.00871 | -62.3% | 0.5427% | 1.6% |  |
| 2021-02-08 | MARA@2014-07-28 | MARA | -0.01277 | 42.4% | -0.5415% | -1.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.09 | -0.29 | -0.30 |

## Trials

Trials in this window, every evaluation counted: **64,920**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
