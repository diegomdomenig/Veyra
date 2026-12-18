# r2_xs51_insider_vs_short__buy_sht

Doubt test: Insiders vs short sellers: INET = IB - IABS over 63 sessions (IB distinct officer / director buyers, IABS sellers above their seasonal norm, IN25's baseline); SHT = rank of short interest / shares (2018 on) or SH2's pseudo short interest PSI; short build = short-interest surprise u or M_21 of the abnormal short ratio a; among names with IB >= 1 only, score SHT (do insider buys in heavily shorted names beat other insider buys?); position inputs where at least half the universe has u (2018 on), flow inputs before.

Family XS, catalogue idea XS51; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.20** |
| Sharpe, gross, unsmoothed | -0.20 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.16 / -0.16 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.26 / -0.26 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 153% / 12% / -61% |
| rank IC (1 session ahead), mean | -0.0006 |
| IC information ratio, annualised | -0.38 |
| IC t-stat (Newey-West, 10 lags) | -1.06 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0008 / -0.49 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.58 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | -0.22 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.50 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.68 |
| Sharpe, net, traded one session later | -0.49 |
| Sharpe, net of the cost model ($100M) | -0.90 |
| annual return, net of 5 bps | -1.50% |
| daily turnover | 4.8% |
| cost-model cost a year | 1.81% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.14% / -0.80% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.51.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.20 | -0.19 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | -0.20 | -0.19 |
| residual Sharpe after momentum and reversal | -0.16 | -0.30 |
| Sharpe, gross, returns clipped at ±30% | -0.26 | -0.24 |
| rank IC x 100 | -0.06 | -0.15 |
| IC t-stat | -1.06 | -2.06 |
| P&L t-stat, gross, unsmoothed | -0.58 | -0.53 |
| Sharpe, gross, best-net half-life | -0.22 | -0.22 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.50 | -0.34 |
| best-net half-life | 10 | 60 |
| style R² | 0.16 | 0.65 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.20 | **-0.16** | 0.01 | -0.05 | 0.00 |
| unsmoothed (h0) | -0.20 | -0.16 | 0.01 | -0.05 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | 0.01 | 0.14 | 0.04 | -0.09 | 0.34 | -0.01 | 0.06 | 0.01 | 0.00 | -0.05 | -0.07 | -0.03 | 0.02 | 0.11 | 0.16 | -0.68 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.68 | -0.20 | -2.19% | 1.29% | 10.2% |
| 2 | -0.57 | -0.21 | -1.80% | 0.88% | 6.9% |
| 5 | -0.52 | -0.21 | -1.62% | 0.72% | 5.7% |
| 10 | -0.50 | -0.22 | -1.50% | 0.60% | 4.8% |
| 20 | -0.52 | -0.26 | -1.50% | 0.49% | 3.9% |
| 40 | -0.55 | -0.31 | -1.48% | 0.40% | 3.2% |
| 60 | -0.56 | -0.32 | -1.45% | 0.37% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.06 | -0.10 | -0.09 | -0.07 | -0.06 | -0.07 | -0.06 | -0.07 | -0.07 | -0.07 | -0.08 | -0.09 | -0.09 | -0.09 | -0.09 | -0.09 | -0.09 | -0.07 | -0.07 | -0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.11 | -0.85 | -1.42 | -0.85 | -1.42 | -0.72 | -1.05 |
| 2013 | 0.02 | 0.97 | 0.38 | 0.97 | 0.38 | 1.00 | 0.66 |
| 2014 | -0.19 | -0.86 | -1.51 | -0.86 | -1.51 | -0.51 | -0.89 |
| 2015 | -0.39 | -1.39 | -1.86 | -1.39 | -1.86 | -1.67 | -1.94 |
| 2016 | -0.05 | -0.57 | -1.01 | -0.57 | -1.01 | -0.25 | -0.53 |
| 2017 | -0.08 | -1.34 | -1.84 | -1.34 | -1.84 | -1.76 | -2.06 |
| 2018 | -0.11 | 0.08 | -0.40 | 0.08 | -0.40 | -0.08 | -0.37 |
| 2019 | -0.00 | 0.12 | -0.36 | 0.12 | -0.36 | 0.53 | 0.23 |
| 2020 | 0.26 | 1.56 | 1.19 | 1.56 | 1.19 | 1.42 | 1.19 |
| 2021 | 0.05 | -0.34 | -0.77 | -0.34 | -0.77 | -0.49 | -0.73 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.20

- Top 1% of name-days: 153% of the gross P&L (12% of the absolute contributions); top 10 names: -61%.
- Returns clipped at ±30%: gross Sharpe -0.26 (return a year -0.83% against -0.65%).
- Against the market: long side 0.45% a year (Sharpe 0.16), short side -1.11% (Sharpe -0.36; positive = its names lagged the market); long share -68%. Raw: long 8.33%, short -8.99%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 523% | -3.42% | -0.90 | 0.33 |
| mid | -307% | 2.01% | 0.71 | 0.32 |
| high | -116% | 0.76% | 0.38 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TDSC@2004-01-02 | DDD | 0.223% | -34.0% | 763 |
| ENPH@2012-03-30 | ENPH | 0.157% | -24.0% | 155 |
| LGND@2004-01-02 | LGND | 0.135% | -20.6% | 351 |
| LPI@2011-12-15 | LPI | -0.129% | 19.8% | 126 |
| OPK@2007-06-13 | OPK | -0.123% | 18.8% | 1167 |
| MDCO@2004-01-02 | MDCO | 0.123% | -18.7% | 494 |
| ARVN@2018-09-27 | ARVN | 0.121% | -18.5% | 267 |
| TCBI@2004-01-02 | TCBI | 0.118% | -18.1% | 1010 |
| HEES@2006-01-31 | HEES | -0.117% | 17.8% | 721 |
| ET@2004-01-02 | ETFC | -0.107% | 16.4% | 540 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-02-02 | PI@2016-07-21 | PI | -0.01748 | -46.8% | 0.8182% | -12.5% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | 0.00769 | 95.1% | 0.7311% | -11.2% |  |
| 2016-06-29 | ESPR@2013-06-26 | ESPR | -0.01776 | -40.3% | 0.7156% | -11.0% |  |
| 2020-07-21 | OMI@2004-01-02 | OMI | 0.00857 | 81.4% | 0.6969% | -10.7% |  |
| 2012-01-25 | ILMN@2004-01-02 | ILMN | 0.01425 | 46.3% | 0.6605% | -10.1% |  |
| 2013-04-24 | VOCS@2005-12-07 | VOCS | -0.01616 | -37.1% | 0.5999% | -9.2% |  |
| 2020-03-09 | CLR@2007-05-15 | CLR | -0.01023 | -52.5% | 0.5375% | -8.2% |  |
| 2021-01-27 | CVM@2004-01-02 | CVM | 0.00714 | 72.5% | 0.5182% | -7.9% |  |
| 2017-02-03 | ESPR@2013-06-26 | ESPR | -0.01727 | 29.2% | -0.5051% | 7.7% |  |
| 2019-07-10 | AMRX@2018-05-07 | AMRX | -0.01319 | -36.0% | 0.4746% | -7.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.14 | -0.01 | -0.12 |

## Trials

Trials in this window, every evaluation counted: **66,215**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
