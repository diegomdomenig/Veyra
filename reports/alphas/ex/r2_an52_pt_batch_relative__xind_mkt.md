# r2_an52_pt_batch_relative__xind_mkt

As xind, market + style neutralisation.

Family AN, catalogue idea AN52; neutralisation: market+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.79** |
| Sharpe, gross, unsmoothed | 0.67 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.67 / 0.59 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.81 / 0.67 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 7% / 25% / 31% |
| rank IC (1 session ahead), mean | 0.0037 |
| IC information ratio, annualised | 1.52 |
| IC t-stat (Newey-West, 10 lags) | 4.06 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0123 / 4.03 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.08 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.79 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.67 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.67 |
| Sharpe, net, traded one session later | 0.65 |
| Sharpe, net of the cost model ($100M) | 0.57 |
| annual return, net of 5 bps | 2.96% |
| daily turnover | 2.6% |
| cost-model cost a year | 0.76% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.78% / 0.70% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 64% |

## Two neutralisations

Headline: **market+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: market. Correlation of their daily gross P&L: 0.89.

| metric | **market+style** (headline) | market |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.79 | 0.53 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.67 | 0.41 |
| residual Sharpe after momentum and reversal | 0.67 | 0.58 |
| Sharpe, gross, returns clipped at ±30% | 0.81 | 0.55 |
| rank IC x 100 | 0.37 | 0.30 |
| IC t-stat | 4.06 | 2.34 |
| P&L t-stat, gross, unsmoothed | 2.08 | 1.29 |
| Sharpe, gross, best-net half-life | 0.79 | 0.53 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.67 | 0.45 |
| best-net half-life | 60 | 60 |
| style R² | 0.46 | 0.43 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (market+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.79 | **0.67** | 0.53 | -0.04 | 0.46 |
| unsmoothed (h0) | 0.67 | 0.59 | 0.41 | -0.10 | 0.30 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.13 | 0.12 | 0.02 | -0.06 | -0.04 | 0.61 | 0.01 | 0.22 | 0.21 | -0.31 | -0.25 | -0.20 | -0.15 | 0.24 | 0.46 | 0.74 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.39 | 0.67 | 1.69% | 1.06% | 8.4% |
| 2 | 0.43 | 0.65 | 1.84% | 0.80% | 6.3% |
| 5 | 0.51 | 0.69 | 2.28% | 0.64% | 5.1% |
| 10 | 0.50 | 0.65 | 2.21% | 0.51% | 4.1% |
| 20 | 0.46 | 0.59 | 2.00% | 0.42% | 3.3% |
| 40 | 0.56 | 0.68 | 2.51% | 0.36% | 2.9% |
| 60 | 0.67 | 0.79 | 2.96% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.37 | 0.37 | 0.33 | 0.32 | 0.29 | 0.28 | 0.27 | 0.26 | 0.22 | 0.23 | 0.24 | 0.22 | 0.22 | 0.22 | 0.25 | 0.21 | 0.22 | 0.22 | 0.26 | 0.26 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.30 | 0.54 | 0.36 | 0.57 | 0.09 | 0.54 | 0.36 |
| 2013 | 0.41 | 1.26 | 1.05 | 1.33 | 0.78 | 1.26 | 1.05 |
| 2014 | 0.31 | 2.13 | 1.92 | 2.17 | 1.98 | 2.13 | 1.92 |
| 2015 | 0.54 | 1.68 | 1.54 | -0.16 | -0.23 | 1.68 | 1.54 |
| 2016 | 0.35 | 1.02 | 0.93 | 0.13 | 0.02 | 1.02 | 0.93 |
| 2017 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2018 | 0.13 | 1.02 | 0.88 | 0.41 | 0.10 | 1.02 | 0.88 |
| 2019 | -0.03 | -0.32 | -0.47 | 0.20 | -0.22 | -0.32 | -0.47 |
| 2020 | 0.81 | 0.54 | 0.45 | 0.86 | 0.62 | 0.54 | 0.45 |
| 2021 | 0.53 | 1.37 | 1.24 | 0.19 | -0.27 | 1.37 | 1.24 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.79

- Top 1% of name-days: 7% of the gross P&L (25% of the absolute contributions); top 10 names: 31%.
- Returns clipped at ±30%: gross Sharpe 0.81 (return a year 3.57% against 3.48%).
- Against the market: long side 2.78% a year (Sharpe 0.88), short side 0.70% (Sharpe 0.25; positive = its names lagged the market); long share 80%. Raw: long 9.67%, short -6.19%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 10% | 0.34% | 0.35 | 0.08 |
| mid | 29% | 1.02% | 0.62 | 0.19 |
| high | 61% | 2.13% | 0.57 | 0.52 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NOW@2012-06-29 | NOW | 0.325% | 9.3% | 1080 |
| CD@2004-01-02 | CAR | 0.237% | 6.8% | 1368 |
| TSO@2004-01-02 |  | 0.184% | 5.3% | 968 |
| SAVE@2011-05-26 | SAVE | -0.131% | -3.8% | 1684 |
| UAUA@2006-02-02 | UAL | 0.122% | 3.5% | 1934 |
| TSLA@2010-06-29 | TSLA | 0.117% | 3.3% | 1576 |
| WLT@2004-01-02 | WLT | 0.108% | 3.1% | 616 |
| CDIS@2004-01-02 | HLX | 0.107% | 3.1% | 148 |
| EBAY@2004-01-02 | EBAY | -0.103% | -3.0% | 1920 |
| DXCM@2005-04-14 | DXCM | 0.102% | 2.9% | 1558 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-06-27 | NOW@2012-06-29 | NOW | 0.16141 | -9.5% | -1.5285% | -4.4% |  |
| 2016-10-27 | NOW@2012-06-29 | NOW | 0.17990 | 7.7% | 1.3818% | 4.0% |  |
| 2016-10-11 | ILMN@2004-01-02 | ILMN | -0.05270 | -24.8% | 1.3075% | 3.8% |  |
| 2016-09-15 | NOW@2012-06-29 | NOW | 0.15604 | 7.1% | 1.1075% | 3.2% |  |
| 2016-06-24 | NOW@2012-06-29 | NOW | 0.16194 | -6.5% | -1.0447% | -3.0% |  |
| 2016-07-08 | NOW@2012-06-29 | NOW | 0.15301 | 6.3% | 0.9674% | 2.8% |  |
| 2018-04-13 | ALGT@2006-12-08 | ALGT | -0.10432 | -8.6% | 0.8964% | 2.6% |  |
| 2016-10-20 | EBAY@2004-01-02 | EBAY | -0.08280 | -10.8% | 0.8912% | 2.6% |  |
| 2016-07-21 | EBAY@2004-01-02 | EBAY | -0.07632 | 10.9% | -0.8314% | -2.4% |  |
| 2016-10-26 | LUV@2004-01-02 | LUV | 0.09793 | -8.5% | -0.8288% | -2.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.67

- Top 1% of name-days: 28% of the gross P&L (23% of the absolute contributions); top 10 names: 16%.
- Returns clipped at ±30%: gross Sharpe 0.67 (return a year 2.89% against 2.90%).
- Against the market: long side 2.35% a year (Sharpe 0.66), short side 0.55% (Sharpe 0.15; positive = its names lagged the market); long share 81%. Raw: long 8.72%, short -5.82%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 8% | 0.22% | 0.15 | 0.05 |
| mid | 45% | 1.30% | 0.62 | 0.15 |
| high | 48% | 1.39% | 0.40 | 0.44 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| WLT@2004-01-02 | WLT | 0.457% | 15.7% | 280 |
| SYRG@2011-07-27 | SYRG | 0.362% | 12.5% | 72 |
| NOI@2004-01-02 | NOV | -0.229% | -7.9% | 620 |
| RNG@2013-09-27 | RNG | 0.184% | 6.3% | 502 |
| LULU@2007-07-30 | LULU | 0.183% | 6.3% | 811 |
| DLLR@2005-01-28 | DLLR | -0.172% | -5.9% | 126 |
| NOG@2008-03-26 | NOG | -0.159% | -5.5% | 211 |
| REXX@2007-07-25 | REXX | -0.155% | -5.3% | 39 |
| SPLK@2012-04-19 | SPLK | -0.153% | -5.3% | 599 |
| ZS@2018-03-16 | ZS | 0.153% | 5.3% | 335 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-10-28 | SYRG@2011-07-27 | SYRG | 0.14787 | 14.8% | 2.1828% | 7.5% |  |
| 2014-10-27 | SYRG@2011-07-27 | SYRG | 0.14969 | -11.6% | -1.7335% | -6.0% |  |
| 2014-05-28 | SYNA@2004-01-02 | SYNA | 0.10718 | 12.1% | 1.2957% | 4.5% |  |
| 2014-12-19 | PVA@2004-01-02 | PVA | -0.05679 | 19.2% | -1.0876% | -3.8% |  |
| 2015-02-03 | RRC@2004-01-02 | RRC | 0.13897 | 7.5% | 1.0406% | 3.6% |  |
| 2014-12-09 | SYRG@2011-07-27 | SYRG | 0.07028 | 14.7% | 1.0334% | 3.6% |  |
| 2014-04-25 | LULU@2007-07-30 | LULU | -0.28039 | -3.4% | 0.9525% | 3.3% |  |
| 2015-01-28 | RSPP@2014-01-17 | RSPP | 0.12099 | -7.9% | -0.9504% | -3.3% |  |
| 2014-11-28 | SYRG@2011-07-27 | SYRG | 0.05075 | -18.5% | -0.9401% | -3.2% |  |
| 2019-04-12 | APC@2004-01-02 | APC | -0.02890 | 32.0% | -0.9251% | -3.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.32 | 0.54 | 0.43 |

## Trials

Trials in this window, every evaluation counted: **92,955**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
