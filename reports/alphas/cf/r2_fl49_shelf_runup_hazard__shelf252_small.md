# r2_fl49_shelf_runup_hazard__shelf252_small

FL49 shelf filer: -1 for a firm with a non-automatic shelf (S-3, F-3, known by 15:30) known in the last 252 sessions, whether or not it has sold from it since; others 0, sessions with none NaN; the less liquid half only (63-session dollar-volume rank through t-1; others neutral).

Family FL, catalogue idea FL49; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.70** |
| Sharpe, gross, unsmoothed | 0.68 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.74 / 0.72 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 1.00 / 0.96 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 92% / 35% / 25% |
| rank IC (1 session ahead), mean | -0.0105 |
| IC information ratio, annualised | -1.81 |
| IC t-stat (Newey-West, 10 lags) | -2.93 |
| years with positive IC | 0% |
| share of names scored exactly 0 (sparse above 50%) | 97% |
| event IC (scored names only), mean / t-stat | 0.0035 / 0.36 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.03 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.69 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.55 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.55 |
| Sharpe, net, traded one session later | 0.60 |
| Sharpe, net of the cost model ($100M) | 0.04 |
| annual return, net of 5 bps | 3.09% |
| daily turnover | 4.2% |
| cost-model cost a year | 3.38% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.55% / 4.44% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.70 | 0.83 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.68 | 0.81 |
| residual Sharpe after momentum and reversal | 0.74 | 0.88 |
| Sharpe, gross, returns clipped at ±30% | 1.00 | 1.11 |
| rank IC x 100 | -1.05 | -0.80 |
| IC t-stat | -2.93 | -2.44 |
| P&L t-stat, gross, unsmoothed | 1.03 | 1.18 |
| Sharpe, gross, best-net half-life | 0.69 | 0.83 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.55 | 0.73 |
| best-net half-life | 10 | 10 |
| style R² | 0.16 | 0.34 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.70 | **0.74** | -0.20 | 0.03 | 0.03 |
| unsmoothed (h0) | 0.68 | 0.72 | -0.19 | 0.04 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.07 | -0.03 | -0.17 | -0.01 | -0.00 | -0.08 | -0.20 | -0.12 | 0.02 | 0.11 | 0.08 | 0.09 | 0.27 | 0.14 | -0.12 | 0.16 | 0.17 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.50 | 0.68 | 2.89% | 0.77% | 6.1% |
| 2 | 0.55 | 0.70 | 3.13% | 0.61% | 4.9% |
| 5 | 0.54 | 0.68 | 3.08% | 0.56% | 4.5% |
| 10 | 0.55 | 0.69 | 3.09% | 0.53% | 4.2% |
| 20 | 0.52 | 0.65 | 2.88% | 0.50% | 4.0% |
| 40 | 0.40 | 0.53 | 2.13% | 0.48% | 3.8% |
| 60 | 0.41 | 0.55 | 2.11% | 0.47% | 3.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -1.05 | -1.08 | -1.00 | -0.99 | -0.99 | -1.01 | -1.00 | -0.92 | -0.98 | -1.01 | -0.95 | -0.93 | -0.91 | -0.88 | -0.89 | -0.91 | -0.87 | -0.81 | -0.83 | -0.84 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -1.15 | 1.29 | 1.12 | 1.26 | 1.05 | 1.13 | 0.98 |
| 2023 | -0.96 | 0.18 | 0.05 | 0.18 | 0.03 | 0.29 | 0.16 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.70

- Top 1% of name-days: 92% of the gross P&L (35% of the absolute contributions); top 10 names: 25%.
- Returns clipped at ±30%: gross Sharpe 1.00 (return a year 4.97% against 4.00%).
- Against the market: long side -0.87% a year (Sharpe -0.20), short side 4.85% (Sharpe 0.69; positive = its names lagged the market); long share -22%. Raw: long 0.04%, short 3.96%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 103% | 4.11% | 0.77 | 0.73 |
| mid | -3% | -0.10% | -0.04 | 0.26 |
| high | -0% | -0.01% | -0.50 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PRVB@2018-07-24 |  | -1.437% | -36.0% | 80 |
| EGHT@2004-01-02 | EGHT | 1.079% | 27.0% | 145 |
| BTAI@2018-03-08 | BTAI | -1.005% | -25.2% | 419 |
| CLII@2020-11-20 | EVGO | 0.963% | 24.1% | 258 |
| AAOI@2013-09-26 | AAOI | -0.804% | -20.1% | 81 |
| RYTM@2017-10-05 | RYTM | 0.769% | 19.3% | 436 |
| VERI@2017-05-12 | VERI | 0.738% | 18.5% | 210 |
| OSUR@2004-01-02 | OSUR | 0.722% | 18.1% | 104 |
| ARCT@2017-11-16 | ARCT | -0.663% | -16.6% | 501 |
| AMTX@2014-06-06 | AMTX | 0.637% | 15.9% | 125 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-13 | PRVB@2018-07-24 | PRVB | -0.01230 | 259.7% | -3.1950% | -40.2% |  |
| 2022-11-10 | TBRG@2018-07-17 | RPAY | -0.01660 | 50.7% | -0.8414% | -10.6% |  |
| 2023-11-02 | LMND@2020-07-02 | LMND | -0.01740 | 47.0% | -0.8177% | -10.3% |  |
| 2023-10-11 | SILK@2019-04-04 | SILK | -0.01595 | -49.0% | 0.7820% | 9.8% |  |
| 2023-11-21 | SVFC@2021-03-09 | SYM | -0.01823 | 40.2% | -0.7320% | -9.2% |  |
| 2023-03-07 | PTGX@2016-08-11 | PTGX | -0.01249 | 51.9% | -0.6485% | -8.2% |  |
| 2022-05-10 | DFBH@2018-05-24 | AHCO | -0.02141 | 30.0% | -0.6425% | -8.1% |  |
| 2023-05-04 | FARO@2004-01-02 | FARO | -0.01422 | -43.5% | 0.6187% | 7.8% |  |
| 2023-10-10 | ETNB@2019-11-11 | ETNB | -0.01643 | -37.1% | 0.6088% | 7.7% |  |
| 2022-10-17 | JWS@2020-07-06 | CANO | -0.01374 | -42.5% | 0.5844% | 7.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.68

- Top 1% of name-days: 18% of the gross P&L (32% of the absolute contributions); top 10 names: -5%.
- Returns clipped at ±30%: gross Sharpe 0.96 (return a year 4.80% against 3.91%).
- Against the market: long side -0.83% a year (Sharpe -0.18), short side 4.71% (Sharpe 0.66; positive = its names lagged the market); long share -21%. Raw: long 0.08%, short 3.83%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 107% | 4.17% | 0.78 | 0.74 |
| mid | -7% | -0.26% | -0.10 | 0.26 |
| high | 0% | 0.00% | n/a | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PRVB@2018-07-24 | PRVB | -1.425% | -36.4% | 65 |
| EGHT@2004-01-02 | EGHT | 1.083% | 27.7% | 145 |
| CLII@2020-11-20 | EVGO | 0.923% | 23.6% | 258 |
| BTAI@2018-03-08 | BTAI | -0.899% | -23.0% | 419 |
| RYTM@2017-10-05 | RYTM | 0.788% | 20.1% | 426 |
| AAOI@2013-09-26 | AAOI | -0.787% | -20.1% | 55 |
| OSUR@2004-01-02 | OSUR | 0.764% | 19.5% | 104 |
| ARCT@2017-11-16 | ARCT | -0.715% | -18.3% | 501 |
| VERI@2017-05-12 | VERI | 0.714% | 18.3% | 210 |
| TPIC@2016-07-22 | TPIC | -0.661% | -16.9% | 439 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-13 | PRVB@2018-07-24 | PRVB | -0.01232 | 259.7% | -3.1986% | -41.1% |  |
| 2022-11-10 | TBRG@2018-07-17 | RPAY | -0.01624 | 50.7% | -0.8230% | -10.6% |  |
| 2023-11-02 | LMND@2020-07-02 | LMND | -0.01677 | 47.0% | -0.7883% | -10.1% |  |
| 2023-10-11 | SILK@2019-04-04 | SILK | -0.01591 | -49.0% | 0.7803% | 10.0% |  |
| 2023-11-21 | SVFC@2021-03-09 | SYM | -0.01839 | 40.2% | -0.7383% | -9.5% |  |
| 2022-05-10 | DFBH@2018-05-24 | AHCO | -0.02115 | 30.0% | -0.6346% | -8.2% |  |
| 2023-05-04 | FARO@2004-01-02 | FARO | -0.01436 | -43.5% | 0.6246% | 8.0% |  |
| 2023-03-07 | PTGX@2016-08-11 | PTGX | -0.01188 | 51.9% | -0.6168% | -7.9% |  |
| 2023-10-10 | ETNB@2019-11-11 | ETNB | -0.01642 | -37.1% | 0.6085% | 7.8% |  |
| 2022-04-08 | ZNTL@2020-04-03 | ZNTL | -0.01977 | -30.0% | 0.5933% | 7.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -1.40 | -1.23 | nan |

## Trials

Trials in this window, every evaluation counted: **3,830**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
