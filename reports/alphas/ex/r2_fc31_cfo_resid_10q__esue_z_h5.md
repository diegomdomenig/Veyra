# r2_fc31_cfo_resid_10q__esue_z_h5

__esue_h5 with a winsorised z-score instead of rank.

Family FU-C, catalogue idea FC31; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **2.38** |
| Sharpe, gross, unsmoothed | 2.38 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 2.40 / 2.40 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 2.42 / 2.42 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 37% / 24% / 18% |
| rank IC (1 session ahead), mean | 0.0067 |
| IC information ratio, annualised | 4.83 |
| IC t-stat (Newey-West, 10 lags) | 8.76 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0264 / 9.57 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 6.74 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 2.38 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.92 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.92 |
| Sharpe, net, traded one session later | -0.42 |
| Sharpe, net of the cost model ($100M) | -6.07 |
| annual return, net of 5 bps | 2.84% |
| daily turnover | 35.6% |
| cost-model cost a year | 32.06% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 4.35% / 3.07% |
| beta to the equal-weighted market | -0.03 |
| universe coverage | 41% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 2.38 | 2.08 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 2.38 | 2.08 |
| residual Sharpe after momentum and reversal | 2.40 | 2.16 |
| Sharpe, gross, returns clipped at ±30% | 2.42 | 2.19 |
| rank IC x 100 | 0.67 | 0.64 |
| IC t-stat | 8.76 | 8.34 |
| P&L t-stat, gross, unsmoothed | 6.74 | 6.04 |
| Sharpe, gross, best-net half-life | 2.38 | 2.08 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.92 | 0.75 |
| best-net half-life | 0 | 0 |
| style R² | 0.05 | 0.06 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 2.38 | **2.40** | 0.04 | -0.04 | 0.00 |
| unsmoothed (h0) | 2.38 | 2.40 | 0.04 | -0.04 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.16 | -0.12 | 0.02 | 0.03 | -0.01 | -0.06 | 0.03 | 0.03 | -0.05 | 0.12 | -0.02 | -0.03 | 0.01 | -0.06 | 0.03 | 0.05 | 1.12 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.92 | 2.38 | 2.84% | 4.48% | 35.6% |
| 2 | 0.16 | 1.20 | 0.44% | 2.69% | 21.3% |
| 5 | -0.06 | 1.02 | -0.10% | 1.80% | 14.3% |
| 10 | -0.10 | 0.90 | -0.17% | 1.44% | 11.4% |
| 20 | 0.40 | 0.96 | 0.64% | 0.64% | 5.1% |
| 40 | 0.39 | 0.80 | 0.66% | 0.45% | 3.6% |
| 60 | 0.41 | 0.79 | 0.72% | 0.42% | 3.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.67 | 0.40 | 0.34 | 0.24 | 0.13 | 0.19 | 0.24 | 0.11 | 0.13 | 0.16 | 0.11 | 0.14 | 0.10 | 0.07 | 0.08 | 0.01 | 0.10 | 0.20 | 0.07 | 0.16 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.62 | 1.55 | -0.51 | 1.55 | -0.51 | 1.55 | -0.51 |
| 2013 | 0.62 | 3.06 | 0.60 | 3.06 | 0.60 | 3.06 | 0.60 |
| 2014 | 0.36 | 2.84 | 0.68 | 2.84 | 0.68 | 2.84 | 0.68 |
| 2015 | 0.75 | 3.49 | 1.49 | 3.49 | 1.49 | 3.49 | 1.49 |
| 2016 | 0.91 | 3.15 | 1.69 | 3.15 | 1.69 | 3.15 | 1.69 |
| 2017 | 1.35 | 4.59 | 2.51 | 4.59 | 2.51 | 4.59 | 2.51 |
| 2018 | 0.90 | 3.28 | 1.85 | 3.28 | 1.85 | 3.28 | 1.85 |
| 2019 | 0.44 | 1.42 | -0.24 | 1.42 | -0.24 | 1.42 | -0.24 |
| 2020 | 0.36 | 2.04 | 1.18 | 2.04 | 1.18 | 2.04 | 1.18 |
| 2021 | 0.40 | 1.40 | 0.14 | 1.40 | 0.14 | 1.40 | 0.14 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 2.38

- Top 1% of name-days: 37% of the gross P&L (24% of the absolute contributions); top 10 names: 18%.
- Returns clipped at ±30%: gross Sharpe 2.42 (return a year 7.47% against 7.43%).
- Against the market: long side 4.35% a year (Sharpe 1.80), short side 3.07% (Sharpe 1.24; positive = its names lagged the market); long share 59%. Raw: long 5.00%, short 2.42%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 61% | 4.54% | 2.05 | 0.12 |
| mid | 20% | 1.50% | 0.83 | 0.13 |
| high | 19% | 1.39% | 0.86 | 0.16 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CTRN@2005-05-18 | CTRN | 0.304% | 4.1% | 78 |
| FLXN@2014-02-12 |  | 0.230% | 3.1% | 52 |
| NAV@2004-01-02 | NAV | 0.218% | 2.9% | 88 |
| ZIXI@2004-01-02 | ZIXI | 0.200% | 2.7% | 9 |
| CMTL@2004-01-02 | CMTL | 0.193% | 2.6% | 105 |
| FRAN@2011-07-22 | FRAN | -0.178% | -2.4% | 59 |
| MIK@2014-06-27 | MIK | 0.173% | 2.3% | 59 |
| DDS@2004-01-02 | DDS | 0.158% | 2.1% | 103 |
| JWN@2004-01-02 | JWN | 0.147% | 2.0% | 103 |
| TROX@2012-06-18 | TROX | -0.139% | -1.9% | 96 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-16 | FLXN@2014-02-12 | FLXN | -0.07868 | -32.2% | 2.5364% | 3.4% |  |
| 2020-03-18 | TROX@2012-06-18 | TROX | 0.09939 | -19.2% | -1.9107% | -2.6% |  |
| 2020-03-16 | CAKE@2004-01-02 | CAKE | -0.04714 | -28.1% | 1.3234% | 1.8% |  |
| 2020-03-19 | HDS@2013-06-27 | HDS | -0.05534 | 23.6% | -1.3071% | -1.8% |  |
| 2019-09-09 | MIK@2014-06-27 | MIK | 0.07031 | 16.5% | 1.1598% | 1.6% |  |
| 2020-03-18 | TRMR@2013-06-27 | TLRA | -0.04978 | -20.7% | 1.0300% | 1.4% |  |
| 2020-03-18 | CHUY@2012-07-24 | CHUY | 0.03175 | -31.1% | -0.9883% | -1.3% |  |
| 2020-03-12 | ZIXI@2004-01-02 | ZIXI | -0.04918 | -18.5% | 0.9114% | 1.2% |  |
| 2016-03-15 | SCMP@2007-08-02 | SCMP | -0.09455 | -9.2% | 0.8680% | 1.2% |  |
| 2020-03-13 | BXC@2004-12-14 | BXC | -0.03630 | 22.9% | -0.8321% | -1.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.96 | 0.49 | 0.54 |

## Trials

Trials in this window, every evaluation counted: **75,392**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
