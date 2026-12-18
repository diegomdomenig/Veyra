# r2_fs29_cover_vs_bs_gap__vs

The main score sized by inverse volatility.

Family FU-S, catalogue idea FS29; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.25** |
| Sharpe, gross, unsmoothed | 0.25 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.45 / 0.45 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.34 / 0.34 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 152% / 15% / -7% |
| rank IC (1 session ahead), mean | -0.0004 |
| IC information ratio, annualised | -0.20 |
| IC t-stat (Newey-West, 10 lags) | -0.58 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 8% |
| event IC (scored names only), mean / t-stat | 0.0013 / 1.00 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.77 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.06 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.35 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.86 |
| Sharpe, net, traded one session later | -0.35 |
| Sharpe, net of the cost model ($100M) | -0.68 |
| annual return, net of 5 bps | -0.62% |
| daily turnover | 3.8% |
| cost-model cost a year | 1.06% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.93% / -0.85% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.81.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.25 | 0.22 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.25 | 0.22 |
| residual Sharpe after momentum and reversal | 0.45 | 0.41 |
| Sharpe, gross, returns clipped at ±30% | 0.34 | 0.34 |
| rank IC x 100 | -0.04 | 0.05 |
| IC t-stat | -0.58 | 0.62 |
| P&L t-stat, gross, unsmoothed | 0.77 | 0.68 |
| Sharpe, gross, best-net half-life | 0.06 | 0.05 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.35 | -0.24 |
| best-net half-life | 20 | 20 |
| style R² | 0.52 | 0.69 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.25 | **0.45** | -0.19 | 0.00 | 0.18 |
| unsmoothed (h0) | 0.25 | 0.45 | -0.19 | 0.00 | 0.18 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | 0.05 | -0.36 | 0.03 | 0.03 | -0.18 | -0.51 | 0.03 | -0.43 | 0.06 | 0.36 | 0.38 | 0.45 | 0.37 | -0.37 | 0.52 | -0.43 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.86 | 0.25 | -1.73% | 1.98% | 15.7% |
| 2 | -0.76 | 0.05 | -1.40% | 1.24% | 9.9% |
| 5 | -0.56 | 0.07 | -0.98% | 0.85% | 6.7% |
| 10 | -0.42 | 0.08 | -0.72% | 0.61% | 4.8% |
| 20 | -0.35 | 0.06 | -0.62% | 0.48% | 3.8% |
| 40 | -0.36 | -0.01 | -0.67% | 0.41% | 3.2% |
| 60 | -0.38 | -0.05 | -0.73% | 0.38% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.04 | -0.05 | -0.07 | -0.09 | -0.08 | -0.07 | -0.06 | -0.06 | -0.06 | -0.04 | -0.05 | -0.02 | -0.02 | -0.03 | -0.01 | -0.01 | -0.02 | -0.02 | -0.01 | 0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.12 | -0.25 | -1.65 | -0.25 | -1.65 | -0.18 | -0.75 |
| 2013 | -0.03 | -0.08 | -1.40 | -0.08 | -1.40 | -0.07 | -0.72 |
| 2014 | -0.09 | -0.52 | -1.96 | -0.52 | -1.96 | -0.34 | -0.90 |
| 2015 | -0.28 | 0.30 | -0.64 | 0.30 | -0.64 | -0.92 | -1.34 |
| 2016 | 0.22 | 1.54 | 0.31 | 1.54 | 0.31 | 2.06 | 1.63 |
| 2017 | -0.15 | -0.42 | -1.88 | -0.42 | -1.88 | -0.89 | -1.40 |
| 2018 | 0.09 | -0.01 | -1.20 | -0.01 | -1.20 | -0.17 | -0.65 |
| 2019 | -0.10 | 0.28 | -0.85 | 0.28 | -0.85 | 0.32 | -0.08 |
| 2020 | -0.35 | -0.63 | -1.46 | -0.63 | -1.46 | -0.92 | -1.20 |
| 2021 | 0.42 | 1.92 | 1.02 | 1.92 | 1.02 | 1.57 | 1.25 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.25

- Top 1% of name-days: 152% of the gross P&L (15% of the absolute contributions); top 10 names: -7%.
- Returns clipped at ±30%: gross Sharpe 0.34 (return a year 0.67% against 0.50%).
- Against the market: long side 0.93% a year (Sharpe 0.54), short side -0.46% (Sharpe -0.24; positive = its names lagged the market); long share 196%. Raw: long 8.79%, short -8.30%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 113% | 0.56% | 0.51 | 0.32 |
| mid | -94% | -0.47% | -0.36 | 0.34 |
| high | 81% | 0.40% | 0.37 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BLI@2004-01-02 | BIG | -0.102% | -20.6% | 1680 |
| TTC@2004-01-02 | TTC | -0.092% | -18.5% | 1683 |
| CPRT@2004-01-02 | CPRT | -0.091% | -18.3% | 1686 |
| FLEX@2004-01-02 | FLEX | 0.089% | 18.0% | 1677 |
| AVAV@2007-01-23 | AVAV | 0.085% | 17.1% | 1664 |
| SMG@2004-01-02 | SMG | -0.083% | -16.8% | 1614 |
| LAKE@2004-01-02 | LAKE | 0.081% | 16.4% | 258 |
| WDFC@2004-01-02 | WDFC | 0.075% | 15.2% | 1636 |
| SMTC@2004-01-02 | SMTC | 0.070% | 14.2% | 1687 |
| MU@2004-01-02 | MU | -0.066% | -13.3% | 1676 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-10-14 | BOFI@2005-03-15 | BOFI | -0.02144 | -30.2% | 0.6473% | 13.1% |  |
| 2021-01-27 | CVM@2004-01-02 | CVM | -0.00832 | 72.5% | -0.6036% | -12.2% |  |
| 2018-10-29 | RHAT@2004-01-02 | RHT | -0.01102 | 45.4% | -0.5000% | -10.1% |  |
| 2018-01-30 | SMG@2004-01-02 | SMG | 0.03223 | -14.2% | -0.4574% | -9.2% |  |
| 2015-10-15 | BOFI@2005-03-15 | BOFI | -0.02253 | 19.4% | -0.4370% | -8.8% |  |
| 2016-01-29 | COHR@2004-01-02 | COHR | -0.01717 | 23.6% | -0.4045% | -8.2% |  |
| 2015-10-27 | RAD@2004-01-02 | RAD | -0.00939 | 42.6% | -0.4001% | -8.1% |  |
| 2019-07-25 | WRLD@2004-01-02 | WRLD | -0.01444 | -24.9% | 0.3592% | 7.2% |  |
| 2012-07-26 | QSII@2004-01-02 | QSII | -0.01004 | -32.5% | 0.3262% | 6.6% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00273 | 114.4% | -0.3123% | -6.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.06 | -0.12 | 0.07 |

## Trials

Trials in this window, every evaluation counted: **10,642**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
