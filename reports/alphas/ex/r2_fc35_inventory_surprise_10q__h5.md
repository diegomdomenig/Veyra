# r2_fc35_inventory_surprise_10q__h5

The main at DECAY 5 (from FC31-FC34: the 10-Q's news is priced within 1-5 sessions); other names neutral; no position on sessions with fewer than 30 live names.

Family FU-C, catalogue idea FC35; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.28** |
| Sharpe, gross, unsmoothed | 0.28 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.21 / 0.21 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.28 / 0.28 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -140% / 16% / -49% |
| rank IC (1 session ahead), mean | 0.0016 |
| IC information ratio, annualised | 1.21 |
| IC t-stat (Newey-West, 10 lags) | 2.38 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0095 / 2.40 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.83 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.01 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.32 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.18 |
| Sharpe, net, traded one session later | -0.35 |
| Sharpe, net of the cost model ($100M) | -0.65 |
| annual return, net of 5 bps | -0.65% |
| daily turnover | 3.0% |
| cost-model cost a year | 1.06% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.24% / -1.27% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 38% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.79.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.28 | 0.48 |
| best-gross half-life | 0 | 10 |
| Sharpe, gross, unsmoothed | 0.28 | 0.46 |
| residual Sharpe after momentum and reversal | 0.21 | 0.40 |
| Sharpe, gross, returns clipped at ±30% | 0.28 | 0.47 |
| rank IC x 100 | 0.16 | 0.15 |
| IC t-stat | 2.38 | 2.25 |
| P&L t-stat, gross, unsmoothed | 0.83 | 1.34 |
| Sharpe, gross, best-net half-life | -0.01 | 0.36 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.32 | -0.06 |
| best-net half-life | 60 | 20 |
| style R² | 0.06 | 0.10 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.28 | **0.21** | 0.09 | 0.02 | 0.02 |
| unsmoothed (h0) | 0.28 | 0.21 | 0.09 | 0.02 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | -0.03 | -0.05 | 0.02 | 0.00 | -0.01 | 0.13 | -0.04 | -0.03 | 0.11 | -0.05 | -0.03 | 0.04 | 0.05 | 0.11 | 0.06 | -0.52 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.18 | 0.28 | -3.32% | 4.02% | 31.9% |
| 2 | -1.16 | -0.21 | -3.13% | 2.45% | 19.4% |
| 5 | -1.01 | -0.13 | -2.04% | 1.61% | 12.8% |
| 10 | -0.51 | 0.27 | -1.01% | 1.34% | 10.6% |
| 20 | -0.33 | 0.12 | -0.63% | 0.62% | 4.9% |
| 40 | -0.36 | -0.03 | -0.72% | 0.41% | 3.2% |
| 60 | -0.32 | -0.01 | -0.65% | 0.38% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.16 | -0.01 | 0.02 | 0.09 | 0.03 | 0.13 | 0.08 | 0.01 | 0.03 | 0.07 | -0.02 | 0.04 | 0.06 | 0.04 | 0.03 | -0.04 | -0.10 | -0.04 | -0.07 | 0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.23 | 0.69 | -0.39 | 0.69 | -0.39 | -0.76 | -0.99 |
| 2013 | 0.05 | 0.17 | -1.60 | 0.17 | -1.60 | 0.96 | 0.60 |
| 2014 | 0.41 | 1.97 | -0.05 | 1.97 | -0.05 | -0.19 | -0.55 |
| 2015 | 0.16 | 0.75 | -0.96 | 0.75 | -0.96 | 0.27 | -0.11 |
| 2016 | 0.40 | 0.61 | -0.75 | 0.61 | -0.75 | 1.28 | 0.87 |
| 2017 | 0.16 | 0.18 | -1.46 | 0.18 | -1.46 | -0.33 | -0.74 |
| 2018 | 0.05 | 0.85 | -0.70 | 0.85 | -0.70 | 1.43 | 1.11 |
| 2019 | 0.17 | -0.18 | -1.83 | -0.18 | -1.83 | 0.33 | 0.06 |
| 2020 | -0.37 | -2.15 | -3.21 | -2.15 | -3.21 | -1.77 | -2.03 |
| 2021 | 0.29 | 1.13 | -0.31 | 1.13 | -0.31 | 0.04 | -0.25 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.28

- Top 1% of name-days: -140% of the gross P&L (16% of the absolute contributions); top 10 names: -49%.
- Returns clipped at ±30%: gross Sharpe 0.28 (return a year 0.79% against 0.79%).
- Against the market: long side 1.82% a year (Sharpe 0.71), short side -1.02% (Sharpe -0.39; positive = its names lagged the market); long share 229%. Raw: long 2.63%, short -1.84%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 84% | 0.66% | 0.32 | 0.12 |
| mid | 46% | 0.37% | 0.19 | 0.12 |
| high | -30% | -0.24% | -0.14 | 0.14 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PLCE@2004-01-02 | PLCE | -0.264% | -33.4% | 79 |
| ICHR@2016-12-09 | ICHR | 0.254% | 32.1% | 38 |
| CMTL@2004-01-02 | CMTL | 0.235% | 29.7% | 90 |
| AMCC@2004-01-02 | AMCC | -0.217% | -27.4% | 47 |
| LE@2014-04-07 | LE | -0.212% | -26.8% | 55 |
| ZUMZ@2005-05-06 | ZUMZ | 0.209% | 26.4% | 93 |
| SFIX@2017-11-17 | SFIX | -0.195% | -24.7% | 12 |
| FIZ@2004-01-02 | FIZZ | -0.186% | -23.5% | 52 |
| AEOS@2004-01-02 | AEO | -0.178% | -22.6% | 89 |
| NNBR@2004-02-06 | NNBR | 0.172% | 21.7% | 68 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-12 | COHU@2004-01-02 | COHU | 0.11523 | -16.5% | -1.9063% | -24.1% |  |
| 2020-03-12 | ICHR@2016-12-09 | ICHR | -0.09285 | -11.7% | 1.0883% | 13.8% |  |
| 2017-12-13 | FNSR@2004-01-02 | FNSR | -0.04710 | 22.8% | -1.0739% | -13.6% |  |
| 2020-03-12 | ERII@2008-07-02 | ERII | -0.06282 | -16.0% | 1.0052% | 12.7% |  |
| 2020-03-12 | HPQ@2004-01-02 | HPQ | 0.10128 | -9.6% | -0.9678% | -12.3% |  |
| 2020-06-10 | AEOS@2004-01-02 | AEO | 0.17027 | -5.6% | -0.9511% | -12.0% |  |
| 2019-05-20 | NNBR@2004-02-06 | NNBR | -0.09553 | -9.9% | 0.9478% | 12.0% |  |
| 2020-03-11 | ICHR@2016-12-09 | ICHR | -0.10395 | -8.3% | 0.8669% | 11.0% |  |
| 2020-06-10 | CTR@2004-01-02 | CATO | -0.07472 | -11.4% | 0.8528% | 10.8% |  |
| 2020-03-11 | FIZ@2004-01-02 | FIZZ | 0.08100 | -10.2% | -0.8235% | -10.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.18 | -0.01 | 0.28 |

## Trials

Trials in this window, every evaluation counted: **85,010**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
