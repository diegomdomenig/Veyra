# r2_ow67_13d_first_fast__h3

First 13D of a stake (non-index holder, pct >= 5, no pure deal 13D), v = 1 + clip((pct - 5) / 5, 0, 2) held H sessions from the entry row; H = 3.

Family OW, catalogue idea OW67; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.25** |
| Sharpe, gross, unsmoothed | -0.25 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.24 / -0.24 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.24 / -0.24 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 37% / 55% / 125% |
| rank IC (1 session ahead), mean | 0.0059 |
| IC information ratio, annualised | 0.82 |
| IC t-stat (Newey-West, 10 lags) | 1.90 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 100% |
| event IC (scored names only), mean / t-stat | n/a / n/a |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.76 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | -0.34 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.60 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.92 |
| Sharpe, net, traded one session later | -0.54 |
| Sharpe, net of the cost model ($100M) | -1.53 |
| annual return, net of 5 bps | -3.22% |
| daily turnover | 9.1% |
| cost-model cost a year | 6.25% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -1.17% / -0.63% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 61% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.25 | -0.28 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | -0.25 | -0.28 |
| residual Sharpe after momentum and reversal | -0.24 | -0.29 |
| Sharpe, gross, returns clipped at ±30% | -0.24 | -0.26 |
| rank IC x 100 | 0.59 | 0.08 |
| IC t-stat | 1.90 | 0.41 |
| P&L t-stat, gross, unsmoothed | -0.76 | -0.86 |
| Sharpe, gross, best-net half-life | -0.34 | -0.29 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.60 | -0.48 |
| best-net half-life | 10 | 10 |
| style R² | 0.03 | 0.10 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.25 | **-0.24** | -0.08 | 0.00 | 0.00 |
| unsmoothed (h0) | -0.25 | -0.24 | -0.08 | 0.00 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.03 | -0.04 | 0.02 | 0.01 | 0.00 | -0.13 | -0.03 | -0.06 | 0.03 | 0.07 | 0.06 | 0.01 | 0.07 | -0.03 | 0.03 | -0.63 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.92 | -0.25 | -8.41% | 5.93% | 47.1% |
| 2 | -0.76 | -0.31 | -6.26% | 3.52% | 27.9% |
| 5 | -0.71 | -0.39 | -4.80% | 1.93% | 15.3% |
| 10 | -0.60 | -0.34 | -3.22% | 1.14% | 9.1% |
| 20 | -0.69 | -0.46 | -3.07% | 0.77% | 6.1% |
| 40 | -0.74 | -0.54 | -3.09% | 0.59% | 4.7% |
| 60 | -0.76 | -0.57 | -3.11% | 0.53% | 4.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.59 | 0.71 | 0.59 | 0.64 | 0.31 | 0.34 | -0.09 | -0.16 | 0.26 | 0.25 | 0.35 | 0.26 | 0.59 | 0.75 | 0.59 | 0.75 | 0.56 | 0.35 | 0.27 | 0.41 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -1.05 | -2.66 | -3.52 | -2.66 | -3.52 | -1.27 | -1.62 |
| 2013 | 1.85 | 0.09 | -0.38 | 0.09 | -0.38 | -0.54 | -0.89 |
| 2014 | -0.07 | 1.27 | 0.22 | 1.27 | 0.22 | 0.45 | 0.08 |
| 2015 | 1.29 | 0.38 | -0.50 | 0.38 | -0.50 | 0.48 | 0.17 |
| 2016 | 0.95 | 1.06 | 0.34 | 1.06 | 0.34 | 2.10 | 1.82 |
| 2017 | -1.01 | 0.52 | -0.36 | 0.52 | -0.36 | -1.39 | -1.66 |
| 2018 | 0.09 | 0.27 | -0.53 | 0.27 | -0.53 | 0.97 | 0.73 |
| 2019 | 0.71 | -1.90 | -2.54 | -1.90 | -2.54 | -1.41 | -1.64 |
| 2020 | 0.92 | -1.64 | -2.03 | -1.64 | -2.03 | -1.16 | -1.33 |
| 2021 | 2.73 | 1.02 | 0.31 | 1.02 | 0.31 | -1.03 | -1.28 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.25

- Top 1% of name-days: 37% of the gross P&L (55% of the absolute contributions); top 10 names: 125%.
- Returns clipped at ±30%: gross Sharpe -0.24 (return a year -2.10% against -2.32%).
- Against the market: long side -3.73% a year (Sharpe -0.38), short side 1.44% (Sharpe 0.41; positive = its names lagged the market); long share 163%. Raw: long 1.54%, short -3.86%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 2% | -0.04% | -0.01 | 0.20 |
| mid | 189% | -4.39% | -0.73 | 0.21 |
| high | -91% | 2.11% | 0.32 | 0.20 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ARIA@2004-01-02 |  | -0.790% | 34.0% | 772 |
| PDX@2004-01-02 | MD | -0.772% | 33.3% | 1536 |
| OLN@2004-01-02 | OLN | -0.746% | 32.1% | 1536 |
| BNFT@2013-09-18 | BNFT | -0.515% | 22.2% | 862 |
| ABMD@2004-01-02 | ABMD | -0.504% | 21.7% | 1535 |
| CAND@2004-01-02 | ICON | -0.494% | 21.3% | 909 |
| CWEI@2004-01-02 | CWEI | 0.480% | -20.7% | 825 |
| BWLD@2004-01-02 |  | 0.421% | -18.1% | 969 |
| CUTR@2004-03-31 | CUTR | 0.419% | -18.1% | 600 |
| ELY@2004-01-02 | ELY | -0.406% | 17.5% | 1536 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | WPXw@2011-12-12 | WPX | 0.30442 | 37.4% | 11.3975% | -49.2% |  |
| 2013-10-31 | ARIA@2004-01-02 | ARIA | 0.23966 | -44.4% | -10.6515% | 45.9% |  |
| 2020-03-18 | WPXw@2011-12-12 | WPX | 0.30725 | -27.5% | -8.4468% | 36.4% |  |
| 2020-02-20 | PDX@2004-01-02 | MD | 0.35214 | -21.2% | -7.4561% | 32.2% |  |
| 2020-06-11 | BNFT@2013-09-18 | BNFT | 0.29357 | -19.4% | -5.6906% | 24.5% |  |
| 2020-04-29 | CAKE@2004-01-02 | CAKE | 0.36671 | 14.2% | 5.2093% | -22.5% |  |
| 2020-03-13 | OXY@2004-01-02 | OXY | 0.25980 | 19.9% | 5.1785% | -22.3% |  |
| 2020-04-24 | GTT@2013-06-17 | GTT | 0.28646 | 15.3% | 4.3773% | -18.9% |  |
| 2020-03-16 | OXY@2004-01-02 | OXY | 0.24503 | -15.7% | -3.8490% | 16.6% |  |
| 2016-07-27 | BWLD@2004-01-02 | BWLD | 0.37137 | 10.0% | 3.7188% | -16.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.47 | 0.29 | 0.66 |

## Trials

Trials in this window, every evaluation counted: **52,670**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
