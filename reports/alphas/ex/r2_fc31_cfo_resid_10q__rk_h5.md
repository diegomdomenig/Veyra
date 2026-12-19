# r2_fc31_cfo_resid_10q__rk_h5

The residual on the centred ranks of c and e within the population; DECAY 5.

Family FU-C, catalogue idea FC31; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.91** |
| Sharpe, gross, unsmoothed | 1.91 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.91 / 1.91 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.94 / 1.94 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 34% / 23% / 13% |
| rank IC (1 session ahead), mean | 0.0060 |
| IC information ratio, annualised | 4.36 |
| IC t-stat (Newey-West, 10 lags) | 7.90 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0229 / 8.48 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 5.55 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 1.91 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.24 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.24 |
| Sharpe, net, traded one session later | -0.59 |
| Sharpe, net of the cost model ($100M) | -6.74 |
| annual return, net of 5 bps | 0.67% |
| daily turnover | 36.3% |
| cost-model cost a year | 30.92% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 3.59% / 1.76% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 44% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.91 | 1.76 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.91 | 1.76 |
| residual Sharpe after momentum and reversal | 1.91 | 1.80 |
| Sharpe, gross, returns clipped at ±30% | 1.94 | 1.83 |
| rank IC x 100 | 0.60 | 0.60 |
| IC t-stat | 7.90 | 7.26 |
| P&L t-stat, gross, unsmoothed | 5.55 | 4.90 |
| Sharpe, gross, best-net half-life | 1.91 | 1.76 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.24 | 0.25 |
| best-net half-life | 0 | 0 |
| style R² | 0.03 | 0.03 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.91 | **1.91** | 0.03 | -0.02 | 0.00 |
| unsmoothed (h0) | 1.91 | 1.91 | 0.03 | -0.02 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.11 | -0.10 | 0.02 | 0.02 | -0.04 | -0.05 | 0.04 | 0.02 | -0.02 | 0.07 | -0.04 | -0.04 | -0.06 | -0.04 | 0.07 | 0.03 | 0.38 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.24 | 1.91 | 0.67% | 4.57% | 36.3% |
| 2 | 0.17 | 1.38 | 0.41% | 2.72% | 21.6% |
| 5 | -0.26 | 1.07 | -0.38% | 1.80% | 14.3% |
| 10 | -0.46 | 0.77 | -0.61% | 1.41% | 11.2% |
| 20 | -0.00 | 0.68 | -0.00% | 0.64% | 5.1% |
| 40 | 0.09 | 0.61 | 0.13% | 0.47% | 3.7% |
| 60 | 0.12 | 0.59 | 0.18% | 0.44% | 3.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.60 | 0.29 | 0.23 | 0.20 | 0.17 | 0.14 | 0.17 | 0.16 | 0.15 | 0.17 | 0.10 | 0.10 | 0.10 | 0.02 | 0.03 | -0.01 | 0.03 | 0.06 | -0.00 | 0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.50 | 1.50 | -0.89 | 1.50 | -0.89 | 1.50 | -0.89 |
| 2013 | 0.67 | 3.11 | 0.50 | 3.11 | 0.50 | 3.11 | 0.50 |
| 2014 | 0.40 | 1.72 | -0.55 | 1.72 | -0.55 | 1.72 | -0.55 |
| 2015 | 0.62 | 2.87 | 0.87 | 2.87 | 0.87 | 2.87 | 0.87 |
| 2016 | 0.79 | 3.55 | 1.56 | 3.55 | 1.56 | 3.55 | 1.56 |
| 2017 | 1.26 | 3.26 | 1.12 | 3.26 | 1.12 | 3.26 | 1.12 |
| 2018 | 0.96 | 2.69 | 1.04 | 2.69 | 1.04 | 2.69 | 1.04 |
| 2019 | 0.53 | 1.24 | -0.56 | 1.24 | -0.56 | 1.24 | -0.56 |
| 2020 | 0.36 | 1.38 | 0.41 | 1.38 | 0.41 | 1.38 | 0.41 |
| 2021 | -0.08 | 0.31 | -1.26 | 0.31 | -1.26 | 0.31 | -1.26 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.91

- Top 1% of name-days: 34% of the gross P&L (23% of the absolute contributions); top 10 names: 13%.
- Returns clipped at ±30%: gross Sharpe 1.94 (return a year 5.39% against 5.35%).
- Against the market: long side 3.59% a year (Sharpe 1.53), short side 1.76% (Sharpe 0.75; positive = its names lagged the market); long share 67%. Raw: long 4.59%, short 0.76%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 61% | 3.26% | 1.64 | 0.13 |
| mid | 27% | 1.44% | 0.79 | 0.14 |
| high | 12% | 0.65% | 0.43 | 0.17 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ZIXI@2004-01-02 | ZIXI | 0.183% | 3.4% | 10 |
| CTRN@2005-05-18 | CTRN | 0.170% | 3.2% | 87 |
| KMRT@2004-01-02 | SHLD | 0.169% | 3.2% | 40 |
| DOMO@2018-06-29 | DOMO | 0.164% | 3.1% | 14 |
| LORL@2005-12-08 | LORL | 0.157% | 2.9% | 153 |
| FRAN@2011-07-22 | FRAN | -0.149% | -2.8% | 68 |
| JWN@2004-01-02 | JWN | 0.143% | 2.7% | 119 |
| MRVL@2004-01-02 | MRVL | -0.134% | -2.5% | 106 |
| NAV@2004-01-02 | NAV | 0.126% | 2.4% | 97 |
| ITEK@2015-02-18 | RCKT | -0.125% | -2.3% | 40 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-16 | FLXN@2014-02-12 | FLXN | -0.04571 | -32.2% | 1.4736% | 2.8% |  |
| 2020-03-16 | AXSM@2015-11-19 | AXSM | 0.04625 | -29.9% | -1.3821% | -2.6% |  |
| 2020-03-18 | LORL@2005-12-08 | LORL | -0.04724 | -26.2% | 1.2377% | 2.3% |  |
| 2020-03-19 | HDS@2013-06-27 | HDS | -0.05197 | 23.6% | -1.2275% | -2.3% |  |
| 2020-03-18 | TRMR@2013-06-27 | TLRA | -0.05129 | -20.7% | 1.0612% | 2.0% |  |
| 2020-03-13 | REGI@2012-01-19 | REGI | -0.02253 | 46.8% | -1.0553% | -2.0% |  |
| 2020-03-16 | LORL@2005-12-08 | LORL | -0.06454 | -15.5% | 1.0009% | 1.9% |  |
| 2020-12-14 | DOMO@2018-06-29 | DOMO | 0.04595 | 20.8% | 0.9574% | 1.8% |  |
| 2020-03-18 | TROX@2012-06-18 | TROX | 0.04578 | -19.2% | -0.8802% | -1.6% |  |
| 2020-03-18 | FLXN@2014-02-12 | FLXN | -0.03928 | -21.8% | 0.8566% | 1.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.96 | 0.48 | 0.39 |

## Trials

Trials in this window, every evaluation counted: **74,825**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
