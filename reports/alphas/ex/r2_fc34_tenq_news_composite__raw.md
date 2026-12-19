# r2_fc34_tenq_news_composite__raw

N itself, not residualised, DECAY 20 from the 10-Q; other names neutral; no position on sessions with fewer than 50 live names (FC34 d).

Family FU-C, catalogue idea FC34; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.88** |
| Sharpe, gross, unsmoothed | 0.88 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.92 / 0.92 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.86 / 0.86 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 30% / 20% / 11% |
| rank IC (1 session ahead), mean | 0.0028 |
| IC information ratio, annualised | 1.94 |
| IC t-stat (Newey-West, 10 lags) | 5.71 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0073 / 5.31 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.01 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.63 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.19 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.47 |
| Sharpe, net, traded one session later | 0.16 |
| Sharpe, net of the cost model ($100M) | -0.17 |
| annual return, net of 5 bps | 0.28% |
| daily turnover | 3.1% |
| cost-model cost a year | 0.92% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.73% / 0.17% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 96% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.97.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.88 | 0.78 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.88 | 0.78 |
| residual Sharpe after momentum and reversal | 0.92 | 0.85 |
| Sharpe, gross, returns clipped at ±30% | 0.86 | 0.77 |
| rank IC x 100 | 0.28 | 0.27 |
| IC t-stat | 5.71 | 5.47 |
| P&L t-stat, gross, unsmoothed | 3.01 | 2.71 |
| Sharpe, gross, best-net half-life | 0.63 | 0.53 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.19 | 0.13 |
| best-net half-life | 60 | 60 |
| style R² | 0.21 | 0.26 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.88 | **0.92** | 0.07 | -0.06 | 0.02 |
| unsmoothed (h0) | 0.88 | 0.92 | 0.07 | -0.06 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.13 | 0.02 | 0.01 | -0.03 | -0.01 | 0.33 | 0.05 | -0.02 | 0.11 | -0.13 | -0.14 | -0.01 | -0.05 | 0.27 | 0.21 | 0.12 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.47 | 0.88 | -1.25% | 3.38% | 26.8% |
| 2 | -0.40 | 0.60 | -0.92% | 2.07% | 16.4% |
| 5 | -0.52 | 0.45 | -0.87% | 1.36% | 10.8% |
| 10 | -0.28 | 0.53 | -0.37% | 0.84% | 6.7% |
| 20 | -0.07 | 0.53 | -0.09% | 0.55% | 4.4% |
| 40 | 0.13 | 0.61 | 0.19% | 0.43% | 3.4% |
| 60 | 0.19 | 0.63 | 0.28% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.28 | 0.17 | 0.15 | 0.16 | 0.16 | 0.17 | 0.15 | 0.12 | 0.13 | 0.14 | 0.10 | 0.09 | 0.05 | 0.05 | 0.04 | 0.06 | 0.08 | 0.09 | 0.12 | 0.13 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.21 | 1.25 | -0.05 | 1.25 | -0.05 | 1.44 | 1.07 |
| 2013 | 0.30 | 0.62 | -0.98 | 0.62 | -0.98 | 1.32 | 0.71 |
| 2014 | 0.38 | 0.49 | -1.12 | 0.49 | -1.12 | 2.49 | 1.91 |
| 2015 | 0.44 | 1.62 | 0.08 | 1.62 | 0.08 | 1.80 | 1.29 |
| 2016 | 0.31 | 0.94 | -0.47 | 0.94 | -0.47 | -0.02 | -0.55 |
| 2017 | 0.55 | 3.08 | 1.49 | 3.08 | 1.49 | 0.77 | 0.36 |
| 2018 | 0.26 | 0.52 | -1.09 | 0.52 | -1.09 | 1.08 | 0.63 |
| 2019 | 0.09 | 0.56 | -0.95 | 0.56 | -0.95 | -1.55 | -2.05 |
| 2020 | -0.13 | -0.06 | -0.99 | -0.06 | -0.99 | -1.68 | -2.01 |
| 2021 | 0.34 | 0.91 | -0.28 | 0.91 | -0.28 | 2.32 | 1.91 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.88

- Top 1% of name-days: 30% of the gross P&L (20% of the absolute contributions); top 10 names: 11%.
- Returns clipped at ±30%: gross Sharpe 0.86 (return a year 2.28% against 2.36%).
- Against the market: long side 0.53% a year (Sharpe 0.20), short side 1.82% (Sharpe 0.74; positive = its names lagged the market); long share 23%. Raw: long 7.63%, short -5.27%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 44% | 1.05% | 0.61 | 0.27 |
| mid | -15% | -0.36% | -0.21 | 0.29 |
| high | 71% | 1.67% | 1.02 | 0.40 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PETS@2004-01-23 | PETS | -0.182% | -7.7% | 677 |
| CONN@2004-01-02 | CONN | 0.151% | 6.4% | 500 |
| GCO@2004-01-02 | GCO | 0.149% | 6.3% | 711 |
| JBL@2004-01-02 | JBL | 0.147% | 6.2% | 648 |
| AZZ@2004-01-02 | AZZ | -0.140% | -5.9% | 611 |
| BLI@2004-01-02 | BIG | 0.138% | 5.8% | 701 |
| FUL@2004-01-02 | FUL | 0.136% | 5.8% | 697 |
| RSC@2004-01-02 | REX | -0.131% | -5.5% | 502 |
| MU@2004-01-02 | MU | -0.129% | -5.5% | 725 |
| RAD@2004-01-02 | RAD | 0.126% | 5.3% | 358 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-28 | PETS@2004-01-23 | PETS | 0.05490 | -26.4% | -1.4477% | -6.1% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00578 | 151.2% | 0.8745% | 3.7% |  |
| 2013-10-09 | MW@2004-01-02 | MW | -0.02433 | 27.8% | -0.6759% | -2.9% |  |
| 2019-07-10 | SGH@2017-05-24 | SGH | -0.02377 | 24.8% | -0.5899% | -2.5% |  |
| 2013-01-31 | STZ@2004-01-02 | STZ | 0.03391 | -17.4% | -0.5895% | -2.5% |  |
| 2016-12-20 | FRED@2004-01-02 | FRED | -0.00682 | 81.1% | -0.5529% | -2.3% |  |
| 2020-04-09 | BLI@2004-01-02 | BIG | 0.02110 | 24.5% | 0.5164% | 2.2% |  |
| 2020-04-06 | PLCE@2004-01-02 | PLCE | 0.01451 | 33.9% | 0.4912% | 2.1% |  |
| 2019-10-10 | ADTN@2004-01-02 | ADTN | 0.02495 | -19.2% | -0.4803% | -2.0% |  |
| 2012-03-29 | PSS@2004-01-02 | PSS | -0.05346 | 8.4% | -0.4494% | -1.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.37 | 0.16 | 0.30 |

## Trials

Trials in this window, every evaluation counted: **82,602**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
