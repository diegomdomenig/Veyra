# r2_al62_tech_peer_momentum__l2_1530_xown

AL62: technology peers (top 30 by cosine of patent-class vectors over 985 sessions, TECHSIM at least 0.15, rebuilt monthly, classes at issue) lead; x = TECHSIM-weighted mean of the peers' summed industry-adjusted returns over rows t-L .. t-1; E = E_pat with 5+ peers; L = 2 sessions ending at 15:30 of t, all peers, residual on the company's own sum over the same window.

Family AL, catalogue idea AL62; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.96** |
| Sharpe, gross, unsmoothed | 0.96 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.00 / 1.00 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.92 / 0.92 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 31% / 12% / 13% |
| rank IC (1 session ahead), mean | 0.0022 |
| IC information ratio, annualised | 0.60 |
| IC t-stat (Newey-West, 10 lags) | 1.90 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0022 / 1.90 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.19 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.51 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.13 |
| Sharpe, net of 5 bps/side, best-gross half-life | -4.22 |
| Sharpe, net, traded one session later | -0.34 |
| Sharpe, net of the cost model ($100M) | -1.60 |
| annual return, net of 5 bps | -0.39% |
| daily turnover | 13.6% |
| cost-model cost a year | 6.26% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.50% / -0.93% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 34% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.96 | 1.12 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.96 | 1.12 |
| residual Sharpe after momentum and reversal | 1.00 | 1.16 |
| Sharpe, gross, returns clipped at ±30% | 0.92 | 1.05 |
| rank IC x 100 | 0.22 | 0.26 |
| IC t-stat | 1.90 | 2.04 |
| P&L t-stat, gross, unsmoothed | 3.19 | 3.72 |
| Sharpe, gross, best-net half-life | 0.51 | 0.46 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.13 | -0.13 |
| best-net half-life | 60 | 60 |
| style R² | 0.05 | 0.07 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.96 | **1.00** | -0.01 | -0.02 | 0.00 |
| unsmoothed (h0) | 0.96 | 1.00 | -0.01 | -0.02 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.02 | 0.08 | -0.01 | 0.04 | -0.01 | 0.16 | 0.02 | 0.10 | 0.01 | -0.11 | -0.10 | -0.13 | -0.12 | 0.11 | 0.05 | -0.07 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -4.22 | 0.96 | -10.03% | 12.07% | 95.8% |
| 2 | -2.28 | 0.72 | -5.64% | 7.17% | 56.9% |
| 5 | -1.55 | 0.54 | -3.85% | 4.94% | 39.2% |
| 10 | -1.02 | 0.50 | -2.61% | 3.63% | 28.8% |
| 20 | -0.56 | 0.52 | -1.52% | 2.67% | 21.2% |
| 40 | -0.22 | 0.56 | -0.63% | 2.00% | 15.9% |
| 60 | -0.13 | 0.51 | -0.39% | 1.71% | 13.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.22 | -0.01 | -0.07 | 0.12 | 0.06 | -0.09 | -0.01 | -0.04 | 0.01 | 0.04 | -0.04 | -0.04 | -0.14 | -0.13 | -0.01 | 0.03 | 0.15 | 0.06 | 0.03 | -0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 1.13 | 2.40 | -3.46 | 2.40 | -3.46 | -0.49 | -1.01 |
| 2013 | 0.49 | 2.53 | -3.98 | 2.53 | -3.98 | 2.49 | 1.66 |
| 2014 | 0.34 | 2.02 | -3.29 | 2.02 | -3.29 | 1.28 | 0.75 |
| 2015 | -0.71 | -0.99 | -6.45 | -0.99 | -6.45 | 0.38 | -0.22 |
| 2016 | -0.08 | 0.55 | -4.64 | 0.55 | -4.64 | -1.11 | -1.96 |
| 2017 | 0.69 | 1.72 | -3.74 | 1.72 | -3.74 | -0.06 | -0.87 |
| 2018 | -0.24 | -0.63 | -6.11 | -0.63 | -6.11 | 0.30 | -0.41 |
| 2019 | 0.53 | 2.30 | -2.83 | 2.30 | -2.83 | 1.31 | 0.58 |
| 2020 | 0.29 | 0.83 | -3.16 | 0.83 | -3.16 | 0.52 | -0.03 |
| 2021 | -0.21 | -0.42 | -5.09 | -0.42 | -5.09 | 1.05 | 0.37 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.96

- Top 1% of name-days: 31% of the gross P&L (12% of the absolute contributions); top 10 names: 13%.
- Returns clipped at ±30%: gross Sharpe 0.92 (return a year 2.10% against 2.29%).
- Against the market: long side 2.53% a year (Sharpe 0.94), short side -0.24% (Sharpe -0.09; positive = its names lagged the market); long share 111%. Raw: long 10.41%, short -8.12%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 55% | 1.25% | 1.04 | 0.25 |
| mid | 21% | 0.49% | 0.37 | 0.30 |
| high | 24% | 0.55% | 0.45 | 0.44 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FARO@2004-01-02 | FARO | 0.103% | 4.5% | 2517 |
| OSTK@2004-01-02 | OSTK | -0.100% | -4.4% | 1804 |
| SGMO@2004-01-02 | SGMO | 0.087% | 3.8% | 1890 |
| ALNY@2004-05-28 | ALNY | 0.076% | 3.3% | 2517 |
| SPPI@2004-01-02 | SPPI | 0.075% | 3.3% | 1592 |
| AXSM@2015-11-19 | AXSM | -0.073% | -3.2% | 695 |
| WDC@2004-01-02 | WDC | 0.071% | 3.1% | 2517 |
| PLT@2004-01-02 | POLY | -0.069% | -3.0% | 2517 |
| SZYM@2011-05-27 | SZYM | 0.064% | 2.8% | 523 |
| ALGN@2004-01-02 | ALGN | 0.063% | 2.8% | 2266 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00236 | 295.4% | 0.6980% | 3.1% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00184 | 281.1% | 0.5180% | 2.3% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00235 | 168.1% | -0.3951% | -1.7% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00202 | 170.8% | 0.3452% | 1.5% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00271 | 121.7% | 0.3298% | 1.4% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | 0.00308 | 103.9% | 0.3197% | 1.4% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00230 | 130.4% | -0.2994% | -1.3% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | -0.00282 | 101.1% | -0.2847% | -1.2% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00146 | 193.5% | 0.2820% | 1.2% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00269 | 98.0% | 0.2633% | 1.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.31 | 0.26 | 0.14 |

## Trials

Trials in this window, every evaluation counted: **56,128**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
