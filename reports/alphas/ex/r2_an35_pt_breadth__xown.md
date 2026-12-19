# r2_an35_pt_breadth__xown

As main with the stock's own 42-session log return through t-1 regressed out per session over the live names (the doubt test: the chase removed).

Family AN, catalogue idea AN35; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.84** |
| Sharpe, gross, unsmoothed | 0.84 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.57 / 0.57 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.86 / 0.86 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 40% / 13% / 18% |
| rank IC (1 session ahead), mean | 0.0027 |
| IC information ratio, annualised | 1.02 |
| IC t-stat (Newey-West, 10 lags) | 3.24 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0036 / 3.55 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.69 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.54 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.27 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.03 |
| Sharpe, net, traded one session later | 0.26 |
| Sharpe, net of the cost model ($100M) | 0.06 |
| annual return, net of 5 bps | 0.66% |
| daily turnover | 3.1% |
| cost-model cost a year | 0.91% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.72% / 0.57% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.86.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.84 | 0.66 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.84 | 0.66 |
| residual Sharpe after momentum and reversal | 0.57 | 0.53 |
| Sharpe, gross, returns clipped at ±30% | 0.86 | 0.70 |
| rank IC x 100 | 0.27 | 0.39 |
| IC t-stat | 3.24 | 3.92 |
| P&L t-stat, gross, unsmoothed | 2.69 | 2.05 |
| Sharpe, gross, best-net half-life | 0.54 | 0.44 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.27 | 0.23 |
| best-net half-life | 60 | 60 |
| style R² | 0.57 | 0.60 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.84 | **0.57** | 0.30 | 0.13 | 0.42 |
| unsmoothed (h0) | 0.84 | 0.57 | 0.30 | 0.13 | 0.42 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | -0.07 | 0.16 | 0.03 | -0.01 | -0.02 | 0.70 | -0.12 | 0.37 | 0.09 | -0.38 | -0.27 | -0.26 | -0.22 | 0.29 | 0.57 | -0.05 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.03 | 0.84 | -0.08% | 1.70% | 13.5% |
| 2 | 0.13 | 0.71 | 0.29% | 1.03% | 8.2% |
| 5 | 0.14 | 0.63 | 0.30% | 0.82% | 6.5% |
| 10 | 0.12 | 0.54 | 0.26% | 0.67% | 5.3% |
| 20 | 0.14 | 0.49 | 0.31% | 0.54% | 4.3% |
| 40 | 0.22 | 0.51 | 0.51% | 0.44% | 3.5% |
| 60 | 0.27 | 0.54 | 0.66% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.27 | 0.26 | 0.29 | 0.28 | 0.27 | 0.28 | 0.27 | 0.26 | 0.23 | 0.24 | 0.23 | 0.20 | 0.20 | 0.22 | 0.22 | 0.23 | 0.23 | 0.19 | 0.20 | 0.22 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.24 | 0.49 | -0.76 | 0.49 | -0.76 | 0.26 | -0.06 |
| 2013 | 0.73 | 2.17 | 0.78 | 2.17 | 0.78 | 1.41 | 0.99 |
| 2014 | -0.08 | 0.31 | -0.91 | 0.31 | -0.91 | 1.30 | 0.82 |
| 2015 | 0.04 | 1.42 | 0.43 | 1.42 | 0.43 | 0.92 | 0.53 |
| 2016 | -0.05 | -1.13 | -2.13 | -1.13 | -2.13 | -0.61 | -0.98 |
| 2017 | -0.29 | 1.40 | 0.58 | 1.40 | 0.58 | 0.34 | 0.01 |
| 2018 | 0.40 | 1.02 | 0.13 | 1.02 | 0.13 | 0.63 | 0.37 |
| 2019 | 0.26 | -0.52 | -1.38 | -0.52 | -1.38 | -0.89 | -1.14 |
| 2020 | 0.59 | 1.40 | 0.77 | 1.40 | 0.77 | 0.77 | 0.59 |
| 2021 | 0.87 | 1.53 | 0.84 | 1.53 | 0.84 | 1.61 | 1.41 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.84

- Top 1% of name-days: 40% of the gross P&L (13% of the absolute contributions); top 10 names: 18%.
- Returns clipped at ±30%: gross Sharpe 0.86 (return a year 1.88% against 1.88%).
- Against the market: long side 1.22% a year (Sharpe 0.70), short side 0.65% (Sharpe 0.42; positive = its names lagged the market); long share 65%. Raw: long 9.10%, short -7.22%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 23% | 0.44% | 0.55 | 0.16 |
| mid | 30% | 0.57% | 0.54 | 0.31 |
| high | 46% | 0.87% | 0.49 | 0.53 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVDA@2004-01-02 | NVDA | 0.082% | 4.4% | 2493 |
| ZYNE@2015-08-05 | ZYNE | -0.081% | -4.3% | 481 |
| NFLX@2004-01-02 | NFLX | 0.076% | 4.0% | 2505 |
| AMD@2004-01-02 | AMD | 0.059% | 3.1% | 1525 |
| KITE@2014-06-20 |  | 0.054% | 2.9% | 543 |
| FL@2004-01-02 | FL | 0.049% | 2.6% | 2290 |
| CWEI@2004-01-02 | CWEI | -0.047% | -2.5% | 844 |
| INSM@2004-01-02 | INSM | 0.046% | 2.5% | 1111 |
| GPRO@2014-06-26 | GPRO | 0.046% | 2.4% | 966 |
| SHOP@2015-05-21 | SHOP | 0.043% | 2.3% | 1353 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-28 | ZYNE@2015-08-05 | ZYNE | -0.00919 | 52.5% | -0.4828% | -2.6% |  |
| 2017-08-04 | AAOI@2013-09-26 | AAOI | 0.01059 | -34.1% | -0.3607% | -1.9% |  |
| 2017-08-28 | KITE@2014-06-20 | KITE | 0.01111 | 28.0% | 0.3111% | 1.7% |  |
| 2017-11-07 | MNK@2013-07-01 | MNK | -0.00807 | -35.5% | 0.2863% | 1.5% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00212 | 119.6% | 0.2530% | 1.4% |  |
| 2017-08-18 | FL@2004-01-02 | FL | -0.00899 | -27.9% | 0.2511% | 1.3% |  |
| 2017-08-04 | CARA@2014-01-31 | CARA | -0.01094 | 22.9% | -0.2500% | -1.3% |  |
| 2017-11-06 | TACX@2004-01-27 | HMNY | -0.00503 | 47.2% | -0.2370% | -1.3% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00110 | 199.7% | -0.2195% | -1.2% |  |
| 2017-08-03 | SEDG@2015-03-26 | SEDG | 0.01042 | 20.8% | 0.2165% | 1.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.10 | 0.24 | 0.48 |

## Trials

Trials in this window, every evaluation counted: **92,661**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
