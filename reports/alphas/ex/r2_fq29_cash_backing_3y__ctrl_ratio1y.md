# r2_fq29_cash_backing_3y__ctrl_ratio1y

Control: __ratio over the last 4 quarters only (one-year FCF / net income, positive net income).

Family FU-Q, catalogue idea FQ29; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.77** |
| Sharpe, gross, unsmoothed | 0.77 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.78 / 0.78 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.78 / 0.78 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -8% / 12% / -18% |
| rank IC (1 session ahead), mean | 0.0027 |
| IC information ratio, annualised | 1.12 |
| IC t-stat (Newey-West, 10 lags) | 3.54 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0027 / 3.53 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.42 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.77 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.31 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.31 |
| Sharpe, net, traded one session later | 0.18 |
| Sharpe, net of the cost model ($100M) | -0.19 |
| annual return, net of 5 bps | 0.42% |
| daily turnover | 3.1% |
| cost-model cost a year | 1.06% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.07% / 0.99% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 59% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.77 | 0.87 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.77 | 0.87 |
| residual Sharpe after momentum and reversal | 0.78 | 0.90 |
| Sharpe, gross, returns clipped at ±30% | 0.78 | 0.88 |
| rank IC x 100 | 0.27 | 0.28 |
| IC t-stat | 3.54 | 3.19 |
| P&L t-stat, gross, unsmoothed | 2.42 | 2.79 |
| Sharpe, gross, best-net half-life | 0.77 | 0.87 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.31 | 0.50 |
| best-net half-life | 0 | 0 |
| style R² | 0.07 | 0.13 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.77 | **0.78** | 0.01 | -0.01 | 0.00 |
| unsmoothed (h0) | 0.77 | 0.78 | 0.01 | -0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.00 | -0.00 | -0.07 | -0.04 | 0.04 | -0.09 | -0.02 | -0.02 | -0.19 | 0.06 | 0.00 | -0.02 | 0.03 | 0.03 | -0.13 | 0.07 | 0.41 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.31 | 0.77 | 0.42% | 0.39% | 3.1% |
| 2 | 0.17 | 0.60 | 0.23% | 0.34% | 2.7% |
| 5 | 0.12 | 0.53 | 0.16% | 0.32% | 2.5% |
| 10 | 0.06 | 0.47 | 0.08% | 0.31% | 2.4% |
| 20 | 0.05 | 0.44 | 0.06% | 0.30% | 2.4% |
| 40 | 0.07 | 0.46 | 0.09% | 0.28% | 2.2% |
| 60 | 0.03 | 0.42 | 0.05% | 0.28% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.27 | 0.23 | 0.20 | 0.19 | 0.18 | 0.17 | 0.16 | 0.16 | 0.15 | 0.15 | 0.15 | 0.14 | 0.15 | 0.14 | 0.15 | 0.14 | 0.14 | 0.13 | 0.12 | 0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.35 | 1.08 | 0.62 | 1.08 | 0.62 | 1.08 | 0.62 |
| 2013 | 0.39 | 2.14 | 1.50 | 2.14 | 1.50 | 2.14 | 1.50 |
| 2014 | 0.63 | 1.18 | 0.65 | 1.18 | 0.65 | 1.18 | 0.65 |
| 2015 | 0.31 | 1.36 | 0.81 | 1.36 | 0.81 | 1.36 | 0.81 |
| 2016 | 0.29 | 1.24 | 0.71 | 1.24 | 0.71 | 1.24 | 0.71 |
| 2017 | 0.12 | 0.47 | -0.03 | 0.47 | -0.03 | 0.47 | -0.03 |
| 2018 | 0.73 | 2.18 | 1.75 | 2.18 | 1.75 | 2.18 | 1.75 |
| 2019 | 0.05 | -0.29 | -0.76 | -0.29 | -0.76 | -0.29 | -0.76 |
| 2020 | -0.55 | -2.26 | -2.69 | -2.26 | -2.69 | -2.26 | -2.69 |
| 2021 | 0.38 | 1.85 | 1.48 | 1.85 | 1.48 | 1.85 | 1.48 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.77

- Top 1% of name-days: -8% of the gross P&L (12% of the absolute contributions); top 10 names: -18%.
- Returns clipped at ±30%: gross Sharpe 0.78 (return a year 1.06% against 1.05%).
- Against the market: long side 0.07% a year (Sharpe 0.06), short side 0.99% (Sharpe 0.70; positive = its names lagged the market); long share 7%. Raw: long 7.94%, short -6.89%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 45% | 0.47% | 0.60 | 0.32 |
| mid | 25% | 0.26% | 0.31 | 0.33 |
| high | 30% | 0.32% | 0.43 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RUN@2015-08-05 | RUN | -0.059% | -5.6% | 893 |
| CDIS@2004-01-02 | HLX | 0.053% | 5.0% | 1281 |
| ADPT@2014-06-25 | ADPT | 0.050% | 4.8% | 420 |
| EBIX@2004-01-02 | EBIX | -0.050% | -4.7% | 2426 |
| FTAI@2015-05-15 | FTAI | -0.047% | -4.5% | 229 |
| SCST@2004-01-02 | SAIA | -0.047% | -4.4% | 2431 |
| FLGT@2016-09-29 | FLGT | -0.046% | -4.4% | 354 |
| NFLX@2004-01-02 | NFLX | -0.046% | -4.3% | 2517 |
| BOOT@2014-10-30 | BOOT | -0.045% | -4.3% | 1471 |
| FPL@2004-01-02 | NEE | 0.045% | 4.3% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00178 | 146.0% | -0.2601% | -2.5% |  |
| 2012-06-22 | HNR@2004-01-02 | HNR | -0.00193 | 86.9% | -0.1674% | -1.6% |  |
| 2020-03-09 | MTDR@2012-02-02 | MTDR | -0.00224 | -64.1% | 0.1438% | 1.4% |  |
| 2019-06-17 | BID@2004-01-02 | BID | -0.00237 | 58.6% | -0.1391% | -1.3% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | 0.00195 | 68.6% | 0.1338% | 1.3% |  |
| 2020-03-16 | GCA@2005-09-23 | EVRI | -0.00221 | -60.5% | 0.1335% | 1.3% |  |
| 2020-12-09 | MTSC@2004-01-02 | MTSC | -0.00243 | 51.8% | -0.1261% | -1.2% |  |
| 2021-11-02 | CD@2004-01-02 | CAR | 0.00116 | 108.3% | 0.1260% | 1.2% |  |
| 2021-08-09 | LCA@2019-06-06 | GNOG | -0.00237 | 50.8% | -0.1203% | -1.1% |  |
| 2021-04-13 | NVCR@2015-10-02 | NVCR | 0.00227 | 49.6% | 0.1129% | 1.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.38 | 0.22 | 0.21 |

## Trials

Trials in this window, every evaluation counted: **38,026**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
