# r2_fc35_inventory_surprise_10q__rneg

The main where the release's revenue_sue <= 0 (prediction: stronger); other names neutral; no position on sessions with fewer than 30 live names.

Family FU-C, catalogue idea FC35; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.45** |
| Sharpe, gross, unsmoothed | 0.45 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.45 / 0.45 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.40 / 0.40 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 87% / 13% / 48% |
| rank IC (1 session ahead), mean | 0.0005 |
| IC information ratio, annualised | 0.42 |
| IC t-stat (Newey-West, 10 lags) | 1.15 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0008 / 0.34 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.35 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.31 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.06 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.14 |
| Sharpe, net, traded one session later | -0.14 |
| Sharpe, net of the cost model ($100M) | -1.11 |
| annual return, net of 5 bps | -0.19% |
| daily turnover | 7.4% |
| cost-model cost a year | 4.29% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.37% / 1.32% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 86% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.45 | 0.46 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.45 | 0.46 |
| residual Sharpe after momentum and reversal | 0.45 | 0.43 |
| Sharpe, gross, returns clipped at ±30% | 0.40 | 0.45 |
| rank IC x 100 | 0.05 | 0.07 |
| IC t-stat | 1.15 | 1.49 |
| P&L t-stat, gross, unsmoothed | 1.35 | 1.39 |
| Sharpe, gross, best-net half-life | 0.31 | 0.38 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.06 | 0.04 |
| best-net half-life | 5 | 5 |
| style R² | 0.02 | 0.02 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.45 | **0.45** | 0.04 | -0.02 | 0.00 |
| unsmoothed (h0) | 0.45 | 0.45 | 0.04 | -0.02 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.03 | 0.01 | -0.07 | 0.06 | -0.02 | 0.04 | 0.02 | -0.05 | 0.01 | 0.02 | -0.04 | -0.01 | -0.01 | 0.04 | 0.02 | -0.03 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.14 | 0.45 | -0.51% | 1.87% | 14.8% |
| 2 | -0.15 | 0.28 | -0.51% | 1.22% | 9.7% |
| 5 | -0.06 | 0.31 | -0.19% | 0.93% | 7.4% |
| 10 | -0.21 | 0.09 | -0.63% | 0.66% | 5.3% |
| 20 | -0.30 | -0.04 | -0.83% | 0.48% | 3.8% |
| 40 | -0.39 | -0.15 | -1.02% | 0.39% | 3.1% |
| 60 | -0.42 | -0.18 | -1.04% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.05 | 0.06 | 0.05 | 0.02 | 0.01 | -0.01 | -0.01 | -0.01 | -0.01 | -0.01 | -0.01 | -0.02 | -0.00 | -0.02 | -0.01 | -0.02 | -0.03 | 0.01 | 0.01 | 0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.30 | 1.40 | 1.05 | 1.40 | 1.05 | 1.62 | 1.39 |
| 2013 | -0.06 | -0.33 | -0.96 | -0.33 | -0.96 | -0.11 | -0.61 |
| 2014 | 0.27 | 1.70 | 1.00 | 1.70 | 1.00 | 1.28 | 0.93 |
| 2015 | 0.07 | 0.75 | 0.04 | 0.75 | 0.04 | 0.60 | 0.16 |
| 2016 | 0.08 | -0.06 | -0.88 | -0.06 | -0.88 | 0.20 | -0.31 |
| 2017 | 0.13 | 0.27 | -0.40 | 0.27 | -0.40 | -0.53 | -0.97 |
| 2018 | -0.09 | 0.62 | 0.18 | 0.62 | 0.18 | 0.76 | 0.49 |
| 2019 | -0.10 | -1.05 | -1.74 | -1.05 | -1.74 | -1.04 | -1.48 |
| 2020 | -0.10 | 0.67 | 0.08 | 0.67 | 0.08 | -0.16 | -0.58 |
| 2021 | 0.20 | 0.76 | 0.27 | 0.76 | 0.27 | 0.34 | 0.03 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.45

- Top 1% of name-days: 87% of the gross P&L (13% of the absolute contributions); top 10 names: 48%.
- Returns clipped at ±30%: gross Sharpe 0.40 (return a year 1.36% against 1.58%).
- Against the market: long side -0.00% a year (Sharpe -0.00), short side 1.56% (Sharpe 0.42; positive = its names lagged the market); long share -0%. Raw: long 7.15%, short -5.57%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 78% | 1.23% | 0.50 | 0.31 |
| mid | -29% | -0.46% | -0.19 | 0.27 |
| high | 51% | 0.80% | 0.41 | 0.29 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| OIS@2004-01-02 | OIS | 0.253% | 16.0% | 907 |
| GTI@2004-01-02 |  | 0.236% | 15.0% | 249 |
| PLCE@2004-01-02 | PLCE | -0.217% | -13.8% | 639 |
| ANF@2004-01-02 | ANF | -0.206% | -13.1% | 883 |
| GBX@2004-01-02 | GBX | 0.189% | 12.0% | 256 |
| FSLR@2006-11-17 | FSLR | 0.177% | 11.2% | 473 |
| AMAT@2004-01-02 | AMAT | -0.170% | -10.8% | 347 |
| JOYG@2004-01-02 |  | 0.167% | 10.6% | 605 |
| AAOI@2013-09-26 | AAOI | 0.161% | 10.2% | 456 |
| GCO@2004-01-02 | GCO | 0.159% | 10.1% | 624 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-11-04 | GTI@2004-01-02 | GTI | 0.07860 | 15.8% | 1.2398% | 7.9% |  |
| 2018-04-10 | PAY@2005-04-29 | PAY | 0.02359 | 51.9% | 1.2237% | 7.8% |  |
| 2018-06-20 | ANIK@2004-01-02 | ANIK | -0.02993 | -37.6% | 1.1259% | 7.2% |  |
| 2013-04-30 | OIS@2004-01-02 | OIS | 0.06693 | 16.7% | 1.1210% | 7.1% |  |
| 2020-01-16 | SIG@2004-11-16 | SIG | 0.02715 | 40.2% | 1.0914% | 6.9% |  |
| 2018-11-01 | TRN@2004-01-02 | TRN | -0.05164 | -20.4% | 1.0546% | 6.7% |  |
| 2020-01-27 | VIVO@2004-01-02 | VIVO | 0.05079 | 20.7% | 1.0498% | 6.7% |  |
| 2020-01-31 | NAV@2004-01-02 | NAV | 0.01842 | 52.1% | 0.9604% | 6.1% |  |
| 2018-01-09 | EXPR@2010-05-13 | EXPR | -0.04548 | -20.2% | 0.9205% | 5.9% |  |
| 2017-10-12 | EXPR@2010-05-13 | EXPR | -0.10165 | -8.3% | 0.8405% | 5.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.07 | 0.02 | 0.07 |

## Trials

Trials in this window, every evaluation counted: **85,276**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
