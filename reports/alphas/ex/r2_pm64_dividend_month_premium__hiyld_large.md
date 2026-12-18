# r2_pm64_dividend_month_premium__hiyld_large

Top-third yield payers, more liquid half only.

Family PM, catalogue idea PM64; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.72** |
| Sharpe, gross, unsmoothed | 0.72 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.65 / 0.65 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.73 / 0.73 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 72% / 13% / 0% |
| rank IC (1 session ahead), mean | 0.0004 |
| IC information ratio, annualised | 0.18 |
| IC t-stat (Newey-West, 10 lags) | 0.58 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0037 / 2.53 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.24 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.32 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.24 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.57 |
| Sharpe, net, traded one session later | -0.26 |
| Sharpe, net of the cost model ($100M) | -0.36 |
| annual return, net of 5 bps | -0.55% |
| daily turnover | 8.1% |
| cost-model cost a year | 1.27% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.06% / 0.77% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.41.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.72 | 0.84 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.72 | 0.84 |
| residual Sharpe after momentum and reversal | 0.65 | 0.90 |
| Sharpe, gross, returns clipped at ±30% | 0.73 | 0.85 |
| rank IC x 100 | 0.04 | 0.07 |
| IC t-stat | 0.58 | 0.96 |
| P&L t-stat, gross, unsmoothed | 2.24 | 2.53 |
| Sharpe, gross, best-net half-life | 0.32 | 0.66 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.24 | -0.17 |
| best-net half-life | 60 | 2 |
| style R² | 0.06 | 0.05 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.72 | **0.65** | 0.02 | 0.04 | 0.01 |
| unsmoothed (h0) | 0.72 | 0.65 | 0.02 | 0.04 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.10 | -0.09 | 0.03 | -0.04 | 0.03 | 0.01 | 0.17 | -0.04 | 0.01 | 0.05 | 0.01 | -0.08 | -0.03 | -0.09 | 0.05 | 0.06 | -0.23 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.57 | 0.72 | -1.22% | 2.52% | 20.0% |
| 2 | -0.36 | 0.56 | -0.79% | 1.75% | 13.9% |
| 5 | -0.46 | 0.36 | -1.01% | 1.56% | 12.4% |
| 10 | -0.56 | 0.23 | -1.20% | 1.45% | 11.5% |
| 20 | -0.55 | 0.19 | -1.17% | 1.32% | 10.5% |
| 40 | -0.38 | 0.26 | -0.83% | 1.14% | 9.1% |
| 60 | -0.24 | 0.32 | -0.55% | 1.02% | 8.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.04 | 0.05 | 0.02 | -0.01 | -0.02 | -0.03 | -0.04 | -0.06 | -0.10 | -0.09 | -0.12 | -0.12 | -0.09 | -0.05 | -0.08 | -0.07 | -0.06 | -0.08 | -0.08 | -0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.14 | 1.72 | 0.22 | 1.72 | 0.22 | 0.53 | -0.13 |
| 2013 | 0.31 | 3.49 | 2.12 | 3.49 | 2.12 | 0.85 | 0.16 |
| 2014 | -0.34 | 0.77 | -0.74 | 0.77 | -0.74 | 0.90 | 0.23 |
| 2015 | -0.15 | -1.23 | -2.63 | -1.23 | -2.63 | -1.17 | -1.82 |
| 2016 | -0.06 | -1.23 | -2.52 | -1.23 | -2.52 | -0.98 | -1.48 |
| 2017 | 0.23 | 0.50 | -1.08 | 0.50 | -1.08 | 1.06 | 0.39 |
| 2018 | -0.11 | -0.10 | -1.52 | -0.10 | -1.52 | 1.63 | 1.09 |
| 2019 | 0.13 | 0.28 | -1.15 | 0.28 | -1.15 | -0.15 | -0.78 |
| 2020 | 0.28 | 1.24 | 0.41 | 1.24 | 0.41 | 0.97 | 0.58 |
| 2021 | -0.05 | 1.67 | 0.31 | 1.67 | 0.31 | -0.34 | -0.83 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.72

- Top 1% of name-days: 72% of the gross P&L (13% of the absolute contributions); top 10 names: 0%.
- Returns clipped at ±30%: gross Sharpe 0.73 (return a year 1.55% against 1.55%).
- Against the market: long side 0.93% a year (Sharpe 0.21), short side 0.62% (Sharpe 0.14; positive = its names lagged the market); long share 60%. Raw: long 8.79%, short -7.24%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 0% | 0.00% | n/a | 0.00 |
| mid | 27% | 0.43% | 0.28 | 0.26 |
| high | 73% | 1.12% | 0.58 | 0.74 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PBF@2012-12-13 | PBF | -0.158% | -10.2% | 1753 |
| PLCE@2004-01-02 | PLCE | -0.157% | -10.1% | 209 |
| CBRL@2004-01-02 | CBRL | 0.153% | 9.9% | 1283 |
| OKE@2004-01-02 | OKE | 0.146% | 9.5% | 2240 |
| JWN@2004-01-02 | JWN | 0.139% | 8.9% | 1116 |
| KMI@2011-02-11 | KMI | 0.135% | 8.7% | 2115 |
| HPQ@2004-01-02 | HPQ | 0.132% | 8.5% | 1417 |
| SNV@2004-01-02 | SNV | -0.131% | -8.5% | 420 |
| WMB@2004-01-02 | WMB | -0.130% | -8.4% | 2495 |
| AEOS@2004-01-02 | AEO | -0.130% | -8.4% | 1389 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-24 | APA@2004-01-02 | APA | 0.02609 | 29.5% | 0.7687% | 5.0% |  |
| 2020-03-09 | OXY@2004-01-02 | OXY | 0.01377 | -50.5% | -0.6950% | -4.5% |  |
| 2013-12-16 | LSI@2004-01-02 | LSI | 0.01539 | 38.6% | 0.5933% | 3.8% |  |
| 2015-03-25 | KRFT@2012-10-02 | KRFT | 0.01662 | 35.6% | 0.5920% | 3.8% |  |
| 2020-03-18 | SNV@2004-01-02 | SNV | 0.02324 | -23.6% | -0.5488% | -3.5% |  |
| 2020-03-24 | DRI@2004-01-02 | DRI | 0.01667 | 31.3% | 0.5226% | 3.4% |  |
| 2020-03-16 | DRI@2004-01-02 | DRI | 0.02054 | -24.7% | -0.5066% | -3.3% |  |
| 2020-03-19 | PKw@2016-12-13 | PK | 0.02112 | 23.8% | 0.5023% | 3.2% |  |
| 2020-03-17 | BLI@2004-01-02 | BIG | 0.01679 | 28.5% | 0.4782% | 3.1% |  |
| 2020-03-24 | VIA.B@2004-01-02 | VIAC | -0.01544 | 30.8% | -0.4750% | -3.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| nan | 0.02 | 0.12 |

## Trials

Trials in this window, every evaluation counted: **58,998**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
