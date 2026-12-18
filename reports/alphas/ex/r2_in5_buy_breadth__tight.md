# r2_in5_buy_breadth__tight

IN5: how many insiders are buying. NB = distinct officers and directors (people) with a discretionary open-market purchase owner-day of at least $10,000 (IN1's EV_BUY: code P, no 10b5-1 flag, priced within 20% of the close) known in the last W sessions, CEO, CFO, COO, president or chair counted twice; ROSTER = officers and directors with a Form 3/4/5 known in the 400 days up to t; tight cluster: buyers whose first trade dates are within 5 sessions of each other (variant c), count / sqrt(ROSTER + 1) where >= 2; W = 30 sessions.

Family IN, catalogue idea IN5; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.28** |
| Sharpe, gross, unsmoothed | -0.28 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.23 / -0.23 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.18 / -0.18 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -427% / 34% / -15% |
| rank IC (1 session ahead), mean | 0.0043 |
| IC information ratio, annualised | 0.71 |
| IC t-stat (Newey-West, 10 lags) | 2.32 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 97% |
| event IC (scored names only), mean / t-stat | 0.0046 / 1.26 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.89 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.40 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.67 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.00 |
| Sharpe, net, traded one session later | -0.66 |
| Sharpe, net of the cost model ($100M) | -1.04 |
| annual return, net of 5 bps | -1.51% |
| daily turnover | 2.8% |
| cost-model cost a year | 1.20% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.98% / 0.04% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 96% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.84.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.28 | -0.11 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | -0.28 | -0.11 |
| residual Sharpe after momentum and reversal | -0.23 | -0.24 |
| Sharpe, gross, returns clipped at ±30% | -0.18 | -0.06 |
| rank IC x 100 | 0.43 | 0.07 |
| IC t-stat | 2.32 | 0.56 |
| P&L t-stat, gross, unsmoothed | -0.89 | -0.34 |
| Sharpe, gross, best-net half-life | -0.40 | -0.13 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.67 | -0.31 |
| best-net half-life | 60 | 60 |
| style R² | 0.44 | 0.67 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.28 | **-0.23** | -0.19 | 0.05 | 0.12 |
| unsmoothed (h0) | -0.28 | -0.23 | -0.19 | 0.05 | 0.12 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.19 | 0.19 | -0.18 | -0.08 | 0.04 | 0.01 | -0.50 | -0.09 | -0.33 | -0.06 | 0.32 | 0.40 | 0.32 | 0.41 | -0.20 | 0.44 | -1.11 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.00 | -0.28 | -2.54% | 1.59% | 12.6% |
| 2 | -0.92 | -0.40 | -2.32% | 1.06% | 8.4% |
| 5 | -0.81 | -0.38 | -2.02% | 0.82% | 6.5% |
| 10 | -0.81 | -0.45 | -1.96% | 0.62% | 4.9% |
| 20 | -0.76 | -0.44 | -1.79% | 0.49% | 3.9% |
| 40 | -0.70 | -0.42 | -1.60% | 0.39% | 3.1% |
| 60 | -0.67 | -0.40 | -1.51% | 0.36% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.43 | 0.37 | 0.37 | 0.40 | 0.42 | 0.44 | 0.46 | 0.53 | 0.50 | 0.50 | 0.54 | 0.49 | 0.55 | 0.59 | 0.62 | 0.63 | 0.57 | 0.51 | 0.47 | 0.48 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.33 | -0.28 | -1.16 | -0.28 | -1.16 | 0.11 | -0.23 |
| 2013 | 0.53 | 1.41 | 0.56 | 1.41 | 0.56 | 0.18 | -0.16 |
| 2014 | 0.38 | -1.37 | -2.24 | -1.37 | -2.24 | -1.33 | -1.66 |
| 2015 | -0.04 | -1.39 | -1.97 | -1.39 | -1.97 | -1.82 | -2.05 |
| 2016 | -0.49 | 0.87 | 0.22 | 0.87 | 0.22 | 1.20 | 0.92 |
| 2017 | 0.84 | -0.28 | -1.07 | -0.28 | -1.07 | -0.38 | -0.71 |
| 2018 | 0.57 | -0.87 | -1.65 | -0.87 | -1.65 | -1.04 | -1.35 |
| 2019 | 1.08 | 0.64 | -0.13 | 0.64 | -0.13 | 0.89 | 0.63 |
| 2020 | 0.66 | -1.18 | -1.76 | -1.18 | -1.76 | -0.84 | -1.05 |
| 2021 | 0.46 | -0.00 | -0.71 | -0.00 | -0.71 | -0.53 | -0.81 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.28

- Top 1% of name-days: -427% of the gross P&L (34% of the absolute contributions); top 10 names: -15%.
- Returns clipped at ±30%: gross Sharpe -0.18 (return a year -0.46% against -0.71%).
- Against the market: long side -1.02% a year (Sharpe -0.30), short side 0.29% (Sharpe 0.15; positive = its names lagged the market); long share 140%. Raw: long 6.36%, short -7.07%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -32% | 0.23% | 0.14 | 0.36 |
| mid | 96% | -0.69% | -0.41 | 0.32 |
| high | 35% | -0.25% | -0.20 | 0.28 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ASPS@2009-08-10 | ASPS | 0.169% | -23.8% | 2167 |
| ZONA@2004-01-02 | RPRX | -0.126% | 17.8% | 656 |
| MTDR@2012-02-02 | MTDR | 0.125% | -17.6% | 1902 |
| VRX@2004-01-02 | BHC | 0.123% | -17.3% | 2410 |
| TEX@2004-01-02 | TEX | -0.093% | 13.0% | 2410 |
| ANVS@2020-01-29 | ANVS | -0.091% | 12.8% | 95 |
| VOG@2011-03-01 | EOX | -0.087% | 12.3% | 104 |
| BBBY@2004-01-02 | BBBY | 0.087% | -12.2% | 2389 |
| CLB@2004-01-02 | CLB | -0.082% | 11.5% | 2410 |
| PRSP@2004-01-02 | PB | 0.081% | -11.4% | 2410 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-06-02 | BBBY@2004-01-02 | BBBY | 0.01095 | 62.1% | 0.6802% | -9.6% |  |
| 2013-10-23 | ZONA@2004-01-02 | RPRX | 0.02281 | -27.7% | -0.6325% | 8.9% |  |
| 2016-04-21 | AVII@2004-01-02 | SRPT | 0.01245 | -44.1% | -0.5488% | 7.7% |  |
| 2015-04-27 | VCG@2005-02-09 | WIN | 0.01536 | 35.5% | 0.5452% | -7.7% |  |
| 2015-08-03 | BKS@2004-01-02 | BKS | 0.01525 | -34.4% | -0.5248% | 7.4% |  |
| 2019-08-07 | ETM@2004-01-02 | ETM | 0.01421 | -36.0% | -0.5116% | 7.2% |  |
| 2020-11-09 | MTDR@2012-02-02 | MTDR | 0.01656 | 28.4% | 0.4703% | -6.6% |  |
| 2016-04-22 | AVII@2004-01-02 | SRPT | 0.01244 | 35.7% | 0.4438% | -6.2% |  |
| 2019-07-30 | CNX@2004-01-02 | CNX | 0.01662 | 26.3% | 0.4377% | -6.2% |  |
| 2016-04-07 | RLYP@2013-11-15 | RLYP | 0.00610 | 67.6% | 0.4121% | -5.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.44 | 0.44 | 0.44 |

## Trials

Trials in this window, every evaluation counted: **31,516**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
