# r2_fs77_cfo_reclass_up__lowcfo

The main score only for event firms with accruals (net_income_ttm - cfo_ttm) / assets above the universe median: low CFO relative to net income.

Family FU-S, catalogue idea FS77; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.19** |
| Sharpe, gross, unsmoothed | 0.13 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.22 / 0.15 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.18 / 0.12 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 282% / 51% / 161% |
| rank IC (1 session ahead), mean | -0.0017 |
| IC information ratio, annualised | -0.33 |
| IC t-stat (Newey-West, 10 lags) | -1.04 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | 0.0007 / 0.17 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.43 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.19 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.01 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.01 |
| Sharpe, net, traded one session later | 0.00 |
| Sharpe, net of the cost model ($100M) | -0.24 |
| annual return, net of 5 bps | 0.03% |
| daily turnover | 2.7% |
| cost-model cost a year | 1.13% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.26% / 0.33% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 88% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.97.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.19 | 0.26 |
| best-gross half-life | 10 | 10 |
| Sharpe, gross, unsmoothed | 0.13 | 0.22 |
| residual Sharpe after momentum and reversal | 0.22 | 0.28 |
| Sharpe, gross, returns clipped at ±30% | 0.18 | 0.26 |
| rank IC x 100 | -0.17 | 0.21 |
| IC t-stat | -1.04 | 1.34 |
| P&L t-stat, gross, unsmoothed | 0.43 | 0.71 |
| Sharpe, gross, best-net half-life | 0.19 | 0.26 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.01 | 0.11 |
| best-net half-life | 10 | 10 |
| style R² | 0.04 | 0.06 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.19 | **0.22** | -0.10 | 0.03 | 0.02 |
| unsmoothed (h0) | 0.13 | 0.15 | -0.10 | 0.04 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | 0.03 | -0.02 | -0.06 | 0.06 | -0.03 | -0.12 | -0.01 | -0.09 | -0.01 | 0.09 | 0.10 | 0.10 | 0.01 | -0.14 | 0.04 | 0.04 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.09 | 0.13 | -0.29% | 0.49% | 3.9% |
| 2 | -0.06 | 0.14 | -0.18% | 0.40% | 3.2% |
| 5 | -0.03 | 0.15 | -0.11% | 0.37% | 2.9% |
| 10 | 0.01 | 0.19 | 0.03% | 0.34% | 2.7% |
| 20 | 0.00 | 0.18 | 0.01% | 0.32% | 2.5% |
| 40 | -0.04 | 0.14 | -0.11% | 0.30% | 2.4% |
| 60 | -0.09 | 0.10 | -0.25% | 0.30% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.17 | -0.16 | -0.17 | -0.16 | -0.17 | -0.18 | -0.17 | -0.13 | -0.13 | -0.16 | -0.27 | -0.27 | -0.25 | -0.24 | -0.29 | -0.26 | -0.29 | -0.28 | -0.31 | -0.32 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.77 | -0.09 | -0.31 | 0.29 | -0.01 | -0.09 | -0.31 |
| 2013 | -0.50 | 3.25 | 2.99 | 3.19 | 2.86 | 3.25 | 2.99 |
| 2014 | -0.05 | -0.39 | -0.65 | 0.08 | -0.27 | -0.39 | -0.65 |
| 2015 | -0.35 | -1.04 | -1.25 | -0.90 | -1.15 | -1.04 | -1.25 |
| 2016 | 0.16 | 1.41 | 1.21 | 1.25 | 1.00 | 1.41 | 1.21 |
| 2017 | 0.88 | -1.26 | -1.52 | -1.76 | -2.10 | -1.26 | -1.52 |
| 2018 | 0.77 | 0.93 | 0.77 | 1.13 | 0.85 | 0.93 | 0.77 |
| 2019 | -0.06 | -1.33 | -1.46 | -1.26 | -1.42 | -1.33 | -1.46 |
| 2020 | -0.65 | -0.82 | -0.98 | -1.03 | -1.21 | -0.82 | -0.98 |
| 2021 | -0.48 | 1.35 | 1.21 | 0.92 | 0.75 | 1.35 | 1.21 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.19

- Top 1% of name-days: 282% of the gross P&L (51% of the absolute contributions); top 10 names: 161%.
- Returns clipped at ±30%: gross Sharpe 0.18 (return a year 0.55% against 0.60%).
- Against the market: long side 0.26% a year (Sharpe 0.10), short side 0.33% (Sharpe 0.13; positive = its names lagged the market); long share 45%. Raw: long 8.09%, short -7.49%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 71% | 0.42% | 0.19 | 0.29 |
| mid | -18% | -0.11% | -0.05 | 0.28 |
| high | 47% | 0.28% | 0.14 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RUN@2015-08-05 | RUN | -0.491% | -82.3% | 1033 |
| AMD@2004-01-02 | AMD | 0.320% | 53.6% | 1265 |
| SI@2019-11-07 | SI | 0.310% | 52.0% | 232 |
| EBIX@2004-01-02 | EBIX | 0.280% | 46.9% | 2250 |
| VLY@2004-01-02 | VLY | 0.237% | 39.7% | 2250 |
| CRMT@2004-01-02 | CRMT | 0.227% | 38.1% | 1198 |
| GS@2004-01-02 | GS | 0.219% | 36.6% | 2250 |
| NPO@2004-01-02 | NPO | 0.209% | 35.0% | 2250 |
| CWH@2016-10-07 | CWH | -0.182% | -30.4% | 803 |
| CJES@2011-07-29 | CJES | -0.171% | -28.6% | 818 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-02-22 | EBIX@2004-01-02 | EBIX | 0.03164 | -39.9% | -1.2621% | -21.2% |  |
| 2020-11-09 | EBIX@2004-01-02 | EBIX | 0.02954 | 35.8% | 1.0572% | 17.7% |  |
| 2012-05-03 | GMCR@2004-01-02 | GMCR | -0.01855 | -47.8% | 0.8859% | 14.9% |  |
| 2020-03-18 | ASF@2004-01-02 | NSP | -0.02740 | -31.0% | 0.8504% | 14.3% |  |
| 2016-11-04 | MDCA@2004-01-02 | MDCA | -0.01336 | -59.5% | 0.7951% | 13.3% |  |
| 2020-11-06 | TTD@2016-09-21 | TTD | -0.02905 | 26.6% | -0.7722% | -13.0% |  |
| 2021-02-23 | EBIX@2004-01-02 | EBIX | 0.03152 | -23.9% | -0.7544% | -12.7% |  |
| 2019-08-08 | AMD@2004-01-02 | AMD | 0.04548 | 16.2% | 0.7369% | 12.4% |  |
| 2020-03-18 | ARC@2004-02-12 | HTH | 0.02741 | -26.5% | -0.7270% | -12.2% |  |
| 2021-01-27 | EBIX@2004-01-02 | EBIX | 0.03277 | 21.8% | 0.7140% | 12.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.13

- Top 1% of name-days: 344% of the gross P&L (52% of the absolute contributions); top 10 names: 237%.
- Returns clipped at ±30%: gross Sharpe 0.12 (return a year 0.39% against 0.42%).
- Against the market: long side -0.17% a year (Sharpe -0.06), short side 0.58% (Sharpe 0.23; positive = its names lagged the market); long share -41%. Raw: long 7.45%, short -7.03%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 187% | 0.78% | 0.35 | 0.29 |
| mid | -61% | -0.25% | -0.12 | 0.28 |
| high | -26% | -0.11% | -0.05 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RUN@2015-08-05 | RUN | -0.464% | -110.5% | 995 |
| EBIX@2004-01-02 | EBIX | 0.348% | 83.0% | 2212 |
| SI@2019-11-07 | SI | 0.346% | 82.4% | 232 |
| AMD@2004-01-02 | AMD | 0.282% | 67.1% | 1227 |
| VLY@2004-01-02 | VLY | 0.258% | 61.4% | 2212 |
| CRMT@2004-01-02 | CRMT | 0.231% | 55.1% | 1198 |
| NPO@2004-01-02 | NPO | 0.228% | 54.4% | 2212 |
| TTD@2016-09-21 | TTD | -0.218% | -52.0% | 765 |
| CJES@2011-07-29 | CJES | -0.186% | -44.3% | 818 |
| GS@2004-01-02 | GS | 0.170% | 40.5% | 2212 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-02-22 | EBIX@2004-01-02 | EBIX | 0.02836 | -39.9% | -1.1313% | -27.0% |  |
| 2020-11-09 | EBIX@2004-01-02 | EBIX | 0.03028 | 35.8% | 1.0837% | 25.8% |  |
| 2020-03-09 | MUR@2004-01-02 | MUR | 0.02437 | -42.5% | -1.0359% | -24.7% |  |
| 2012-05-03 | GMCR@2004-01-02 | GMCR | -0.01874 | -47.8% | 0.8948% | 21.3% |  |
| 2020-11-06 | TTD@2016-09-21 | TTD | -0.03016 | 26.6% | -0.8016% | -19.1% |  |
| 2016-11-04 | MDCA@2004-01-02 | MDCA | -0.01327 | -59.5% | 0.7897% | 18.8% |  |
| 2020-03-18 | CRMT@2004-01-02 | CRMT | 0.02225 | -35.2% | -0.7840% | -18.7% |  |
| 2020-03-18 | ASF@2004-01-02 | NSP | -0.02460 | -31.0% | 0.7635% | 18.2% |  |
| 2021-01-27 | EBIX@2004-01-02 | EBIX | 0.03287 | 21.8% | 0.7162% | 17.1% |  |
| 2021-02-02 | EBIX@2004-01-02 | EBIX | 0.03192 | -21.8% | -0.6951% | -16.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.02 | -0.22 | -0.12 |

## Trials

Trials in this window, every evaluation counted: **31,740**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
