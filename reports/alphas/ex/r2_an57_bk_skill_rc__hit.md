# r2_an57_bk_skill_rc__hit

As main with the skill as the hit rate: the mean of sign(a * CAR(k'+1, k'+21)).

Family AN, catalogue idea AN57; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.49** |
| Sharpe, gross, unsmoothed | 0.49 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.47 / 0.47 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.54 / 0.54 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -0% / 14% / 38% |
| rank IC (1 session ahead), mean | 0.0009 |
| IC information ratio, annualised | 0.62 |
| IC t-stat (Newey-West, 10 lags) | 1.96 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0030 / 3.02 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.59 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.25 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.14 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.29 |
| Sharpe, net, traded one session later | -0.18 |
| Sharpe, net of the cost model ($100M) | -0.45 |
| annual return, net of 5 bps | -0.24% |
| daily turnover | 3.3% |
| cost-model cost a year | 0.94% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.40% / -0.01% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.49 | 0.38 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.49 | 0.38 |
| residual Sharpe after momentum and reversal | 0.47 | 0.47 |
| Sharpe, gross, returns clipped at ±30% | 0.54 | 0.47 |
| rank IC x 100 | 0.09 | 0.12 |
| IC t-stat | 1.96 | 2.66 |
| P&L t-stat, gross, unsmoothed | 1.59 | 1.25 |
| Sharpe, gross, best-net half-life | 0.25 | 0.24 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.14 | -0.09 |
| best-net half-life | 60 | 60 |
| style R² | 0.15 | 0.25 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.49 | **0.47** | 0.09 | -0.03 | 0.03 |
| unsmoothed (h0) | 0.49 | 0.47 | 0.09 | -0.03 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.15 | 0.05 | 0.01 | 0.08 | -0.01 | -0.08 | 0.28 | -0.09 | 0.11 | -0.00 | -0.14 | -0.13 | -0.12 | -0.07 | 0.07 | 0.15 | -0.36 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.29 | 0.49 | -0.73% | 1.73% | 13.7% |
| 2 | -0.25 | 0.36 | -0.60% | 1.22% | 9.7% |
| 5 | -0.27 | 0.26 | -0.63% | 0.98% | 7.8% |
| 10 | -0.33 | 0.15 | -0.72% | 0.78% | 6.2% |
| 20 | -0.30 | 0.14 | -0.58% | 0.60% | 4.8% |
| 40 | -0.20 | 0.21 | -0.36% | 0.47% | 3.7% |
| 60 | -0.14 | 0.25 | -0.24% | 0.42% | 3.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.09 | 0.08 | 0.08 | 0.07 | 0.07 | 0.09 | 0.08 | 0.06 | 0.03 | 0.03 | 0.04 | 0.03 | 0.01 | 0.03 | 0.05 | 0.03 | 0.02 | -0.01 | 0.00 | 0.00 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.09 | 0.67 | -0.20 | 0.67 | -0.20 | 1.49 | 1.07 |
| 2013 | 0.34 | 2.97 | 2.04 | 2.97 | 2.04 | 0.50 | 0.00 |
| 2014 | -0.02 | 1.07 | 0.14 | 1.07 | 0.14 | 2.24 | 1.80 |
| 2015 | 0.04 | 1.42 | 0.65 | 1.42 | 0.65 | 0.64 | 0.19 |
| 2016 | 0.16 | 1.13 | 0.24 | 1.13 | 0.24 | -0.70 | -1.09 |
| 2017 | 0.15 | 0.66 | -0.27 | 0.66 | -0.27 | 0.88 | 0.47 |
| 2018 | -0.15 | -2.02 | -2.86 | -2.02 | -2.86 | -0.72 | -1.13 |
| 2019 | 0.12 | 0.58 | -0.18 | 0.58 | -0.18 | 1.53 | 1.12 |
| 2020 | 0.13 | -0.91 | -1.51 | -0.91 | -1.51 | -2.35 | -2.69 |
| 2021 | 0.03 | 0.40 | -0.19 | 0.40 | -0.19 | 0.51 | 0.18 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.49

- Top 1% of name-days: -0% of the gross P&L (14% of the absolute contributions); top 10 names: 38%.
- Returns clipped at ±30%: gross Sharpe 0.54 (return a year 1.34% against 1.24%).
- Against the market: long side 1.35% a year (Sharpe 0.67), short side -0.10% (Sharpe -0.05; positive = its names lagged the market); long share 108%. Raw: long 9.23%, short -7.98%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 28% | 0.35% | 0.29 | 0.15 |
| mid | 19% | 0.24% | 0.15 | 0.30 |
| high | 53% | 0.65% | 0.36 | 0.55 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| XEC@2004-01-02 |  | 0.164% | 13.2% | 1245 |
| RIMM@2004-01-02 | BB | 0.126% | 10.1% | 780 |
| FOLD@2007-05-31 | FOLD | 0.119% | 9.6% | 239 |
| SM@2004-01-02 | SM | -0.092% | -7.4% | 901 |
| MWK@2019-06-12 | ATER | -0.087% | -7.0% | 42 |
| APPN@2017-05-25 | APPN | 0.086% | 6.9% | 301 |
| RAX@2008-08-08 | RAX | 0.077% | 6.2% | 676 |
| ALLO@2018-10-11 | ALLO | -0.076% | -6.1% | 147 |
| CRUS@2004-01-02 | CRUS | 0.074% | 6.0% | 696 |
| ACIA@2016-05-13 |  | 0.074% | 6.0% | 390 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-08-01 | MYGN@2004-01-02 | MYGN | -0.01085 | 54.5% | -0.5911% | -4.8% |  |
| 2015-10-02 | FOLD@2007-05-31 | FOLD | -0.01045 | -53.5% | 0.5592% | 4.5% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | 0.00492 | 106.0% | 0.5214% | 4.2% |  |
| 2021-10-08 | ALLO@2018-10-11 | ALLO | 0.01070 | -46.1% | -0.4937% | -4.0% |  |
| 2020-12-09 | ITEK@2015-02-18 | RCKT | -0.00550 | 83.4% | -0.4583% | -3.7% |  |
| 2020-12-29 | ARCT@2017-11-16 | ARCT | -0.00812 | -54.2% | 0.4397% | 3.5% |  |
| 2013-10-18 | ARIA@2004-01-02 | ARIA | -0.01041 | -40.7% | 0.4235% | 3.4% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | -0.00483 | 87.0% | -0.4200% | -3.4% |  |
| 2020-03-09 | CLR@2007-05-15 | CLR | -0.00750 | -52.5% | 0.3939% | 3.2% |  |
| 2021-09-13 | MWK@2019-06-12 | ATER | -0.00749 | 52.4% | -0.3924% | -3.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.01 | 0.06 | 0.17 |

## Trials

Trials in this window, every evaluation counted: **93,459**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
