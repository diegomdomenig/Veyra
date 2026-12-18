# r2_pa27_pci_pairs__band_lr_1530

__band_lr with M^ after a provisional update at 15:30 of t.

Family PX-A, catalogue idea PA27; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.69** |
| Sharpe, gross, unsmoothed | 0.69 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.76 / 0.76 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.84 / 0.84 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 12% / 10% / 63% |
| rank IC (1 session ahead), mean | 0.0008 |
| IC information ratio, annualised | 0.22 |
| IC t-stat (Newey-West, 10 lags) | 0.34 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0008 / 0.34 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.98 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.31 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.12 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.61 |
| Sharpe, net, traded one session later | -0.07 |
| Sharpe, net of the cost model ($100M) | -0.74 |
| annual return, net of 5 bps | -0.27% |
| daily turnover | 5.9% |
| cost-model cost a year | 2.20% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.74% / -1.01% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 21% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.69 | 0.85 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.69 | 0.85 |
| residual Sharpe after momentum and reversal | 0.76 | 0.64 |
| Sharpe, gross, returns clipped at ±30% | 0.84 | 0.98 |
| rank IC x 100 | 0.08 | 0.07 |
| IC t-stat | 0.34 | 0.26 |
| P&L t-stat, gross, unsmoothed | 0.98 | 1.24 |
| Sharpe, gross, best-net half-life | 0.31 | 0.43 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.12 | 0.08 |
| best-net half-life | 60 | 60 |
| style R² | 0.45 | 0.59 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.69 | **0.76** | -0.09 | 0.31 | 0.30 |
| unsmoothed (h0) | 0.69 | 0.76 | -0.09 | 0.31 | 0.30 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.31 | 0.19 | -0.12 | -0.05 | -0.08 | 0.15 | -0.53 | -0.09 | -0.06 | -0.21 | 0.24 | 0.27 | 0.10 | 0.28 | -0.10 | 0.45 | -0.45 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.61 | 0.69 | -4.09% | 5.58% | 44.3% |
| 2 | -0.56 | 0.64 | -1.43% | 2.81% | 22.3% |
| 5 | -0.47 | 0.45 | -1.21% | 2.10% | 16.7% |
| 10 | -1.06 | -0.26 | -2.63% | 1.73% | 13.7% |
| 20 | -0.86 | -0.27 | -2.16% | 1.24% | 9.8% |
| 40 | -0.32 | 0.15 | -0.78% | 0.88% | 7.0% |
| 60 | -0.12 | 0.31 | -0.27% | 0.75% | 5.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.08 | -0.05 | -0.16 | -0.03 | -0.03 | -0.04 | 0.25 | 0.16 | 0.09 | -0.01 | -0.03 | -0.10 | -0.15 | -0.37 | -0.55 | -0.55 | -0.59 | -0.71 | -0.72 | -0.56 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -0.32 | -0.47 | -2.74 | -0.47 | -2.74 | -0.07 | -0.52 |
| 2023 | 0.49 | 1.95 | -0.38 | 1.95 | -0.38 | 0.73 | 0.32 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.69

- Top 1% of name-days: 12% of the gross P&L (10% of the absolute contributions); top 10 names: 63%.
- Returns clipped at ±30%: gross Sharpe 0.84 (return a year 2.07% against 1.74%).
- Against the market: long side 2.30% a year (Sharpe 0.79), short side -0.56% (Sharpe -0.22; positive = its names lagged the market); long share 132%. Raw: long 3.23%, short -1.49%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -29% | -0.50% | -0.31 | 0.31 |
| mid | 85% | 1.48% | 0.90 | 0.33 |
| high | 44% | 0.76% | 0.46 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FCBP@2004-01-02 |  | 0.294% | 16.9% | 476 |
| DDOG@2019-09-19 | DDOG | 0.286% | 16.4% | 456 |
| ARCT@2017-11-16 | ARCT | 0.275% | 15.8% | 210 |
| MDB@2017-10-19 | MDB | 0.264% | 15.2% | 357 |
| BTAI@2018-03-08 | BTAI | -0.264% | -15.2% | 118 |
| ICHR@2016-12-09 | ICHR | 0.255% | 14.6% | 396 |
| MARA@2014-07-28 | MARA | -0.248% | -14.3% | 144 |
| BIGC@2020-08-05 | BIGC | 0.227% | 13.0% | 399 |
| FPTB@2004-01-02 | BANC | 0.216% | 12.4% | 468 |
| APPY@2007-08-28 | RIOT | -0.200% | -11.5% | 119 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-06-29 | BTAI@2018-03-08 | BTAI | 0.00517 | -63.8% | -0.3302% | -9.5% |  |
| 2022-02-28 | EPAM@2012-02-08 | EPAM | 0.00679 | -45.7% | -0.3099% | -9.0% |  |
| 2022-09-28 | PRTA@2012-12-21 | PRTA | -0.00350 | 87.5% | -0.3060% | -8.8% |  |
| 2023-03-10 | SIVB@2004-01-02 |  | 0.00474 | -55.0% | -0.2605% | -7.5% |  |
| 2022-02-17 | FSLY@2019-05-17 | FSLY | 0.00716 | -33.6% | -0.2407% | -7.0% |  |
| 2023-06-28 | RTP@2020-11-09 | JOBY | -0.00578 | 40.2% | -0.2325% | -6.7% |  |
| 2023-12-07 | CXM@2021-06-23 | CXM | -0.00653 | -33.5% | 0.2184% | 6.3% |  |
| 2023-08-14 | HE@2004-01-02 | HE | 0.00536 | -33.8% | -0.1811% | -5.2% |  |
| 2023-07-26 | FCBP@2004-01-02 | PACW | 0.00663 | 26.9% | 0.1786% | 5.2% |  |
| 2023-12-01 | PATH@2021-04-21 | PATH | -0.00648 | 26.7% | -0.1731% | -5.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.18 | -0.29 | 0.33 |

## Trials

Trials in this window, every evaluation counted: **5,062**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
