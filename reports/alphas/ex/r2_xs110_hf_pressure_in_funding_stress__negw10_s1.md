# r2_xs110_hf_pressure_in_funding_stress__negw10_s1

Hedge-fund holder pressure in funding stress: P = OW46's ORTH(HP[HF, LEV, w]); C = OWC5, log(1 + HF value price-updated to t-1 / 63-session dollar volume) ranked within market-cap deciles; S = mean z (own trailing 252 sessions) of the 21-session change in BAA10Y, VIX and VIX / VIX3M, closes to t-1; losing HF holders' pressure, w = 10, on sessions with S > 1 only.

Family XS, catalogue idea XS110; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.49** |
| Sharpe, gross, unsmoothed | 0.18 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.64 / 0.27 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.51 / 0.15 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -4% / 17% / -11% |
| rank IC (1 session ahead), mean | 0.0023 |
| IC information ratio, annualised | 0.90 |
| IC t-stat (Newey-West, 10 lags) | 1.04 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0023 / 1.04 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.49 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.48 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.04 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.16 |
| Sharpe, net, traded one session later | -0.01 |
| Sharpe, net of the cost model ($100M) | -1.06 |
| annual return, net of 5 bps | -0.05% |
| daily turnover | 4.3% |
| cost-model cost a year | 1.83% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.21% / 0.34% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 10% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.72.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.49 | 0.19 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.18 | -0.14 |
| residual Sharpe after momentum and reversal | 0.64 | 0.45 |
| Sharpe, gross, returns clipped at ±30% | 0.51 | 0.22 |
| rank IC x 100 | 0.23 | -0.07 |
| IC t-stat | 1.04 | -0.19 |
| P&L t-stat, gross, unsmoothed | 0.49 | -0.42 |
| Sharpe, gross, best-net half-life | 0.48 | 0.19 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.04 | -0.22 |
| best-net half-life | 5 | 2 |
| style R² | 0.06 | 0.20 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.49 | **0.64** | -0.01 | -0.05 | 0.03 |
| unsmoothed (h0) | 0.18 | 0.27 | -0.01 | -0.03 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.13 | -0.15 | -0.07 | 0.01 | 0.01 | -0.10 | 0.00 | 0.18 | -0.04 | 0.03 | 0.01 | -0.01 | -0.01 | -0.04 | -0.04 | 0.06 | 0.18 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.10 | 0.18 | -1.03% | 1.16% | 9.2% |
| 2 | -0.16 | 0.49 | -0.18% | 0.65% | 5.2% |
| 5 | -0.04 | 0.48 | -0.05% | 0.54% | 4.3% |
| 10 | -0.05 | 0.42 | -0.06% | 0.50% | 3.9% |
| 20 | -0.07 | 0.33 | -0.11% | 0.45% | 3.6% |
| 40 | -0.21 | 0.15 | -0.35% | 0.41% | 3.3% |
| 60 | -0.18 | 0.12 | -0.34% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.23 | 0.27 | 0.49 | 0.47 | 0.64 | 0.61 | 0.28 | 0.37 | 0.17 | 0.68 | 0.78 | 0.50 | 0.12 | 0.29 | 0.49 | 0.70 | 0.40 | 0.19 | 0.38 | 0.20 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -4.32 | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | -0.56 | 0.38 | -0.95 | 0.23 | -2.39 | -0.99 | -1.94 |
| 2014 | 0.91 | 1.37 | 0.31 | 0.85 | -1.79 | 0.44 | -0.39 |
| 2015 | -0.09 | 2.47 | 1.31 | 0.06 | -2.22 | 1.27 | 0.45 |
| 2016 | 0.16 | 0.28 | -0.17 | 0.68 | -0.19 | 0.98 | 0.60 |
| 2017 | 1.55 | 0.54 | -0.23 | 0.84 | -0.46 | 1.06 | 0.51 |
| 2018 | 0.39 | 0.67 | -0.47 | -0.41 | -3.01 | 0.90 | 0.02 |
| 2019 | -0.54 | -1.29 | -1.83 | -1.10 | -1.82 | -0.98 | -1.53 |
| 2020 | 0.34 | 0.53 | 0.15 | 0.83 | 0.04 | 0.68 | 0.37 |
| 2021 | -1.13 | -0.52 | -0.89 | -0.92 | -1.51 | -0.17 | -0.43 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.49

- Top 1% of name-days: -4% of the gross P&L (17% of the absolute contributions); top 10 names: -11%.
- Returns clipped at ±30%: gross Sharpe 0.51 (return a year 0.52% against 0.52%).
- Against the market: long side 0.10% a year (Sharpe 0.16), short side 0.41% (Sharpe 0.36; positive = its names lagged the market); long share 20%. Raw: long 2.12%, short -1.60%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 60% | 0.31% | 0.50 | 0.07 |
| mid | 25% | 0.13% | 0.20 | 0.06 |
| high | 15% | 0.08% | 0.18 | 0.05 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| EQT@2004-01-02 | EQT | -0.032% | -6.1% | 460 |
| MPET@2004-01-02 | TELL | -0.031% | -6.0% | 146 |
| CRC@2014-12-01 | CRC | 0.028% | 5.4% | 208 |
| PUMP@2017-03-17 | PUMP | 0.027% | 5.2% | 149 |
| CDIS@2004-01-02 | HLX | -0.026% | -5.0% | 401 |
| BCRX@2004-01-02 | BCRX | 0.025% | 4.8% | 225 |
| NBL@2004-01-02 | NBL | -0.025% | -4.8% | 436 |
| INSM@2004-01-02 | INSM | -0.025% | -4.7% | 414 |
| ECYT@2011-02-04 |  | -0.024% | -4.6% | 226 |
| TALO@2018-05-10 | TALO | 0.024% | 4.6% | 73 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00195 | 108.0% | -0.2107% | -4.1% |  |
| 2016-02-08 | BCRX@2004-01-02 | BCRX | -0.00272 | -71.0% | 0.1931% | 3.7% |  |
| 2020-02-28 | MPET@2004-01-02 | TELL | 0.00287 | -51.0% | -0.1466% | -2.8% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00099 | 145.0% | -0.1437% | -2.8% |  |
| 2018-04-09 | AVXS@2016-02-11 | AVXS | -0.00175 | 81.6% | -0.1427% | -2.7% |  |
| 2020-03-13 | REGI@2012-01-19 | REGI | -0.00280 | 46.8% | -0.1311% | -2.5% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | -0.00148 | 88.3% | -0.1304% | -2.5% |  |
| 2020-04-06 | PLCE@2004-01-02 | PLCE | -0.00376 | 33.9% | -0.1272% | -2.5% |  |
| 2016-02-05 | DATA@2013-05-17 | DATA | -0.00251 | -49.4% | 0.1239% | 2.4% |  |
| 2018-02-28 | TASR@2004-01-02 | AAXN | -0.00407 | 27.8% | -0.1132% | -2.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.18

- Top 1% of name-days: 19% of the gross P&L (17% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 0.15 (return a year 0.13% against 0.16%).
- Against the market: long side 0.26% a year (Sharpe 0.40), short side -0.10% (Sharpe -0.09; positive = its names lagged the market); long share 161%. Raw: long 1.85%, short -1.69%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 104% | 0.17% | 0.28 | 0.04 |
| mid | -1% | -0.00% | -0.00 | 0.04 |
| high | -4% | -0.01% | -0.01 | 0.03 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AKN@2004-11-24 | AKRX | 0.037% | 22.6% | 226 |
| MPET@2004-01-02 | TELL | -0.030% | -18.6% | 104 |
| CRC@2014-12-01 | CRC | 0.029% | 18.2% | 141 |
| EQT@2004-01-02 | EQT | -0.029% | -18.0% | 280 |
| PVAC@2016-12-28 | PVAC | 0.029% | 18.0% | 81 |
| SNTA@2007-02-06 | MDGL | -0.028% | -17.1% | 173 |
| CDIS@2004-01-02 | HLX | -0.028% | -17.1% | 249 |
| TALO@2018-05-10 | TALO | 0.026% | 16.3% | 48 |
| DSW@2005-06-29 | DBI | 0.024% | 14.9% | 33 |
| BCEI@2011-12-15 | BCEI | -0.024% | -14.7% | 196 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-02-27 | AKN@2004-11-24 | AKRX | -0.00704 | -38.4% | 0.2705% | 16.8% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00188 | 108.0% | -0.2033% | -12.6% |  |
| 2020-04-06 | PLCE@2004-01-02 | PLCE | -0.00563 | 33.9% | -0.1907% | -11.8% |  |
| 2018-02-28 | TASR@2004-01-02 | AAXN | -0.00685 | 27.8% | -0.1906% | -11.8% |  |
| 2016-02-08 | BCRX@2004-01-02 | BCRX | -0.00268 | -71.0% | 0.1901% | 11.8% |  |
| 2016-02-05 | DATA@2013-05-17 | DATA | -0.00365 | -49.4% | 0.1803% | 11.2% |  |
| 2020-04-03 | ASIXw@2016-09-15 | ASIX | -0.01036 | -15.4% | 0.1598% | 9.9% |  |
| 2018-04-09 | AVXS@2016-02-11 | AVXS | -0.00187 | 81.6% | -0.1529% | -9.5% |  |
| 2018-12-10 | TSRA@2004-01-02 | XPER | -0.00345 | 43.7% | -0.1510% | -9.4% |  |
| 2020-02-28 | MPET@2004-01-02 | TELL | 0.00282 | -51.0% | -0.1438% | -8.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.44 | 0.39 | 0.05 |

## Trials

Trials in this window, every evaluation counted: **72,746**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
