# r2_fq90_profit_threshold_cross__fcf_mkt

Free-cash-flow crossing, neutralised to market and styles.

Family FU-Q, catalogue idea FQ90; neutralisation: market+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.44** |
| Sharpe, gross, unsmoothed | 0.44 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.24 / 0.24 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.41 / 0.41 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -115% / 51% / -0% |
| rank IC (1 session ahead), mean | 0.0070 |
| IC information ratio, annualised | 0.73 |
| IC t-stat (Newey-West, 10 lags) | 2.37 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 97% |
| event IC (scored names only), mean / t-stat | 0.0054 / 1.82 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.44 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.44 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.25 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.25 |
| Sharpe, net, traded one session later | 0.15 |
| Sharpe, net of the cost model ($100M) | -0.28 |
| annual return, net of 5 bps | 1.07% |
| daily turnover | 4.6% |
| cost-model cost a year | 2.88% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.66% / 1.26% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 98% |

## Two neutralisations

Headline: **market+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: market. Correlation of their daily gross P&L: 0.95.

| metric | **market+style** (headline) | market |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.44 | 0.11 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.44 | 0.11 |
| residual Sharpe after momentum and reversal | 0.24 | -0.02 |
| Sharpe, gross, returns clipped at ±30% | 0.41 | 0.08 |
| rank IC x 100 | 0.70 | 0.09 |
| IC t-stat | 2.37 | 1.37 |
| P&L t-stat, gross, unsmoothed | 1.44 | 0.35 |
| Sharpe, gross, best-net half-life | 0.44 | 0.11 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.25 | -0.03 |
| best-net half-life | 0 | 0 |
| style R² | 0.24 | 0.30 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (market+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.44 | **0.24** | 0.31 | 0.04 | 0.16 |
| unsmoothed (h0) | 0.44 | 0.24 | 0.31 | 0.04 | 0.16 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.10 | -0.12 | 0.20 | -0.02 | -0.04 | 0.09 | 0.37 | -0.05 | 0.10 | 0.04 | -0.20 | -0.20 | -0.12 | -0.21 | 0.31 | 0.24 | 0.26 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.25 | 0.44 | 1.07% | 0.58% | 4.6% |
| 2 | 0.15 | 0.31 | 0.64% | 0.47% | 3.7% |
| 5 | 0.07 | 0.23 | 0.30% | 0.43% | 3.4% |
| 10 | -0.02 | 0.13 | -0.09% | 0.40% | 3.2% |
| 20 | -0.13 | 0.03 | -0.51% | 0.37% | 2.9% |
| 40 | -0.18 | -0.03 | -0.68% | 0.34% | 2.7% |
| 60 | -0.19 | -0.02 | -0.65% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.70 | 0.79 | 0.78 | 0.77 | 0.79 | 0.73 | 0.69 | 0.66 | 0.63 | 0.61 | 0.59 | 0.58 | 0.56 | 0.57 | 0.57 | 0.54 | 0.58 | 0.60 | 0.59 | 0.53 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 2.24 | 1.04 | 0.85 | 1.04 | 0.85 | 1.04 | 0.85 |
| 2013 | 0.20 | 3.67 | 3.40 | 3.67 | 3.40 | 3.67 | 3.40 |
| 2014 | -0.70 | 1.77 | 1.48 | 1.77 | 1.48 | 1.77 | 1.48 |
| 2015 | 1.63 | -0.63 | -0.86 | -0.63 | -0.86 | -0.63 | -0.86 |
| 2016 | 0.46 | -0.21 | -0.41 | -0.21 | -0.41 | -0.21 | -0.41 |
| 2017 | 0.55 | 1.00 | 0.78 | 1.00 | 0.78 | 1.00 | 0.78 |
| 2018 | -0.31 | 1.28 | 1.04 | 1.28 | 1.04 | 1.28 | 1.04 |
| 2019 | -0.20 | -0.09 | -0.29 | -0.09 | -0.29 | -0.09 | -0.29 |
| 2020 | 1.01 | -0.58 | -0.70 | -0.58 | -0.70 | -0.58 | -0.70 |
| 2021 | 2.38 | 0.11 | -0.11 | 0.11 | -0.11 | 0.11 | -0.11 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.44

- Top 1% of name-days: -115% of the gross P&L (51% of the absolute contributions); top 10 names: -0%.
- Returns clipped at ±30%: gross Sharpe 0.41 (return a year 1.74% against 1.90%).
- Against the market: long side 0.66% a year (Sharpe 0.28), short side 1.26% (Sharpe 0.33; positive = its names lagged the market); long share 34%. Raw: long 7.93%, short -6.03%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 78% | 1.48% | 0.57 | 0.37 |
| mid | 7% | 0.13% | 0.05 | 0.34 |
| high | 15% | 0.29% | 0.13 | 0.27 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CRC@2014-12-01 | CRC | -0.358% | -18.8% | 943 |
| EDMC@2009-10-02 | EDMC | 0.255% | 13.4% | 106 |
| VRTX@2004-01-02 | VRTX | 0.181% | 9.5% | 2476 |
| ENDP@2004-01-02 | ENDP | 0.151% | 7.9% | 1907 |
| TDW@2004-01-02 | TDW | -0.147% | -7.7% | 1424 |
| CLF@2004-01-02 | CLF | 0.134% | 7.1% | 2182 |
| TWGP@2004-10-21 | TWGP | 0.134% | 7.1% | 421 |
| AEGR@2010-10-22 | AEGR | -0.120% | -6.3% | 817 |
| HUN@2005-02-11 | HUN | -0.119% | -6.3% | 2476 |
| ZIOP@2006-09-22 | ZIOP | -0.116% | -6.1% | 632 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-05-07 | VRTX@2004-01-02 | VRTX | 0.02619 | 55.4% | 1.4501% | 7.6% |  |
| 2016-12-20 | FRED@2004-01-02 | FRED | -0.01191 | 81.1% | -0.9654% | -5.1% |  |
| 2014-02-19 | ZLC@2004-01-02 | ZLC | 0.01984 | 40.3% | 0.7998% | 4.2% |  |
| 2017-08-10 | BW@2015-07-01 | BW | -0.01036 | -72.3% | 0.7491% | 3.9% |  |
| 2020-03-27 | CRC@2014-12-01 | CRC | 0.01516 | -46.6% | -0.7058% | -3.7% |  |
| 2020-03-09 | WPXw@2011-12-12 | WPX | 0.01529 | -45.8% | -0.7011% | -3.7% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00793 | -87.3% | 0.6924% | 3.6% | yes |
| 2020-01-28 | DLPH@2017-12-05 | DLPH | -0.01154 | 59.8% | -0.6903% | -3.6% |  |
| 2019-11-07 | PRTY@2015-04-16 | PRTY | -0.01027 | -67.2% | 0.6901% | 3.6% |  |
| 2019-06-17 | BID@2004-01-02 | BID | -0.01144 | 58.6% | -0.6707% | -3.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.95 | 0.90 | 0.80 |

## Trials

Trials in this window, every evaluation counted: **91,471**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
