# r2_an57_bk_skill_rc__ls_large

As ls, ranks 1-1,000 only.

Family AN, catalogue idea AN57; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.30** |
| Sharpe, gross, unsmoothed | 0.30 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.34 / 0.34 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.33 / 0.33 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -11% / 13% / -34% |
| rank IC (1 session ahead), mean | 0.0002 |
| IC information ratio, annualised | 0.15 |
| IC t-stat (Newey-West, 10 lags) | 0.49 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0011 / 1.26 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.04 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.21 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.62 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.81 |
| Sharpe, net, traded one session later | -0.67 |
| Sharpe, net of the cost model ($100M) | -0.91 |
| annual return, net of 5 bps | -1.10% |
| daily turnover | 9.7% |
| cost-model cost a year | 1.76% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.23% / 0.63% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.30 | 0.28 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.30 | 0.28 |
| residual Sharpe after momentum and reversal | 0.34 | 0.35 |
| Sharpe, gross, returns clipped at ±30% | 0.33 | 0.32 |
| rank IC x 100 | 0.02 | 0.03 |
| IC t-stat | 0.49 | 0.70 |
| P&L t-stat, gross, unsmoothed | 1.04 | 1.00 |
| Sharpe, gross, best-net half-life | 0.21 | 0.23 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.62 | -0.54 |
| best-net half-life | 2 | 2 |
| style R² | 0.02 | 0.03 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.30 | **0.34** | 0.01 | -0.03 | 0.00 |
| unsmoothed (h0) | 0.30 | 0.34 | 0.01 | -0.03 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | 0.01 | 0.05 | -0.03 | -0.03 | -0.04 | 0.03 | 0.08 | 0.00 | 0.02 | 0.00 | -0.04 | -0.03 | -0.00 | -0.05 | 0.02 | -0.46 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.81 | 0.30 | -1.53% | 1.85% | 14.7% |
| 2 | -0.62 | 0.21 | -1.10% | 1.23% | 9.7% |
| 5 | -0.67 | 0.05 | -1.13% | 0.97% | 7.7% |
| 10 | -0.80 | -0.14 | -1.25% | 0.77% | 6.1% |
| 20 | -0.85 | -0.26 | -1.23% | 0.60% | 4.7% |
| 40 | -0.85 | -0.32 | -1.14% | 0.46% | 3.7% |
| 60 | -0.80 | -0.30 | -1.05% | 0.41% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.02 | 0.02 | 0.01 | -0.01 | -0.00 | 0.01 | 0.00 | -0.01 | 0.01 | 0.00 | 0.03 | 0.01 | -0.01 | -0.00 | -0.01 | -0.03 | -0.05 | -0.06 | -0.04 | -0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.04 | 0.12 | -1.00 | 0.12 | -1.00 | 0.27 | -0.58 |
| 2013 | -0.18 | 1.29 | 0.03 | 1.29 | 0.03 | 1.08 | 0.13 |
| 2014 | -0.13 | -0.48 | -1.82 | -0.48 | -1.82 | 0.19 | -0.82 |
| 2015 | 0.06 | 2.24 | 0.97 | 2.24 | 0.97 | 1.55 | 0.64 |
| 2016 | -0.06 | -1.32 | -2.47 | -1.32 | -2.47 | -1.23 | -2.04 |
| 2017 | 0.36 | 0.58 | -0.73 | 0.58 | -0.73 | 0.43 | -0.53 |
| 2018 | -0.01 | 0.11 | -1.17 | 0.11 | -1.17 | 0.18 | -0.75 |
| 2019 | 0.04 | 0.06 | -0.97 | 0.06 | -0.97 | 0.11 | -0.67 |
| 2020 | 0.22 | 1.00 | 0.14 | 1.00 | 0.14 | 0.53 | -0.12 |
| 2021 | -0.06 | -0.44 | -1.37 | -0.44 | -1.37 | -0.60 | -1.31 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.30

- Top 1% of name-days: -11% of the gross P&L (13% of the absolute contributions); top 10 names: -34%.
- Returns clipped at ±30%: gross Sharpe 0.33 (return a year 0.61% against 0.56%).
- Against the market: long side -0.12% a year (Sharpe -0.05), short side 0.71% (Sharpe 0.30; positive = its names lagged the market); long share -21%. Raw: long 7.74%, short -7.17%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 2% | 0.01% | 0.03 | 0.03 |
| mid | 10% | 0.06% | 0.06 | 0.22 |
| high | 87% | 0.49% | 0.29 | 0.75 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RAX@2008-08-08 | RAX | 0.099% | 17.5% | 843 |
| GME@2004-01-02 | GME | -0.096% | -17.0% | 637 |
| PHM@2004-01-02 | PHM | -0.090% | -16.0% | 1667 |
| HAL@2004-01-02 | HAL | -0.090% | -15.9% | 1509 |
| EV@2004-01-02 | EV | -0.080% | -14.2% | 1086 |
| F@2004-01-02 | F | -0.077% | -13.6% | 1610 |
| HP@2004-01-02 | HP | 0.074% | 13.1% | 1637 |
| OKE@2004-01-02 | OKE | -0.073% | -12.9% | 1557 |
| W@2014-10-02 | W | 0.072% | 12.7% | 1096 |
| FCX@2004-01-02 | FCX | 0.070% | 12.5% | 1522 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.00487 | 134.8% | -0.6560% | -11.7% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | 0.00801 | 74.6% | 0.5977% | 10.6% |  |
| 2013-10-09 | ARIA@2004-01-02 | ARIA | -0.00799 | -66.0% | 0.5274% | 9.4% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00463 | 103.9% | -0.4808% | -8.5% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00431 | 95.2% | 0.4102% | 7.3% |  |
| 2014-06-02 | OIS@2004-01-02 | OIS | -0.00911 | -42.7% | 0.3893% | 6.9% |  |
| 2016-03-15 | VRX@2004-01-02 | VRX | 0.00752 | -51.5% | -0.3868% | -6.9% |  |
| 2020-10-08 | EV@2004-01-02 | EV | -0.00785 | 48.1% | -0.3778% | -6.7% |  |
| 2017-12-07 | SAGE@2014-07-18 | SAGE | 0.00456 | 70.0% | 0.3194% | 5.7% |  |
| 2020-02-19 | ENPH@2012-03-30 | ENPH | -0.00715 | 42.4% | -0.3034% | -5.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.07 | -0.09 | 0.10 |

## Trials

Trials in this window, every evaluation counted: **93,781**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
