# r2_fc22_profit_crossing__ctrl_roa

Control (profitability): net_income_ttm / assets, the panel's point-in-time values, all names.

Family FU-C, catalogue idea FC22; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.25** |
| Sharpe, gross, unsmoothed | 0.25 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.32 / 0.32 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.40 / 0.40 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -277% / 13% / -4% |
| rank IC (1 session ahead), mean | 0.0067 |
| IC information ratio, annualised | 1.97 |
| IC t-stat (Newey-West, 10 lags) | 5.58 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0067 / 5.58 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.69 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.25 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.02 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.02 |
| Sharpe, net, traded one session later | -0.05 |
| Sharpe, net of the cost model ($100M) | -0.32 |
| annual return, net of 5 bps | -0.06% |
| daily turnover | 3.1% |
| cost-model cost a year | 1.06% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.52% / 0.03% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 93% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.67.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.25 | -0.05 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.25 | -0.05 |
| residual Sharpe after momentum and reversal | 0.32 | 0.14 |
| Sharpe, gross, returns clipped at ±30% | 0.40 | 0.08 |
| rank IC x 100 | 0.67 | 0.94 |
| IC t-stat | 5.58 | 4.77 |
| P&L t-stat, gross, unsmoothed | 0.69 | -0.14 |
| Sharpe, gross, best-net half-life | 0.25 | -0.05 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.02 | -0.18 |
| best-net half-life | 0 | 0 |
| style R² | 0.52 | 0.83 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.25 | **0.32** | -0.05 | -0.02 | 0.01 |
| unsmoothed (h0) | 0.25 | 0.32 | -0.05 | -0.02 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.12 | -0.45 | 0.08 | 0.04 | -0.27 | -0.10 | 0.05 | -0.09 | 0.19 | 0.21 | 0.10 | 0.62 | 0.12 | -0.18 | 0.52 | -0.47 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.02 | 0.25 | -0.06% | 0.39% | 3.1% |
| 2 | -0.03 | 0.22 | -0.08% | 0.32% | 2.5% |
| 5 | -0.06 | 0.18 | -0.13% | 0.30% | 2.3% |
| 10 | -0.08 | 0.16 | -0.18% | 0.28% | 2.3% |
| 20 | -0.09 | 0.15 | -0.20% | 0.28% | 2.2% |
| 40 | -0.09 | 0.15 | -0.19% | 0.28% | 2.2% |
| 60 | -0.07 | 0.17 | -0.15% | 0.28% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.67 | 0.66 | 0.65 | 0.64 | 0.64 | 0.63 | 0.63 | 0.63 | 0.62 | 0.61 | 0.61 | 0.61 | 0.60 | 0.60 | 0.59 | 0.59 | 0.59 | 0.59 | 0.59 | 0.58 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.59 | -0.61 | -0.97 | -0.61 | -0.97 | -0.61 | -0.97 |
| 2013 | 0.33 | -1.31 | -1.73 | -1.31 | -1.73 | -1.31 | -1.73 |
| 2014 | 0.44 | -0.68 | -1.00 | -0.68 | -1.00 | -0.68 | -1.00 |
| 2015 | 0.84 | 1.49 | 1.17 | 1.49 | 1.17 | 1.49 | 1.17 |
| 2016 | 0.83 | 1.65 | 1.36 | 1.65 | 1.36 | 1.65 | 1.36 |
| 2017 | 1.08 | 0.03 | -0.31 | 0.03 | -0.31 | 0.03 | -0.31 |
| 2018 | 0.45 | -0.09 | -0.39 | -0.09 | -0.39 | -0.09 | -0.39 |
| 2019 | 0.35 | -0.66 | -0.99 | -0.66 | -0.99 | -0.66 | -0.99 |
| 2020 | 0.17 | -0.63 | -0.84 | -0.63 | -0.84 | -0.63 | -0.84 |
| 2021 | 1.66 | 2.31 | 2.09 | 2.31 | 2.09 | 2.31 | 2.09 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.25

- Top 1% of name-days: -277% of the gross P&L (13% of the absolute contributions); top 10 names: -4%.
- Returns clipped at ±30%: gross Sharpe 0.40 (return a year 0.90% against 0.58%).
- Against the market: long side 0.52% a year (Sharpe 0.42), short side 0.03% (Sharpe 0.02; positive = its names lagged the market); long share 95%. Raw: long 8.40%, short -7.82%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 135% | 0.79% | 0.69 | 0.33 |
| mid | -6% | -0.03% | -0.03 | 0.34 |
| high | -29% | -0.17% | -0.19 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.072% | -12.3% | 2478 |
| STMP@2004-01-02 |  | 0.059% | 10.2% | 2424 |
| ADPT@2014-06-25 | ADPT | -0.056% | -9.7% | 442 |
| UBNT@2011-10-14 | UI | 0.055% | 9.4% | 2307 |
| ALNY@2004-05-28 | ALNY | -0.049% | -8.5% | 2517 |
| AVII@2004-01-02 | SRPT | -0.049% | -8.5% | 2328 |
| MED@2004-01-02 | MED | 0.045% | 7.8% | 2465 |
| MANH@2004-01-02 | MANH | 0.045% | 7.7% | 2480 |
| TREE@2008-08-21 | TREE | 0.044% | 7.6% | 1742 |
| AMHC@2004-01-02 | TVTY | -0.043% | -7.4% | 2466 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00093 | 281.1% | -0.2612% | -4.5% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00157 | 146.0% | 0.2293% | 3.9% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00129 | 168.1% | -0.2165% | -3.7% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00101 | 199.7% | -0.2026% | -3.5% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00089 | 171.6% | -0.1523% | -2.6% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | 0.00163 | 91.1% | 0.1485% | 2.6% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00049 | 295.4% | -0.1447% | -2.5% |  |
| 2016-11-02 | ADPT@2014-06-25 | ADPT | 0.00201 | -68.0% | -0.1369% | -2.4% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00117 | 114.4% | -0.1333% | -2.3% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00069 | 193.5% | -0.1331% | -2.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.97 | 0.50 | 0.62 |

## Trials

Trials in this window, every evaluation counted: **68,238**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
