# r2_fq89_believable_earnings_composite__ctrl_tax

Control (component, FQ67a minimal): 3 years of cash taxes grossed up at the statutory rate over 3 years of pretax income, clipped to [0, 2]; ex-financials.

Family FU-Q, catalogue idea FQ89; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **-0.41** |
| Sharpe, gross, unsmoothed | -0.45 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | -0.31 / -0.38 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | -0.46 / -0.52 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -11% / 15% / 70% |
| rank IC (1 session ahead), mean | -0.0019 |
| IC information ratio, annualised | -0.74 |
| IC t-stat (Newey-West, 10 lags) | -2.40 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 4% |
| event IC (scored names only), mean / t-stat | -0.0025 / -2.92 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.47 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | -0.41 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.80 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.80 |
| Sharpe, net, traded one session later | -0.76 |
| Sharpe, net of the cost model ($100M) | -1.25 |
| annual return, net of 5 bps | -1.20% |
| daily turnover | 2.6% |
| cost-model cost a year | 1.01% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.15% / -0.48% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 51% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.41 | -0.19 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | -0.45 | -0.22 |
| residual Sharpe after momentum and reversal | -0.31 | -0.14 |
| Sharpe, gross, returns clipped at ±30% | -0.46 | -0.23 |
| rank IC x 100 | -0.19 | -0.18 |
| IC t-stat | -2.40 | -1.90 |
| P&L t-stat, gross, unsmoothed | -1.47 | -0.73 |
| Sharpe, gross, best-net half-life | -0.41 | -0.19 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.80 | -0.50 |
| best-net half-life | 5 | 5 |
| style R² | 0.18 | 0.32 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | -0.41 | **-0.31** | -0.09 | -0.01 | 0.07 |
| unsmoothed (h0) | -0.45 | -0.38 | -0.09 | 0.01 | 0.07 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | 0.04 | -0.20 | -0.07 | 0.03 | -0.13 | -0.26 | 0.01 | -0.29 | 0.01 | 0.16 | 0.20 | 0.15 | 0.17 | -0.23 | 0.18 | -0.73 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.85 | -0.45 | -1.31% | 0.37% | 3.0% |
| 2 | -0.83 | -0.45 | -1.26% | 0.34% | 2.7% |
| 5 | -0.80 | -0.41 | -1.20% | 0.32% | 2.6% |
| 10 | -0.92 | -0.54 | -1.38% | 0.32% | 2.5% |
| 20 | -0.88 | -0.51 | -1.32% | 0.30% | 2.4% |
| 40 | -0.82 | -0.46 | -1.20% | 0.27% | 2.1% |
| 60 | -0.91 | -0.55 | -1.32% | 0.27% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.19 | -0.19 | -0.19 | -0.18 | -0.18 | -0.18 | -0.18 | -0.18 | -0.19 | -0.18 | -0.19 | -0.19 | -0.18 | -0.17 | -0.17 | -0.17 | -0.19 | -0.19 | -0.19 | -0.20 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.05 | -0.55 | -1.01 | -0.56 | -1.05 | -0.55 | -1.01 |
| 2013 | 0.10 | 0.22 | -0.21 | 0.23 | -0.25 | 0.22 | -0.21 |
| 2014 | -0.08 | 0.76 | 0.30 | 0.65 | 0.15 | 0.76 | 0.30 |
| 2015 | -0.08 | -1.34 | -1.77 | -1.40 | -1.86 | -1.34 | -1.77 |
| 2016 | -0.35 | -0.54 | -0.91 | -0.69 | -1.08 | -0.54 | -0.91 |
| 2017 | -0.36 | -0.77 | -1.13 | -0.80 | -1.17 | -0.77 | -1.13 |
| 2018 | -0.15 | -0.18 | -0.58 | -0.18 | -0.61 | -0.18 | -0.58 |
| 2019 | -0.00 | 0.92 | 0.44 | 0.87 | 0.36 | 0.92 | 0.44 |
| 2020 | -0.55 | -1.01 | -1.35 | -0.95 | -1.30 | -1.01 | -1.35 |
| 2021 | -0.48 | -1.10 | -1.41 | -1.17 | -1.52 | -1.10 | -1.41 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe -0.41

- Top 1% of name-days: -11% of the gross P&L (15% of the absolute contributions); top 10 names: 70%.
- Returns clipped at ±30%: gross Sharpe -0.46 (return a year -0.69% against -0.62%).
- Against the market: long side -0.15% a year (Sharpe -0.10), short side -0.48% (Sharpe -0.33; positive = its names lagged the market); long share 24%. Raw: long 7.73%, short -8.35%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 3% | -0.02% | -0.02 | 0.32 |
| mid | 26% | -0.16% | -0.16 | 0.32 |
| high | 71% | -0.44% | -0.49 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVDA@2004-01-02 | NVDA | -0.097% | 15.6% | 2387 |
| LRCX@2004-01-02 | LRCX | -0.081% | 13.0% | 2517 |
| THO@2004-01-02 | THO | 0.075% | -12.0% | 2517 |
| BOOT@2014-10-30 | BOOT | -0.072% | 11.6% | 1339 |
| APA@2004-01-02 | APA | -0.068% | 11.0% | 944 |
| LOGI@2004-01-02 | LOGI | -0.065% | 10.4% | 1776 |
| FN@2010-06-25 | FN | -0.063% | 10.2% | 2350 |
| SCHN@2004-01-02 | SCHN | -0.063% | 10.2% | 1222 |
| HEES@2006-01-31 | HEES | -0.063% | 10.1% | 2288 |
| QRVO@2015-01-02 | QRVO | 0.062% | -10.0% | 1407 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | GES@2004-01-02 | GES | 0.00530 | 124.5% | 0.6594% | -10.6% |  |
| 2020-04-06 | PLCE@2004-01-02 | PLCE | -0.01164 | 33.9% | -0.3942% | 6.4% |  |
| 2020-03-09 | APA@2004-01-02 | APA | 0.00684 | -53.9% | -0.3684% | 5.9% |  |
| 2020-03-12 | ZAGG@2009-11-10 | ZAGG | -0.00671 | -54.4% | 0.3650% | -5.9% |  |
| 2020-03-19 | DSW@2005-06-29 | DBI | 0.00414 | 85.2% | 0.3530% | -5.7% |  |
| 2020-03-18 | PLCE@2004-01-02 | PLCE | -0.01153 | -28.1% | 0.3245% | -5.2% |  |
| 2020-03-17 | PLCE@2004-01-02 | PLCE | -0.00999 | -29.1% | 0.2910% | -4.7% |  |
| 2020-03-19 | CAP@2007-05-16 | CAI | -0.00985 | 28.0% | -0.2762% | 4.5% |  |
| 2020-03-19 | PLCE@2004-01-02 | PLCE | -0.01195 | 22.6% | -0.2703% | 4.4% |  |
| 2020-03-24 | PLCE@2004-01-02 | PLCE | -0.01177 | 21.0% | -0.2477% | 4.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.45

- Top 1% of name-days: 4% of the gross P&L (15% of the absolute contributions); top 10 names: 50%.
- Returns clipped at ±30%: gross Sharpe -0.52 (return a year -0.78% against -0.69%).
- Against the market: long side -0.17% a year (Sharpe -0.11), short side -0.53% (Sharpe -0.37; positive = its names lagged the market); long share 24%. Raw: long 7.71%, short -8.40%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -4% | 0.03% | 0.03 | 0.32 |
| mid | 49% | -0.33% | -0.31 | 0.32 |
| high | 55% | -0.38% | -0.39 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GCO@2004-01-02 | GCO | -0.111% | 16.2% | 2171 |
| NVDA@2004-01-02 | NVDA | -0.092% | 13.3% | 2377 |
| LRCX@2004-01-02 | LRCX | -0.077% | 11.2% | 2517 |
| HEES@2006-01-31 | HEES | -0.076% | 11.0% | 2268 |
| AES@2004-01-02 | AES | 0.073% | -10.7% | 2421 |
| BOOT@2014-10-30 | BOOT | -0.073% | 10.6% | 1319 |
| ZAGG@2009-11-10 | ZAGG | 0.071% | -10.4% | 584 |
| CONN@2004-01-02 | CONN | 0.068% | -9.9% | 1579 |
| LOGI@2004-01-02 | LOGI | -0.064% | 9.3% | 1766 |
| SCHN@2004-01-02 | SCHN | -0.063% | 9.2% | 1202 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | GES@2004-01-02 | GES | 0.00553 | 124.5% | 0.6888% | -10.0% |  |
| 2020-03-12 | ZAGG@2009-11-10 | ZAGG | -0.01037 | -54.4% | 0.5642% | -8.2% |  |
| 2020-03-19 | DSW@2005-06-29 | DBI | 0.00542 | 85.2% | 0.4615% | -6.7% |  |
| 2020-03-18 | PLCE@2004-01-02 | PLCE | -0.01377 | -28.1% | 0.3872% | -5.6% |  |
| 2020-03-17 | PLCE@2004-01-02 | PLCE | -0.01285 | -29.1% | 0.3743% | -5.5% |  |
| 2020-04-06 | PLCE@2004-01-02 | PLCE | -0.01097 | 33.9% | -0.3713% | 5.4% |  |
| 2020-03-19 | PLCE@2004-01-02 | PLCE | -0.01243 | 22.6% | -0.2810% | 4.1% |  |
| 2020-03-16 | PLCE@2004-01-02 | PLCE | -0.01158 | -23.6% | 0.2739% | -4.0% |  |
| 2020-03-24 | PLCE@2004-01-02 | PLCE | -0.01228 | 21.0% | -0.2584% | 3.8% |  |
| 2020-03-19 | ARWR@2004-09-03 | ARWR | -0.00929 | 26.5% | -0.2458% | 3.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.16 | -0.15 | -0.28 |

## Trials

Trials in this window, every evaluation counted: **89,035**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
