# r2_ps31_ats_signed_move__blk

Trade-size split from the tick summary: g = 3 R(block-volume share shock), blocks of 10,000 shares or $200,000 (large-trade moves followed).

Family PS, catalogue idea PS31; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.04** |
| Sharpe, gross, unsmoothed | 0.04 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.34 / 0.34 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.02 / -0.02 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -461% / 11% / 189% |
| rank IC (1 session ahead), mean | 0.0001 |
| IC information ratio, annualised | 0.04 |
| IC t-stat (Newey-West, 10 lags) | 0.13 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0001 / 0.13 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.11 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.19 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.35 |
| Sharpe, net of 5 bps/side, best-gross half-life | -10.83 |
| Sharpe, net, traded one session later | -1.35 |
| Sharpe, net of the cost model ($100M) | -2.79 |
| annual return, net of 5 bps | -1.99% |
| daily turnover | 11.5% |
| cost-model cost a year | 3.63% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.04% / -0.25% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 97% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.04 | 0.05 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.04 | 0.05 |
| residual Sharpe after momentum and reversal | 0.34 | 0.31 |
| Sharpe, gross, returns clipped at ±30% | -0.02 | -0.00 |
| rank IC x 100 | 0.01 | 0.01 |
| IC t-stat | 0.13 | 0.20 |
| P&L t-stat, gross, unsmoothed | 0.11 | 0.16 |
| Sharpe, gross, best-net half-life | -0.19 | -0.14 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.35 | -1.20 |
| best-net half-life | 60 | 60 |
| style R² | 0.35 | 0.37 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.04 | **0.34** | 0.02 | -0.11 | 0.16 |
| unsmoothed (h0) | 0.04 | 0.34 | 0.02 | -0.11 | 0.16 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.10 | 0.11 | 0.10 | -0.07 | 0.02 | 0.51 | 0.02 | 0.25 | 0.20 | -0.26 | -0.22 | -0.23 | -0.15 | 0.23 | 0.35 | -1.86 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -10.83 | 0.04 | -11.03% | 10.82% | 85.8% |
| 2 | -6.07 | -0.36 | -6.92% | 6.27% | 49.7% |
| 5 | -4.27 | -0.48 | -5.16% | 4.34% | 34.4% |
| 10 | -3.20 | -0.46 | -4.01% | 3.18% | 25.2% |
| 20 | -2.36 | -0.39 | -3.07% | 2.31% | 18.4% |
| 40 | -1.64 | -0.24 | -2.28% | 1.71% | 13.5% |
| 60 | -1.35 | -0.19 | -1.99% | 1.45% | 11.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.01 | -0.06 | -0.08 | -0.01 | -0.02 | -0.08 | -0.06 | 0.02 | -0.03 | 0.01 | 0.00 | 0.05 | -0.00 | -0.05 | -0.02 | -0.02 | 0.03 | 0.02 | -0.01 | 0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.19 | -0.50 | -14.39 | -0.50 | -14.39 | -1.38 | -2.82 |
| 2013 | -0.05 | 0.22 | -14.07 | 0.22 | -14.07 | 0.56 | -0.89 |
| 2014 | -0.06 | 0.64 | -12.57 | 0.64 | -12.57 | 0.22 | -1.40 |
| 2015 | -0.01 | 0.16 | -13.31 | 0.16 | -13.31 | -0.28 | -1.39 |
| 2016 | 0.28 | 2.77 | -9.74 | 2.77 | -9.74 | -0.95 | -2.33 |
| 2017 | 0.08 | 1.57 | -11.26 | 1.57 | -11.26 | 0.82 | -0.43 |
| 2018 | 0.12 | -0.29 | -12.67 | -0.29 | -12.67 | 1.05 | -0.15 |
| 2019 | -0.05 | -0.81 | -11.97 | -0.81 | -11.97 | 0.52 | -0.77 |
| 2020 | 0.03 | -1.26 | -7.46 | -1.26 | -7.46 | -1.11 | -1.87 |
| 2021 | -0.10 | -0.50 | -10.56 | -0.50 | -10.56 | -0.68 | -1.67 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.04

- Top 1% of name-days: -461% of the gross P&L (11% of the absolute contributions); top 10 names: 189%.
- Returns clipped at ±30%: gross Sharpe -0.02 (return a year -0.02% against 0.04%).
- Against the market: long side 0.07% a year (Sharpe 0.10), short side -0.03% (Sharpe -0.05; positive = its names lagged the market); long share 182%. Raw: long 7.95%, short -7.92%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 243% | 0.09% | 0.13 | 0.26 |
| mid | 132% | 0.05% | 0.07 | 0.36 |
| high | -275% | -0.10% | -0.17 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PBYI@2012-10-19 | PBYI | 0.043% | 115.3% | 1935 |
| LGF@2004-01-02 | LGF.A | 0.029% | 77.3% | 2496 |
| VRNT@2004-01-02 | VRNT | -0.027% | -73.6% | 2517 |
| FMC@2004-01-02 | FMC | 0.026% | 69.3% | 2517 |
| PETD@2004-01-02 | PDCE | -0.026% | -69.0% | 2517 |
| CWEI@2004-01-02 |  | 0.025% | 68.3% | 1337 |
| BWS@2004-01-02 | CAL | -0.025% | -66.9% | 2517 |
| STNG@2010-03-31 | STNG | 0.025% | 66.7% | 1438 |
| PPC@2009-12-29 | PPC | 0.024% | 65.5% | 2454 |
| ATRO@2004-01-02 | ATRO | -0.024% | -64.2% | 1795 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00085 | 295.4% | 0.2503% | 67.3% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00091 | 230.9% | 0.2093% | 56.2% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00073 | 193.5% | -0.1416% | -38.1% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00071 | 171.6% | -0.1212% | -32.6% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00098 | 121.7% | -0.1187% | -31.9% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.00109 | 99.8% | -0.1089% | -29.3% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00081 | 130.0% | -0.1048% | -28.2% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00094 | 109.7% | 0.1028% | 27.6% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00101 | 95.2% | -0.0963% | -25.9% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | 0.00098 | 95.1% | 0.0936% | 25.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.07 | 0.06 | -0.10 |

## Trials

Trials in this window, every evaluation counted: **26,910**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
