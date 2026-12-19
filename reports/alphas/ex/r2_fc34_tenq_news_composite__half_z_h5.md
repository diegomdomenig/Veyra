# r2_fc34_tenq_news_composite__half_z_h5

__half_h5 with a winsorised z-score instead of rank.

Family FU-C, catalogue idea FC34; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.81** |
| Sharpe, gross, unsmoothed | 1.81 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.81 / 1.81 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.86 / 1.86 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 18% / 21% / 3% |
| rank IC (1 session ahead), mean | 0.0052 |
| IC information ratio, annualised | 3.69 |
| IC t-stat (Newey-West, 10 lags) | 6.49 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0215 / 6.82 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 5.14 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.84 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.41 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.21 |
| Sharpe, net, traded one session later | 0.29 |
| Sharpe, net of the cost model ($100M) | -0.05 |
| annual return, net of 5 bps | 0.65% |
| daily turnover | 3.4% |
| cost-model cost a year | 1.15% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.02% / 0.30% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 39% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.81 | 1.56 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.81 | 1.56 |
| residual Sharpe after momentum and reversal | 1.81 | 1.59 |
| Sharpe, gross, returns clipped at ±30% | 1.86 | 1.61 |
| rank IC x 100 | 0.52 | 0.48 |
| IC t-stat | 6.49 | 6.14 |
| P&L t-stat, gross, unsmoothed | 5.14 | 4.51 |
| Sharpe, gross, best-net half-life | 0.84 | 0.74 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.41 | 0.35 |
| best-net half-life | 40 | 40 |
| style R² | 0.09 | 0.09 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.81 | **1.81** | 0.03 | -0.01 | 0.00 |
| unsmoothed (h0) | 1.81 | 1.81 | 0.03 | -0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.05 | -0.05 | 0.02 | -0.03 | -0.07 | 0.10 | 0.10 | -0.14 | 0.04 | 0.02 | -0.02 | 0.04 | 0.02 | 0.12 | 0.09 | 0.55 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.21 | 1.81 | 0.57% | 4.23% | 33.6% |
| 2 | 0.36 | 1.50 | 0.83% | 2.53% | 20.1% |
| 5 | 0.03 | 1.08 | 0.06% | 1.77% | 14.1% |
| 10 | -0.04 | 0.99 | -0.07% | 1.51% | 12.0% |
| 20 | 0.20 | 0.79 | 0.31% | 0.64% | 5.1% |
| 40 | 0.41 | 0.84 | 0.65% | 0.43% | 3.4% |
| 60 | 0.39 | 0.79 | 0.65% | 0.40% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.52 | 0.37 | 0.26 | 0.21 | 0.17 | 0.17 | 0.18 | 0.05 | 0.05 | 0.10 | 0.10 | 0.14 | 0.14 | 0.08 | 0.02 | -0.13 | -0.07 | 0.05 | -0.04 | 0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.39 | 0.62 | -1.36 | 0.62 | -1.36 | 2.61 | 2.25 |
| 2013 | 0.37 | 1.45 | -0.50 | 1.45 | -0.50 | 1.65 | 1.10 |
| 2014 | 0.29 | 1.67 | -0.17 | 1.67 | -0.17 | 1.57 | 1.05 |
| 2015 | 0.58 | 2.95 | 1.16 | 2.95 | 1.16 | 2.90 | 2.42 |
| 2016 | 0.64 | 2.23 | 0.59 | 2.23 | 0.59 | 0.41 | -0.09 |
| 2017 | 1.22 | 4.25 | 2.30 | 4.25 | 2.30 | 0.52 | 0.10 |
| 2018 | 0.77 | 3.44 | 2.03 | 3.44 | 2.03 | 1.42 | 0.98 |
| 2019 | 0.42 | 0.99 | -0.91 | 0.99 | -0.91 | -0.63 | -1.09 |
| 2020 | 0.31 | -0.16 | -1.20 | -0.16 | -1.20 | -2.60 | -2.98 |
| 2021 | 0.53 | 2.08 | 0.29 | 2.08 | 0.29 | 1.76 | 1.37 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.81

- Top 1% of name-days: 18% of the gross P&L (21% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe 1.86 (return a year 4.93% against 4.90%).
- Against the market: long side 3.54% a year (Sharpe 1.66), short side 1.36% (Sharpe 0.58; positive = its names lagged the market); long share 72%. Raw: long 4.88%, short 0.02%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 68% | 3.33% | 1.83 | 0.11 |
| mid | 8% | 0.39% | 0.24 | 0.12 |
| high | 24% | 1.17% | 0.80 | 0.16 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CTRN@2005-05-18 | CTRN | 0.256% | 5.2% | 64 |
| REVG@2017-01-27 | REVG | -0.147% | -3.0% | 27 |
| JWN@2004-01-02 | JWN | 0.145% | 3.0% | 90 |
| MIK@2014-06-27 | MIK | 0.143% | 2.9% | 53 |
| OMER@2009-10-08 | OMER | 0.134% | 2.7% | 133 |
| ENTA@2013-03-21 | ENTA | 0.127% | 2.6% | 107 |
| CREE@2004-01-02 | WOLF | -0.123% | -2.5% | 96 |
| CLB@2004-01-02 | CLB | -0.123% | -2.5% | 145 |
| EXPR@2010-05-13 | EXPR | -0.121% | -2.5% | 54 |
| LE@2014-04-07 | LE | -0.121% | -2.5% | 62 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-06-13 | EXPR@2010-05-13 | EXPR | -0.08287 | 21.4% | -1.7735% | -3.6% |  |
| 2015-08-18 | OMER@2009-10-08 | OMER | 0.01457 | 72.0% | 1.0491% | 2.1% |  |
| 2020-03-13 | REGI@2012-01-19 | REGI | -0.02188 | 46.8% | -1.0248% | -2.1% |  |
| 2020-03-12 | COHU@2004-01-02 | COHU | 0.06071 | -16.5% | -1.0043% | -2.1% |  |
| 2016-03-15 | SCMP@2007-08-02 | SCMP | -0.10193 | -9.2% | 0.9358% | 1.9% |  |
| 2019-09-09 | MIK@2014-06-27 | MIK | 0.05418 | 16.5% | 0.8937% | 1.8% |  |
| 2020-03-13 | BXC@2004-12-14 | BXC | -0.03808 | 22.9% | -0.8731% | -1.8% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | -0.00875 | 95.9% | -0.8396% | -1.7% |  |
| 2019-09-06 | LCI@2004-01-02 | LCI | -0.04653 | 15.2% | -0.7089% | -1.4% |  |
| 2021-05-18 | AMTX@2014-06-06 | AMTX | -0.03322 | 20.9% | -0.6958% | -1.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.85 | 0.39 | 0.35 |

## Trials

Trials in this window, every evaluation counted: **84,065**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
