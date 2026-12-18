# r2_nw8_soft_news_reversal__small

As main in the small half (market-cap rank > 1,000 at the close of k).

Family NW, catalogue idea NW8; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.32** |
| Sharpe, gross, unsmoothed | -0.26 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.32 / -0.29 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.29 / -0.22 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 97% / 37% / 107% |
| rank IC (1 session ahead), mean | -0.0003 |
| IC information ratio, annualised | -0.18 |
| IC t-stat (Newey-West, 10 lags) | -0.15 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0076 / -0.70 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.68 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.32 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.26 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.26 |
| Sharpe, net, traded one session later | 0.28 |
| Sharpe, net of the cost model ($100M) | -0.29 |
| annual return, net of 5 bps | 1.18% |
| daily turnover | 1.7% |
| cost-model cost a year | 2.86% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.90% / -1.44% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 5% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.86.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.32 | 0.16 |
| best-gross half-life | 40 | 40 |
| Sharpe, gross, unsmoothed | -0.26 | -0.18 |
| residual Sharpe after momentum and reversal | 0.32 | 0.16 |
| Sharpe, gross, returns clipped at ±30% | 0.29 | 0.18 |
| rank IC x 100 | -0.03 | 0.07 |
| IC t-stat | -0.15 | 0.51 |
| P&L t-stat, gross, unsmoothed | -0.68 | -0.55 |
| Sharpe, gross, best-net half-life | 0.32 | 0.16 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.26 | 0.11 |
| best-net half-life | 40 | 40 |
| style R² | 0.01 | 0.01 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.32 | **0.32** | -0.01 | 0.01 | 0.00 |
| unsmoothed (h0) | -0.26 | -0.29 | -0.00 | 0.03 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.01 | -0.05 | 0.02 | -0.02 | -0.01 | -0.00 | -0.01 | 0.01 | -0.02 | 0.01 | 0.02 | 0.02 | -0.00 | 0.02 | 0.01 | 0.25 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.47 | -0.26 | -1.35% | 0.60% | 4.7% |
| 2 | -0.41 | -0.28 | -1.13% | 0.33% | 2.6% |
| 5 | -0.50 | -0.42 | -1.76% | 0.26% | 2.0% |
| 10 | -0.52 | -0.45 | -1.89% | 0.24% | 1.9% |
| 20 | -0.21 | -0.14 | -0.79% | 0.22% | 1.8% |
| 40 | 0.26 | 0.32 | 1.18% | 0.22% | 1.7% |
| 60 | -0.00 | 0.06 | -0.02% | 0.26% | 2.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.03 | -0.14 | -0.07 | 0.05 | 0.09 | -0.09 | -0.09 | -0.20 | 0.02 | 0.24 | 0.43 | 0.26 | 0.30 | 0.28 | -0.06 | -0.05 | 0.36 | 0.30 | -0.22 | -0.32 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2014 | 0.03 | 1.86 | 1.56 | -0.17 | -0.76 | 1.86 | 1.56 |
| 2015 | 0.31 | -1.13 | -1.22 | -0.81 | -1.08 | -1.13 | -1.22 |
| 2016 | nan | 1.31 | 1.28 | n/a | n/a | 1.31 | 1.28 |
| 2017 | -0.23 | 1.54 | 1.42 | -0.70 | -1.02 | 1.54 | 1.42 |
| 2018 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2019 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2020 | -0.59 | 0.70 | 0.64 | -0.73 | -0.81 | 0.70 | 0.64 |
| 2021 | -1.18 | -1.46 | -1.48 | -1.00 | -1.24 | -1.46 | -1.48 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.32

- Top 1% of name-days: 97% of the gross P&L (37% of the absolute contributions); top 10 names: 107%.
- Returns clipped at ±30%: gross Sharpe 0.29 (return a year 1.24% against 1.46%).
- Against the market: long side 2.90% a year (Sharpe 0.67), short side -1.44% (Sharpe -0.40; positive = its names lagged the market); long share 198%. Raw: long 5.10%, short -3.64%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 118% | 1.72% | 0.56 | 0.12 |
| mid | -5% | -0.08% | -0.02 | 0.10 |
| high | -13% | -0.19% | -0.13 | 0.02 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PLAY@2014-10-10 | PLAY | -0.763% | -52.3% | 179 |
| CTRN@2005-05-18 | CTRN | 0.660% | 45.3% | 418 |
| DBRN@2004-01-02 | ASNA | 0.641% | 44.0% | 395 |
| PENN@2004-01-02 | PENN | -0.513% | -35.2% | 87 |
| EBIX@2004-01-02 | EBIX | -0.446% | -30.6% | 383 |
| LTHM@2018-10-11 | LTHM | 0.441% | 30.2% | 84 |
| RARE@2014-01-31 | RARE | 0.439% | 30.1% | 82 |
| PS@2018-05-17 | PS | 0.382% | 26.2% | 86 |
| WEN@2004-01-02 | WEN | 0.366% | 25.1% | 168 |
| PTLA@2013-05-22 |  | 0.361% | 24.7% | 209 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-24 | PLAY@2014-10-10 | PLAY | -0.08499 | 57.1% | -4.8554% | -33.4% |  |
| 2015-10-22 | APOL@2004-01-02 | APOL | 0.13980 | -32.2% | -4.5039% | -30.9% |  |
| 2016-01-07 | DVAX@2004-02-19 | DVAX | 0.10394 | 40.2% | 4.1813% | 28.7% |  |
| 2016-02-08 | APOL@2004-01-02 | APOL | 0.13891 | 24.0% | 3.3379% | 22.9% |  |
| 2020-03-20 | OTTR@2004-01-02 | OTTR | -0.17193 | -16.5% | 2.8297% | 19.4% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.01863 | 130.0% | 2.4228% | 16.6% |  |
| 2020-03-23 | PLAY@2014-10-10 | PLAY | -0.08103 | 28.4% | -2.2973% | -15.8% |  |
| 2020-06-30 | CTRN@2005-05-18 | CTRN | 0.07178 | 27.1% | 1.9444% | 13.4% |  |
| 2020-03-24 | PS@2018-05-17 | PS | 0.07026 | 26.6% | 1.8656% | 12.8% |  |
| 2016-01-12 | APOL@2004-01-02 | APOL | 0.11332 | 15.8% | 1.7939% | 12.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.26

- Top 1% of name-days: 14% of the gross P&L (19% of the absolute contributions); top 10 names: 152%.
- Returns clipped at ±30%: gross Sharpe -0.22 (return a year -0.58% against -0.74%).
- Against the market: long side 0.31% a year (Sharpe 0.12), short side -1.05% (Sharpe -0.39; positive = its names lagged the market); long share -42%. Raw: long 1.31%, short -2.05%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 36% | -0.27% | -0.12 | 0.03 |
| mid | 50% | -0.37% | -0.19 | 0.02 |
| high | 14% | -0.10% | -0.09 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PLAY@2014-10-10 | PLAY | -0.709% | 95.7% | 13 |
| OAS@2010-06-17 | OAS | -0.336% | 45.5% | 5 |
| IMGN@2004-01-02 | IMGN | -0.294% | 39.7% | 16 |
| OTTR@2004-01-02 | OTTR | 0.285% | -38.6% | 19 |
| EBIX@2004-01-02 | EBIX | -0.239% | 32.3% | 29 |
| GTIV@2004-01-02 | GTIV | 0.221% | -29.8% | 9 |
| EXTR@2004-01-02 | EXTR | -0.214% | 29.0% | 5 |
| EPZM@2013-05-31 | EPZM | 0.163% | -22.1% | 9 |
| OFIX@2004-01-02 | OFIX | -0.159% | 21.5% | 5 |
| MNTA@2004-06-22 | MNTA | 0.154% | -20.9% | 5 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-24 | PLAY@2014-10-10 | PLAY | -0.07965 | 57.1% | -4.5505% | 61.5% |  |
| 2014-12-19 | IMGN@2004-01-02 | IMGN | 0.07771 | -43.7% | -3.3948% | 45.9% |  |
| 2020-03-23 | PLAY@2014-10-10 | PLAY | -0.10325 | 28.4% | -2.9272% | 39.6% |  |
| 2020-03-20 | OTTR@2004-01-02 | OTTR | -0.17193 | -16.5% | 2.8297% | -38.3% |  |
| 2014-05-15 | GTIV@2004-01-02 | GTIV | 0.03864 | 61.9% | 2.3936% | -32.4% |  |
| 2020-03-24 | PS@2018-05-17 | PS | 0.06592 | 26.6% | 1.7503% | -23.7% |  |
| 2014-12-16 | OAS@2010-06-17 | OAS | -0.10423 | 16.4% | -1.7144% | 23.2% |  |
| 2014-12-17 | NBIX@2004-01-02 | NBIX | -0.15500 | 10.2% | -1.5757% | 21.3% |  |
| 2014-03-27 | OFIX@2004-01-02 | OFIX | -0.09380 | 14.5% | -1.3572% | 18.4% |  |
| 2020-03-27 | LTHM@2018-10-11 | LTHM | 0.13897 | -9.4% | -1.3065% | 17.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.15 | -0.44 | 0.51 |

## Trials

Trials in this window, every evaluation counted: **64,500**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
