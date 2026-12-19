# r2_fc31_cfo_resid_10q__gap2

The main where the 10-Q came 2 or more business days after the release (FC31 e); other names neutral.

Family FU-C, catalogue idea FC31; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.81** |
| Sharpe, gross, unsmoothed | 0.81 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.77 / 0.77 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.84 / 0.84 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 13% / 22% / -5% |
| rank IC (1 session ahead), mean | 0.0026 |
| IC information ratio, annualised | 2.03 |
| IC t-stat (Newey-West, 10 lags) | 6.00 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0077 / 4.24 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.50 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.36 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.19 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.46 |
| Sharpe, net, traded one session later | -0.22 |
| Sharpe, net of the cost model ($100M) | -0.60 |
| annual return, net of 5 bps | -0.25% |
| daily turnover | 3.7% |
| cost-model cost a year | 1.00% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.81% / -0.34% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 97% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.81 | 0.57 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.81 | 0.57 |
| residual Sharpe after momentum and reversal | 0.77 | 0.58 |
| Sharpe, gross, returns clipped at ±30% | 0.84 | 0.59 |
| rank IC x 100 | 0.26 | 0.26 |
| IC t-stat | 6.00 | 5.75 |
| P&L t-stat, gross, unsmoothed | 2.50 | 1.74 |
| Sharpe, gross, best-net half-life | 0.36 | 0.24 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.19 | -0.24 |
| best-net half-life | 40 | 40 |
| style R² | 0.09 | 0.13 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.81 | **0.77** | 0.07 | 0.01 | 0.01 |
| unsmoothed (h0) | 0.81 | 0.77 | 0.07 | 0.01 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.05 | -0.01 | 0.05 | -0.02 | -0.10 | 0.24 | 0.02 | 0.07 | 0.07 | -0.03 | -0.08 | 0.01 | -0.07 | 0.13 | 0.09 | -0.18 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.46 | 0.81 | -1.41% | 3.66% | 29.0% |
| 2 | -0.65 | 0.25 | -1.75% | 2.17% | 17.2% |
| 5 | -0.62 | 0.21 | -1.20% | 1.36% | 10.8% |
| 10 | -0.40 | 0.36 | -0.59% | 0.86% | 6.8% |
| 20 | -0.29 | 0.33 | -0.39% | 0.59% | 4.6% |
| 40 | -0.19 | 0.36 | -0.25% | 0.46% | 3.7% |
| 60 | -0.19 | 0.32 | -0.25% | 0.42% | 3.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.26 | 0.19 | 0.18 | 0.16 | 0.15 | 0.13 | 0.11 | 0.13 | 0.13 | 0.14 | 0.09 | 0.09 | 0.07 | 0.07 | 0.07 | 0.07 | 0.06 | 0.08 | 0.14 | 0.13 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.23 | 1.43 | -0.03 | 1.43 | -0.03 | 1.70 | 1.24 |
| 2013 | 0.14 | -0.13 | -1.88 | -0.13 | -1.88 | -1.11 | -1.82 |
| 2014 | 0.07 | -0.40 | -1.90 | -0.40 | -1.90 | -0.21 | -0.81 |
| 2015 | 0.28 | 2.11 | 0.69 | 2.11 | 0.69 | 2.00 | 1.39 |
| 2016 | 0.28 | 1.54 | 0.18 | 1.54 | 0.18 | 1.34 | 0.74 |
| 2017 | 0.51 | 1.98 | 0.49 | 1.98 | 0.49 | 0.01 | -0.56 |
| 2018 | 0.28 | -0.18 | -1.48 | -0.18 | -1.48 | 1.12 | 0.58 |
| 2019 | 0.44 | 1.02 | -0.36 | 1.02 | -0.36 | -1.22 | -1.86 |
| 2020 | 0.09 | 0.54 | -0.27 | 0.54 | -0.27 | -1.71 | -2.14 |
| 2021 | 0.30 | 0.78 | -0.49 | 0.78 | -0.49 | 1.88 | 1.36 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.81

- Top 1% of name-days: 13% of the gross P&L (22% of the absolute contributions); top 10 names: -5%.
- Returns clipped at ±30%: gross Sharpe 0.84 (return a year 2.54% against 2.49%).
- Against the market: long side 0.82% a year (Sharpe 0.26), short side 1.68% (Sharpe 0.52; positive = its names lagged the market); long share 33%. Raw: long 7.93%, short -5.44%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 23% | 0.58% | 0.30 | 0.26 |
| mid | -16% | -0.40% | -0.18 | 0.28 |
| high | 93% | 2.31% | 1.03 | 0.43 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SFIX@2017-11-17 | SFIX | 0.329% | 13.2% | 36 |
| DDS@2004-01-02 | DDS | 0.224% | 9.0% | 791 |
| EXPR@2010-05-13 | EXPR | -0.195% | -7.8% | 463 |
| CPAA@2016-09-15 | SMPL | -0.192% | -7.7% | 87 |
| GIII@2004-01-02 | GIII | 0.190% | 7.6% | 660 |
| KBH@2004-01-02 | KBH | 0.188% | 7.6% | 696 |
| RSC@2004-01-02 | REX | -0.188% | -7.5% | 477 |
| FUL@2004-01-02 | FUL | -0.168% | -6.7% | 546 |
| DRI@2004-01-02 | DRI | -0.163% | -6.5% | 576 |
| AMBA@2012-10-10 | AMBA | -0.158% | -6.4% | 573 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-10-29 | RHAT@2004-01-02 | RHT | -0.02328 | 45.4% | -1.0563% | -4.2% |  |
| 2020-10-22 | CMN@2004-01-02 | CMD | 0.11662 | 8.1% | 0.9491% | 3.8% |  |
| 2020-04-06 | DDS@2004-01-02 | DDS | 0.02371 | 38.4% | 0.9099% | 3.7% |  |
| 2020-04-06 | LE@2014-04-07 | LE | 0.03191 | 27.9% | 0.8897% | 3.6% |  |
| 2020-04-17 | LE@2014-04-07 | LE | 0.04694 | 18.8% | 0.8844% | 3.6% |  |
| 2020-06-30 | CTRN@2005-05-18 | CTRN | 0.03132 | 27.1% | 0.8485% | 3.4% |  |
| 2020-07-15 | VVI@2004-01-02 | VVI | 0.10895 | 7.4% | 0.8022% | 3.2% |  |
| 2020-07-21 | CPAA@2016-09-15 | SMPL | -0.15118 | 5.3% | -0.7943% | -3.2% |  |
| 2020-04-29 | TCBI@2004-01-02 | TCBI | 0.07057 | 11.0% | 0.7730% | 3.1% |  |
| 2018-05-01 | PNR@2004-01-02 | PNR | -0.02123 | -33.4% | 0.7086% | 2.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.24 | 0.16 | 0.40 |

## Trials

Trials in this window, every evaluation counted: **73,985**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
