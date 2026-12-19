# r2_an52_pt_batch_relative__u_large

As u, ranks 1-1,000 only (market cap at t-1).

Family AN, catalogue idea AN52; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.58** |
| Sharpe, gross, unsmoothed | 0.58 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.47 / 0.47 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.60 / 0.60 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 72% / 16% / 1% |
| rank IC (1 session ahead), mean | 0.0005 |
| IC information ratio, annualised | 0.37 |
| IC t-stat (Newey-West, 10 lags) | 1.09 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0029 / 1.72 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.59 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.54 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.07 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.04 |
| Sharpe, net, traded one session later | 0.04 |
| Sharpe, net of the cost model ($100M) | -0.15 |
| annual return, net of 5 bps | 0.22% |
| daily turnover | 9.6% |
| cost-model cost a year | 1.90% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.26% / 1.43% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.58 | 0.83 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.58 | 0.83 |
| residual Sharpe after momentum and reversal | 0.47 | 0.70 |
| Sharpe, gross, returns clipped at ±30% | 0.60 | 0.85 |
| rank IC x 100 | 0.05 | 0.06 |
| IC t-stat | 1.09 | 1.47 |
| P&L t-stat, gross, unsmoothed | 1.59 | 2.29 |
| Sharpe, gross, best-net half-life | 0.54 | 0.76 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.07 | 0.38 |
| best-net half-life | 2 | 2 |
| style R² | 0.05 | 0.14 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.58 | **0.47** | -0.01 | 0.14 | 0.03 |
| unsmoothed (h0) | 0.58 | 0.47 | -0.01 | 0.14 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.05 | 0.06 | 0.03 | -0.08 | 0.07 | 0.05 | -0.03 | -0.18 | -0.01 | -0.03 | -0.01 | 0.05 | 0.03 | -0.00 | 0.01 | 0.05 | -0.11 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.04 | 0.58 | -0.13% | 1.76% | 14.0% |
| 2 | 0.07 | 0.54 | 0.22% | 1.21% | 9.6% |
| 5 | 0.02 | 0.44 | 0.06% | 0.95% | 7.5% |
| 10 | -0.06 | 0.33 | -0.15% | 0.75% | 5.9% |
| 20 | -0.10 | 0.26 | -0.22% | 0.56% | 4.4% |
| 40 | -0.11 | 0.22 | -0.22% | 0.42% | 3.3% |
| 60 | -0.11 | 0.21 | -0.21% | 0.36% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.05 | 0.05 | 0.05 | 0.04 | 0.06 | 0.06 | 0.06 | 0.05 | 0.04 | 0.07 | 0.05 | 0.03 | -0.01 | 0.03 | 0.04 | 0.05 | 0.02 | 0.03 | -0.01 | -0.00 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.20 | 1.01 | 0.43 | 1.01 | 0.43 | 1.60 | 1.11 |
| 2013 | -0.14 | 0.21 | -0.74 | 0.21 | -0.74 | -0.52 | -1.22 |
| 2014 | 0.18 | 1.42 | 0.79 | 1.42 | 0.79 | 1.20 | 0.70 |
| 2015 | 0.15 | 2.38 | 1.93 | 2.38 | 1.93 | 2.38 | 2.05 |
| 2016 | 0.05 | -0.53 | -1.14 | -0.53 | -1.14 | -0.55 | -0.98 |
| 2017 | -0.04 | -0.87 | -1.52 | -0.87 | -1.52 | -1.02 | -1.52 |
| 2018 | -0.43 | -0.78 | -1.56 | -0.78 | -1.56 | -0.86 | -1.45 |
| 2019 | 0.02 | -0.20 | -0.97 | -0.20 | -0.97 | -0.17 | -0.75 |
| 2020 | 0.34 | 0.83 | 0.31 | 0.83 | 0.31 | 0.83 | 0.44 |
| 2021 | 0.10 | 1.47 | 0.69 | 1.47 | 0.69 | 1.54 | 0.94 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.58

- Top 1% of name-days: 72% of the gross P&L (16% of the absolute contributions); top 10 names: 1%.
- Returns clipped at ±30%: gross Sharpe 0.60 (return a year 1.89% against 1.89%).
- Against the market: long side -0.14% a year (Sharpe -0.04), short side 2.03% (Sharpe 0.53; positive = its names lagged the market); long share -7%. Raw: long 7.79%, short -5.90%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 6% | 0.11% | 0.40 | 0.01 |
| mid | 48% | 0.91% | 0.58 | 0.17 |
| high | 46% | 0.87% | 0.28 | 0.82 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| VRX@2004-01-02 | BHC | 0.548% | 29.0% | 599 |
| HPQ@2004-01-02 | HPQ | 0.291% | 15.4% | 715 |
| AMLN@2004-01-02 | AMLN | -0.246% | -13.0% | 61 |
| BLUE@2013-06-19 | BLUE | -0.238% | -12.6% | 358 |
| RIG@2004-01-02 | RIG | 0.219% | 11.6% | 771 |
| SWN@2004-01-02 | SWN | -0.204% | -10.8% | 541 |
| NBR@2004-01-02 | NBR | -0.194% | -10.3% | 561 |
| LNC@2004-01-02 | LNC | 0.185% | 9.8% | 1137 |
| LYB@2010-10-14 | LYB | -0.175% | -9.3% | 895 |
| BWA@2004-01-02 | BWA | -0.168% | -8.9% | 1056 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-11-02 | HPQ@2004-01-02 | HPQ | -0.05380 | -48.7% | 2.6202% | 13.9% |  |
| 2012-03-28 | AMLN@2004-01-02 | AMLN | -0.02836 | 54.5% | -1.5443% | -8.2% |  |
| 2015-12-07 | BLUE@2013-06-19 | BLUE | 0.03728 | -37.5% | -1.3997% | -7.4% |  |
| 2015-10-21 | VRX@2004-01-02 | VRX | -0.06368 | -19.2% | 1.2208% | 6.5% |  |
| 2017-03-21 | UBSI@2004-01-02 | UBSI | -0.16435 | -6.4% | 1.0438% | 5.5% |  |
| 2015-10-30 | VRX@2004-01-02 | VRX | -0.06321 | -15.9% | 1.0051% | 5.3% |  |
| 2015-11-06 | ANET@2014-06-06 | ANET | 0.07262 | 13.7% | 0.9963% | 5.3% |  |
| 2016-06-28 | ENDP@2004-01-02 | ENDP | -0.05016 | 18.3% | -0.9160% | -4.9% |  |
| 2014-08-04 | NE@2004-01-02 | NE | 0.06785 | -13.1% | -0.8907% | -4.7% |  |
| 2015-11-05 | VRX@2004-01-02 | VRX | -0.05951 | -14.4% | 0.8547% | 4.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.03 | 0.08 | 0.04 |

## Trials

Trials in this window, every evaluation counted: **93,249**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
