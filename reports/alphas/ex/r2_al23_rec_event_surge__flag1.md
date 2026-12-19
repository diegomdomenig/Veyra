# r2_al23_rec_event_surge__flag1

AL23: FDA recall events per company against its own rate, x = -SURGE(c, lam) = -(c - lam) / sqrt(lam + 1), 0 when c = 0; lam from the 24 months before the window (median own rate where under 12 months of base); ranked within E_fda (approval, trial, device decision or recall in the trailing 1,008 sessions), recomputed monthly; c = class-weighted events (3 I, 1 II, 0.25 III) known in the trailing 6 months; x = -1 where SURGE >= 1, else 0.

Family AL, catalogue idea AL23; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.03** |
| Sharpe, gross, unsmoothed | 1.03 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.98 / 0.98 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.99 / 0.99 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 25% / 22% / 36% |
| rank IC (1 session ahead), mean | 0.0110 |
| IC information ratio, annualised | 1.41 |
| IC t-stat (Newey-West, 10 lags) | 4.53 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0110 / 4.53 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.39 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 1.03 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.84 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.84 |
| Sharpe, net, traded one session later | 0.77 |
| Sharpe, net of the cost model ($100M) | 0.44 |
| annual return, net of 5 bps | 3.09% |
| daily turnover | 3.7% |
| cost-model cost a year | 1.95% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.59% / 2.20% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 12% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.85.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.03 | 0.91 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.03 | 0.91 |
| residual Sharpe after momentum and reversal | 0.98 | 0.84 |
| Sharpe, gross, returns clipped at ±30% | 0.99 | 0.79 |
| rank IC x 100 | 1.10 | 0.36 |
| IC t-stat | 4.53 | 2.40 |
| P&L t-stat, gross, unsmoothed | 3.39 | 3.03 |
| Sharpe, gross, best-net half-life | 1.03 | 0.91 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.84 | 0.78 |
| best-net half-life | 0 | 0 |
| style R² | 0.03 | 0.18 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.03 | **0.98** | 0.10 | 0.01 | 0.01 |
| unsmoothed (h0) | 1.03 | 0.98 | 0.10 | 0.01 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | 0.03 | 0.06 | 0.03 | -0.02 | -0.05 | 0.11 | -0.01 | 0.06 | -0.02 | -0.06 | -0.10 | -0.04 | -0.11 | 0.01 | 0.03 | 0.91 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.84 | 1.03 | 3.09% | 0.47% | 3.7% |
| 2 | 0.83 | 1.00 | 3.03% | 0.42% | 3.3% |
| 5 | 0.80 | 0.97 | 2.96% | 0.39% | 3.1% |
| 10 | 0.76 | 0.92 | 2.80% | 0.37% | 2.9% |
| 20 | 0.67 | 0.82 | 2.42% | 0.34% | 2.7% |
| 40 | 0.48 | 0.64 | 1.68% | 0.32% | 2.5% |
| 60 | 0.35 | 0.50 | 1.17% | 0.31% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 1.10 | 1.08 | 1.08 | 1.09 | 1.08 | 1.06 | 1.03 | 1.01 | 1.02 | 1.03 | 1.01 | 1.01 | 0.96 | 0.96 | 0.93 | 0.91 | 0.90 | 0.90 | 0.90 | 0.90 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | 0.88 | 1.26 | 1.00 | 1.26 | 1.00 | 1.26 | 1.00 |
| 2014 | 1.81 | 1.31 | 1.05 | 1.31 | 1.05 | 1.31 | 1.05 |
| 2015 | 1.27 | 1.50 | 1.31 | 1.50 | 1.31 | 1.50 | 1.31 |
| 2016 | 1.11 | 1.31 | 1.07 | 1.31 | 1.07 | 1.31 | 1.07 |
| 2017 | 0.21 | -1.21 | -1.41 | -1.21 | -1.41 | -1.21 | -1.41 |
| 2018 | 1.27 | 1.75 | 1.53 | 1.75 | 1.53 | 1.75 | 1.53 |
| 2019 | 0.36 | 1.06 | 0.90 | 1.06 | 0.90 | 1.06 | 0.90 |
| 2020 | 1.27 | 2.00 | 1.80 | 2.00 | 1.80 | 2.00 | 1.80 |
| 2021 | 1.68 | 1.11 | 0.93 | 1.11 | 0.93 | 1.11 | 0.93 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.03

- Top 1% of name-days: 25% of the gross P&L (22% of the absolute contributions); top 10 names: 36%.
- Returns clipped at ±30%: gross Sharpe 0.99 (return a year 3.52% against 3.78%).
- Against the market: long side 1.59% a year (Sharpe 0.36), short side 2.20% (Sharpe 0.41; positive = its names lagged the market); long share 42%. Raw: long 8.49%, short -4.71%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 40% | 1.53% | 0.75 | 0.18 |
| mid | 37% | 1.39% | 0.62 | 0.22 |
| high | 23% | 0.86% | 0.36 | 0.50 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RDYN@2006-06-28 | CSII | 0.418% | 11.1% | 1616 |
| ENDP@2004-01-02 | ENDP | 0.247% | 6.5% | 1697 |
| ABT@2004-01-02 | ABT | -0.220% | -5.8% | 2266 |
| LCI@2004-01-02 | LCI | 0.205% | 5.4% | 1639 |
| MNK@2013-07-01 | MNK | 0.191% | 5.0% | 1302 |
| COO@2004-01-02 | COO | 0.175% | 4.6% | 2266 |
| AKN@2004-11-24 | AKRX | 0.173% | 4.6% | 1510 |
| HAE@2004-01-02 | HAE | 0.168% | 4.4% | 2266 |
| HTWR@2009-02-25 |  | 0.164% | 4.3% | 820 |
| IART@2004-01-02 | IART | -0.150% | -4.0% | 2266 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-26 | SPPI@2004-01-02 | SPPI | -0.03248 | -60.0% | 1.9488% | 5.2% |  |
| 2019-08-09 | VRAY@2016-03-31 | VRAY | -0.03103 | -54.0% | 1.6756% | 4.4% |  |
| 2020-09-14 | NABI@2004-01-02 | VXRT | -0.02893 | 46.8% | -1.3537% | -3.6% |  |
| 2017-11-02 | THS@2005-06-28 | THS | -0.02872 | -35.2% | 1.0095% | 2.7% |  |
| 2015-07-01 | BAX@2004-01-02 | BAX | -0.02222 | -44.4% | 0.9873% | 2.6% |  |
| 2019-08-08 | ICUI@2004-01-02 | ICUI | -0.02901 | -33.3% | 0.9650% | 2.6% |  |
| 2019-05-07 | MYL@2004-01-02 | MYL | -0.03745 | -23.8% | 0.8918% | 2.4% |  |
| 2017-05-18 | ELGX@2004-01-02 | ELGX | -0.02367 | -36.7% | 0.8689% | 2.3% |  |
| 2021-07-13 | VIVO@2004-01-02 | VIVO | -0.03614 | -22.9% | 0.8272% | 2.2% |  |
| 2020-03-19 | ITEK@2015-02-18 | RCKT | -0.02449 | 32.9% | -0.8045% | -2.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 1.15 | 1.11 | 0.52 |

## Trials

Trials in this window, every evaluation counted: **76,666**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
