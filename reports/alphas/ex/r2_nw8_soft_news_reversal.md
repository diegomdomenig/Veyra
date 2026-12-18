# r2_nw8_soft_news_reversal

Minus z[k] (industry-adjusted move of session k over sigma63) where k was SOFTONLY (a non-LIST article in its close-to-close window, none with a hard corporate or analyst channel) and |z[k]| >= 1; decayed linearly over rows k+1 .. k+5 (catalogue variant a), standardised among live event names.

Family NW, catalogue idea NW8; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.06** |
| Sharpe, gross, unsmoothed | -0.17 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | -0.09 / -0.31 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | -0.01 / -0.28 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 423% / 34% / 102% |
| rank IC (1 session ahead), mean | -0.0007 |
| IC information ratio, annualised | -0.48 |
| IC t-stat (Newey-West, 10 lags) | -1.54 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0041 / -1.39 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.59 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.05 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.29 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.34 |
| Sharpe, net, traded one session later | -0.28 |
| Sharpe, net of the cost model ($100M) | -0.80 |
| annual return, net of 5 bps | -0.81% |
| daily turnover | 5.5% |
| cost-model cost a year | 2.09% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.32% / -0.16% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 86% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.81.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.06 | 0.07 |
| best-gross half-life | 20 | 0 |
| Sharpe, gross, unsmoothed | -0.17 | 0.07 |
| residual Sharpe after momentum and reversal | -0.09 | -0.13 |
| Sharpe, gross, returns clipped at ±30% | -0.01 | 0.00 |
| rank IC x 100 | -0.07 | -0.03 |
| IC t-stat | -1.54 | -0.53 |
| P&L t-stat, gross, unsmoothed | -0.59 | 0.28 |
| Sharpe, gross, best-net half-life | 0.05 | 0.06 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.29 | -0.21 |
| best-net half-life | 40 | 40 |
| style R² | 0.07 | 0.14 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.06 | **-0.09** | -0.06 | 0.19 | 0.06 |
| unsmoothed (h0) | -0.17 | -0.31 | 0.01 | 0.47 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.11 | 0.09 | 0.01 | -0.05 | -0.01 | 0.07 | -0.12 | -0.17 | -0.03 | -0.15 | 0.04 | 0.09 | 0.07 | 0.06 | 0.01 | 0.07 | -0.48 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.18 | -0.17 | -11.75% | 9.86% | 78.3% |
| 2 | -1.19 | -0.47 | -8.07% | 4.62% | 36.7% |
| 5 | -0.76 | -0.18 | -3.67% | 2.55% | 20.3% |
| 10 | -0.53 | -0.05 | -2.01% | 1.57% | 12.4% |
| 20 | -0.34 | 0.06 | -1.05% | 0.99% | 7.8% |
| 40 | -0.29 | 0.05 | -0.81% | 0.70% | 5.5% |
| 60 | -0.30 | 0.02 | -0.80% | 0.60% | 4.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.07 | -0.10 | -0.05 | -0.03 | -0.03 | 0.07 | 0.01 | 0.02 | -0.05 | 0.04 | 0.05 | 0.01 | 0.02 | 0.04 | 0.06 | 0.06 | 0.02 | -0.06 | -0.03 | 0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.21 | -0.53 | -0.90 | -1.67 | -2.88 | -0.32 | -0.61 |
| 2013 | 0.11 | 0.66 | 0.07 | 1.73 | 0.31 | 0.37 | -0.13 |
| 2014 | -0.12 | -0.04 | -0.70 | -2.49 | -4.17 | 0.75 | 0.14 |
| 2015 | -0.33 | -1.06 | -1.52 | -0.46 | -1.68 | -0.92 | -1.33 |
| 2016 | 0.21 | -0.90 | -1.29 | 0.15 | -0.96 | -0.30 | -0.67 |
| 2017 | -0.23 | 0.91 | 0.50 | -0.28 | -1.86 | 0.59 | 0.26 |
| 2018 | -0.08 | 0.13 | -0.26 | -0.31 | -1.31 | 0.01 | -0.33 |
| 2019 | -0.08 | -1.52 | -1.83 | 1.45 | 0.58 | -1.58 | -1.87 |
| 2020 | 0.14 | 0.99 | 0.67 | 0.13 | -0.52 | 0.63 | 0.34 |
| 2021 | -0.06 | 1.41 | 1.02 | -0.78 | -1.54 | 1.01 | 0.68 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.06

- Top 1% of name-days: 423% of the gross P&L (34% of the absolute contributions); top 10 names: 102%.
- Returns clipped at ±30%: gross Sharpe -0.01 (return a year -0.02% against 0.18%).
- Against the market: long side 0.27% a year (Sharpe 0.09), short side -0.06% (Sharpe -0.02; positive = its names lagged the market); long share 128%. Raw: long 8.12%, short -7.93%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -231% | -0.43% | -0.26 | 0.17 |
| mid | 292% | 0.54% | 0.30 | 0.28 |
| high | 39% | 0.07% | 0.03 | 0.55 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | 0.203% | 109.7% | 966 |
| BODY@2010-10-15 | BODY | -0.196% | -105.9% | 398 |
| FSLR@2006-11-17 | FSLR | -0.192% | -103.9% | 2517 |
| DB@2004-01-02 | DB | 0.134% | 72.5% | 2517 |
| DALw@2007-04-26 | DAL | 0.123% | 66.7% | 2517 |
| AMC@2013-12-18 | AMC | 0.118% | 63.9% | 949 |
| TKMR@2010-11-15 | ABUS | -0.110% | -59.4% | 433 |
| SPPI@2004-01-02 | SPPI | -0.109% | -59.0% | 1513 |
| SPWRA@2008-09-30 | SPWR | 0.109% | 58.8% | 1927 |
| CARA@2014-01-31 | CARA | 0.109% | 58.7% | 574 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-05-04 | BODY@2010-10-15 | BODY | 0.03749 | -48.6% | -1.8201% | -98.6% |  |
| 2020-12-02 | FCEL@2004-01-02 | FCEL | 0.05993 | -20.0% | -1.1986% | -64.9% |  |
| 2017-10-18 | SPPI@2004-01-02 | SPPI | -0.02982 | 36.0% | -1.0744% | -58.2% |  |
| 2021-02-02 | AMC@2013-12-18 | AMC | -0.01978 | -41.2% | 0.8152% | 44.2% |  |
| 2021-02-02 | RIMM@2004-01-02 | BB | -0.03719 | -21.1% | 0.7829% | 42.4% |  |
| 2019-12-30 | WVE@2015-11-11 | WVE | 0.01582 | -49.5% | -0.7826% | -42.4% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | 0.00806 | 96.0% | 0.7736% | 41.9% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00628 | 120.1% | 0.7536% | 40.8% |  |
| 2019-06-04 | ZYNE@2015-08-05 | ZYNE | -0.05700 | 12.7% | -0.7247% | -39.3% |  |
| 2021-06-14 | DPHC@2019-04-17 | RIDE | 0.03826 | -18.8% | -0.7210% | -39.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.17

- Top 1% of name-days: 3% of the gross P&L (17% of the absolute contributions); top 10 names: 1%.
- Returns clipped at ±30%: gross Sharpe -0.28 (return a year -2.44% against -1.68%).
- Against the market: long side 1.08% a year (Sharpe 0.14), short side -2.76% (Sharpe -0.35; positive = its names lagged the market); long share -64%. Raw: long 7.56%, short -9.24%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 69% | -1.15% | -0.22 | 0.13 |
| mid | -39% | 0.66% | 0.11 | 0.21 |
| high | 70% | -1.18% | -0.17 | 0.51 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CYRX@2015-07-24 | CYRX | -0.761% | 45.4% | 19 |
| RARX@2016-10-26 | RARX | 0.668% | -39.9% | 5 |
| AIMT@2015-08-06 | AIMT | 0.521% | -31.1% | 39 |
| TLRY@2018-07-19 | TLRY | 0.508% | -30.3% | 52 |
| BLUE@2013-06-19 | BLUE | -0.468% | 27.9% | 96 |
| AMC@2013-12-18 | AMC | -0.457% | 27.2% | 78 |
| RIMM@2004-01-02 | BB | -0.448% | 26.7% | 209 |
| TTWO@2004-01-02 | TTWO | 0.437% | -26.1% | 181 |
| BA@2004-01-02 | BA | -0.432% | 25.8% | 516 |
| VRX@2004-01-02 | BHC | 0.410% | -24.4% | 214 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-10-10 | RARX@2016-10-26 | RARX | 0.06510 | 101.1% | 6.5817% | -39.3% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.05878 | 95.2% | -5.5972% | 33.4% |  |
| 2020-08-26 | CYRX@2015-07-24 | CYRX | -0.18173 | 27.9% | -5.0781% | 30.3% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.02642 | 171.6% | 4.5337% | -27.1% |  |
| 2018-09-25 | TGTX@2013-05-30 | TGTX | 0.08889 | -44.3% | -3.9401% | 23.5% |  |
| 2016-03-01 | PTCT@2013-06-20 | PTCT | 0.12907 | -30.5% | -3.9303% | 23.5% |  |
| 2021-06-02 | BBBY@2004-01-02 | BBBY | -0.06304 | 62.1% | -3.9149% | 23.4% |  |
| 2015-06-01 | SINA@2004-01-02 | SINA | 0.15769 | 23.3% | 3.6703% | -21.9% |  |
| 2018-01-22 | VR@2007-07-25 | VR | 0.07655 | 44.0% | 3.3703% | -20.1% |  |
| 2021-02-11 | TLRY@2018-07-19 | TLRY | -0.06719 | -49.7% | 3.3380% | -19.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.12 | -0.08 | -0.06 |

## Trials

Trials in this window, every evaluation counted: **63,667**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
