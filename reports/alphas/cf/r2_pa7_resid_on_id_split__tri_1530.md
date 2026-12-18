# r2_pa7_resid_on_id_split__tri_1530

Minus the centred linear 60-session kernel of the intraday PCA residual, the open -> 15:30 residual of t as its newest day.

Family PX-A, catalogue idea PA7; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.41** |
| Sharpe, gross, unsmoothed | 0.41 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.34 / 0.34 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.42 / 0.42 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 30% / 10% / 14% |
| rank IC (1 session ahead), mean | 0.0001 |
| IC information ratio, annualised | 0.04 |
| IC t-stat (Newey-West, 10 lags) | 0.06 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0001 / 0.06 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.59 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.04 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.51 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.20 |
| Sharpe, net, traded one session later | -0.55 |
| Sharpe, net of the cost model ($100M) | -1.07 |
| annual return, net of 5 bps | -1.22% |
| daily turnover | 7.0% |
| cost-model cost a year | 2.20% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.64% / 0.54% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 95% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.98.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.41 | 0.68 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.41 | 0.68 |
| residual Sharpe after momentum and reversal | 0.34 | 0.21 |
| Sharpe, gross, returns clipped at ±30% | 0.42 | 0.71 |
| rank IC x 100 | 0.01 | 0.14 |
| IC t-stat | 0.06 | 0.54 |
| P&L t-stat, gross, unsmoothed | 0.59 | 0.98 |
| Sharpe, gross, best-net half-life | -0.04 | 0.06 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.51 | -0.39 |
| best-net half-life | 60 | 60 |
| style R² | 0.33 | 0.32 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.41 | **0.34** | 0.08 | 0.38 | 0.43 |
| unsmoothed (h0) | 0.41 | 0.34 | 0.08 | 0.38 | 0.43 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.37 | 0.34 | 0.03 | 0.01 | 0.02 | 0.38 | -0.25 | -0.31 | 0.16 | -0.36 | -0.00 | -0.01 | -0.16 | -0.06 | 0.07 | 0.33 | -0.51 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.20 | 0.41 | -2.87% | 3.61% | 28.6% |
| 2 | -0.79 | 0.07 | -1.78% | 1.70% | 13.5% |
| 5 | -0.89 | -0.18 | -1.91% | 1.27% | 10.1% |
| 10 | -0.96 | -0.32 | -2.00% | 1.09% | 8.6% |
| 20 | -0.83 | -0.26 | -1.78% | 0.98% | 7.8% |
| 40 | -0.60 | -0.09 | -1.36% | 0.91% | 7.2% |
| 60 | -0.51 | -0.04 | -1.22% | 0.88% | 7.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.01 | -0.17 | -0.13 | -0.12 | -0.11 | -0.08 | -0.03 | -0.12 | -0.08 | -0.08 | -0.08 | -0.11 | -0.09 | -0.13 | -0.17 | -0.22 | -0.21 | -0.23 | -0.29 | -0.26 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -0.11 | 0.18 | -1.20 | 0.18 | -1.20 | 0.07 | -0.37 |
| 2023 | 0.14 | 0.76 | -1.25 | 0.76 | -1.25 | -0.17 | -0.71 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.41

- Top 1% of name-days: 30% of the gross P&L (10% of the absolute contributions); top 10 names: 14%.
- Returns clipped at ±30%: gross Sharpe 0.42 (return a year 0.99% against 0.99%).
- Against the market: long side 0.49% a year (Sharpe 0.38), short side 0.50% (Sharpe 0.40; positive = its names lagged the market); long share 50%. Raw: long 1.42%, short -0.43%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -42% | -0.41% | -0.39 | 0.33 |
| mid | 174% | 1.71% | 1.47 | 0.33 |
| high | -32% | -0.31% | -0.26 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MARA@2014-07-28 | MARA | -0.176% | -17.9% | 430 |
| SPWRA@2008-09-30 | SPWR | 0.123% | 12.5% | 461 |
| SI@2019-11-07 | SI | -0.118% | -12.0% | 314 |
| RETA@2016-05-26 | RETA | 0.107% | 10.9% | 407 |
| RUN@2015-08-05 | RUN | 0.106% | 10.8% | 501 |
| FVRR@2019-06-13 | FVRR | 0.095% | 9.6% | 501 |
| COIN@2021-04-14 | COIN | -0.092% | -9.3% | 388 |
| NOVA@2019-07-25 | NOVA | 0.092% | 9.3% | 501 |
| HMST@2012-02-10 | HMST | -0.086% | -8.7% | 461 |
| DKNG@2020-04-24 | DKNG | 0.083% | 8.5% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-12-19 | SNTA@2007-02-06 | MDGL | 0.00087 | 268.1% | 0.2331% | 11.9% |  |
| 2023-03-01 | RETA@2016-05-26 | RETA | 0.00071 | 198.9% | 0.1414% | 7.2% |  |
| 2023-12-08 | MBI@2004-01-02 | MBI | -0.00147 | 81.8% | -0.1203% | -6.1% |  |
| 2022-08-04 | CCXI@2012-02-08 | CCXI | 0.00097 | 109.2% | 0.1059% | 5.4% |  |
| 2023-07-17 | BBIO@2019-06-27 | BBIO | -0.00113 | 75.9% | -0.0860% | -4.4% |  |
| 2022-09-28 | PRTA@2012-12-21 | PRTA | -0.00095 | 87.5% | -0.0831% | -4.2% |  |
| 2022-06-03 | TPTX@2019-04-17 | TPTX | -0.00068 | 118.4% | -0.0800% | -4.1% |  |
| 2022-01-19 | ZGNX@2010-11-23 | ZGNX | -0.00121 | 65.7% | -0.0793% | -4.1% |  |
| 2023-11-07 | VTYX@2021-10-21 | VTYX | 0.00096 | -80.6% | -0.0772% | -3.9% | yes |
| 2023-05-05 | FCBP@2004-01-02 | PACW | 0.00090 | 81.7% | 0.0732% | 3.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.25 | 0.11 | 0.04 |

## Trials

Trials in this window, every evaluation counted: **1,520**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
