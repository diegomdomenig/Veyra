# r2_ow23_forced_vs_chosen_selling__all

13F implied flows of active filers (10-500 positions): forced sellers (outflow <= -15%, cut >= 60% of positions) vs chosen sales (flow >= -5%, cut <= 40%); every filer from 10 positions (giants included).

Family OW, catalogue idea OW23; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **-0.27** |
| Sharpe, gross, unsmoothed | -0.35 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | -0.46 / -0.50 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | -0.24 / -0.36 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 165% / 16% / -47% |
| rank IC (1 session ahead), mean | -0.0001 |
| IC information ratio, annualised | -0.05 |
| IC t-stat (Newey-West, 10 lags) | -0.18 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0001 / -0.20 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.19 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.29 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.69 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.69 |
| Sharpe, net, traded one session later | -0.70 |
| Sharpe, net of the cost model ($100M) | -1.12 |
| annual return, net of 5 bps | -1.03% |
| daily turnover | 2.8% |
| cost-model cost a year | 1.00% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.35% / -0.09% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.78.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.27 | -0.06 |
| best-gross half-life | 40 | 40 |
| Sharpe, gross, unsmoothed | -0.35 | -0.15 |
| residual Sharpe after momentum and reversal | -0.46 | -0.18 |
| Sharpe, gross, returns clipped at ±30% | -0.24 | -0.06 |
| rank IC x 100 | -0.01 | -0.08 |
| IC t-stat | -0.18 | -1.33 |
| P&L t-stat, gross, unsmoothed | -1.19 | -0.49 |
| Sharpe, gross, best-net half-life | -0.29 | -0.07 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.69 | -0.39 |
| best-net half-life | 60 | 60 |
| style R² | 0.13 | 0.33 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | -0.27 | **-0.46** | 0.11 | 0.01 | 0.12 |
| unsmoothed (h0) | -0.35 | -0.50 | 0.11 | -0.00 | 0.11 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | -0.02 | 0.05 | -0.02 | 0.03 | 0.00 | 0.32 | -0.05 | 0.14 | 0.10 | -0.13 | -0.08 | -0.07 | -0.01 | 0.11 | 0.13 | -0.99 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.10 | -0.35 | -1.70% | 0.90% | 7.2% |
| 2 | -0.98 | -0.40 | -1.51% | 0.64% | 5.1% |
| 5 | -0.88 | -0.36 | -1.36% | 0.55% | 4.3% |
| 10 | -0.78 | -0.31 | -1.21% | 0.48% | 3.8% |
| 20 | -0.72 | -0.28 | -1.10% | 0.43% | 3.4% |
| 40 | -0.69 | -0.27 | -1.04% | 0.37% | 3.0% |
| 60 | -0.69 | -0.29 | -1.03% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.01 | -0.01 | -0.00 | -0.01 | 0.01 | 0.01 | 0.02 | 0.03 | 0.05 | 0.04 | 0.05 | 0.06 | 0.06 | 0.06 | 0.07 | 0.07 | 0.07 | 0.06 | 0.07 | 0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.06 | -1.25 | -1.75 | -0.71 | -1.63 | -1.16 | -1.64 |
| 2013 | -0.02 | 0.19 | -0.37 | 0.37 | -0.80 | 0.14 | -0.39 |
| 2014 | -0.07 | -1.52 | -2.00 | -1.49 | -2.39 | -1.49 | -1.95 |
| 2015 | 0.20 | -0.34 | -0.78 | 0.41 | -0.39 | -0.64 | -1.07 |
| 2016 | -0.26 | -1.21 | -1.62 | -1.03 | -1.75 | -1.04 | -1.44 |
| 2017 | 0.08 | 0.41 | 0.03 | 0.00 | -0.69 | 0.44 | 0.07 |
| 2018 | -0.02 | 0.01 | -0.47 | 0.94 | 0.11 | -0.00 | -0.46 |
| 2019 | 0.02 | -0.15 | -0.61 | -0.04 | -0.77 | -0.30 | -0.75 |
| 2020 | 0.03 | 0.18 | -0.14 | -0.91 | -1.44 | 0.10 | -0.21 |
| 2021 | -0.13 | 0.29 | -0.06 | -0.65 | -1.33 | 0.40 | 0.06 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe -0.27

- Top 1% of name-days: 165% of the gross P&L (16% of the absolute contributions); top 10 names: -47%.
- Returns clipped at ±30%: gross Sharpe -0.24 (return a year -0.35% against -0.42%).
- Against the market: long side -0.35% a year (Sharpe -0.29), short side -0.07% (Sharpe -0.06; positive = its names lagged the market); long share 84%. Raw: long 7.50%, short -7.92%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 11% | -0.05% | -0.05 | 0.33 |
| mid | -23% | 0.10% | 0.10 | 0.36 |
| high | 112% | -0.47% | -0.57 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ZGNX@2010-11-23 | ZGNX | 0.069% | -16.7% | 1574 |
| MARA@2014-07-28 | MARA | 0.050% | -12.0% | 251 |
| SGY@2004-01-02 | SGY | 0.048% | -11.5% | 1027 |
| ATI@2004-01-02 | ATI | -0.047% | 11.4% | 2517 |
| NVAX@2004-01-02 | NVAX | -0.046% | 11.1% | 985 |
| STM@2004-01-02 | STM | 0.042% | -10.2% | 2517 |
| MED@2004-01-02 | MED | 0.040% | -9.6% | 2517 |
| PLCE@2004-01-02 | PLCE | 0.039% | -9.4% | 2517 |
| ADPT@2014-06-25 | ADPT | 0.038% | -9.1% | 442 |
| CRC@2014-12-01 | CRC | -0.037% | 9.0% | 943 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00197 | 199.7% | -0.3930% | 9.5% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00223 | 172.2% | 0.3837% | -9.2% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00095 | 281.1% | -0.2673% | 6.4% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00226 | 109.7% | 0.2477% | -6.0% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00104 | 193.5% | 0.2019% | -4.9% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | -0.00231 | 87.3% | -0.2015% | 4.9% |  |
| 2020-03-19 | FLR@2004-01-02 | FLR | -0.00241 | 76.2% | -0.1834% | 4.4% |  |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | 0.00214 | -85.4% | -0.1828% | 4.4% | yes |
| 2017-12-22 | RXDX@2014-03-14 | RXDX | 0.00235 | 72.7% | 0.1708% | -4.1% |  |
| 2012-11-01 | CMVT@2004-01-02 | CMVT | 0.00339 | -48.4% | -0.1643% | 4.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.35

- Top 1% of name-days: 5% of the gross P&L (16% of the absolute contributions); top 10 names: -4%.
- Returns clipped at ±30%: gross Sharpe -0.36 (return a year -0.53% against -0.54%).
- Against the market: long side -0.34% a year (Sharpe -0.29), short side -0.22% (Sharpe -0.19; positive = its names lagged the market); long share 61%. Raw: long 7.52%, short -8.06%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 5% | -0.03% | -0.03 | 0.33 |
| mid | -6% | 0.03% | 0.04 | 0.36 |
| high | 101% | -0.55% | -0.65 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ZGNX@2010-11-23 | ZGNX | 0.064% | -11.8% | 1574 |
| NVAX@2004-01-02 | NVAX | -0.046% | 8.5% | 985 |
| PLCE@2004-01-02 | PLCE | 0.045% | -8.3% | 2517 |
| CSIQ@2006-11-09 | CSIQ | -0.042% | 7.8% | 2142 |
| CCXI@2012-02-08 | CCXI | -0.040% | 7.4% | 483 |
| ATI@2004-01-02 | ATI | -0.039% | 7.2% | 2517 |
| BLUE@2013-06-19 | BLUE | 0.039% | -7.2% | 1868 |
| X@2004-01-02 | X | 0.038% | -7.1% | 2517 |
| ADPT@2014-06-25 | ADPT | 0.037% | -6.9% | 442 |
| BE@2018-07-25 | BE | -0.035% | 6.4% | 547 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00214 | 172.2% | 0.3688% | -6.8% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00135 | 199.7% | -0.2704% | 5.0% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00219 | 99.8% | 0.2187% | -4.0% |  |
| 2016-06-27 | HTWR@2009-02-25 | HTWR | -0.00215 | 92.8% | -0.1995% | 3.7% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00162 | 120.1% | -0.1943% | 3.6% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | 0.00208 | 92.5% | 0.1926% | -3.6% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00068 | 281.1% | -0.1898% | 3.5% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | -0.00207 | 87.3% | -0.1809% | 3.3% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | 0.00162 | 106.0% | 0.1712% | -3.2% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | -0.00196 | 84.4% | -0.1655% | 3.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.03 | 0.02 | -0.02 |

## Trials

Trials in this window, every evaluation counted: **25,524**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
