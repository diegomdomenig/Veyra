# r2_fc35_inventory_surprise_10q__mix_h60

The mean of the centred ranks of -SUR(d) and -(G4(inventory) - G4(revenue_q)) over eligible names with both; SIC 20-39 or 50-59 and inventory / assets > 5%; DECAY 60; other names neutral; no position on sessions with fewer than 30 live names.

Family FU-C, catalogue idea FC35; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.58** |
| Sharpe, gross, unsmoothed | 0.58 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.47 / 0.47 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.59 / 0.59 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 0% / 12% / 40% |
| rank IC (1 session ahead), mean | 0.0017 |
| IC information ratio, annualised | 1.13 |
| IC t-stat (Newey-West, 10 lags) | 3.36 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0040 / 3.60 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.79 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.28 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.08 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.10 |
| Sharpe, net, traded one session later | -0.13 |
| Sharpe, net of the cost model ($100M) | -0.42 |
| annual return, net of 5 bps | -0.16% |
| daily turnover | 3.6% |
| cost-model cost a year | 1.11% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.07% / -0.54% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.58 | 0.67 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.58 | 0.67 |
| residual Sharpe after momentum and reversal | 0.47 | 0.67 |
| Sharpe, gross, returns clipped at ±30% | 0.59 | 0.67 |
| rank IC x 100 | 0.17 | 0.18 |
| IC t-stat | 3.36 | 3.26 |
| P&L t-stat, gross, unsmoothed | 1.79 | 2.06 |
| Sharpe, gross, best-net half-life | 0.28 | 0.67 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.08 | 0.06 |
| best-net half-life | 10 | 0 |
| style R² | 0.22 | 0.26 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.58 | **0.47** | 0.19 | -0.01 | 0.19 |
| unsmoothed (h0) | 0.58 | 0.47 | 0.19 | -0.01 | 0.19 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.00 | -0.09 | 0.03 | -0.01 | 0.00 | -0.03 | 0.39 | -0.01 | 0.03 | 0.16 | -0.15 | -0.13 | -0.06 | -0.02 | 0.20 | 0.22 | -0.28 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.10 | 0.58 | -0.19% | 1.06% | 8.4% |
| 2 | -0.10 | 0.41 | -0.18% | 0.73% | 5.8% |
| 5 | -0.09 | 0.33 | -0.16% | 0.56% | 4.5% |
| 10 | -0.08 | 0.28 | -0.16% | 0.45% | 3.6% |
| 20 | -0.09 | 0.23 | -0.17% | 0.37% | 3.0% |
| 40 | -0.11 | 0.18 | -0.21% | 0.33% | 2.6% |
| 60 | -0.12 | 0.16 | -0.24% | 0.31% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.17 | 0.15 | 0.14 | 0.16 | 0.15 | 0.14 | 0.16 | 0.17 | 0.15 | 0.16 | 0.15 | 0.13 | 0.15 | 0.16 | 0.15 | 0.14 | 0.13 | 0.14 | 0.14 | 0.12 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.05 | 0.50 | -0.19 | 0.50 | -0.19 | 0.32 | -0.03 |
| 2013 | 0.10 | 0.36 | -0.64 | 0.36 | -0.64 | 0.55 | 0.04 |
| 2014 | 0.38 | 2.42 | 1.56 | 2.42 | 1.56 | 1.32 | 0.83 |
| 2015 | 0.40 | 1.53 | 0.66 | 1.53 | 0.66 | 0.78 | 0.31 |
| 2016 | 0.17 | -0.19 | -0.94 | -0.19 | -0.94 | -0.20 | -0.63 |
| 2017 | 0.32 | 0.96 | 0.12 | 0.96 | 0.12 | 0.11 | -0.37 |
| 2018 | 0.34 | 1.77 | 1.04 | 1.77 | 1.04 | 0.99 | 0.62 |
| 2019 | -0.11 | -0.44 | -1.10 | -0.44 | -1.10 | -0.36 | -0.71 |
| 2020 | -0.22 | -1.08 | -1.50 | -1.08 | -1.50 | -1.02 | -1.26 |
| 2021 | 0.39 | 1.99 | 1.35 | 1.99 | 1.35 | 1.70 | 1.37 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.58

- Top 1% of name-days: 0% of the gross P&L (12% of the absolute contributions); top 10 names: 40%.
- Returns clipped at ±30%: gross Sharpe 0.59 (return a year 1.13% against 1.12%).
- Against the market: long side 1.16% a year (Sharpe 0.55), short side -0.04% (Sharpe -0.02; positive = its names lagged the market); long share 104%. Raw: long 8.42%, short -7.30%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 58% | 0.65% | 0.58 | 0.31 |
| mid | 41% | 0.46% | 0.43 | 0.29 |
| high | 1% | 0.01% | 0.01 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| HPQ@2004-01-02 | HPQ | 0.145% | 12.9% | 2285 |
| FSLR@2006-11-17 | FSLR | 0.145% | 12.9% | 1783 |
| PLCE@2004-01-02 | PLCE | -0.118% | -10.5% | 2049 |
| SPWRA@2008-09-30 | SPWR | 0.105% | 9.4% | 1937 |
| CE@2005-01-21 | CE | 0.098% | 8.8% | 2274 |
| UCTT@2004-03-25 | UCTT | 0.082% | 7.3% | 1066 |
| CMI@2004-01-02 | CMI | -0.076% | -6.8% | 2304 |
| GME@2004-01-02 | GME | -0.074% | -6.6% | 2051 |
| SOLR@2008-07-24 |  | 0.074% | 6.6% | 60 |
| JOYG@2004-01-02 |  | 0.073% | 6.5% | 1195 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-07-26 | TEX@2004-01-02 | TEX | 0.01486 | 29.2% | 0.4340% | 3.9% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00326 | 103.9% | -0.3387% | -3.0% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00356 | -92.8% | 0.3307% | 3.0% | yes |
| 2012-05-16 | JCP@2004-01-02 | JCP | 0.01664 | -19.7% | -0.3281% | -2.9% |  |
| 2015-12-10 | BLT@2004-01-02 | BLT | -0.00347 | 84.2% | -0.2924% | -2.6% |  |
| 2012-02-22 | CE@2005-01-21 | CE | -0.10912 | -2.7% | 0.2908% | 2.6% |  |
| 2020-01-31 | NAV@2004-01-02 | NAV | 0.00557 | 52.1% | 0.2903% | 2.6% |  |
| 2012-05-21 | CBE@2004-01-02 | CBE | 0.01071 | 25.1% | 0.2693% | 2.4% |  |
| 2013-04-09 | FSLR@2006-11-17 | FSLR | 0.00552 | 45.5% | 0.2512% | 2.2% |  |
| 2012-06-06 | TEX@2004-01-02 | TEX | 0.02213 | 11.0% | 0.2437% | 2.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.23 | 0.23 | 0.07 |

## Trials

Trials in this window, every evaluation counted: **86,004**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
