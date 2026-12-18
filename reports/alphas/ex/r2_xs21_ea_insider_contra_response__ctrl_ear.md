# r2_xs21_ea_insider_contra_response__ctrl_ear

Control: the earnings reaction alone, -EAR2 / sigma63[a] from a+2 on every SEC release event, decayed over 40 sessions (XS18's painting).

Family XS, catalogue idea XS21; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.26** |
| Sharpe, gross, unsmoothed | 0.26 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.35 / 0.35 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.24 / 0.24 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 383% / 18% / 99% |
| rank IC (1 session ahead), mean | -0.0028 |
| IC information ratio, annualised | -1.38 |
| IC t-stat (Newey-West, 10 lags) | -3.64 |
| years with positive IC | 0% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0027 / -2.28 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.73 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.06 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.59 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.85 |
| Sharpe, net, traded one session later | -0.60 |
| Sharpe, net of the cost model ($100M) | -1.39 |
| annual return, net of 5 bps | -1.08% |
| daily turnover | 7.5% |
| cost-model cost a year | 2.40% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.57% / -0.45% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.26 | 0.27 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.26 | 0.27 |
| residual Sharpe after momentum and reversal | 0.35 | 0.18 |
| Sharpe, gross, returns clipped at ±30% | 0.24 | 0.25 |
| rank IC x 100 | -0.28 | -0.28 |
| IC t-stat | -3.64 | -3.38 |
| P&L t-stat, gross, unsmoothed | 0.73 | 0.78 |
| Sharpe, gross, best-net half-life | 0.06 | 0.24 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.59 | -0.48 |
| best-net half-life | 5 | 2 |
| style R² | 0.33 | 0.32 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.26 | **0.35** | -0.20 | 0.08 | 0.21 |
| unsmoothed (h0) | 0.26 | 0.35 | -0.20 | 0.08 | 0.21 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.14 | 0.18 | -0.07 | -0.02 | 0.02 | 0.14 | -0.48 | -0.04 | -0.13 | -0.24 | 0.24 | 0.21 | 0.19 | 0.18 | -0.17 | 0.33 | -0.77 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.85 | 0.26 | -1.76% | 2.05% | 16.2% |
| 2 | -0.60 | 0.21 | -1.18% | 1.34% | 10.7% |
| 5 | -0.59 | 0.06 | -1.08% | 0.94% | 7.5% |
| 10 | -0.65 | -0.13 | -1.16% | 0.67% | 5.3% |
| 20 | -0.69 | -0.27 | -1.28% | 0.52% | 4.1% |
| 40 | -0.74 | -0.41 | -1.51% | 0.44% | 3.5% |
| 60 | -0.75 | -0.45 | -1.61% | 0.40% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.28 | -0.26 | -0.27 | -0.28 | -0.25 | -0.21 | -0.20 | -0.19 | -0.22 | -0.20 | -0.20 | -0.18 | -0.19 | -0.18 | -0.16 | -0.16 | -0.12 | -0.10 | -0.10 | -0.12 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.10 | 0.74 | -0.58 | 0.74 | -0.58 | -0.12 | -0.88 |
| 2013 | -0.39 | -0.86 | -2.34 | -0.86 | -2.34 | -1.34 | -2.20 |
| 2014 | -0.34 | -1.06 | -2.55 | -1.06 | -2.55 | -0.35 | -1.21 |
| 2015 | -0.50 | -0.67 | -2.09 | -0.67 | -2.09 | -0.25 | -1.05 |
| 2016 | -0.21 | 0.32 | -1.16 | 0.32 | -1.16 | 0.36 | -0.50 |
| 2017 | -0.15 | 1.03 | -0.32 | 1.03 | -0.32 | 0.01 | -0.78 |
| 2018 | -0.31 | 1.32 | 0.22 | 1.32 | 0.22 | -0.06 | -0.78 |
| 2019 | -0.26 | -0.65 | -1.75 | -0.65 | -1.75 | 0.29 | -0.40 |
| 2020 | -0.27 | 0.83 | 0.15 | 0.83 | 0.15 | 0.86 | 0.47 |
| 2021 | -0.25 | 0.62 | -0.31 | 0.62 | -0.31 | 0.14 | -0.40 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.26

- Top 1% of name-days: 383% of the gross P&L (18% of the absolute contributions); top 10 names: 99%.
- Returns clipped at ±30%: gross Sharpe 0.24 (return a year 0.48% against 0.54%).
- Against the market: long side 0.86% a year (Sharpe 0.48), short side -0.31% (Sharpe -0.18; positive = its names lagged the market); long share 158%. Raw: long 8.73%, short -8.19%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 131% | 0.70% | 0.59 | 0.33 |
| mid | -23% | -0.12% | -0.10 | 0.33 |
| high | -8% | -0.04% | -0.04 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RECN@2004-01-02 | RGP | 0.139% | 26.0% | 1480 |
| BBBY@2004-01-02 | BBBY | 0.085% | 15.9% | 1439 |
| KBH@2004-01-02 | KBH | 0.082% | 15.2% | 1596 |
| KMX@2004-01-02 | KMX | 0.079% | 14.8% | 1600 |
| PAY@2005-04-29 | PAY | 0.072% | 13.5% | 1040 |
| PRGS@2004-01-02 | PRGS | 0.071% | 13.3% | 1600 |
| ORCL@2004-01-02 | ORCL | 0.064% | 11.9% | 1608 |
| KMRT@2004-01-02 | SHLD | -0.062% | -11.6% | 933 |
| WGO@2004-01-02 | WGO | -0.062% | -11.5% | 1281 |
| AVAV@2007-01-23 | AVAV | 0.061% | 11.3% | 1495 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-07-20 | SHLM@2004-01-02 | SHLM | -0.02651 | -16.7% | 0.4432% | 8.3% |  |
| 2013-10-09 | MW@2004-01-02 | MW | 0.01574 | 27.8% | 0.4373% | 8.2% |  |
| 2021-01-27 | BBBY@2004-01-02 | BBBY | 0.00833 | 43.4% | 0.3619% | 6.8% |  |
| 2019-01-16 | UNFI@2004-01-02 | UNFI | 0.01248 | 28.3% | 0.3531% | 6.6% |  |
| 2016-10-18 | RECN@2004-01-02 | RECN | 0.02836 | 11.7% | 0.3322% | 6.2% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00171 | 172.2% | 0.2952% | 5.5% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00191 | 146.0% | -0.2793% | -5.2% |  |
| 2014-01-13 | LULU@2007-07-30 | LULU | 0.01663 | -16.6% | -0.2763% | -5.2% |  |
| 2021-01-28 | BBBY@2004-01-02 | BBBY | 0.00740 | -36.4% | -0.2692% | -5.0% |  |
| 2021-01-27 | CVM@2004-01-02 | CVM | 0.00327 | 72.5% | 0.2373% | 4.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.12 | -0.34 | -0.41 |

## Trials

Trials in this window, every evaluation counted: **44,256**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
