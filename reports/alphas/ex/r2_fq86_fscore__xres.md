# r2_fq86_fscore__xres

The F-score without pre-revenue research firms (TTM revenue under twice R&D, FQC16): they fail the profit, cash and issuance checks by design.

Family FU-Q, catalogue idea FQ86; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.12** |
| Sharpe, gross, unsmoothed | 0.12 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.09 / -0.09 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.22 / 0.22 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -828% / 12% / -66% |
| rank IC (1 session ahead), mean | 0.0049 |
| IC information ratio, annualised | 1.97 |
| IC t-stat (Newey-West, 10 lags) | 5.82 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0049 / 5.81 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.38 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.09 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.26 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.31 |
| Sharpe, net, traded one session later | -0.28 |
| Sharpe, net of the cost model ($100M) | -0.56 |
| annual return, net of 5 bps | -0.40% |
| daily turnover | 2.3% |
| cost-model cost a year | 0.75% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.22% / -0.11% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 72% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.70.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.12 | -0.05 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.12 | -0.05 |
| residual Sharpe after momentum and reversal | -0.09 | 0.06 |
| Sharpe, gross, returns clipped at ±30% | 0.22 | 0.04 |
| rank IC x 100 | 0.49 | 0.61 |
| IC t-stat | 5.82 | 5.31 |
| P&L t-stat, gross, unsmoothed | 0.38 | -0.13 |
| Sharpe, gross, best-net half-life | 0.09 | -0.05 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.26 | -0.33 |
| best-net half-life | 60 | 0 |
| style R² | 0.32 | 0.63 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.12 | **-0.09** | 0.17 | 0.01 | 0.23 |
| unsmoothed (h0) | 0.12 | -0.09 | 0.17 | 0.01 | 0.23 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.09 | -0.17 | -0.21 | 0.02 | 0.04 | -0.22 | 0.26 | 0.03 | 0.19 | 0.16 | -0.05 | -0.11 | 0.27 | -0.13 | 0.09 | 0.32 | -0.64 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.31 | 0.12 | -0.51% | 0.46% | 3.6% |
| 2 | -0.34 | 0.05 | -0.55% | 0.38% | 3.0% |
| 5 | -0.36 | 0.02 | -0.58% | 0.36% | 2.8% |
| 10 | -0.38 | -0.01 | -0.60% | 0.34% | 2.7% |
| 20 | -0.38 | -0.01 | -0.58% | 0.32% | 2.5% |
| 40 | -0.29 | 0.06 | -0.45% | 0.29% | 2.3% |
| 60 | -0.26 | 0.09 | -0.40% | 0.29% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.49 | 0.46 | 0.43 | 0.43 | 0.43 | 0.42 | 0.41 | 0.42 | 0.40 | 0.38 | 0.38 | 0.37 | 0.36 | 0.36 | 0.36 | 0.35 | 0.35 | 0.35 | 0.35 | 0.35 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.48 | -0.28 | -0.93 | -0.28 | -0.93 | -0.24 | -0.72 |
| 2013 | 0.25 | -1.01 | -1.65 | -1.01 | -1.65 | -0.42 | -0.87 |
| 2014 | 0.78 | 1.48 | 0.85 | 1.48 | 0.85 | 1.67 | 1.23 |
| 2015 | 0.90 | 1.42 | 1.00 | 1.42 | 1.00 | 1.17 | 0.84 |
| 2016 | 0.44 | -0.63 | -1.07 | -0.63 | -1.07 | -1.15 | -1.49 |
| 2017 | 0.75 | 0.76 | 0.24 | 0.76 | 0.24 | -0.21 | -0.62 |
| 2018 | 0.30 | -0.29 | -0.84 | -0.29 | -0.84 | -0.49 | -0.90 |
| 2019 | -0.12 | -1.23 | -1.77 | -1.23 | -1.77 | -1.09 | -1.49 |
| 2020 | -0.05 | -1.23 | -1.54 | -1.23 | -1.54 | -1.07 | -1.38 |
| 2021 | 1.13 | 2.15 | 1.83 | 2.15 | 1.83 | 2.05 | 1.81 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.12

- Top 1% of name-days: -828% of the gross P&L (12% of the absolute contributions); top 10 names: -66%.
- Returns clipped at ±30%: gross Sharpe 0.22 (return a year 0.35% against 0.20%).
- Against the market: long side 0.30% a year (Sharpe 0.23), short side -0.12% (Sharpe -0.11; positive = its names lagged the market); long share 167%. Raw: long 8.18%, short -7.98%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 90% | 0.18% | 0.22 | 0.31 |
| mid | 145% | 0.29% | 0.33 | 0.33 |
| high | -134% | -0.27% | -0.32 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| LE@2014-04-07 | LE | 0.045% | 22.4% | 1689 |
| NFLX@2004-01-02 | NFLX | -0.042% | -20.9% | 2517 |
| RUN@2015-08-05 | RUN | -0.039% | -19.1% | 1300 |
| PI@2016-07-21 | PI | -0.036% | -17.7% | 1103 |
| TROX@2012-06-18 | TROX | 0.035% | 17.4% | 1491 |
| W@2014-10-02 | W | -0.034% | -17.0% | 1543 |
| CONN@2004-01-02 | CONN | -0.032% | -15.7% | 1905 |
| AMC@2013-12-18 | AMC | -0.031% | -15.5% | 1491 |
| FLGT@2016-09-29 | FLGT | 0.031% | 15.5% | 442 |
| X@2004-01-02 | X | -0.031% | -15.3% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00125 | 120.1% | -0.1503% | -7.4% |  |
| 2012-06-18 | BODY@2010-10-15 | BODY | 0.00276 | -48.6% | -0.1341% | -6.6% |  |
| 2020-03-19 | UCO@2004-01-02 | AROC | 0.00197 | 66.2% | 0.1303% | 6.5% |  |
| 2016-12-20 | FRED@2004-01-02 | FRED | -0.00159 | 81.1% | -0.1290% | -6.4% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | 0.00136 | 91.1% | 0.1243% | 6.2% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00125 | 95.2% | -0.1191% | -5.9% |  |
| 2016-06-27 | HTWR@2009-02-25 | HTWR | -0.00116 | 92.8% | -0.1075% | -5.3% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00093 | 114.4% | -0.1064% | -5.3% |  |
| 2020-03-24 | CHEF@2011-07-28 | CHEF | 0.00187 | 55.2% | 0.1031% | 5.1% |  |
| 2019-11-01 | CRC@2014-12-01 | CRC | 0.00201 | 50.1% | 0.1006% | 5.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.46 | 0.58 | 0.43 |

## Trials

Trials in this window, every evaluation counted: **83,687**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
