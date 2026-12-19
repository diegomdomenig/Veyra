# r2_fc35_inventory_surprise_10q__nonret

The main outside retail (SIC 20-39 or 50-51, inventory / assets > 5%): the contrast to __retail; other names neutral; no position on sessions with fewer than 30 live names.

Family FU-C, catalogue idea FC35; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.72** |
| Sharpe, gross, unsmoothed | 0.72 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.65 / 0.65 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.69 / 0.69 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 59% / 14% / 20% |
| rank IC (1 session ahead), mean | 0.0011 |
| IC information ratio, annualised | 0.79 |
| IC t-stat (Newey-West, 10 lags) | 2.50 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0035 / 2.68 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.39 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.53 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.05 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.26 |
| Sharpe, net, traded one session later | -0.15 |
| Sharpe, net of the cost model ($100M) | -0.85 |
| annual return, net of 5 bps | -0.09% |
| daily turnover | 6.9% |
| cost-model cost a year | 2.38% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.92% / 0.09% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 96% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.72 | 0.68 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.72 | 0.68 |
| residual Sharpe after momentum and reversal | 0.65 | 0.62 |
| Sharpe, gross, returns clipped at ±30% | 0.69 | 0.65 |
| rank IC x 100 | 0.11 | 0.09 |
| IC t-stat | 2.50 | 2.06 |
| P&L t-stat, gross, unsmoothed | 2.39 | 2.20 |
| Sharpe, gross, best-net half-life | 0.53 | 0.45 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.05 | 0.03 |
| best-net half-life | 5 | 10 |
| style R² | 0.08 | 0.11 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.72 | **0.65** | 0.09 | 0.01 | 0.04 |
| unsmoothed (h0) | 0.72 | 0.65 | 0.09 | 0.01 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | -0.04 | 0.05 | -0.02 | 0.01 | -0.01 | 0.20 | -0.02 | -0.01 | 0.08 | -0.09 | -0.08 | -0.07 | -0.01 | 0.15 | 0.08 | -0.12 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.26 | 0.72 | -0.57% | 1.88% | 14.9% |
| 2 | -0.09 | 0.64 | -0.18% | 1.23% | 9.8% |
| 5 | -0.05 | 0.53 | -0.09% | 0.87% | 6.9% |
| 10 | -0.07 | 0.37 | -0.13% | 0.57% | 4.5% |
| 20 | -0.14 | 0.22 | -0.26% | 0.42% | 3.3% |
| 40 | -0.21 | 0.10 | -0.40% | 0.34% | 2.7% |
| 60 | -0.24 | 0.06 | -0.45% | 0.32% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.11 | 0.07 | 0.06 | 0.07 | 0.05 | 0.04 | 0.05 | 0.07 | 0.06 | 0.06 | 0.03 | 0.01 | 0.02 | 0.01 | 0.02 | 0.03 | 0.02 | 0.02 | 0.05 | 0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.14 | 1.81 | 0.99 | 1.81 | 0.99 | 1.56 | 1.07 |
| 2013 | -0.01 | -0.28 | -1.56 | -0.28 | -1.56 | 0.17 | -0.58 |
| 2014 | 0.35 | 2.33 | 1.26 | 2.33 | 1.26 | 2.51 | 1.84 |
| 2015 | 0.15 | 0.27 | -0.81 | 0.27 | -0.81 | 0.42 | -0.25 |
| 2016 | 0.28 | 1.24 | 0.15 | 1.24 | 0.15 | 0.98 | 0.28 |
| 2017 | 0.01 | 0.13 | -1.14 | 0.13 | -1.14 | -0.45 | -1.25 |
| 2018 | 0.16 | 1.64 | 0.56 | 1.64 | 0.56 | 1.18 | 0.59 |
| 2019 | -0.18 | -1.23 | -2.17 | -1.23 | -2.17 | -0.96 | -1.51 |
| 2020 | -0.08 | -0.04 | -0.73 | -0.04 | -0.73 | -0.64 | -1.05 |
| 2021 | 0.26 | 1.79 | 0.81 | 1.79 | 0.81 | 1.32 | 0.73 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.72

- Top 1% of name-days: 59% of the gross P&L (14% of the absolute contributions); top 10 names: 20%.
- Returns clipped at ±30%: gross Sharpe 0.69 (return a year 1.47% against 1.55%).
- Against the market: long side 0.79% a year (Sharpe 0.35), short side 0.75% (Sharpe 0.34; positive = its names lagged the market); long share 51%. Raw: long 8.09%, short -6.55%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 55% | 0.86% | 0.59 | 0.31 |
| mid | -8% | -0.13% | -0.09 | 0.30 |
| high | 53% | 0.82% | 0.64 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FSLR@2006-11-17 | FSLR | 0.179% | 11.6% | 1274 |
| HPQ@2004-01-02 | HPQ | 0.145% | 9.4% | 1519 |
| JOYG@2004-01-02 |  | 0.139% | 9.0% | 784 |
| UNFI@2004-01-02 | UNFI | -0.130% | -8.4% | 1217 |
| SMTC@2004-01-02 | SMTC | -0.126% | -8.2% | 1420 |
| PLT@2004-01-02 | PLT | 0.108% | 7.0% | 956 |
| MOV@2004-01-02 | MOV | -0.107% | -6.9% | 1302 |
| GBX@2004-01-02 | GBX | 0.105% | 6.8% | 880 |
| A@2004-01-02 | A | -0.103% | -6.6% | 1513 |
| SPWRA@2008-09-30 | SPWR | 0.102% | 6.6% | 1349 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-01-31 | NAV@2004-01-02 | NAV | 0.01493 | 52.1% | 0.7785% | 5.0% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00713 | -92.8% | 0.6613% | 4.3% | yes |
| 2020-01-29 | CMTL@2004-01-02 | CMTL | 0.02548 | -19.1% | -0.4857% | -3.1% |  |
| 2021-01-14 | AVAV@2007-01-23 | AVAV | 0.01566 | 30.3% | 0.4743% | 3.1% |  |
| 2021-01-19 | COHR@2004-01-02 | COHR | -0.01539 | 29.7% | -0.4565% | -3.0% |  |
| 2021-10-12 | KOSS@2004-01-02 | KOSS | 0.01740 | 25.0% | 0.4342% | 2.8% |  |
| 2019-10-10 | ADTN@2004-01-02 | ADTN | 0.02206 | -19.2% | -0.4247% | -2.8% |  |
| 2020-07-21 | GES@2004-01-02 | GES | 0.02257 | 18.3% | 0.4128% | 2.7% |  |
| 2019-01-16 | UNFI@2004-01-02 | UNFI | -0.01366 | 28.3% | -0.3864% | -2.5% |  |
| 2012-08-02 | FLEX@2004-01-02 | FLEX | 0.09137 | -4.1% | -0.3765% | -2.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.21 | 0.04 | 0.11 |

## Trials

Trials in this window, every evaluation counted: **84,982**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
