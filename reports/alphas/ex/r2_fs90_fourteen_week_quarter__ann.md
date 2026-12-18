# r2_fs90_fourteen_week_quarter__ann

Anniversary leg alone (-1).

Family FU-S, catalogue idea FS90; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.15** |
| Sharpe, gross, unsmoothed | 0.15 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.16 / 0.16 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.21 / 0.21 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 30% / 61% / -80% |
| rank IC (1 session ahead), mean | -0.0046 |
| IC information ratio, annualised | -0.63 |
| IC t-stat (Newey-West, 10 lags) | -1.55 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 100% |
| event IC (scored names only), mean / t-stat | 0.0128 / 0.37 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.48 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.15 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.04 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.04 |
| Sharpe, net, traded one session later | -0.12 |
| Sharpe, net of the cost model ($100M) | -1.44 |
| annual return, net of 5 bps | -0.40% |
| daily turnover | 15.0% |
| cost-model cost a year | 17.52% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.14% / 1.76% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 56% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.98.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.15 | 0.21 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.15 | 0.21 |
| residual Sharpe after momentum and reversal | 0.16 | 0.19 |
| Sharpe, gross, returns clipped at ±30% | 0.21 | 0.27 |
| rank IC x 100 | -0.46 | -0.04 |
| IC t-stat | -1.55 | -0.25 |
| P&L t-stat, gross, unsmoothed | 0.48 | 0.67 |
| Sharpe, gross, best-net half-life | 0.15 | 0.21 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.04 | 0.08 |
| best-net half-life | 0 | 0 |
| style R² | 0.01 | 0.01 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.15 | **0.16** | -0.03 | -0.01 | 0.00 |
| unsmoothed (h0) | 0.15 | 0.16 | -0.03 | -0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.01 | -0.02 | 0.03 | -0.03 | -0.06 | -0.01 | 0.01 | -0.00 | 0.03 | 0.02 | -0.00 | 0.02 | 0.05 | -0.02 | 0.01 | 0.02 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.04 | 0.15 | -0.40% | 1.89% | 15.0% |
| 2 | -0.21 | -0.04 | -2.12% | 1.50% | 11.9% |
| 5 | -0.07 | 0.09 | -0.59% | 1.21% | 9.6% |
| 10 | -0.19 | -0.04 | -1.46% | 0.95% | 7.5% |
| 20 | -0.15 | -0.02 | -1.02% | 0.68% | 5.4% |
| 40 | -0.16 | 0.02 | -0.61% | 0.44% | 3.5% |
| 60 | -0.30 | -0.12 | -1.04% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.46 | -0.45 | -0.26 | -0.25 | -0.07 | 0.03 | -0.18 | -0.20 | -0.06 | -0.04 | 0.11 | 0.17 | 0.30 | 0.36 | 0.29 | 0.30 | 0.46 | 0.28 | 0.00 | -0.25 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 1.15 | 1.97 | 1.76 | 1.97 | 1.76 | 1.97 | 1.76 |
| 2013 | -0.26 | 0.85 | 0.64 | 0.85 | 0.64 | 0.85 | 0.64 |
| 2014 | -0.83 | -0.94 | -1.04 | -0.94 | -1.04 | -0.94 | -1.04 |
| 2015 | 0.36 | 0.68 | 0.42 | 0.68 | 0.42 | 0.68 | 0.42 |
| 2016 | -0.44 | -0.33 | -0.60 | -0.33 | -0.60 | -0.33 | -0.60 |
| 2017 | -0.80 | -0.20 | -0.41 | -0.20 | -0.41 | -0.20 | -0.41 |
| 2018 | -0.97 | 1.06 | 0.80 | 1.06 | 0.80 | 1.06 | 0.80 |
| 2019 | -1.78 | -0.55 | -0.73 | -0.55 | -0.73 | -0.55 | -0.73 |
| 2020 | 0.35 | -0.02 | -0.17 | -0.02 | -0.17 | -0.02 | -0.17 |
| 2021 | -0.98 | 0.82 | 0.49 | 0.82 | 0.49 | 0.82 | 0.49 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.15

- Top 1% of name-days: 30% of the gross P&L (61% of the absolute contributions); top 10 names: -80%.
- Returns clipped at ±30%: gross Sharpe 0.21 (return a year 2.07% against 1.64%).
- Against the market: long side -0.14% a year (Sharpe -0.04), short side 1.76% (Sharpe 0.16; positive = its names lagged the market); long share -9%. Raw: long 4.06%, short -2.42%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -68% | -1.12% | -0.14 | 0.18 |
| mid | 126% | 2.07% | 0.33 | 0.18 |
| high | 42% | 0.68% | 0.12 | 0.21 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| IRF@2004-01-02 |  | -1.989% | -121.4% | 430 |
| FSLR@2006-11-17 | FSLR | 0.894% | 54.6% | 1411 |
| VSI@2009-10-28 | VSI | 0.846% | 51.6% | 891 |
| NTAP@2004-01-02 | NTAP | -0.742% | -45.3% | 1411 |
| LZB@2004-01-02 | LZB | -0.711% | -43.4% | 1411 |
| LULU@2007-07-30 | LULU | -0.680% | -41.5% | 1411 |
| HDS@2013-06-27 |  | 0.561% | 34.3% | 869 |
| EXEL@2004-01-02 | EXEL | -0.555% | -33.9% | 931 |
| WDC@2004-01-02 | WDC | 0.545% | 33.3% | 1411 |
| LW@2016-11-10 | LW | 0.524% | 32.0% | 520 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-08-20 | IRF@2004-01-02 | IRF | -0.37692 | 47.2% | -17.7957% | -108.8% |  |
| 2017-06-21 | LZB@2004-01-02 | LZB | -0.41235 | 22.1% | -9.1284% | -55.8% |  |
| 2013-02-26 | VSI@2009-10-28 | VSI | -0.46165 | -18.6% | 8.6021% | 52.6% |  |
| 2021-07-27 | LW@2016-11-10 | LW | -0.32481 | -13.5% | 4.3931% | 26.9% |  |
| 2020-03-19 | WSM@2004-01-02 | WSM | -0.16739 | 24.8% | -4.1492% | -25.4% |  |
| 2013-11-12 | HOLX@2004-01-02 | HOLX | -0.36400 | -10.4% | 3.7976% | 23.2% |  |
| 2019-09-25 | SGH@2017-05-24 | SGH | -0.32628 | -11.4% | 3.7291% | 22.8% |  |
| 2020-03-24 | LULU@2007-07-30 | LULU | -0.31359 | 11.9% | -3.7201% | -22.7% |  |
| 2013-11-21 | GMCR@2004-01-02 | GMCR | -0.26071 | 14.1% | -3.6853% | -22.5% |  |
| 2014-11-07 | VSAT@2004-01-02 | VSAT | -0.42121 | 8.5% | -3.5858% | -21.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.40 | -0.43 | -0.20 |

## Trials

Trials in this window, every evaluation counted: **61,448**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
