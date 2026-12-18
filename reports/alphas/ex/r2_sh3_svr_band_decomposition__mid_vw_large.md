# r2_sh3_svr_band_decomposition__mid_vw_large

SH3: one frequency band of the off-exchange short ratio; E_h = exponentially weighted mean (truncated at min(6h, 1,000) sessions, 940 on dsv; valid days only) of q* = logit FINRA short ratio SV/TV minus its daily median; fast = E2 - E10, mid = E10 - E42, slow = E42 - E168, base = E168 ⟂ K (SH1's structural controls); raw = -band; FINRA files and bars through t-1; volume-weighted mid band, more liquid half only.

Family SH, catalogue idea SH3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.11** |
| Sharpe, gross, unsmoothed | 1.11 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.93 / 0.93 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.18 / 1.18 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 15% / 11% / 6% |
| rank IC (1 session ahead), mean | 0.0011 |
| IC information ratio, annualised | 0.77 |
| IC t-stat (Newey-West, 10 lags) | 2.29 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0020 / 2.85 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.41 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.78 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.29 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.75 |
| Sharpe, net, traded one session later | 0.27 |
| Sharpe, net of the cost model ($100M) | 0.15 |
| annual return, net of 5 bps | 0.43% |
| daily turnover | 3.7% |
| cost-model cost a year | 0.68% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.67% / 0.51% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.86.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.11 | 1.02 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.11 | 1.02 |
| residual Sharpe after momentum and reversal | 0.93 | 0.90 |
| Sharpe, gross, returns clipped at ±30% | 1.18 | 1.08 |
| rank IC x 100 | 0.11 | 0.10 |
| IC t-stat | 2.29 | 1.86 |
| P&L t-stat, gross, unsmoothed | 3.41 | 3.20 |
| Sharpe, gross, best-net half-life | 0.78 | 0.67 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.29 | 0.29 |
| best-net half-life | 60 | 60 |
| style R² | 0.14 | 0.24 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.11 | **0.93** | 0.04 | 0.07 | 0.06 |
| unsmoothed (h0) | 1.11 | 0.93 | 0.04 | 0.07 | 0.06 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.10 | -0.12 | 0.02 | -0.06 | 0.05 | 0.05 | 0.21 | -0.17 | -0.02 | 0.09 | -0.06 | 0.01 | -0.05 | 0.00 | 0.04 | 0.14 | 0.10 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.75 | 1.11 | -0.96% | 2.13% | 16.9% |
| 2 | -0.37 | 0.81 | -0.47% | 1.26% | 10.0% |
| 5 | -0.17 | 0.76 | -0.22% | 0.96% | 7.6% |
| 10 | -0.04 | 0.73 | -0.05% | 0.77% | 6.1% |
| 20 | 0.06 | 0.70 | 0.09% | 0.62% | 5.0% |
| 40 | 0.21 | 0.75 | 0.30% | 0.52% | 4.1% |
| 60 | 0.29 | 0.78 | 0.43% | 0.47% | 3.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.11 | 0.09 | 0.07 | 0.06 | 0.06 | 0.08 | 0.06 | 0.05 | 0.06 | 0.06 | 0.05 | 0.06 | 0.06 | 0.07 | 0.09 | 0.07 | 0.09 | 0.08 | 0.08 | 0.10 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.30 | 2.41 | 0.28 | 2.41 | 0.28 | 2.27 | 1.69 |
| 2013 | 0.63 | 3.67 | 1.04 | 3.67 | 1.04 | 1.19 | 0.55 |
| 2014 | 0.48 | 2.83 | 0.67 | 2.83 | 0.67 | 0.93 | 0.33 |
| 2015 | 0.14 | 1.94 | -0.44 | 1.94 | -0.44 | 0.14 | -0.46 |
| 2016 | -0.04 | 0.09 | -1.84 | 0.09 | -1.84 | 1.03 | 0.51 |
| 2017 | 0.09 | 1.83 | -0.37 | 1.83 | -0.37 | 1.85 | 1.27 |
| 2018 | -0.10 | -0.26 | -2.04 | -0.26 | -2.04 | 0.52 | -0.06 |
| 2019 | -0.18 | -0.50 | -2.21 | -0.50 | -2.21 | 0.42 | -0.09 |
| 2020 | 0.06 | 0.73 | -0.51 | 0.73 | -0.51 | -0.96 | -1.29 |
| 2021 | -0.25 | -0.05 | -1.56 | -0.05 | -1.56 | 1.85 | 1.48 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.11

- Top 1% of name-days: 15% of the gross P&L (11% of the absolute contributions); top 10 names: 6%.
- Returns clipped at ±30%: gross Sharpe 1.18 (return a year 1.47% against 1.42%).
- Against the market: long side 0.99% a year (Sharpe 0.55), short side 0.42% (Sharpe 0.24; positive = its names lagged the market); long share 70%. Raw: long 8.85%, short -7.43%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -0% | -0.00% | -0.09 | 0.00 |
| mid | 11% | 0.15% | 0.17 | 0.36 |
| high | 89% | 1.27% | 1.25 | 0.64 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| IPOA@2017-09-29 | SPCE | -0.051% | -3.6% | 518 |
| SLCA@2012-02-01 | SLCA | 0.047% | 3.4% | 1477 |
| IST@2004-01-02 | MT | 0.047% | 3.3% | 2369 |
| PII@2004-01-02 | PII | 0.046% | 3.2% | 2517 |
| CLR@2007-05-15 | CLR | -0.045% | -3.2% | 2517 |
| ICPT@2012-10-11 | ICPT | 0.043% | 3.1% | 1721 |
| COTY@2013-06-13 | COTY | -0.043% | -3.0% | 1505 |
| HP@2004-01-02 | HP | 0.042% | 2.9% | 2226 |
| APA@2004-01-02 | APA | -0.037% | -2.6% | 2495 |
| CVNA@2017-04-28 | CVNA | 0.037% | 2.6% | 889 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00120 | 295.4% | -0.3555% | -2.5% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00162 | 99.8% | 0.1621% | 1.1% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | 0.00183 | 87.0% | 0.1593% | 1.1% |  |
| 2018-04-09 | AVXS@2016-02-11 | AVXS | -0.00190 | 81.6% | -0.1553% | -1.1% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00103 | 140.1% | 0.1441% | 1.0% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | -0.00183 | 74.6% | -0.1363% | -1.0% |  |
| 2020-02-20 | STMP@2004-01-02 | STMP | -0.00199 | 65.5% | -0.1307% | -0.9% |  |
| 2012-08-03 | NITE@2004-01-02 | KCG | 0.00229 | 57.0% | 0.1304% | 0.9% |  |
| 2015-01-12 | TKMR@2010-11-15 | TKMR | -0.00210 | 57.2% | -0.1201% | -0.8% |  |
| 2018-11-02 | PBYI@2012-10-19 | PBYI | 0.00241 | -48.0% | -0.1158% | -0.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.95 | 0.02 | 0.30 |

## Trials

Trials in this window, every evaluation counted: **26,098**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
