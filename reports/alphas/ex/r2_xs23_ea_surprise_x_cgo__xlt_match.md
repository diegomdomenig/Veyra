# r2_xs23_ea_surprise_x_cgo__xlt_match

SURP (mean of EA1's own-scaled EPS surprise and EA4's own-scaled revenue surprise) at the release; CGO = OW38's institutional cost-basis gain 1 - RP / P(a-1) (ACT 13F filers, 13-quarter average cost, ROLL); m = 1[sign CGO = sign SURP]; SURP on releases whose sign matches OW38's main score only; decayed over 60 sessions from a+1, truncated at a+50 (decision 12).

Family XS, catalogue idea XS23; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.71** |
| Sharpe, gross, unsmoothed | 0.26 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.63 / 0.11 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.79 / 0.31 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -19% / 18% / 27% |
| rank IC (1 session ahead), mean | 0.0017 |
| IC information ratio, annualised | 1.07 |
| IC t-stat (Newey-West, 10 lags) | 3.03 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0035 / 3.18 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.79 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.71 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.43 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.43 |
| Sharpe, net, traded one session later | 0.43 |
| Sharpe, net of the cost model ($100M) | 0.12 |
| annual return, net of 5 bps | 0.87% |
| daily turnover | 2.7% |
| cost-model cost a year | 0.96% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.09% / 0.32% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 95% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.84.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.71 | 0.53 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.26 | 0.22 |
| residual Sharpe after momentum and reversal | 0.63 | 0.73 |
| Sharpe, gross, returns clipped at ±30% | 0.79 | 0.62 |
| rank IC x 100 | 0.17 | 0.32 |
| IC t-stat | 3.03 | 4.56 |
| P&L t-stat, gross, unsmoothed | 0.79 | 0.64 |
| Sharpe, gross, best-net half-life | 0.71 | 0.53 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.43 | 0.33 |
| best-net half-life | 60 | 60 |
| style R² | 0.38 | 0.61 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.71 | **0.63** | 0.26 | -0.01 | 0.34 |
| unsmoothed (h0) | 0.26 | 0.11 | 0.22 | -0.00 | 0.19 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.14 | 0.02 | 0.03 | -0.05 | -0.07 | 0.52 | 0.02 | 0.25 | 0.13 | -0.34 | -0.28 | -0.11 | -0.14 | 0.27 | 0.38 | 0.32 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.55 | 0.26 | -1.24% | 1.60% | 12.7% |
| 2 | -0.39 | 0.19 | -0.85% | 1.03% | 8.2% |
| 5 | -0.19 | 0.26 | -0.42% | 0.75% | 5.9% |
| 10 | 0.00 | 0.38 | 0.00% | 0.57% | 4.5% |
| 20 | 0.19 | 0.52 | 0.42% | 0.45% | 3.6% |
| 40 | 0.37 | 0.66 | 0.76% | 0.37% | 2.9% |
| 60 | 0.43 | 0.71 | 0.87% | 0.33% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.17 | 0.14 | 0.14 | 0.13 | 0.13 | 0.14 | 0.13 | 0.14 | 0.13 | 0.15 | 0.13 | 0.12 | 0.12 | 0.12 | 0.10 | 0.10 | 0.11 | 0.11 | 0.10 | 0.14 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.15 | 0.36 | 0.14 | -0.35 | -0.88 | 0.36 | 0.14 |
| 2013 | 0.03 | 0.74 | 0.36 | 0.34 | -0.68 | 0.74 | 0.36 |
| 2014 | 0.05 | 1.35 | 0.95 | -0.18 | -1.43 | 1.35 | 0.95 |
| 2015 | 0.30 | 2.50 | 2.20 | 2.42 | 1.47 | 2.50 | 2.20 |
| 2016 | 0.01 | -1.48 | -1.77 | -2.11 | -3.05 | -1.48 | -1.77 |
| 2017 | 0.25 | 0.77 | 0.47 | 0.71 | -0.30 | 0.77 | 0.47 |
| 2018 | 0.26 | 1.49 | 1.15 | 0.44 | -0.53 | 1.49 | 1.15 |
| 2019 | -0.15 | -0.95 | -1.28 | -1.50 | -2.36 | -0.95 | -1.28 |
| 2020 | 0.24 | 0.24 | 0.02 | 0.34 | -0.22 | 0.24 | 0.02 |
| 2021 | 0.74 | 2.53 | 2.27 | 2.11 | 1.37 | 2.53 | 2.27 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.71

- Top 1% of name-days: -19% of the gross P&L (18% of the absolute contributions); top 10 names: 27%.
- Returns clipped at ±30%: gross Sharpe 0.79 (return a year 1.56% against 1.44%).
- Against the market: long side 1.09% a year (Sharpe 0.95), short side 0.32% (Sharpe 0.21; positive = its names lagged the market); long share 77%. Raw: long 8.73%, short -7.29%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 38% | 0.55% | 0.50 | 0.32 |
| mid | 41% | 0.59% | 0.54 | 0.31 |
| high | 21% | 0.31% | 0.29 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FNSR@2004-01-02 |  | 0.105% | 7.3% | 1825 |
| GIII@2004-01-02 | GIII | 0.093% | 6.4% | 2393 |
| CLVS@2011-11-16 | CLVS | 0.081% | 5.6% | 1382 |
| BTE@2006-03-27 | BTE | 0.075% | 5.2% | 429 |
| STMP@2004-01-02 |  | 0.070% | 4.9% | 1826 |
| VEEV@2013-10-16 | VEEV | 0.056% | 3.9% | 1283 |
| SIG@2004-11-16 | SIG | 0.054% | 3.8% | 2353 |
| ACAD@2004-05-27 | ACAD | -0.051% | -3.6% | 2217 |
| STRP@2013-08-01 |  | -0.049% | -3.4% | 349 |
| FLO@2004-01-02 | FLO | -0.047% | -3.2% | 2393 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-07-06 | NAV@2004-01-02 | NAV | -0.05025 | -15.2% | 0.7628% | 5.3% |  |
| 2012-06-29 | NAV@2004-01-02 | NAV | -0.05216 | 11.0% | -0.5734% | -4.0% |  |
| 2012-07-11 | FNSR@2004-01-02 | FNSR | -0.08669 | -5.1% | 0.4454% | 3.1% |  |
| 2012-07-17 | FNSR@2004-01-02 | FNSR | -0.08166 | -5.3% | 0.4348% | 3.0% |  |
| 2012-07-11 | CIEN@2004-01-02 | CIEN | 0.04995 | -7.9% | -0.3935% | -2.7% |  |
| 2012-07-03 | NAV@2004-01-02 | NAV | -0.05135 | 7.2% | -0.3697% | -2.6% |  |
| 2012-07-10 | NAV@2004-01-02 | NAV | -0.05068 | -7.3% | 0.3683% | 2.6% |  |
| 2012-07-02 | FNSR@2004-01-02 | FNSR | -0.08929 | -4.0% | 0.3581% | 2.5% |  |
| 2012-06-29 | FNSR@2004-01-02 | FNSR | -0.08955 | 4.0% | -0.3547% | -2.5% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00296 | 119.6% | -0.3539% | -2.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.26

- Top 1% of name-days: -211% of the gross P&L (16% of the absolute contributions); top 10 names: 75%.
- Returns clipped at ±30%: gross Sharpe 0.31 (return a year 0.67% against 0.60%).
- Against the market: long side 0.72% a year (Sharpe 0.45), short side -0.15% (Sharpe -0.08; positive = its names lagged the market); long share 126%. Raw: long 8.37%, short -7.77%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -18% | -0.11% | -0.08 | 0.30 |
| mid | 53% | 0.31% | 0.24 | 0.30 |
| high | 65% | 0.39% | 0.32 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CLVS@2011-11-16 | CLVS | 0.150% | 25.2% | 538 |
| FNSR@2004-01-02 | FNSR | 0.149% | 24.9% | 639 |
| GIII@2004-01-02 | GIII | 0.091% | 15.3% | 1291 |
| NKTR@2004-01-02 | NKTR | 0.072% | 12.1% | 1232 |
| BCEI@2011-12-15 |  | -0.071% | -11.9% | 467 |
| ONCE@2015-01-30 | ONCE | -0.069% | -11.6% | 150 |
| TSLA@2010-06-29 | TSLA | -0.067% | -11.3% | 1096 |
| UCO@2004-01-02 | AROC | 0.067% | 11.2% | 787 |
| BTE@2006-03-27 | BTE | 0.063% | 10.6% | 261 |
| EQT@2004-01-02 | EQT | 0.062% | 10.4% | 932 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00595 | 146.0% | 0.8690% | 14.6% |  |
| 2012-07-06 | NAV@2004-01-02 | NAV | -0.04819 | -15.2% | 0.7315% | 12.3% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00547 | 120.1% | -0.6571% | -11.0% |  |
| 2012-06-29 | NAV@2004-01-02 | NAV | -0.05216 | 11.0% | -0.5734% | -9.6% |  |
| 2012-07-11 | FNSR@2004-01-02 | FNSR | -0.08540 | -5.1% | 0.4388% | 7.4% |  |
| 2013-09-25 | MAKO@2008-02-14 | MAKO | -0.00500 | 82.2% | -0.4113% | -6.9% |  |
| 2015-11-16 | CLVS@2011-11-16 | CLVS | -0.00589 | -69.6% | 0.4098% | 6.9% |  |
| 2015-12-07 | GMCR@2004-01-02 | GMCR | 0.00551 | 71.9% | 0.3963% | 6.6% |  |
| 2012-07-11 | CIEN@2004-01-02 | CIEN | 0.04943 | -7.9% | -0.3894% | -6.5% |  |
| 2012-07-02 | FNSR@2004-01-02 | FNSR | -0.08898 | -4.0% | 0.3569% | 6.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.10 | 0.25 | 0.25 |

## Trials

Trials in this window, every evaluation counted: **59,236**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
