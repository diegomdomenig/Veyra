# r2_sh60_ftd_persistence__n126_hisir_z

SH60: persistent fails to deliver (shares can't be found) precede low returns; raw = -[fd_W(c) + 0.5 * 1(fend >= c)], fs = SEC fails balance / shares outstanding, fd_W(c) = share of the W latest visible settlement dates (files known by t) with fs >= c, fend = fs on the newest visible date; W = 42 dates, c = 0.05% of shares unless stated; W = 126 dates, names with short interest over shares at or above the day's median only (gated; 2018 on), z transform.

Family SH, catalogue idea SH60; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.04** |
| Sharpe, gross, unsmoothed | 0.00 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.02 / -0.09 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.12 / 0.15 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -1683% / 23% / -445% |
| rank IC (1 session ahead), mean | -0.0005 |
| IC information ratio, annualised | -0.12 |
| IC t-stat (Newey-West, 10 lags) | -0.25 |
| years with positive IC | 10% |
| share of names scored exactly 0 (sparse above 50%) | 28% |
| event IC (scored names only), mean / t-stat | 0.0028 / 1.59 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.01 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.04 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.06 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.06 |
| Sharpe, net, traded one session later | -0.08 |
| Sharpe, net of the cost model ($100M) | -0.26 |
| annual return, net of 5 bps | -0.19% |
| daily turnover | 1.6% |
| cost-model cost a year | 0.86% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.03% / 0.15% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 40% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.85.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.04 | 0.02 |
| best-gross half-life | 60 | 20 |
| Sharpe, gross, unsmoothed | 0.00 | -0.02 |
| residual Sharpe after momentum and reversal | -0.02 | 0.09 |
| Sharpe, gross, returns clipped at ±30% | 0.12 | 0.14 |
| rank IC x 100 | -0.05 | 0.13 |
| IC t-stat | -0.25 | 1.05 |
| P&L t-stat, gross, unsmoothed | 0.01 | -0.06 |
| Sharpe, gross, best-net half-life | 0.04 | 0.01 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.06 | -0.04 |
| best-net half-life | 60 | 60 |
| style R² | 0.32 | 0.46 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.04 | **-0.02** | -0.01 | 0.06 | 0.01 |
| unsmoothed (h0) | 0.00 | -0.09 | -0.00 | 0.12 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.05 | 0.03 | -0.33 | 0.09 | 0.09 | -0.42 | -0.05 | -0.14 | 0.07 | 0.13 | -0.04 | 0.08 | 0.14 | 0.08 | -0.04 | 0.32 | -0.30 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.17 | 0.00 | -0.60% | 0.52% | 4.1% |
| 2 | -0.14 | 0.01 | -0.48% | 0.40% | 3.2% |
| 5 | -0.13 | 0.00 | -0.42% | 0.33% | 2.6% |
| 10 | -0.10 | 0.01 | -0.34% | 0.27% | 2.1% |
| 20 | -0.07 | 0.03 | -0.24% | 0.23% | 1.8% |
| 40 | -0.07 | 0.03 | -0.22% | 0.21% | 1.6% |
| 60 | -0.06 | 0.04 | -0.19% | 0.20% | 1.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.05 | -0.06 | -0.10 | -0.10 | -0.10 | -0.09 | -0.08 | -0.09 | -0.08 | -0.11 | -0.10 | -0.10 | -0.08 | -0.08 | -0.10 | -0.07 | -0.05 | -0.05 | -0.07 | -0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2014 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2015 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2016 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2017 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2018 | -0.07 | 0.54 | 0.31 | 1.25 | 0.75 | 0.54 | 0.31 |
| 2019 | -0.02 | 0.76 | 0.55 | 0.90 | 0.50 | 0.76 | 0.55 |
| 2020 | 0.09 | -0.90 | -1.07 | -0.98 | -1.26 | -0.90 | -1.07 |
| 2021 | -0.20 | 0.20 | 0.10 | -0.11 | -0.30 | 0.20 | 0.10 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.04

- Top 1% of name-days: -1683% of the gross P&L (23% of the absolute contributions); top 10 names: -445%.
- Returns clipped at ±30%: gross Sharpe 0.12 (return a year 0.38% against 0.11%).
- Against the market: long side -0.03% a year (Sharpe -0.01), short side 0.15% (Sharpe 0.04; positive = its names lagged the market); long share -26%. Raw: long 3.21%, short -3.10%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 786% | 0.90% | 0.39 | 0.14 |
| mid | 484% | 0.55% | 0.39 | 0.15 |
| high | -1170% | -1.34% | -0.56 | 0.10 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | -0.180% | -158.1% | 464 |
| EOLS@2018-02-08 | EOLS | 0.130% | 113.6% | 274 |
| CVM@2004-01-02 | CVM | -0.128% | -111.9% | 588 |
| BLNK@2018-02-14 | BLNK | -0.124% | -109.1% | 336 |
| RAD@2004-01-02 | RAD | -0.107% | -94.0% | 652 |
| GME@2004-01-02 | GME | -0.106% | -93.1% | 768 |
| MJES@2005-01-26 | PTE | 0.098% | 86.3% | 272 |
| DMN@2004-01-02 | PYX | 0.098% | 85.8% | 332 |
| CPE@2004-01-02 | CPE | -0.095% | -83.0% | 622 |
| CWH@2016-10-07 | CWH | -0.093% | -81.8% | 939 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | CVM@2004-01-02 | CVM | -0.00776 | 72.5% | -0.5629% | -49.4% |  |
| 2020-03-26 | TLRY@2018-07-19 | TLRY | -0.00974 | 56.7% | -0.5526% | -48.5% |  |
| 2020-03-19 | TLRY@2018-07-19 | TLRY | -0.00962 | 55.9% | -0.5373% | -47.2% |  |
| 2018-09-27 | GERN@2004-01-02 | GERN | -0.00735 | -62.9% | 0.4628% | 40.6% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00320 | 134.8% | -0.4321% | -37.9% |  |
| 2021-02-10 | TLRY@2018-07-19 | TLRY | -0.00728 | 50.9% | -0.3709% | -32.5% |  |
| 2018-01-17 | JUNO@2014-12-19 | JUNO | -0.00688 | 51.9% | -0.3570% | -31.3% |  |
| 2021-02-11 | TLRY@2018-07-19 | TLRY | -0.00717 | -49.7% | 0.3560% | 31.2% |  |
| 2019-08-13 | BE@2018-07-25 | BE | -0.00823 | -42.5% | 0.3497% | 30.7% |  |
| 2018-12-27 | WATT@2014-03-28 | WATT | -0.00627 | 53.7% | -0.3367% | -29.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.00

- Top 1% of name-days: -25068% of the gross P&L (21% of the absolute contributions); top 10 names: -5158%.
- Returns clipped at ±30%: gross Sharpe 0.15 (return a year 0.49% against 0.01%).
- Against the market: long side -0.06% a year (Sharpe -0.02), short side 0.08% (Sharpe 0.02; positive = its names lagged the market); long share -382%. Raw: long 3.18%, short -3.17%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 5630% | 0.81% | 0.35 | 0.13 |
| mid | 4262% | 0.61% | 0.41 | 0.16 |
| high | -9792% | -1.41% | -0.55 | 0.10 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.157% | -1089.8% | 760 |
| CRC@2014-12-01 | CRC | 0.151% | 1051.3% | 558 |
| NVAX@2004-01-02 | NVAX | -0.139% | -962.3% | 464 |
| ITCI@2014-01-31 | ITCI | -0.132% | -913.5% | 1000 |
| IPOA@2017-09-29 | SPCE | -0.123% | -852.2% | 527 |
| RAD@2004-01-02 | RAD | -0.121% | -836.8% | 652 |
| CVM@2004-01-02 | CVM | -0.119% | -825.0% | 588 |
| BLNK@2018-02-14 | BLNK | -0.119% | -824.6% | 336 |
| EOLS@2018-02-08 | EOLS | 0.116% | 806.6% | 274 |
| CWH@2016-10-07 | CWH | -0.103% | -712.0% | 939 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00792 | 193.5% | -1.5321% | -1064.5% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00484 | 134.8% | -0.6521% | -453.1% |  |
| 2021-01-27 | CVM@2004-01-02 | CVM | -0.00845 | 72.5% | -0.6127% | -425.7% |  |
| 2020-03-18 | PCR@2004-01-02 | TPC | -0.00795 | 60.8% | -0.4833% | -335.8% |  |
| 2018-09-27 | GERN@2004-01-02 | GERN | -0.00763 | -62.9% | 0.4800% | 333.5% |  |
| 2020-03-19 | PCR@2004-01-02 | TPC | -0.00725 | 65.2% | -0.4726% | -328.3% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00486 | 92.7% | -0.4502% | -312.8% |  |
| 2018-10-18 | ECYT@2011-02-04 | ECYT | -0.00855 | 50.4% | -0.4307% | -299.3% |  |
| 2020-03-19 | TLRY@2018-07-19 | TLRY | -0.00763 | 55.9% | -0.4264% | -296.2% |  |
| 2020-03-26 | TLRY@2018-07-19 | TLRY | -0.00683 | 56.7% | -0.3878% | -269.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.09 | 0.12 | 0.12 |

## Trials

Trials in this window, every evaluation counted: **73,103**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
