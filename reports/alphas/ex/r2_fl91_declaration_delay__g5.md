# r2_fl91_declaration_delay__g5

FL91 dividend declaration delay: for regular payers (>= 6 dated regular declarations in the last 630 sessions, SD of year-over-year date shifts under 6 days), E = the same quarter's declaration date last year + 364 days; with no new dividend record known, -1 from the first session after E + 5 days and -2 after E + 30, ending when a record is known or 63 sessions after the flag starts; members only, others 0, sessions with no live name NaN.

Family FL, catalogue idea FL91; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.58** |
| Sharpe, gross, unsmoothed | 0.48 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.58 / 0.49 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.56 / 0.45 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -69% / 45% / -20% |
| rank IC (1 session ahead), mean | 0.0046 |
| IC information ratio, annualised | 0.67 |
| IC t-stat (Newey-West, 10 lags) | 1.96 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | -0.0023 / -0.28 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.61 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.42 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.18 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.00 |
| Sharpe, net, traded one session later | 0.17 |
| Sharpe, net of the cost model ($100M) | -0.13 |
| annual return, net of 5 bps | 0.45% |
| daily turnover | 3.4% |
| cost-model cost a year | 1.22% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.05% / 0.01% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 77% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.67.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.58 | 0.35 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.48 | 0.34 |
| residual Sharpe after momentum and reversal | 0.58 | 0.32 |
| Sharpe, gross, returns clipped at ±30% | 0.56 | 0.32 |
| rank IC x 100 | 0.46 | 0.00 |
| IC t-stat | 1.96 | 0.02 |
| P&L t-stat, gross, unsmoothed | 1.61 | 1.17 |
| Sharpe, gross, best-net half-life | 0.42 | 0.32 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.18 | 0.07 |
| best-net half-life | 40 | 10 |
| style R² | 0.20 | 0.16 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.58 | **0.58** | 0.14 | -0.07 | 0.04 |
| unsmoothed (h0) | 0.48 | 0.49 | 0.13 | -0.08 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.00 | -0.06 | 0.10 | 0.00 | 0.03 | -0.08 | 0.38 | -0.01 | 0.23 | 0.02 | -0.25 | -0.21 | -0.18 | -0.16 | 0.18 | 0.20 | 0.14 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.55 | 0.48 | -2.20% | 3.91% | 31.0% |
| 2 | 0.00 | 0.58 | 0.00% | 1.87% | 14.8% |
| 5 | 0.10 | 0.51 | 0.33% | 1.18% | 9.4% |
| 10 | 0.11 | 0.44 | 0.33% | 0.83% | 6.6% |
| 20 | 0.09 | 0.37 | 0.24% | 0.58% | 4.6% |
| 40 | 0.18 | 0.42 | 0.45% | 0.43% | 3.4% |
| 60 | 0.16 | 0.39 | 0.41% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.46 | 0.40 | 0.38 | 0.39 | 0.38 | 0.65 | 0.39 | 0.26 | 0.39 | 0.56 | 0.44 | 0.48 | 0.39 | 0.43 | 0.27 | 0.35 | 0.28 | 0.33 | 0.46 | 0.21 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -1.36 | -1.27 | -1.34 | -1.00 | -1.09 | -1.91 | -1.99 |
| 2013 | 15.18 | -0.94 | -1.11 | -1.36 | -1.50 | 0.32 | 0.17 |
| 2014 | -0.04 | 0.98 | 0.29 | 1.11 | -0.28 | 2.22 | 1.96 |
| 2015 | 1.22 | 1.40 | 0.75 | 1.58 | 0.51 | 0.46 | 0.15 |
| 2016 | 0.76 | 0.94 | 0.04 | 0.38 | -1.00 | 0.02 | -0.36 |
| 2017 | 1.16 | 0.53 | -0.10 | -0.31 | -1.67 | 0.78 | 0.54 |
| 2018 | 0.12 | 0.20 | -0.53 | 0.15 | -0.97 | -0.25 | -0.59 |
| 2019 | -1.23 | 0.27 | -0.33 | 0.49 | -0.60 | -0.22 | -0.51 |
| 2020 | 0.52 | 1.34 | 0.85 | 1.26 | 0.38 | 0.77 | 0.56 |
| 2021 | 0.87 | 0.11 | -0.61 | 0.26 | -1.00 | 0.07 | -0.28 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.58

- Top 1% of name-days: -69% of the gross P&L (45% of the absolute contributions); top 10 names: -20%.
- Returns clipped at ±30%: gross Sharpe 0.56 (return a year 1.97% against 2.07%).
- Against the market: long side 0.88% a year (Sharpe 0.39), short side 0.99% (Sharpe 0.22; positive = its names lagged the market); long share 47%. Raw: long 6.01%, short -3.95%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 43% | 0.89% | 0.42 | 0.23 |
| mid | 22% | 0.46% | 0.18 | 0.25 |
| high | 34% | 0.71% | 0.35 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GPRE@2006-03-15 | GPRE | -0.305% | -14.8% | 1668 |
| GVA@2004-01-02 | GVA | 0.228% | 11.0% | 1946 |
| MXIM@2004-01-02 |  | -0.198% | -9.6% | 1862 |
| NTLS@2006-02-09 | NTLS | 0.190% | 9.2% | 184 |
| GNC@2011-04-01 | GNC | -0.166% | -8.0% | 939 |
| TRN@2004-01-02 | TRN | -0.163% | -7.9% | 1946 |
| CWH@2016-10-07 | CWH | -0.160% | -7.8% | 1070 |
| RES@2004-01-02 | RES | 0.156% | 7.5% | 1422 |
| CMTL@2004-01-02 | CMTL | 0.153% | 7.4% | 1946 |
| GES@2004-01-02 | GES | -0.152% | -7.4% | 1946 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-18 | GNC@2011-04-01 | GNC | -0.10443 | 24.7% | -2.5818% | -12.5% |  |
| 2020-03-19 | BYD@2004-01-02 | BYD | -0.04768 | 43.0% | -2.0496% | -9.9% |  |
| 2014-03-19 | DK@2006-05-04 | DK | -0.29196 | -6.9% | 2.0075% | 9.7% |  |
| 2020-03-18 | CHGO@2004-01-02 | BJRI | -0.04938 | -38.2% | 1.8857% | 9.1% |  |
| 2020-03-24 | CHGO@2004-01-02 | BJRI | -0.05188 | 35.3% | -1.8305% | -8.9% |  |
| 2020-03-16 | CHGO@2004-01-02 | BJRI | -0.04958 | -36.5% | 1.8107% | 8.8% |  |
| 2019-10-09 | RES@2004-01-02 | RES | -0.13406 | -9.8% | 1.3199% | 6.4% |  |
| 2020-03-18 | BYD@2004-01-02 | BYD | -0.04445 | -29.6% | 1.3138% | 6.4% |  |
| 2020-03-19 | CHGO@2004-01-02 | BJRI | -0.05158 | 25.4% | -1.3092% | -6.3% |  |
| 2020-03-19 | GVA@2004-01-02 | GVA | -0.04770 | 27.1% | -1.2936% | -6.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.48

- Top 1% of name-days: -104% of the gross P&L (49% of the absolute contributions); top 10 names: 1%.
- Returns clipped at ±30%: gross Sharpe 0.45 (return a year 1.79% against 1.89%).
- Against the market: long side 0.89% a year (Sharpe 0.38), short side 0.82% (Sharpe 0.17; positive = its names lagged the market); long share 52%. Raw: long 6.15%, short -4.26%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 43% | 0.82% | 0.32 | 0.23 |
| mid | 29% | 0.56% | 0.20 | 0.25 |
| high | 28% | 0.52% | 0.23 | 0.29 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CMTL@2004-01-02 | CMTL | 0.333% | 17.6% | 1926 |
| GPRE@2006-03-15 | GPRE | -0.306% | -16.1% | 1652 |
| GVA@2004-01-02 | GVA | 0.295% | 15.6% | 1926 |
| MXIM@2004-01-02 |  | -0.240% | -12.7% | 1842 |
| TRN@2004-01-02 | TRN | -0.219% | -11.6% | 1926 |
| GES@2004-01-02 | GES | -0.194% | -10.2% | 1926 |
| WGO@2004-01-02 | WGO | 0.179% | 9.5% | 1923 |
| HCSG@2004-01-02 | HCSG | 0.179% | 9.5% | 1926 |
| CWH@2016-10-07 | CWH | -0.177% | -9.3% | 1070 |
| NTLS@2006-02-09 | NTLS | 0.170% | 9.0% | 164 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | BYD@2004-01-02 | BYD | -0.05491 | 43.0% | -2.3602% | -12.5% |  |
| 2020-03-16 | CHGO@2004-01-02 | BJRI | -0.05382 | -36.5% | 1.9657% | 10.4% |  |
| 2017-04-18 | GNC@2011-04-01 | GNC | -0.07689 | 24.7% | -1.9010% | -10.0% |  |
| 2020-03-24 | CHGO@2004-01-02 | BJRI | -0.05114 | 35.3% | -1.8042% | -9.5% |  |
| 2020-03-18 | ANK@2004-01-02 | ATNI | -0.04361 | -38.6% | 1.6846% | 8.9% |  |
| 2016-08-05 | CPSI@2004-01-02 | CPSI | -0.05647 | -29.7% | 1.6798% | 8.9% |  |
| 2020-03-18 | CHGO@2004-01-02 | BJRI | -0.04360 | -38.2% | 1.6649% | 8.8% |  |
| 2020-03-16 | BYD@2004-01-02 | BYD | -0.05305 | -29.3% | 1.5561% | 8.2% |  |
| 2019-01-17 | SIG@2004-11-16 | SIG | -0.06285 | -24.7% | 1.5506% | 8.2% |  |
| 2020-03-19 | CHGO@2004-01-02 | BJRI | -0.05587 | 25.4% | -1.4181% | -7.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.71 | 0.37 | 0.31 |

## Trials

Trials in this window, every evaluation counted: **75,294**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
