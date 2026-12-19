# r2_nw41_rumor_unconfirmed_fade__ctrl_sec

Control (old dx_rumor_fade's source): as main with the exit on merger / tender filings and item-1.01 / 2.01 8-Ks known by the row.

Family NW, catalogue idea NW41; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.45** |
| Sharpe, gross, unsmoothed | -0.02 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.39 / -0.11 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.58 / 0.22 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -182% / 28% / -138% |
| rank IC (1 session ahead), mean | -0.0011 |
| IC information ratio, annualised | -0.18 |
| IC t-stat (Newey-West, 10 lags) | -0.61 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | -0.0097 / -2.34 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.06 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.45 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.12 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.12 |
| Sharpe, net, traded one session later | 0.15 |
| Sharpe, net of the cost model ($100M) | -0.17 |
| annual return, net of 5 bps | 0.32% |
| daily turnover | 4.7% |
| cost-model cost a year | 1.36% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.69% / 1.86% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.75.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.45 | 0.52 |
| best-gross half-life | 20 | 10 |
| Sharpe, gross, unsmoothed | -0.02 | 0.18 |
| residual Sharpe after momentum and reversal | 0.39 | 0.58 |
| Sharpe, gross, returns clipped at ±30% | 0.58 | 0.69 |
| rank IC x 100 | -0.11 | -0.06 |
| IC t-stat | -0.61 | -0.37 |
| P&L t-stat, gross, unsmoothed | -0.06 | 0.59 |
| Sharpe, gross, best-net half-life | 0.45 | 0.51 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.12 | 0.30 |
| best-net half-life | 20 | 20 |
| style R² | 0.11 | 0.45 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.45 | **0.39** | -0.01 | 0.06 | 0.01 |
| unsmoothed (h0) | -0.02 | -0.11 | 0.01 | 0.11 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.19 | 0.17 | -0.04 | 0.06 | -0.09 | -0.16 | 0.00 | -0.10 | 0.03 | -0.04 | 0.06 | 0.08 | 0.10 | 0.03 | -0.02 | 0.11 | 0.02 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.65 | -0.02 | -2.57% | 2.25% | 17.8% |
| 2 | -0.31 | 0.14 | -1.15% | 1.42% | 11.2% |
| 5 | -0.09 | 0.31 | -0.31% | 1.08% | 8.5% |
| 10 | 0.07 | 0.44 | 0.22% | 0.81% | 6.4% |
| 20 | 0.12 | 0.45 | 0.32% | 0.59% | 4.7% |
| 40 | -0.01 | 0.28 | -0.01% | 0.45% | 3.6% |
| 60 | -0.13 | 0.15 | -0.30% | 0.40% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.11 | -0.09 | -0.09 | -0.11 | -0.04 | -0.04 | -0.07 | -0.10 | -0.09 | -0.14 | -0.18 | -0.19 | -0.22 | -0.14 | -0.16 | -0.12 | -0.09 | -0.10 | -0.13 | -0.14 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.51 | 1.64 | 1.34 | 1.82 | 1.19 | 1.64 | 1.34 |
| 2013 | -0.63 | -0.88 | -1.19 | -0.38 | -1.04 | -0.88 | -1.19 |
| 2014 | -0.16 | 1.43 | 1.08 | 1.63 | 0.86 | 1.43 | 1.08 |
| 2015 | 0.03 | 1.04 | 0.61 | -1.00 | -1.83 | 1.04 | 0.61 |
| 2016 | -0.68 | 0.90 | 0.56 | -0.17 | -0.97 | 0.90 | 0.56 |
| 2017 | 0.83 | 1.92 | 1.51 | 0.41 | -0.38 | 1.92 | 1.51 |
| 2018 | 0.43 | -0.47 | -0.85 | -1.14 | -1.99 | -0.47 | -0.85 |
| 2019 | 0.21 | 0.91 | 0.52 | 0.19 | -0.59 | 0.91 | 0.52 |
| 2020 | 0.24 | -0.59 | -0.89 | 0.16 | -0.39 | -0.59 | -0.89 |
| 2021 | -0.90 | -0.25 | -0.48 | -1.04 | -1.42 | -0.25 | -0.48 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.45

- Top 1% of name-days: -182% of the gross P&L (28% of the absolute contributions); top 10 names: -138%.
- Returns clipped at ±30%: gross Sharpe 0.58 (return a year 1.42% against 1.16%).
- Against the market: long side -0.69% a year (Sharpe -0.39), short side 1.86% (Sharpe 0.62; positive = its names lagged the market); long share -59%. Raw: long 7.17%, short -6.01%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -78% | -0.90% | -0.77 | 0.18 |
| mid | 102% | 1.19% | 0.73 | 0.26 |
| high | 76% | 0.88% | 0.38 | 0.55 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.509% | -43.8% | 2517 |
| AAPL@2004-01-02 | AAPL | -0.259% | -22.3% | 2517 |
| GME@2004-01-02 | GME | -0.255% | -22.0% | 2285 |
| FB@2012-05-18 | FB | -0.216% | -18.6% | 2162 |
| NFLX@2004-01-02 | NFLX | -0.177% | -15.2% | 2517 |
| AMZN@2004-01-02 | AMZN | -0.149% | -12.8% | 2517 |
| ZM@2019-04-18 | ZM | -0.132% | -11.3% | 442 |
| AMC@2013-12-18 | AMC | -0.113% | -9.7% | 1491 |
| SOLR@2008-07-24 |  | 0.107% | 9.2% | 506 |
| RIMM@2004-01-02 | BB | 0.104% | 9.0% | 2307 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-02-24 | GME@2004-01-02 | GME | -0.01005 | 103.9% | -1.0447% | -9.0% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00798 | 112.4% | -0.8975% | -7.7% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00515 | 134.8% | -0.6945% | -6.0% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00698 | 97.6% | -0.6819% | -5.9% |  |
| 2021-03-25 | GME@2004-01-02 | GME | -0.01287 | 52.7% | -0.6781% | -5.8% |  |
| 2018-09-27 | GERN@2004-01-02 | GERN | -0.00972 | -62.9% | 0.6119% | 5.3% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00577 | 95.2% | -0.5496% | -4.7% |  |
| 2016-11-14 | CRBP@2015-04-16 | CRBP | -0.01058 | 51.3% | -0.5426% | -4.7% |  |
| 2013-01-11 | DNDN@2004-01-02 | DNDN | -0.02565 | 21.0% | -0.5381% | -4.6% |  |
| 2019-06-06 | HOME@2016-08-04 | HOME | -0.00885 | -57.2% | 0.5057% | 4.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.02

- Top 1% of name-days: 5283% of the gross P&L (41% of the absolute contributions); top 10 names: 2306%.
- Returns clipped at ±30%: gross Sharpe 0.22 (return a year 0.76% against -0.08%).
- Against the market: long side -0.75% a year (Sharpe -0.40), short side 0.68% (Sharpe 0.16; positive = its names lagged the market); long share 1088%. Raw: long 7.17%, short -7.25%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 1319% | -1.04% | -0.64 | 0.19 |
| mid | -638% | 0.50% | 0.24 | 0.26 |
| high | -581% | 0.46% | 0.13 | 0.55 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.680% | 861.4% | 2283 |
| TSLA@2010-06-29 | TSLA | -0.494% | 625.8% | 2515 |
| LEAP@2005-06-29 |  | -0.297% | 375.7% | 564 |
| AMC@2013-12-18 | AMC | -0.256% | 324.1% | 1490 |
| SNAP@2017-03-02 | SNAP | -0.244% | 308.8% | 965 |
| AAPL@2004-01-02 | AAPL | -0.221% | 279.6% | 2515 |
| SOLR@2008-07-24 |  | 0.214% | -271.4% | 506 |
| HOME@2016-08-04 |  | 0.188% | -237.5% | 668 |
| PLUG@2004-01-02 | PLUG | -0.183% | 231.6% | 440 |
| TDSC@2004-01-02 | DDD | 0.152% | -192.1% | 2433 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.02039 | 112.4% | -2.2917% | 290.5% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.01509 | 134.8% | -2.0344% | 257.9% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.01781 | 92.7% | -1.6510% | 209.3% |  |
| 2021-01-07 | PLUG@2004-01-02 | PLUG | -0.04612 | 35.1% | -1.6193% | 205.3% |  |
| 2016-09-19 | AVII@2004-01-02 | SRPT | -0.02112 | 73.9% | -1.5600% | 197.8% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.01379 | 103.9% | -1.4337% | 181.8% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.01170 | 95.2% | -1.1140% | 141.2% |  |
| 2021-01-22 | GME@2004-01-02 | GME | -0.02079 | 51.1% | -1.0619% | 134.6% |  |
| 2019-06-06 | HOME@2016-08-04 | HOME | -0.01764 | -57.2% | 1.0085% | -127.9% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.01077 | -92.8% | 0.9987% | -126.6% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.51 | -0.50 | -0.19 |

## Trials

Trials in this window, every evaluation counted: **79,795**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
