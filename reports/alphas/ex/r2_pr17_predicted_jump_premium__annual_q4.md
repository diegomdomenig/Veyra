# r2_pr17_predicted_jump_premium__annual_q4

Any event 364 days back only (window -9..+3).

Family PX-R, catalogue idea PR17; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.64** |
| Sharpe, gross, unsmoothed | 0.64 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.55 / 0.55 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.57 / 0.57 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 210% / 24% / 22% |
| rank IC (1 session ahead), mean | -0.0007 |
| IC information ratio, annualised | -0.16 |
| IC t-stat (Newey-West, 10 lags) | -0.51 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0007 / -0.51 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.97 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.01 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.68 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.02 |
| Sharpe, net, traded one session later | -0.71 |
| Sharpe, net of the cost model ($100M) | -1.42 |
| annual return, net of 5 bps | -0.91% |
| daily turnover | 5.1% |
| cost-model cost a year | 1.65% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.40% / -0.41% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 87% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.64 | 0.64 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.64 | 0.64 |
| residual Sharpe after momentum and reversal | 0.55 | 0.57 |
| Sharpe, gross, returns clipped at ±30% | 0.57 | 0.57 |
| rank IC x 100 | -0.07 | -0.05 |
| IC t-stat | -0.51 | -0.41 |
| P&L t-stat, gross, unsmoothed | 1.97 | 1.83 |
| Sharpe, gross, best-net half-life | -0.01 | 0.06 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.68 | -0.53 |
| best-net half-life | 60 | 60 |
| style R² | 0.07 | 0.09 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.64 | **0.55** | 0.03 | 0.05 | 0.01 |
| unsmoothed (h0) | 0.64 | 0.55 | 0.03 | 0.05 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.11 | -0.11 | 0.00 | -0.01 | -0.04 | 0.14 | -0.05 | -0.03 | -0.12 | 0.05 | -0.03 | 0.01 | 0.08 | 0.04 | -0.01 | 0.07 | -0.77 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.02 | 0.64 | -2.09% | 3.15% | 25.0% |
| 2 | -0.73 | 0.50 | -1.44% | 2.17% | 17.2% |
| 5 | -0.85 | 0.26 | -1.44% | 1.64% | 13.0% |
| 10 | -0.97 | 0.06 | -1.40% | 1.24% | 9.8% |
| 20 | -0.99 | -0.08 | -1.29% | 0.94% | 7.4% |
| 40 | -0.82 | -0.06 | -1.06% | 0.73% | 5.8% |
| 60 | -0.68 | -0.01 | -0.91% | 0.64% | 5.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.07 | -0.04 | -0.06 | -0.06 | -0.09 | -0.13 | -0.22 | -0.26 | -0.32 | -0.21 | -0.13 | -0.17 | -0.01 | -0.04 | -0.02 | 0.01 | -0.05 | 0.01 | -0.06 | -0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.19 | 1.69 | -0.24 | 1.69 | -0.24 | -0.26 | -1.03 |
| 2013 | 0.10 | -0.73 | -3.27 | -0.73 | -3.27 | 1.01 | 0.21 |
| 2014 | 0.34 | 1.87 | -0.45 | 1.87 | -0.45 | -0.51 | -1.31 |
| 2015 | 0.51 | 0.69 | -1.09 | 0.69 | -1.09 | 0.30 | -0.34 |
| 2016 | -0.30 | 1.97 | 0.07 | 1.97 | 0.07 | 0.56 | -0.16 |
| 2017 | -0.11 | -0.18 | -2.04 | -0.18 | -2.04 | -0.77 | -1.58 |
| 2018 | -0.50 | 0.10 | -1.82 | 0.10 | -1.82 | -1.15 | -1.92 |
| 2019 | -0.33 | 0.30 | -1.57 | 0.30 | -1.57 | -0.36 | -1.11 |
| 2020 | -0.10 | 1.98 | 0.88 | 1.98 | 0.88 | -0.40 | -0.87 |
| 2021 | -0.54 | -1.16 | -2.41 | -1.16 | -2.41 | 1.18 | 0.66 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.64

- Top 1% of name-days: 210% of the gross P&L (24% of the absolute contributions); top 10 names: 22%.
- Returns clipped at ±30%: gross Sharpe 0.57 (return a year 1.08% against 1.31%).
- Against the market: long side 1.61% a year (Sharpe 0.72), short side -0.29% (Sharpe -0.27; positive = its names lagged the market); long share 122%. Raw: long 9.47%, short -8.15%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 27% | 0.36% | 0.25 | 0.32 |
| mid | 54% | 0.72% | 0.56 | 0.33 |
| high | 18% | 0.24% | 0.22 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RUBI@2014-04-02 | MGNI | 0.090% | 6.8% | 761 |
| WKHS@2016-01-07 | WKHS | 0.079% | 6.0% | 357 |
| CREE@2004-01-02 | WOLF | -0.070% | -5.3% | 2517 |
| AIMT@2015-08-06 |  | 0.067% | 5.1% | 762 |
| BBBY@2004-01-02 | BBBY | -0.065% | -4.9% | 2496 |
| SIG@2004-11-16 | SIG | 0.064% | 4.9% | 2517 |
| MOV@2004-01-02 | MOV | 0.063% | 4.8% | 2517 |
| DRI@2004-01-02 | DRI | -0.062% | -4.7% | 2517 |
| FATE@2013-10-01 | FATE | 0.062% | 4.7% | 592 |
| GIII@2004-01-02 | GIII | 0.060% | 4.6% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00588 | 146.0% | 0.8586% | 6.5% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00369 | 171.6% | 0.6324% | 4.8% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00414 | 121.7% | 0.5035% | 3.8% |  |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | 0.00526 | 92.4% | 0.4860% | 3.7% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00198 | 230.9% | 0.4576% | 3.5% |  |
| 2015-11-16 | CLVS@2011-11-16 | CLVS | 0.00505 | -69.6% | -0.3511% | -2.7% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00275 | 124.5% | 0.3420% | 2.6% |  |
| 2020-03-19 | NUS@2004-01-02 | NUS | 0.00586 | 57.4% | 0.3365% | 2.6% |  |
| 2018-12-27 | WATT@2014-03-28 | WATT | 0.00617 | 53.7% | 0.3314% | 2.5% |  |
| 2017-08-30 | OTIC@2014-08-13 | OTIC | 0.00386 | -82.8% | -0.3198% | -2.4% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.06 | -0.12 | -0.18 |

## Trials

Trials in this window, every evaluation counted: **6,890**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
