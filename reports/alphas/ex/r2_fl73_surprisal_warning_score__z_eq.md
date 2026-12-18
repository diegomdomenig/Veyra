# r2_fl73_surprisal_warning_score__z_eq

FL73 surprisal warning score: minus the sum over the firm's warning events (8-K items 4.02, 4.01, 2.04, 2.06, 3.01, 5.04, 5.05; NT 10-K/10-Q; 10-Q/A; late 8-Ks; 5.02 bursts; known by 15:30, member on the known day, same kind within 5 sessions counted once) of 0.5^((t - t0)/h), w_k = -ln(share of member firm-years with an event of kind k over the prior four years), kernel cut at 1,003 sessions (952 for bursts); others 0; equal weights; half-life 126 sessions; z transform (the weights size the bets).

Family FL, catalogue idea FL73; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.64** |
| Sharpe, gross, unsmoothed | 0.64 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.58 / 0.58 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.55 / 0.55 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -80% / 14% / -39% |
| rank IC (1 session ahead), mean | 0.0011 |
| IC information ratio, annualised | 0.69 |
| IC t-stat (Newey-West, 10 lags) | 2.14 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 24% |
| event IC (scored names only), mean / t-stat | 0.0029 / 4.73 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.86 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.64 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.13 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.13 |
| Sharpe, net, traded one session later | 0.08 |
| Sharpe, net of the cost model ($100M) | -0.43 |
| annual return, net of 5 bps | 0.16% |
| daily turnover | 3.0% |
| cost-model cost a year | 1.08% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.25% / 0.47% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.64 | 0.42 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.64 | 0.42 |
| residual Sharpe after momentum and reversal | 0.58 | 0.55 |
| Sharpe, gross, returns clipped at ±30% | 0.55 | 0.35 |
| rank IC x 100 | 0.11 | 0.16 |
| IC t-stat | 2.14 | 2.87 |
| P&L t-stat, gross, unsmoothed | 1.86 | 1.23 |
| Sharpe, gross, best-net half-life | 0.64 | 0.42 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.13 | -0.01 |
| best-net half-life | 0 | 0 |
| style R² | 0.21 | 0.33 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.64 | **0.58** | 0.09 | -0.01 | 0.12 |
| unsmoothed (h0) | 0.64 | 0.58 | 0.09 | -0.01 | 0.12 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | 0.00 | 0.11 | 0.09 | -0.07 | -0.08 | 0.33 | 0.04 | 0.25 | 0.07 | -0.14 | -0.22 | -0.19 | -0.28 | 0.13 | 0.21 | 0.24 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.13 | 0.64 | 0.16% | 0.38% | 3.0% |
| 2 | 0.13 | 0.59 | 0.15% | 0.33% | 2.6% |
| 5 | 0.12 | 0.57 | 0.15% | 0.31% | 2.4% |
| 10 | 0.13 | 0.56 | 0.16% | 0.29% | 2.3% |
| 20 | 0.13 | 0.55 | 0.16% | 0.28% | 2.2% |
| 40 | 0.10 | 0.51 | 0.13% | 0.26% | 2.1% |
| 60 | 0.08 | 0.48 | 0.11% | 0.26% | 2.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.11 | 0.11 | 0.11 | 0.11 | 0.10 | 0.11 | 0.11 | 0.11 | 0.10 | 0.10 | 0.11 | 0.11 | 0.11 | 0.11 | 0.12 | 0.13 | 0.13 | 0.13 | 0.13 | 0.13 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.03 | 0.10 | -0.49 | 0.10 | -0.49 | 0.10 | -0.49 |
| 2013 | -0.15 | 0.40 | -0.20 | 0.40 | -0.20 | 0.40 | -0.20 |
| 2014 | -0.11 | 0.40 | -0.15 | 0.40 | -0.15 | 0.40 | -0.15 |
| 2015 | 0.17 | 1.07 | 0.54 | 1.07 | 0.54 | 1.07 | 0.54 |
| 2016 | -0.05 | -0.03 | -0.58 | -0.03 | -0.58 | -0.03 | -0.58 |
| 2017 | 0.23 | 2.27 | 1.71 | 2.27 | 1.71 | 2.27 | 1.71 |
| 2018 | 0.46 | 1.61 | 1.08 | 1.61 | 1.08 | 1.61 | 1.08 |
| 2019 | 0.15 | 0.52 | 0.04 | 0.52 | 0.04 | 0.52 | 0.04 |
| 2020 | 0.31 | 0.73 | 0.28 | 0.73 | 0.28 | 0.73 | 0.28 |
| 2021 | 0.14 | -0.29 | -0.71 | -0.29 | -0.71 | -0.29 | -0.71 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.64

- Top 1% of name-days: -80% of the gross P&L (14% of the absolute contributions); top 10 names: -39%.
- Returns clipped at ±30%: gross Sharpe 0.55 (return a year 0.65% against 0.79%).
- Against the market: long side 0.25% a year (Sharpe 0.45), short side 0.47% (Sharpe 0.48; positive = its names lagged the market); long share 35%. Raw: long 8.13%, short -7.34%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 107% | 0.85% | 1.11 | 0.34 |
| mid | -5% | -0.04% | -0.05 | 0.33 |
| high | -2% | -0.02% | -0.03 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RUBI@2014-04-02 | MGNI | -0.047% | -5.9% | 944 |
| RCII@2004-01-02 | RCII | -0.041% | -5.2% | 2517 |
| MU@2004-01-02 | MU | -0.039% | -4.9% | 2517 |
| HIBB@2004-01-02 | HIBB | -0.038% | -4.8% | 2517 |
| LL@2007-11-09 | LL | -0.038% | -4.7% | 2075 |
| CSC@2004-01-02 |  | -0.038% | -4.7% | 1340 |
| BE@2018-07-25 | BE | -0.037% | -4.7% | 547 |
| ADPT@2014-06-25 | ADPT | 0.037% | 4.7% | 442 |
| SPWRA@2008-09-30 | SPWR | -0.035% | -4.4% | 2331 |
| IMMU@2004-01-02 |  | -0.034% | -4.3% | 926 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | CVM@2004-01-02 | CVM | -0.00229 | 72.5% | -0.1661% | -2.1% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00058 | 281.1% | 0.1618% | 2.0% |  |
| 2019-09-16 | ALDR@2014-05-08 | ALDR | -0.00189 | 83.9% | -0.1583% | -2.0% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00067 | 230.9% | -0.1556% | -2.0% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00052 | 295.4% | 0.1549% | 2.0% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.00147 | 98.0% | -0.1439% | -1.8% |  |
| 2021-01-29 | NVAX@2004-01-02 | NVAX | -0.00220 | 64.9% | -0.1427% | -1.8% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00070 | 199.7% | 0.1407% | 1.8% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00145 | -92.8% | 0.1349% | 1.7% | yes |
| 2017-10-30 | CAND@2004-01-02 | ICON | -0.00216 | -62.3% | 0.1347% | 1.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.37 | -0.08 | 0.07 |

## Trials

Trials in this window, every evaluation counted: **62,330**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
