# r2_fc33_accruals_at_filing__gap01_h60

__gap01 (10-Q with or a day after the release) held 60 sessions; other names neutral; no position on sessions with fewer than 50 live names.

Family FU-C, catalogue idea FC33; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.91** |
| Sharpe, gross, unsmoothed | 0.91 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.97 / 0.97 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.11 / 1.11 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 43% / 14% / -11% |
| rank IC (1 session ahead), mean | 0.0014 |
| IC information ratio, annualised | 0.95 |
| IC t-stat (Newey-West, 10 lags) | 2.90 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0034 / 3.82 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.76 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.91 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.20 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.20 |
| Sharpe, net, traded one session later | -0.09 |
| Sharpe, net of the cost model ($100M) | -1.58 |
| annual return, net of 5 bps | 0.40% |
| daily turnover | 9.0% |
| cost-model cost a year | 4.69% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.59% / 1.18% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.91 | 0.88 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.91 | 0.88 |
| residual Sharpe after momentum and reversal | 0.97 | 0.92 |
| Sharpe, gross, returns clipped at ±30% | 1.11 | 1.07 |
| rank IC x 100 | 0.14 | 0.15 |
| IC t-stat | 2.90 | 2.86 |
| P&L t-stat, gross, unsmoothed | 2.76 | 2.78 |
| Sharpe, gross, best-net half-life | 0.91 | 0.88 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.20 | 0.24 |
| best-net half-life | 0 | 0 |
| style R² | 0.02 | 0.05 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.91 | **0.97** | -0.04 | -0.02 | 0.01 |
| unsmoothed (h0) | 0.91 | 0.97 | -0.04 | -0.02 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | 0.04 | -0.02 | -0.03 | -0.00 | -0.09 | -0.08 | 0.01 | -0.08 | -0.02 | 0.04 | 0.04 | 0.01 | 0.01 | -0.08 | 0.02 | 0.32 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.20 | 0.91 | 0.40% | 1.14% | 9.0% |
| 2 | -0.03 | 0.51 | -0.06% | 0.78% | 6.2% |
| 5 | -0.11 | 0.35 | -0.21% | 0.63% | 5.0% |
| 10 | -0.04 | 0.37 | -0.07% | 0.53% | 4.2% |
| 20 | 0.03 | 0.41 | 0.06% | 0.47% | 3.7% |
| 40 | 0.09 | 0.43 | 0.18% | 0.41% | 3.3% |
| 60 | 0.06 | 0.39 | 0.13% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.14 | 0.11 | 0.09 | 0.10 | 0.09 | 0.10 | 0.09 | 0.10 | 0.11 | 0.11 | 0.11 | 0.12 | 0.12 | 0.12 | 0.12 | 0.11 | 0.10 | 0.09 | 0.07 | 0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.03 | 1.06 | 0.48 | 1.06 | 0.48 | 1.06 | 0.48 |
| 2013 | 0.33 | 2.51 | 1.60 | 2.51 | 1.60 | 2.51 | 1.60 |
| 2014 | 0.30 | 1.81 | 1.09 | 1.81 | 1.09 | 1.81 | 1.09 |
| 2015 | -0.01 | -1.06 | -1.78 | -1.06 | -1.78 | -1.06 | -1.78 |
| 2016 | 0.24 | 2.27 | 1.60 | 2.27 | 1.60 | 2.27 | 1.60 |
| 2017 | 0.10 | 2.47 | 1.73 | 2.47 | 1.73 | 2.47 | 1.73 |
| 2018 | 0.30 | 1.99 | 1.21 | 1.99 | 1.21 | 1.99 | 1.21 |
| 2019 | 0.05 | 0.35 | -0.51 | 0.35 | -0.51 | 0.35 | -0.51 |
| 2020 | -0.19 | -1.48 | -2.11 | -1.48 | -2.11 | -1.48 | -2.11 |
| 2021 | 0.31 | 0.13 | -0.53 | 0.13 | -0.53 | 0.13 | -0.53 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.91

- Top 1% of name-days: 43% of the gross P&L (14% of the absolute contributions); top 10 names: -11%.
- Returns clipped at ±30%: gross Sharpe 1.11 (return a year 2.04% against 1.78%).
- Against the market: long side 0.59% a year (Sharpe 0.29), short side 1.18% (Sharpe 0.58; positive = its names lagged the market); long share 33%. Raw: long 8.30%, short -6.51%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 54% | 0.96% | 0.81 | 0.32 |
| mid | 30% | 0.54% | 0.41 | 0.33 |
| high | 16% | 0.28% | 0.24 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FSLR@2006-11-17 | FSLR | -0.222% | -12.4% | 2129 |
| GME@2004-01-02 | GME | -0.159% | -8.9% | 398 |
| NVAX@2004-01-02 | NVAX | 0.118% | 6.6% | 853 |
| MGNX@2013-10-10 | MGNX | -0.107% | -6.0% | 1337 |
| GVA@2004-01-02 | GVA | -0.098% | -5.5% | 1669 |
| UPL@2004-01-02 | UPL | 0.093% | 5.2% | 751 |
| FWLT@2005-06-03 |  | 0.087% | 4.9% | 596 |
| GMCR@2004-01-02 |  | 0.087% | 4.9% | 778 |
| ITCI@2014-01-31 | ITCI | -0.080% | -4.5% | 1441 |
| TEX@2004-01-02 | TEX | 0.078% | 4.4% | 1692 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00319 | 295.4% | -0.9428% | -5.3% |  |
| 2012-07-26 | TEX@2004-01-02 | TEX | 0.02431 | 29.2% | 0.7098% | 4.0% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00272 | 230.9% | -0.6284% | -3.5% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00593 | 103.9% | -0.6168% | -3.5% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00417 | 130.4% | -0.5435% | -3.0% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00349 | 151.2% | 0.5278% | 3.0% |  |
| 2013-04-09 | FSLR@2006-11-17 | FSLR | -0.01090 | 45.5% | -0.4963% | -2.8% |  |
| 2012-10-31 | WRNC@2004-01-02 | WRC | 0.01126 | 38.7% | 0.4362% | 2.4% |  |
| 2012-02-28 | APOL@2004-01-02 | APOL | 0.02392 | -16.3% | -0.3890% | -2.2% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00209 | 172.2% | 0.3598% | 2.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.27 | 0.05 | 0.09 |

## Trials

Trials in this window, every evaluation counted: **81,825**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
