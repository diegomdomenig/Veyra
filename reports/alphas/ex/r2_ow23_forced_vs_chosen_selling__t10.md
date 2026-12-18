# r2_ow23_forced_vs_chosen_selling__t10

13F implied flows of active filers (10-500 positions): forced sellers (outflow <= -15%, cut >= 60% of positions) vs chosen sales (flow >= -5%, cut <= 40%); forced threshold -10% (variant d).

Family OW, catalogue idea OW23; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.11** |
| Sharpe, gross, unsmoothed | -0.11 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.17 / -0.17 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.14 / -0.14 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -179% / 17% / -66% |
| rank IC (1 session ahead), mean | 0.0003 |
| IC information ratio, annualised | 0.17 |
| IC t-stat (Newey-West, 10 lags) | 0.57 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0003 / 0.57 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.36 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | -0.12 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.58 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.81 |
| Sharpe, net, traded one session later | -0.60 |
| Sharpe, net of the cost model ($100M) | -1.11 |
| annual return, net of 5 bps | -0.91% |
| daily turnover | 3.8% |
| cost-model cost a year | 1.30% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.11% / -0.08% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.64.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.11 | 0.03 |
| best-gross half-life | 0 | 10 |
| Sharpe, gross, unsmoothed | -0.11 | 0.01 |
| residual Sharpe after momentum and reversal | -0.17 | -0.12 |
| Sharpe, gross, returns clipped at ±30% | -0.14 | -0.00 |
| rank IC x 100 | 0.03 | -0.14 |
| IC t-stat | 0.57 | -1.91 |
| P&L t-stat, gross, unsmoothed | -0.36 | 0.04 |
| Sharpe, gross, best-net half-life | -0.12 | -0.03 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.58 | -0.31 |
| best-net half-life | 10 | 40 |
| style R² | 0.12 | 0.49 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.11 | **-0.17** | 0.07 | -0.01 | 0.04 |
| unsmoothed (h0) | -0.11 | -0.17 | 0.07 | -0.01 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.06 | 0.04 | -0.01 | 0.06 | -0.07 | 0.16 | 0.20 | -0.01 | 0.04 | 0.08 | -0.09 | 0.02 | -0.03 | 0.12 | 0.03 | 0.12 | -0.92 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.81 | -0.11 | -1.29% | 0.86% | 6.8% |
| 2 | -0.69 | -0.14 | -1.08% | 0.62% | 4.9% |
| 5 | -0.62 | -0.12 | -0.97% | 0.54% | 4.2% |
| 10 | -0.58 | -0.12 | -0.91% | 0.48% | 3.8% |
| 20 | -0.59 | -0.16 | -0.92% | 0.42% | 3.3% |
| 40 | -0.60 | -0.21 | -0.95% | 0.37% | 2.9% |
| 60 | -0.63 | -0.26 | -1.00% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.03 | 0.03 | 0.03 | 0.03 | 0.05 | 0.06 | 0.06 | 0.07 | 0.10 | 0.10 | 0.12 | 0.11 | 0.12 | 0.12 | 0.11 | 0.11 | 0.09 | 0.08 | 0.09 | 0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.01 | -0.30 | -1.20 | -0.30 | -1.20 | -0.57 | -1.15 |
| 2013 | -0.01 | 0.30 | -0.77 | 0.30 | -0.77 | -0.21 | -0.86 |
| 2014 | 0.05 | -0.66 | -1.51 | -0.66 | -1.51 | -0.36 | -0.92 |
| 2015 | 0.16 | 0.23 | -0.54 | 0.23 | -0.54 | 0.29 | -0.23 |
| 2016 | -0.24 | -0.94 | -1.66 | -0.94 | -1.66 | -1.04 | -1.49 |
| 2017 | 0.36 | -0.03 | -0.77 | -0.03 | -0.77 | -0.17 | -0.65 |
| 2018 | -0.23 | 0.89 | 0.09 | 0.89 | 0.09 | 0.13 | -0.42 |
| 2019 | 0.07 | -0.16 | -0.87 | -0.16 | -0.87 | -0.21 | -0.70 |
| 2020 | 0.20 | -0.10 | -0.56 | -0.10 | -0.56 | 0.56 | 0.24 |
| 2021 | -0.07 | -0.25 | -0.88 | -0.25 | -0.88 | -0.17 | -0.59 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.11

- Top 1% of name-days: -179% of the gross P&L (17% of the absolute contributions); top 10 names: -66%.
- Returns clipped at ±30%: gross Sharpe -0.14 (return a year -0.22% against -0.18%).
- Against the market: long side -0.20% a year (Sharpe -0.15), short side 0.02% (Sharpe 0.02; positive = its names lagged the market); long share 111%. Raw: long 7.65%, short -7.83%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 202% | -0.36% | -0.32 | 0.33 |
| mid | -173% | 0.31% | 0.26 | 0.36 |
| high | 72% | -0.13% | -0.15 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| OSTK@2004-01-02 | OSTK | 0.067% | -37.5% | 2181 |
| MGNX@2013-10-10 | MGNX | 0.048% | -27.0% | 1742 |
| CCXI@2012-02-08 | CCXI | -0.043% | 24.1% | 483 |
| STMP@2004-01-02 |  | 0.042% | -23.8% | 2475 |
| NNBR@2004-02-06 | NNBR | 0.042% | -23.8% | 1153 |
| X@2004-01-02 | X | 0.042% | -23.7% | 2517 |
| ATI@2004-01-02 | ATI | -0.042% | 23.6% | 2517 |
| WVE@2015-11-11 | WVE | -0.040% | 22.5% | 632 |
| ZGNX@2010-11-23 | ZGNX | 0.039% | -21.7% | 1574 |
| ENDP@2004-01-02 | ENDP | -0.038% | 21.6% | 1948 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00219 | 230.9% | 0.5068% | -28.5% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00104 | 281.1% | -0.2936% | 16.5% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00254 | 99.8% | 0.2538% | -14.3% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | 0.00202 | 106.0% | 0.2139% | -12.0% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | -0.00237 | -89.9% | 0.2132% | -12.0% | yes |
| 2019-01-24 | PCG@2004-01-02 | PCG | -0.00269 | 74.6% | -0.2008% | 11.3% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | 0.00215 | 92.5% | 0.1987% | -11.2% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00116 | 171.6% | -0.1985% | 11.2% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | -0.00223 | 87.3% | -0.1948% | 10.9% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00203 | 96.0% | -0.1946% | 10.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.01 | 0.02 | -0.02 |

## Trials

Trials in this window, every evaluation counted: **23,606**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
