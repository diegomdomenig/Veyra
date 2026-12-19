# r2_nw39_channel_reaction_drift__posthoc_mgt_con

Post-hoc: +z on management and contracts articles only (the two groups whose ex drift had t above 1 with the fixed sign).

Family NW, catalogue idea NW39; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.31** |
| Sharpe, gross, unsmoothed | 0.31 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.53 / 0.53 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.35 / 0.35 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 2% / 16% / -25% |
| rank IC (1 session ahead), mean | 0.0010 |
| IC information ratio, annualised | 0.72 |
| IC t-stat (Newey-West, 10 lags) | 2.29 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0061 / 2.53 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.97 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.00 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.30 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.63 |
| Sharpe, net, traded one session later | -0.32 |
| Sharpe, net of the cost model ($100M) | -0.73 |
| annual return, net of 5 bps | -0.81% |
| daily turnover | 4.4% |
| cost-model cost a year | 1.72% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.30% / 0.25% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.31 | 0.32 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.31 | 0.32 |
| residual Sharpe after momentum and reversal | 0.53 | 0.55 |
| Sharpe, gross, returns clipped at ±30% | 0.35 | 0.38 |
| rank IC x 100 | 0.10 | 0.07 |
| IC t-stat | 2.29 | 1.67 |
| P&L t-stat, gross, unsmoothed | 0.97 | 1.00 |
| Sharpe, gross, best-net half-life | -0.00 | -0.01 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.30 | -0.26 |
| best-net half-life | 60 | 60 |
| style R² | 0.12 | 0.14 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.31 | **0.53** | 0.08 | -0.55 | 0.08 |
| unsmoothed (h0) | 0.31 | 0.53 | 0.08 | -0.55 | 0.08 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.05 | 0.08 | 0.01 | -0.04 | -0.03 | 0.33 | 0.01 | 0.14 | 0.04 | -0.14 | -0.13 | -0.13 | -0.07 | 0.07 | 0.12 | -0.34 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.63 | 0.31 | -4.59% | 6.58% | 52.2% |
| 2 | -0.48 | 0.15 | -2.86% | 3.50% | 27.8% |
| 5 | -0.51 | -0.00 | -2.49% | 2.23% | 17.7% |
| 10 | -0.47 | -0.04 | -1.87% | 1.47% | 11.7% |
| 20 | -0.41 | -0.05 | -1.35% | 0.95% | 7.5% |
| 40 | -0.32 | -0.00 | -0.91% | 0.65% | 5.2% |
| 60 | -0.30 | -0.00 | -0.81% | 0.55% | 4.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.10 | 0.11 | 0.11 | 0.05 | 0.02 | 0.03 | 0.08 | -0.01 | 0.00 | -0.00 | 0.02 | 0.03 | 0.06 | 0.08 | 0.08 | 0.03 | 0.04 | 0.07 | 0.04 | 0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.27 | 0.98 | 0.01 | 0.98 | 0.01 | -0.17 | -0.55 |
| 2013 | 0.15 | -0.78 | -1.99 | -0.78 | -1.99 | 0.98 | 0.62 |
| 2014 | -0.08 | 0.34 | -1.05 | 0.34 | -1.05 | -0.89 | -1.16 |
| 2015 | 0.05 | 1.45 | 0.29 | 1.45 | 0.29 | 0.54 | 0.15 |
| 2016 | 0.09 | -0.15 | -0.94 | -0.15 | -0.94 | -1.18 | -1.57 |
| 2017 | 0.29 | 0.85 | -0.36 | 0.85 | -0.36 | 1.28 | 0.95 |
| 2018 | -0.03 | -0.49 | -1.48 | -0.49 | -1.48 | 0.98 | 0.68 |
| 2019 | 0.23 | -0.29 | -1.33 | -0.29 | -1.33 | -1.46 | -1.76 |
| 2020 | -0.02 | 0.89 | 0.30 | 0.89 | 0.30 | -0.12 | -0.38 |
| 2021 | 0.04 | 0.15 | -0.75 | 0.15 | -0.75 | 0.19 | -0.04 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.31

- Top 1% of name-days: 2% of the gross P&L (16% of the absolute contributions); top 10 names: -25%.
- Returns clipped at ±30%: gross Sharpe 0.35 (return a year 2.41% against 2.23%).
- Against the market: long side 1.49% a year (Sharpe 0.27), short side 0.67% (Sharpe 0.12; positive = its names lagged the market); long share 69%. Raw: long 8.98%, short -6.74%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 59% | 1.31% | 0.33 | 0.23 |
| mid | 66% | 1.48% | 0.31 | 0.28 |
| high | -25% | -0.56% | -0.12 | 0.47 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AER@2006-11-21 | AER | 0.539% | 24.1% | 49 |
| MDR@2004-01-02 | MDR | -0.466% | -20.9% | 168 |
| CSIQ@2006-11-09 | CSIQ | -0.418% | -18.7% | 370 |
| WFII@2004-01-02 | KTOS | 0.378% | 16.9% | 506 |
| MMR@2004-01-02 | MMR | -0.373% | -16.7% | 20 |
| FSLR@2006-11-17 | FSLR | 0.331% | 14.8% | 285 |
| AL@2011-04-19 | AL | -0.330% | -14.8% | 280 |
| IMMU@2004-01-02 | IMMU | 0.329% | 14.8% | 60 |
| NVAX@2004-01-02 | NVAX | -0.285% | -12.8% | 121 |
| BA@2004-01-02 | BA | -0.273% | -12.2% | 1443 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-09-19 | AVII@2004-01-02 | SRPT | 0.08344 | 73.9% | 6.1627% | 27.6% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | -0.04881 | 87.0% | -4.2467% | -19.0% |  |
| 2020-05-18 | GLNG@2004-01-02 | GLNG | 0.11424 | 26.1% | 2.9766% | 13.3% |  |
| 2020-03-24 | AL@2011-04-19 | AL | -0.06270 | 45.4% | -2.8441% | -12.8% |  |
| 2020-05-18 | MTSC@2004-01-02 | MTSC | -0.11424 | 23.6% | -2.7009% | -12.1% |  |
| 2020-03-12 | AER@2006-11-21 | AER | -0.07712 | -32.9% | 2.5405% | 11.4% |  |
| 2021-08-04 | ARCT@2017-11-16 | ARCT | 0.09346 | -23.2% | -2.1644% | -9.7% |  |
| 2020-10-21 | CSIQ@2006-11-09 | CSIQ | 0.17212 | -10.4% | -1.7985% | -8.1% |  |
| 2020-12-28 | VTIQ@2018-06-11 | NKLA | -0.09230 | 19.3% | -1.7822% | -8.0% |  |
| 2012-07-31 | LOGM@2009-07-01 | LOGM | -0.07675 | -22.3% | 1.7119% | 7.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.24 | 0.09 | 0.02 |

## Trials

Trials in this window, every evaluation counted: **77,492**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
