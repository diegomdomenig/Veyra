# r2_fl34_nt_late_filing_drift__hl21

FL34 late-filing drift: minus the sum over the firm's NT 10-K / NT 10-Q notices (known by 15:30, member on the known day, same form within 5 sessions counted once) of weight x 0.5^((t - t0)/h), weight 1.5 for an NT 10-Q and 1 for an NT 10-K, traded from the close of the known day; others 0, sessions with no live notice NaN; half-life 21 sessions, kernel cut at 105.

Family FL, catalogue idea FL34; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.64** |
| Sharpe, gross, unsmoothed | 0.64 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.57 / 0.57 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.58 / 0.63 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -87% / 44% / -47% |
| rank IC (1 session ahead), mean | -0.0053 |
| IC information ratio, annualised | -0.84 |
| IC t-stat (Newey-West, 10 lags) | -2.65 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | -0.0038 / -0.75 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.06 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.64 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.48 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.48 |
| Sharpe, net, traded one session later | 0.46 |
| Sharpe, net of the cost model ($100M) | 0.17 |
| annual return, net of 5 bps | 1.88% |
| daily turnover | 3.2% |
| cost-model cost a year | 1.63% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.23% / 2.73% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.64 | 0.63 |
| best-gross half-life | 20 | 0 |
| Sharpe, gross, unsmoothed | 0.64 | 0.63 |
| residual Sharpe after momentum and reversal | 0.57 | 0.68 |
| Sharpe, gross, returns clipped at ±30% | 0.58 | 0.66 |
| rank IC x 100 | -0.53 | 0.17 |
| IC t-stat | -2.65 | 1.06 |
| P&L t-stat, gross, unsmoothed | 2.06 | 1.94 |
| Sharpe, gross, best-net half-life | 0.64 | 0.62 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.48 | 0.50 |
| best-net half-life | 20 | 20 |
| style R² | 0.06 | 0.19 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.64 | **0.57** | 0.17 | 0.01 | 0.04 |
| unsmoothed (h0) | 0.64 | 0.57 | 0.17 | 0.01 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | -0.02 | -0.02 | 0.03 | -0.00 | -0.08 | 0.17 | -0.01 | 0.04 | 0.09 | -0.10 | -0.09 | -0.07 | -0.09 | 0.02 | 0.06 | 0.44 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.43 | 0.64 | 1.91% | 0.69% | 5.5% |
| 2 | 0.44 | 0.62 | 1.96% | 0.55% | 4.3% |
| 5 | 0.44 | 0.61 | 1.91% | 0.49% | 3.9% |
| 10 | 0.46 | 0.62 | 1.92% | 0.44% | 3.5% |
| 20 | 0.48 | 0.64 | 1.88% | 0.40% | 3.2% |
| 40 | 0.45 | 0.62 | 1.61% | 0.36% | 2.9% |
| 60 | 0.42 | 0.61 | 1.40% | 0.35% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.53 | -0.56 | -0.58 | -0.58 | -0.58 | -0.54 | -0.53 | -0.53 | -0.52 | -0.52 | -0.52 | -0.50 | -0.49 | -0.46 | -0.46 | -0.42 | -0.44 | -0.43 | -0.47 | -0.46 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -1.03 | -0.70 | -0.88 | -0.05 | -0.29 | -0.70 | -0.88 |
| 2013 | -0.43 | 0.56 | 0.35 | 0.38 | 0.12 | 0.56 | 0.35 |
| 2014 | -0.96 | 2.27 | 2.04 | 1.54 | 1.24 | 2.27 | 2.04 |
| 2015 | -0.46 | 0.65 | 0.49 | 0.74 | 0.52 | 0.65 | 0.49 |
| 2016 | 0.53 | -0.51 | -0.70 | -0.75 | -0.98 | -0.51 | -0.70 |
| 2017 | -0.16 | 1.99 | 1.81 | 1.84 | 1.63 | 1.99 | 1.81 |
| 2018 | 0.20 | 3.29 | 3.11 | 3.18 | 2.97 | 3.29 | 3.11 |
| 2019 | 0.24 | -0.21 | -0.38 | 1.05 | 0.80 | -0.21 | -0.38 |
| 2020 | -0.70 | 0.98 | 0.84 | 0.13 | -0.05 | 0.98 | 0.84 |
| 2021 | -2.56 | -0.74 | -0.86 | -0.60 | -0.75 | -0.74 | -0.86 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.64

- Top 1% of name-days: -87% of the gross P&L (44% of the absolute contributions); top 10 names: -47%.
- Returns clipped at ±30%: gross Sharpe 0.58 (return a year 2.19% against 2.53%).
- Against the market: long side -0.23% a year (Sharpe -0.13), short side 2.73% (Sharpe 0.65; positive = its names lagged the market); long share -9%. Raw: long 7.63%, short -5.10%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 74% | 1.87% | 0.63 | 0.44 |
| mid | -7% | -0.17% | -0.07 | 0.32 |
| high | 33% | 0.84% | 0.43 | 0.24 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FLR@2004-01-02 | FLR | -0.353% | -13.9% | 2517 |
| GVA@2004-01-02 | GVA | -0.305% | -12.1% | 2517 |
| CRS@2004-01-02 | CRS | -0.281% | -11.1% | 2517 |
| BE@2018-07-25 | BE | -0.280% | -11.1% | 547 |
| PUMP@2017-03-17 | PUMP | 0.278% | 11.0% | 525 |
| NVAX@2004-01-02 | NVAX | -0.252% | -10.0% | 985 |
| CWEI@2004-01-02 |  | -0.236% | -9.3% | 1340 |
| XON@2013-08-08 |  | 0.235% | 9.3% | 1343 |
| AEGR@2010-10-22 | AEGR | 0.227% | 9.0% | 817 |
| SUPN@2012-05-01 | SUPN | -0.222% | -8.8% | 1638 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-29 | NVAX@2004-01-02 | NVAX | -0.03344 | 64.9% | -2.1692% | -8.6% |  |
| 2015-02-13 | MX@2011-03-11 | MX | -0.02638 | -49.9% | 1.3174% | 5.2% |  |
| 2018-10-26 | FLEX@2004-01-02 | FLEX | -0.03308 | -35.0% | 1.1581% | 4.6% |  |
| 2019-03-14 | WAGE@2012-05-10 | WAGE | -0.03742 | 30.5% | -1.1426% | -4.5% |  |
| 2020-03-09 | PUMP@2017-03-17 | PUMP | -0.02726 | -41.8% | 1.1386% | 4.5% |  |
| 2020-03-09 | APYw@2018-04-27 | APY | -0.02521 | -44.2% | 1.1138% | 4.4% |  |
| 2015-11-06 | CAND@2004-01-02 | ICON | -0.01890 | -57.2% | 1.0817% | 4.3% |  |
| 2017-10-30 | CAND@2004-01-02 | ICON | -0.01713 | -62.3% | 1.0675% | 4.2% |  |
| 2012-02-09 | DMND@2005-07-21 | DMND | -0.02843 | -36.9% | 1.0493% | 4.1% |  |
| 2021-09-13 | MWK@2019-06-12 | ATER | -0.01975 | 52.4% | -1.0345% | -4.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.64

- Top 1% of name-days: -64% of the gross P&L (48% of the absolute contributions); top 10 names: -45%.
- Returns clipped at ±30%: gross Sharpe 0.63 (return a year 2.66% against 2.86%).
- Against the market: long side -0.28% a year (Sharpe -0.15), short side 3.09% (Sharpe 0.65; positive = its names lagged the market); long share -10%. Raw: long 7.59%, short -4.73%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 81% | 2.30% | 0.73 | 0.43 |
| mid | 6% | 0.18% | 0.07 | 0.32 |
| high | 13% | 0.37% | 0.16 | 0.24 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | -0.478% | -16.7% | 985 |
| FLR@2004-01-02 | FLR | -0.334% | -11.7% | 2517 |
| BE@2018-07-25 | BE | -0.328% | -11.5% | 547 |
| FLEX@2004-01-02 | FLEX | 0.290% | 10.2% | 2517 |
| GVA@2004-01-02 | GVA | -0.281% | -9.8% | 2517 |
| PUMP@2017-03-17 | PUMP | 0.273% | 9.6% | 525 |
| XON@2013-08-08 |  | 0.266% | 9.3% | 1343 |
| CWEI@2004-01-02 |  | -0.241% | -8.4% | 1340 |
| WCC@2004-01-02 | WCC | -0.232% | -8.1% | 2517 |
| SUPN@2012-05-01 | SUPN | -0.231% | -8.1% | 1638 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-29 | NVAX@2004-01-02 | NVAX | -0.04594 | 64.9% | -2.9800% | -10.4% |  |
| 2015-11-06 | CAND@2004-01-02 | ICON | -0.03187 | -57.2% | 1.8245% | 6.4% |  |
| 2018-10-26 | FLEX@2004-01-02 | FLEX | -0.05172 | -35.0% | 1.8109% | 6.3% |  |
| 2017-10-30 | CAND@2004-01-02 | ICON | -0.02680 | -62.3% | 1.6705% | 5.9% |  |
| 2020-10-01 | AVM@2004-01-02 | AMAG | -0.03301 | 45.2% | -1.4924% | -5.2% |  |
| 2015-02-13 | MX@2011-03-11 | MX | -0.02862 | -49.9% | 1.4289% | 5.0% |  |
| 2019-08-09 | DXC@2017-04-03 | DXC | -0.04322 | -30.5% | 1.3170% | 4.6% |  |
| 2012-02-09 | DMND@2005-07-21 | DMND | -0.03326 | -36.9% | 1.2276% | 4.3% |  |
| 2021-09-13 | MWK@2019-06-12 | ATER | -0.02208 | 52.4% | -1.1565% | -4.1% |  |
| 2021-11-05 | ARCT@2017-11-16 | ARCT | -0.06482 | -16.4% | 1.0622% | 3.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.43 | -0.47 | -0.35 |

## Trials

Trials in this window, every evaluation counted: **39,300**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
