# r2_fl73_surprisal_warning_score__z_hl21

FL73 surprisal warning score: minus the sum over the firm's warning events (8-K items 4.02, 4.01, 2.04, 2.06, 3.01, 5.04, 5.05; NT 10-K/10-Q; 10-Q/A; late 8-Ks; 5.02 bursts; known by 15:30, member on the known day, same kind within 5 sessions counted once) of w_k x 0.5^((t - t0)/h), w_k = -ln(share of member firm-years with an event of kind k over the prior four years), kernel cut at 1,003 sessions (952 for bursts); others 0; half-life 21 sessions (short-hold reading); z transform (the weights size the bets).

Family FL, catalogue idea FL73; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.71** |
| Sharpe, gross, unsmoothed | 0.71 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.64 / 0.64 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.65 / 0.65 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -145% / 19% / -30% |
| rank IC (1 session ahead), mean | -0.0008 |
| IC information ratio, annualised | -0.29 |
| IC t-stat (Newey-West, 10 lags) | -0.94 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 38% |
| event IC (scored names only), mean / t-stat | -0.0006 / -0.81 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.26 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.59 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.17 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.01 |
| Sharpe, net, traded one session later | 0.16 |
| Sharpe, net of the cost model ($100M) | -0.25 |
| annual return, net of 5 bps | 0.23% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.87% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.18% / 0.58% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.86.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.71 | 0.60 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.71 | 0.60 |
| residual Sharpe after momentum and reversal | 0.64 | 0.66 |
| Sharpe, gross, returns clipped at ±30% | 0.65 | 0.57 |
| rank IC x 100 | -0.08 | 0.14 |
| IC t-stat | -0.94 | 1.79 |
| P&L t-stat, gross, unsmoothed | 2.26 | 1.88 |
| Sharpe, gross, best-net half-life | 0.59 | 0.39 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.17 | 0.05 |
| best-net half-life | 60 | 60 |
| style R² | 0.12 | 0.34 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.71 | **0.64** | 0.06 | 0.00 | 0.03 |
| unsmoothed (h0) | 0.71 | 0.64 | 0.06 | 0.00 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.02 | 0.02 | 0.09 | -0.06 | -0.11 | 0.23 | 0.05 | 0.15 | 0.08 | -0.12 | -0.17 | -0.14 | -0.19 | 0.08 | 0.12 | 0.30 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.01 | 0.71 | -0.02% | 0.81% | 6.4% |
| 2 | -0.01 | 0.59 | -0.01% | 0.61% | 4.9% |
| 5 | -0.00 | 0.54 | -0.00% | 0.52% | 4.2% |
| 10 | 0.05 | 0.56 | 0.07% | 0.45% | 3.6% |
| 20 | 0.14 | 0.61 | 0.19% | 0.38% | 3.1% |
| 40 | 0.16 | 0.60 | 0.21% | 0.34% | 2.7% |
| 60 | 0.17 | 0.59 | 0.23% | 0.31% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.08 | -0.07 | -0.07 | -0.08 | -0.11 | -0.09 | -0.09 | -0.08 | -0.08 | -0.07 | -0.06 | -0.05 | -0.05 | -0.03 | -0.01 | 0.01 | 0.02 | -0.00 | 0.01 | 0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.28 | 0.52 | -0.40 | 0.52 | -0.40 | -0.15 | -0.67 |
| 2013 | -0.22 | 0.48 | -0.43 | 0.48 | -0.43 | 0.72 | 0.20 |
| 2014 | -0.44 | 0.60 | -0.28 | 0.60 | -0.28 | 0.86 | 0.37 |
| 2015 | -0.03 | 0.28 | -0.55 | 0.28 | -0.55 | 0.14 | -0.32 |
| 2016 | 0.15 | 0.07 | -0.67 | 0.07 | -0.67 | 0.17 | -0.30 |
| 2017 | -0.27 | 2.93 | 2.13 | 2.93 | 2.13 | 1.82 | 1.37 |
| 2018 | 0.47 | 1.59 | 0.86 | 1.59 | 0.86 | 2.10 | 1.66 |
| 2019 | 0.00 | 0.99 | 0.28 | 0.99 | 0.28 | 0.33 | -0.09 |
| 2020 | 0.28 | 1.10 | 0.50 | 1.10 | 0.50 | 1.07 | 0.68 |
| 2021 | -0.48 | -0.70 | -1.21 | -0.70 | -1.21 | -0.55 | -0.86 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.71

- Top 1% of name-days: -145% of the gross P&L (19% of the absolute contributions); top 10 names: -30%.
- Returns clipped at ±30%: gross Sharpe 0.65 (return a year 0.91% against 1.04%).
- Against the market: long side 0.17% a year (Sharpe 0.25), short side 0.66% (Sharpe 0.45; positive = its names lagged the market); long share 20%. Raw: long 8.05%, short -7.01%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 96% | 1.00% | 1.11 | 0.34 |
| mid | 15% | 0.15% | 0.17 | 0.33 |
| high | -11% | -0.11% | -0.14 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BE@2018-07-25 | BE | -0.059% | -5.7% | 547 |
| MARA@2014-07-28 | MARA | -0.054% | -5.2% | 251 |
| GME@2004-01-02 | GME | -0.052% | -5.0% | 2285 |
| WFR@2004-01-02 | SUNE | -0.048% | -4.7% | 671 |
| CVM@2004-01-02 | CVM | -0.047% | -4.5% | 588 |
| IPOA@2017-09-29 | SPCE | -0.046% | -4.5% | 545 |
| TERP@2014-07-18 |  | -0.046% | -4.4% | 1281 |
| CWH@2016-10-07 | CWH | -0.046% | -4.4% | 1070 |
| GTT@2013-06-17 | GTT | 0.045% | 4.3% | 819 |
| MWK@2019-06-12 | ATER | 0.044% | 4.3% | 169 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-09 | ARQL@2004-01-02 | ARQL | -0.00371 | 103.9% | -0.3851% | -3.7% |  |
| 2021-11-02 | CD@2004-01-02 | CAR | -0.00293 | 108.3% | -0.3176% | -3.1% |  |
| 2020-09-08 | CRBP@2015-04-16 | CRBP | -0.00388 | -75.9% | 0.2941% | 2.8% |  |
| 2021-01-27 | CVM@2004-01-02 | CVM | -0.00323 | 72.5% | -0.2340% | -2.3% |  |
| 2017-09-26 | AXON@2015-06-11 | AXON | -0.00302 | -73.9% | 0.2230% | 2.2% |  |
| 2021-11-03 | IRTC@2016-10-20 | IRTC | -0.00358 | 59.0% | -0.2113% | -2.0% |  |
| 2018-08-20 | LCI@2004-01-02 | LCI | -0.00348 | -60.4% | 0.2102% | 2.0% |  |
| 2020-03-19 | FLR@2004-01-02 | FLR | -0.00267 | 76.2% | -0.2033% | -2.0% |  |
| 2021-01-26 | VIR@2019-10-11 | VIR | -0.00269 | 74.3% | -0.1998% | -1.9% |  |
| 2021-01-29 | NVAX@2004-01-02 | NVAX | -0.00307 | 64.9% | -0.1988% | -1.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.23 | -0.21 | -0.24 |

## Trials

Trials in this window, every evaluation counted: **62,652**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
