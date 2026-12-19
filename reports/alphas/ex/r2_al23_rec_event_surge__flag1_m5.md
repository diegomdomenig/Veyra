# r2_al23_rec_event_surge__flag1_m5

AL23: FDA recall events per company against its own rate, x = -SURGE(c, lam) = -(c - lam) / sqrt(lam + 1), 0 when c = 0; lam from the 24 months before the window (median own rate where under 12 months of base); ranked within E_fda (approval, trial, device decision or recall in the trailing 1,008 sessions), recomputed monthly; c over the trailing 5 months (105 sessions); x = -1 where SURGE >= 1, else 0.

Family AL, catalogue idea AL23; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.99** |
| Sharpe, gross, unsmoothed | 0.95 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.92 / 0.89 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.94 / 0.90 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 43% / 22% / 50% |
| rank IC (1 session ahead), mean | 0.0108 |
| IC information ratio, annualised | 1.41 |
| IC t-stat (Newey-West, 10 lags) | 4.49 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0108 / 4.49 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.18 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.99 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.83 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.83 |
| Sharpe, net, traded one session later | 0.80 |
| Sharpe, net of the cost model ($100M) | 0.62 |
| annual return, net of 5 bps | 3.26% |
| daily turnover | 3.1% |
| cost-model cost a year | 1.20% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.41% / 2.45% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 12% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.99 | 0.92 |
| best-gross half-life | 10 | 0 |
| Sharpe, gross, unsmoothed | 0.95 | 0.92 |
| residual Sharpe after momentum and reversal | 0.92 | 0.86 |
| Sharpe, gross, returns clipped at ±30% | 0.94 | 0.80 |
| rank IC x 100 | 1.08 | 0.55 |
| IC t-stat | 4.49 | 3.60 |
| P&L t-stat, gross, unsmoothed | 3.18 | 3.12 |
| Sharpe, gross, best-net half-life | 0.99 | 0.92 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.83 | 0.80 |
| best-net half-life | 10 | 10 |
| style R² | 0.03 | 0.17 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.99 | **0.92** | 0.11 | 0.04 | 0.02 |
| unsmoothed (h0) | 0.95 | 0.89 | 0.10 | 0.04 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | 0.03 | 0.06 | 0.01 | -0.01 | -0.04 | 0.12 | -0.04 | 0.06 | -0.02 | -0.07 | -0.08 | -0.04 | -0.10 | 0.01 | 0.03 | 0.85 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.76 | 0.95 | 3.02% | 0.51% | 4.1% |
| 2 | 0.77 | 0.95 | 3.06% | 0.46% | 3.6% |
| 5 | 0.80 | 0.97 | 3.18% | 0.42% | 3.4% |
| 10 | 0.83 | 0.99 | 3.26% | 0.39% | 3.1% |
| 20 | 0.78 | 0.94 | 2.98% | 0.36% | 2.9% |
| 40 | 0.62 | 0.77 | 2.23% | 0.33% | 2.6% |
| 60 | 0.48 | 0.63 | 1.64% | 0.32% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 1.08 | 1.05 | 1.00 | 0.99 | 0.97 | 0.97 | 0.96 | 0.93 | 0.97 | 1.00 | 0.98 | 0.99 | 0.96 | 0.95 | 0.98 | 1.02 | 1.00 | 0.98 | 0.97 | 0.97 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -1.83 | -0.76 | -0.92 | -0.72 | -0.88 | -0.76 | -0.92 |
| 2013 | 1.22 | 1.42 | 1.18 | 2.06 | 1.80 | 1.42 | 1.18 |
| 2014 | 1.75 | 1.04 | 0.83 | 1.10 | 0.86 | 1.04 | 0.83 |
| 2015 | 0.52 | 1.51 | 1.33 | 1.24 | 1.03 | 1.51 | 1.33 |
| 2016 | 1.31 | 1.34 | 1.17 | 1.03 | 0.82 | 1.34 | 1.17 |
| 2017 | 0.46 | -1.70 | -1.88 | -1.47 | -1.66 | -1.70 | -1.88 |
| 2018 | 1.05 | 2.15 | 1.96 | 2.36 | 2.13 | 2.15 | 1.96 |
| 2019 | 0.71 | 1.17 | 1.06 | 1.04 | 0.89 | 1.17 | 1.06 |
| 2020 | 1.38 | 1.59 | 1.42 | 1.56 | 1.36 | 1.59 | 1.42 |
| 2021 | 1.54 | 1.11 | 0.96 | 0.96 | 0.78 | 1.11 | 0.96 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.99

- Top 1% of name-days: 43% of the gross P&L (22% of the absolute contributions); top 10 names: 50%.
- Returns clipped at ±30%: gross Sharpe 0.94 (return a year 3.53% against 3.88%).
- Against the market: long side 1.41% a year (Sharpe 0.33), short side 2.45% (Sharpe 0.44; positive = its names lagged the market); long share 37%. Raw: long 8.61%, short -4.73%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 41% | 1.61% | 0.73 | 0.18 |
| mid | 41% | 1.59% | 0.68 | 0.23 |
| high | 18% | 0.68% | 0.27 | 0.50 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RDYN@2006-06-28 | CSII | 0.390% | 10.0% | 1616 |
| AKN@2004-11-24 | AKRX | 0.388% | 10.0% | 1530 |
| ABT@2004-01-02 | ABT | -0.242% | -6.2% | 2286 |
| ENDP@2004-01-02 | ENDP | 0.226% | 5.8% | 1717 |
| HTWR@2009-02-25 |  | 0.224% | 5.8% | 820 |
| VRAY@2016-03-31 | VRAY | 0.221% | 5.7% | 273 |
| SPPI@2004-01-02 | SPPI | 0.198% | 5.1% | 1361 |
| VRX@2004-01-02 | BHC | 0.181% | 4.7% | 2286 |
| LCI@2004-01-02 | LCI | 0.173% | 4.5% | 1639 |
| MYL@2004-01-02 |  | 0.173% | 4.5% | 2013 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-26 | SPPI@2004-01-02 | SPPI | -0.03754 | -60.0% | 2.2524% | 5.8% |  |
| 2019-08-09 | VRAY@2016-03-31 | VRAY | -0.04030 | -54.0% | 2.1762% | 5.6% |  |
| 2016-03-15 | VRX@2004-01-02 | VRX | -0.03818 | -51.5% | 1.9651% | 5.1% |  |
| 2020-09-14 | NABI@2004-01-02 | VXRT | -0.03121 | 46.8% | -1.4603% | -3.8% |  |
| 2019-08-08 | ICUI@2004-01-02 | ICUI | -0.04044 | -33.3% | 1.3450% | 3.5% |  |
| 2015-07-01 | BAX@2004-01-02 | BAX | -0.02623 | -44.4% | 1.1653% | 3.0% |  |
| 2017-05-18 | ELGX@2004-01-02 | ELGX | -0.02882 | -36.7% | 1.0578% | 2.7% |  |
| 2020-03-19 | ITEK@2015-02-18 | RCKT | -0.03201 | 32.9% | -1.0517% | -2.7% |  |
| 2019-05-07 | MYL@2004-01-02 | MYL | -0.04307 | -23.8% | 1.0256% | 2.6% |  |
| 2014-12-08 | CBST@2004-01-02 | CBST | -0.02645 | 35.3% | -0.9334% | -2.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.95

- Top 1% of name-days: 24% of the gross P&L (23% of the absolute contributions); top 10 names: 32%.
- Returns clipped at ±30%: gross Sharpe 0.90 (return a year 3.40% against 3.76%).
- Against the market: long side 1.40% a year (Sharpe 0.32), short side 2.34% (Sharpe 0.42; positive = its names lagged the market); long share 37%. Raw: long 8.60%, short -4.84%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 35% | 1.30% | 0.59 | 0.18 |
| mid | 41% | 1.56% | 0.65 | 0.22 |
| high | 24% | 0.90% | 0.34 | 0.50 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AKN@2004-11-24 | AKRX | 0.445% | 11.8% | 1530 |
| RDYN@2006-06-28 | CSII | 0.372% | 9.9% | 1616 |
| ABT@2004-01-02 | ABT | -0.234% | -6.2% | 2286 |
| ENDP@2004-01-02 | ENDP | 0.223% | 5.9% | 1717 |
| HYH@2014-11-03 | AVNS | -0.214% | -5.7% | 1552 |
| SPPI@2004-01-02 | SPPI | 0.212% | 5.6% | 1361 |
| HAE@2004-01-02 | HAE | 0.197% | 5.2% | 2286 |
| HTWR@2009-02-25 |  | 0.187% | 5.0% | 820 |
| ISRG@2004-01-02 | ISRG | 0.178% | 4.7% | 2286 |
| MDT@2004-01-02 | MDT | -0.171% | -4.6% | 2286 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-26 | SPPI@2004-01-02 | SPPI | -0.03662 | -60.0% | 2.1970% | 5.9% |  |
| 2016-03-15 | VRX@2004-01-02 | VRX | -0.03706 | -51.5% | 1.9071% | 5.1% |  |
| 2019-08-09 | VRAY@2016-03-31 | VRAY | -0.03505 | -54.0% | 1.8927% | 5.0% |  |
| 2020-09-14 | NABI@2004-01-02 | VXRT | -0.03368 | 46.8% | -1.5758% | -4.2% |  |
| 2015-07-01 | BAX@2004-01-02 | BAX | -0.02546 | -44.4% | 1.1312% | 3.0% |  |
| 2017-11-02 | THS@2005-06-28 | THS | -0.03200 | -35.2% | 1.1249% | 3.0% |  |
| 2021-07-13 | VIVO@2004-01-02 | VIVO | -0.04876 | -22.9% | 1.1162% | 3.0% |  |
| 2020-11-09 | QDEL@2004-01-02 | QDEL | -0.03904 | -28.1% | 1.0990% | 2.9% |  |
| 2019-08-08 | ICUI@2004-01-02 | ICUI | -0.03289 | -33.3% | 1.0938% | 2.9% |  |
| 2017-05-18 | ELGX@2004-01-02 | ELGX | -0.02931 | -36.7% | 1.0756% | 2.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 1.07 | 1.06 | 0.53 |

## Trials

Trials in this window, every evaluation counted: **77,016**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
