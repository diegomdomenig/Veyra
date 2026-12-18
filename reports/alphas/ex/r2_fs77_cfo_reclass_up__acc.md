# r2_fs77_cfo_reclass_up__acc

As the main score, events known by the acceptance rule (accepted before 15:30: that day).

Family FU-S, catalogue idea FS77; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.65** |
| Sharpe, gross, unsmoothed | 0.47 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.67 / 0.48 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.62 / 0.49 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 174% / 41% / 69% |
| rank IC (1 session ahead), mean | 0.0001 |
| IC information ratio, annualised | 0.02 |
| IC t-stat (Newey-West, 10 lags) | 0.07 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 97% |
| event IC (scored names only), mean / t-stat | -0.0016 / -0.49 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.55 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.65 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.44 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.44 |
| Sharpe, net, traded one session later | 0.40 |
| Sharpe, net of the cost model ($100M) | 0.16 |
| annual return, net of 5 bps | 1.15% |
| daily turnover | 2.5% |
| cost-model cost a year | 1.05% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.04% / 0.69% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 88% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.65 | 0.74 |
| best-gross half-life | 40 | 10 |
| Sharpe, gross, unsmoothed | 0.47 | 0.62 |
| residual Sharpe after momentum and reversal | 0.67 | 0.74 |
| Sharpe, gross, returns clipped at ±30% | 0.62 | 0.73 |
| rank IC x 100 | 0.01 | 0.19 |
| IC t-stat | 0.07 | 1.35 |
| P&L t-stat, gross, unsmoothed | 1.55 | 2.02 |
| Sharpe, gross, best-net half-life | 0.65 | 0.74 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.44 | 0.57 |
| best-net half-life | 40 | 10 |
| style R² | 0.02 | 0.07 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.65 | **0.67** | -0.05 | 0.01 | 0.01 |
| unsmoothed (h0) | 0.47 | 0.48 | -0.05 | 0.02 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | 0.03 | 0.00 | -0.05 | 0.05 | 0.03 | -0.06 | 0.01 | -0.04 | 0.01 | 0.08 | 0.03 | 0.08 | -0.02 | -0.08 | 0.02 | 0.42 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.22 | 0.47 | 0.61% | 0.43% | 3.4% |
| 2 | 0.33 | 0.55 | 0.88% | 0.37% | 2.9% |
| 5 | 0.39 | 0.60 | 1.05% | 0.35% | 2.8% |
| 10 | 0.41 | 0.62 | 1.10% | 0.34% | 2.7% |
| 20 | 0.42 | 0.63 | 1.14% | 0.32% | 2.6% |
| 40 | 0.44 | 0.65 | 1.15% | 0.32% | 2.5% |
| 60 | 0.36 | 0.58 | 0.94% | 0.31% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.01 | 0.02 | 0.03 | 0.04 | 0.02 | 0.02 | 0.03 | 0.04 | 0.05 | 0.06 | 0.07 | 0.06 | 0.06 | 0.09 | 0.08 | 0.06 | 0.04 | 0.05 | 0.08 | 0.10 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.36 | -1.11 | -1.36 | -0.88 | -1.19 | -1.11 | -1.36 |
| 2013 | 0.02 | 3.57 | 3.31 | 3.26 | 2.95 | 3.57 | 3.31 |
| 2014 | 0.23 | 1.10 | 0.83 | 0.57 | 0.28 | 1.10 | 0.83 |
| 2015 | 0.03 | -0.54 | -0.77 | -0.41 | -0.67 | -0.54 | -0.77 |
| 2016 | 0.20 | 1.22 | 0.98 | 1.38 | 1.11 | 1.22 | 0.98 |
| 2017 | 1.01 | 1.19 | 0.89 | 0.42 | 0.05 | 1.19 | 0.89 |
| 2018 | 0.73 | -1.04 | -1.30 | -0.87 | -1.15 | -1.04 | -1.30 |
| 2019 | -1.12 | 0.51 | 0.32 | -0.03 | -0.20 | 0.51 | 0.32 |
| 2020 | -0.05 | 0.30 | 0.14 | -0.01 | -0.21 | 0.30 | 0.14 |
| 2021 | -0.84 | 1.92 | 1.73 | 1.58 | 1.38 | 1.92 | 1.73 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.65

- Top 1% of name-days: 174% of the gross P&L (41% of the absolute contributions); top 10 names: 69%.
- Returns clipped at ±30%: gross Sharpe 0.62 (return a year 1.60% against 1.71%).
- Against the market: long side 1.04% a year (Sharpe 0.49), short side 0.69% (Sharpe 0.31; positive = its names lagged the market); long share 60%. Raw: long 8.92%, short -7.21%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 83% | 1.42% | 0.77 | 0.31 |
| mid | 12% | 0.20% | 0.12 | 0.31 |
| high | 6% | 0.10% | 0.06 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| UNT@2004-01-02 | UNT | 0.411% | 24.0% | 1877 |
| DVN@2004-01-02 | DVN | 0.332% | 19.4% | 2465 |
| AMD@2004-01-02 | AMD | 0.303% | 17.7% | 1480 |
| RUN@2015-08-05 | RUN | -0.292% | -17.1% | 1248 |
| PETD@2004-01-02 | PDCE | 0.231% | 13.5% | 2423 |
| CWH@2016-10-07 | CWH | 0.205% | 12.0% | 1018 |
| PZZA@2004-01-02 | PZZA | -0.198% | -11.6% | 2465 |
| BCEI@2011-12-15 |  | 0.185% | 10.8% | 1349 |
| CREE@2004-01-02 | WOLF | -0.161% | -9.4% | 2465 |
| MUR@2004-01-02 | MUR | 0.160% | 9.4% | 2465 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-11-04 | ASF@2004-01-02 | NSP | -0.02332 | -33.7% | 0.7860% | 4.6% |  |
| 2020-03-19 | PZZA@2004-01-02 | PZZA | -0.02017 | 38.8% | -0.7817% | -4.6% |  |
| 2019-07-29 | ASF@2004-01-02 | NSP | -0.03141 | -24.7% | 0.7762% | 4.5% |  |
| 2020-05-11 | REPH@2014-03-07 | REPH | -0.01865 | -39.7% | 0.7400% | 4.3% |  |
| 2019-08-13 | UNT@2004-01-02 | UNT | -0.02942 | -23.2% | 0.6834% | 4.0% |  |
| 2020-03-18 | ASF@2004-01-02 | NSP | -0.02163 | -31.0% | 0.6712% | 3.9% |  |
| 2021-07-29 | LC@2014-12-11 | LC | 0.01380 | 47.8% | 0.6598% | 3.9% |  |
| 2021-02-22 | EBIX@2004-01-02 | EBIX | 0.01640 | -39.9% | -0.6540% | -3.8% |  |
| 2020-03-18 | CWH@2016-10-07 | CWH | 0.01939 | -33.2% | -0.6431% | -3.8% |  |
| 2012-01-25 | ILMN@2004-01-02 | ILMN | -0.01340 | 46.3% | -0.6209% | -3.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.47

- Top 1% of name-days: 175% of the gross P&L (43% of the absolute contributions); top 10 names: 77%.
- Returns clipped at ±30%: gross Sharpe 0.49 (return a year 1.32% against 1.27%).
- Against the market: long side 0.47% a year (Sharpe 0.21), short side 0.82% (Sharpe 0.36; positive = its names lagged the market); long share 37%. Raw: long 7.88%, short -6.60%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 114% | 1.46% | 0.79 | 0.31 |
| mid | -0% | -0.00% | -0.00 | 0.30 |
| high | -14% | -0.18% | -0.11 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| UNT@2004-01-02 | UNT | 0.346% | 27.2% | 1797 |
| PETD@2004-01-02 | PDCE | 0.276% | 21.7% | 2343 |
| RUN@2015-08-05 | RUN | -0.269% | -21.1% | 1168 |
| LC@2014-12-11 | LC | 0.261% | 20.5% | 819 |
| AMD@2004-01-02 | AMD | 0.251% | 19.7% | 1400 |
| PZZA@2004-01-02 | PZZA | -0.234% | -18.4% | 2385 |
| ITMN@2004-01-02 |  | -0.192% | -15.1% | 630 |
| TSLA@2010-06-29 | TSLA | 0.185% | 14.6% | 2346 |
| EBIX@2004-01-02 | EBIX | 0.178% | 14.0% | 2333 |
| EXAS@2004-01-02 | EXAS | 0.177% | 13.9% | 2337 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00813 | 170.8% | -1.3892% | -10.9% |  |
| 2019-11-04 | ASF@2004-01-02 | NSP | -0.02118 | -33.7% | 0.7139% | 5.6% |  |
| 2020-03-09 | MUR@2004-01-02 | MUR | 0.01680 | -42.5% | -0.7139% | -5.6% |  |
| 2019-07-29 | ASF@2004-01-02 | NSP | -0.02830 | -24.7% | 0.6993% | 5.5% |  |
| 2021-07-29 | LC@2014-12-11 | LC | 0.01353 | 47.8% | 0.6468% | 5.1% |  |
| 2020-05-11 | REPH@2014-03-07 | REPH | -0.01608 | -39.7% | 0.6380% | 5.0% |  |
| 2020-03-19 | PZZA@2004-01-02 | PZZA | -0.01595 | 38.8% | -0.6183% | -4.9% |  |
| 2021-02-22 | EBIX@2004-01-02 | EBIX | 0.01549 | -39.9% | -0.6179% | -4.9% |  |
| 2020-03-09 | DVN@2004-01-02 | DVN | 0.01647 | -37.4% | -0.6161% | -4.8% |  |
| 2012-01-25 | ILMN@2004-01-02 | ILMN | -0.01302 | 46.3% | -0.6036% | -4.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.08 | -0.03 | 0.09 |

## Trials

Trials in this window, every evaluation counted: **31,082**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
