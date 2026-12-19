# r2_fl91_declaration_delay__g14

FL91 dividend declaration delay: for regular payers (>= 6 dated regular declarations in the last 630 sessions, SD of year-over-year date shifts under 6 days), E = the same quarter's declaration date last year + 364 days; with no new dividend record known, -1 from the first session after E + 14 days and -2 after E + 30, ending when a record is known or 63 sessions after the flag starts; members only, others 0, sessions with no live name NaN.

Family FL, catalogue idea FL91; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.57** |
| Sharpe, gross, unsmoothed | 0.46 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.55 / 0.45 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.53 / 0.44 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -17% / 49% / 53% |
| rank IC (1 session ahead), mean | 0.0040 |
| IC information ratio, annualised | 0.58 |
| IC t-stat (Newey-West, 10 lags) | 1.69 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 100% |
| event IC (scored names only), mean / t-stat | 0.0142 / 1.24 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.72 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.53 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.37 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.33 |
| Sharpe, net, traded one session later | 0.36 |
| Sharpe, net of the cost model ($100M) | 0.13 |
| annual return, net of 5 bps | 1.29% |
| daily turnover | 2.7% |
| cost-model cost a year | 1.18% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.03% / 0.78% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 75% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.46.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.57 | 0.49 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.46 | 0.37 |
| residual Sharpe after momentum and reversal | 0.55 | 0.44 |
| Sharpe, gross, returns clipped at ±30% | 0.53 | 0.44 |
| rank IC x 100 | 0.40 | 0.00 |
| IC t-stat | 1.69 | 0.01 |
| P&L t-stat, gross, unsmoothed | 1.72 | 1.43 |
| Sharpe, gross, best-net half-life | 0.53 | 0.49 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.37 | 0.31 |
| best-net half-life | 60 | 2 |
| style R² | 0.13 | 0.07 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.57 | **0.55** | 0.13 | -0.03 | 0.01 |
| unsmoothed (h0) | 0.46 | 0.45 | 0.12 | -0.05 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.00 | -0.07 | 0.06 | -0.04 | 0.06 | -0.11 | 0.31 | 0.01 | 0.18 | 0.01 | -0.16 | -0.16 | -0.10 | -0.12 | 0.13 | 0.13 | 0.37 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.12 | 0.46 | 0.61% | 1.61% | 12.8% |
| 2 | 0.33 | 0.57 | 1.62% | 1.05% | 8.4% |
| 5 | 0.23 | 0.43 | 1.10% | 0.79% | 6.3% |
| 10 | 0.20 | 0.38 | 0.92% | 0.63% | 5.0% |
| 20 | 0.25 | 0.41 | 1.04% | 0.49% | 3.9% |
| 40 | 0.33 | 0.48 | 1.20% | 0.39% | 3.1% |
| 60 | 0.37 | 0.53 | 1.29% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.40 | 0.39 | 0.37 | 0.32 | 0.42 | 0.44 | 0.41 | 0.42 | 0.43 | 0.52 | 0.38 | 0.26 | 0.28 | 0.24 | 0.16 | 0.13 | 0.15 | 0.23 | 0.21 | 0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2014 | -0.51 | 2.41 | 2.16 | 2.03 | 1.68 | 2.26 | 2.16 |
| 2015 | 0.99 | 1.05 | 0.67 | 1.31 | 0.77 | 0.45 | 0.21 |
| 2016 | 0.85 | 1.40 | 0.95 | 0.52 | -0.14 | 0.38 | 0.07 |
| 2017 | 0.53 | 0.57 | 0.38 | 0.06 | -0.19 | 0.44 | 0.29 |
| 2018 | 0.74 | -0.41 | -0.77 | 0.32 | -0.15 | 0.01 | -0.21 |
| 2019 | -1.58 | 0.24 | -0.02 | 0.20 | -0.16 | -0.36 | -0.55 |
| 2020 | 0.92 | 0.61 | 0.36 | 0.90 | 0.56 | 0.59 | 0.44 |
| 2021 | 0.88 | 0.20 | -0.16 | -0.09 | -0.64 | 0.05 | -0.22 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.57

- Top 1% of name-days: -17% of the gross P&L (49% of the absolute contributions); top 10 names: 53%.
- Returns clipped at ±30%: gross Sharpe 0.53 (return a year 2.67% against 2.86%).
- Against the market: long side 1.09% a year (Sharpe 0.39), short side 1.48% (Sharpe 0.26; positive = its names lagged the market); long share 42%. Raw: long 6.15%, short -3.29%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 26% | 0.75% | 0.26 | 0.23 |
| mid | 36% | 1.02% | 0.30 | 0.25 |
| high | 38% | 1.09% | 0.36 | 0.28 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GVA@2004-01-02 | GVA | 0.558% | 19.5% | 1903 |
| GPRE@2006-03-15 | GPRE | -0.530% | -18.5% | 1630 |
| SPN@2004-01-02 | SPN | 0.466% | 16.3% | 1147 |
| NTLS@2006-02-09 | NTLS | 0.417% | 14.6% | 142 |
| RES@2004-01-02 | RES | 0.316% | 11.0% | 1379 |
| BYD@2004-01-02 | BYD | -0.307% | -10.7% | 1903 |
| KIND@2004-01-02 |  | 0.307% | 10.7% | 1042 |
| MAT@2004-01-02 | MAT | 0.289% | 10.1% | 1903 |
| WAG@2004-01-02 | WBA | 0.258% | 9.0% | 1903 |
| TRN@2004-01-02 | TRN | -0.254% | -8.9% | 1903 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-18 | GNC@2011-04-01 | GNC | -0.18855 | 24.7% | -4.6617% | -16.3% |  |
| 2020-03-18 | CHGO@2004-01-02 | BJRI | -0.06748 | -38.2% | 2.5767% | 9.0% |  |
| 2020-03-16 | CHGO@2004-01-02 | BJRI | -0.06502 | -36.5% | 2.3745% | 8.3% |  |
| 2020-03-24 | CHGO@2004-01-02 | BJRI | -0.06323 | 35.3% | -2.2307% | -7.8% |  |
| 2019-11-07 | EXPE@2005-08-09 | EXPE | -0.07853 | -27.4% | 2.1507% | 7.5% |  |
| 2016-08-01 | SPN@2004-01-02 | SPN | -0.29106 | -7.1% | 2.0594% | 7.2% |  |
| 2016-07-25 | SPN@2004-01-02 | SPN | -0.32888 | -6.0% | 1.9841% | 6.9% |  |
| 2014-08-06 | WAG@2004-01-02 | WAG | -0.13300 | -14.3% | 1.9069% | 6.7% |  |
| 2017-10-31 | CBI@2004-01-02 | CBI | -0.13424 | -13.8% | 1.8584% | 6.5% |  |
| 2017-07-26 | KIND@2004-01-02 | KND | -0.12304 | -14.7% | 1.8127% | 6.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.46

- Top 1% of name-days: -42% of the gross P&L (50% of the absolute contributions); top 10 names: 64%.
- Returns clipped at ±30%: gross Sharpe 0.44 (return a year 2.29% against 2.41%).
- Against the market: long side 0.90% a year (Sharpe 0.32), short side 1.11% (Sharpe 0.19; positive = its names lagged the market); long share 45%. Raw: long 5.99%, short -3.58%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 33% | 0.79% | 0.25 | 0.23 |
| mid | 29% | 0.69% | 0.19 | 0.25 |
| high | 39% | 0.94% | 0.30 | 0.28 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GVA@2004-01-02 | GVA | 0.638% | 26.5% | 1895 |
| GPRE@2006-03-15 | GPRE | -0.540% | -22.4% | 1622 |
| SPN@2004-01-02 | SPN | 0.418% | 17.4% | 1139 |
| NTLS@2006-02-09 | NTLS | 0.387% | 16.1% | 138 |
| MAT@2004-01-02 | MAT | 0.355% | 14.8% | 1895 |
| BYD@2004-01-02 | BYD | -0.309% | -12.8% | 1895 |
| RES@2004-01-02 | RES | 0.305% | 12.7% | 1371 |
| KIND@2004-01-02 |  | 0.297% | 12.3% | 1034 |
| TRN@2004-01-02 | TRN | -0.281% | -11.7% | 1895 |
| EXPE@2005-08-09 | EXPE | 0.279% | 11.6% | 1895 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-18 | GNC@2011-04-01 | GNC | -0.18619 | 24.7% | -4.6034% | -19.1% |  |
| 2019-11-07 | EXPE@2005-08-09 | EXPE | -0.10408 | -27.4% | 2.8502% | 11.8% |  |
| 2020-03-19 | BYD@2004-01-02 | BYD | -0.06258 | 43.0% | -2.6899% | -11.2% |  |
| 2020-03-16 | CHGO@2004-01-02 | BJRI | -0.06850 | -36.5% | 2.5016% | 10.4% |  |
| 2020-03-18 | CHGO@2004-01-02 | BJRI | -0.06332 | -38.2% | 2.4179% | 10.1% |  |
| 2020-03-24 | CHGO@2004-01-02 | BJRI | -0.06210 | 35.3% | -2.1909% | -9.1% |  |
| 2016-07-25 | SPN@2004-01-02 | SPN | -0.34799 | -6.0% | 2.0994% | 8.7% |  |
| 2017-11-03 | CBI@2004-01-02 | CBI | -0.22285 | 9.1% | -2.0259% | -8.4% |  |
| 2017-07-26 | KIND@2004-01-02 | KND | -0.12938 | -14.7% | 1.9060% | 7.9% |  |
| 2017-10-31 | CBI@2004-01-02 | CBI | -0.13745 | -13.8% | 1.9029% | 7.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.56 | 0.36 | 0.35 |

## Trials

Trials in this window, every evaluation counted: **75,350**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
