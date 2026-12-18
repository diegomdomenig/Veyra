# r2_ps18_lowvol_move_rev__top_k5

PS18 main with k = 5 within the more liquid half.

Family PS, catalogue idea PS18; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.96** |
| Sharpe, gross, unsmoothed | 0.96 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.61 / 0.61 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.98 / 0.98 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 58% / 12% / 1% |
| rank IC (1 session ahead), mean | 0.0009 |
| IC information ratio, annualised | 0.29 |
| IC t-stat (Newey-West, 10 lags) | 0.86 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0014 / 0.89 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.45 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.71 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.03 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.43 |
| Sharpe, net, traded one session later | -0.08 |
| Sharpe, net of the cost model ($100M) | -0.20 |
| annual return, net of 5 bps | 0.12% |
| daily turnover | 17.5% |
| cost-model cost a year | 3.06% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.02% / 1.57% |
| beta to the equal-weighted market | 0.06 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.86.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.96 | 0.73 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.96 | 0.73 |
| residual Sharpe after momentum and reversal | 0.61 | 0.31 |
| Sharpe, gross, returns clipped at ±30% | 0.98 | 0.73 |
| rank IC x 100 | 0.09 | 0.19 |
| IC t-stat | 0.86 | 1.32 |
| P&L t-stat, gross, unsmoothed | 2.45 | 1.99 |
| Sharpe, gross, best-net half-life | 0.71 | 0.39 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.03 | -0.04 |
| best-net half-life | 10 | 10 |
| style R² | 0.49 | 0.50 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.96 | **0.61** | 0.01 | 0.83 | 0.84 |
| unsmoothed (h0) | 0.96 | 0.61 | 0.01 | 0.83 | 0.84 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.31 | 0.33 | 0.04 | -0.12 | 0.07 | 0.25 | -0.29 | -0.54 | -0.11 | -0.25 | 0.18 | 0.26 | 0.18 | 0.18 | -0.05 | 0.49 | -0.77 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.43 | 0.96 | -4.82% | 7.82% | 62.0% |
| 2 | -0.36 | 0.94 | -1.23% | 4.23% | 33.6% |
| 5 | -0.05 | 0.87 | -0.19% | 2.99% | 23.7% |
| 10 | 0.03 | 0.71 | 0.12% | 2.21% | 17.5% |
| 20 | -0.06 | 0.43 | -0.23% | 1.59% | 12.6% |
| 40 | -0.21 | 0.14 | -0.83% | 1.15% | 9.1% |
| 60 | -0.29 | -0.00 | -1.22% | 0.95% | 7.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.09 | 0.13 | 0.09 | 0.06 | 0.04 | -0.03 | -0.00 | -0.01 | -0.03 | 0.01 | -0.01 | -0.09 | -0.09 | -0.10 | -0.05 | -0.04 | -0.05 | -0.12 | -0.15 | -0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.07 | 1.11 | -3.38 | 1.11 | -3.38 | 1.43 | 0.38 |
| 2013 | 0.55 | 2.82 | -2.40 | 2.82 | -2.40 | 1.37 | 0.19 |
| 2014 | -0.03 | -0.86 | -4.57 | -0.86 | -4.57 | -1.05 | -1.88 |
| 2015 | -0.33 | 0.28 | -2.84 | 0.28 | -2.84 | -0.87 | -1.59 |
| 2016 | -0.02 | 0.59 | -2.44 | 0.59 | -2.44 | 1.74 | 0.82 |
| 2017 | 0.32 | 2.38 | -1.82 | 2.38 | -1.82 | 1.90 | 0.69 |
| 2018 | -0.08 | 0.30 | -3.22 | 0.30 | -3.22 | 0.35 | -0.57 |
| 2019 | -0.25 | -0.12 | -3.21 | -0.12 | -3.21 | 2.59 | 1.66 |
| 2020 | 0.59 | 2.21 | 1.07 | 2.21 | 1.07 | 0.68 | 0.33 |
| 2021 | 0.22 | 1.03 | -0.71 | 1.03 | -0.71 | 0.91 | 0.37 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.96

- Top 1% of name-days: 58% of the gross P&L (12% of the absolute contributions); top 10 names: 1%.
- Returns clipped at ±30%: gross Sharpe 0.98 (return a year 3.25% against 3.25%).
- Against the market: long side 1.64% a year (Sharpe 0.66), short side 1.62% (Sharpe 0.71; positive = its names lagged the market); long share 50%. Raw: long 9.51%, short -6.26%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 0% | 0.00% | n/a | 0.00 |
| mid | 35% | 1.15% | 0.85 | 0.34 |
| high | 65% | 2.10% | 0.86 | 0.66 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.081% | -2.5% | 2249 |
| AVII@2004-01-02 | SRPT | -0.062% | -1.9% | 2224 |
| CLVS@2011-11-16 | CLVS | 0.051% | 1.6% | 1619 |
| SCTY@2012-12-13 |  | -0.046% | -1.4% | 750 |
| FOSL@2004-01-02 | FOSL | 0.045% | 1.4% | 1572 |
| NBL@2004-01-02 |  | 0.044% | 1.4% | 2206 |
| BMRN@2004-01-02 | BMRN | 0.043% | 1.3% | 2515 |
| PTEN@2004-01-02 | PTEN | 0.042% | 1.3% | 2062 |
| VRX@2004-01-02 | BHC | 0.041% | 1.3% | 2517 |
| SM@2004-01-02 | SM | -0.040% | -1.2% | 2281 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00150 | 199.7% | -0.3005% | -0.9% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.00223 | 99.8% | -0.2222% | -0.7% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | 0.00205 | 97.6% | 0.1999% | 0.6% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00223 | -84.5% | 0.1887% | 0.6% | yes |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00145 | 103.9% | -0.1510% | -0.5% |  |
| 2014-10-13 | SOLR@2008-07-24 | GTAT | -0.00289 | -51.9% | 0.1500% | 0.5% |  |
| 2019-09-09 | ACAD@2004-05-27 | ACAD | 0.00233 | 63.2% | 0.1476% | 0.5% |  |
| 2020-03-19 | CNK@2007-04-24 | CNK | 0.00201 | 73.1% | 0.1468% | 0.5% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00108 | 134.8% | -0.1455% | -0.4% |  |
| 2020-02-20 | STMP@2004-01-02 | STMP | -0.00212 | 65.5% | -0.1391% | -0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| nan | 0.09 | 0.14 |

## Trials

Trials in this window, every evaluation counted: **18,986**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
