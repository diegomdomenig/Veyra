# r2_fl91_declaration_delay

FL91 dividend declaration delay: for regular payers (>= 6 dated regular declarations in the last 630 sessions, SD of year-over-year date shifts under 6 days), E = the same quarter's declaration date last year + 364 days; with no new dividend record known, -1 from the first session after E + 7 days and -2 after E + 30, ending when a record is known or 63 sessions after the flag starts; members only, others 0, sessions with no live name NaN.

Family FL, catalogue idea FL91; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.61** |
| Sharpe, gross, unsmoothed | 0.58 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.60 / 0.60 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.57 / 0.56 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -27% / 48% / -3% |
| rank IC (1 session ahead), mean | 0.0048 |
| IC information ratio, annualised | 0.69 |
| IC t-stat (Newey-West, 10 lags) | 2.04 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | 0.0001 / 0.01 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.10 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.52 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.33 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.24 |
| Sharpe, net, traded one session later | 0.30 |
| Sharpe, net of the cost model ($100M) | 0.08 |
| annual return, net of 5 bps | 0.92% |
| daily turnover | 2.7% |
| cost-model cost a year | 1.03% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.11% / 0.31% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 76% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.46.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.61 | 0.46 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.58 | 0.45 |
| residual Sharpe after momentum and reversal | 0.60 | 0.42 |
| Sharpe, gross, returns clipped at ±30% | 0.57 | 0.42 |
| rank IC x 100 | 0.48 | -0.06 |
| IC t-stat | 2.04 | -0.33 |
| P&L t-stat, gross, unsmoothed | 2.10 | 1.64 |
| Sharpe, gross, best-net half-life | 0.52 | 0.46 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.33 | 0.16 |
| best-net half-life | 60 | 2 |
| style R² | 0.18 | 0.09 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.61 | **0.60** | 0.13 | -0.05 | 0.02 |
| unsmoothed (h0) | 0.58 | 0.60 | 0.10 | -0.08 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.08 | 0.08 | -0.02 | 0.05 | -0.10 | 0.36 | 0.01 | 0.21 | 0.03 | -0.22 | -0.19 | -0.15 | -0.14 | 0.17 | 0.18 | 0.32 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.03 | 0.58 | -0.15% | 2.52% | 20.0% |
| 2 | 0.24 | 0.61 | 1.02% | 1.33% | 10.6% |
| 5 | 0.24 | 0.51 | 0.97% | 0.92% | 7.3% |
| 10 | 0.20 | 0.43 | 0.75% | 0.68% | 5.4% |
| 20 | 0.21 | 0.42 | 0.70% | 0.50% | 4.0% |
| 40 | 0.27 | 0.47 | 0.81% | 0.38% | 3.0% |
| 60 | 0.33 | 0.52 | 0.92% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.48 | 0.27 | 0.27 | 0.29 | 0.41 | 0.30 | 0.30 | 0.40 | 0.50 | 0.53 | 0.45 | 0.34 | 0.38 | 0.47 | 0.43 | 0.31 | 0.40 | 0.25 | 0.26 | 0.14 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2014 | 0.39 | 1.82 | 1.35 | 1.06 | 0.31 | 2.31 | 2.16 |
| 2015 | 0.71 | 1.26 | 0.80 | 1.45 | 0.69 | 0.47 | 0.20 |
| 2016 | 0.71 | 1.46 | 0.90 | 0.97 | 0.13 | 0.20 | -0.13 |
| 2017 | 1.29 | 0.42 | 0.08 | 0.37 | -0.29 | 0.55 | 0.36 |
| 2018 | 0.51 | 0.03 | -0.47 | 0.37 | -0.43 | -0.03 | -0.30 |
| 2019 | -1.52 | 0.13 | -0.24 | 0.47 | -0.16 | -0.32 | -0.55 |
| 2020 | 0.62 | 1.21 | 0.88 | 0.88 | 0.36 | 0.65 | 0.48 |
| 2021 | 1.08 | -0.11 | -0.59 | 0.13 | -0.70 | -0.03 | -0.33 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.61

- Top 1% of name-days: -27% of the gross P&L (48% of the absolute contributions); top 10 names: -3%.
- Returns clipped at ±30%: gross Sharpe 0.57 (return a year 2.40% against 2.54%).
- Against the market: long side 0.82% a year (Sharpe 0.33), short side 1.45% (Sharpe 0.29; positive = its names lagged the market); long share 36%. Raw: long 6.10%, short -3.55%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 39% | 1.00% | 0.38 | 0.23 |
| mid | 28% | 0.70% | 0.23 | 0.25 |
| high | 33% | 0.84% | 0.36 | 0.28 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GPRE@2006-03-15 | GPRE | -0.429% | -16.9% | 1642 |
| GVA@2004-01-02 | GVA | 0.342% | 13.5% | 1915 |
| NTLS@2006-02-09 | NTLS | 0.262% | 10.3% | 153 |
| RES@2004-01-02 | RES | 0.239% | 9.4% | 1391 |
| DK@2006-05-04 | DK | -0.228% | -9.0% | 1915 |
| TRN@2004-01-02 | TRN | -0.221% | -8.7% | 1915 |
| CWH@2016-10-07 | CWH | -0.213% | -8.4% | 1070 |
| MAT@2004-01-02 | MAT | 0.201% | 7.9% | 1915 |
| SSW@2005-08-09 | ATCO | -0.200% | -7.9% | 1915 |
| NAT@2004-01-02 | NAT | 0.182% | 7.2% | 825 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-18 | GNC@2011-04-01 | GNC | -0.15219 | 24.7% | -3.7628% | -14.8% |  |
| 2020-03-19 | BYD@2004-01-02 | BYD | -0.05406 | 43.0% | -2.3236% | -9.1% |  |
| 2020-03-18 | CHGO@2004-01-02 | BJRI | -0.05853 | -38.2% | 2.2348% | 8.8% |  |
| 2020-03-16 | CHGO@2004-01-02 | BJRI | -0.05850 | -36.5% | 2.1363% | 8.4% |  |
| 2020-03-24 | CHGO@2004-01-02 | BJRI | -0.06006 | 35.3% | -2.1191% | -8.3% |  |
| 2016-08-05 | CPSI@2004-01-02 | CPSI | -0.05875 | -29.7% | 1.7474% | 6.9% |  |
| 2020-03-19 | CHGO@2004-01-02 | BJRI | -0.06003 | 25.4% | -1.5236% | -6.0% |  |
| 2020-03-19 | GVA@2004-01-02 | GVA | -0.05559 | 27.1% | -1.5076% | -5.9% |  |
| 2020-03-18 | BYD@2004-01-02 | BYD | -0.05069 | -29.6% | 1.4983% | 5.9% |  |
| 2017-04-10 | GNC@2011-04-01 | GNC | -0.18953 | 7.5% | -1.4251% | -5.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.58

- Top 1% of name-days: -33% of the gross P&L (49% of the absolute contributions); top 10 names: -32%.
- Returns clipped at ±30%: gross Sharpe 0.56 (return a year 2.47% against 2.56%).
- Against the market: long side 1.07% a year (Sharpe 0.41), short side 1.24% (Sharpe 0.24; positive = its names lagged the market); long share 46%. Raw: long 6.41%, short -3.84%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 50% | 1.27% | 0.44 | 0.23 |
| mid | 25% | 0.64% | 0.21 | 0.25 |
| high | 25% | 0.65% | 0.27 | 0.28 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GPRE@2006-03-15 | GPRE | -0.391% | -15.3% | 1640 |
| GVA@2004-01-02 | GVA | 0.383% | 15.0% | 1913 |
| TRN@2004-01-02 | TRN | -0.257% | -10.0% | 1913 |
| RES@2004-01-02 | RES | 0.254% | 9.9% | 1389 |
| CWH@2016-10-07 | CWH | -0.241% | -9.4% | 1070 |
| DK@2006-05-04 | DK | -0.204% | -8.0% | 1913 |
| MXIM@2004-01-02 |  | -0.201% | -7.8% | 1829 |
| NTLS@2006-02-09 | NTLS | 0.195% | 7.6% | 151 |
| SSW@2005-08-09 | ATCO | -0.194% | -7.6% | 1913 |
| SIG@2004-11-16 | SIG | -0.177% | -6.9% | 1913 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-18 | GNC@2011-04-01 | GNC | -0.12335 | 24.7% | -3.0497% | -11.9% |  |
| 2020-03-19 | BYD@2004-01-02 | BYD | -0.06258 | 43.0% | -2.6899% | -10.5% |  |
| 2016-08-05 | CPSI@2004-01-02 | CPSI | -0.07741 | -29.7% | 2.3024% | 9.0% |  |
| 2020-03-16 | CHGO@2004-01-02 | BJRI | -0.06054 | -36.5% | 2.2108% | 8.6% |  |
| 2020-03-24 | CHGO@2004-01-02 | BJRI | -0.06210 | 35.3% | -2.1909% | -8.6% |  |
| 2020-03-18 | CHGO@2004-01-02 | BJRI | -0.05587 | -38.2% | 2.1336% | 8.3% |  |
| 2020-03-16 | BYD@2004-01-02 | BYD | -0.05964 | -29.3% | 1.7495% | 6.8% |  |
| 2020-03-18 | BYD@2004-01-02 | BYD | -0.05502 | -29.6% | 1.6264% | 6.4% |  |
| 2020-03-19 | CHGO@2004-01-02 | BJRI | -0.06367 | 25.4% | -1.6161% | -6.3% |  |
| 2020-03-19 | GVA@2004-01-02 | GVA | -0.05866 | 27.1% | -1.5908% | -6.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.62 | 0.32 | 0.29 |

## Trials

Trials in this window, every evaluation counted: **75,252**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
