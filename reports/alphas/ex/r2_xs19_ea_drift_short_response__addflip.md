# r2_xs19_ea_drift_short_response__addflip

SEC seasonal surprise S (XS18's mean z of a new eps_sue / revenue_sue) from a+3, conf = -sign(S) rk(AS), AS = mean abnormal FINRA short ratio Z_63(q*) over the trade dates a .. a+2; additive S + 2 rk(AS) (base plus the negated short control).

Family XS, catalogue idea XS19; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.72** |
| Sharpe, gross, unsmoothed | 0.52 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.56 / 0.34 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.76 / 0.58 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -19% / 13% / -1% |
| rank IC (1 session ahead), mean | 0.0022 |
| IC information ratio, annualised | 1.40 |
| IC t-stat (Newey-West, 10 lags) | 4.31 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0039 / 3.67 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.62 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.64 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.31 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.24 |
| Sharpe, net, traded one session later | 0.31 |
| Sharpe, net of the cost model ($100M) | 0.02 |
| annual return, net of 5 bps | 0.61% |
| daily turnover | 3.1% |
| cost-model cost a year | 0.97% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.25% / -0.00% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.72 | 0.59 |
| best-gross half-life | 20 | 10 |
| Sharpe, gross, unsmoothed | 0.52 | 0.49 |
| residual Sharpe after momentum and reversal | 0.56 | 0.67 |
| Sharpe, gross, returns clipped at ±30% | 0.76 | 0.66 |
| rank IC x 100 | 0.22 | 0.28 |
| IC t-stat | 4.31 | 5.04 |
| P&L t-stat, gross, unsmoothed | 1.62 | 1.50 |
| Sharpe, gross, best-net half-life | 0.64 | 0.45 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.31 | 0.20 |
| best-net half-life | 60 | 60 |
| style R² | 0.58 | 0.65 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.72 | **0.56** | 0.23 | 0.02 | 0.38 |
| unsmoothed (h0) | 0.52 | 0.34 | 0.20 | 0.04 | 0.17 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.00 | -0.06 | 0.24 | 0.06 | -0.08 | 0.10 | 0.59 | -0.07 | 0.47 | 0.00 | -0.38 | -0.39 | -0.26 | -0.31 | 0.50 | 0.58 | 0.11 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.80 | 0.52 | -1.79% | 2.70% | 21.4% |
| 2 | -0.44 | 0.49 | -0.92% | 1.72% | 13.6% |
| 5 | -0.21 | 0.55 | -0.38% | 1.15% | 9.1% |
| 10 | 0.08 | 0.69 | 0.13% | 0.76% | 6.0% |
| 20 | 0.24 | 0.72 | 0.41% | 0.55% | 4.4% |
| 40 | 0.30 | 0.67 | 0.55% | 0.44% | 3.5% |
| 60 | 0.31 | 0.64 | 0.61% | 0.40% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.22 | 0.24 | 0.23 | 0.24 | 0.21 | 0.20 | 0.20 | 0.18 | 0.19 | 0.20 | 0.20 | 0.19 | 0.17 | 0.16 | 0.15 | 0.16 | 0.18 | 0.13 | 0.13 | 0.14 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.09 | 1.17 | 0.54 | 1.30 | -0.20 | 0.72 | 0.27 |
| 2013 | -0.09 | -1.14 | -2.02 | -0.84 | -2.89 | -1.63 | -2.25 |
| 2014 | -0.15 | 1.62 | 0.91 | -0.54 | -2.29 | 1.82 | 1.29 |
| 2015 | 0.42 | 1.50 | 1.06 | 1.56 | 0.28 | 1.70 | 1.37 |
| 2016 | 0.25 | -1.17 | -1.65 | -1.58 | -3.14 | -1.40 | -1.72 |
| 2017 | 0.37 | 2.11 | 1.48 | 2.00 | 0.66 | 1.44 | 0.95 |
| 2018 | 0.54 | 0.96 | 0.35 | 0.95 | -0.55 | 1.52 | 1.12 |
| 2019 | 0.18 | -0.38 | -0.88 | -0.33 | -1.79 | -0.22 | -0.57 |
| 2020 | 0.29 | 1.54 | 1.22 | 1.47 | 0.50 | 1.79 | 1.57 |
| 2021 | 0.27 | 0.67 | 0.31 | 0.07 | -0.88 | 0.28 | 0.03 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.72

- Top 1% of name-days: -19% of the gross P&L (13% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe 0.76 (return a year 1.24% against 1.21%).
- Against the market: long side 1.13% a year (Sharpe 0.96), short side 0.06% (Sharpe 0.06; positive = its names lagged the market); long share 95%. Raw: long 9.01%, short -7.80%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 33% | 0.39% | 0.48 | 0.32 |
| mid | 53% | 0.64% | 0.67 | 0.34 |
| high | 14% | 0.17% | 0.19 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.135% | -11.2% | 2203 |
| STRP@2013-08-01 |  | -0.059% | -4.9% | 555 |
| NVAX@2004-01-02 | NVAX | -0.052% | -4.3% | 916 |
| ZGNX@2010-11-23 | ZGNX | 0.046% | 3.8% | 1543 |
| SQ@2015-11-19 | SQ | 0.038% | 3.1% | 1171 |
| VEEV@2013-10-16 | VEEV | 0.037% | 3.1% | 1783 |
| SGRY@2015-10-01 | SGRY | 0.030% | 2.5% | 458 |
| TSE@2014-06-12 | TSE | 0.029% | 2.4% | 1466 |
| DVAX@2004-02-19 | DVAX | 0.028% | 2.3% | 982 |
| SPLK@2012-04-19 | SPLK | 0.028% | 2.3% | 2160 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.00383 | 134.8% | -0.5168% | -4.3% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00384 | 92.7% | -0.3564% | -3.0% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00185 | 151.2% | -0.2795% | -2.3% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00120 | 230.9% | 0.2762% | 2.3% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00138 | 193.5% | 0.2670% | 2.2% |  |
| 2021-01-29 | GME@2004-01-02 | GME | -0.00373 | 67.9% | -0.2532% | -2.1% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00146 | 172.2% | 0.2509% | 2.1% |  |
| 2021-02-02 | GME@2004-01-02 | GME | -0.00366 | -60.0% | 0.2198% | 1.8% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00216 | 98.0% | 0.2117% | 1.8% |  |
| 2021-01-13 | GME@2004-01-02 | GME | -0.00357 | 57.4% | -0.2050% | -1.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.52

- Top 1% of name-days: 32% of the gross P&L (20% of the absolute contributions); top 10 names: -10%.
- Returns clipped at ±30%: gross Sharpe 0.58 (return a year 1.25% against 1.16%).
- Against the market: long side 0.99% a year (Sharpe 0.45), short side 0.17% (Sharpe 0.08; positive = its names lagged the market); long share 86%. Raw: long 8.87%, short -7.71%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 70% | 0.82% | 0.60 | 0.31 |
| mid | -4% | -0.05% | -0.04 | 0.32 |
| high | 34% | 0.40% | 0.28 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.283% | -24.4% | 976 |
| RECN@2004-01-02 | RGP | 0.132% | 11.4% | 1110 |
| ADBE@2004-01-02 | ADBE | 0.111% | 9.6% | 1201 |
| STRP@2013-08-01 | STRP | -0.106% | -9.1% | 200 |
| LULU@2007-07-30 | LULU | 0.100% | 8.6% | 1188 |
| JOYG@2004-01-02 |  | 0.094% | 8.1% | 652 |
| HOME@2016-08-04 | HOME | 0.093% | 8.1% | 302 |
| FIZ@2004-01-02 | FIZZ | -0.093% | -8.0% | 491 |
| NX@2008-04-24 | NX | -0.084% | -7.2% | 1104 |
| PDCO@2004-01-02 | PDCO | -0.075% | -6.5% | 1194 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00644 | 151.2% | -0.9736% | -8.4% |  |
| 2021-01-27 | CVM@2004-01-02 | CVM | -0.00986 | 72.5% | -0.7150% | -6.2% |  |
| 2021-01-13 | GME@2004-01-02 | GME | -0.01105 | 57.4% | -0.6339% | -5.5% |  |
| 2020-01-21 | CVM@2004-01-02 | CVM | 0.02363 | 22.9% | 0.5418% | 4.7% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00535 | 92.7% | -0.4958% | -4.3% |  |
| 2021-04-22 | OCGN@2019-09-30 | OCGN | -0.00989 | 42.9% | -0.4243% | -3.7% |  |
| 2015-01-07 | AMBA@2012-10-10 | AMBA | 0.03052 | 13.5% | 0.4109% | 3.5% |  |
| 2019-07-10 | SGH@2017-05-24 | SGH | -0.01515 | 24.8% | -0.3759% | -3.2% |  |
| 2019-10-10 | ADTN@2004-01-02 | ADTN | 0.01860 | -19.2% | -0.3581% | -3.1% |  |
| 2012-01-18 | APOL@2004-01-02 | APOL | -0.05617 | -6.4% | 0.3572% | 3.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.27 | 0.11 | 0.26 |

## Trials

Trials in this window, every evaluation counted: **35,310**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
