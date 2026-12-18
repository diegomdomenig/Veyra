# r2_fl73_surprisal_warning_score__z_hl63_sq

FL73 surprisal warning score: minus the square of the sum over the firm's warning events (8-K items 4.02, 4.01, 2.04, 2.06, 3.01, 5.04, 5.05; NT 10-K/10-Q; 10-Q/A; late 8-Ks; 5.02 bursts; known by 15:30, member on the known day, same kind within 5 sessions counted once) of w_k x 0.5^((t - t0)/h), w_k = -ln(share of member firm-years with an event of kind k over the prior four years), kernel cut at 1,003 sessions (952 for bursts); others 0; half-life 63 sessions; z transform (the weights size the bets) (convex).

Family FL, catalogue idea FL73; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.73** |
| Sharpe, gross, unsmoothed | 0.73 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.68 / 0.68 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.69 / 0.69 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -115% / 21% / -44% |
| rank IC (1 session ahead), mean | -0.0013 |
| IC information ratio, annualised | -0.44 |
| IC t-stat (Newey-West, 10 lags) | -1.45 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 28% |
| event IC (scored names only), mean / t-stat | -0.0004 / -0.50 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.28 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.63 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.26 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.20 |
| Sharpe, net, traded one session later | 0.25 |
| Sharpe, net of the cost model ($100M) | -0.12 |
| annual return, net of 5 bps | 0.42% |
| daily turnover | 2.7% |
| cost-model cost a year | 0.96% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.17% / 0.78% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.73 | 0.56 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.73 | 0.56 |
| residual Sharpe after momentum and reversal | 0.68 | 0.64 |
| Sharpe, gross, returns clipped at ±30% | 0.69 | 0.55 |
| rank IC x 100 | -0.13 | 0.10 |
| IC t-stat | -1.45 | 1.32 |
| P&L t-stat, gross, unsmoothed | 2.28 | 1.72 |
| Sharpe, gross, best-net half-life | 0.63 | 0.45 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.26 | 0.15 |
| best-net half-life | 20 | 20 |
| style R² | 0.12 | 0.31 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.73 | **0.68** | 0.08 | -0.01 | 0.05 |
| unsmoothed (h0) | 0.73 | 0.68 | 0.08 | -0.01 | 0.05 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.02 | -0.01 | 0.09 | -0.05 | -0.10 | 0.24 | 0.03 | 0.16 | 0.09 | -0.13 | -0.18 | -0.14 | -0.18 | 0.09 | 0.12 | 0.33 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.20 | 0.73 | 0.34% | 0.64% | 5.1% |
| 2 | 0.19 | 0.63 | 0.32% | 0.50% | 3.9% |
| 5 | 0.19 | 0.60 | 0.31% | 0.43% | 3.5% |
| 10 | 0.22 | 0.60 | 0.36% | 0.39% | 3.1% |
| 20 | 0.26 | 0.63 | 0.42% | 0.34% | 2.7% |
| 40 | 0.25 | 0.60 | 0.39% | 0.31% | 2.4% |
| 60 | 0.24 | 0.59 | 0.38% | 0.29% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.13 | -0.14 | -0.13 | -0.13 | -0.15 | -0.13 | -0.13 | -0.12 | -0.12 | -0.12 | -0.11 | -0.11 | -0.11 | -0.10 | -0.08 | -0.06 | -0.06 | -0.08 | -0.07 | -0.07 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.34 | -0.28 | -0.99 | -0.28 | -0.99 | -0.65 | -1.11 |
| 2013 | -0.09 | 0.87 | 0.18 | 0.87 | 0.18 | 1.18 | 0.71 |
| 2014 | -0.53 | 1.38 | 0.74 | 1.38 | 0.74 | 1.33 | 0.91 |
| 2015 | -0.07 | 0.42 | -0.18 | 0.42 | -0.18 | 0.17 | -0.22 |
| 2016 | 0.21 | -0.10 | -0.61 | -0.10 | -0.61 | -0.23 | -0.60 |
| 2017 | -0.45 | 2.97 | 2.39 | 2.97 | 2.39 | 2.32 | 1.94 |
| 2018 | 0.51 | 1.45 | 0.94 | 1.45 | 0.94 | 1.97 | 1.60 |
| 2019 | 0.01 | 1.04 | 0.51 | 1.04 | 0.51 | 0.57 | 0.19 |
| 2020 | 0.05 | 1.49 | 1.02 | 1.49 | 1.02 | 1.46 | 1.11 |
| 2021 | -0.60 | -1.03 | -1.41 | -1.03 | -1.41 | -1.07 | -1.34 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.73

- Top 1% of name-days: -115% of the gross P&L (21% of the absolute contributions); top 10 names: -44%.
- Returns clipped at ±30%: gross Sharpe 0.69 (return a year 1.11% against 1.24%).
- Against the market: long side 0.05% a year (Sharpe 0.07), short side 0.99% (Sharpe 0.58; positive = its names lagged the market); long share 5%. Raw: long 7.94%, short -6.70%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 72% | 0.89% | 0.82 | 0.35 |
| mid | 22% | 0.27% | 0.26 | 0.32 |
| high | 7% | 0.08% | 0.09 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.095% | -7.7% | 2285 |
| BE@2018-07-25 | BE | -0.089% | -7.2% | 547 |
| APPY@2007-08-28 | RIOT | 0.063% | 5.1% | 439 |
| WFR@2004-01-02 | SUNE | -0.062% | -5.0% | 671 |
| FLR@2004-01-02 | FLR | -0.062% | -5.0% | 2517 |
| RUBI@2014-04-02 | MGNI | -0.060% | -4.8% | 944 |
| CSC@2004-01-02 |  | -0.060% | -4.8% | 1340 |
| MU@2004-01-02 | MU | -0.060% | -4.8% | 2517 |
| SUPN@2012-05-01 | SUPN | -0.058% | -4.7% | 1638 |
| CVM@2004-01-02 | CVM | -0.057% | -4.6% | 588 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-09 | ARQL@2004-01-02 | ARQL | -0.00414 | 103.9% | -0.4302% | -3.5% |  |
| 2020-09-08 | CRBP@2015-04-16 | CRBP | -0.00445 | -75.9% | 0.3375% | 2.7% |  |
| 2018-08-20 | LCI@2004-01-02 | LCI | -0.00480 | -60.4% | 0.2899% | 2.3% |  |
| 2021-01-27 | CVM@2004-01-02 | CVM | -0.00397 | 72.5% | -0.2882% | -2.3% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00212 | 134.8% | -0.2856% | -2.3% |  |
| 2014-10-16 | SOLR@2008-07-24 |  | -0.00511 | -55.0% | 0.2813% | 2.3% |  |
| 2020-03-19 | FLR@2004-01-02 | FLR | -0.00353 | 76.2% | -0.2689% | -2.2% |  |
| 2017-10-30 | CAND@2004-01-02 | ICON | -0.00431 | -62.3% | 0.2688% | 2.2% |  |
| 2016-08-10 | DXPE@2004-01-02 | DXPE | -0.00457 | 58.3% | -0.2663% | -2.2% |  |
| 2021-11-02 | CD@2004-01-02 | CAR | -0.00235 | 108.3% | -0.2543% | -2.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.18 | -0.30 | -0.26 |

## Trials

Trials in this window, every evaluation counted: **63,198**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
