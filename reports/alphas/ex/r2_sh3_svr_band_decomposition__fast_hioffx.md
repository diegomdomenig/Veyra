# r2_sh3_svr_band_decomposition__fast_hioffx

SH3: one frequency band of the off-exchange short ratio; E_h = exponentially weighted mean (truncated at min(6h, 1,000) sessions, 940 on dsv; valid days only) of q* = logit FINRA short ratio SV/TV minus its daily median; fast = E2 - E10, mid = E10 - E42, slow = E42 - E168, base = E168 ⟂ K (SH1's structural controls); raw = -band; FINRA files and bars through t-1; fast band, traded among names with an above-median 21-session off-exchange share only (catalogue: a jump there is wholesalers filling retail buys).

Family SH, catalogue idea SH3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.87** |
| Sharpe, gross, unsmoothed | 0.87 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.82 / 0.82 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.05 / 1.05 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 57% / 11% / -22% |
| rank IC (1 session ahead), mean | 0.0001 |
| IC information ratio, annualised | 0.07 |
| IC t-stat (Newey-West, 10 lags) | 0.19 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0003 / 0.46 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.62 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.20 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.56 |
| Sharpe, net of 5 bps/side, best-gross half-life | -3.33 |
| Sharpe, net, traded one session later | -0.63 |
| Sharpe, net of the cost model ($100M) | -1.94 |
| annual return, net of 5 bps | -1.01% |
| daily turnover | 8.9% |
| cost-model cost a year | 3.60% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.83% / -0.48% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.87 | 0.84 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.87 | 0.84 |
| residual Sharpe after momentum and reversal | 0.82 | 0.83 |
| Sharpe, gross, returns clipped at ±30% | 1.05 | 1.00 |
| rank IC x 100 | 0.01 | 0.02 |
| IC t-stat | 0.19 | 0.34 |
| P&L t-stat, gross, unsmoothed | 2.62 | 2.52 |
| Sharpe, gross, best-net half-life | 0.20 | 0.26 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.56 | -0.41 |
| best-net half-life | 60 | 60 |
| style R² | 0.06 | 0.08 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.87 | **0.82** | -0.00 | 0.03 | 0.00 |
| unsmoothed (h0) | 0.87 | 0.82 | -0.00 | 0.03 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.12 | -0.13 | -0.08 | 0.03 | 0.01 | 0.00 | -0.06 | -0.11 | -0.07 | 0.12 | -0.00 | 0.00 | 0.04 | 0.02 | -0.01 | 0.06 | -0.69 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.33 | 0.87 | -5.06% | 6.14% | 48.7% |
| 2 | -1.97 | 0.46 | -2.93% | 3.36% | 26.6% |
| 5 | -1.61 | 0.25 | -2.34% | 2.45% | 19.5% |
| 10 | -1.25 | 0.24 | -1.83% | 1.92% | 15.2% |
| 20 | -0.93 | 0.24 | -1.40% | 1.51% | 12.0% |
| 40 | -0.68 | 0.22 | -1.12% | 1.24% | 9.8% |
| 60 | -0.56 | 0.20 | -1.01% | 1.13% | 8.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.01 | 0.01 | -0.05 | -0.05 | -0.07 | -0.08 | -0.08 | -0.11 | -0.09 | -0.10 | -0.03 | -0.07 | -0.03 | -0.03 | -0.02 | -0.05 | -0.02 | 0.04 | 0.02 | 0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.16 | 2.76 | -2.28 | 2.76 | -2.28 | 0.63 | -0.11 |
| 2013 | 0.17 | 1.78 | -3.75 | 1.78 | -3.75 | 1.22 | 0.13 |
| 2014 | 0.25 | 1.14 | -3.42 | 1.14 | -3.42 | 0.48 | -0.18 |
| 2015 | 0.49 | 2.69 | -2.48 | 2.69 | -2.48 | 0.04 | -0.88 |
| 2016 | -0.11 | 1.33 | -3.14 | 1.33 | -3.14 | -0.11 | -1.19 |
| 2017 | 0.28 | 2.45 | -2.52 | 2.45 | -2.52 | -0.30 | -1.22 |
| 2018 | -0.26 | -0.20 | -4.56 | -0.20 | -4.56 | 0.05 | -0.80 |
| 2019 | -0.32 | -1.08 | -5.02 | -1.08 | -5.02 | -0.13 | -0.87 |
| 2020 | -0.26 | -0.34 | -3.09 | -0.34 | -3.09 | -0.46 | -1.07 |
| 2021 | -0.29 | 0.19 | -3.47 | 0.19 | -3.47 | 0.71 | 0.13 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.87

- Top 1% of name-days: 57% of the gross P&L (11% of the absolute contributions); top 10 names: -22%.
- Returns clipped at ±30%: gross Sharpe 1.05 (return a year 1.51% against 1.32%).
- Against the market: long side 1.39% a year (Sharpe 0.90), short side -0.08% (Sharpe -0.05; positive = its names lagged the market); long share 106%. Raw: long 9.26%, short -7.94%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 5% | 0.06% | 0.07 | 0.34 |
| mid | 37% | 0.49% | 0.51 | 0.36 |
| high | 58% | 0.77% | 1.04 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MGNX@2013-10-10 | MGNX | -0.066% | -5.0% | 1180 |
| GME@2004-01-02 | GME | 0.053% | 4.0% | 1828 |
| KPTI@2013-11-06 | KPTI | -0.051% | -3.9% | 1619 |
| LXU@2004-01-02 | LXU | -0.046% | -3.5% | 981 |
| STRP@2013-08-01 |  | -0.046% | -3.5% | 502 |
| ESPR@2013-06-26 | ESPR | -0.046% | -3.5% | 1640 |
| DBD@2004-01-02 | DBD | 0.045% | 3.4% | 1094 |
| TLRY@2018-07-19 | TLRY | -0.044% | -3.3% | 588 |
| SNTA@2007-02-06 | MDGL | -0.043% | -3.3% | 1054 |
| YELL@2004-01-02 | YRCW | -0.043% | -3.2% | 1312 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00163 | 230.9% | -0.3769% | -2.9% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00133 | 281.1% | -0.3736% | -2.8% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00206 | 151.2% | -0.3120% | -2.4% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00202 | 130.4% | -0.2628% | -2.0% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00181 | 145.0% | -0.2617% | -2.0% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00186 | 140.1% | 0.2603% | 2.0% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00119 | 199.7% | -0.2379% | -1.8% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00180 | 119.6% | -0.2149% | -1.6% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | -0.00189 | 106.0% | -0.2005% | -1.5% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | 0.00186 | 101.1% | 0.1885% | 1.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.12 | 0.04 | 0.11 |

## Trials

Trials in this window, every evaluation counted: **25,916**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
