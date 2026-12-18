# r2_fs78_opinc_reclass_shift__q10_up

Upward leg only, recasts first shown in a 10-Q (-ro), other names 0.

Family FU-S, catalogue idea FS78; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.22** |
| Sharpe, gross, unsmoothed | -0.22 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.25 / -0.25 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.24 / -0.24 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 664% / 49% / 349% |
| rank IC (1 session ahead), mean | 0.0021 |
| IC information ratio, annualised | 0.38 |
| IC t-stat (Newey-West, 10 lags) | 1.10 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | -0.0144 / -2.31 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.68 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | -0.22 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.38 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.38 |
| Sharpe, net, traded one session later | -0.40 |
| Sharpe, net of the cost model ($100M) | -0.76 |
| annual return, net of 5 bps | -1.35% |
| daily turnover | 3.1% |
| cost-model cost a year | 1.74% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.14% / -0.90% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 59% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.98.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.22 | -0.19 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | -0.22 | -0.19 |
| residual Sharpe after momentum and reversal | -0.25 | -0.19 |
| Sharpe, gross, returns clipped at ±30% | -0.24 | -0.22 |
| rank IC x 100 | 0.21 | 0.20 |
| IC t-stat | 1.10 | 1.06 |
| P&L t-stat, gross, unsmoothed | -0.68 | -0.60 |
| Sharpe, gross, best-net half-life | -0.22 | -0.19 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.38 | -0.32 |
| best-net half-life | 0 | 0 |
| style R² | 0.04 | 0.05 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.22 | **-0.25** | 0.07 | 0.00 | 0.01 |
| unsmoothed (h0) | -0.22 | -0.25 | 0.07 | 0.00 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.06 | 0.07 | -0.07 | 0.01 | -0.03 | 0.07 | -0.01 | 0.08 | -0.01 | -0.07 | -0.09 | -0.11 | -0.07 | 0.14 | 0.04 | -0.39 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.38 | -0.22 | -1.35% | 0.39% | 3.1% |
| 2 | -0.45 | -0.29 | -1.58% | 0.34% | 2.7% |
| 5 | -0.42 | -0.27 | -1.48% | 0.33% | 2.6% |
| 10 | -0.41 | -0.26 | -1.46% | 0.32% | 2.6% |
| 20 | -0.46 | -0.31 | -1.65% | 0.32% | 2.6% |
| 40 | -0.43 | -0.28 | -1.55% | 0.32% | 2.5% |
| 60 | -0.41 | -0.26 | -1.49% | 0.32% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.21 | 0.23 | 0.22 | 0.20 | 0.20 | 0.19 | 0.19 | 0.18 | 0.15 | 0.14 | 0.12 | 0.07 | 0.05 | 0.03 | 0.03 | 0.07 | 0.07 | 0.06 | 0.04 | 0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.08 | -0.47 | -0.61 | -0.47 | -0.61 | -0.47 | -0.61 |
| 2013 | 0.17 | -0.84 | -1.03 | -0.84 | -1.03 | -0.84 | -1.03 |
| 2014 | -0.01 | 1.53 | 1.33 | 1.53 | 1.33 | 1.53 | 1.33 |
| 2015 | 0.96 | 0.91 | 0.72 | 0.91 | 0.72 | 0.91 | 0.72 |
| 2016 | 0.22 | -1.07 | -1.23 | -1.07 | -1.23 | -1.07 | -1.23 |
| 2017 | 0.43 | 1.85 | 1.62 | 1.85 | 1.62 | 1.85 | 1.62 |
| 2018 | -0.57 | -0.44 | -0.67 | -0.44 | -0.67 | -0.44 | -0.67 |
| 2019 | -0.65 | -2.74 | -2.87 | -2.74 | -2.87 | -2.74 | -2.87 |
| 2020 | 0.95 | -0.70 | -0.84 | -0.70 | -0.84 | -0.70 | -0.84 |
| 2021 | -0.42 | 0.28 | 0.15 | 0.28 | 0.15 | 0.28 | 0.15 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.22

- Top 1% of name-days: 664% of the gross P&L (49% of the absolute contributions); top 10 names: 349%.
- Returns clipped at ±30%: gross Sharpe -0.24 (return a year -0.83% against -0.77%).
- Against the market: long side 0.14% a year (Sharpe 0.09), short side -0.90% (Sharpe -0.25; positive = its names lagged the market); long share -18%. Raw: long 5.32%, short -6.09%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 91% | -0.70% | -0.30 | 0.25 |
| mid | 5% | -0.04% | -0.02 | 0.27 |
| high | 4% | -0.03% | -0.02 | 0.25 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| REGI@2012-01-19 | REGI | -0.644% | 83.9% | 1613 |
| MU@2004-01-02 | MU | -0.486% | 63.3% | 1945 |
| COHU@2004-01-02 | COHU | -0.318% | 41.5% | 543 |
| HSC@2004-01-02 | HSC | 0.296% | -38.6% | 1538 |
| DAR@2004-01-02 | DAR | -0.293% | 38.2% | 1945 |
| MDR@2004-01-02 | MDR | -0.280% | 36.5% | 1251 |
| AVLR@2018-06-15 | AVLR | -0.262% | 34.2% | 358 |
| AXK@2004-01-02 | AXDX | -0.245% | 31.9% | 944 |
| STEI@2004-01-02 |  | -0.238% | 31.0% | 416 |
| ROG@2004-01-02 | ROG | -0.205% | 26.7% | 1945 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-12-11 | TNS@2004-03-16 | TNS | -0.03969 | 42.6% | -1.6901% | 22.0% |  |
| 2020-03-13 | REGI@2012-01-19 | REGI | -0.03294 | 46.8% | -1.5424% | 20.1% |  |
| 2020-03-09 | FANG@2012-10-12 | FANG | -0.03192 | -44.6% | 1.4252% | -18.6% |  |
| 2016-02-26 | HSC@2004-01-02 | HSC | -0.03646 | -37.3% | 1.3600% | -17.7% |  |
| 2013-05-29 | STEI@2004-01-02 | STEI | -0.03939 | 33.2% | -1.3062% | 17.0% |  |
| 2012-09-04 | MRX@2004-01-02 | MRX | -0.03367 | 38.3% | -1.2897% | 16.8% |  |
| 2020-03-09 | PE@2014-05-23 | PE | -0.03217 | -39.0% | 1.2541% | -16.4% |  |
| 2021-08-06 | SWCH@2017-10-06 | SWCH | -0.05063 | 19.7% | -0.9996% | 13.0% |  |
| 2019-12-17 | REGI@2012-01-19 | REGI | -0.03391 | 26.9% | -0.9130% | 11.9% |  |
| 2020-03-16 | REGI@2012-01-19 | REGI | -0.03380 | -26.6% | 0.8991% | -11.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.27 | 0.32 | 0.12 |

## Trials

Trials in this window, every evaluation counted: **39,692**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
