# r2_xs18_ea_drift_news_silence__large_silent

Large half, silent releases only, no multiplier; 10 live names suffice.

Family XS, catalogue idea XS18; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.48** |
| Sharpe, gross, unsmoothed | 0.03 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.43 / 0.01 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.40 / -0.06 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 5% / 27% / 27% |
| rank IC (1 session ahead), mean | 0.0002 |
| IC information ratio, annualised | 0.18 |
| IC t-stat (Newey-West, 10 lags) | 0.50 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0004 / 0.13 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.11 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.48 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.29 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.29 |
| Sharpe, net, traded one session later | 0.28 |
| Sharpe, net of the cost model ($100M) | 0.18 |
| annual return, net of 5 bps | 1.02% |
| daily turnover | 3.2% |
| cost-model cost a year | 0.80% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.70% / 2.35% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 82% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.82.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.48 | 0.55 |
| best-gross half-life | 60 | 40 |
| Sharpe, gross, unsmoothed | 0.03 | 0.06 |
| residual Sharpe after momentum and reversal | 0.43 | 0.55 |
| Sharpe, gross, returns clipped at ±30% | 0.40 | 0.48 |
| rank IC x 100 | 0.02 | 0.09 |
| IC t-stat | 0.50 | 2.33 |
| P&L t-stat, gross, unsmoothed | 0.11 | 0.20 |
| Sharpe, gross, best-net half-life | 0.48 | 0.55 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.29 | 0.44 |
| best-net half-life | 60 | 40 |
| style R² | 0.04 | 0.06 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.48 | **0.43** | 0.13 | -0.01 | 0.03 |
| unsmoothed (h0) | 0.03 | 0.01 | 0.09 | -0.01 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.06 | 0.07 | -0.01 | -0.02 | 0.06 | 0.15 | 0.02 | 0.05 | 0.01 | -0.07 | -0.09 | -0.07 | -0.11 | 0.12 | 0.04 | 0.28 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.37 | 0.03 | -1.82% | 1.82% | 14.5% |
| 2 | -0.49 | -0.20 | -2.69% | 1.40% | 11.1% |
| 5 | -0.43 | -0.18 | -2.26% | 1.08% | 8.6% |
| 10 | -0.01 | 0.19 | -0.03% | 0.80% | 6.3% |
| 20 | 0.22 | 0.40 | 1.00% | 0.60% | 4.8% |
| 40 | 0.29 | 0.47 | 1.12% | 0.46% | 3.7% |
| 60 | 0.29 | 0.48 | 1.02% | 0.41% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.02 | 0.04 | 0.06 | 0.05 | 0.06 | 0.03 | 0.02 | 0.04 | 0.07 | 0.03 | 0.01 | 0.08 | 0.08 | 0.10 | 0.07 | 0.11 | 0.07 | 0.09 | 0.06 | 0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.18 | 0.61 | 0.43 | 0.43 | -0.14 | 0.61 | 0.43 |
| 2013 | -0.12 | -0.66 | -0.91 | -1.39 | -2.06 | -0.66 | -0.91 |
| 2014 | 0.16 | -0.05 | -0.28 | 0.20 | -0.47 | -0.05 | -0.28 |
| 2015 | 0.14 | 0.17 | -0.04 | 0.48 | 0.08 | 0.17 | -0.04 |
| 2016 | -0.13 | -0.35 | -0.56 | -0.21 | -0.79 | -0.35 | -0.56 |
| 2017 | 0.19 | 1.47 | 1.28 | 1.04 | 0.61 | 1.47 | 1.28 |
| 2018 | -0.09 | 2.15 | 1.98 | -1.39 | -1.82 | 2.15 | 1.98 |
| 2019 | -0.07 | -0.46 | -0.64 | 0.61 | 0.27 | -0.46 | -0.64 |
| 2020 | -0.02 | 0.78 | 0.60 | -0.08 | -0.34 | 0.78 | 0.60 |
| 2021 | -0.07 | 0.45 | 0.30 | -0.00 | -0.10 | 0.45 | 0.30 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.48

- Top 1% of name-days: 5% of the gross P&L (27% of the absolute contributions); top 10 names: 27%.
- Returns clipped at ±30%: gross Sharpe 0.40 (return a year 1.34% against 1.68%).
- Against the market: long side -0.70% a year (Sharpe -0.21), short side 2.35% (Sharpe 0.70; positive = its names lagged the market); long share -42%. Raw: long 7.16%, short -5.48%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 8% | 0.13% | 0.12 | 0.11 |
| mid | 28% | 0.47% | 0.19 | 0.47 |
| high | 64% | 1.08% | 0.40 | 0.42 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | 0.343% | 20.4% | 284 |
| MET@2004-01-02 | MET | -0.334% | -19.9% | 721 |
| MELI@2007-08-10 | MELI | -0.282% | -16.8% | 2177 |
| MORN@2005-05-03 | MORN | 0.266% | 15.9% | 2517 |
| TLRY@2018-07-19 | TLRY | -0.259% | -15.4% | 577 |
| SNPS@2004-01-02 | SNPS | 0.246% | 14.6% | 769 |
| LOXO@2014-08-01 |  | 0.238% | 14.1% | 73 |
| AKN@2004-11-24 | AKRX | 0.234% | 13.9% | 953 |
| ARES@2014-05-02 | ARES | -0.220% | -13.1% | 168 |
| TACX@2004-01-27 | HMNY | 0.217% | 12.9% | 69 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-01-07 | LOXO@2014-08-01 | LOXO | 0.03626 | 66.3% | 2.4054% | 14.3% |  |
| 2021-01-29 | NVAX@2004-01-02 | NVAX | 0.02716 | 64.9% | 1.7618% | 10.5% |  |
| 2016-11-04 | LILAK@2015-07-02 | LILAK | -0.05675 | -26.9% | 1.5254% | 9.1% |  |
| 2017-12-28 | TACX@2004-01-27 | HMNY | -0.05112 | 28.0% | -1.4321% | -8.5% |  |
| 2018-01-10 | TACX@2004-01-27 | HMNY | -0.04976 | 28.1% | -1.3968% | -8.3% |  |
| 2018-02-13 | TACX@2004-01-27 | HMNY | -0.04134 | -32.0% | 1.3245% | 7.9% |  |
| 2017-12-13 | TACX@2004-01-27 | HMNY | -0.04019 | -32.6% | 1.3117% | 7.8% |  |
| 2012-04-24 | BLI@2004-01-02 | BIG | 0.04939 | -24.1% | -1.1885% | -7.1% |  |
| 2018-02-27 | AKN@2004-11-24 | AKRX | -0.03026 | -38.4% | 1.1623% | 6.9% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | -0.01239 | 87.0% | -1.0780% | -6.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.03

- Top 1% of name-days: 565% of the gross P&L (18% of the absolute contributions); top 10 names: -125%.
- Returns clipped at ±30%: gross Sharpe -0.06 (return a year -0.28% against 0.17%).
- Against the market: long side -0.87% a year (Sharpe -0.20), short side 0.98% (Sharpe 0.22; positive = its names lagged the market); long share -824%. Raw: long 3.39%, short -3.22%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 91% | 0.15% | 0.10 | 0.07 |
| mid | -165% | -0.28% | -0.07 | 0.31 |
| high | 174% | 0.29% | 0.07 | 0.27 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| EEFT@2004-01-02 | EEFT | -0.443% | -263.7% | 360 |
| LOXO@2014-08-01 | LOXO | 0.366% | 218.0% | 37 |
| GNCMA@2004-01-02 |  | -0.329% | -195.7% | 160 |
| EBS@2006-11-15 | EBS | -0.327% | -194.8% | 33 |
| VOYA@2013-05-02 | VOYA | 0.268% | 159.6% | 29 |
| NYLD@2013-07-17 | NYLD | -0.260% | -155.0% | 40 |
| C@2004-01-02 | C | 0.256% | 152.3% | 28 |
| CFR@2004-01-02 | CFR | 0.254% | 151.0% | 111 |
| AEE@2004-01-02 | AEE | 0.253% | 150.6% | 86 |
| THO@2004-01-02 | THO | -0.247% | -147.2% | 65 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-01-07 | LOXO@2014-08-01 | LOXO | 0.06519 | 66.3% | 4.3242% | 257.7% |  |
| 2020-11-09 | EEFT@2004-01-02 | EEFT | -0.15667 | 21.2% | -3.3236% | -198.1% |  |
| 2015-11-16 | CLVS@2011-11-16 | CLVS | -0.04432 | -69.6% | 3.0838% | 183.8% |  |
| 2020-03-17 | ALE@2004-01-02 | ALE | -0.13990 | 21.5% | -3.0092% | -179.3% |  |
| 2017-12-28 | TACX@2004-01-27 | HMNY | -0.10583 | 28.0% | -2.9648% | -176.7% |  |
| 2012-04-24 | BLI@2004-01-02 | BIG | 0.09674 | -24.1% | -2.3280% | -138.7% |  |
| 2017-12-13 | TACX@2004-01-27 | HMNY | -0.06420 | -32.6% | 2.0955% | 124.9% |  |
| 2020-03-16 | ALE@2004-01-02 | ALE | -0.13497 | -15.0% | 2.0202% | 120.4% |  |
| 2021-12-07 | NVAX@2004-01-02 | NVAX | -0.06761 | 28.9% | -1.9536% | -116.4% |  |
| 2020-03-16 | GNCMA@2004-01-02 | GLIBA | 0.11273 | -16.9% | -1.9004% | -113.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.00 | 0.02 | 0.02 |

## Trials

Trials in this window, every evaluation counted: **27,400**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
