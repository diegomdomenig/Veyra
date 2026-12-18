# r2_fc8_profit_trend__lvl_ols

Mean of the centred ranks of the gross-profitability level and the plain 8-quarter slope (__ols8).

Family FU-C, catalogue idea FC8; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.44** |
| Sharpe, gross, unsmoothed | 0.44 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.37 / 0.35 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.40 / 0.37 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -206% / 11% / 115% |
| rank IC (1 session ahead), mean | 0.0063 |
| IC information ratio, annualised | 1.61 |
| IC t-stat (Newey-West, 10 lags) | 2.17 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0063 / 2.17 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.64 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.44 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.24 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.24 |
| Sharpe, net, traded one session later | 0.22 |
| Sharpe, net of the cost model ($100M) | 0.04 |
| annual return, net of 5 bps | 0.64% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.86% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.26% / 0.96% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 55% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.44 | 0.38 |
| best-gross half-life | 60 | 0 |
| Sharpe, gross, unsmoothed | 0.44 | 0.38 |
| residual Sharpe after momentum and reversal | 0.37 | 0.14 |
| Sharpe, gross, returns clipped at ±30% | 0.40 | 0.32 |
| rank IC x 100 | 0.63 | 0.77 |
| IC t-stat | 2.17 | 2.45 |
| P&L t-stat, gross, unsmoothed | 0.64 | 0.54 |
| Sharpe, gross, best-net half-life | 0.44 | 0.36 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.24 | 0.18 |
| best-net half-life | 60 | 60 |
| style R² | 0.47 | 0.52 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.44 | **0.37** | 0.23 | 0.05 | 0.18 |
| unsmoothed (h0) | 0.44 | 0.35 | 0.30 | 0.05 | 0.32 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.18 | -0.20 | -0.16 | 0.02 | -0.02 | -0.10 | 0.36 | -0.04 | 0.10 | 0.13 | -0.15 | -0.29 | 0.36 | -0.13 | 0.18 | 0.47 | -0.01 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.19 | 0.44 | 0.53% | 0.41% | 3.3% |
| 2 | 0.16 | 0.39 | 0.44% | 0.36% | 2.8% |
| 5 | 0.14 | 0.36 | 0.39% | 0.34% | 2.7% |
| 10 | 0.08 | 0.30 | 0.22% | 0.33% | 2.6% |
| 20 | 0.10 | 0.31 | 0.27% | 0.32% | 2.6% |
| 40 | 0.16 | 0.37 | 0.44% | 0.32% | 2.5% |
| 60 | 0.24 | 0.44 | 0.64% | 0.32% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.63 | 0.62 | 0.64 | 0.62 | 0.66 | 0.66 | 0.69 | 0.67 | 0.69 | 0.70 | 0.72 | 0.71 | 0.74 | 0.74 | 0.69 | 0.68 | 0.66 | 0.66 | 0.63 | 0.63 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.35 | -0.14 | -0.34 | 0.07 | -0.16 | -0.14 | -0.34 |
| 2023 | 0.91 | 1.16 | 0.94 | 0.88 | 0.62 | 1.16 | 0.94 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.44

- Top 1% of name-days: -206% of the gross P&L (11% of the absolute contributions); top 10 names: 115%.
- Returns clipped at ±30%: gross Sharpe 0.40 (return a year 1.06% against 1.21%).
- Against the market: long side 0.26% a year (Sharpe 0.11), short side 0.96% (Sharpe 0.49; positive = its names lagged the market); long share 21%. Raw: long 1.15%, short 0.05%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 33% | 0.40% | 0.33 | 0.32 |
| mid | 85% | 1.03% | 0.81 | 0.33 |
| high | -18% | -0.22% | -0.16 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| EVA@2015-04-29 | EVA | 0.270% | 22.4% | 378 |
| ELF@2016-09-22 | ELF | 0.167% | 13.8% | 501 |
| BRBR@2019-10-17 | BRBR | 0.142% | 11.8% | 418 |
| NVTA@2015-02-12 | NVTA | 0.123% | 10.2% | 104 |
| CELH@2017-05-24 | CELH | 0.117% | 9.7% | 501 |
| FIC@2004-01-02 | FICO | 0.114% | 9.4% | 501 |
| SMCI@2007-03-29 | SMCI | 0.114% | 9.4% | 376 |
| NSTG@2013-06-26 | NSTG | 0.114% | 9.4% | 376 |
| AEHR@2004-01-02 | AEHR | 0.113% | 9.3% | 501 |
| TREE@2008-08-21 | TREE | 0.112% | 9.3% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-06-26 | FGEN@2014-11-14 | FGEN | -0.00196 | -83.1% | 0.1628% | 6.8% | yes |
| 2023-05-04 | EVA@2015-04-29 | EVA | -0.00240 | -67.2% | 0.1610% | 6.7% |  |
| 2022-11-10 | RUBI@2014-04-02 | MGNI | -0.00215 | 65.6% | -0.1409% | -5.9% |  |
| 2022-08-09 | QTRX@2017-12-07 | QTRX | -0.00216 | -54.8% | 0.1184% | 4.9% |  |
| 2022-05-10 | BHVN@2017-05-04 | BHVN | 0.00154 | 68.4% | 0.1055% | 4.4% |  |
| 2023-11-07 | TMDX@2019-05-02 | TMDX | 0.00198 | 51.2% | 0.1014% | 4.2% |  |
| 2023-06-08 | CVNA@2017-04-28 | CVNA | -0.00180 | 56.0% | -0.1006% | -4.2% |  |
| 2022-03-14 | NKTR@2004-01-02 | NKTR | -0.00165 | -60.9% | 0.1005% | 4.2% |  |
| 2023-08-25 | DOMO@2018-06-29 | DOMO | 0.00279 | -35.8% | -0.0999% | -4.2% |  |
| 2023-08-21 | NSSC@2004-02-24 | NSSC | 0.00210 | -45.0% | -0.0944% | -3.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.44

- Top 1% of name-days: -200% of the gross P&L (11% of the absolute contributions); top 10 names: 47%.
- Returns clipped at ±30%: gross Sharpe 0.37 (return a year 1.00% against 1.19%).
- Against the market: long side 0.17% a year (Sharpe 0.08), short side 1.03% (Sharpe 0.50; positive = its names lagged the market); long share 14%. Raw: long 1.06%, short 0.12%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 37% | 0.44% | 0.38 | 0.32 |
| mid | 74% | 0.87% | 0.71 | 0.33 |
| high | -11% | -0.13% | -0.09 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| EVA@2015-04-29 | EVA | 0.188% | 15.9% | 261 |
| MARA@2014-07-28 | MARA | -0.170% | -14.3% | 457 |
| ELF@2016-09-22 | ELF | 0.167% | 14.1% | 501 |
| BRBR@2019-10-17 | BRBR | 0.128% | 10.8% | 418 |
| W@2014-10-02 | W | 0.123% | 10.4% | 501 |
| SMCI@2007-03-29 | SMCI | 0.123% | 10.3% | 376 |
| CUTR@2004-03-31 | CUTR | 0.120% | 10.1% | 461 |
| SNAP@2017-03-02 | SNAP | -0.120% | -10.1% | 501 |
| CYH@2004-01-02 | CYH | -0.116% | -9.8% | 125 |
| TWLO@2016-06-23 | TWLO | 0.111% | 9.3% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-06-26 | FGEN@2014-11-14 | FGEN | -0.00183 | -83.1% | 0.1518% | 6.4% | yes |
| 2023-05-04 | EVA@2015-04-29 | EVA | -0.00216 | -67.2% | 0.1454% | 6.2% |  |
| 2022-11-10 | RUBI@2014-04-02 | MGNI | -0.00206 | 65.6% | -0.1349% | -5.7% |  |
| 2022-05-10 | BHVN@2017-05-04 | BHVN | 0.00177 | 68.4% | 0.1211% | 5.1% |  |
| 2022-08-09 | QTRX@2017-12-07 | QTRX | -0.00210 | -54.8% | 0.1150% | 4.9% |  |
| 2022-08-09 | VTNR@2013-02-13 | VTNR | -0.00240 | -44.2% | 0.1060% | 4.5% |  |
| 2022-03-14 | NKTR@2004-01-02 | NKTR | -0.00173 | -60.9% | 0.1054% | 4.5% |  |
| 2023-11-07 | TMDX@2019-05-02 | TMDX | 0.00199 | 51.2% | 0.1020% | 4.3% |  |
| 2023-08-21 | NSSC@2004-02-24 | NSSC | 0.00215 | -45.0% | -0.0966% | -4.1% |  |
| 2022-12-07 | CVNA@2017-04-28 | CVNA | -0.00221 | -42.9% | 0.0949% | 4.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.80 | 0.68 | 0.54 |

## Trials

Trials in this window, every evaluation counted: **2,822**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
