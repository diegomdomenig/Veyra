# r2_sh3_svr_band_decomposition__slow_large

SH3: one frequency band of the off-exchange short ratio; E_h = exponentially weighted mean (truncated at min(6h, 1,000) sessions, 940 on dsv; valid days only) of q* = logit FINRA short ratio SV/TV minus its daily median; fast = E2 - E10, mid = E10 - E42, slow = E42 - E168, base = E168 ⟂ K (SH1's structural controls); raw = -band; FINRA files and bars through t-1; slow band, traded in the more liquid half only (63-session dollar volume through t-1; hold 5).

Family SH, catalogue idea SH3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.29** |
| Sharpe, gross, unsmoothed | 1.29 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.11 / 1.11 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.35 / 1.35 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 20% / 11% / 10% |
| rank IC (1 session ahead), mean | 0.0010 |
| IC information ratio, annualised | 0.60 |
| IC t-stat (Newey-West, 10 lags) | 1.82 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0013 / 1.78 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 4.11 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 1.20 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.72 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.57 |
| Sharpe, net, traded one session later | 0.70 |
| Sharpe, net of the cost model ($100M) | 0.60 |
| annual return, net of 5 bps | 1.03% |
| daily turnover | 3.6% |
| cost-model cost a year | 0.62% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.61% / 1.15% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.29 | 1.11 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.29 | 1.11 |
| residual Sharpe after momentum and reversal | 1.11 | 1.06 |
| Sharpe, gross, returns clipped at ±30% | 1.35 | 1.15 |
| rank IC x 100 | 0.10 | 0.12 |
| IC t-stat | 1.82 | 1.83 |
| P&L t-stat, gross, unsmoothed | 4.11 | 3.59 |
| Sharpe, gross, best-net half-life | 1.20 | 1.03 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.72 | 0.64 |
| best-net half-life | 5 | 5 |
| style R² | 0.13 | 0.20 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.29 | **1.11** | 0.06 | 0.08 | 0.07 |
| unsmoothed (h0) | 1.29 | 1.11 | 0.06 | 0.08 | 0.07 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.08 | 0.01 | -0.05 | 0.03 | 0.08 | 0.14 | -0.22 | -0.02 | 0.13 | -0.05 | 0.01 | -0.04 | 0.03 | 0.06 | 0.13 | 0.49 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.57 | 1.29 | 0.85% | 0.81% | 6.4% |
| 2 | 0.69 | 1.23 | 1.00% | 0.54% | 4.3% |
| 5 | 0.72 | 1.20 | 1.03% | 0.45% | 3.6% |
| 10 | 0.71 | 1.15 | 1.01% | 0.39% | 3.1% |
| 20 | 0.69 | 1.11 | 0.97% | 0.34% | 2.7% |
| 40 | 0.67 | 1.06 | 0.95% | 0.31% | 2.4% |
| 60 | 0.65 | 1.04 | 0.93% | 0.29% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.10 | 0.09 | 0.10 | 0.10 | 0.09 | 0.09 | 0.10 | 0.09 | 0.07 | 0.07 | 0.08 | 0.06 | 0.05 | 0.06 | 0.05 | 0.04 | 0.04 | 0.04 | 0.04 | 0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.25 | 2.79 | 1.84 | 2.79 | 1.84 | 2.64 | 2.03 |
| 2013 | 0.25 | 1.67 | 0.66 | 1.67 | 0.66 | 1.32 | 0.70 |
| 2014 | 0.38 | 2.29 | 1.29 | 2.29 | 1.29 | 1.85 | 1.23 |
| 2015 | 0.02 | 0.08 | -0.77 | 0.08 | -0.77 | -0.05 | -0.61 |
| 2016 | 0.08 | 1.21 | 0.47 | 1.21 | 0.47 | 1.10 | 0.60 |
| 2017 | 0.08 | 3.07 | 2.22 | 3.07 | 2.22 | 2.91 | 2.36 |
| 2018 | -0.08 | 1.06 | 0.27 | 1.06 | 0.27 | 1.10 | 0.54 |
| 2019 | -0.09 | 0.32 | -0.46 | 0.32 | -0.46 | 0.49 | -0.06 |
| 2020 | 0.01 | -0.10 | -0.50 | -0.10 | -0.50 | -0.31 | -0.61 |
| 2021 | 0.05 | 2.68 | 2.05 | 2.68 | 2.05 | 2.97 | 2.51 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.29

- Top 1% of name-days: 20% of the gross P&L (11% of the absolute contributions); top 10 names: 10%.
- Returns clipped at ±30%: gross Sharpe 1.35 (return a year 1.95% against 1.90%).
- Against the market: long side 0.72% a year (Sharpe 0.40), short side 1.22% (Sharpe 0.69; positive = its names lagged the market); long share 37%. Raw: long 8.55%, short -6.65%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -0% | -0.00% | -0.05 | 0.00 |
| mid | 23% | 0.44% | 0.44 | 0.35 |
| high | 77% | 1.46% | 1.28 | 0.65 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CLR@2007-05-15 | CLR | -0.072% | -3.8% | 2517 |
| IMMU@2004-01-02 |  | 0.046% | 2.4% | 749 |
| TSLA@2010-06-29 | TSLA | 0.044% | 2.3% | 2517 |
| IPOA@2017-09-29 | SPCE | -0.041% | -2.2% | 518 |
| MRO@2004-01-02 | MRO | 0.040% | 2.1% | 2452 |
| X@2004-01-02 | X | 0.037% | 1.9% | 2517 |
| RIG@2004-01-02 | RIG | 0.036% | 1.9% | 1949 |
| APPY@2007-08-28 | RIOT | 0.036% | 1.9% | 317 |
| TCK@2006-06-29 | TECK | 0.036% | 1.9% | 2432 |
| FSLR@2006-11-17 | FSLR | 0.035% | 1.8% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00086 | 295.4% | -0.2553% | -1.3% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | 0.00224 | -92.8% | -0.2074% | -1.1% | yes |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00103 | 199.7% | 0.2058% | 1.1% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00165 | 112.2% | -0.1845% | -1.0% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00131 | 140.1% | 0.1838% | 1.0% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00168 | 98.0% | 0.1645% | 0.9% |  |
| 2020-12-07 | KODK@2013-11-01 | KODK | -0.00238 | 59.9% | -0.1427% | -0.8% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00168 | -84.5% | 0.1421% | 0.7% | yes |
| 2019-01-24 | PCG@2004-01-02 | PCG | -0.00186 | 74.6% | -0.1385% | -0.7% |  |
| 2019-06-17 | ARRY@2004-01-02 | ARRY | 0.00224 | 56.9% | 0.1277% | 0.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.34 | 0.03 | 0.18 |

## Trials

Trials in this window, every evaluation counted: **25,342**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
