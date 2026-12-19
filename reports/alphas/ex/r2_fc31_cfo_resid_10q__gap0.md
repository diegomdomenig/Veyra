# r2_fc31_cfo_resid_10q__gap0

The main where the 10-Q came with the release (gap 0, or no earlier release): the doubt test against __gap2; other names neutral.

Family FU-C, catalogue idea FC31; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.77** |
| Sharpe, gross, unsmoothed | 0.77 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.81 / 0.81 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.76 / 0.76 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 41% / 20% / 16% |
| rank IC (1 session ahead), mean | 0.0019 |
| IC information ratio, annualised | 1.35 |
| IC t-stat (Newey-West, 10 lags) | 3.75 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0081 / 2.38 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.75 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.58 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.31 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.20 |
| Sharpe, net, traded one session later | 0.27 |
| Sharpe, net of the cost model ($100M) | -0.25 |
| annual return, net of 5 bps | 1.03% |
| daily turnover | 5.0% |
| cost-model cost a year | 2.49% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.23% / 1.65% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 79% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.75.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.77 | 0.84 |
| best-gross half-life | 0 | 10 |
| Sharpe, gross, unsmoothed | 0.77 | -0.26 |
| residual Sharpe after momentum and reversal | 0.81 | 0.93 |
| Sharpe, gross, returns clipped at ±30% | 0.76 | 0.89 |
| rank IC x 100 | 0.19 | 0.09 |
| IC t-stat | 3.75 | 1.82 |
| P&L t-stat, gross, unsmoothed | 2.75 | -0.83 |
| Sharpe, gross, best-net half-life | 0.58 | 0.84 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.31 | 0.55 |
| best-net half-life | 20 | 10 |
| style R² | 0.06 | 0.06 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.77 | **0.81** | 0.04 | -0.09 | 0.01 |
| unsmoothed (h0) | 0.77 | 0.81 | 0.04 | -0.09 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.06 | 0.06 | 0.01 | -0.02 | -0.07 | 0.13 | 0.15 | 0.05 | 0.02 | -0.05 | -0.06 | -0.11 | -0.07 | 0.09 | 0.06 | 0.56 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.20 | 0.77 | 0.99% | 2.69% | 21.4% |
| 2 | 0.13 | 0.53 | 0.68% | 1.94% | 15.4% |
| 5 | 0.28 | 0.69 | 1.06% | 1.31% | 10.4% |
| 10 | 0.21 | 0.55 | 0.68% | 0.84% | 6.7% |
| 20 | 0.31 | 0.58 | 1.03% | 0.63% | 5.0% |
| 40 | 0.18 | 0.42 | 0.60% | 0.51% | 4.1% |
| 60 | 0.18 | 0.40 | 0.60% | 0.48% | 3.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.19 | 0.22 | 0.20 | 0.18 | 0.11 | 0.07 | 0.05 | 0.03 | 0.07 | 0.07 | 0.10 | 0.10 | 0.10 | 0.10 | 0.09 | 0.08 | 0.03 | 0.04 | 0.07 | 0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.08 | -1.12 | -1.56 | -1.12 | -1.56 | 0.99 | 0.78 |
| 2013 | 0.34 | 1.86 | 1.01 | 1.86 | 1.01 | 1.42 | 1.12 |
| 2014 | 0.15 | 0.57 | -0.17 | 0.57 | -0.17 | 0.49 | 0.20 |
| 2015 | 0.19 | 0.34 | -0.35 | 0.34 | -0.35 | 0.97 | 0.67 |
| 2016 | 0.14 | 1.49 | 0.86 | 1.49 | 0.86 | -0.36 | -0.66 |
| 2017 | 0.39 | 1.94 | 1.15 | 1.94 | 1.15 | 0.22 | -0.08 |
| 2018 | 0.10 | 0.14 | -0.45 | 0.14 | -0.45 | 2.23 | 1.94 |
| 2019 | 0.03 | -0.18 | -0.68 | -0.18 | -0.68 | 0.04 | -0.25 |
| 2020 | 0.17 | 1.74 | 1.34 | 1.74 | 1.34 | -0.75 | -0.98 |
| 2021 | 0.32 | 1.09 | 0.46 | 1.09 | 0.46 | 1.07 | 0.78 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.77

- Top 1% of name-days: 41% of the gross P&L (20% of the absolute contributions); top 10 names: 16%.
- Returns clipped at ±30%: gross Sharpe 0.76 (return a year 3.66% against 3.83%).
- Against the market: long side 1.79% a year (Sharpe 0.45), short side 1.99% (Sharpe 0.50; positive = its names lagged the market); long share 47%. Raw: long 6.66%, short -2.83%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 39% | 1.49% | 0.43 | 0.21 |
| mid | 24% | 0.94% | 0.28 | 0.21 |
| high | 37% | 1.40% | 0.59 | 0.15 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PVH@2004-01-02 | PVH | 0.429% | 11.2% | 16 |
| RMTI@2004-01-02 | RMTI | -0.265% | -6.9% | 312 |
| AEOS@2004-01-02 | AEO | -0.254% | -6.6% | 104 |
| HAYN@2007-03-20 | HAYN | -0.252% | -6.6% | 378 |
| VRNT@2004-01-02 | VRNT | 0.247% | 6.4% | 119 |
| CBAY@2014-06-20 | CBAY | 0.244% | 6.4% | 128 |
| CRAY@2004-01-02 | CRAY | 0.238% | 6.2% | 460 |
| XBIT@2015-04-15 | XBIT | -0.233% | -6.1% | 77 |
| LGF@2004-01-02 | LGF.A | 0.232% | 6.1% | 376 |
| CELH@2017-05-24 | CELH | 0.227% | 5.9% | 56 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-06-25 | DMN@2004-01-02 | PYX | -0.14246 | 26.9% | -3.8295% | -10.0% |  |
| 2020-04-06 | PVH@2004-01-02 | PVH | 0.09649 | 28.1% | 2.7152% | 7.1% |  |
| 2016-06-07 | LDRH@2013-10-09 | LDRH | 0.03365 | 63.8% | 2.1473% | 5.6% |  |
| 2018-04-11 | CBAY@2014-06-20 | CBAY | 0.16568 | 11.4% | 1.8805% | 4.9% |  |
| 2020-04-07 | PVH@2004-01-02 | PVH | 0.10592 | 17.7% | 1.8724% | 4.9% |  |
| 2019-06-26 | DMN@2004-01-02 | PYX | -0.14119 | -13.0% | 1.8311% | 4.8% |  |
| 2019-09-25 | LCI@2004-01-02 | LCI | -0.09592 | -17.5% | 1.6770% | 4.4% |  |
| 2020-04-06 | FLXN@2014-02-12 | FLXN | -0.09750 | 16.5% | -1.6127% | -4.2% |  |
| 2016-11-02 | CEMP@2012-02-03 | CEMP | -0.02623 | -60.9% | 1.5965% | 4.2% |  |
| 2012-08-03 | IPG@2004-01-02 | IPG | 0.10761 | 13.3% | 1.4340% | 3.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.26 | 0.10 | 0.23 |

## Trials

Trials in this window, every evaluation counted: **74,013**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
