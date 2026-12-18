# r2_fq46_intangible_adj_bp__ctrl_bp_tech

Control: plain book-to-price within industry, within technology and health care only.

Family FU-Q, catalogue idea FQ46; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.22** |
| Sharpe, gross, unsmoothed | -0.22 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.03 / -0.03 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.15 / -0.15 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 51% / 12% / 65% |
| rank IC (1 session ahead), mean | -0.0035 |
| IC information ratio, annualised | -0.95 |
| IC t-stat (Newey-West, 10 lags) | -2.88 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0058 / -2.79 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.66 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | -0.22 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.39 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.39 |
| Sharpe, net, traded one session later | -0.43 |
| Sharpe, net of the cost model ($100M) | -0.66 |
| annual return, net of 5 bps | -1.63% |
| daily turnover | 3.8% |
| cost-model cost a year | 1.62% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.99% / -1.90% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.22 | -0.09 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | -0.22 | -0.09 |
| residual Sharpe after momentum and reversal | -0.03 | -0.11 |
| Sharpe, gross, returns clipped at ±30% | -0.15 | -0.04 |
| rank IC x 100 | -0.35 | -0.38 |
| IC t-stat | -2.88 | -2.68 |
| P&L t-stat, gross, unsmoothed | -0.66 | -0.29 |
| Sharpe, gross, best-net half-life | -0.22 | -0.09 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.39 | -0.23 |
| best-net half-life | 0 | 0 |
| style R² | 0.72 | 0.78 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.22 | **-0.03** | -0.66 | 0.10 | 0.52 |
| unsmoothed (h0) | -0.22 | -0.03 | -0.66 | 0.10 | 0.52 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.11 | 0.15 | -0.34 | -0.02 | 0.08 | -0.11 | -0.65 | -0.07 | -0.46 | -0.04 | 0.39 | 0.54 | 0.48 | 0.37 | -0.38 | 0.72 | -0.90 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.39 | -0.22 | -1.63% | 0.48% | 3.8% |
| 2 | -0.41 | -0.27 | -1.70% | 0.33% | 2.6% |
| 5 | -0.44 | -0.31 | -1.85% | 0.30% | 2.4% |
| 10 | -0.48 | -0.35 | -1.98% | 0.29% | 2.3% |
| 20 | -0.51 | -0.38 | -2.08% | 0.28% | 2.2% |
| 40 | -0.53 | -0.39 | -2.11% | 0.28% | 2.2% |
| 60 | -0.53 | -0.40 | -2.10% | 0.28% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.35 | -0.36 | -0.35 | -0.36 | -0.37 | -0.37 | -0.37 | -0.37 | -0.38 | -0.39 | -0.38 | -0.39 | -0.40 | -0.39 | -0.40 | -0.39 | -0.39 | -0.40 | -0.39 | -0.40 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.00 | 0.28 | 0.04 | 0.28 | 0.04 | 0.28 | 0.04 |
| 2013 | 0.35 | 0.40 | 0.13 | 0.40 | 0.13 | 0.40 | 0.13 |
| 2014 | 0.16 | 0.59 | 0.34 | 0.59 | 0.34 | 0.59 | 0.34 |
| 2015 | -0.93 | -0.88 | -1.04 | -0.88 | -1.04 | -0.88 | -1.04 |
| 2016 | 0.24 | 1.45 | 1.27 | 1.45 | 1.27 | 1.45 | 1.27 |
| 2017 | -0.71 | -1.64 | -1.84 | -1.64 | -1.84 | -1.64 | -1.84 |
| 2018 | -0.95 | -1.60 | -1.79 | -1.60 | -1.79 | -1.60 | -1.79 |
| 2019 | -0.53 | 0.12 | -0.05 | 0.12 | -0.05 | 0.12 | -0.05 |
| 2020 | -0.96 | -1.17 | -1.29 | -1.17 | -1.29 | -1.17 | -1.29 |
| 2021 | -0.17 | 1.20 | 1.02 | 1.20 | 1.02 | 1.20 | 1.02 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.22

- Top 1% of name-days: 51% of the gross P&L (12% of the absolute contributions); top 10 names: 65%.
- Returns clipped at ±30%: gross Sharpe -0.15 (return a year -0.62% against -0.91%).
- Against the market: long side 0.99% a year (Sharpe 0.45), short side -1.90% (Sharpe -0.45; positive = its names lagged the market); long share -109%. Raw: long 8.88%, short -9.78%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -109% | 0.99% | 0.51 | 0.35 |
| mid | 127% | -1.15% | -0.49 | 0.34 |
| high | 82% | -0.74% | -0.51 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SGMS@2004-01-02 | SGMS | -0.130% | 14.3% | 2517 |
| UBNT@2011-10-14 | UI | -0.107% | 11.8% | 2307 |
| DXCM@2005-04-14 | DXCM | -0.106% | 11.7% | 2516 |
| MU@2004-01-02 | MU | 0.103% | -11.4% | 2517 |
| IMMU@2004-01-02 |  | -0.099% | 10.9% | 921 |
| MPWR@2004-11-19 | MPWR | -0.091% | 10.0% | 2517 |
| PODD@2007-05-15 | PODD | -0.085% | 9.3% | 2517 |
| FSLR@2006-11-17 | FSLR | 0.080% | -8.8% | 2517 |
| ABMD@2004-01-02 | ABMD | -0.078% | 8.6% | 2515 |
| LII@2004-01-02 | LII | -0.074% | 8.1% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00217 | 281.1% | -0.6092% | 6.7% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00277 | 168.1% | -0.4662% | 5.1% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.00239 | 140.1% | -0.3346% | 3.7% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00157 | 199.7% | -0.3132% | 3.5% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | -0.00353 | 84.4% | -0.2975% | 3.3% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | -0.00294 | 92.5% | -0.2717% | 3.0% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00247 | 108.0% | -0.2663% | 2.9% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00114 | 230.9% | 0.2623% | -2.9% |  |
| 2016-12-12 | OPHT@2013-09-25 | OPHT | -0.00292 | -86.4% | 0.2522% | -2.8% | yes |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | 0.00277 | 87.7% | 0.2433% | -2.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.14 | -0.35 | -0.53 |

## Trials

Trials in this window, every evaluation counted: **48,526**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
