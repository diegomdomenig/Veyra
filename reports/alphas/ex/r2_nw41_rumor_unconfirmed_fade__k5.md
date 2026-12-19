# r2_nw41_rumor_unconfirmed_fade__k5

As main, starting at row k+5, 15 rows.

Family NW, catalogue idea NW41; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.63** |
| Sharpe, gross, unsmoothed | 0.53 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.61 / 0.50 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.77 / 0.85 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -105% / 31% / -63% |
| rank IC (1 session ahead), mean | -0.0007 |
| IC information ratio, annualised | -0.12 |
| IC t-stat (Newey-West, 10 lags) | -0.39 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | -0.0042 / -1.07 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.61 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.63 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.26 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.26 |
| Sharpe, net, traded one session later | 0.24 |
| Sharpe, net of the cost model ($100M) | -0.12 |
| annual return, net of 5 bps | 0.76% |
| daily turnover | 6.4% |
| cost-model cost a year | 1.90% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.57% / 2.39% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.79.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.63 | 0.63 |
| best-gross half-life | 10 | 10 |
| Sharpe, gross, unsmoothed | 0.53 | 0.51 |
| residual Sharpe after momentum and reversal | 0.61 | 0.74 |
| Sharpe, gross, returns clipped at ±30% | 0.77 | 0.76 |
| rank IC x 100 | -0.07 | -0.09 |
| IC t-stat | -0.39 | -0.61 |
| P&L t-stat, gross, unsmoothed | 1.61 | 1.52 |
| Sharpe, gross, best-net half-life | 0.63 | 0.63 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.26 | 0.39 |
| best-net half-life | 10 | 10 |
| style R² | 0.08 | 0.37 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.63 | **0.61** | -0.01 | 0.03 | 0.00 |
| unsmoothed (h0) | 0.53 | 0.50 | 0.01 | 0.04 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.15 | 0.14 | -0.05 | 0.04 | -0.08 | -0.14 | -0.00 | -0.06 | 0.03 | -0.05 | 0.06 | 0.07 | 0.09 | 0.01 | -0.00 | 0.08 | 0.21 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.07 | 0.53 | -0.29% | 2.13% | 16.9% |
| 2 | 0.10 | 0.54 | 0.36% | 1.38% | 10.9% |
| 5 | 0.21 | 0.62 | 0.67% | 1.06% | 8.4% |
| 10 | 0.26 | 0.63 | 0.76% | 0.81% | 6.4% |
| 20 | 0.23 | 0.55 | 0.61% | 0.59% | 4.7% |
| 40 | 0.06 | 0.35 | 0.15% | 0.46% | 3.6% |
| 60 | -0.07 | 0.20 | -0.18% | 0.41% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.07 | -0.07 | -0.07 | -0.09 | -0.09 | -0.12 | -0.14 | -0.13 | -0.12 | -0.06 | -0.08 | -0.11 | -0.07 | -0.08 | -0.11 | -0.12 | -0.16 | -0.16 | -0.19 | -0.20 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.77 | 1.42 | 1.08 | 2.53 | 1.92 | 1.42 | 1.08 |
| 2013 | -0.21 | -0.35 | -0.71 | 0.64 | 0.09 | -0.35 | -0.71 |
| 2014 | 0.21 | 1.33 | 0.90 | 1.92 | 1.13 | 1.33 | 0.90 |
| 2015 | 0.01 | 2.24 | 1.74 | 0.47 | -0.34 | 2.24 | 1.74 |
| 2016 | -0.75 | 0.96 | 0.55 | 1.03 | 0.23 | 0.96 | 0.55 |
| 2017 | 0.86 | 2.21 | 1.73 | 0.80 | -0.12 | 2.21 | 1.73 |
| 2018 | 0.55 | 0.16 | -0.27 | -1.13 | -1.92 | 0.16 | -0.27 |
| 2019 | 0.48 | 1.40 | 0.97 | 1.93 | 1.18 | 1.40 | 0.97 |
| 2020 | 0.19 | -0.88 | -1.21 | -0.11 | -0.65 | -0.88 | -1.21 |
| 2021 | -1.31 | -0.35 | -0.59 | -0.89 | -1.24 | -0.35 | -0.59 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.63

- Top 1% of name-days: -105% of the gross P&L (31% of the absolute contributions); top 10 names: -63%.
- Returns clipped at ±30%: gross Sharpe 0.77 (return a year 2.06% against 1.81%).
- Against the market: long side -0.57% a year (Sharpe -0.32), short side 2.39% (Sharpe 0.74; positive = its names lagged the market); long share -31%. Raw: long 7.29%, short -5.48%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -45% | -0.82% | -0.68 | 0.18 |
| mid | 82% | 1.48% | 0.85 | 0.27 |
| high | 63% | 1.15% | 0.46 | 0.55 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.521% | -28.8% | 2517 |
| GME@2004-01-02 | GME | -0.214% | -11.8% | 2285 |
| FB@2012-05-18 | FB | -0.199% | -11.0% | 2162 |
| AAPL@2004-01-02 | AAPL | -0.193% | -10.6% | 2517 |
| NFLX@2004-01-02 | NFLX | -0.164% | -9.1% | 2517 |
| JCP@2004-01-02 | JCP | 0.160% | 8.9% | 1385 |
| LEAP@2005-06-29 |  | -0.129% | -7.1% | 564 |
| RIMM@2004-01-02 | BB | 0.127% | 7.0% | 2307 |
| TLRY@2018-07-19 | TLRY | -0.109% | -6.0% | 588 |
| SOLR@2008-07-24 |  | 0.108% | 6.0% | 506 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-02-24 | GME@2004-01-02 | GME | -0.01133 | 103.9% | -1.1780% | -6.5% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00996 | 112.4% | -1.1195% | -6.2% |  |
| 2021-01-29 | NVAX@2004-01-02 | NVAX | -0.01548 | 64.9% | -1.0044% | -5.6% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00846 | 97.6% | -0.8260% | -4.6% |  |
| 2018-09-27 | GERN@2004-01-02 | GERN | -0.01282 | -62.9% | 0.8067% | 4.5% |  |
| 2021-03-25 | GME@2004-01-02 | GME | -0.01330 | 52.7% | -0.7008% | -3.9% |  |
| 2021-02-02 | AMC@2013-12-18 | AMC | -0.01661 | -41.2% | 0.6845% | 3.8% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00740 | 87.7% | -0.6496% | -3.6% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00480 | 134.8% | -0.6468% | -3.6% |  |
| 2016-11-14 | CRBP@2015-04-16 | CRBP | -0.01242 | 51.3% | -0.6368% | -3.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.53

- Top 1% of name-days: -109% of the gross P&L (40% of the absolute contributions); top 10 names: -78%.
- Returns clipped at ±30%: gross Sharpe 0.85 (return a year 2.91% against 2.09%).
- Against the market: long side -0.45% a year (Sharpe -0.25), short side 2.54% (Sharpe 0.59; positive = its names lagged the market); long share -21%. Raw: long 7.42%, short -5.33%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -45% | -0.95% | -0.57 | 0.19 |
| mid | 57% | 1.20% | 0.59 | 0.26 |
| high | 88% | 1.84% | 0.56 | 0.55 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.731% | -35.0% | 2284 |
| LEAP@2005-06-29 |  | -0.341% | -16.3% | 564 |
| TSLA@2010-06-29 | TSLA | -0.323% | -15.4% | 2516 |
| TLRY@2018-07-19 | TLRY | -0.256% | -12.2% | 587 |
| AAPL@2004-01-02 | AAPL | -0.202% | -9.6% | 2516 |
| SOLR@2008-07-24 |  | 0.193% | 9.2% | 506 |
| TDSC@2004-01-02 | DDD | 0.172% | 8.2% | 2433 |
| RIMM@2004-01-02 | BB | 0.153% | 7.3% | 2306 |
| AMC@2013-12-18 | AMC | -0.147% | -7.0% | 1490 |
| NFLX@2004-01-02 | NFLX | -0.144% | -6.9% | 2516 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.02710 | 112.4% | -3.0463% | -14.6% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.02188 | 134.8% | -2.9496% | -14.1% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.02334 | 92.7% | -2.1637% | -10.4% |  |
| 2021-01-22 | GME@2004-01-02 | GME | -0.02616 | 51.1% | -1.3362% | -6.4% |  |
| 2021-01-29 | GME@2004-01-02 | GME | -0.01890 | 67.9% | -1.2825% | -6.1% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.01232 | 103.9% | -1.2809% | -6.1% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.01331 | 95.2% | -1.2677% | -6.1% |  |
| 2021-02-02 | GME@2004-01-02 | GME | -0.01577 | -60.0% | 0.9462% | 4.5% |  |
| 2021-01-14 | TLRY@2018-07-19 | TLRY | -0.03974 | 23.6% | -0.9366% | -4.5% |  |
| 2021-01-28 | GME@2004-01-02 | GME | -0.02080 | -44.3% | 0.9211% | 4.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.56 | -0.40 | -0.14 |

## Trials

Trials in this window, every evaluation counted: **79,235**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
