# r2_nw8_soft_news_reversal__nx

As main weighted by the chatter (variant e): minus z[k] x log2(1 + number of non-LIST articles on k).

Family NW, catalogue idea NW8; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **-0.01** |
| Sharpe, gross, unsmoothed | -0.23 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | -0.17 / -0.38 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | -0.03 / -0.33 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -903% / 35% / 8% |
| rank IC (1 session ahead), mean | -0.0007 |
| IC information ratio, annualised | -0.48 |
| IC t-stat (Newey-West, 10 lags) | -1.50 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0052 / -1.75 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.81 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.05 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.35 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.39 |
| Sharpe, net, traded one session later | -0.37 |
| Sharpe, net of the cost model ($100M) | -0.79 |
| annual return, net of 5 bps | -1.01% |
| daily turnover | 4.9% |
| cost-model cost a year | 1.91% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.19% / -0.31% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 86% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.80.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.01 | 0.07 |
| best-gross half-life | 20 | 40 |
| Sharpe, gross, unsmoothed | -0.23 | 0.04 |
| residual Sharpe after momentum and reversal | -0.17 | -0.07 |
| Sharpe, gross, returns clipped at ±30% | -0.03 | 0.08 |
| rank IC x 100 | -0.07 | -0.05 |
| IC t-stat | -1.50 | -0.99 |
| P&L t-stat, gross, unsmoothed | -0.81 | 0.14 |
| Sharpe, gross, best-net half-life | -0.05 | 0.06 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.35 | -0.17 |
| best-net half-life | 60 | 60 |
| style R² | 0.07 | 0.15 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | -0.01 | **-0.17** | -0.05 | 0.20 | 0.06 |
| unsmoothed (h0) | -0.23 | -0.38 | 0.03 | 0.44 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.09 | 0.08 | -0.01 | -0.03 | -0.02 | 0.05 | -0.10 | -0.15 | -0.03 | -0.17 | 0.05 | 0.08 | 0.06 | 0.04 | 0.03 | 0.07 | -0.49 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.24 | -0.23 | -12.42% | 9.85% | 78.2% |
| 2 | -1.23 | -0.52 | -8.48% | 4.64% | 36.8% |
| 5 | -0.80 | -0.23 | -3.95% | 2.56% | 20.3% |
| 10 | -0.58 | -0.11 | -2.27% | 1.58% | 12.5% |
| 20 | -0.39 | -0.01 | -1.29% | 1.00% | 7.9% |
| 40 | -0.36 | -0.03 | -1.06% | 0.71% | 5.6% |
| 60 | -0.35 | -0.05 | -1.01% | 0.61% | 4.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.07 | -0.11 | -0.06 | -0.03 | -0.03 | 0.04 | 0.02 | 0.00 | -0.01 | 0.07 | 0.11 | 0.03 | 0.01 | 0.05 | 0.05 | 0.02 | 0.03 | -0.02 | -0.02 | 0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.13 | -0.76 | -1.13 | -1.40 | -2.61 | -0.32 | -0.60 |
| 2013 | 0.16 | 0.55 | -0.01 | 1.79 | 0.34 | 0.11 | -0.34 |
| 2014 | -0.10 | -0.04 | -0.69 | -2.54 | -4.23 | 1.19 | 0.64 |
| 2015 | -0.31 | -1.32 | -1.78 | -0.50 | -1.76 | -1.01 | -1.41 |
| 2016 | 0.09 | -0.77 | -1.14 | 0.03 | -1.06 | -0.10 | -0.47 |
| 2017 | -0.21 | 0.93 | 0.52 | -0.56 | -2.17 | 0.36 | 0.07 |
| 2018 | -0.07 | 0.25 | -0.13 | -0.23 | -1.13 | -0.04 | -0.33 |
| 2019 | -0.02 | -1.80 | -2.11 | 1.11 | 0.26 | -1.84 | -2.11 |
| 2020 | -0.03 | 0.85 | 0.53 | -0.09 | -0.75 | 0.13 | -0.14 |
| 2021 | -0.03 | 1.17 | 0.86 | -0.71 | -1.44 | 0.68 | 0.45 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe -0.01

- Top 1% of name-days: -903% of the gross P&L (35% of the absolute contributions); top 10 names: 8%.
- Returns clipped at ±30%: gross Sharpe -0.03 (return a year -0.10% against -0.04%).
- Against the market: long side 0.13% a year (Sharpe 0.04), short side -0.14% (Sharpe -0.04; positive = its names lagged the market); long share -641%. Raw: long 7.98%, short -8.02%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 1152% | -0.47% | -0.29 | 0.17 |
| mid | -1034% | 0.42% | 0.23 | 0.27 |
| high | -18% | 0.01% | 0.00 | 0.56 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AMC@2013-12-18 | AMC | 0.209% | -510.0% | 949 |
| FSLR@2006-11-17 | FSLR | -0.187% | 456.1% | 2517 |
| BODY@2010-10-15 | BODY | -0.183% | 446.4% | 398 |
| NVAX@2004-01-02 | NVAX | 0.145% | -354.7% | 966 |
| ROKU@2017-09-28 | ROKU | -0.136% | 332.8% | 805 |
| RIMM@2004-01-02 | BB | 0.130% | -318.4% | 2307 |
| DALw@2007-04-26 | DAL | 0.130% | -318.0% | 2517 |
| F@2004-01-02 | F | -0.127% | 311.4% | 2496 |
| DB@2004-01-02 | DB | 0.126% | -308.2% | 2517 |
| TGTX@2013-05-30 | TGTX | -0.111% | 270.6% | 1006 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-02-02 | AMC@2013-12-18 | AMC | -0.04224 | -41.2% | 1.7404% | -425.8% |  |
| 2012-05-04 | BODY@2010-10-15 | BODY | 0.03500 | -48.6% | -1.6995% | 415.8% |  |
| 2021-02-02 | RIMM@2004-01-02 | BB | -0.06210 | -21.1% | 1.3074% | -319.9% |  |
| 2020-12-02 | FCEL@2004-01-02 | FCEL | 0.06117 | -20.0% | -1.2234% | 299.4% |  |
| 2017-10-18 | SPPI@2004-01-02 | SPPI | -0.02547 | 36.0% | -0.9176% | 224.5% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00633 | 130.4% | 0.8253% | -201.9% |  |
| 2021-06-14 | DPHC@2019-04-17 | RIDE | 0.04294 | -18.8% | -0.8091% | 198.0% |  |
| 2019-12-30 | WVE@2015-11-11 | WVE | 0.01610 | -49.5% | -0.7962% | 194.8% |  |
| 2017-01-09 | ARIA@2004-01-02 | ARIA | 0.00989 | 72.9% | 0.7202% | -176.2% |  |
| 2019-06-04 | ZYNE@2015-08-05 | ZYNE | -0.05633 | 12.7% | -0.7162% | 175.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.23

- Top 1% of name-days: -38% of the gross P&L (17% of the absolute contributions); top 10 names: 9%.
- Returns clipped at ±30%: gross Sharpe -0.33 (return a year -2.90% against -2.36%).
- Against the market: long side -0.01% a year (Sharpe -0.00), short side -2.35% (Sharpe -0.29; positive = its names lagged the market); long share 0%. Raw: long 6.48%, short -8.83%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 54% | -1.28% | -0.25 | 0.12 |
| mid | -22% | 0.53% | 0.09 | 0.21 |
| high | 68% | -1.60% | -0.23 | 0.52 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CYRX@2015-07-24 | CYRX | -0.698% | 29.6% | 19 |
| RARX@2016-10-26 | RARX | 0.672% | -28.5% | 5 |
| BA@2004-01-02 | BA | -0.519% | 22.0% | 516 |
| RIMM@2004-01-02 | BB | -0.498% | 21.1% | 209 |
| BLUE@2013-06-19 | BLUE | -0.481% | 20.4% | 96 |
| AIMT@2015-08-06 | AIMT | 0.479% | -20.3% | 39 |
| TLRY@2018-07-19 | TLRY | 0.453% | -19.2% | 52 |
| AMC@2013-12-18 | AMC | -0.438% | 18.6% | 78 |
| VR@2007-07-25 | VR | 0.414% | -17.6% | 16 |
| TTWO@2004-01-02 | TTWO | 0.406% | -17.2% | 181 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-10-10 | RARX@2016-10-26 | RARX | 0.06549 | 101.1% | 6.6210% | -28.1% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.05668 | 95.2% | -5.3970% | 22.9% |  |
| 2018-09-25 | TGTX@2013-05-30 | TGTX | 0.10957 | -44.3% | -4.8567% | 20.6% |  |
| 2020-08-26 | CYRX@2015-07-24 | CYRX | -0.17047 | 27.9% | -4.7634% | 20.2% |  |
| 2018-01-22 | VR@2007-07-25 | VR | 0.09317 | 44.0% | 4.1021% | -17.4% |  |
| 2016-03-01 | PTCT@2013-06-20 | PTCT | 0.13422 | -30.5% | -4.0873% | 17.4% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.02370 | 171.6% | 4.0666% | -17.3% |  |
| 2021-06-02 | BBBY@2004-01-02 | BBBY | -0.06509 | 62.1% | -4.0423% | 17.2% |  |
| 2015-06-01 | SINA@2004-01-02 | SINA | 0.15769 | 23.3% | 3.6703% | -15.6% |  |
| 2021-02-11 | TLRY@2018-07-19 | TLRY | -0.06768 | -49.7% | 3.3624% | -14.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.10 | -0.11 | -0.04 |

## Trials

Trials in this window, every evaluation counted: **63,849**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
