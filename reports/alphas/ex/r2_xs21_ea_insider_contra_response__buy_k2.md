# r2_xs21_ea_insider_contra_response__buy_k2

Insider owner-days (officers and directors who are people, no 10b5-1 flag, >= $10,000) known in K - a in [2, 15] after an earnings release a (XS18's SEC events); R = sign(EAR2) if |EAR2| / sigma63 >= 1, else sign(SEC surprise S); contra buys (R < 0) x = ln(1 + bps of mcap) (1 + |EAR2| / sigma63 / 3); only K - a in [2, 3], DEC(x, 40) (catalogue (c)).

Family XS, catalogue idea XS21; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.07** |
| Sharpe, gross, unsmoothed | -0.47 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.22 / -0.50 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.16 / -0.46 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 2224% / 32% / 642% |
| rank IC (1 session ahead), mean | 0.0010 |
| IC information ratio, annualised | 0.15 |
| IC t-stat (Newey-West, 10 lags) | 0.27 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | -0.0016 / -0.23 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.43 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.07 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.14 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.14 |
| Sharpe, net, traded one session later | -0.15 |
| Sharpe, net of the cost model ($100M) | -0.46 |
| annual return, net of 5 bps | -0.34% |
| daily turnover | 2.4% |
| cost-model cost a year | 1.12% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.53% / -0.37% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 30% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.07 | 0.10 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.47 | -0.29 |
| residual Sharpe after momentum and reversal | 0.22 | 0.06 |
| Sharpe, gross, returns clipped at ±30% | 0.16 | 0.16 |
| rank IC x 100 | 0.10 | -0.08 |
| IC t-stat | 0.27 | -0.28 |
| P&L t-stat, gross, unsmoothed | -1.43 | -0.86 |
| Sharpe, gross, best-net half-life | 0.07 | 0.10 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.14 | -0.06 |
| best-net half-life | 60 | 60 |
| style R² | 0.23 | 0.36 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.07 | **0.22** | -0.23 | 0.02 | 0.17 |
| unsmoothed (h0) | -0.47 | -0.50 | -0.08 | 0.05 | 0.05 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.16 | 0.14 | -0.13 | -0.05 | -0.01 | -0.04 | -0.34 | -0.04 | -0.18 | -0.10 | 0.26 | 0.29 | 0.23 | 0.26 | -0.20 | 0.23 | -0.26 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.76 | -0.47 | -1.49% | 0.49% | 3.9% |
| 2 | -0.63 | -0.38 | -1.28% | 0.43% | 3.4% |
| 5 | -0.78 | -0.55 | -1.70% | 0.41% | 3.3% |
| 10 | -0.64 | -0.42 | -1.56% | 0.42% | 3.3% |
| 20 | -0.21 | -0.01 | -0.55% | 0.37% | 2.9% |
| 40 | -0.29 | -0.09 | -0.77% | 0.35% | 2.8% |
| 60 | -0.14 | 0.07 | -0.34% | 0.31% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.10 | 0.06 | 0.09 | 0.15 | 0.25 | 0.27 | 0.29 | 0.32 | 0.27 | 0.26 | 0.33 | 0.33 | 0.34 | 0.37 | 0.21 | 0.06 | -0.06 | 0.13 | 0.10 | 0.23 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.04 | 0.92 | 0.69 | 0.01 | -0.27 | 0.92 | 0.69 |
| 2013 | 0.64 | 1.46 | 1.23 | 0.13 | -0.16 | 1.46 | 1.23 |
| 2014 | 0.89 | -0.27 | -0.52 | -0.65 | -0.96 | -0.27 | -0.52 |
| 2015 | -0.47 | 0.56 | 0.33 | -1.62 | -2.10 | 0.56 | 0.33 |
| 2016 | -0.37 | 2.40 | 2.15 | 0.89 | 0.55 | 2.40 | 2.15 |
| 2017 | -0.86 | -1.74 | -1.96 | 0.19 | -0.15 | -1.74 | -1.96 |
| 2018 | 0.51 | 0.06 | -0.18 | -1.78 | -2.19 | 0.06 | -0.18 |
| 2019 | 0.99 | 0.00 | -0.20 | 0.85 | 0.48 | 0.00 | -0.20 |
| 2020 | -0.23 | -1.36 | -1.55 | -1.57 | -1.77 | -1.36 | -1.55 |
| 2021 | nan | n/a | n/a | n/a | n/a | n/a | n/a |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.07

- Top 1% of name-days: 2224% of the gross P&L (32% of the absolute contributions); top 10 names: 642%.
- Returns clipped at ±30%: gross Sharpe 0.16 (return a year 0.39% against 0.17%).
- Against the market: long side 0.53% a year (Sharpe 0.19), short side -0.37% (Sharpe -0.27; positive = its names lagged the market); long share 323%. Raw: long 6.98%, short -6.81%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -119% | -0.21% | -0.12 | 0.31 |
| mid | -67% | -0.12% | -0.08 | 0.27 |
| high | 286% | 0.50% | 0.38 | 0.26 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | 0.182% | 104.2% | 1940 |
| TSO@2004-01-02 |  | 0.169% | 96.6% | 1572 |
| ARM@2004-01-02 | MTOR | 0.149% | 85.7% | 1886 |
| KOD@2018-10-04 | KOD | 0.138% | 79.1% | 204 |
| POL@2004-01-02 | AVNT | 0.126% | 72.3% | 2108 |
| LCI@2004-01-02 | LCI | 0.124% | 71.2% | 1563 |
| AMRX@2018-05-07 | AMRX | -0.121% | -69.5% | 42 |
| MKTG@2011-04-21 |  | 0.121% | 69.5% | 334 |
| RDYN@2006-06-28 | CSII | 0.117% | 67.0% | 1352 |
| GME@2004-01-02 | GME | 0.115% | 66.0% | 1843 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-16 | AVII@2004-01-02 | SRPT | 0.02343 | 40.1% | 0.9405% | 53.9% |  |
| 2017-03-01 | BW@2015-07-01 | BW | 0.02009 | -37.4% | -0.7511% | -43.1% |  |
| 2019-07-22 | LCI@2004-01-02 | LCI | 0.01750 | 40.8% | 0.7139% | 41.0% |  |
| 2018-09-20 | CRBP@2015-04-16 | CRBP | 0.01241 | 53.6% | 0.6652% | 38.2% |  |
| 2019-07-10 | AMRX@2018-05-07 | AMRX | 0.01749 | -36.0% | -0.6294% | -36.1% |  |
| 2020-03-17 | DBD@2004-01-02 | DBD | 0.01218 | 49.4% | 0.6015% | 34.5% |  |
| 2012-07-26 | AKAM@2004-01-02 | AKAM | 0.02437 | 24.0% | 0.5858% | 33.6% |  |
| 2012-11-14 | ANF@2004-01-02 | ANF | 0.01654 | 34.4% | 0.5698% | 32.7% |  |
| 2012-07-25 | NFLX@2004-01-02 | NFLX | 0.02027 | -25.0% | -0.5072% | -29.1% |  |
| 2019-07-25 | DBD@2004-01-02 | DBD | 0.01771 | 28.0% | 0.4957% | 28.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.47

- Top 1% of name-days: -151% of the gross P&L (45% of the absolute contributions); top 10 names: 7%.
- Returns clipped at ±30%: gross Sharpe -0.46 (return a year -0.87% against -0.92%).
- Against the market: long side -0.79% a year (Sharpe -0.30), short side -0.13% (Sharpe -0.10; positive = its names lagged the market); long share 86%. Raw: long 1.93%, short -2.85%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 5% | -0.05% | -0.04 | 0.11 |
| mid | 83% | -0.76% | -0.54 | 0.10 |
| high | 12% | -0.11% | -0.11 | 0.09 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SM@2004-01-02 | SM | -0.177% | 19.1% | 685 |
| CLB@2004-01-02 | CLB | -0.165% | 17.8% | 746 |
| LPI@2011-12-15 | LPI | 0.141% | -15.2% | 498 |
| LACO@2004-01-02 | GDEN | 0.136% | -14.7% | 211 |
| CLF@2004-01-02 | CLF | 0.130% | -14.0% | 604 |
| SPN@2004-01-02 | SPN | -0.128% | 13.8% | 574 |
| MTDR@2012-02-02 | MTDR | -0.114% | 12.4% | 628 |
| CRR@2004-01-02 | CRR | 0.109% | -11.8% | 535 |
| DBD@2004-01-02 | DBD | -0.100% | 10.8% | 627 |
| HIBB@2004-01-02 | HIBB | 0.099% | -10.7% | 746 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-09 | MTDR@2012-02-02 | MTDR | 0.01516 | -64.1% | -0.9721% | 10.5% |  |
| 2020-03-19 | UCO@2004-01-02 | AROC | 0.01425 | 66.2% | 0.9431% | -10.2% |  |
| 2020-03-09 | SM@2004-01-02 | SM | 0.01503 | -61.3% | -0.9207% | 10.0% |  |
| 2020-03-19 | EBIX@2004-01-02 | EBIX | 0.01459 | 58.6% | 0.8554% | -9.3% |  |
| 2020-03-17 | DBD@2004-01-02 | DBD | 0.01493 | 49.4% | 0.7372% | -8.0% |  |
| 2020-03-18 | UCO@2004-01-02 | AROC | 0.01486 | -44.4% | -0.6606% | 7.2% |  |
| 2020-03-09 | CLB@2004-01-02 | CLB | 0.01515 | -43.3% | -0.6557% | 7.1% |  |
| 2014-12-09 | GDP@2004-01-02 | GDP | 0.01697 | 38.2% | 0.6478% | -7.0% |  |
| 2020-03-24 | LACO@2004-01-02 | GDEN | 0.01228 | 51.8% | 0.6354% | -6.9% |  |
| 2014-11-28 | GDP@2004-01-02 | GDP | 0.01709 | -34.2% | -0.5853% | 6.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.07 | -0.08 | 0.41 |

## Trials

Trials in this window, every evaluation counted: **43,094**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
