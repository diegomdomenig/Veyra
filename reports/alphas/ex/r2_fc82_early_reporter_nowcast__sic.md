# r2_fc82_early_reporter_nowcast__sic

N = market-cap weighted (previous close) mean clipped revenue_sue of the other universe members with the same 2-digit SIC whose latest released quarter ends within 45 days of the firm's expected period end (at least 3); while the firm waits for its own release of that quarter (at most 10 sessions after its expected release date); other names neutral; no position on sessions with fewer than 30 live names (FC82 c).

Family FU-C, catalogue idea FC82; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.29** |
| Sharpe, gross, unsmoothed | -0.24 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.22 / -0.35 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.28 / -0.25 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 201% / 45% / 105% |
| rank IC (1 session ahead), mean | -0.0016 |
| IC information ratio, annualised | -0.54 |
| IC t-stat (Newey-West, 10 lags) | -1.68 |
| years with positive IC | 10% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0012 / -0.51 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.83 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.29 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.04 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.04 |
| Sharpe, net, traded one session later | 0.02 |
| Sharpe, net of the cost model ($100M) | -0.84 |
| annual return, net of 5 bps | -0.21% |
| daily turnover | 10.6% |
| cost-model cost a year | 5.14% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.23% / -0.88% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.29 | 0.30 |
| best-gross half-life | 10 | 10 |
| Sharpe, gross, unsmoothed | -0.24 | -0.11 |
| residual Sharpe after momentum and reversal | 0.22 | 0.27 |
| Sharpe, gross, returns clipped at ±30% | 0.28 | 0.30 |
| rank IC x 100 | -0.16 | -0.17 |
| IC t-stat | -1.68 | -1.51 |
| P&L t-stat, gross, unsmoothed | -0.83 | -0.38 |
| Sharpe, gross, best-net half-life | 0.29 | 0.30 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.04 | 0.04 |
| best-net half-life | 10 | 10 |
| style R² | 0.01 | 0.03 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.29 | **0.22** | 0.07 | 0.07 | 0.01 |
| unsmoothed (h0) | -0.24 | -0.35 | 0.10 | 0.34 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.00 | -0.02 | 0.02 | 0.03 | -0.02 | -0.01 | 0.05 | -0.05 | 0.09 | 0.00 | -0.05 | -0.03 | -0.02 | -0.02 | 0.04 | 0.01 | -0.11 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.84 | -0.24 | -8.50% | 5.88% | 46.7% |
| 2 | -0.32 | 0.12 | -2.50% | 3.18% | 25.3% |
| 5 | -0.15 | 0.23 | -0.88% | 2.00% | 15.9% |
| 10 | -0.04 | 0.29 | -0.21% | 1.33% | 10.6% |
| 20 | -0.06 | 0.23 | -0.24% | 0.89% | 7.1% |
| 40 | -0.17 | 0.08 | -0.58% | 0.63% | 5.0% |
| 60 | -0.25 | -0.02 | -0.86% | 0.54% | 4.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.16 | -0.13 | -0.10 | 0.01 | -0.07 | -0.08 | -0.10 | -0.10 | -0.14 | -0.09 | -0.21 | -0.21 | -0.16 | -0.05 | -0.11 | -0.03 | -0.01 | 0.06 | 0.01 | -0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.20 | 0.13 | -0.25 | -0.87 | -1.55 | 0.13 | -0.25 |
| 2013 | -0.35 | 0.84 | 0.46 | 0.21 | -0.60 | 0.84 | 0.46 |
| 2014 | -0.45 | 1.59 | 1.24 | 0.97 | 0.27 | 1.59 | 1.24 |
| 2015 | -0.18 | 1.41 | 1.10 | 0.22 | -0.36 | 1.41 | 1.10 |
| 2016 | -0.25 | -1.27 | -1.66 | -1.40 | -2.20 | -1.27 | -1.66 |
| 2017 | -0.03 | -0.46 | -0.80 | -0.47 | -1.16 | -0.46 | -0.80 |
| 2018 | -0.32 | -0.10 | -0.45 | -0.74 | -1.27 | -0.10 | -0.45 |
| 2019 | -0.01 | 0.58 | 0.19 | 1.02 | 0.36 | 0.58 | 0.19 |
| 2020 | -0.52 | 0.01 | -0.27 | -1.41 | -1.84 | 0.01 | -0.27 |
| 2021 | 0.75 | 0.10 | -0.17 | 0.43 | -0.10 | 0.10 | -0.17 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.29

- Top 1% of name-days: 201% of the gross P&L (45% of the absolute contributions); top 10 names: 105%.
- Returns clipped at ±30%: gross Sharpe 0.28 (return a year 1.33% against 1.37%).
- Against the market: long side 2.23% a year (Sharpe 0.55), short side -0.88% (Sharpe -0.22; positive = its names lagged the market); long share 166%. Raw: long 10.12%, short -8.74%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 111% | 1.52% | 0.46 | 0.36 |
| mid | -39% | -0.53% | -0.21 | 0.31 |
| high | 28% | 0.39% | 0.15 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FCEL@2004-01-02 | FCEL | -0.612% | -44.6% | 273 |
| GPN@2004-01-02 | GPN | 0.524% | 38.2% | 2517 |
| HELE@2004-01-02 | HELE | 0.438% | 31.9% | 2517 |
| PRGS@2004-01-02 | PRGS | 0.425% | 31.0% | 2517 |
| CMTL@2004-01-02 | CMTL | 0.304% | 22.1% | 2517 |
| RAVN@2004-01-02 |  | 0.284% | 20.7% | 2496 |
| CAMP@2004-01-02 | CAMP | 0.282% | 20.5% | 1593 |
| SFIX@2017-11-17 | SFIX | 0.281% | 20.5% | 796 |
| AVGO@2009-08-06 | AVGO | -0.264% | -19.2% | 2517 |
| APOL@2004-01-02 |  | -0.228% | -16.6% | 1298 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-07 | FCEL@2004-01-02 | FCEL | -0.10016 | 21.9% | -2.1904% | -16.0% |  |
| 2019-09-30 | THO@2004-01-02 | THO | -0.12755 | 15.8% | -2.0128% | -14.7% |  |
| 2015-09-29 | CMTL@2004-01-02 | CMTL | -0.10203 | -18.8% | 1.9145% | 14.0% |  |
| 2020-12-23 | FCEL@2004-01-02 | FCEL | -0.06966 | 24.9% | -1.7342% | -12.7% |  |
| 2021-01-12 | FCEL@2004-01-02 | FCEL | -0.08256 | 21.0% | -1.7298% | -12.6% |  |
| 2014-07-09 | AVAV@2007-01-23 | AVAV | -0.12329 | 13.2% | -1.6287% | -11.9% |  |
| 2018-07-19 | RECN@2004-01-02 | RECN | 0.09138 | -17.2% | -1.5719% | -11.5% |  |
| 2019-01-04 | RECN@2004-01-02 | RECN | 0.09404 | 15.8% | 1.4866% | 10.9% |  |
| 2021-10-05 | CMTL@2004-01-02 | CMTL | -0.12911 | -10.8% | 1.3990% | 10.2% |  |
| 2021-10-13 | SGH@2017-05-24 | SGH | 0.07626 | 18.1% | 1.3769% | 10.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.24

- Top 1% of name-days: 12% of the gross P&L (42% of the absolute contributions); top 10 names: 12%.
- Returns clipped at ±30%: gross Sharpe -0.25 (return a year -2.48% against -2.37%).
- Against the market: long side -0.39% a year (Sharpe -0.05), short side -1.99% (Sharpe -0.26; positive = its names lagged the market); long share 17%. Raw: long 7.46%, short -9.83%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -7% | 0.15% | 0.02 | 0.38 |
| mid | 118% | -2.80% | -0.50 | 0.31 |
| high | -11% | 0.27% | 0.05 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RAD@2004-01-02 | RAD | -1.401% | 59.0% | 448 |
| RECN@2004-01-02 | RGP | -0.947% | 39.9% | 1131 |
| SGH@2017-05-24 | SGH | 0.886% | -37.3% | 424 |
| CMTL@2004-01-02 | CMTL | 0.805% | -33.9% | 1543 |
| CAMP@2004-01-02 | CAMP | 0.743% | -31.3% | 784 |
| HELE@2004-01-02 | HELE | 0.602% | -25.4% | 1526 |
| AYI@2004-01-02 | AYI | -0.516% | 21.7% | 1207 |
| PRGS@2004-01-02 | PRGS | 0.491% | -20.7% | 1056 |
| FCEL@2004-01-02 | FCEL | -0.489% | 20.6% | 187 |
| AVGO@2009-08-06 | AVGO | -0.467% | 19.7% | 1258 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-12-11 | FNSR@2004-01-02 | FNSR | -0.24654 | 22.3% | -5.4858% | 23.1% |  |
| 2021-07-13 | SLP@2004-03-17 | SLP | 0.29309 | -17.5% | -5.1429% | 21.7% |  |
| 2020-12-08 | SFIX@2017-11-17 | SFIX | 0.09615 | 39.2% | 3.7730% | -15.9% |  |
| 2020-03-18 | ACMR@2017-11-03 | ACMR | 0.12942 | -28.2% | -3.6476% | 15.4% |  |
| 2017-03-15 | NPTN@2011-02-02 | NPTN | -0.19833 | 18.2% | -3.6083% | 15.2% |  |
| 2020-03-19 | ACMR@2017-11-03 | ACMR | 0.17898 | 18.8% | 3.3720% | -14.2% |  |
| 2014-06-13 | FNSR@2004-01-02 | FNSR | -0.15348 | -21.9% | 3.3674% | -14.2% |  |
| 2018-03-21 | DXPE@2004-01-02 | DXPE | 0.14977 | 21.9% | 3.2734% | -13.8% |  |
| 2020-09-23 | SFIX@2017-11-17 | SFIX | 0.20570 | -15.5% | -3.1923% | 13.5% |  |
| 2018-07-19 | RECN@2004-01-02 | RECN | 0.17778 | -17.2% | -3.0580% | 12.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.22 | -0.29 | 0.07 |

## Trials

Trials in this window, every evaluation counted: **89,693**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
