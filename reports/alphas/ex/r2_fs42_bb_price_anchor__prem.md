# r2_fs42_bb_price_anchor__prem

Diagnostic: ln(anchor) - mean log close of the same quarters (the firm bought above its quarter's average price), among anchor names.

Family FU-S, catalogue idea FS42; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.02** |
| Sharpe, gross, unsmoothed | -0.28 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.06 / -0.37 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.10 / -0.24 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -391% / 18% / 427% |
| rank IC (1 session ahead), mean | 0.0000 |
| IC information ratio, annualised | 0.02 |
| IC t-stat (Newey-West, 10 lags) | 0.07 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0002 / -0.16 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.91 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.02 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.28 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.28 |
| Sharpe, net, traded one session later | -0.25 |
| Sharpe, net of the cost model ($100M) | -0.48 |
| annual return, net of 5 bps | -0.52% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.70% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.14% / -1.11% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.02 | -0.06 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.28 | -0.27 |
| residual Sharpe after momentum and reversal | 0.06 | -0.01 |
| Sharpe, gross, returns clipped at ±30% | 0.10 | 0.03 |
| rank IC x 100 | 0.00 | 0.02 |
| IC t-stat | 0.07 | 0.55 |
| P&L t-stat, gross, unsmoothed | -0.91 | -0.92 |
| Sharpe, gross, best-net half-life | 0.02 | -0.06 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.28 | -0.31 |
| best-net half-life | 60 | 60 |
| style R² | 0.03 | 0.12 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.02 | **0.06** | -0.02 | -0.01 | 0.00 |
| unsmoothed (h0) | -0.28 | -0.37 | -0.00 | 0.06 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | 0.05 | -0.02 | 0.05 | -0.06 | 0.07 | -0.04 | 0.04 | -0.06 | 0.02 | 0.03 | 0.07 | -0.02 | 0.12 | -0.03 | 0.03 | -0.28 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.80 | -0.28 | -1.79% | 0.90% | 7.2% |
| 2 | -0.69 | -0.29 | -1.53% | 0.64% | 5.0% |
| 5 | -0.60 | -0.24 | -1.30% | 0.53% | 4.2% |
| 10 | -0.53 | -0.19 | -1.12% | 0.47% | 3.7% |
| 20 | -0.44 | -0.12 | -0.90% | 0.40% | 3.2% |
| 40 | -0.33 | -0.02 | -0.64% | 0.35% | 2.8% |
| 60 | -0.28 | 0.02 | -0.52% | 0.32% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.00 | -0.00 | -0.00 | 0.01 | 0.02 | -0.00 | 0.00 | 0.01 | 0.01 | 0.02 | 0.01 | 0.02 | 0.02 | 0.03 | 0.05 | 0.07 | 0.08 | 0.07 | 0.06 | 0.07 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.01 | -0.01 | -0.29 | 0.99 | 0.50 | -0.01 | -0.29 |
| 2013 | -0.01 | 0.04 | -0.29 | -0.01 | -0.62 | 0.04 | -0.29 |
| 2014 | 0.34 | -0.73 | -1.08 | -0.58 | -1.20 | -0.73 | -1.08 |
| 2015 | -0.02 | -0.00 | -0.32 | -1.26 | -1.85 | -0.00 | -0.32 |
| 2016 | -0.02 | 0.38 | 0.05 | -0.95 | -1.51 | 0.38 | 0.05 |
| 2017 | 0.01 | -0.30 | -0.65 | -1.18 | -1.72 | -0.30 | -0.65 |
| 2018 | 0.06 | 1.47 | 1.18 | 0.99 | 0.46 | 1.47 | 1.18 |
| 2019 | -0.22 | -1.10 | -1.41 | -1.11 | -1.65 | -1.10 | -1.41 |
| 2020 | 0.03 | 0.07 | -0.19 | 0.14 | -0.27 | 0.07 | -0.19 |
| 2021 | -0.14 | 0.11 | -0.23 | -0.49 | -0.94 | 0.11 | -0.23 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.02

- Top 1% of name-days: -391% of the gross P&L (18% of the absolute contributions); top 10 names: 427%.
- Returns clipped at ±30%: gross Sharpe 0.10 (return a year 0.19% against 0.04%).
- Against the market: long side 1.14% a year (Sharpe 0.55), short side -1.11% (Sharpe -0.55; positive = its names lagged the market); long share 3142%. Raw: long 9.02%, short -8.98%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -1355% | -0.60% | -0.52 | 0.23 |
| mid | -851% | -0.37% | -0.29 | 0.33 |
| high | 2307% | 1.02% | 0.87 | 0.44 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ETSY@2015-04-16 | ETSY | 0.121% | 274.6% | 918 |
| PRI@2010-04-01 | PRI | -0.115% | -260.3% | 2301 |
| VRTS@2009-01-02 | VRTS | 0.102% | 232.5% | 2179 |
| ADS@2004-01-02 | ADS | -0.101% | -229.2% | 2517 |
| LSI@2004-01-02 |  | 0.098% | 222.2% | 606 |
| AAMC@2013-09-12 | AAMC | -0.093% | -212.3% | 231 |
| AAPL@2004-01-02 | AAPL | 0.092% | 208.3% | 2250 |
| JCOM@2004-01-02 | ZD | 0.084% | 190.2% | 2429 |
| DATA@2013-05-17 |  | 0.082% | 185.7% | 583 |
| ITG@2004-01-02 |  | -0.081% | -184.6% | 1822 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-09 | CLR@2007-05-15 | CLR | -0.01003 | -52.5% | 0.5269% | 119.9% |  |
| 2020-03-19 | PLAY@2014-10-10 | PLAY | -0.00670 | 76.6% | -0.5130% | -116.7% |  |
| 2018-12-10 | TSRA@2004-01-02 | XPER | 0.01057 | 43.7% | 0.4622% | 105.1% |  |
| 2020-03-09 | MRC@2012-04-12 | MRC | 0.00879 | -51.4% | -0.4516% | -102.7% |  |
| 2020-03-09 | CLB@2004-01-02 | CLB | 0.00935 | -43.3% | -0.4049% | -92.1% |  |
| 2020-03-24 | PLAY@2014-10-10 | PLAY | -0.00651 | 57.1% | -0.3720% | -84.6% |  |
| 2021-06-18 | CAP@2007-05-16 | CAI | -0.00782 | 46.9% | -0.3666% | -83.4% |  |
| 2012-04-30 | BKS@2004-01-02 | BKS | -0.00695 | 51.7% | -0.3591% | -81.7% |  |
| 2020-03-10 | CLR@2007-05-15 | CLR | -0.01005 | 33.2% | -0.3337% | -75.9% |  |
| 2016-02-12 | COUP@2014-03-07 | QUOT | -0.00939 | 35.4% | -0.3324% | -75.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.28

- Top 1% of name-days: 28% of the gross P&L (13% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe -0.24 (return a year -0.53% against -0.64%).
- Against the market: long side 0.33% a year (Sharpe 0.13), short side -0.95% (Sharpe -0.40; positive = its names lagged the market); long share -52%. Raw: long 8.20%, short -8.84%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 94% | -0.60% | -0.44 | 0.22 |
| mid | 57% | -0.36% | -0.24 | 0.32 |
| high | -50% | 0.32% | 0.21 | 0.46 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MRC@2012-04-12 | MRC | -0.156% | 24.5% | 408 |
| LUK@2004-01-02 | JEF | 0.148% | -23.2% | 652 |
| ETSY@2015-04-16 | ETSY | 0.148% | -23.2% | 440 |
| AMAT@2004-01-02 | AMAT | -0.140% | 21.9% | 1863 |
| PRFT@2004-01-02 | PRFT | 0.127% | -19.9% | 174 |
| ADS@2004-01-02 | ADS | -0.127% | 19.9% | 1585 |
| QRVO@2015-01-02 | QRVO | 0.126% | -19.7% | 1010 |
| AAWW@2006-05-31 | AAWW | -0.125% | 19.6% | 1666 |
| QCOM@2004-01-02 | QCOM | 0.117% | -18.4% | 1493 |
| HTI@2004-11-01 | HALO | -0.112% | 17.5% | 401 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-09 | MRC@2012-04-12 | MRC | 0.01627 | -51.4% | -0.8363% | 13.1% |  |
| 2020-10-12 | DDS@2004-01-02 | DDS | 0.02596 | 27.0% | 0.7014% | -11.0% |  |
| 2021-06-18 | CAP@2007-05-16 | CAI | -0.01483 | 46.9% | -0.6951% | 10.9% |  |
| 2020-03-24 | DXC@2017-04-03 | DXC | -0.01306 | 40.2% | -0.5254% | 8.2% |  |
| 2020-03-09 | CLR@2007-05-15 | CLR | -0.00908 | -52.5% | 0.4767% | -7.5% |  |
| 2020-03-13 | EXTN@2015-11-04 | EXTN | -0.00843 | 55.7% | -0.4692% | 7.4% |  |
| 2020-08-21 | CTR@2004-01-02 | CATO | 0.02158 | -21.5% | -0.4646% | 7.3% |  |
| 2020-03-18 | DLPH@2011-11-17 | APTV | -0.01471 | -30.6% | 0.4496% | -7.0% |  |
| 2020-03-19 | DXC@2017-04-03 | DXC | -0.01268 | 33.9% | -0.4303% | 6.7% |  |
| 2020-11-09 | WAL@2005-06-30 | WAL | -0.01755 | 23.6% | -0.4148% | 6.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.06 | 0.07 | -0.05 |

## Trials

Trials in this window, every evaluation counted: **20,932**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
