# r2_fl73_surprisal_warning_score__z_classic_eq

FL73 surprisal warning score: minus the sum over the firm's warning events (8-K items 4.02, 4.01, 2.04, 2.06, 3.01, 5.04, 5.05; NT 10-K/10-Q; 10-Q/A (the classic set); known by 15:30, member on the known day, same kind within 5 sessions counted once) of 0.5^((t - t0)/h), w_k = -ln(share of member firm-years with an event of kind k over the prior four years), kernel cut at 1,003 sessions (952 for bursts); others 0; equal weights; half-life 126 sessions; z transform (the weights size the bets).

Family FL, catalogue idea FL73; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.59** |
| Sharpe, gross, unsmoothed | 0.59 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.52 / 0.52 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.57 / 0.57 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -138% / 17% / -32% |
| rank IC (1 session ahead), mean | -0.0011 |
| IC information ratio, annualised | -0.41 |
| IC t-stat (Newey-West, 10 lags) | -1.37 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 60% |
| event IC (scored names only), mean / t-stat | 0.0018 / 2.44 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.82 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.59 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.15 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.15 |
| Sharpe, net, traded one session later | 0.08 |
| Sharpe, net of the cost model ($100M) | -0.38 |
| annual return, net of 5 bps | 0.22% |
| daily turnover | 3.0% |
| cost-model cost a year | 1.16% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.10% / 0.58% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.59 | 0.45 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.59 | 0.45 |
| residual Sharpe after momentum and reversal | 0.52 | 0.51 |
| Sharpe, gross, returns clipped at ±30% | 0.57 | 0.44 |
| rank IC x 100 | -0.11 | 0.07 |
| IC t-stat | -1.37 | 1.07 |
| P&L t-stat, gross, unsmoothed | 1.82 | 1.35 |
| Sharpe, gross, best-net half-life | 0.59 | 0.45 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.15 | 0.09 |
| best-net half-life | 0 | 0 |
| style R² | 0.10 | 0.25 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.59 | **0.52** | 0.08 | -0.00 | 0.06 |
| unsmoothed (h0) | 0.59 | 0.52 | 0.08 | -0.00 | 0.06 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | 0.03 | 0.03 | 0.05 | -0.03 | -0.09 | 0.22 | -0.00 | 0.16 | 0.03 | -0.13 | -0.18 | -0.14 | -0.15 | 0.09 | 0.10 | 0.19 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.15 | 0.59 | 0.22% | 0.38% | 3.0% |
| 2 | 0.13 | 0.53 | 0.18% | 0.33% | 2.6% |
| 5 | 0.11 | 0.50 | 0.16% | 0.31% | 2.5% |
| 10 | 0.11 | 0.49 | 0.16% | 0.29% | 2.3% |
| 20 | 0.09 | 0.46 | 0.12% | 0.28% | 2.2% |
| 40 | 0.03 | 0.41 | 0.04% | 0.26% | 2.1% |
| 60 | 0.00 | 0.39 | 0.01% | 0.26% | 2.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.11 | -0.12 | -0.12 | -0.12 | -0.12 | -0.11 | -0.11 | -0.09 | -0.10 | -0.11 | -0.10 | -0.11 | -0.11 | -0.10 | -0.10 | -0.07 | -0.07 | -0.08 | -0.06 | -0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.31 | -0.93 | -1.53 | -0.93 | -1.53 | -0.93 | -1.53 |
| 2013 | 0.05 | 0.71 | 0.12 | 0.71 | 0.12 | 0.71 | 0.12 |
| 2014 | -0.25 | 1.64 | 1.11 | 1.64 | 1.11 | 1.64 | 1.11 |
| 2015 | -0.22 | 0.14 | -0.36 | 0.14 | -0.36 | 0.14 | -0.36 |
| 2016 | 0.36 | 0.44 | -0.01 | 0.44 | -0.01 | 0.44 | -0.01 |
| 2017 | -0.20 | 1.48 | 0.99 | 1.48 | 0.99 | 1.48 | 0.99 |
| 2018 | 0.36 | 2.14 | 1.67 | 2.14 | 1.67 | 2.14 | 1.67 |
| 2019 | -0.11 | 1.08 | 0.60 | 1.08 | 0.60 | 1.08 | 0.60 |
| 2020 | -0.10 | 1.30 | 0.94 | 1.30 | 0.94 | 1.30 | 0.94 |
| 2021 | -0.69 | -1.28 | -1.59 | -1.28 | -1.59 | -1.28 | -1.59 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.59

- Top 1% of name-days: -138% of the gross P&L (17% of the absolute contributions); top 10 names: -32%.
- Returns clipped at ±30%: gross Sharpe 0.57 (return a year 0.77% against 0.86%).
- Against the market: long side 0.10% a year (Sharpe 0.15), short side 0.58% (Sharpe 0.40; positive = its names lagged the market); long share 15%. Raw: long 7.98%, short -7.13%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 77% | 0.66% | 0.69 | 0.36 |
| mid | 13% | 0.11% | 0.12 | 0.32 |
| high | 11% | 0.09% | 0.11 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.121% | -14.1% | 2285 |
| BE@2018-07-25 | BE | -0.064% | -7.4% | 547 |
| SOLR@2008-07-24 |  | 0.057% | 6.7% | 506 |
| ADPT@2014-06-25 | ADPT | 0.055% | 6.4% | 442 |
| VRTX@2004-01-02 | VRTX | -0.053% | -6.2% | 2517 |
| OLN@2004-01-02 | OLN | -0.051% | -6.0% | 2517 |
| LCC@2005-09-27 | AAL | -0.049% | -5.7% | 2516 |
| PI@2016-07-21 | PI | -0.047% | -5.5% | 1113 |
| CSC@2004-01-02 |  | -0.047% | -5.5% | 1340 |
| APPY@2007-08-28 | RIOT | 0.043% | 5.1% | 439 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.00274 | 134.8% | -0.3697% | -4.3% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00277 | 103.9% | -0.2883% | -3.4% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | -0.00273 | 103.9% | -0.2835% | -3.3% |  |
| 2021-11-02 | CD@2004-01-02 | CAR | -0.00252 | 108.3% | -0.2732% | -3.2% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00276 | 92.7% | -0.2559% | -3.0% |  |
| 2020-09-08 | CRBP@2015-04-16 | CRBP | -0.00304 | -75.9% | 0.2309% | 2.7% |  |
| 2021-01-27 | CVM@2004-01-02 | CVM | -0.00300 | 72.5% | -0.2179% | -2.5% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00227 | -92.8% | 0.2104% | 2.5% | yes |
| 2021-01-29 | GME@2004-01-02 | GME | -0.00276 | 67.9% | -0.1872% | -2.2% |  |
| 2020-03-19 | FLR@2004-01-02 | FLR | -0.00240 | 76.2% | -0.1832% | -2.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.12 | -0.27 | -0.12 |

## Trials

Trials in this window, every evaluation counted: **62,596**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
