# r2_sh3_svr_band_decomposition__fast_large

SH3: one frequency band of the off-exchange short ratio; E_h = exponentially weighted mean (truncated at min(6h, 1,000) sessions, 940 on dsv; valid days only) of q* = logit FINRA short ratio SV/TV minus its daily median; fast = E2 - E10, mid = E10 - E42, slow = E42 - E168, base = E168 ⟂ K (SH1's structural controls); raw = -band; FINRA files and bars through t-1; fast band, traded in the more liquid half only.

Family SH, catalogue idea SH3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.37** |
| Sharpe, gross, unsmoothed | 1.37 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.26 / 1.26 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.40 / 1.40 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 39% / 11% / 8% |
| rank IC (1 session ahead), mean | 0.0014 |
| IC information ratio, annualised | 1.02 |
| IC t-stat (Newey-West, 10 lags) | 3.22 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0020 / 3.19 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 4.44 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.58 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.28 |
| Sharpe, net of 5 bps/side, best-gross half-life | -3.94 |
| Sharpe, net, traded one session later | -0.32 |
| Sharpe, net of the cost model ($100M) | -0.64 |
| annual return, net of 5 bps | -0.49% |
| daily turnover | 10.1% |
| cost-model cost a year | 1.91% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.85% / 0.17% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.37 | 1.29 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.37 | 1.29 |
| residual Sharpe after momentum and reversal | 1.26 | 1.24 |
| Sharpe, gross, returns clipped at ±30% | 1.40 | 1.33 |
| rank IC x 100 | 0.14 | 0.16 |
| IC t-stat | 3.22 | 3.33 |
| P&L t-stat, gross, unsmoothed | 4.44 | 4.28 |
| Sharpe, gross, best-net half-life | 0.58 | 0.60 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.28 | -0.14 |
| best-net half-life | 60 | 60 |
| style R² | 0.08 | 0.10 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.37 | **1.26** | 0.00 | 0.05 | 0.03 |
| unsmoothed (h0) | 1.37 | 1.26 | 0.00 | 0.05 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.15 | -0.16 | -0.09 | -0.02 | 0.04 | -0.04 | 0.00 | -0.11 | -0.06 | 0.14 | -0.04 | 0.02 | -0.01 | 0.02 | -0.01 | 0.08 | -0.40 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.94 | 1.37 | -4.85% | 6.30% | 50.0% |
| 2 | -2.16 | 0.71 | -2.72% | 3.36% | 26.7% |
| 5 | -1.61 | 0.50 | -2.09% | 2.48% | 19.7% |
| 10 | -1.19 | 0.48 | -1.60% | 2.00% | 15.9% |
| 20 | -0.79 | 0.51 | -1.15% | 1.65% | 13.1% |
| 40 | -0.47 | 0.54 | -0.75% | 1.39% | 11.0% |
| 60 | -0.28 | 0.58 | -0.49% | 1.27% | 10.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.14 | 0.02 | -0.04 | -0.06 | -0.02 | -0.01 | -0.05 | -0.07 | -0.01 | 0.02 | -0.01 | 0.02 | -0.04 | 0.02 | 0.03 | 0.00 | 0.00 | -0.02 | 0.01 | -0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.12 | 0.53 | -5.63 | 0.53 | -5.63 | 1.27 | 0.55 |
| 2013 | 0.39 | 2.97 | -3.93 | 2.97 | -3.93 | 3.19 | 1.81 |
| 2014 | 0.47 | 3.07 | -3.09 | 3.07 | -3.09 | 1.01 | -0.15 |
| 2015 | 0.37 | 2.51 | -3.46 | 2.51 | -3.46 | 0.75 | -0.41 |
| 2016 | 0.00 | 2.24 | -3.08 | 2.24 | -3.08 | 0.07 | -0.96 |
| 2017 | 0.32 | 1.91 | -4.58 | 1.91 | -4.58 | 0.86 | -0.33 |
| 2018 | -0.19 | 0.04 | -5.16 | 0.04 | -5.16 | 0.42 | -0.51 |
| 2019 | -0.17 | -1.22 | -6.64 | -1.22 | -6.64 | -0.14 | -1.07 |
| 2020 | 0.07 | 1.46 | -2.12 | 1.46 | -2.12 | -0.99 | -1.60 |
| 2021 | 0.06 | 0.92 | -3.52 | 0.92 | -3.52 | 0.84 | 0.28 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.37

- Top 1% of name-days: 39% of the gross P&L (11% of the absolute contributions); top 10 names: 8%.
- Returns clipped at ±30%: gross Sharpe 1.40 (return a year 1.68% against 1.69%).
- Against the market: long side 1.15% a year (Sharpe 0.65), short side 0.53% (Sharpe 0.30; positive = its names lagged the market); long share 69%. Raw: long 9.01%, short -7.32%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -0% | -0.00% | -0.39 | 0.00 |
| mid | 40% | 0.67% | 0.77 | 0.36 |
| high | 61% | 1.03% | 1.06 | 0.64 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TCK@2006-06-29 | TECK | 0.056% | 3.3% | 2432 |
| GME@2004-01-02 | GME | 0.056% | 3.3% | 2255 |
| HP@2004-01-02 | HP | 0.055% | 3.2% | 2226 |
| TLRY@2018-07-19 | TLRY | -0.043% | -2.6% | 586 |
| SLCA@2012-02-01 | SLCA | 0.042% | 2.5% | 1477 |
| CNQ@2004-01-02 | CNQ | 0.041% | 2.4% | 2517 |
| RARE@2014-01-31 | RARE | -0.040% | -2.4% | 1054 |
| AXTA@2014-11-12 | AXTA | -0.037% | -2.2% | 1551 |
| ATI@2004-01-02 | ATI | -0.035% | -2.1% | 2012 |
| ADSK@2004-01-02 | ADSK | 0.035% | 2.1% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00207 | 140.1% | 0.2897% | 1.7% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00122 | 199.7% | -0.2442% | -1.4% |  |
| 2021-01-26 | GME@2004-01-02 | GME | 0.00206 | 92.7% | 0.1911% | 1.1% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00162 | 108.0% | 0.1746% | 1.0% |  |
| 2020-03-19 | FLR@2004-01-02 | FLR | -0.00220 | 76.2% | -0.1679% | -1.0% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00056 | 295.4% | 0.1658% | 1.0% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00112 | 134.8% | 0.1507% | 0.9% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00158 | -92.8% | 0.1467% | 0.9% | yes |
| 2019-08-15 | PVTL@2018-04-20 | PVTL | -0.00200 | 68.7% | -0.1376% | -0.8% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.00159 | 85.8% | -0.1368% | -0.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -1.12 | 0.19 | 0.16 |

## Trials

Trials in this window, every evaluation counted: **25,482**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
