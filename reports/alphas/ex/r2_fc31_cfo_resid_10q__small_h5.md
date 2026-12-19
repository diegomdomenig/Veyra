# r2_fc31_cfo_resid_10q__small_h5

__h5 in the smaller half by market cap (previous session).

Family FU-C, catalogue idea FC31; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.37** |
| Sharpe, gross, unsmoothed | 1.37 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.32 / 1.32 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.39 / 1.39 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 21% / 24% / 26% |
| rank IC (1 session ahead), mean | 0.0044 |
| IC information ratio, annualised | 3.01 |
| IC t-stat (Newey-West, 10 lags) | 5.36 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0207 / 4.35 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.93 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 1.37 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.34 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.34 |
| Sharpe, net, traded one session later | 0.07 |
| Sharpe, net of the cost model ($100M) | -7.37 |
| annual return, net of 5 bps | 1.48% |
| daily turnover | 34.7% |
| cost-model cost a year | 68.57% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 4.92% / 1.03% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 43% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.78.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.37 | 1.22 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.37 | 1.22 |
| residual Sharpe after momentum and reversal | 1.32 | 1.22 |
| Sharpe, gross, returns clipped at ±30% | 1.39 | 1.24 |
| rank IC x 100 | 0.44 | 0.55 |
| IC t-stat | 5.36 | 6.88 |
| P&L t-stat, gross, unsmoothed | 3.93 | 3.83 |
| Sharpe, gross, best-net half-life | 1.37 | 1.22 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.34 | 0.28 |
| best-net half-life | 0 | 0 |
| style R² | 0.02 | 0.01 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.37 | **1.32** | 0.03 | 0.05 | 0.00 |
| unsmoothed (h0) | 1.37 | 1.32 | 0.03 | 0.05 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.05 | 0.00 | -0.01 | -0.00 | -0.06 | 0.01 | -0.05 | -0.03 | 0.05 | -0.00 | -0.02 | -0.02 | -0.03 | 0.04 | 0.02 | 0.38 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.34 | 1.37 | 1.48% | 4.37% | 34.7% |
| 2 | 0.18 | 0.81 | 0.81% | 2.68% | 21.3% |
| 5 | 0.04 | 0.75 | 0.10% | 1.76% | 14.0% |
| 10 | -0.27 | 0.39 | -0.66% | 1.42% | 11.3% |
| 20 | -0.09 | 0.33 | -0.19% | 0.65% | 5.2% |
| 40 | 0.05 | 0.40 | 0.10% | 0.53% | 4.2% |
| 60 | 0.04 | 0.37 | 0.10% | 0.51% | 4.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.44 | 0.39 | 0.25 | 0.15 | 0.00 | 0.08 | 0.07 | 0.04 | 0.05 | 0.05 | 0.03 | 0.06 | 0.04 | 0.03 | 0.08 | 0.03 | 0.05 | 0.07 | 0.05 | 0.12 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.03 | 1.19 | 0.47 | 1.19 | 0.47 | 1.19 | 0.47 |
| 2013 | 0.75 | 1.90 | 0.41 | 1.90 | 0.41 | 1.90 | 0.41 |
| 2014 | 0.42 | 1.08 | -0.22 | 1.08 | -0.22 | 1.08 | -0.22 |
| 2015 | 0.86 | 3.56 | 2.23 | 3.56 | 2.23 | 3.56 | 2.23 |
| 2016 | 0.72 | 3.06 | 1.93 | 3.06 | 1.93 | 3.06 | 1.93 |
| 2017 | 1.02 | 1.75 | 0.66 | 1.75 | 0.66 | 1.75 | 0.66 |
| 2018 | 0.50 | 0.78 | -0.25 | 0.78 | -0.25 | 0.78 | -0.25 |
| 2019 | 0.31 | 1.54 | 0.44 | 1.54 | 0.44 | 1.54 | 0.44 |
| 2020 | -0.30 | -0.58 | -1.30 | -0.58 | -1.30 | -0.58 | -1.30 |
| 2021 | -0.07 | 1.35 | 0.40 | 1.35 | 0.40 | 1.35 | 0.40 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.37

- Top 1% of name-days: 21% of the gross P&L (24% of the absolute contributions); top 10 names: 26%.
- Returns clipped at ±30%: gross Sharpe 1.39 (return a year 6.01% against 5.95%).
- Against the market: long side 4.92% a year (Sharpe 1.38), short side 1.03% (Sharpe 0.27; positive = its names lagged the market); long share 83%. Raw: long 5.72%, short 0.23%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 93% | 5.51% | 1.55 | 0.24 |
| mid | 8% | 0.49% | 0.17 | 0.13 |
| high | -1% | -0.05% | -0.03 | 0.02 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CTRN@2005-05-18 | CTRN | 0.370% | 6.2% | 83 |
| PLCE@2004-01-02 | PLCE | -0.332% | -5.6% | 85 |
| HIBB@2004-01-02 | HIBB | 0.280% | 4.7% | 71 |
| CMTL@2004-01-02 | CMTL | 0.254% | 4.3% | 105 |
| DOMO@2018-06-29 | DOMO | 0.253% | 4.3% | 14 |
| MIK@2014-06-27 | MIK | 0.245% | 4.1% | 28 |
| ZIXI@2004-01-02 | ZIXI | 0.238% | 4.0% | 10 |
| LRW@2004-01-02 | TBI | -0.236% | -4.0% | 178 |
| TITN@2007-12-06 | TITN | 0.225% | 3.8% | 34 |
| KEM@2010-06-22 | KEM | 0.224% | 3.8% | 55 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-12-14 | DOMO@2018-06-29 | DOMO | 0.11414 | 20.8% | 2.3780% | 4.0% |  |
| 2020-06-08 | CMTL@2004-01-02 | CMTL | -0.17364 | 11.9% | -2.0617% | -3.5% |  |
| 2018-12-17 | DLTH@2015-11-20 | DLTH | 0.20884 | -9.5% | -1.9940% | -3.4% |  |
| 2020-04-29 | HRIw@2016-06-20 | HRI | -0.09733 | 18.9% | -1.8353% | -3.1% |  |
| 2020-03-16 | FLXN@2014-02-12 | FLXN | -0.05282 | -32.2% | 1.7029% | 2.9% |  |
| 2020-03-13 | REGI@2012-01-19 | REGI | -0.03584 | 46.8% | -1.6783% | -2.8% |  |
| 2018-04-27 | USTR@2004-01-02 | ESND | -0.18219 | 8.7% | -1.5929% | -2.7% |  |
| 2019-09-09 | MIK@2014-06-27 | MIK | 0.09558 | 16.5% | 1.5765% | 2.7% |  |
| 2021-02-18 | CLSK@2020-01-24 | CLSK | -0.05885 | 25.9% | -1.5222% | -2.6% |  |
| 2015-10-28 | CAB@2004-06-25 | CAB | 0.08640 | 17.5% | 1.5098% | 2.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.82 | 0.22 | 0.06 |

## Trials

Trials in this window, every evaluation counted: **75,028**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
