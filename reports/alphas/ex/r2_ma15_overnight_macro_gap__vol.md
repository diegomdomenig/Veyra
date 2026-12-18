# r2_ma15_overnight_macro_gap__vol

Overnight macro gap: the move a stock's within-industry joint exposures to market-purged DUR, CRD, OIL, GLD and USD imply from today's overnight ETF moves, the part not in its own open: VOL (VXX's overnight return) added to the joint exposures and the sum.

Family MA, catalogue idea MA15; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.06** |
| Sharpe, gross, unsmoothed | -0.10 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.13 / -0.10 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.09 / -0.11 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -107% / 13% / -17% |
| rank IC (1 session ahead), mean | -0.0006 |
| IC information ratio, annualised | -0.18 |
| IC t-stat (Newey-West, 10 lags) | -0.61 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0006 / -0.61 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.35 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.06 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.96 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.96 |
| Sharpe, net, traded one session later | -0.97 |
| Sharpe, net of the cost model ($100M) | -2.30 |
| annual return, net of 5 bps | -1.92% |
| daily turnover | 14.1% |
| cost-model cost a year | 4.48% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.59% / -0.49% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 84% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.78.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.06 | -0.06 |
| best-gross half-life | 60 | 0 |
| Sharpe, gross, unsmoothed | -0.10 | -0.06 |
| residual Sharpe after momentum and reversal | -0.13 | -0.05 |
| Sharpe, gross, returns clipped at ±30% | 0.09 | -0.07 |
| rank IC x 100 | -0.06 | -0.07 |
| IC t-stat | -0.61 | -0.49 |
| P&L t-stat, gross, unsmoothed | -0.35 | -0.19 |
| Sharpe, gross, best-net half-life | 0.06 | -0.12 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.96 | -0.79 |
| best-net half-life | 60 | 60 |
| style R² | 0.32 | 0.42 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.06 | **-0.13** | 0.21 | -0.00 | 0.23 |
| unsmoothed (h0) | -0.10 | -0.10 | 0.01 | -0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.14 | -0.23 | 0.10 | -0.01 | 0.07 | -0.01 | 0.41 | -0.01 | 0.33 | -0.01 | -0.27 | -0.34 | -0.25 | -0.26 | 0.29 | 0.32 | -1.23 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -7.96 | -0.10 | -16.30% | 15.85% | 125.8% |
| 2 | -5.46 | -0.31 | -10.92% | 10.06% | 79.8% |
| 5 | -3.70 | -0.23 | -7.42% | 6.71% | 53.3% |
| 10 | -2.65 | -0.14 | -5.26% | 4.73% | 37.5% |
| 20 | -1.92 | -0.12 | -3.76% | 3.27% | 26.0% |
| 40 | -1.30 | -0.04 | -2.55% | 2.22% | 17.6% |
| 60 | -0.96 | 0.06 | -1.92% | 1.78% | 14.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.06 | -0.05 | 0.03 | -0.01 | -0.02 | -0.02 | 0.19 | 0.01 | 0.08 | -0.02 | -0.03 | -0.05 | 0.02 | -0.07 | 0.09 | 0.13 | -0.10 | 0.01 | -0.14 | -0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.32 | 0.32 | -1.60 | 1.90 | -13.23 | 0.32 | -1.60 |
| 2013 | -0.03 | 0.93 | -0.72 | 0.29 | -16.89 | 0.93 | -0.72 |
| 2014 | -0.09 | 0.96 | -0.88 | -0.52 | -17.09 | 0.96 | -0.88 |
| 2015 | -0.30 | 1.64 | 0.99 | -0.44 | -6.60 | 1.64 | 0.99 |
| 2016 | -0.14 | -1.01 | -1.70 | -0.03 | -5.85 | -1.01 | -1.70 |
| 2017 | -0.45 | -2.77 | -4.82 | -0.95 | -12.15 | -2.77 | -4.82 |
| 2018 | -0.27 | -0.22 | -1.78 | -1.95 | -12.98 | -0.22 | -1.78 |
| 2019 | 0.04 | -0.18 | -1.22 | -0.51 | -8.77 | -0.18 | -1.22 |
| 2020 | 0.41 | 1.09 | 0.67 | 0.58 | -4.28 | 1.09 | 0.67 |
| 2021 | -0.12 | -0.76 | -2.03 | 0.18 | -6.15 | -0.76 | -2.03 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.06

- Top 1% of name-days: -107% of the gross P&L (13% of the absolute contributions); top 10 names: -17%.
- Returns clipped at ±30%: gross Sharpe 0.09 (return a year 0.18% against 0.12%).
- Against the market: long side 0.59% a year (Sharpe 0.52), short side -0.49% (Sharpe -0.35; positive = its names lagged the market); long share 590%. Raw: long 8.47%, short -8.35%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -282% | -0.33% | -0.37 | 0.31 |
| mid | 207% | 0.24% | 0.27 | 0.33 |
| high | 176% | 0.21% | 0.18 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| REGI@2012-01-19 | REGI | -0.046% | -39.1% | 1782 |
| ZAGG@2009-11-10 | ZAGG | -0.043% | -37.1% | 1003 |
| TLRY@2018-07-19 | TLRY | 0.043% | 36.8% | 291 |
| SM@2004-01-02 | SM | -0.042% | -35.5% | 2307 |
| MCFT@2015-07-17 | MCFT | 0.038% | 32.5% | 438 |
| GME@2004-01-02 | GME | -0.034% | -28.8% | 2285 |
| TROX@2012-06-18 | TROX | 0.031% | 26.5% | 1340 |
| FOE@2004-01-02 | FOE | 0.031% | 26.3% | 2311 |
| TSRO@2012-06-28 |  | 0.030% | 25.7% | 1089 |
| PCR@2004-01-02 | TPC | -0.029% | -24.4% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-11-02 | ZAGG@2009-11-10 | ZAGG | -0.02301 | 20.1% | -0.4616% | -39.5% |  |
| 2013-03-04 | FOE@2004-01-02 | FOE | 0.01020 | 30.8% | 0.3137% | 26.9% |  |
| 2020-11-05 | TLRY@2018-07-19 | TLRY | 0.00682 | 30.3% | 0.2067% | 17.7% |  |
| 2018-02-06 | LTRPA@2014-08-28 | LTRPA | -0.00993 | 20.0% | -0.1986% | -17.0% |  |
| 2020-06-08 | RRC@2004-01-02 | RRC | 0.00898 | 21.9% | 0.1963% | 16.8% |  |
| 2021-02-02 | AMC@2013-12-18 | AMC | -0.00466 | -41.2% | 0.1922% | 16.4% |  |
| 2018-09-27 | GERN@2004-01-02 | GERN | 0.00296 | -62.9% | -0.1861% | -15.9% |  |
| 2021-07-20 | ARDX@2014-06-19 | ARDX | 0.00238 | -73.9% | -0.1761% | -15.1% |  |
| 2017-05-04 | OSUR@2004-01-02 | OSUR | -0.00799 | 18.4% | -0.1469% | -12.6% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | 0.00164 | -84.5% | -0.1382% | -11.8% | yes |

### Book at the unsmoothed (h=0), gross Sharpe -0.10

- Top 1% of name-days: -77% of the gross P&L (11% of the absolute contributions); top 10 names: -91%.
- Returns clipped at ±30%: gross Sharpe -0.11 (return a year -0.21% against -0.20%).
- Against the market: long side 0.55% a year (Sharpe 0.42), short side -0.75% (Sharpe -0.58; positive = its names lagged the market); long share -280%. Raw: long 8.43%, short -8.64%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 283% | -0.58% | -0.67 | 0.30 |
| mid | -38% | 0.08% | 0.08 | 0.33 |
| high | -145% | 0.30% | 0.29 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SM@2004-01-02 | SM | -0.036% | 17.7% | 2307 |
| CAKE@2004-01-02 | CAKE | 0.035% | -17.4% | 2517 |
| LCC@2005-09-27 | AAL | 0.035% | -17.2% | 2516 |
| ROG@2004-01-02 | ROG | 0.033% | -16.0% | 2517 |
| CCw@2015-06-19 | CC | 0.032% | -15.9% | 1068 |
| NVAX@2004-01-02 | NVAX | 0.032% | -15.9% | 985 |
| BBBY@2004-01-02 | BBBY | 0.030% | -14.8% | 2496 |
| CRS@2004-01-02 | CRS | -0.029% | 14.5% | 2517 |
| STT@2004-01-02 | STT | 0.028% | -13.5% | 2517 |
| FD@2004-01-02 | M | 0.026% | -12.6% | 2496 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00187 | -84.5% | 0.1583% | -7.8% | yes |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00058 | 230.9% | -0.1346% | 6.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00071 | 171.6% | 0.1224% | -6.0% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00126 | 95.2% | 0.1203% | -5.9% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00116 | 99.8% | 0.1155% | -5.7% |  |
| 2020-03-09 | SM@2004-01-02 | SM | 0.00175 | -61.3% | -0.1069% | 5.3% |  |
| 2016-12-12 | OPHT@2013-09-25 | OPHT | -0.00122 | -86.4% | 0.1055% | -5.2% | yes |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00081 | 130.0% | 0.1048% | -5.1% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00076 | 134.8% | -0.1018% | 5.0% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00093 | 108.0% | -0.1003% | 4.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.13 | 0.02 | -0.09 |

## Trials

Trials in this window, every evaluation counted: **23,984**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
