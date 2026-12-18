# r2_ow80_activist_sub5__a2_small_hold3

13F positions of point-in-time activists (13D filers with at least 3 subject companies with an original activist 13D known in the last 1,000 sessions) with 1% <= Own < 5%, w >= 2%, shares not reduced, no live 13D/G stake: X = sum Own (1 + 1{shares up >= 20%}), held until the filer's next report; A2, less liquid half, first 3 sessions.

Family OW, catalogue idea OW80; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.37** |
| Sharpe, gross, unsmoothed | 0.37 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.38 / 0.38 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.34 / 0.34 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 147% / 53% / 88% |
| rank IC (1 session ahead), mean | -0.0073 |
| IC information ratio, annualised | -1.19 |
| IC t-stat (Newey-West, 10 lags) | -1.41 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | -0.0226 / -1.07 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.15 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.37 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.06 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.06 |
| Sharpe, net, traded one session later | -0.46 |
| Sharpe, net of the cost model ($100M) | -3.09 |
| annual return, net of 5 bps | -0.15% |
| daily turnover | 9.0% |
| cost-model cost a year | 14.89% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.32% / -0.31% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 10% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.98.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.37 | 0.36 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.37 | 0.36 |
| residual Sharpe after momentum and reversal | 0.38 | 0.37 |
| Sharpe, gross, returns clipped at ±30% | 0.34 | 0.34 |
| rank IC x 100 | -0.73 | 0.15 |
| IC t-stat | -1.41 | 0.37 |
| P&L t-stat, gross, unsmoothed | 1.15 | 1.11 |
| Sharpe, gross, best-net half-life | 0.37 | 0.36 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.06 | 0.03 |
| best-net half-life | 0 | 0 |
| style R² | 0.01 | 0.01 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.37 | **0.38** | -0.01 | -0.00 | 0.00 |
| unsmoothed (h0) | 0.37 | 0.38 | -0.01 | -0.00 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.00 | -0.01 | 0.01 | -0.04 | 0.01 | 0.00 | -0.01 | 0.01 | -0.00 | 0.03 | 0.00 | -0.07 | -0.02 | -0.01 | 0.01 | 0.01 | -0.04 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.06 | 0.37 | -0.15% | 1.14% | 9.0% |
| 2 | -0.15 | 0.18 | -0.44% | 0.91% | 7.2% |
| 5 | -0.10 | 0.21 | -0.33% | 0.89% | 7.1% |
| 10 | -0.55 | -0.24 | -1.74% | 0.87% | 6.9% |
| 20 | -0.35 | -0.04 | -1.15% | 0.81% | 6.5% |
| 40 | -0.46 | -0.22 | -1.09% | 0.33% | 2.6% |
| 60 | -0.46 | -0.22 | -1.11% | 0.32% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.73 | -0.78 | -1.04 | -1.52 | -1.00 | -1.26 | 0.06 | -0.18 | -0.03 | -0.33 | -0.18 | 0.16 | 0.91 | -0.47 | 0.27 | -0.15 | 0.30 | -0.47 | 0.87 | -0.00 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -1.72 | 0.85 | 0.44 | 0.85 | 0.44 | 0.85 | 0.44 |
| 2013 | -1.62 | -0.41 | -1.20 | -0.41 | -1.20 | -0.41 | -1.20 |
| 2014 | 1.67 | -1.00 | -1.36 | -1.00 | -1.36 | -1.00 | -1.36 |
| 2015 | 1.10 | 1.35 | 0.72 | 1.35 | 0.72 | 1.35 | 0.72 |
| 2016 | -1.23 | 1.12 | 0.29 | 1.12 | 0.29 | 1.12 | 0.29 |
| 2017 | 0.33 | 1.00 | 0.74 | 1.00 | 0.74 | 1.00 | 0.74 |
| 2018 | -3.00 | -0.20 | -1.18 | -0.20 | -1.18 | -0.20 | -1.18 |
| 2019 | -0.41 | 1.69 | 1.16 | 1.69 | 1.16 | 1.69 | 1.16 |
| 2020 | 0.11 | -0.48 | -0.79 | -0.48 | -0.79 | -0.48 | -0.79 |
| 2021 | -1.63 | 1.44 | 0.78 | 1.44 | 0.78 | 1.44 | 0.78 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.37

- Top 1% of name-days: 147% of the gross P&L (53% of the absolute contributions); top 10 names: 88%.
- Returns clipped at ±30%: gross Sharpe 0.34 (return a year 0.86% against 1.01%).
- Against the market: long side 1.32% a year (Sharpe 0.49), short side -0.31% (Sharpe -0.35; positive = its names lagged the market); long share 131%. Raw: long 1.92%, short -0.91%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 16% | 0.17% | 0.11 | 0.04 |
| mid | 95% | 0.96% | 0.39 | 0.04 |
| high | -11% | -0.11% | -0.22 | 0.02 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NKTR@2004-01-02 | NKTR | 0.543% | 53.7% | 262 |
| AZPN@2004-01-02 | AZPN | 0.343% | 33.9% | 262 |
| VG@2006-05-24 | VG | 0.265% | 26.2% | 142 |
| DBRN@2004-01-02 | ASNA | -0.232% | -23.0% | 135 |
| LXU@2004-01-02 | LXU | -0.213% | -21.1% | 175 |
| CQB@2004-01-02 | CQB | 0.196% | 19.4% | 92 |
| HAWK@2013-04-19 | HAWK | -0.152% | -15.0% | 106 |
| CKP@2004-01-02 |  | 0.144% | 14.2% | 122 |
| SEM@2009-09-25 | SEM | -0.132% | -13.1% | 246 |
| CCMP@2004-01-02 | CCMP | 0.130% | 12.8% | 262 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-03-20 | NKTR@2004-01-02 | NKTR | 0.11213 | 42.6% | 4.7819% | 47.4% |  |
| 2020-02-18 | VG@2006-05-24 | VG | 0.18746 | 18.0% | 3.3688% | 33.4% |  |
| 2012-02-01 | AZPN@2004-01-02 | AZPN | 0.25533 | 12.6% | 3.2182% | 31.9% |  |
| 2014-11-17 | DBRN@2004-01-02 | ASNA | 0.35230 | -8.1% | -2.8522% | -28.3% |  |
| 2020-06-17 | HI@2008-04-01 | HI | 0.38919 | -4.6% | -1.7780% | -17.6% |  |
| 2014-05-14 | LXU@2004-01-02 | LXU | 0.31814 | -4.6% | -1.4774% | -14.6% |  |
| 2020-06-16 | HI@2008-04-01 | HI | 0.40954 | 3.2% | 1.3181% | 13.1% |  |
| 2012-02-21 | TSRA@2004-01-02 | TSRA | 0.08273 | -14.8% | -1.2268% | -12.2% |  |
| 2019-11-22 | TIVO@2004-01-02 | TIVO | 0.32633 | 3.7% | 1.1933% | 11.8% |  |
| 2016-08-16 | SEM@2009-09-25 | SEM | 0.33676 | -3.3% | -1.1197% | -11.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.26 | -0.78 | -1.41 |

## Trials

Trials in this window, every evaluation counted: **72,340**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
