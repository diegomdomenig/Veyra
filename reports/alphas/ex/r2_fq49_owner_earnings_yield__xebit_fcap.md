# r2_fq49_owner_earnings_yield__xebit_fcap

Rank of the full-capex yield (__fcap) less its fit on the rank of EBIT / EV.

Family FU-Q, catalogue idea FQ49; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.35** |
| Sharpe, gross, unsmoothed | 0.35 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.58 / 0.58 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.40 / 0.40 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -55% / 12% / -11% |
| rank IC (1 session ahead), mean | 0.0035 |
| IC information ratio, annualised | 0.96 |
| IC t-stat (Newey-West, 10 lags) | 2.89 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0035 / 2.89 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.04 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.35 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.05 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.05 |
| Sharpe, net, traded one session later | -0.06 |
| Sharpe, net of the cost model ($100M) | -0.32 |
| annual return, net of 5 bps | 0.13% |
| daily turnover | 3.7% |
| cost-model cost a year | 1.40% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.42% / 0.44% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 71% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.35 | 0.37 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.35 | 0.37 |
| residual Sharpe after momentum and reversal | 0.58 | 0.54 |
| Sharpe, gross, returns clipped at ±30% | 0.40 | 0.45 |
| rank IC x 100 | 0.35 | 0.52 |
| IC t-stat | 2.89 | 3.63 |
| P&L t-stat, gross, unsmoothed | 1.04 | 1.10 |
| Sharpe, gross, best-net half-life | 0.35 | 0.37 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.05 | 0.15 |
| best-net half-life | 0 | 0 |
| style R² | 0.60 | 0.62 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.35 | **0.58** | -0.23 | -0.01 | 0.19 |
| unsmoothed (h0) | 0.35 | 0.58 | -0.23 | -0.01 | 0.19 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | 0.02 | -0.40 | -0.02 | 0.06 | -0.20 | -0.42 | 0.00 | -0.50 | 0.12 | 0.36 | 0.37 | 0.56 | 0.40 | -0.35 | 0.60 | -0.01 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.05 | 0.35 | 0.13% | 0.47% | 3.7% |
| 2 | -0.03 | 0.21 | -0.08% | 0.35% | 2.8% |
| 5 | -0.11 | 0.12 | -0.27% | 0.32% | 2.6% |
| 10 | -0.16 | 0.07 | -0.40% | 0.31% | 2.4% |
| 20 | -0.21 | 0.02 | -0.50% | 0.29% | 2.3% |
| 40 | -0.25 | -0.03 | -0.61% | 0.28% | 2.3% |
| 60 | -0.26 | -0.05 | -0.64% | 0.28% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.35 | 0.30 | 0.26 | 0.25 | 0.24 | 0.23 | 0.21 | 0.20 | 0.19 | 0.19 | 0.19 | 0.18 | 0.18 | 0.18 | 0.18 | 0.17 | 0.16 | 0.17 | 0.16 | 0.16 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.55 | 1.25 | 0.67 | 1.25 | 0.67 | 1.25 | 0.67 |
| 2013 | 0.82 | 2.38 | 1.87 | 2.38 | 1.87 | 2.38 | 1.87 |
| 2014 | 0.81 | 0.85 | 0.45 | 0.85 | 0.45 | 0.85 | 0.45 |
| 2015 | 0.21 | 0.30 | -0.06 | 0.30 | -0.06 | 0.30 | -0.06 |
| 2016 | 1.03 | 2.42 | 2.10 | 2.42 | 2.10 | 2.42 | 2.10 |
| 2017 | 0.09 | -1.44 | -1.80 | -1.44 | -1.80 | -1.44 | -1.80 |
| 2018 | 0.15 | 0.17 | -0.20 | 0.17 | -0.20 | 0.17 | -0.20 |
| 2019 | -0.31 | -1.06 | -1.42 | -1.06 | -1.42 | -1.06 | -1.42 |
| 2020 | -1.00 | -1.57 | -1.77 | -1.57 | -1.77 | -1.57 | -1.77 |
| 2021 | 1.11 | 2.07 | 1.87 | 2.07 | 1.87 | 2.07 | 1.87 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.35

- Top 1% of name-days: -55% of the gross P&L (12% of the absolute contributions); top 10 names: -11%.
- Returns clipped at ±30%: gross Sharpe 0.40 (return a year 0.97% against 0.85%).
- Against the market: long side 0.42% a year (Sharpe 0.26), short side 0.44% (Sharpe 0.27; positive = its names lagged the market); long share 49%. Raw: long 8.30%, short -7.45%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 71% | 0.60% | 0.49 | 0.36 |
| mid | -5% | -0.04% | -0.03 | 0.33 |
| high | 34% | 0.29% | 0.33 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ABFS@2004-01-02 | ARCB | 0.056% | 6.6% | 2517 |
| BOOT@2014-10-30 | BOOT | -0.052% | -6.1% | 1471 |
| MNK@2013-07-01 | MNK | -0.051% | -6.0% | 1302 |
| CDIS@2004-01-02 | HLX | 0.049% | 5.8% | 1968 |
| AVII@2004-01-02 | SRPT | -0.046% | -5.3% | 2327 |
| EXAS@2004-01-02 | EXAS | -0.044% | -5.1% | 2468 |
| SCST@2004-01-02 | SAIA | -0.043% | -5.0% | 2474 |
| MOV@2004-01-02 | MOV | 0.043% | 5.0% | 2454 |
| AMD@2004-01-02 | AMD | -0.042% | -5.0% | 1532 |
| SGMS@2004-01-02 | SGMS | 0.040% | 4.7% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00119 | 168.1% | -0.2000% | -2.3% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | 0.00213 | 87.7% | 0.1872% | 2.2% |  |
| 2020-03-19 | GES@2004-01-02 | GES | -0.00147 | 124.5% | -0.1828% | -2.1% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00076 | 230.9% | -0.1757% | -2.1% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00155 | 112.4% | -0.1741% | -2.0% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00098 | 171.6% | -0.1684% | -2.0% |  |
| 2020-03-09 | MTDR@2012-02-02 | MTDR | -0.00257 | -64.1% | 0.1648% | 1.9% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | 0.00186 | 83.0% | 0.1545% | 1.8% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00067 | 193.5% | -0.1305% | -1.5% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00063 | 199.7% | -0.1261% | -1.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.50 | 0.29 | 0.18 |

## Trials

Trials in this window, every evaluation counted: **59,810**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
