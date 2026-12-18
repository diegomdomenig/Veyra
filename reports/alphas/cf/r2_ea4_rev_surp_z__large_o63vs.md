# r2_ea4_rev_surp_z__large_o63vs

EA4 __own63_vs on the more liquid half (63-session dollar volume rank through a-1, fixed at the release).

Family EA, catalogue idea EA4; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **-0.70** |
| Sharpe, gross, unsmoothed | -0.73 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | -0.94 / -0.99 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | -0.71 / -0.74 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 99% / 9% / 34% |
| rank IC (1 session ahead), mean | 0.0012 |
| IC information ratio, annualised | 0.61 |
| IC t-stat (Newey-West, 10 lags) | 0.86 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0025 / 1.15 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.01 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | -0.75 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.23 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.23 |
| Sharpe, net, traded one session later | -1.24 |
| Sharpe, net of the cost model ($100M) | -1.27 |
| annual return, net of 5 bps | -1.94% |
| daily turnover | 4.0% |
| cost-model cost a year | 0.58% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.31% / -0.96% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.70 | -0.74 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | -0.73 | -0.79 |
| residual Sharpe after momentum and reversal | -0.94 | -1.14 |
| Sharpe, gross, returns clipped at ±30% | -0.71 | -0.74 |
| rank IC x 100 | 0.12 | 0.17 |
| IC t-stat | 0.86 | 1.06 |
| P&L t-stat, gross, unsmoothed | -1.01 | -1.07 |
| Sharpe, gross, best-net half-life | -0.75 | -0.74 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.23 | -1.20 |
| best-net half-life | 5 | 2 |
| style R² | 0.38 | 0.50 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | -0.70 | **-0.94** | 0.15 | 0.03 | 0.24 |
| unsmoothed (h0) | -0.73 | -0.99 | 0.15 | 0.03 | 0.25 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | 0.00 | 0.12 | 0.18 | -0.03 | -0.18 | 0.44 | -0.04 | 0.12 | 0.07 | -0.19 | -0.25 | -0.09 | -0.13 | 0.30 | 0.38 | -1.47 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.40 | -0.73 | -2.19% | 0.81% | 6.4% |
| 2 | -1.23 | -0.70 | -1.91% | 0.58% | 4.6% |
| 5 | -1.23 | -0.75 | -1.94% | 0.50% | 4.0% |
| 10 | -1.30 | -0.86 | -2.10% | 0.46% | 3.6% |
| 20 | -1.41 | -1.01 | -2.32% | 0.41% | 3.3% |
| 40 | -1.47 | -1.10 | -2.50% | 0.37% | 3.0% |
| 60 | -1.44 | -1.09 | -2.53% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.12 | 0.16 | 0.15 | 0.16 | 0.20 | 0.17 | 0.14 | 0.14 | 0.16 | 0.17 | 0.18 | 0.15 | 0.18 | 0.16 | 0.12 | 0.11 | 0.13 | 0.10 | 0.13 | 0.10 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.28 | -0.42 | -0.93 | -0.57 | -1.22 | -0.47 | -0.93 |
| 2023 | -0.04 | -1.01 | -1.56 | -0.90 | -1.61 | -1.07 | -1.57 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe -0.70

- Top 1% of name-days: 99% of the gross P&L (9% of the absolute contributions); top 10 names: 34%.
- Returns clipped at ±30%: gross Sharpe -0.71 (return a year -1.09% against -1.08%).
- Against the market: long side -0.38% a year (Sharpe -0.12), short side -0.80% (Sharpe -0.30; positive = its names lagged the market); long share 32%. Raw: long 0.58%, short -1.66%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -6% | 0.07% | 0.70 | 0.00 |
| mid | 7% | -0.08% | -0.10 | 0.29 |
| high | 99% | -1.07% | -0.81 | 0.71 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| XOM@2004-01-02 | XOM | -0.112% | 10.4% | 501 |
| RPD@2015-07-17 | RPD | -0.101% | 9.4% | 501 |
| VRX@2004-01-02 | BHC | 0.101% | -9.3% | 434 |
| MXB@2007-11-15 | MSCI | -0.091% | 8.4% | 501 |
| FTN@2004-01-02 | FHN | -0.088% | 8.1% | 501 |
| PCG@2004-01-02 | PCG | -0.087% | 8.0% | 501 |
| SBNY@2004-03-23 |  | 0.083% | -7.7% | 314 |
| SWK@2004-01-02 | SWK | 0.081% | -7.4% | 501 |
| ACN@2004-01-02 | ACN | -0.079% | 7.3% | 501 |
| TEAM@2015-12-10 | TEAM | -0.078% | 7.2% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-04-17 | RXDX@2021-03-12 | RXDX | 0.00210 | 69.7% | 0.1462% | -6.8% |  |
| 2022-08-03 | ALNY@2004-05-28 | ALNY | -0.00216 | 49.3% | -0.1067% | 5.0% |  |
| 2023-03-27 | FCNCA@2004-01-02 | FCNCA | -0.00159 | 53.7% | -0.0855% | 4.0% |  |
| 2022-05-05 | HAIN@2004-01-02 | HAIN | -0.00389 | -21.0% | 0.0815% | -3.8% |  |
| 2023-06-06 | NVCR@2015-10-02 | NVCR | -0.00178 | -43.0% | 0.0765% | -3.6% |  |
| 2022-11-02 | OMCL@2004-01-02 | OMCL | -0.00221 | -34.5% | 0.0763% | -3.5% |  |
| 2022-09-28 | BIIB@2004-01-02 | BIIB | 0.00189 | 39.9% | 0.0753% | -3.5% |  |
| 2022-11-01 | ABMD@2004-01-02 | ABMD | -0.00147 | 49.9% | -0.0731% | 3.4% |  |
| 2022-05-10 | VRX@2004-01-02 | BHC | -0.00259 | -27.1% | 0.0704% | -3.3% |  |
| 2022-03-14 | NLSN@2011-01-26 | NLSN | -0.00216 | 30.5% | -0.0660% | 3.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.73

- Top 1% of name-days: 104% of the gross P&L (8% of the absolute contributions); top 10 names: 30%.
- Returns clipped at ±30%: gross Sharpe -0.74 (return a year -1.15% against -1.13%).
- Against the market: long side -0.28% a year (Sharpe -0.09), short side -0.95% (Sharpe -0.35; positive = its names lagged the market); long share 23%. Raw: long 0.67%, short -1.81%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -4% | 0.05% | 0.62 | 0.00 |
| mid | -6% | 0.06% | 0.08 | 0.29 |
| high | 110% | -1.24% | -0.93 | 0.71 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| XOM@2004-01-02 | XOM | -0.095% | 8.4% | 498 |
| VRX@2004-01-02 | BHC | 0.093% | -8.2% | 187 |
| PCG@2004-01-02 | PCG | -0.093% | 8.2% | 475 |
| OMCL@2004-01-02 | OMCL | 0.092% | -8.2% | 176 |
| EL@2004-01-02 | EL | -0.091% | 8.0% | 478 |
| RPD@2015-07-17 | RPD | -0.086% | 7.6% | 430 |
| FTN@2004-01-02 | FHN | -0.085% | 7.5% | 499 |
| SBNY@2004-03-23 |  | 0.084% | -7.4% | 313 |
| ACN@2004-01-02 | ACN | -0.082% | 7.2% | 490 |
| FSLR@2006-11-17 | FSLR | -0.082% | 7.2% | 460 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-04-17 | RXDX@2021-03-12 | RXDX | 0.00212 | 69.7% | 0.1479% | -6.6% |  |
| 2022-08-03 | ALNY@2004-05-28 | ALNY | -0.00196 | 49.3% | -0.0968% | 4.3% |  |
| 2023-03-27 | FCNCA@2004-01-02 | FCNCA | -0.00159 | 53.7% | -0.0855% | 3.8% |  |
| 2022-05-05 | HAIN@2004-01-02 | HAIN | -0.00376 | -21.0% | 0.0788% | -3.5% |  |
| 2022-09-28 | BIIB@2004-01-02 | BIIB | 0.00192 | 39.9% | 0.0765% | -3.4% |  |
| 2023-06-06 | NVCR@2015-10-02 | NVCR | -0.00177 | -43.0% | 0.0762% | -3.4% |  |
| 2022-11-02 | OMCL@2004-01-02 | OMCL | -0.00217 | -34.5% | 0.0749% | -3.3% |  |
| 2022-03-14 | NLSN@2011-01-26 | NLSN | -0.00223 | 30.5% | -0.0679% | 3.0% |  |
| 2022-05-10 | VRX@2004-01-02 | BHC | -0.00244 | -27.1% | 0.0662% | -2.9% |  |
| 2022-11-01 | ABMD@2004-01-02 | ABMD | -0.00129 | 49.9% | -0.0644% | 2.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.36 | 0.16 | 0.19 |

## Trials

Trials in this window, every evaluation counted: **2,220**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
