# r2_nw2_news_day_continuation__1530_z2_h5

[1530] as __1530 with |z1530[t]| >= 2 (H = 5).

Family NW, catalogue idea NW2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.06** |
| Sharpe, gross, unsmoothed | -0.17 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.17 / 0.01 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.14 / -0.19 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 30% / 27% / 144% |
| rank IC (1 session ahead), mean | -0.0015 |
| IC information ratio, annualised | -0.94 |
| IC t-stat (Newey-West, 10 lags) | -1.13 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0068 / -0.76 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.50 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.06 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.09 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.09 |
| Sharpe, net, traded one session later | -0.20 |
| Sharpe, net of the cost model ($100M) | -0.51 |
| annual return, net of 5 bps | -0.43% |
| daily turnover | 3.7% |
| cost-model cost a year | 2.38% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.88% / -0.62% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 15% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.06 | 0.04 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.17 | -0.24 |
| residual Sharpe after momentum and reversal | 0.17 | 0.15 |
| Sharpe, gross, returns clipped at ±30% | 0.14 | 0.13 |
| rank IC x 100 | -0.15 | -0.04 |
| IC t-stat | -1.13 | -0.35 |
| P&L t-stat, gross, unsmoothed | -0.50 | -0.73 |
| Sharpe, gross, best-net half-life | 0.06 | 0.04 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.09 | -0.08 |
| best-net half-life | 60 | 60 |
| style R² | 0.04 | 0.05 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.06 | **0.17** | 0.06 | -0.21 | 0.03 |
| unsmoothed (h0) | -0.17 | 0.01 | -0.05 | -0.33 | 0.05 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.09 | -0.05 | -0.02 | 0.03 | -0.02 | -0.10 | 0.06 | 0.16 | 0.04 | 0.03 | -0.04 | -0.07 | -0.05 | -0.05 | -0.00 | 0.04 | 0.16 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.54 | -0.17 | -3.15% | 2.10% | 16.6% |
| 2 | -0.52 | -0.25 | -2.77% | 1.37% | 10.9% |
| 5 | -0.59 | -0.39 | -3.48% | 1.08% | 8.5% |
| 10 | -0.65 | -0.47 | -3.85% | 0.91% | 7.2% |
| 20 | -0.50 | -0.35 | -2.91% | 0.69% | 5.5% |
| 40 | -0.22 | -0.06 | -1.13% | 0.58% | 4.6% |
| 60 | -0.09 | 0.06 | -0.43% | 0.47% | 3.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.15 | -0.05 | -0.09 | -0.09 | -0.00 | -0.09 | 0.04 | 0.03 | -0.10 | 0.02 | 0.08 | -0.03 | -0.15 | -0.02 | -0.03 | -0.09 | -0.16 | 0.01 | -0.11 | -0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.24 | -0.23 | -0.43 | -1.87 | -2.41 | -0.23 | -0.43 |
| 2013 | 0.03 | -1.10 | -1.30 | -0.24 | -0.78 | -1.10 | -1.30 |
| 2014 | -0.14 | 0.61 | 0.50 | 0.00 | -0.71 | 0.61 | 0.50 |
| 2015 | 0.39 | 0.35 | 0.15 | -0.49 | -0.85 | 0.35 | 0.15 |
| 2016 | -0.22 | -0.41 | -0.61 | -0.05 | -0.38 | -0.41 | -0.61 |
| 2017 | -0.26 | -0.58 | -0.75 | 1.77 | 1.50 | -0.58 | -0.75 |
| 2018 | -0.43 | 1.02 | 0.82 | -1.82 | -2.21 | 1.02 | 0.82 |
| 2019 | -1.07 | -0.24 | -0.37 | -0.41 | -0.61 | -0.24 | -0.37 |
| 2020 | -0.28 | -0.06 | -0.22 | 1.04 | 0.85 | -0.06 | -0.22 |
| 2021 | 0.18 | 0.59 | 0.45 | 0.07 | -0.19 | 0.59 | 0.45 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.06

- Top 1% of name-days: 30% of the gross P&L (27% of the absolute contributions); top 10 names: 144%.
- Returns clipped at ±30%: gross Sharpe 0.14 (return a year 0.57% against 0.28%).
- Against the market: long side 0.88% a year (Sharpe 0.23), short side -0.62% (Sharpe -0.16; positive = its names lagged the market); long share 346%. Raw: long 8.09%, short -7.82%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 245% | 0.68% | 0.27 | 0.24 |
| mid | 89% | 0.25% | 0.07 | 0.33 |
| high | -234% | -0.65% | -0.28 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| IMMU@2004-01-02 | IMMU | 0.535% | 193.6% | 658 |
| PBYI@2012-10-19 | PBYI | -0.463% | -167.6% | 1282 |
| FANG@2012-10-12 | FANG | 0.429% | 155.4% | 1526 |
| SRNE@2013-10-25 | SRNE | -0.321% | -116.1% | 185 |
| MRNA@2018-12-07 | MRNA | 0.316% | 114.3% | 298 |
| RCPT@2013-05-09 |  | 0.307% | 111.3% | 310 |
| CARB@2011-08-11 |  | 0.264% | 95.7% | 80 |
| HP@2004-01-02 | HP | -0.239% | -86.7% | 1243 |
| BPMC@2015-04-30 | BPMC | -0.221% | -80.0% | 647 |
| AGIO@2013-07-24 | AGIO | -0.209% | -75.6% | 1093 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.01674 | 295.4% | -4.9446% | -179.2% |  |
| 2014-01-10 | ICPT@2012-10-11 | ICPT | 0.05309 | 61.6% | 3.2706% | 118.5% |  |
| 2014-01-14 | ICPT@2012-10-11 | ICPT | 0.06096 | -30.0% | -1.8276% | -66.2% |  |
| 2013-06-18 | MNKD@2004-07-28 | MNKD | 0.13138 | -12.4% | -1.6292% | -59.0% |  |
| 2017-09-14 | PLSE@2016-05-18 | PLSE | -0.03209 | 45.9% | -1.4731% | -53.4% |  |
| 2019-12-06 | IMMU@2004-01-02 | IMMU | 0.12110 | 11.3% | 1.3681% | 49.6% |  |
| 2019-11-11 | CARB@2011-08-11 | CARB | 0.05018 | 24.7% | 1.2408% | 45.0% |  |
| 2014-01-13 | ICPT@2012-10-11 | ICPT | 0.06781 | -18.3% | -1.2391% | -44.9% |  |
| 2019-12-05 | SAGE@2014-07-18 | SAGE | -0.02072 | -59.7% | 1.2363% | 44.8% |  |
| 2015-09-30 | HRTX@2014-01-23 | HRTX | 0.08312 | 14.3% | 1.1918% | 43.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.17

- Top 1% of name-days: 102% of the gross P&L (13% of the absolute contributions); top 10 names: -7%.
- Returns clipped at ±30%: gross Sharpe -0.19 (return a year -1.05% against -1.01%).
- Against the market: long side 0.60% a year (Sharpe 0.16), short side -1.62% (Sharpe -0.35; positive = its names lagged the market); long share -59%. Raw: long 0.79%, short -1.80%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 72% | -0.73% | -0.22 | 0.04 |
| mid | -60% | 0.60% | 0.16 | 0.05 |
| high | 87% | -0.88% | -0.30 | 0.06 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| EPZM@2013-05-31 | EPZM | 0.420% | -41.5% | 13 |
| ZFGN@2014-06-19 | ZFGN | -0.344% | 34.0% | 11 |
| ALNY@2004-05-28 | ALNY | 0.325% | -32.2% | 34 |
| ESPR@2013-06-26 | ESPR | -0.319% | 31.5% | 25 |
| FRO@2004-01-02 | FRO | 0.300% | -29.6% | 5 |
| PTCT@2013-06-20 | PTCT | -0.295% | 29.1% | 27 |
| AL@2011-04-19 | AL | -0.293% | 28.9% | 5 |
| BA@2004-01-02 | BA | 0.277% | -27.4% | 34 |
| PLSE@2016-05-18 | PLSE | 0.248% | -24.5% | 2 |
| AUXL@2004-07-23 | AUXL | -0.245% | 24.2% | 12 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-10-06 | ALNY@2004-05-28 | ALNY | -0.07117 | -48.5% | 3.4512% | -34.1% |  |
| 2014-10-07 | SOLR@2008-07-24 | GTAT | -0.05744 | 51.2% | -2.9436% | 29.1% |  |
| 2021-12-09 | RETA@2016-05-26 | RETA | -0.05594 | -46.5% | 2.6019% | -25.7% |  |
| 2017-06-15 | EPZM@2013-05-31 | EPZM | 0.13393 | 17.4% | 2.3315% | -23.1% |  |
| 2015-10-23 | RLYP@2013-11-15 | RLYP | -0.13222 | 17.3% | -2.2935% | 22.7% |  |
| 2020-03-10 | FRO@2004-01-02 | FRO | 0.08225 | 27.6% | 2.2738% | -22.5% |  |
| 2013-06-04 | DPII@2004-01-02 | INFI | -0.09335 | 23.5% | -2.1901% | 21.7% |  |
| 2014-01-10 | ICPT@2012-10-11 | ICPT | 0.03206 | 61.6% | 1.9750% | -19.5% |  |
| 2021-12-07 | RETA@2016-05-26 | RETA | -0.17455 | 11.2% | -1.9624% | 19.4% |  |
| 2016-02-05 | CRM@2004-06-23 | CRM | -0.14351 | -12.9% | 1.8559% | -18.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.22 | 0.06 | -0.26 |

## Trials

Trials in this window, every evaluation counted: **24,782**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
