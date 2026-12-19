# r2_an52_pt_batch_relative__u_ctrl_raw

Control: the raw upside at issue U (not relative) of u's batch items, DECAY 42.

Family AN, catalogue idea AN52; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.57** |
| Sharpe, gross, unsmoothed | 0.57 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.45 / 0.45 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.66 / 0.66 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 33% / 20% / -1% |
| rank IC (1 session ahead), mean | 0.0005 |
| IC information ratio, annualised | 0.37 |
| IC t-stat (Newey-West, 10 lags) | 1.18 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0046 / 2.86 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.76 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.41 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.17 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.16 |
| Sharpe, net, traded one session later | 0.15 |
| Sharpe, net of the cost model ($100M) | -0.06 |
| annual return, net of 5 bps | 0.62% |
| daily turnover | 5.0% |
| cost-model cost a year | 1.48% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.73% / 0.76% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.57 | 0.65 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.57 | 0.65 |
| residual Sharpe after momentum and reversal | 0.45 | 0.54 |
| Sharpe, gross, returns clipped at ±30% | 0.66 | 0.73 |
| rank IC x 100 | 0.05 | 0.07 |
| IC t-stat | 1.18 | 1.45 |
| P&L t-stat, gross, unsmoothed | 1.76 | 2.00 |
| Sharpe, gross, best-net half-life | 0.41 | 0.57 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.17 | 0.38 |
| best-net half-life | 20 | 20 |
| style R² | 0.05 | 0.16 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.57 | **0.45** | 0.05 | 0.19 | 0.02 |
| unsmoothed (h0) | 0.57 | 0.45 | 0.05 | 0.19 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | 0.06 | 0.09 | -0.01 | 0.02 | 0.06 | 0.04 | -0.14 | 0.09 | -0.07 | -0.12 | -0.04 | -0.08 | -0.06 | 0.10 | 0.05 | 0.06 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.16 | 0.57 | 0.85% | 1.92% | 15.3% |
| 2 | 0.13 | 0.44 | 0.64% | 1.35% | 10.7% |
| 5 | 0.15 | 0.42 | 0.69% | 1.06% | 8.4% |
| 10 | 0.17 | 0.43 | 0.72% | 0.83% | 6.6% |
| 20 | 0.17 | 0.41 | 0.62% | 0.63% | 5.0% |
| 40 | 0.11 | 0.34 | 0.32% | 0.48% | 3.8% |
| 60 | 0.05 | 0.29 | 0.15% | 0.42% | 3.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.05 | 0.03 | 0.06 | 0.07 | 0.09 | 0.10 | 0.07 | 0.08 | 0.08 | 0.07 | 0.10 | 0.10 | 0.10 | 0.09 | 0.09 | 0.08 | 0.04 | 0.05 | 0.05 | 0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.12 | -0.63 | -0.93 | -0.63 | -0.93 | -0.49 | -0.66 |
| 2013 | -0.21 | -0.30 | -0.95 | -0.30 | -0.95 | -1.40 | -1.71 |
| 2014 | 0.16 | 0.92 | 0.41 | 0.92 | 0.41 | 1.38 | 1.09 |
| 2015 | -0.13 | 0.15 | -0.24 | 0.15 | -0.24 | 0.27 | 0.02 |
| 2016 | 0.16 | 0.60 | 0.23 | 0.60 | 0.23 | -0.22 | -0.44 |
| 2017 | 0.17 | 0.57 | 0.29 | 0.57 | 0.29 | 0.10 | -0.13 |
| 2018 | -0.21 | 0.31 | -0.34 | 0.31 | -0.34 | 1.48 | 1.19 |
| 2019 | 0.11 | 2.50 | 1.89 | 2.50 | 1.89 | 2.02 | 1.71 |
| 2020 | 0.16 | 1.34 | 0.94 | 1.34 | 0.94 | 0.99 | 0.76 |
| 2021 | 0.21 | 1.64 | 1.04 | 1.64 | 1.04 | 0.83 | 0.56 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.57

- Top 1% of name-days: 33% of the gross P&L (20% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe 0.66 (return a year 2.96% against 3.02%).
- Against the market: long side -0.03% a year (Sharpe -0.01), short side 3.05% (Sharpe 0.60; positive = its names lagged the market); long share -1%. Raw: long 7.84%, short -4.83%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 52% | 1.56% | 0.55 | 0.11 |
| mid | 35% | 1.07% | 0.32 | 0.27 |
| high | 13% | 0.39% | 0.11 | 0.63 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| INSM@2004-01-02 | INSM | 0.685% | 22.7% | 361 |
| VVUS@2004-01-02 | VVUS | -0.638% | -21.1% | 190 |
| WLL@2004-01-02 | WLL | -0.562% | -18.6% | 1100 |
| VRX@2004-01-02 | BHC | 0.409% | 13.5% | 599 |
| RIG@2004-01-02 | RIG | 0.373% | 12.4% | 784 |
| DVN@2004-01-02 | DVN | -0.293% | -9.7% | 1524 |
| BLUE@2013-06-19 | BLUE | -0.280% | -9.3% | 591 |
| LPI@2011-12-15 | LPI | 0.272% | 9.0% | 472 |
| KMRT@2004-01-02 | SHLD | -0.225% | -7.5% | 42 |
| HP@2004-01-02 | HP | 0.217% | 7.2% | 1182 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.04684 | 119.6% | 5.6024% | 18.6% |  |
| 2012-02-23 | VVUS@2004-01-02 | VVUS | -0.07161 | 77.5% | -5.5527% | -18.4% |  |
| 2015-12-07 | BLUE@2013-06-19 | BLUE | 0.05416 | -37.5% | -2.0333% | -6.7% |  |
| 2015-11-02 | HPQ@2004-01-02 | HPQ | -0.03236 | -48.7% | 1.5760% | 5.2% |  |
| 2017-05-02 | THC@2004-01-02 | THC | 0.07079 | 21.6% | 1.5264% | 5.1% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.01225 | 112.4% | -1.3765% | -4.6% |  |
| 2012-02-24 | VVUS@2004-01-02 | VVUS | -0.07552 | 18.2% | -1.3709% | -4.5% |  |
| 2012-03-28 | AMLN@2004-01-02 | AMLN | -0.02467 | 54.5% | -1.3430% | -4.5% |  |
| 2017-08-08 | FGEN@2014-11-14 | FGEN | 0.02687 | 48.2% | 1.2954% | 4.3% |  |
| 2016-01-25 | OVAS@2013-04-30 | OVAS | -0.07733 | -15.2% | 1.1759% | 3.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.16 | 0.09 | 0.03 |

## Trials

Trials in this window, every evaluation counted: **93,305**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
