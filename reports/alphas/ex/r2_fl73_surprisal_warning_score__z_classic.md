# r2_fl73_surprisal_warning_score__z_classic

FL73 surprisal warning score: minus the sum over the firm's warning events (8-K items 4.02, 4.01, 2.04, 2.06, 3.01, 5.04, 5.05; NT 10-K/10-Q; 10-Q/A (the classic set); known by 15:30, member on the known day, same kind within 5 sessions counted once) of w_k x 0.5^((t - t0)/h), w_k = -ln(share of member firm-years with an event of kind k over the prior four years), kernel cut at 1,003 sessions (952 for bursts); others 0; half-life 126 sessions; z transform (the weights size the bets).

Family FL, catalogue idea FL73; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.59** |
| Sharpe, gross, unsmoothed | 0.59 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.50 / 0.50 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.57 / 0.57 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -140% / 18% / -33% |
| rank IC (1 session ahead), mean | -0.0011 |
| IC information ratio, annualised | -0.39 |
| IC t-stat (Newey-West, 10 lags) | -1.31 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 60% |
| event IC (scored names only), mean / t-stat | 0.0019 / 2.59 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.83 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.59 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.16 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.16 |
| Sharpe, net, traded one session later | 0.08 |
| Sharpe, net of the cost model ($100M) | -0.36 |
| annual return, net of 5 bps | 0.23% |
| daily turnover | 3.0% |
| cost-model cost a year | 1.13% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.09% / 0.62% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.59 | 0.45 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.59 | 0.45 |
| residual Sharpe after momentum and reversal | 0.50 | 0.51 |
| Sharpe, gross, returns clipped at ±30% | 0.57 | 0.45 |
| rank IC x 100 | -0.11 | 0.08 |
| IC t-stat | -1.31 | 1.19 |
| P&L t-stat, gross, unsmoothed | 1.83 | 1.37 |
| Sharpe, gross, best-net half-life | 0.59 | 0.45 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.16 | 0.09 |
| best-net half-life | 0 | 0 |
| style R² | 0.12 | 0.25 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.59 | **0.50** | 0.09 | 0.00 | 0.07 |
| unsmoothed (h0) | 0.59 | 0.50 | 0.09 | 0.00 | 0.07 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | 0.01 | 0.04 | 0.05 | -0.03 | -0.08 | 0.24 | -0.01 | 0.18 | 0.04 | -0.14 | -0.20 | -0.16 | -0.18 | 0.11 | 0.12 | 0.18 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.16 | 0.59 | 0.23% | 0.37% | 3.0% |
| 2 | 0.13 | 0.53 | 0.19% | 0.33% | 2.6% |
| 5 | 0.12 | 0.50 | 0.17% | 0.31% | 2.4% |
| 10 | 0.11 | 0.49 | 0.16% | 0.29% | 2.3% |
| 20 | 0.09 | 0.46 | 0.12% | 0.27% | 2.2% |
| 40 | 0.03 | 0.40 | 0.04% | 0.26% | 2.1% |
| 60 | 0.01 | 0.38 | 0.01% | 0.26% | 2.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.11 | -0.12 | -0.11 | -0.12 | -0.11 | -0.10 | -0.10 | -0.09 | -0.09 | -0.10 | -0.10 | -0.11 | -0.10 | -0.09 | -0.09 | -0.06 | -0.07 | -0.07 | -0.06 | -0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.29 | -0.78 | -1.39 | -0.78 | -1.39 | -0.78 | -1.39 |
| 2013 | 0.10 | 0.85 | 0.26 | 0.85 | 0.26 | 0.85 | 0.26 |
| 2014 | -0.26 | 1.68 | 1.16 | 1.68 | 1.16 | 1.68 | 1.16 |
| 2015 | -0.22 | 0.14 | -0.35 | 0.14 | -0.35 | 0.14 | -0.35 |
| 2016 | 0.35 | 0.14 | -0.31 | 0.14 | -0.31 | 0.14 | -0.31 |
| 2017 | -0.19 | 1.49 | 1.00 | 1.49 | 1.00 | 1.49 | 1.00 |
| 2018 | 0.35 | 2.09 | 1.64 | 2.09 | 1.64 | 2.09 | 1.64 |
| 2019 | -0.12 | 1.01 | 0.55 | 1.01 | 0.55 | 1.01 | 0.55 |
| 2020 | -0.09 | 1.33 | 0.98 | 1.33 | 0.98 | 1.33 | 0.98 |
| 2021 | -0.68 | -1.20 | -1.50 | -1.20 | -1.50 | -1.20 | -1.50 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.59

- Top 1% of name-days: -140% of the gross P&L (18% of the absolute contributions); top 10 names: -33%.
- Returns clipped at ±30%: gross Sharpe 0.57 (return a year 0.78% against 0.86%).
- Against the market: long side 0.09% a year (Sharpe 0.13), short side 0.62% (Sharpe 0.43; positive = its names lagged the market); long share 12%. Raw: long 7.97%, short -7.11%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 78% | 0.67% | 0.69 | 0.36 |
| mid | 10% | 0.08% | 0.09 | 0.32 |
| high | 12% | 0.11% | 0.13 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.122% | -14.3% | 2285 |
| BE@2018-07-25 | BE | -0.063% | -7.4% | 547 |
| SOLR@2008-07-24 |  | 0.052% | 6.1% | 506 |
| OLN@2004-01-02 | OLN | -0.052% | -6.1% | 2517 |
| VRTX@2004-01-02 | VRTX | -0.051% | -5.9% | 2517 |
| LCC@2005-09-27 | AAL | -0.050% | -5.8% | 2516 |
| ADPT@2014-06-25 | ADPT | 0.048% | 5.6% | 442 |
| CSC@2004-01-02 |  | -0.047% | -5.5% | 1340 |
| PI@2016-07-21 | PI | -0.045% | -5.2% | 1113 |
| APPY@2007-08-28 | RIOT | 0.044% | 5.1% | 439 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.00276 | 134.8% | -0.3727% | -4.4% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | -0.00293 | 103.9% | -0.3046% | -3.6% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00278 | 103.9% | -0.2892% | -3.4% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00278 | 92.7% | -0.2581% | -3.0% |  |
| 2020-09-08 | CRBP@2015-04-16 | CRBP | -0.00308 | -75.9% | 0.2335% | 2.7% |  |
| 2021-01-27 | CVM@2004-01-02 | CVM | -0.00303 | 72.5% | -0.2198% | -2.6% |  |
| 2021-11-02 | CD@2004-01-02 | CAR | -0.00194 | 108.3% | -0.2104% | -2.5% |  |
| 2021-01-29 | GME@2004-01-02 | GME | -0.00277 | 67.9% | -0.1882% | -2.2% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00200 | -92.8% | 0.1851% | 2.2% | yes |
| 2016-08-10 | DXPE@2004-01-02 | DXPE | -0.00308 | 58.3% | -0.1795% | -2.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.12 | -0.27 | -0.11 |

## Trials

Trials in this window, every evaluation counted: **62,526**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
