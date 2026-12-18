# r2_fc6_sue_streak__rfrac

Revenue track record: share of the last 8 quarters with a positive seasonal revenue surprise (revenue above the same quarter a year earlier; at least 6), minus 0.5; held 60 sessions from the release.

Family FU-C, catalogue idea FC6; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.35** |
| Sharpe, gross, unsmoothed | 0.34 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.06 / 0.05 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.47 / 0.46 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -182% / 12% / -28% |
| rank IC (1 session ahead), mean | 0.0071 |
| IC information ratio, annualised | 1.77 |
| IC t-stat (Newey-West, 10 lags) | 5.38 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 10% |
| event IC (scored names only), mean / t-stat | 0.0071 / 5.26 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.05 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.32 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.09 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.03 |
| Sharpe, net, traded one session later | 0.09 |
| Sharpe, net of the cost model ($100M) | -0.10 |
| annual return, net of 5 bps | 0.22% |
| daily turnover | 2.2% |
| cost-model cost a year | 0.73% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.05% / -0.31% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 72% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.35 | 0.25 |
| best-gross half-life | 2 | 60 |
| Sharpe, gross, unsmoothed | 0.34 | 0.20 |
| residual Sharpe after momentum and reversal | 0.06 | 0.19 |
| Sharpe, gross, returns clipped at ±30% | 0.47 | 0.34 |
| rank IC x 100 | 0.71 | 0.76 |
| IC t-stat | 5.38 | 5.05 |
| P&L t-stat, gross, unsmoothed | 1.05 | 0.64 |
| Sharpe, gross, best-net half-life | 0.32 | 0.25 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.09 | 0.06 |
| best-net half-life | 10 | 60 |
| style R² | 0.69 | 0.68 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.35 | **0.06** | 0.30 | 0.07 | 0.33 |
| unsmoothed (h0) | 0.34 | 0.05 | 0.30 | 0.07 | 0.34 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.10 | 0.22 | 0.04 | -0.03 | 0.11 | 0.49 | -0.11 | 0.61 | -0.02 | -0.42 | -0.41 | -0.26 | -0.35 | 0.57 | 0.69 | -0.45 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.12 | 0.34 | -0.30% | 0.86% | 6.8% |
| 2 | 0.03 | 0.35 | 0.08% | 0.50% | 4.0% |
| 5 | 0.07 | 0.33 | 0.17% | 0.36% | 2.9% |
| 10 | 0.09 | 0.32 | 0.22% | 0.28% | 2.2% |
| 20 | 0.09 | 0.32 | 0.21% | 0.26% | 2.0% |
| 40 | 0.06 | 0.29 | 0.13% | 0.25% | 2.0% |
| 60 | 0.06 | 0.30 | 0.14% | 0.25% | 2.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.71 | 0.70 | 0.71 | 0.70 | 0.69 | 0.69 | 0.69 | 0.68 | 0.67 | 0.66 | 0.66 | 0.66 | 0.67 | 0.65 | 0.64 | 0.64 | 0.64 | 0.63 | 0.64 | 0.63 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.26 | -0.56 | -1.08 | -0.54 | -1.35 | -0.78 | -1.17 |
| 2013 | 0.19 | -1.32 | -1.95 | -1.28 | -2.25 | -0.94 | -1.37 |
| 2014 | 0.42 | 1.44 | 0.83 | 1.01 | 0.10 | 1.47 | 1.06 |
| 2015 | 1.35 | 2.12 | 1.73 | 2.14 | 1.57 | 2.13 | 1.85 |
| 2016 | -0.28 | -1.49 | -1.78 | -1.30 | -1.74 | -1.57 | -1.78 |
| 2017 | 1.32 | 1.87 | 1.51 | 1.72 | 1.15 | 1.86 | 1.62 |
| 2018 | 1.23 | 2.12 | 1.71 | 1.90 | 1.29 | 2.00 | 1.72 |
| 2019 | 0.81 | -0.15 | -0.59 | 0.11 | -0.53 | -0.01 | -0.32 |
| 2020 | 1.09 | 1.07 | 0.85 | 0.88 | 0.59 | 1.02 | 0.85 |
| 2021 | 0.68 | -0.73 | -0.93 | -0.56 | -0.87 | -0.91 | -1.06 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.35

- Top 1% of name-days: -182% of the gross P&L (12% of the absolute contributions); top 10 names: -28%.
- Returns clipped at ±30%: gross Sharpe 0.47 (return a year 1.09% against 0.83%).
- Against the market: long side 1.13% a year (Sharpe 0.75), short side -0.30% (Sharpe -0.24; positive = its names lagged the market); long share 136%. Raw: long 8.99%, short -8.16%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 34% | 0.29% | 0.32 | 0.31 |
| mid | 100% | 0.83% | 0.78 | 0.34 |
| high | -35% | -0.29% | -0.24 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.112% | -13.5% | 1938 |
| NFLX@2004-01-02 | NFLX | 0.049% | 5.9% | 2502 |
| NVAX@2004-01-02 | NVAX | -0.046% | -5.5% | 922 |
| FTNT@2009-11-18 | FTNT | 0.045% | 5.4% | 2284 |
| DDS@2004-01-02 | DDS | -0.044% | -5.3% | 2471 |
| IMMU@2004-01-02 |  | -0.042% | -5.1% | 887 |
| MSTR@2004-01-02 | MSTR | -0.042% | -5.1% | 2369 |
| NTLA@2016-05-06 | NTLA | 0.041% | 4.9% | 583 |
| MRNA@2018-12-07 | MRNA | -0.041% | -4.9% | 498 |
| NBIX@2004-01-02 | NBIX | -0.041% | -4.9% | 2257 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-02-24 | GME@2004-01-02 | GME | -0.00301 | 103.9% | -0.3123% | -3.8% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00163 | 134.8% | -0.2195% | -2.6% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.00316 | 68.6% | -0.2168% | -2.6% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00120 | 151.2% | -0.1820% | -2.2% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00104 | 168.1% | -0.1751% | -2.1% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00134 | 130.0% | 0.1736% | 2.1% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00158 | 92.7% | -0.1468% | -1.8% |  |
| 2021-09-22 | MRIN@2013-03-22 | MRIN | -0.00236 | 61.9% | -0.1462% | -1.8% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00150 | 95.2% | -0.1427% | -1.7% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00143 | -92.8% | 0.1328% | 1.6% | yes |

### Book at the unsmoothed (h=0), gross Sharpe 0.34

- Top 1% of name-days: -183% of the gross P&L (11% of the absolute contributions); top 10 names: -30%.
- Returns clipped at ±30%: gross Sharpe 0.46 (return a year 1.07% against 0.81%).
- Against the market: long side 1.15% a year (Sharpe 0.77), short side -0.34% (Sharpe -0.26; positive = its names lagged the market); long share 142%. Raw: long 9.02%, short -8.21%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 42% | 0.34% | 0.38 | 0.30 |
| mid | 95% | 0.77% | 0.72 | 0.33 |
| high | -37% | -0.30% | -0.25 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.110% | -13.6% | 1858 |
| NVAX@2004-01-02 | NVAX | -0.055% | -6.7% | 882 |
| NFLX@2004-01-02 | NFLX | 0.049% | 6.1% | 2371 |
| MSTR@2004-01-02 | MSTR | -0.047% | -5.8% | 2261 |
| PTCT@2013-06-20 | PTCT | 0.043% | 5.3% | 1631 |
| BOOT@2014-10-30 | BOOT | 0.043% | 5.3% | 1349 |
| DDS@2004-01-02 | DDS | -0.043% | -5.2% | 2364 |
| IMMU@2004-01-02 |  | -0.041% | -5.1% | 859 |
| CREE@2004-01-02 | WOLF | -0.040% | -5.0% | 2257 |
| NBIX@2004-01-02 | NBIX | -0.040% | -4.9% | 2173 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-02-24 | GME@2004-01-02 | GME | -0.00268 | 103.9% | -0.2784% | -3.4% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00189 | 134.8% | -0.2546% | -3.1% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.00308 | 68.6% | -0.2114% | -2.6% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00146 | 130.0% | 0.1900% | 2.3% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00120 | 151.2% | -0.1810% | -2.2% |  |
| 2021-01-29 | GME@2004-01-02 | GME | -0.00254 | 67.9% | -0.1726% | -2.1% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00102 | 168.1% | -0.1722% | -2.1% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00176 | 92.7% | -0.1630% | -2.0% |  |
| 2021-02-02 | GME@2004-01-02 | GME | -0.00266 | -60.0% | 0.1599% | 2.0% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00116 | 130.4% | -0.1517% | -1.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.77 | 0.74 | 0.58 |

## Trials

Trials in this window, every evaluation counted: **48,036**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
