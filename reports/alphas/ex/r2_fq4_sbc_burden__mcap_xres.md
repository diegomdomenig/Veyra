# r2_fq4_sbc_burden__mcap_xres

Dilution yield (__mcap) without pre-revenue research firms.

Family FU-Q, catalogue idea FQ4; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **-0.75** |
| Sharpe, gross, unsmoothed | -0.88 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | -0.83 / -0.86 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | -0.72 / -0.87 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 42% / 13% / -12% |
| rank IC (1 session ahead), mean | 0.0011 |
| IC information ratio, annualised | 0.33 |
| IC t-stat (Newey-West, 10 lags) | 0.95 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 9% |
| event IC (scored names only), mean / t-stat | 0.0028 / 2.21 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -2.67 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | -0.75 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.03 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.03 |
| Sharpe, net, traded one session later | -1.03 |
| Sharpe, net of the cost model ($100M) | -1.30 |
| annual return, net of 5 bps | -1.88% |
| daily turnover | 2.1% |
| cost-model cost a year | 0.76% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.72% / -0.65% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 74% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.54.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.75 | -0.41 |
| best-gross half-life | 40 | 40 |
| Sharpe, gross, unsmoothed | -0.88 | -0.49 |
| residual Sharpe after momentum and reversal | -0.83 | -0.35 |
| Sharpe, gross, returns clipped at ±30% | -0.72 | -0.35 |
| rank IC x 100 | 0.11 | 0.41 |
| IC t-stat | 0.95 | 2.06 |
| P&L t-stat, gross, unsmoothed | -2.67 | -1.44 |
| Sharpe, gross, best-net half-life | -0.75 | -0.41 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.03 | -0.55 |
| best-net half-life | 40 | 40 |
| style R² | 0.24 | 0.78 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | -0.75 | **-0.83** | 0.09 | -0.01 | 0.05 |
| unsmoothed (h0) | -0.88 | -0.86 | 0.10 | -0.10 | 0.09 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.05 | -0.03 | -0.07 | 0.02 | -0.08 | -0.21 | 0.28 | 0.03 | 0.12 | 0.11 | 0.16 | -0.00 | 0.13 | 0.04 | -0.10 | 0.24 | -1.31 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.24 | -0.88 | -2.44% | 0.45% | 3.6% |
| 2 | -1.13 | -0.83 | -2.19% | 0.33% | 2.6% |
| 5 | -1.09 | -0.80 | -2.09% | 0.30% | 2.4% |
| 10 | -1.05 | -0.77 | -1.99% | 0.28% | 2.2% |
| 20 | -1.05 | -0.76 | -1.95% | 0.27% | 2.2% |
| 40 | -1.03 | -0.75 | -1.88% | 0.27% | 2.1% |
| 60 | -1.04 | -0.75 | -1.88% | 0.27% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.11 | 0.11 | 0.11 | 0.13 | 0.13 | 0.13 | 0.14 | 0.14 | 0.14 | 0.14 | 0.14 | 0.15 | 0.15 | 0.16 | 0.17 | 0.17 | 0.18 | 0.18 | 0.19 | 0.19 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.43 | 0.57 | 0.25 | 0.41 | 0.01 | 0.57 | 0.25 |
| 2013 | -0.11 | -1.43 | -1.80 | -1.38 | -1.86 | -1.43 | -1.80 |
| 2014 | -0.36 | -3.23 | -3.60 | -3.19 | -3.68 | -3.23 | -3.60 |
| 2015 | 0.28 | -0.74 | -1.09 | -0.75 | -1.19 | -0.74 | -1.09 |
| 2016 | 0.12 | 0.12 | -0.17 | 0.10 | -0.26 | 0.12 | -0.17 |
| 2017 | 0.04 | -1.01 | -1.32 | -1.00 | -1.41 | -1.01 | -1.32 |
| 2018 | -0.03 | -0.87 | -1.21 | -1.12 | -1.55 | -0.87 | -1.21 |
| 2019 | 0.49 | 0.18 | -0.10 | 0.12 | -0.26 | 0.18 | -0.10 |
| 2020 | -0.22 | -1.33 | -1.55 | -1.88 | -2.13 | -1.33 | -1.55 |
| 2021 | 0.45 | -0.54 | -0.77 | -0.65 | -0.95 | -0.54 | -0.77 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe -0.75

- Top 1% of name-days: 42% of the gross P&L (13% of the absolute contributions); top 10 names: -12%.
- Returns clipped at ±30%: gross Sharpe -0.72 (return a year -1.29% against -1.36%).
- Against the market: long side -0.72% a year (Sharpe -0.53), short side -0.65% (Sharpe -0.48; positive = its names lagged the market); long share 53%. Raw: long 7.15%, short -8.51%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 12% | -0.17% | -0.17 | 0.33 |
| mid | 33% | -0.45% | -0.47 | 0.33 |
| high | 55% | -0.74% | -0.78 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| UBNT@2011-10-14 | UI | 0.086% | -6.3% | 2307 |
| ADPT@2014-06-25 | ADPT | -0.079% | 5.8% | 442 |
| BLNK@2018-02-14 | BLNK | 0.072% | -5.3% | 336 |
| MELI@2007-08-10 | MELI | 0.070% | -5.2% | 2517 |
| DDS@2004-01-02 | DDS | 0.066% | -4.9% | 2517 |
| CWEI@2004-01-02 |  | 0.065% | -4.7% | 1296 |
| WLT@2004-01-02 | WLT | -0.060% | 4.4% | 670 |
| BE@2018-07-25 | BE | 0.055% | -4.1% | 547 |
| BBG@2004-12-10 | HPR | -0.054% | 4.0% | 1364 |
| LNG@2004-01-02 | LNG | -0.054% | 4.0% | 2460 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00242 | 145.0% | 0.3509% | -2.6% |  |
| 2017-03-02 | ADPT@2014-06-25 | ADPT | 0.00333 | -57.4% | -0.1911% | 1.4% |  |
| 2019-11-07 | PRTY@2015-04-16 | PRTY | 0.00280 | -67.2% | -0.1881% | 1.4% |  |
| 2016-11-02 | ADPT@2014-06-25 | ADPT | 0.00276 | -68.0% | -0.1877% | 1.4% |  |
| 2020-11-23 | BLNK@2018-02-14 | BLNK | 0.00341 | 48.3% | 0.1646% | -1.2% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00141 | 112.4% | 0.1581% | -1.2% |  |
| 2017-08-10 | BW@2015-07-01 | BW | 0.00216 | -72.3% | -0.1562% | 1.1% |  |
| 2021-08-09 | LCA@2019-06-06 | GNOG | 0.00301 | 50.8% | 0.1526% | -1.1% |  |
| 2019-11-01 | CRC@2014-12-01 | CRC | 0.00303 | 50.1% | 0.1517% | -1.1% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | 0.00217 | 68.6% | 0.1488% | -1.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.88

- Top 1% of name-days: 48% of the gross P&L (13% of the absolute contributions); top 10 names: -8%.
- Returns clipped at ±30%: gross Sharpe -0.87 (return a year -1.69% against -1.74%).
- Against the market: long side -0.82% a year (Sharpe -0.59), short side -0.93% (Sharpe -0.66; positive = its names lagged the market); long share 47%. Raw: long 7.07%, short -8.81%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 11% | -0.19% | -0.18 | 0.33 |
| mid | 37% | -0.65% | -0.65 | 0.33 |
| high | 52% | -0.90% | -0.89 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| UBNT@2011-10-14 | UI | 0.081% | -4.7% | 2307 |
| ADPT@2014-06-25 | ADPT | -0.080% | 4.6% | 442 |
| MELI@2007-08-10 | MELI | 0.068% | -3.9% | 2517 |
| DDS@2004-01-02 | DDS | 0.062% | -3.6% | 2517 |
| WLT@2004-01-02 | WLT | -0.061% | 3.5% | 670 |
| GME@2004-01-02 | GME | 0.061% | -3.5% | 2262 |
| BLNK@2018-02-14 | BLNK | 0.060% | -3.5% | 333 |
| CWEI@2004-01-02 |  | 0.060% | -3.4% | 1293 |
| LNG@2004-01-02 | LNG | -0.056% | 3.2% | 2460 |
| BBG@2004-12-10 | HPR | -0.055% | 3.2% | 1364 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00194 | 145.0% | 0.2817% | -1.6% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00187 | 134.8% | 0.2527% | -1.5% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00188 | 112.4% | 0.2111% | -1.2% |  |
| 2017-03-02 | ADPT@2014-06-25 | ADPT | 0.00343 | -57.4% | -0.1970% | 1.1% |  |
| 2016-11-02 | ADPT@2014-06-25 | ADPT | 0.00281 | -68.0% | -0.1911% | 1.1% |  |
| 2019-11-07 | PRTY@2015-04-16 | PRTY | 0.00272 | -67.2% | -0.1825% | 1.1% |  |
| 2019-11-01 | CRC@2014-12-01 | CRC | 0.00349 | 50.1% | 0.1747% | -1.0% |  |
| 2021-01-26 | GME@2004-01-02 | GME | 0.00183 | 92.7% | 0.1695% | -1.0% |  |
| 2016-08-10 | DXPE@2004-01-02 | DXPE | 0.00271 | 58.3% | 0.1577% | -0.9% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | 0.00217 | 68.6% | 0.1492% | -0.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.09 | 0.33 | -0.08 |

## Trials

Trials in this window, every evaluation counted: **55,666**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
