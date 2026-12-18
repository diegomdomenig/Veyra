# r2_al32_trial_ph3_start__h252

AL32: new Phase 3 (incl. Phase 2/3) programmes from lead-sponsor interventional trial registrations (first posting, known the session after); registrations of one company within 10 sessions count once; E_drug (company level) scores 0 without a live programme; x = 1 / (1 + n), held 252 sessions (a pipeline state rather than an event?).

Family AL, catalogue idea AL32; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.32** |
| Sharpe, gross, unsmoothed | 0.32 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.35 / 0.35 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.50 / 0.50 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 177% / 13% / 194% |
| rank IC (1 session ahead), mean | 0.0033 |
| IC information ratio, annualised | 0.63 |
| IC t-stat (Newey-West, 10 lags) | 2.00 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 72% |
| event IC (scored names only), mean / t-stat | -0.0059 / -1.32 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.04 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.32 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.18 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.18 |
| Sharpe, net, traded one session later | 0.15 |
| Sharpe, net of the cost model ($100M) | -0.27 |
| annual return, net of 5 bps | 0.92% |
| daily turnover | 3.8% |
| cost-model cost a year | 2.79% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.08% / -0.40% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 9% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.32 | 0.27 |
| best-gross half-life | 0 | 20 |
| Sharpe, gross, unsmoothed | 0.32 | 0.26 |
| residual Sharpe after momentum and reversal | 0.35 | 0.36 |
| Sharpe, gross, returns clipped at ±30% | 0.50 | 0.50 |
| rank IC x 100 | 0.33 | 0.60 |
| IC t-stat | 2.00 | 2.86 |
| P&L t-stat, gross, unsmoothed | 1.04 | 0.83 |
| Sharpe, gross, best-net half-life | 0.32 | 0.27 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.18 | 0.16 |
| best-net half-life | 0 | 20 |
| style R² | 0.02 | 0.12 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.32 | **0.35** | -0.03 | -0.05 | 0.00 |
| unsmoothed (h0) | 0.32 | 0.35 | -0.03 | -0.05 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | 0.01 | 0.01 | 0.01 | 0.01 | 0.02 | -0.03 | 0.08 | 0.03 | -0.05 | -0.05 | -0.04 | 0.01 | -0.07 | 0.03 | 0.02 | 0.26 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.18 | 0.32 | 0.92% | 0.47% | 3.8% |
| 2 | 0.16 | 0.28 | 0.81% | 0.42% | 3.3% |
| 5 | 0.16 | 0.29 | 0.85% | 0.40% | 3.2% |
| 10 | 0.17 | 0.29 | 0.90% | 0.39% | 3.1% |
| 20 | 0.17 | 0.29 | 0.90% | 0.39% | 3.1% |
| 40 | 0.15 | 0.27 | 0.77% | 0.38% | 3.0% |
| 60 | 0.14 | 0.26 | 0.73% | 0.38% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.33 | 0.32 | 0.32 | 0.34 | 0.33 | 0.30 | 0.33 | 0.34 | 0.32 | 0.34 | 0.34 | 0.34 | 0.36 | 0.39 | 0.40 | 0.39 | 0.39 | 0.37 | 0.39 | 0.41 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.29 | 0.64 | 0.50 | 0.64 | 0.50 | 0.64 | 0.50 |
| 2013 | 1.22 | 1.66 | 1.52 | 1.66 | 1.52 | 1.66 | 1.52 |
| 2014 | 0.90 | 0.31 | 0.17 | 0.31 | 0.17 | 0.31 | 0.17 |
| 2015 | 0.34 | 1.46 | 1.31 | 1.46 | 1.31 | 1.46 | 1.31 |
| 2016 | -0.27 | -0.71 | -0.87 | -0.71 | -0.87 | -0.71 | -0.87 |
| 2017 | -0.82 | -1.54 | -1.69 | -1.54 | -1.69 | -1.54 | -1.69 |
| 2018 | 0.70 | 1.44 | 1.28 | 1.44 | 1.28 | 1.44 | 1.28 |
| 2019 | -0.10 | -0.40 | -0.54 | -0.40 | -0.54 | -0.40 | -0.54 |
| 2020 | -0.08 | 0.01 | -0.11 | 0.01 | -0.11 | 0.01 | -0.11 |
| 2021 | 1.11 | 0.27 | 0.15 | 0.27 | 0.15 | 0.27 | 0.15 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.32

- Top 1% of name-days: 177% of the gross P&L (13% of the absolute contributions); top 10 names: 194%.
- Returns clipped at ±30%: gross Sharpe 0.50 (return a year 2.19% against 1.65%).
- Against the market: long side 2.08% a year (Sharpe 0.22), short side -0.40% (Sharpe -0.05; positive = its names lagged the market); long share 124%. Raw: long 9.91%, short -8.27%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -2% | -0.03% | -0.01 | 0.29 |
| mid | 1% | 0.02% | 0.01 | 0.34 |
| high | 100% | 1.65% | 0.67 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PCYC@2004-01-02 |  | 0.494% | 30.0% | 857 |
| ESPR@2013-06-26 | ESPR | 0.377% | 22.9% | 1762 |
| NVAX@2004-01-02 | NVAX | 0.346% | 21.0% | 985 |
| REGN@2004-01-02 | REGN | 0.307% | 18.7% | 2517 |
| ARIA@2004-01-02 |  | 0.296% | 18.0% | 1257 |
| ISIS@2004-01-02 | IONS | 0.283% | 17.2% | 2517 |
| TSRO@2012-06-28 |  | 0.283% | 17.2% | 1407 |
| AERI@2013-10-25 | AERI | 0.275% | 16.7% | 1723 |
| MGNX@2013-10-10 | MGNX | 0.267% | 16.2% | 1742 |
| BSX@2004-01-02 | BSX | 0.265% | 16.1% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.01451 | 230.9% | 3.3498% | 20.4% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00873 | 295.4% | -2.5794% | -15.7% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | 0.02006 | 97.6% | 1.9587% | 11.9% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00947 | 199.7% | -1.8908% | -11.5% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00644 | 281.1% | -1.8098% | -11.0% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.01262 | 130.0% | 1.6406% | 10.0% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.01246 | 121.7% | 1.5157% | 9.2% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | 0.01891 | 76.3% | 1.4437% | 8.8% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | 0.01392 | 86.9% | 1.2091% | 7.4% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | 0.01154 | 101.1% | 1.1669% | 7.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.02 | 0.44 | 0.02 |

## Trials

Trials in this window, every evaluation counted: **34,484**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
