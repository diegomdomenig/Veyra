# r2_ea24_surp_carry_next_window__w1

EA24: the latest release's surprise held only in the expected window of the next release, from X - k to X + 10 sessions until a release is known (X: the next fiscal quarter's release date a year earlier + 364 days); own-history scales only; EA1's SZ in W(1), ranked.

Family EA, catalogue idea EA24; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.80** |
| Sharpe, gross, unsmoothed | -0.33 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.81 / -0.31 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.77 / -0.42 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 8% / 20% / 15% |
| rank IC (1 session ahead), mean | -0.0000 |
| IC information ratio, annualised | -0.00 |
| IC t-stat (Newey-West, 10 lags) | -0.01 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 8% |
| event IC (scored names only), mean / t-stat | -0.0024 / -0.62 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.03 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.75 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.40 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.35 |
| Sharpe, net, traded one session later | 0.42 |
| Sharpe, net of the cost model ($100M) | -0.10 |
| annual return, net of 5 bps | 0.69% |
| daily turnover | 3.1% |
| cost-model cost a year | 1.25% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.42% / -0.14% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 46% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.84.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.80 | 0.63 |
| best-gross half-life | 20 | 20 |
| Sharpe, gross, unsmoothed | -0.33 | -0.54 |
| residual Sharpe after momentum and reversal | 0.81 | 0.81 |
| Sharpe, gross, returns clipped at ±30% | 0.77 | 0.66 |
| rank IC x 100 | -0.00 | 0.02 |
| IC t-stat | -0.01 | 0.31 |
| P&L t-stat, gross, unsmoothed | -1.03 | -1.71 |
| Sharpe, gross, best-net half-life | 0.75 | 0.60 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.40 | 0.32 |
| best-net half-life | 60 | 40 |
| style R² | 0.15 | 0.36 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.80 | **0.81** | 0.10 | -0.05 | 0.08 |
| unsmoothed (h0) | -0.33 | -0.31 | 0.03 | -0.09 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.12 | -0.14 | -0.12 | 0.05 | -0.01 | -0.05 | 0.26 | 0.12 | 0.12 | 0.10 | -0.17 | -0.17 | 0.01 | -0.14 | 0.11 | 0.15 | 0.38 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.93 | -0.33 | -9.32% | 5.95% | 47.2% |
| 2 | -0.67 | -0.17 | -3.65% | 2.58% | 20.5% |
| 5 | -0.90 | -0.28 | -2.76% | 1.74% | 13.8% |
| 10 | -0.57 | 0.06 | -1.39% | 1.34% | 10.6% |
| 20 | 0.35 | 0.80 | 0.61% | 0.57% | 4.5% |
| 40 | 0.39 | 0.77 | 0.67% | 0.44% | 3.5% |
| 60 | 0.40 | 0.75 | 0.69% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.00 | 0.04 | 0.03 | 0.07 | 0.11 | 0.08 | 0.02 | -0.04 | 0.03 | 0.06 | 0.12 | 0.07 | 0.19 | 0.15 | 0.15 | 0.19 | 0.20 | 0.13 | 0.06 | 0.10 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | 0.64 | 0.54 | 0.22 | 0.41 | -0.00 | 0.63 | 0.31 |
| 2014 | 0.05 | 1.91 | 1.31 | -1.64 | -2.36 | 2.32 | 1.83 |
| 2015 | 0.25 | 0.70 | 0.22 | -1.29 | -2.01 | 1.38 | 1.01 |
| 2016 | -0.39 | -1.27 | -1.79 | -1.83 | -2.56 | -1.47 | -1.85 |
| 2017 | 0.30 | 0.45 | -0.03 | -0.21 | -0.94 | 0.59 | 0.26 |
| 2018 | -0.54 | 0.35 | -0.21 | -0.62 | -1.34 | 0.86 | 0.43 |
| 2019 | 0.29 | 0.46 | -0.08 | 2.60 | 2.12 | -0.30 | -0.75 |
| 2020 | -0.05 | 1.56 | 1.16 | -1.07 | -1.82 | 0.82 | 0.49 |
| 2021 | 0.03 | 2.54 | 2.10 | -0.64 | -1.24 | 2.60 | 2.25 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.80

- Top 1% of name-days: 8% of the gross P&L (20% of the absolute contributions); top 10 names: 15%.
- Returns clipped at ±30%: gross Sharpe 0.77 (return a year 1.30% against 1.38%).
- Against the market: long side 1.42% a year (Sharpe 1.16), short side -0.06% (Sharpe -0.04; positive = its names lagged the market); long share 104%. Raw: long 7.15%, short -5.77%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 83% | 1.14% | 1.03 | 0.28 |
| mid | 20% | 0.28% | 0.24 | 0.28 |
| high | -3% | -0.04% | -0.04 | 0.27 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| EQT@2004-01-02 | EQT | 0.104% | 7.5% | 2001 |
| ALGN@2004-01-02 | ALGN | 0.098% | 7.1% | 2068 |
| ATHN@2007-09-20 |  | -0.083% | -6.0% | 1351 |
| APOL@2004-01-02 |  | 0.083% | 6.0% | 850 |
| OSUR@2004-01-02 | OSUR | 0.079% | 5.7% | 1176 |
| LPSN@2004-01-02 | LPSN | -0.067% | -4.8% | 2054 |
| NVAX@2004-01-02 | NVAX | -0.066% | -4.7% | 881 |
| STMP@2004-01-02 |  | 0.065% | 4.7% | 2020 |
| CWEI@2004-01-02 |  | -0.062% | -4.5% | 805 |
| LJPC@2004-01-02 | LJPC | 0.059% | 4.2% | 448 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-10-23 | APOL@2004-01-02 | APOL | 0.02563 | 28.0% | 0.7173% | 5.2% |  |
| 2013-10-18 | ALGN@2004-01-02 | ALGN | 0.02667 | 26.2% | 0.6997% | 5.1% |  |
| 2013-10-18 | ATHN@2007-09-20 | ATHN | -0.02579 | 24.1% | -0.6202% | -4.5% |  |
| 2017-11-09 | OSTK@2004-01-02 | OSTK | -0.01698 | 30.7% | -0.5209% | -3.8% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00203 | 230.9% | 0.4688% | 3.4% |  |
| 2020-03-18 | ACMR@2017-11-03 | ACMR | 0.01588 | -28.2% | -0.4475% | -3.2% |  |
| 2013-10-17 | SCSS@2004-01-02 | SCSS | -0.01891 | -21.5% | 0.4071% | 2.9% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00332 | 108.0% | -0.3585% | -2.6% |  |
| 2020-03-09 | OXY@2004-01-02 | OXY | -0.00632 | -50.5% | 0.3192% | 2.3% |  |
| 2020-03-13 | EQT@2004-01-02 | EQT | 0.00814 | 37.3% | 0.3039% | 2.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.33

- Top 1% of name-days: 93% of the gross P&L (28% of the absolute contributions); top 10 names: 18%.
- Returns clipped at ±30%: gross Sharpe -0.42 (return a year -4.02% against -3.26%).
- Against the market: long side -0.98% a year (Sharpe -0.13), short side -2.23% (Sharpe -0.29; positive = its names lagged the market); long share 31%. Raw: long 3.70%, short -6.97%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -69% | 2.24% | 0.31 | 0.15 |
| mid | 32% | -1.04% | -0.19 | 0.14 |
| high | 137% | -4.46% | -0.84 | 0.15 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BGG@2004-01-02 | BGG | 0.917% | -28.1% | 65 |
| SFIX@2017-11-17 | SFIX | -0.890% | 27.3% | 8 |
| CLDR@2017-04-28 | CLDR | 0.743% | -22.8% | 17 |
| MDB@2017-10-19 | MDB | 0.660% | -20.2% | 20 |
| METH@2004-01-09 | MEI | -0.528% | 16.2% | 37 |
| PANW@2012-07-20 | PANW | -0.525% | 16.1% | 52 |
| ASPS@2009-08-10 | ASPS | -0.507% | 15.5% | 83 |
| CIEN@2004-01-02 | CIEN | -0.451% | 13.8% | 35 |
| ZUMZ@2005-05-06 | ZUMZ | -0.436% | 13.4% | 53 |
| PAHC@2014-04-11 | PAHC | 0.428% | -13.1% | 45 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-08-15 | BGG@2004-01-02 | BGG | -0.14914 | -44.5% | 6.6365% | -20.4% |  |
| 2019-06-06 | CLDR@2017-04-28 | CLDR | -0.11978 | -40.8% | 4.8866% | -15.0% |  |
| 2019-03-08 | NVEE@2013-09-30 | NVEE | -0.12841 | -32.3% | 4.1446% | -12.7% |  |
| 2015-09-03 | METH@2004-01-09 | MEI | -0.20064 | 19.8% | -3.9776% | 12.2% |  |
| 2019-08-28 | PAHC@2014-04-11 | PAHC | -0.12574 | -31.1% | 3.9152% | -12.0% |  |
| 2016-09-01 | GCO@2004-01-02 | GCO | 0.11906 | -32.8% | -3.9091% | 12.0% |  |
| 2015-11-20 | MENT@2004-01-02 | MENT | 0.10895 | -35.7% | -3.8944% | 11.9% |  |
| 2020-12-08 | SFIX@2017-11-17 | SFIX | -0.09499 | 39.2% | -3.7277% | 11.4% |  |
| 2019-08-28 | LCI@2004-01-02 | LCI | 0.10510 | 34.3% | 3.6079% | -11.1% |  |
| 2014-08-20 | IRF@2004-01-02 | IRF | 0.07509 | 47.2% | 3.5451% | -10.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.08 | 0.11 | -0.21 |

## Trials

Trials in this window, every evaluation counted: **61,518**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
