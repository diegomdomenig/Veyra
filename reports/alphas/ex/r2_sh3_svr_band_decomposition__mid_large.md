# r2_sh3_svr_band_decomposition__mid_large

SH3: one frequency band of the off-exchange short ratio; E_h = exponentially weighted mean (truncated at min(6h, 1,000) sessions, 940 on dsv; valid days only) of q* = logit FINRA short ratio SV/TV minus its daily median; fast = E2 - E10, mid = E10 - E42, slow = E42 - E168, base = E168 ⟂ K (SH1's structural controls); raw = -band; FINRA files and bars through t-1; mid band, more liquid half only.

Family SH, catalogue idea SH3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.85** |
| Sharpe, gross, unsmoothed | 0.82 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.72 / 0.67 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.97 / 0.94 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 42% / 15% / -8% |
| rank IC (1 session ahead), mean | 0.0007 |
| IC information ratio, annualised | 0.47 |
| IC t-stat (Newey-West, 10 lags) | 1.43 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0014 / 1.92 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.58 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.85 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.37 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.37 |
| Sharpe, net, traded one session later | 0.37 |
| Sharpe, net of the cost model ($100M) | 0.22 |
| annual return, net of 5 bps | 0.55% |
| daily turnover | 3.7% |
| cost-model cost a year | 0.70% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.59% / 0.70% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.85 | 0.76 |
| best-gross half-life | 60 | 0 |
| Sharpe, gross, unsmoothed | 0.82 | 0.76 |
| residual Sharpe after momentum and reversal | 0.72 | 0.65 |
| Sharpe, gross, returns clipped at ±30% | 0.97 | 0.86 |
| rank IC x 100 | 0.07 | 0.08 |
| IC t-stat | 1.43 | 1.43 |
| P&L t-stat, gross, unsmoothed | 2.58 | 2.42 |
| Sharpe, gross, best-net half-life | 0.85 | 0.73 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.37 | 0.34 |
| best-net half-life | 60 | 60 |
| style R² | 0.12 | 0.20 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.85 | **0.72** | 0.06 | 0.04 | 0.04 |
| unsmoothed (h0) | 0.82 | 0.67 | 0.03 | 0.06 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.14 | -0.16 | -0.02 | -0.07 | 0.05 | 0.02 | 0.13 | -0.14 | -0.06 | 0.14 | -0.05 | 0.01 | -0.04 | 0.01 | 0.03 | 0.12 | 0.23 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.02 | 0.82 | -1.34% | 2.18% | 17.3% |
| 2 | -0.54 | 0.59 | -0.72% | 1.26% | 10.0% |
| 5 | -0.30 | 0.59 | -0.40% | 0.95% | 7.5% |
| 10 | -0.12 | 0.62 | -0.17% | 0.76% | 6.1% |
| 20 | 0.05 | 0.67 | 0.06% | 0.62% | 4.9% |
| 40 | 0.24 | 0.78 | 0.35% | 0.52% | 4.1% |
| 60 | 0.37 | 0.85 | 0.55% | 0.47% | 3.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.07 | 0.05 | 0.05 | 0.04 | 0.06 | 0.05 | 0.05 | 0.04 | 0.05 | 0.09 | 0.08 | 0.04 | 0.04 | 0.07 | 0.05 | 0.06 | 0.09 | 0.09 | 0.09 | 0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.21 | 1.60 | 1.03 | 1.46 | -0.85 | 1.60 | 1.03 |
| 2013 | 0.63 | 1.02 | 0.40 | 3.78 | 1.11 | 1.02 | 0.40 |
| 2014 | 0.42 | 1.03 | 0.43 | 2.49 | 0.15 | 1.03 | 0.43 |
| 2015 | 0.12 | -0.25 | -0.80 | 0.79 | -1.44 | -0.25 | -0.80 |
| 2016 | -0.10 | 0.68 | 0.18 | 0.12 | -1.70 | 0.68 | 0.18 |
| 2017 | 0.00 | 2.31 | 1.73 | 1.41 | -0.84 | 2.31 | 1.73 |
| 2018 | -0.12 | 0.87 | 0.29 | -0.08 | -1.88 | 0.87 | 0.29 |
| 2019 | -0.26 | 0.49 | -0.01 | -0.86 | -2.56 | 0.49 | -0.01 |
| 2020 | 0.02 | -0.66 | -1.00 | 0.42 | -0.77 | -0.66 | -1.00 |
| 2021 | -0.23 | 2.48 | 2.09 | 0.29 | -1.09 | 2.48 | 2.09 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.85

- Top 1% of name-days: 42% of the gross P&L (15% of the absolute contributions); top 10 names: -8%.
- Returns clipped at ±30%: gross Sharpe 0.97 (return a year 1.40% against 1.27%).
- Against the market: long side 0.59% a year (Sharpe 0.34), short side 0.70% (Sharpe 0.40; positive = its names lagged the market); long share 46%. Raw: long 8.43%, short -7.16%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 0% | 0.00% | 0.03 | 0.01 |
| mid | 29% | 0.37% | 0.33 | 0.38 |
| high | 70% | 0.89% | 0.76 | 0.61 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CLR@2007-05-15 | CLR | -0.077% | -6.1% | 2517 |
| DFNS@2020-03-23 | IRNT | 0.053% | 4.2% | 41 |
| SQ@2015-11-19 | SQ | -0.051% | -4.0% | 1278 |
| IMMU@2004-01-02 |  | 0.049% | 3.8% | 775 |
| CPE@2004-01-02 | CPE | 0.045% | 3.5% | 1056 |
| PINS@2019-04-18 | PINS | -0.043% | -3.4% | 441 |
| X@2004-01-02 | X | 0.043% | 3.4% | 2517 |
| IPOA@2017-09-29 | SPCE | -0.042% | -3.3% | 518 |
| SVU@2004-01-02 |  | -0.040% | -3.1% | 991 |
| WFR@2004-01-02 | SUNE | -0.039% | -3.1% | 670 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.00254 | 140.1% | -0.3563% | -2.8% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00104 | 295.4% | -0.3064% | -2.4% |  |
| 2021-09-22 | MRIN@2013-03-22 | MRIN | -0.00418 | 61.9% | -0.2586% | -2.0% |  |
| 2021-01-26 | VIR@2019-10-11 | VIR | -0.00283 | 74.3% | -0.2101% | -1.7% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | 0.00212 | -92.8% | -0.1969% | -1.6% | yes |
| 2021-12-16 | DFNS@2020-03-23 | IRNT | -0.00600 | -31.5% | 0.1887% | 1.5% |  |
| 2021-04-22 | OCGN@2019-09-30 | OCGN | 0.00397 | 42.9% | 0.1704% | 1.3% |  |
| 2016-05-16 | ANAC@2010-11-24 | ANAC | -0.00281 | 57.2% | -0.1607% | -1.3% |  |
| 2020-12-07 | KODK@2013-11-01 | KODK | -0.00264 | 59.9% | -0.1581% | -1.2% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | -0.00205 | 74.6% | -0.1528% | -1.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.82

- Top 1% of name-days: -3% of the gross P&L (11% of the absolute contributions); top 10 names: -7%.
- Returns clipped at ±30%: gross Sharpe 0.94 (return a year 1.22% against 1.08%).
- Against the market: long side 0.82% a year (Sharpe 0.46), short side 0.27% (Sharpe 0.15; positive = its names lagged the market); long share 75%. Raw: long 8.67%, short -7.58%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -0% | -0.00% | -0.41 | 0.00 |
| mid | 17% | 0.18% | 0.20 | 0.36 |
| high | 83% | 0.90% | 0.85 | 0.64 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| IPOA@2017-09-29 | SPCE | -0.057% | -5.3% | 518 |
| CLR@2007-05-15 | CLR | -0.056% | -5.1% | 2517 |
| GME@2004-01-02 | GME | 0.055% | 5.0% | 2255 |
| SLCA@2012-02-01 | SLCA | 0.048% | 4.5% | 1477 |
| PII@2004-01-02 | PII | 0.046% | 4.3% | 2517 |
| RH@2012-11-02 | RH | -0.039% | -3.6% | 2054 |
| HP@2004-01-02 | HP | 0.038% | 3.5% | 2226 |
| ARWR@2004-09-03 | ARWR | -0.036% | -3.4% | 856 |
| AVII@2004-01-02 | SRPT | -0.036% | -3.3% | 2232 |
| APA@2004-01-02 | APA | -0.035% | -3.2% | 2495 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00092 | 295.4% | -0.2723% | -2.5% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00169 | 112.2% | -0.1891% | -1.7% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | -0.00243 | 74.6% | -0.1812% | -1.7% |  |
| 2018-04-09 | AVXS@2016-02-11 | AVXS | -0.00218 | 81.6% | -0.1781% | -1.6% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00109 | 134.8% | 0.1476% | 1.4% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.00099 | 140.1% | -0.1391% | -1.3% |  |
| 2020-08-19 | MNTA@2004-06-22 | MNTA | -0.00178 | 69.2% | -0.1232% | -1.1% |  |
| 2021-09-22 | MRIN@2013-03-22 | MRIN | -0.00194 | 61.9% | -0.1198% | -1.1% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | 0.00136 | 87.0% | 0.1181% | 1.1% |  |
| 2021-01-26 | GME@2004-01-02 | GME | 0.00120 | 92.7% | 0.1112% | 1.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.80 | 0.00 | 0.21 |

## Trials

Trials in this window, every evaluation counted: **26,056**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
