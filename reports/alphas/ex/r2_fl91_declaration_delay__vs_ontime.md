# r2_fl91_declaration_delay__vs_ontime

FL91 late against on-time (gated, post hoc): among regular payers in the 63 sessions from E + 7 days (E as in the main), -1 while no new dividend record is known, 0 for those whose record came; names outside the window neutral; members only.

Family FL, catalogue idea FL91; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.58** |
| Sharpe, gross, unsmoothed | 0.57 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.63 / 0.64 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.58 / 0.58 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -32% / 43% / -9% |
| rank IC (1 session ahead), mean | 0.0020 |
| IC information ratio, annualised | 0.51 |
| IC t-stat (Newey-West, 10 lags) | 1.51 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | -0.0101 / -1.00 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.01 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.41 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.21 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.18 |
| Sharpe, net, traded one session later | 0.20 |
| Sharpe, net of the cost model ($100M) | -0.03 |
| annual return, net of 5 bps | 0.55% |
| daily turnover | 2.8% |
| cost-model cost a year | 0.99% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.69% / 0.34% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 76% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.48.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.58 | 0.41 |
| best-gross half-life | 2 | 0 |
| Sharpe, gross, unsmoothed | 0.57 | 0.41 |
| residual Sharpe after momentum and reversal | 0.63 | 0.45 |
| Sharpe, gross, returns clipped at ±30% | 0.58 | 0.42 |
| rank IC x 100 | 0.20 | 0.12 |
| IC t-stat | 1.51 | 0.73 |
| P&L t-stat, gross, unsmoothed | 2.01 | 1.49 |
| Sharpe, gross, best-net half-life | 0.41 | 0.38 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.21 | 0.08 |
| best-net half-life | 60 | 2 |
| style R² | 0.08 | 0.07 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.58 | **0.63** | 0.03 | -0.08 | 0.01 |
| unsmoothed (h0) | 0.57 | 0.64 | 0.01 | -0.11 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | -0.05 | -0.05 | -0.03 | 0.06 | -0.20 | 0.16 | 0.05 | 0.07 | 0.02 | -0.01 | -0.07 | -0.01 | -0.05 | 0.00 | 0.08 | 0.25 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.10 | 0.57 | -0.42% | 2.65% | 21.0% |
| 2 | 0.18 | 0.58 | 0.74% | 1.40% | 11.1% |
| 5 | 0.17 | 0.47 | 0.63% | 0.96% | 7.6% |
| 10 | 0.12 | 0.37 | 0.41% | 0.70% | 5.6% |
| 20 | 0.10 | 0.33 | 0.33% | 0.52% | 4.1% |
| 40 | 0.15 | 0.35 | 0.41% | 0.40% | 3.1% |
| 60 | 0.21 | 0.41 | 0.55% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.20 | 0.04 | 0.08 | 0.10 | 0.08 | 0.03 | 0.11 | 0.10 | 0.19 | 0.15 | 0.21 | 0.15 | 0.21 | 0.23 | 0.19 | 0.12 | 0.12 | 0.06 | 0.08 | -0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2014 | -0.01 | 1.41 | 0.88 | 1.04 | 0.13 | 1.77 | 1.61 |
| 2015 | 0.29 | 1.28 | 0.75 | 1.33 | 0.45 | 0.56 | 0.26 |
| 2016 | 0.67 | 2.15 | 1.53 | 1.71 | 0.74 | 1.65 | 1.27 |
| 2017 | 0.43 | 0.16 | -0.24 | 0.23 | -0.53 | 0.37 | 0.16 |
| 2018 | 0.28 | 0.02 | -0.49 | 0.49 | -0.34 | -0.16 | -0.43 |
| 2019 | -0.63 | -0.16 | -0.57 | 0.07 | -0.63 | -0.25 | -0.50 |
| 2020 | -0.04 | 0.69 | 0.37 | 0.31 | -0.22 | 0.07 | -0.12 |
| 2021 | 0.54 | 0.78 | 0.25 | 0.91 | -0.02 | -0.12 | -0.41 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.58

- Top 1% of name-days: -32% of the gross P&L (43% of the absolute contributions); top 10 names: -9%.
- Returns clipped at ±30%: gross Sharpe 0.58 (return a year 2.29% against 2.32%).
- Against the market: long side 0.60% a year (Sharpe 0.20), short side 1.46% (Sharpe 0.31; positive = its names lagged the market); long share 29%. Raw: long 5.73%, short -3.41%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 55% | 1.27% | 0.48 | 0.21 |
| mid | 21% | 0.50% | 0.19 | 0.23 |
| high | 24% | 0.55% | 0.24 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GPRE@2006-03-15 | GPRE | -0.417% | -18.0% | 1224 |
| NTLS@2006-02-09 | NTLS | 0.241% | 10.4% | 106 |
| TRN@2004-01-02 | TRN | -0.214% | -9.2% | 1613 |
| RES@2004-01-02 | RES | 0.210% | 9.0% | 731 |
| DK@2006-05-04 | DK | -0.209% | -9.0% | 1775 |
| NAT@2004-01-02 | NAT | 0.192% | 8.3% | 282 |
| KIND@2004-01-02 |  | 0.186% | 8.0% | 810 |
| CWH@2016-10-07 | CWH | -0.180% | -7.8% | 396 |
| MXIM@2004-01-02 |  | -0.173% | -7.5% | 1784 |
| CHGO@2004-01-02 | BJRI | 0.166% | 7.1% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-18 | GNC@2011-04-01 | GNC | -0.11333 | 24.7% | -2.8019% | -12.1% |  |
| 2020-03-19 | BYD@2004-01-02 | BYD | -0.05219 | 43.0% | -2.2432% | -9.7% |  |
| 2020-03-18 | CHGO@2004-01-02 | BJRI | -0.05543 | -38.2% | 2.1165% | 9.1% |  |
| 2020-03-16 | CHGO@2004-01-02 | BJRI | -0.05543 | -36.5% | 2.0244% | 8.7% |  |
| 2020-03-24 | CHGO@2004-01-02 | BJRI | -0.05486 | 35.3% | -1.9356% | -8.3% |  |
| 2016-08-05 | CPSI@2004-01-02 | CPSI | -0.05847 | -29.7% | 1.7392% | 7.5% |  |
| 2020-03-18 | BYD@2004-01-02 | BYD | -0.04895 | -29.6% | 1.4470% | 6.2% |  |
| 2020-03-19 | CHGO@2004-01-02 | BJRI | -0.05677 | 25.4% | -1.4409% | -6.2% |  |
| 2019-11-07 | EXPE@2005-08-09 | EXPE | -0.05051 | -27.4% | 1.3834% | 6.0% |  |
| 2020-03-24 | BYD@2004-01-02 | BYD | -0.05367 | 23.3% | -1.2525% | -5.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.57

- Top 1% of name-days: -43% of the gross P&L (42% of the absolute contributions); top 10 names: -11%.
- Returns clipped at ±30%: gross Sharpe 0.58 (return a year 2.43% against 2.42%).
- Against the market: long side 0.83% a year (Sharpe 0.27), short side 1.34% (Sharpe 0.27; positive = its names lagged the market); long share 38%. Raw: long 5.97%, short -3.55%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 64% | 1.54% | 0.53 | 0.21 |
| mid | 19% | 0.46% | 0.16 | 0.23 |
| high | 18% | 0.42% | 0.18 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GPRE@2006-03-15 | GPRE | -0.386% | -15.9% | 992 |
| TRN@2004-01-02 | TRN | -0.236% | -9.8% | 1093 |
| RES@2004-01-02 | RES | 0.220% | 9.1% | 436 |
| MXIM@2004-01-02 | MXIM | -0.197% | -8.1% | 1565 |
| CWH@2016-10-07 | CWH | -0.193% | -8.0% | 126 |
| OXM@2004-01-02 | OXM | 0.187% | 7.7% | 1308 |
| DK@2006-05-04 | DK | -0.187% | -7.7% | 1439 |
| CHGO@2004-01-02 | BJRI | 0.183% | 7.6% | 189 |
| NTLS@2006-02-09 | NTLS | 0.182% | 7.5% | 63 |
| WGO@2004-01-02 | WGO | 0.169% | 7.0% | 882 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | BYD@2004-01-02 | BYD | -0.06039 | 43.0% | -2.5960% | -10.7% |  |
| 2017-04-18 | GNC@2011-04-01 | GNC | -0.09880 | 24.7% | -2.4428% | -10.1% |  |
| 2020-03-16 | CHGO@2004-01-02 | BJRI | -0.05633 | -36.5% | 2.0573% | 8.5% |  |
| 2016-08-05 | CPSI@2004-01-02 | CPSI | -0.06775 | -29.7% | 2.0151% | 8.3% |  |
| 2020-03-18 | CHGO@2004-01-02 | BJRI | -0.05194 | -38.2% | 1.9835% | 8.2% |  |
| 2020-03-24 | CHGO@2004-01-02 | BJRI | -0.05576 | 35.3% | -1.9674% | -8.1% |  |
| 2020-03-16 | BYD@2004-01-02 | BYD | -0.05666 | -29.3% | 1.6621% | 6.9% |  |
| 2020-03-18 | BYD@2004-01-02 | BYD | -0.05255 | -29.6% | 1.5535% | 6.4% |  |
| 2020-03-19 | CHGO@2004-01-02 | BJRI | -0.06010 | 25.4% | -1.5255% | -6.3% |  |
| 2020-03-18 | WGO@2004-01-02 | WGO | -0.05342 | -27.6% | 1.4741% | 6.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.25 | 0.08 | 0.27 |

## Trials

Trials in this window, every evaluation counted: **76,106**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
