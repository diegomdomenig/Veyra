# r2_fl73_surprisal_warning_score__only_505

FL73 single component 505: minus the sum over the firm's 8-K item 5.05 events (known by 15:30, member on the known day, within 5 sessions counted once) of 0.5^((t - t0)/126), kernel cut at 1,003 sessions; others 0, sessions with none NaN.

Family FL, catalogue idea FL73; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.14** |
| Sharpe, gross, unsmoothed | 0.13 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.07 / 0.06 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.23 / 0.23 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -1474% / 27% / -432% |
| rank IC (1 session ahead), mean | 0.0000 |
| IC information ratio, annualised | 0.01 |
| IC t-stat (Newey-West, 10 lags) | 0.02 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 95% |
| event IC (scored names only), mean / t-stat | -0.0024 / -1.12 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.42 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.14 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.15 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.15 |
| Sharpe, net, traded one session later | -0.15 |
| Sharpe, net of the cost model ($100M) | -0.40 |
| annual return, net of 5 bps | -0.26% |
| daily turnover | 2.0% |
| cost-model cost a year | 0.70% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.09% / 0.34% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.97.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.14 | 0.09 |
| best-gross half-life | 10 | 10 |
| Sharpe, gross, unsmoothed | 0.13 | 0.07 |
| residual Sharpe after momentum and reversal | 0.07 | 0.07 |
| Sharpe, gross, returns clipped at ±30% | 0.23 | 0.16 |
| rank IC x 100 | 0.00 | -0.05 |
| IC t-stat | 0.02 | -0.50 |
| P&L t-stat, gross, unsmoothed | 0.42 | 0.23 |
| Sharpe, gross, best-net half-life | 0.14 | 0.09 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.15 | -0.17 |
| best-net half-life | 10 | 10 |
| style R² | 0.09 | 0.12 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.14 | **0.07** | 0.07 | -0.00 | 0.04 |
| unsmoothed (h0) | 0.13 | 0.06 | 0.07 | 0.00 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | -0.01 | 0.12 | -0.04 | -0.00 | 0.06 | 0.19 | 0.01 | 0.21 | -0.07 | -0.12 | -0.17 | -0.14 | -0.08 | 0.07 | 0.09 | -0.18 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.17 | 0.13 | -0.30% | 0.28% | 2.2% |
| 2 | -0.17 | 0.12 | -0.29% | 0.26% | 2.1% |
| 5 | -0.15 | 0.13 | -0.27% | 0.25% | 2.0% |
| 10 | -0.15 | 0.14 | -0.26% | 0.25% | 2.0% |
| 20 | -0.17 | 0.12 | -0.29% | 0.25% | 2.0% |
| 40 | -0.21 | 0.08 | -0.37% | 0.25% | 2.0% |
| 60 | -0.24 | 0.05 | -0.41% | 0.24% | 1.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.00 | -0.01 | -0.02 | -0.03 | -0.02 | -0.03 | -0.02 | -0.02 | -0.01 | -0.00 | 0.01 | 0.01 | 0.01 | -0.00 | 0.00 | 0.01 | 0.02 | 0.02 | 0.02 | 0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.24 | -0.29 | -0.64 | -0.21 | -0.58 | -0.29 | -0.64 |
| 2013 | 0.90 | 1.32 | 0.96 | 1.32 | 0.94 | 1.32 | 0.96 |
| 2014 | -0.46 | 0.84 | 0.49 | 0.71 | 0.34 | 0.84 | 0.49 |
| 2015 | -0.38 | 0.65 | 0.35 | 0.70 | 0.38 | 0.65 | 0.35 |
| 2016 | 0.39 | -2.49 | -2.77 | -2.50 | -2.79 | -2.49 | -2.77 |
| 2017 | -0.23 | 2.59 | 2.28 | 2.50 | 2.18 | 2.59 | 2.28 |
| 2018 | -0.18 | -0.70 | -0.99 | -0.81 | -1.11 | -0.70 | -0.99 |
| 2019 | 0.10 | 0.89 | 0.61 | 0.68 | 0.39 | 0.89 | 0.61 |
| 2020 | -0.23 | 0.90 | 0.65 | 1.04 | 0.79 | 0.90 | 0.65 |
| 2021 | 0.36 | -1.48 | -1.73 | -1.41 | -1.67 | -1.48 | -1.73 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.14

- Top 1% of name-days: -1474% of the gross P&L (27% of the absolute contributions); top 10 names: -432%.
- Returns clipped at ±30%: gross Sharpe 0.23 (return a year 0.38% against 0.24%).
- Against the market: long side -0.09% a year (Sharpe -0.11), short side 0.34% (Sharpe 0.18; positive = its names lagged the market); long share -37%. Raw: long 7.77%, short -7.53%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -92% | -0.22% | -0.18 | 0.33 |
| mid | 172% | 0.42% | 0.33 | 0.32 |
| high | 20% | 0.05% | 0.04 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVGO@2009-08-06 | AVGO | -0.149% | -61.3% | 2517 |
| CCS@2014-06-18 | CCS | -0.127% | -52.6% | 796 |
| RCII@2004-01-02 | RCII | -0.106% | -43.8% | 2517 |
| DPS@2008-05-07 | KDP | -0.100% | -41.4% | 2517 |
| AIMT@2015-08-06 |  | -0.098% | -40.4% | 945 |
| CWEI@2004-01-02 |  | -0.095% | -39.2% | 1340 |
| X@2004-01-02 | X | -0.095% | -39.0% | 2517 |
| ONNN@2004-01-02 | ON | -0.093% | -38.4% | 2517 |
| SNHY@2004-01-02 | HLIO | -0.093% | -38.2% | 2517 |
| KSU@2004-01-02 |  | -0.092% | -38.0% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00633 | 171.6% | -1.0856% | -44.8% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00483 | 108.0% | -0.5213% | -21.5% |  |
| 2020-03-19 | FLR@2004-01-02 | FLR | -0.00539 | 76.2% | -0.4105% | -16.9% |  |
| 2021-04-29 | AAVL@2014-07-31 | ADVM | -0.00648 | -62.3% | 0.4036% | 16.7% |  |
| 2021-06-02 | PETS@2004-01-23 | PETS | -0.00652 | 58.4% | -0.3807% | -15.7% |  |
| 2015-12-10 | BLT@2004-01-02 | BLT | -0.00441 | 84.2% | -0.3716% | -15.3% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | -0.00444 | 83.0% | -0.3679% | -15.2% |  |
| 2018-12-03 | TSRO@2012-06-28 | TSRO | -0.00593 | 58.5% | -0.3468% | -14.3% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | -0.00330 | 103.9% | -0.3429% | -14.2% |  |
| 2020-12-10 | SGMO@2004-01-02 | SGMO | -0.00639 | 53.0% | -0.3383% | -14.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.13

- Top 1% of name-days: -1608% of the gross P&L (27% of the absolute contributions); top 10 names: -386%.
- Returns clipped at ±30%: gross Sharpe 0.23 (return a year 0.39% against 0.23%).
- Against the market: long side -0.07% a year (Sharpe -0.09), short side 0.30% (Sharpe 0.16; positive = its names lagged the market); long share -30%. Raw: long 7.79%, short -7.57%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -115% | -0.26% | -0.21 | 0.33 |
| mid | 181% | 0.41% | 0.32 | 0.32 |
| high | 34% | 0.08% | 0.07 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVGO@2009-08-06 | AVGO | -0.146% | -64.3% | 2517 |
| CCS@2014-06-18 | CCS | -0.126% | -55.2% | 796 |
| RCII@2004-01-02 | RCII | -0.119% | -52.4% | 2517 |
| DPS@2008-05-07 | KDP | -0.103% | -45.3% | 2517 |
| AIMT@2015-08-06 |  | -0.101% | -44.4% | 945 |
| SNHY@2004-01-02 | HLIO | -0.097% | -42.7% | 2517 |
| CWEI@2004-01-02 |  | -0.095% | -41.9% | 1340 |
| DBD@2004-01-02 | DBD | 0.092% | 40.3% | 1932 |
| KSU@2004-01-02 |  | -0.092% | -40.3% | 2517 |
| X@2004-01-02 | X | -0.090% | -39.7% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00638 | 171.6% | -1.0951% | -48.2% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | -0.00636 | 103.9% | -0.6602% | -29.1% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00486 | 108.0% | -0.5248% | -23.1% |  |
| 2020-03-19 | FLR@2004-01-02 | FLR | -0.00547 | 76.2% | -0.4165% | -18.3% |  |
| 2021-04-29 | AAVL@2014-07-31 | ADVM | -0.00651 | -62.3% | 0.4053% | 17.8% |  |
| 2021-06-02 | PETS@2004-01-23 | PETS | -0.00658 | 58.4% | -0.3844% | -16.9% |  |
| 2015-12-10 | BLT@2004-01-02 | BLT | -0.00440 | 84.2% | -0.3704% | -16.3% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | -0.00441 | 83.0% | -0.3658% | -16.1% |  |
| 2018-12-03 | TSRO@2012-06-28 | TSRO | -0.00587 | 58.5% | -0.3433% | -15.1% |  |
| 2020-12-10 | SGMO@2004-01-02 | SGMO | -0.00638 | 53.0% | -0.3383% | -14.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.10 | -0.05 | -0.09 |

## Trials

Trials in this window, every evaluation counted: **63,100**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
