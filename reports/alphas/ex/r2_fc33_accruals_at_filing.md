# r2_fc33_accruals_at_filing

acc = (net_income_q - cfo_q) / mean of assets and assets[1]; acc_s = acc minus the mean of acc[4] and acc[8] (each public by the 10-Q); score -acc_s, held 20 sessions from the 10-Q; other names neutral; no position on sessions with fewer than 50 live names (FC33 a).

Family FU-C, catalogue idea FC33; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.90** |
| Sharpe, gross, unsmoothed | 0.90 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.88 / 0.88 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.89 / 0.89 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 34% / 23% / -19% |
| rank IC (1 session ahead), mean | 0.0018 |
| IC information ratio, annualised | 1.29 |
| IC t-stat (Newey-West, 10 lags) | 4.13 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0046 / 3.51 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.97 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.62 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.14 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.51 |
| Sharpe, net, traded one session later | 0.09 |
| Sharpe, net of the cost model ($100M) | -0.35 |
| annual return, net of 5 bps | 0.20% |
| daily turnover | 3.5% |
| cost-model cost a year | 1.15% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.65% / 0.24% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 96% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.90 | 0.73 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.90 | 0.73 |
| residual Sharpe after momentum and reversal | 0.88 | 0.72 |
| Sharpe, gross, returns clipped at ±30% | 0.89 | 0.72 |
| rank IC x 100 | 0.18 | 0.21 |
| IC t-stat | 4.13 | 4.41 |
| P&L t-stat, gross, unsmoothed | 2.97 | 2.45 |
| Sharpe, gross, best-net half-life | 0.62 | 0.70 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.14 | 0.28 |
| best-net half-life | 60 | 60 |
| style R² | 0.07 | 0.15 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.90 | **0.88** | -0.03 | 0.04 | 0.01 |
| unsmoothed (h0) | 0.90 | 0.88 | -0.03 | 0.04 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.08 | 0.10 | -0.10 | -0.00 | -0.01 | -0.09 | -0.14 | -0.00 | -0.17 | -0.03 | 0.12 | 0.11 | 0.07 | 0.09 | -0.14 | 0.07 | 0.24 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.51 | 0.90 | -1.35% | 3.52% | 28.0% |
| 2 | -0.52 | 0.45 | -1.25% | 2.09% | 16.6% |
| 5 | -0.40 | 0.44 | -0.74% | 1.31% | 10.4% |
| 10 | -0.15 | 0.64 | -0.20% | 0.83% | 6.6% |
| 20 | -0.01 | 0.63 | -0.01% | 0.59% | 4.7% |
| 40 | 0.11 | 0.65 | 0.16% | 0.48% | 3.8% |
| 60 | 0.14 | 0.62 | 0.20% | 0.45% | 3.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.18 | 0.11 | 0.10 | 0.09 | 0.11 | 0.12 | 0.10 | 0.12 | 0.15 | 0.11 | 0.10 | 0.10 | 0.10 | 0.07 | 0.09 | 0.09 | 0.08 | 0.09 | 0.12 | 0.15 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.00 | 2.23 | 0.52 | 2.23 | 0.52 | 1.00 | 0.53 |
| 2013 | 0.15 | 1.30 | -0.29 | 1.30 | -0.29 | 1.02 | 0.30 |
| 2014 | 0.24 | 0.19 | -1.64 | 0.19 | -1.64 | -0.39 | -0.90 |
| 2015 | 0.06 | -0.59 | -2.07 | -0.59 | -2.07 | -0.25 | -0.79 |
| 2016 | 0.42 | 1.21 | -0.13 | 1.21 | -0.13 | 2.21 | 1.69 |
| 2017 | 0.27 | 1.35 | -0.13 | 1.35 | -0.13 | 1.20 | 0.71 |
| 2018 | 0.15 | 1.40 | -0.22 | 1.40 | -0.22 | 2.61 | 2.10 |
| 2019 | 0.23 | 1.40 | -0.30 | 1.40 | -0.30 | 1.90 | 1.34 |
| 2020 | 0.01 | 0.11 | -0.95 | 0.11 | -0.95 | -2.22 | -2.58 |
| 2021 | 0.21 | 1.16 | 0.05 | 1.16 | 0.05 | 1.15 | 0.72 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.90

- Top 1% of name-days: 34% of the gross P&L (23% of the absolute contributions); top 10 names: -19%.
- Returns clipped at ±30%: gross Sharpe 0.89 (return a year 2.34% against 2.41%).
- Against the market: long side 0.19% a year (Sharpe 0.07), short side 2.21% (Sharpe 0.79; positive = its names lagged the market); long share 8%. Raw: long 7.17%, short -4.76%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 64% | 1.54% | 0.89 | 0.29 |
| mid | 5% | 0.13% | 0.07 | 0.30 |
| high | 31% | 0.75% | 0.45 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GCO@2004-01-02 | GCO | -0.173% | -7.2% | 714 |
| PAY@2005-04-29 | PAY | 0.164% | 6.8% | 440 |
| ZUMZ@2005-05-06 | ZUMZ | -0.138% | -5.7% | 656 |
| SFIX@2017-11-17 | SFIX | 0.127% | 5.3% | 171 |
| CODX@2017-07-12 | CODX | -0.125% | -5.2% | 159 |
| AIR@2004-01-02 | AIR | 0.121% | 5.0% | 719 |
| JOYG@2004-01-02 | JOY | -0.118% | -4.9% | 414 |
| PLCE@2004-01-02 | PLCE | -0.115% | -4.8% | 786 |
| EXPR@2010-05-13 | EXPR | -0.101% | -4.2% | 443 |
| VRA@2010-10-21 | VRA | -0.100% | -4.2% | 493 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-10-09 | MW@2004-01-02 | MW | -0.03433 | 27.8% | -0.9537% | -4.0% |  |
| 2021-01-28 | CVM@2004-01-02 | CVM | -0.03980 | -22.4% | 0.8914% | 3.7% |  |
| 2021-01-28 | PETS@2004-01-23 | PETS | -0.03291 | -26.4% | 0.8679% | 3.6% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00457 | 151.2% | 0.6907% | 2.9% |  |
| 2021-01-29 | CVM@2004-01-02 | CVM | -0.02143 | 28.6% | -0.6132% | -2.5% |  |
| 2018-01-05 | FRAN@2011-07-22 | FRAN | -0.02922 | -20.7% | 0.6040% | 2.5% |  |
| 2020-01-13 | CVM@2004-01-02 | CVM | -0.02989 | 20.1% | -0.5993% | -2.5% |  |
| 2019-10-10 | ADTN@2004-01-02 | ADTN | -0.02804 | -19.2% | 0.5397% | 2.2% |  |
| 2020-04-17 | LE@2014-04-07 | LE | 0.02734 | 18.8% | 0.5152% | 2.1% |  |
| 2020-07-15 | HRB@2004-01-02 | HRB | -0.04005 | 12.1% | -0.4855% | -2.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.35 | 0.08 | 0.14 |

## Trials

Trials in this window, every evaluation counted: **80,376**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
