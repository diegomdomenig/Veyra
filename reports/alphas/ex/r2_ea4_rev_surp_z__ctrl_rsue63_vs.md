# r2_ea4_rev_surp_z__ctrl_rsue63_vs

EA4 consensus-free pair in the best form: SEC revenue_sue, held 63 sessions from the session it changes, inverse-volatility sizing.

Family EA, catalogue idea EA4; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.70** |
| Sharpe, gross, unsmoothed | 0.70 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.58 / 0.58 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.74 / 0.74 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -58% / 10% / 8% |
| rank IC (1 session ahead), mean | 0.0081 |
| IC information ratio, annualised | 2.05 |
| IC t-stat (Newey-West, 10 lags) | 6.21 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0094 / 6.29 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.19 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.63 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.40 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.30 |
| Sharpe, net, traded one session later | 0.39 |
| Sharpe, net of the cost model ($100M) | 0.26 |
| annual return, net of 5 bps | 1.01% |
| daily turnover | 2.8% |
| cost-model cost a year | 0.72% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.56% / 0.06% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.70 | 0.49 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.70 | 0.49 |
| residual Sharpe after momentum and reversal | 0.58 | 0.54 |
| Sharpe, gross, returns clipped at ±30% | 0.74 | 0.51 |
| rank IC x 100 | 0.81 | 0.83 |
| IC t-stat | 6.21 | 5.69 |
| P&L t-stat, gross, unsmoothed | 2.19 | 1.55 |
| Sharpe, gross, best-net half-life | 0.63 | 0.43 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.40 | 0.24 |
| best-net half-life | 20 | 20 |
| style R² | 0.75 | 0.72 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.70 | **0.58** | 0.45 | 0.04 | 0.63 |
| unsmoothed (h0) | 0.70 | 0.58 | 0.45 | 0.04 | 0.63 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.15 | 0.22 | 0.03 | -0.04 | 0.08 | 0.69 | -0.09 | 0.49 | 0.10 | -0.44 | -0.43 | -0.30 | -0.32 | 0.54 | 0.75 | 0.12 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.30 | 0.70 | 0.77% | 0.75% | 6.0% |
| 2 | 0.35 | 0.65 | 0.90% | 0.52% | 4.1% |
| 5 | 0.38 | 0.65 | 0.96% | 0.44% | 3.5% |
| 10 | 0.39 | 0.64 | 1.00% | 0.39% | 3.1% |
| 20 | 0.40 | 0.63 | 1.01% | 0.36% | 2.8% |
| 40 | 0.39 | 0.61 | 0.99% | 0.33% | 2.7% |
| 60 | 0.38 | 0.60 | 0.96% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.81 | 0.79 | 0.79 | 0.80 | 0.78 | 0.78 | 0.78 | 0.78 | 0.78 | 0.76 | 0.76 | 0.75 | 0.74 | 0.74 | 0.73 | 0.73 | 0.73 | 0.73 | 0.73 | 0.72 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.32 | 0.86 | 0.23 | 0.86 | 0.23 | 1.03 | 0.65 |
| 2013 | 0.34 | 0.03 | -0.83 | 0.03 | -0.83 | -0.05 | -0.55 |
| 2014 | 0.68 | 1.34 | 0.47 | 1.34 | 0.47 | 1.46 | 0.95 |
| 2015 | 1.35 | 1.82 | 1.37 | 1.82 | 1.37 | 1.95 | 1.67 |
| 2016 | -0.18 | -1.73 | -2.13 | -1.73 | -2.13 | -1.77 | -2.02 |
| 2017 | 1.55 | 3.37 | 2.80 | 3.37 | 2.80 | 3.11 | 2.78 |
| 2018 | 1.19 | 2.12 | 1.56 | 2.12 | 1.56 | 1.91 | 1.58 |
| 2019 | 0.65 | -0.12 | -0.60 | -0.12 | -0.60 | -0.27 | -0.56 |
| 2020 | 1.03 | 0.60 | 0.39 | 0.60 | 0.39 | 0.51 | 0.38 |
| 2021 | 1.13 | 0.93 | 0.57 | 0.93 | 0.57 | 0.66 | 0.45 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.70

- Top 1% of name-days: -58% of the gross P&L (10% of the absolute contributions); top 10 names: 8%.
- Returns clipped at ±30%: gross Sharpe 0.74 (return a year 1.87% against 1.78%).
- Against the market: long side 1.67% a year (Sharpe 0.83), short side 0.10% (Sharpe 0.06; positive = its names lagged the market); long share 94%. Raw: long 9.53%, short -7.76%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 22% | 0.39% | 0.49 | 0.28 |
| mid | 64% | 1.14% | 1.06 | 0.33 |
| high | 13% | 0.24% | 0.19 | 0.40 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FTNT@2009-11-18 | FTNT | 0.050% | 2.8% | 2323 |
| GME@2004-01-02 | GME | -0.050% | -2.8% | 1924 |
| IDXX@2004-01-02 | IDXX | 0.041% | 2.3% | 2479 |
| PANW@2012-07-20 | PANW | 0.038% | 2.1% | 1981 |
| IBKR@2007-05-04 | IBKR | -0.035% | -2.0% | 2487 |
| WST@2004-01-02 | WST | 0.033% | 1.9% | 2377 |
| MPWR@2004-11-19 | MPWR | 0.032% | 1.8% | 2283 |
| ACXM@2004-01-02 | RAMP | -0.031% | -1.7% | 2393 |
| NFLX@2004-01-02 | NFLX | 0.031% | 1.7% | 2483 |
| LOPE@2008-11-20 | LOPE | 0.031% | 1.7% | 2086 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00161 | 98.0% | 0.1579% | 0.9% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00110 | 103.9% | -0.1142% | -0.6% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00079 | 134.8% | -0.1068% | -0.6% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00101 | 95.1% | -0.0957% | -0.5% |  |
| 2021-06-07 | BIIB@2004-01-02 | BIIB | -0.00237 | 38.3% | -0.0909% | -0.5% |  |
| 2020-11-04 | BIIB@2004-01-02 | BIIB | -0.00186 | 44.0% | -0.0817% | -0.5% |  |
| 2012-01-18 | UEPS@2005-08-03 | UEPS | 0.00244 | 32.7% | 0.0798% | 0.4% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00079 | 92.7% | -0.0735% | -0.4% |  |
| 2012-01-26 | JCP@2004-01-02 | JCP | -0.00381 | 18.8% | -0.0717% | -0.4% |  |
| 2015-11-20 | NMBL@2013-12-13 | NMBL | 0.00140 | -50.7% | -0.0710% | -0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.73 | 0.86 | 0.84 |

## Trials

Trials in this window, every evaluation counted: **31,642**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
