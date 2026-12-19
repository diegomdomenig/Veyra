# r2_in35_no_sell_into_strength__vs_z1p75

IN35: the price is up, the window is open, and the usual sellers are absent. (i) at least 3 distinct officers or directors (people) with a sale (code S, VLINK excluded) known in each of the 3 previous years; (ii) Z(t - 63, t - 1) >= 1.75 (industry-relative log return over sigma63 sqrt(63)); (iii) the firm's usual trading window (catalogue I11: the densest run of its insiders' non-plan trade days by session of the quarter, over 12 previous quarters) opened 10 to 40 sessions before t; traded only among names meeting (i)-(iii) (at most 40 sessions of a run): +1 if no such sale is known in the last 40 sessions, -1 if one is.

Family IN, catalogue idea IN35; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **1.00** |
| Sharpe, gross, unsmoothed | 0.13 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 1.01 / 0.14 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.99 / 0.13 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 54% / 17% / 99% |
| rank IC (1 session ahead), mean | -0.0001 |
| IC information ratio, annualised | -0.13 |
| IC t-stat (Newey-West, 10 lags) | -0.07 |
| years with positive IC | 0% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0172 / 0.82 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.14 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 1.00 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.76 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.76 |
| Sharpe, net, traded one session later | 0.43 |
| Sharpe, net of the cost model ($100M) | -0.33 |
| annual return, net of 5 bps | 2.50% |
| daily turnover | 5.1% |
| cost-model cost a year | 4.33% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -2.02% / 5.63% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 17% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.69.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.00 | 1.17 |
| best-gross half-life | 10 | 10 |
| Sharpe, gross, unsmoothed | 0.13 | -0.43 |
| residual Sharpe after momentum and reversal | 1.01 | 1.19 |
| Sharpe, gross, returns clipped at ±30% | 0.99 | 1.16 |
| rank IC x 100 | -0.01 | -0.04 |
| IC t-stat | -0.07 | -0.13 |
| P&L t-stat, gross, unsmoothed | 0.14 | -0.49 |
| Sharpe, gross, best-net half-life | 1.00 | 1.17 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.76 | 1.01 |
| best-net half-life | 10 | 10 |
| style R² | 0.03 | 0.04 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 1.00 | **1.01** | 0.01 | -0.06 | 0.01 |
| unsmoothed (h0) | 0.13 | 0.14 | -0.01 | -0.03 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.09 | -0.06 | -0.13 | 0.03 | -0.05 | 0.05 | 0.00 | 0.05 | 0.01 | 0.05 | 0.04 | 0.03 | 0.05 | -0.01 | 0.03 | 0.87 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.55 | 0.13 | -1.34% | 1.61% | 12.8% |
| 2 | -0.67 | -0.27 | -1.76% | 0.98% | 7.8% |
| 5 | -0.10 | 0.18 | -0.31% | 0.79% | 6.3% |
| 10 | 0.76 | 1.00 | 2.50% | 0.64% | 5.1% |
| 20 | -0.10 | 0.11 | -0.33% | 0.52% | 4.1% |
| 40 | -0.81 | -0.61 | -3.36% | 0.59% | 4.7% |
| 60 | -0.77 | -0.58 | -2.42% | 0.36% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.01 | 0.12 | 0.22 | 0.04 | -0.33 | 0.12 | -0.03 | -0.29 | -0.29 | -0.07 | 0.08 | -0.08 | -0.06 | 0.00 | 0.23 | -0.06 | -0.08 | -0.04 | 0.02 | 0.17 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -0.01 | 1.27 | 1.00 | -0.01 | -0.79 | 1.27 | 1.00 |
| 2023 | -0.06 | 0.67 | 0.48 | 0.55 | -0.12 | 0.67 | 0.48 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 1.00

- Top 1% of name-days: 54% of the gross P&L (17% of the absolute contributions); top 10 names: 99%.
- Returns clipped at ±30%: gross Sharpe 0.99 (return a year 3.23% against 3.26%).
- Against the market: long side -2.02% a year (Sharpe -0.47), short side 5.63% (Sharpe 1.36; positive = its names lagged the market); long share -56%. Raw: long 5.98%, short -2.73%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 56% | 1.81% | 0.83 | 0.12 |
| mid | 43% | 1.39% | 0.56 | 0.11 |
| high | 2% | 0.05% | 0.02 | 0.21 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BR.Tw@2007-03-22 | BR | 1.870% | 57.5% | 106 |
| WING@2015-06-12 | WING | 1.346% | 41.3% | 32 |
| USPH@2004-01-02 | USPH | 0.760% | 23.3% | 70 |
| PINS@2019-04-18 | PINS | -0.750% | -23.0% | 32 |
| BANF@2004-01-05 | BANF | 0.690% | 21.2% | 145 |
| MXL@2010-03-24 | MXL | -0.652% | -20.0% | 84 |
| TXRH@2004-10-05 | TXRH | -0.535% | -16.4% | 22 |
| QTRX@2017-12-07 | QTRX | 0.469% | 14.4% | 31 |
| FAST@2004-01-02 | FAST | 0.415% | 12.8% | 70 |
| SNPS@2004-01-02 | SNPS | -0.405% | -12.4% | 152 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-01-20 | OCFC@2004-01-02 | OCFC | 0.16672 | 7.8% | 1.3072% | 20.2% |  |
| 2022-01-28 | FIC@2004-01-02 | FICO | 0.06261 | 16.6% | 1.0381% | 16.0% |  |
| 2022-07-19 | BR.Tw@2007-03-22 | BR | 0.25953 | 3.6% | 0.9300% | 14.4% |  |
| 2022-07-14 | RBA@2004-01-02 | RBA | -0.08081 | 10.7% | -0.8639% | -13.3% |  |
| 2022-04-20 | MTB@2004-01-02 | MTB | 0.09492 | 8.8% | 0.8376% | 12.9% |  |
| 2022-07-13 | RBA@2004-01-02 | RBA | -0.08057 | -9.0% | 0.7265% | 11.2% |  |
| 2023-07-07 | QTRX@2017-12-07 | QTRX | 0.05232 | 13.6% | 0.7100% | 11.0% |  |
| 2022-07-28 | RRR@2004-01-02 | CHE | -0.08704 | -7.9% | 0.6878% | 10.6% |  |
| 2023-01-18 | OCFC@2004-01-02 | OCFC | 0.16599 | -4.1% | -0.6746% | -10.4% |  |
| 2023-01-11 | CVLT@2006-09-22 | CVLT | -0.04341 | -14.3% | 0.6222% | 9.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.13

- Top 1% of name-days: -368% of the gross P&L (9% of the absolute contributions); top 10 names: -100%.
- Returns clipped at ±30%: gross Sharpe 0.13 (return a year 0.31% against 0.31%).
- Against the market: long side -2.32% a year (Sharpe -0.79), short side 2.98% (Sharpe 0.93; positive = its names lagged the market); long share -353%. Raw: long -0.05%, short 0.36%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -216% | -0.67% | -0.46 | 0.04 |
| mid | 56% | 0.17% | 0.10 | 0.04 |
| high | 260% | 0.80% | 0.44 | 0.07 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| OCFC@2004-01-02 | OCFC | -0.893% | -288.5% | 22 |
| WING@2015-06-12 | WING | 0.629% | 203.3% | 6 |
| SNPS@2004-01-02 | SNPS | 0.593% | 191.7% | 17 |
| NWBI@2009-12-18 | NWBI | -0.521% | -168.4% | 4 |
| FNC@2004-01-02 | SSB | -0.499% | -161.2% | 7 |
| IPG@2004-01-02 | IPG | -0.470% | -151.8% | 29 |
| IPAR@2004-01-02 | IPAR | 0.462% | 149.3% | 13 |
| MRNA@2018-12-07 | MRNA | -0.433% | -140.0% | 8 |
| PLNT@2015-08-06 | PLNT | 0.413% | 133.5% | 13 |
| FUL@2004-01-02 | FUL | 0.409% | 132.2% | 15 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-03-23 | MTB@2004-01-02 | MTB | 0.31714 | -3.0% | -0.9592% | -155.9% |  |
| 2023-06-06 | FNC@2004-01-02 | SSB | -0.19081 | 4.9% | -0.9395% | -152.7% |  |
| 2023-06-02 | NWBI@2009-12-18 | NWBI | -0.15602 | 5.5% | -0.8547% | -138.9% |  |
| 2022-06-21 | FAST@2004-01-02 | FAST | 0.30054 | 2.6% | 0.7811% | 127.0% |  |
| 2023-06-07 | CHCO@2004-01-02 | CHCO | -0.23329 | 3.2% | -0.7580% | -123.2% |  |
| 2022-03-22 | MTB@2004-01-02 | MTB | 0.30952 | 2.2% | 0.6702% | 108.9% |  |
| 2022-12-29 | MTD@2004-01-02 | MTD | -0.25712 | 2.6% | -0.6639% | -107.9% |  |
| 2022-12-13 | INDB@2004-01-02 | INDB | 0.13108 | -4.6% | -0.6008% | -97.7% |  |
| 2023-06-06 | BANF@2004-01-05 | BANF | 0.12751 | 4.6% | 0.5900% | 95.9% |  |
| 2023-06-02 | CHCO@2004-01-02 | CHCO | -0.09701 | 5.9% | -0.5694% | -92.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.28 | -0.19 | 0.26 |

## Trials

Trials in this window, every evaluation counted: **5,440**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
