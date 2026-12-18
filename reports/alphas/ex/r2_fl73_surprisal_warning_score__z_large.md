# r2_fl73_surprisal_warning_score__z_large

FL73 surprisal warning score: minus the sum over the firm's warning events (8-K items 4.02, 4.01, 2.04, 2.06, 3.01, 5.04, 5.05; NT 10-K/10-Q; 10-Q/A; late 8-Ks; 5.02 bursts; known by 15:30, member on the known day, same kind within 5 sessions counted once) of w_k x 0.5^((t - t0)/h), w_k = -ln(share of member firm-years with an event of kind k over the prior four years), kernel cut at 1,003 sessions (952 for bursts); others 0; half-life 126 sessions; z transform (the weights size the bets); the more liquid half only (ranks 1-1,000 by 63-session dollar volume through t-1; others neutral).

Family FL, catalogue idea FL73; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.30** |
| Sharpe, gross, unsmoothed | 0.30 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.24 / 0.24 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.32 / 0.32 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -80% / 15% / -76% |
| rank IC (1 session ahead), mean | 0.0011 |
| IC information ratio, annualised | 0.47 |
| IC t-stat (Newey-West, 10 lags) | 1.49 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 21% |
| event IC (scored names only), mean / t-stat | 0.0019 / 2.57 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.92 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.30 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.16 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.16 |
| Sharpe, net, traded one session later | -0.22 |
| Sharpe, net of the cost model ($100M) | -0.43 |
| annual return, net of 5 bps | -0.26% |
| daily turnover | 4.1% |
| cost-model cost a year | 0.96% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.27% / 0.61% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.30 | 0.12 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.30 | 0.12 |
| residual Sharpe after momentum and reversal | 0.24 | 0.21 |
| Sharpe, gross, returns clipped at ±30% | 0.32 | 0.15 |
| rank IC x 100 | 0.11 | 0.16 |
| IC t-stat | 1.49 | 1.76 |
| P&L t-stat, gross, unsmoothed | 0.92 | 0.38 |
| Sharpe, gross, best-net half-life | 0.30 | 0.12 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.16 | -0.25 |
| best-net half-life | 0 | 0 |
| style R² | 0.13 | 0.28 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.30 | **0.24** | 0.08 | -0.01 | 0.05 |
| unsmoothed (h0) | 0.30 | 0.24 | 0.08 | -0.01 | 0.05 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | 0.04 | 0.05 | 0.07 | -0.08 | -0.11 | 0.22 | 0.02 | 0.20 | 0.08 | -0.11 | -0.14 | -0.14 | -0.17 | 0.08 | 0.13 | -0.09 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.16 | 0.30 | -0.26% | 0.52% | 4.1% |
| 2 | -0.16 | 0.23 | -0.26% | 0.40% | 3.1% |
| 5 | -0.18 | 0.18 | -0.30% | 0.35% | 2.8% |
| 10 | -0.20 | 0.15 | -0.32% | 0.32% | 2.5% |
| 20 | -0.20 | 0.14 | -0.31% | 0.29% | 2.3% |
| 40 | -0.19 | 0.14 | -0.29% | 0.27% | 2.1% |
| 60 | -0.18 | 0.14 | -0.29% | 0.26% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.11 | 0.10 | 0.10 | 0.11 | 0.10 | 0.10 | 0.11 | 0.10 | 0.11 | 0.11 | 0.11 | 0.11 | 0.12 | 0.12 | 0.13 | 0.14 | 0.13 | 0.14 | 0.14 | 0.15 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.15 | 1.19 | 0.73 | 1.19 | 0.73 | 1.19 | 0.73 |
| 2013 | -0.45 | -2.32 | -2.89 | -2.32 | -2.89 | -2.32 | -2.89 |
| 2014 | 0.08 | 0.33 | -0.16 | 0.33 | -0.16 | 0.33 | -0.16 |
| 2015 | 0.00 | -0.04 | -0.64 | -0.04 | -0.64 | -0.04 | -0.64 |
| 2016 | -0.19 | 0.75 | 0.22 | 0.75 | 0.22 | 0.75 | 0.22 |
| 2017 | 0.39 | 0.71 | 0.12 | 0.71 | 0.12 | 0.71 | 0.12 |
| 2018 | 0.19 | 0.65 | 0.13 | 0.65 | 0.13 | 0.65 | 0.13 |
| 2019 | 0.34 | 1.05 | 0.57 | 1.05 | 0.57 | 1.05 | 0.57 |
| 2020 | 0.37 | 0.79 | 0.40 | 0.79 | 0.40 | 0.79 | 0.40 |
| 2021 | 0.23 | -0.30 | -0.62 | -0.30 | -0.62 | -0.30 | -0.62 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.30

- Top 1% of name-days: -80% of the gross P&L (15% of the absolute contributions); top 10 names: -76%.
- Returns clipped at ±30%: gross Sharpe 0.32 (return a year 0.50% against 0.50%).
- Against the market: long side -0.27% a year (Sharpe -0.16), short side 0.61% (Sharpe 0.31; positive = its names lagged the market); long share -78%. Raw: long 7.61%, short -7.11%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 0% | 0.00% | n/a | 0.00 |
| mid | 49% | 0.25% | 0.24 | 0.33 |
| high | 51% | 0.26% | 0.18 | 0.67 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.154% | -30.7% | 2249 |
| CSC@2004-01-02 |  | -0.086% | -17.1% | 1340 |
| MU@2004-01-02 | MU | -0.078% | -15.5% | 2517 |
| TSLA@2010-06-29 | TSLA | -0.076% | -15.1% | 2517 |
| SM@2004-01-02 | SM | 0.068% | 13.4% | 2281 |
| SOLR@2008-07-24 |  | 0.066% | 13.1% | 390 |
| BSX@2004-01-02 | BSX | -0.060% | -11.9% | 2517 |
| EXPE@2005-08-09 | EXPE | -0.060% | -11.9% | 2517 |
| MDV@2006-03-15 |  | -0.059% | -11.8% | 1196 |
| CLF@2004-01-02 | CLF | 0.057% | 11.4% | 2219 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.00362 | 134.8% | -0.4875% | -9.7% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00142 | 295.4% | 0.4186% | 8.3% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00197 | 199.7% | 0.3936% | 7.8% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00376 | -92.8% | 0.3491% | 7.0% | yes |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00363 | 92.7% | -0.3363% | -6.7% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00315 | 103.9% | -0.3271% | -6.5% |  |
| 2021-01-29 | NVAX@2004-01-02 | NVAX | -0.00489 | 64.9% | -0.3173% | -6.3% |  |
| 2020-03-19 | FLR@2004-01-02 | FLR | -0.00378 | 76.2% | -0.2880% | -5.7% |  |
| 2014-10-16 | SOLR@2008-07-24 |  | -0.00495 | -55.0% | 0.2723% | 5.4% |  |
| 2021-01-29 | GME@2004-01-02 | GME | -0.00364 | 67.9% | -0.2471% | -4.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| nan | -0.02 | 0.01 |

## Trials

Trials in this window, every evaluation counted: **62,848**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
