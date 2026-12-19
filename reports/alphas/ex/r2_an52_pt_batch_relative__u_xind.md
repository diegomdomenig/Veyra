# r2_an52_pt_batch_relative__u_xind

As u with batches across all industries: one broker's targets in one session, at least 6 companies.

Family AN, catalogue idea AN52; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.67** |
| Sharpe, gross, unsmoothed | 0.67 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.56 / 0.56 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.66 / 0.66 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 65% / 21% / 10% |
| rank IC (1 session ahead), mean | 0.0009 |
| IC information ratio, annualised | 0.65 |
| IC t-stat (Newey-West, 10 lags) | 2.05 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0024 / 1.89 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.94 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.67 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.16 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.16 |
| Sharpe, net, traded one session later | -0.10 |
| Sharpe, net of the cost model ($100M) | -0.73 |
| annual return, net of 5 bps | 0.60% |
| daily turnover | 13.4% |
| cost-model cost a year | 5.04% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.49% / 1.06% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.67 | 0.88 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.67 | 0.88 |
| residual Sharpe after momentum and reversal | 0.56 | 0.78 |
| Sharpe, gross, returns clipped at ±30% | 0.66 | 0.89 |
| rank IC x 100 | 0.09 | 0.13 |
| IC t-stat | 2.05 | 2.55 |
| P&L t-stat, gross, unsmoothed | 1.94 | 2.68 |
| Sharpe, gross, best-net half-life | 0.67 | 0.88 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.16 | 0.48 |
| best-net half-life | 0 | 0 |
| style R² | 0.05 | 0.17 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.67 | **0.56** | -0.01 | 0.15 | 0.02 |
| unsmoothed (h0) | 0.67 | 0.56 | -0.01 | 0.15 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.07 | 0.08 | 0.03 | -0.05 | 0.06 | 0.06 | -0.01 | -0.18 | 0.07 | -0.08 | -0.06 | -0.01 | -0.04 | -0.04 | 0.05 | 0.05 | -0.05 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.16 | 0.67 | 0.60% | 1.69% | 13.4% |
| 2 | -0.03 | 0.38 | -0.10% | 1.20% | 9.5% |
| 5 | -0.15 | 0.23 | -0.47% | 0.95% | 7.6% |
| 10 | -0.23 | 0.14 | -0.63% | 0.75% | 5.9% |
| 20 | -0.28 | 0.07 | -0.65% | 0.56% | 4.5% |
| 40 | -0.32 | 0.00 | -0.67% | 0.43% | 3.4% |
| 60 | -0.32 | -0.01 | -0.65% | 0.37% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.09 | 0.05 | 0.04 | 0.02 | 0.02 | 0.02 | 0.00 | 0.02 | 0.01 | 0.03 | 0.05 | 0.06 | 0.08 | 0.07 | 0.09 | 0.10 | 0.10 | 0.08 | 0.10 | 0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.24 | 1.59 | 0.59 | 1.59 | 0.59 | 1.59 | 0.59 |
| 2013 | -0.11 | -0.93 | -1.88 | -0.93 | -1.88 | -0.93 | -1.88 |
| 2014 | 0.28 | 0.76 | 0.09 | 0.76 | 0.09 | 0.76 | 0.09 |
| 2015 | -0.03 | 1.01 | 0.63 | 1.01 | 0.63 | 1.01 | 0.63 |
| 2016 | 0.13 | -0.54 | -1.04 | -0.54 | -1.04 | -0.54 | -1.04 |
| 2017 | 0.02 | 0.90 | 0.64 | 0.90 | 0.64 | 0.90 | 0.64 |
| 2018 | -0.10 | -0.16 | -1.02 | -0.16 | -1.02 | -0.16 | -1.02 |
| 2019 | 0.26 | 1.90 | 1.06 | 1.90 | 1.06 | 1.90 | 1.06 |
| 2020 | 0.12 | 1.16 | 0.64 | 1.16 | 0.64 | 1.16 | 0.64 |
| 2021 | 0.13 | 1.86 | 1.00 | 1.86 | 1.00 | 1.86 | 1.00 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.67

- Top 1% of name-days: 65% of the gross P&L (21% of the absolute contributions); top 10 names: 10%.
- Returns clipped at ±30%: gross Sharpe 0.66 (return a year 2.10% against 2.54%).
- Against the market: long side 1.49% a year (Sharpe 0.40), short side 1.06% (Sharpe 0.34; positive = its names lagged the market); long share 58%. Raw: long 9.33%, short -6.79%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 38% | 0.96% | 0.43 | 0.10 |
| mid | 25% | 0.63% | 0.31 | 0.26 |
| high | 38% | 0.95% | 0.37 | 0.64 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| INSM@2004-01-02 | INSM | 0.672% | 26.5% | 410 |
| VRX@2004-01-02 | BHC | 0.402% | 15.8% | 952 |
| WLL@2004-01-02 | WLL | -0.359% | -14.1% | 1349 |
| HPQ@2004-01-02 | HPQ | 0.249% | 9.8% | 1152 |
| KMRT@2004-01-02 | SHLD | -0.240% | -9.4% | 84 |
| NAV@2004-01-02 | NAV | -0.193% | -7.6% | 648 |
| SWN@2004-01-02 | SWN | -0.157% | -6.2% | 749 |
| BLUE@2013-06-19 | BLUE | -0.157% | -6.2% | 764 |
| PCG@2004-01-02 | PCG | 0.156% | 6.1% | 1218 |
| SM@2004-01-02 | SM | -0.130% | -5.1% | 1122 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.05037 | 119.6% | 6.0249% | 23.7% |  |
| 2015-11-02 | HPQ@2004-01-02 | HPQ | -0.04047 | -48.7% | 1.9708% | 7.8% |  |
| 2015-12-07 | BLUE@2013-06-19 | BLUE | 0.04058 | -37.5% | -1.5234% | -6.0% |  |
| 2015-09-30 | CUDA@2013-11-06 | CUDA | 0.04005 | -33.8% | -1.3554% | -5.3% |  |
| 2017-05-02 | THC@2004-01-02 | THC | 0.06222 | 21.6% | 1.3416% | 5.3% |  |
| 2015-10-23 | HZNP@2011-07-28 | HZNP | 0.03467 | 30.0% | 1.0411% | 4.1% |  |
| 2015-11-06 | HZNP@2011-07-28 | HZNP | 0.04299 | 21.7% | 0.9316% | 3.7% |  |
| 2015-11-20 | NMBL@2013-12-13 | NMBL | 0.01762 | -50.7% | -0.8935% | -3.5% |  |
| 2015-10-21 | VRX@2004-01-02 | VRX | -0.04552 | -19.2% | 0.8727% | 3.4% |  |
| 2015-10-05 | NAV@2004-01-02 | NAV | -0.04456 | 18.7% | -0.8349% | -3.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.06 | 0.11 | 0.12 |

## Trials

Trials in this window, every evaluation counted: **93,291**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
