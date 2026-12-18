# r2_pm33_hi52_recency__xnear_w504_s21

__xnear on the 504-session high, as of t-22.

Family PM, catalogue idea PM33; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.66** |
| Sharpe, gross, unsmoothed | 0.66 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.46 / 0.46 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.63 / 0.63 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 74% / 13% / -3% |
| rank IC (1 session ahead), mean | 0.0027 |
| IC information ratio, annualised | 0.87 |
| IC t-stat (Newey-West, 10 lags) | 2.71 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0027 / 2.71 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.97 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.58 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.18 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.10 |
| Sharpe, net, traded one session later | 0.14 |
| Sharpe, net of the cost model ($100M) | -0.25 |
| annual return, net of 5 bps | 0.32% |
| daily turnover | 3.6% |
| cost-model cost a year | 1.22% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.42% / 0.59% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.66 | 0.50 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.66 | 0.50 |
| residual Sharpe after momentum and reversal | 0.46 | 0.46 |
| Sharpe, gross, returns clipped at ±30% | 0.63 | 0.46 |
| rank IC x 100 | 0.27 | 0.26 |
| IC t-stat | 2.71 | 2.02 |
| P&L t-stat, gross, unsmoothed | 1.97 | 1.52 |
| Sharpe, gross, best-net half-life | 0.58 | 0.45 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.18 | 0.17 |
| best-net half-life | 2 | 2 |
| style R² | 0.45 | 0.52 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.66 | **0.46** | 0.18 | 0.05 | 0.23 |
| unsmoothed (h0) | 0.66 | 0.46 | 0.18 | 0.05 | 0.23 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.15 | 0.12 | 0.33 | -0.03 | -0.05 | 0.20 | 0.48 | -0.11 | 0.50 | -0.18 | -0.27 | -0.25 | -0.28 | -0.29 | 0.29 | 0.45 | -0.14 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.10 | 0.66 | 0.19% | 0.73% | 5.8% |
| 2 | 0.18 | 0.58 | 0.32% | 0.46% | 3.6% |
| 5 | 0.14 | 0.49 | 0.24% | 0.39% | 3.1% |
| 10 | 0.08 | 0.41 | 0.14% | 0.35% | 2.8% |
| 20 | 0.01 | 0.32 | 0.02% | 0.32% | 2.5% |
| 40 | -0.00 | 0.29 | -0.00% | 0.30% | 2.3% |
| 60 | 0.02 | 0.30 | 0.03% | 0.29% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.27 | 0.26 | 0.25 | 0.25 | 0.23 | 0.22 | 0.22 | 0.22 | 0.21 | 0.20 | 0.20 | 0.21 | 0.21 | 0.21 | 0.20 | 0.21 | 0.19 | 0.19 | 0.19 | 0.19 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.08 | -0.10 | -0.77 | -0.10 | -0.77 | -0.18 | -0.68 |
| 2013 | 0.08 | 0.67 | -0.20 | 0.67 | -0.20 | 0.65 | 0.04 |
| 2014 | -0.05 | -0.11 | -0.87 | -0.11 | -0.87 | -0.01 | -0.52 |
| 2015 | 0.72 | 0.94 | 0.33 | 0.94 | 0.33 | 0.84 | 0.39 |
| 2016 | -0.42 | -1.19 | -1.63 | -1.19 | -1.63 | -1.20 | -1.53 |
| 2017 | 0.69 | 1.85 | 1.10 | 1.85 | 1.10 | 1.73 | 1.18 |
| 2018 | 0.32 | 0.30 | -0.28 | 0.30 | -0.28 | 0.17 | -0.23 |
| 2019 | 0.10 | -0.54 | -0.97 | -0.54 | -0.97 | -0.62 | -0.95 |
| 2020 | 0.62 | 2.42 | 1.91 | 2.42 | 1.91 | 2.31 | 1.93 |
| 2021 | 0.60 | 1.86 | 1.45 | 1.86 | 1.45 | 1.66 | 1.37 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.66

- Top 1% of name-days: 74% of the gross P&L (13% of the absolute contributions); top 10 names: -3%.
- Returns clipped at ±30%: gross Sharpe 0.63 (return a year 1.09% against 1.17%).
- Against the market: long side 0.54% a year (Sharpe 0.60), short side 0.61% (Sharpe 0.45; positive = its names lagged the market); long share 47%. Raw: long 8.41%, short -7.24%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 24% | 0.28% | 0.34 | 0.36 |
| mid | 44% | 0.51% | 0.54 | 0.34 |
| high | 32% | 0.38% | 0.45 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BAS@2005-12-09 | BAS | -0.045% | -3.8% | 1383 |
| WLL@2004-01-02 | WLL | -0.043% | -3.7% | 2077 |
| CPE@2004-01-02 | CPE | 0.033% | 2.9% | 1426 |
| VVUS@2004-01-02 | VVUS | -0.033% | -2.8% | 627 |
| BCEI@2011-12-15 |  | -0.032% | -2.7% | 1406 |
| PBYI@2012-10-19 | PBYI | 0.029% | 2.5% | 1826 |
| WTW@2004-01-02 | WW | 0.029% | 2.5% | 2411 |
| AIMT@2015-08-06 |  | 0.028% | 2.4% | 894 |
| SGY@2004-01-02 | SGY | -0.028% | -2.4% | 1027 |
| OLG@2004-01-02 | BRS | 0.028% | 2.4% | 1742 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00184 | 199.7% | -0.3675% | -3.2% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00128 | 171.6% | 0.2194% | 1.9% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00071 | 295.4% | 0.2106% | 1.8% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00139 | 146.0% | 0.2032% | 1.7% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00106 | 172.2% | -0.1825% | -1.6% |  |
| 2012-02-23 | VVUS@2004-01-02 | VVUS | -0.00202 | 77.5% | -0.1569% | -1.3% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00063 | 230.9% | 0.1462% | 1.3% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | -0.00167 | 85.3% | -0.1421% | -1.2% |  |
| 2014-01-07 | NBIX@2004-01-02 | NBIX | 0.00131 | 89.7% | 0.1171% | 1.0% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | 0.00118 | 96.0% | 0.1130% | 1.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.15 | 0.22 | 0.53 |

## Trials

Trials in this window, every evaluation counted: **28,702**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
