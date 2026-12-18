# r2_ea24_surp_carry_next_window__uz

EA24: the latest release's surprise held only in the expected window of the next release, from X - k to X + 10 sessions until a release is known (X: the next fiscal quarter's release date a year earlier + 364 days); own-history scales only; EA2's UZ (surprise less the usual surprise) in W(3), ranked.

Family EA, catalogue idea EA24; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.19** |
| Sharpe, gross, unsmoothed | -0.11 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.21 / -0.08 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.12 / -0.21 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 58% / 18% / 71% |
| rank IC (1 session ahead), mean | -0.0004 |
| IC information ratio, annualised | -0.29 |
| IC t-stat (Newey-West, 10 lags) | -0.66 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 1% |
| event IC (scored names only), mean / t-stat | -0.0004 / -0.13 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.33 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.14 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.33 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.36 |
| Sharpe, net, traded one session later | -0.29 |
| Sharpe, net of the cost model ($100M) | -0.92 |
| annual return, net of 5 bps | -0.47% |
| daily turnover | 3.7% |
| cost-model cost a year | 1.32% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.83% / -0.64% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 59% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.19 | 0.16 |
| best-gross half-life | 20 | 20 |
| Sharpe, gross, unsmoothed | -0.11 | -0.29 |
| residual Sharpe after momentum and reversal | 0.21 | 0.28 |
| Sharpe, gross, returns clipped at ±30% | 0.12 | 0.13 |
| rank IC x 100 | -0.04 | -0.05 |
| IC t-stat | -0.66 | -0.70 |
| P&L t-stat, gross, unsmoothed | -0.33 | -0.89 |
| Sharpe, gross, best-net half-life | 0.14 | 0.10 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.33 | -0.29 |
| best-net half-life | 40 | 40 |
| style R² | 0.10 | 0.17 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.19 | **0.21** | 0.07 | -0.05 | 0.05 |
| unsmoothed (h0) | -0.11 | -0.08 | 0.04 | -0.13 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.09 | -0.07 | 0.00 | -0.04 | -0.08 | 0.21 | 0.10 | -0.08 | 0.09 | -0.04 | -0.03 | -0.01 | 0.00 | 0.04 | 0.10 | -0.24 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.73 | -0.11 | -6.85% | 5.68% | 45.1% |
| 2 | -0.74 | -0.28 | -4.89% | 2.86% | 22.7% |
| 5 | -0.79 | -0.22 | -2.55% | 1.65% | 13.1% |
| 10 | -0.67 | 0.00 | -1.19% | 0.99% | 7.8% |
| 20 | -0.36 | 0.19 | -0.54% | 0.61% | 4.8% |
| 40 | -0.33 | 0.14 | -0.47% | 0.47% | 3.7% |
| 60 | -0.34 | 0.10 | -0.49% | 0.42% | 3.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.04 | -0.02 | -0.00 | 0.13 | 0.08 | 0.04 | -0.06 | -0.12 | 0.03 | 0.01 | 0.05 | 0.12 | 0.07 | 0.08 | 0.07 | 0.08 | 0.12 | 0.01 | 0.03 | 0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | -0.09 | -0.34 | -0.75 | -0.58 | -0.99 | -0.24 | -0.65 |
| 2014 | 0.04 | 0.88 | 0.15 | -1.46 | -2.44 | 1.19 | 0.52 |
| 2015 | -0.15 | -1.40 | -2.04 | -1.15 | -1.88 | -1.20 | -1.73 |
| 2016 | -0.25 | -1.66 | -2.32 | -1.81 | -2.56 | -1.68 | -2.25 |
| 2017 | -0.09 | -0.17 | -0.80 | -0.62 | -1.46 | 0.13 | -0.36 |
| 2018 | -0.38 | -0.48 | -1.12 | 0.40 | -0.34 | -0.69 | -1.24 |
| 2019 | 0.11 | 0.77 | 0.16 | 2.46 | 1.94 | 0.43 | -0.10 |
| 2020 | 0.25 | 1.65 | 1.19 | -0.16 | -0.67 | 1.35 | 0.95 |
| 2021 | 0.13 | 1.48 | 0.92 | 0.14 | -0.55 | 1.26 | 0.80 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.19

- Top 1% of name-days: 58% of the gross P&L (18% of the absolute contributions); top 10 names: 71%.
- Returns clipped at ±30%: gross Sharpe 0.12 (return a year 0.18% against 0.28%).
- Against the market: long side 0.84% a year (Sharpe 0.82), short side -0.58% (Sharpe -0.49; positive = its names lagged the market); long share 325%. Raw: long 6.66%, short -6.38%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 133% | 0.37% | 0.39 | 0.27 |
| mid | 57% | 0.16% | 0.18 | 0.28 |
| high | -90% | -0.25% | -0.34 | 0.27 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| EQT@2004-01-02 | EQT | 0.066% | 23.7% | 2003 |
| CWEI@2004-01-02 |  | -0.061% | -22.0% | 807 |
| PBYI@2012-10-19 | PBYI | 0.055% | 19.8% | 1614 |
| LPSN@2004-01-02 | LPSN | -0.055% | -19.8% | 2056 |
| OSUR@2004-01-02 | OSUR | 0.051% | 18.6% | 1177 |
| APOL@2004-01-02 |  | 0.049% | 17.6% | 852 |
| IIVI@2004-01-02 | IIVI | 0.048% | 17.4% | 2066 |
| PRTA@2012-12-21 | PRTA | -0.045% | -16.3% | 1304 |
| RDYN@2006-06-28 | CSII | 0.045% | 16.3% | 1616 |
| MYGN@2004-01-02 | MYGN | 0.044% | 16.0% | 1995 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-10-18 | ALGN@2004-01-02 | ALGN | 0.01728 | 26.2% | 0.4532% | 16.4% |  |
| 2013-10-18 | ATHN@2007-09-20 | ATHN | -0.01586 | 24.1% | -0.3816% | -13.8% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00142 | 230.9% | 0.3280% | 11.9% |  |
| 2017-11-09 | OSTK@2004-01-02 | OSTK | -0.00989 | 30.7% | -0.3034% | -11.0% |  |
| 2013-10-23 | APOL@2004-01-02 | APOL | 0.01060 | 28.0% | 0.2967% | 10.8% |  |
| 2020-03-18 | ACMR@2017-11-03 | ACMR | 0.01044 | -28.2% | -0.2943% | -10.7% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00174 | 168.1% | 0.2925% | 10.6% |  |
| 2013-10-17 | SCSS@2004-01-02 | SCSS | -0.01290 | -21.5% | 0.2778% | 10.1% |  |
| 2020-11-05 | ACTY@2004-02-05 | PEIX | 0.00913 | 26.4% | 0.2411% | 8.7% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00153 | 151.2% | -0.2308% | -8.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.11

- Top 1% of name-days: 36% of the gross P&L (31% of the absolute contributions); top 10 names: -253%.
- Returns clipped at ±30%: gross Sharpe -0.21 (return a year -1.86% against -1.03%).
- Against the market: long side -1.04% a year (Sharpe -0.14), short side -0.01% (Sharpe -0.00; positive = its names lagged the market); long share 99%. Raw: long 4.82%, short -5.85%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -36% | 0.37% | 0.05 | 0.18 |
| mid | -136% | 1.39% | 0.24 | 0.18 |
| high | 271% | -2.79% | -0.56 | 0.21 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GES@2004-01-02 | GES | 0.939% | -91.3% | 103 |
| CLDR@2017-04-28 | CLDR | 0.864% | -84.0% | 39 |
| CIEN@2004-01-02 | CIEN | -0.798% | 77.6% | 102 |
| BGG@2004-01-02 | BGG | 0.739% | -71.9% | 115 |
| SFIX@2017-11-17 | SFIX | -0.604% | 58.7% | 29 |
| AIR@2004-01-02 | AIR | -0.573% | 55.7% | 58 |
| MDB@2017-10-19 | MDB | 0.540% | -52.5% | 53 |
| FRAN@2011-07-22 | FRAN | 0.534% | -51.9% | 56 |
| LE@2014-04-07 | LE | 0.510% | -49.6% | 71 |
| FINL@2004-01-02 | FINL | 0.450% | -43.7% | 12 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-06-06 | CLDR@2017-04-28 | CLDR | -0.16330 | -40.8% | 6.6620% | -64.8% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.05184 | 124.5% | 6.4539% | -62.8% |  |
| 2020-03-19 | GIII@2004-01-02 | GIII | -0.08797 | 69.1% | -6.0799% | 59.2% |  |
| 2019-08-15 | BGG@2004-01-02 | BGG | -0.11478 | -44.5% | 5.1073% | -49.7% |  |
| 2020-03-18 | SCS@2004-01-02 | SCS | 0.20622 | -23.2% | -4.7772% | 46.5% |  |
| 2020-12-08 | SFIX@2017-11-17 | SFIX | -0.11314 | 39.2% | -4.4397% | 43.2% |  |
| 2020-03-19 | AIR@2004-01-02 | AIR | -0.12159 | 36.4% | -4.4308% | 43.1% |  |
| 2016-09-01 | GCO@2004-01-02 | GCO | 0.11600 | -32.8% | -3.8088% | 37.1% |  |
| 2020-03-19 | SCS@2004-01-02 | SCS | 0.18931 | 19.5% | 3.6932% | -35.9% |  |
| 2018-03-26 | FINL@2004-01-02 | FINL | 0.11134 | 31.1% | 3.4616% | -33.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.06 | -0.04 | -0.16 |

## Trials

Trials in this window, every evaluation counted: **61,238**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
