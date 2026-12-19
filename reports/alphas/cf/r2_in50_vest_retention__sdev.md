# r2_in50_vest_retention__sdev

IN50: how much vested stock insiders keep. Vest event (catalogue I9): an officer or director (person) with non-derivative F (tax withholding) lines on trade date d; vested = the owner's code M or A acquisitions dated d or d - 1 if at least the F shares and implying at least 20% withheld, else F shares / 0.4; net = vested - F shares; net x close(d) >= $25,000. kept = 1 - (the owner's code S shares, any plan status, with trade dates d .. d + W calendar days, split-adjusted, filed by U) / net, clipped to [0, 1]; U = 3 sessions after the window's last session (or the vest filing's K if later); base = the owner's mean kept over their previous vests within 3 years usable by U (at least 3); dev = kept - base; score = the net-value-weighted mean, over the vests usable in the last H sessions, of kept minus the kept of the same owner's vest nearest to d - 365 days (within 30 days); W = 30, H = 63.

Family IN, catalogue idea IN50; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **1.37** |
| Sharpe, gross, unsmoothed | 0.92 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 1.61 / 1.10 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 1.31 / 0.91 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 63% / 12% / -12% |
| rank IC (1 session ahead), mean | 0.0016 |
| IC information ratio, annualised | 0.61 |
| IC t-stat (Newey-West, 10 lags) | 0.88 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 46% |
| event IC (scored names only), mean / t-stat | 0.0024 / 0.89 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.28 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 1.37 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.89 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.89 |
| Sharpe, net, traded one session later | 1.01 |
| Sharpe, net of the cost model ($100M) | 0.38 |
| annual return, net of 5 bps | 1.72% |
| daily turnover | 5.3% |
| cost-model cost a year | 1.66% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.62% / 2.00% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 34% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.82.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.37 | 0.91 |
| best-gross half-life | 10 | 10 |
| Sharpe, gross, unsmoothed | 0.92 | 0.73 |
| residual Sharpe after momentum and reversal | 1.61 | 1.33 |
| Sharpe, gross, returns clipped at ±30% | 1.31 | 0.84 |
| rank IC x 100 | 0.16 | 0.09 |
| IC t-stat | 0.88 | 0.35 |
| P&L t-stat, gross, unsmoothed | 1.28 | 1.06 |
| Sharpe, gross, best-net half-life | 1.37 | 0.91 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.89 | 0.54 |
| best-net half-life | 10 | 10 |
| style R² | 0.22 | 0.37 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 1.37 | **1.61** | -0.15 | 0.03 | 0.18 |
| unsmoothed (h0) | 0.92 | 1.10 | -0.16 | 0.04 | 0.17 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.05 | -0.01 | -0.21 | 0.01 | 0.01 | 0.01 | -0.38 | -0.08 | 0.04 | -0.09 | 0.07 | 0.08 | 0.10 | 0.04 | -0.05 | 0.22 | 0.94 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.36 | 0.92 | 0.77% | 0.94% | 7.4% |
| 2 | 0.56 | 1.06 | 1.15% | 0.78% | 6.2% |
| 5 | 0.71 | 1.20 | 1.42% | 0.72% | 5.8% |
| 10 | 0.89 | 1.37 | 1.72% | 0.67% | 5.3% |
| 20 | 0.68 | 1.16 | 1.19% | 0.60% | 4.8% |
| 40 | 0.89 | 1.37 | 1.40% | 0.51% | 4.0% |
| 60 | 0.82 | 1.29 | 1.21% | 0.45% | 3.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.16 | 0.15 | 0.23 | 0.22 | 0.22 | 0.18 | 0.19 | 0.16 | 0.10 | 0.12 | 0.12 | 0.10 | 0.14 | 0.12 | 0.11 | 0.11 | 0.08 | 0.08 | 0.09 | 0.14 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.12 | 1.23 | 0.74 | 0.89 | 0.31 | 1.23 | 0.74 |
| 2023 | 0.20 | 1.52 | 1.05 | 0.95 | 0.41 | 1.52 | 1.05 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 1.37

- Top 1% of name-days: 63% of the gross P&L (12% of the absolute contributions); top 10 names: -12%.
- Returns clipped at ±30%: gross Sharpe 1.31 (return a year 2.44% against 2.63%).
- Against the market: long side 0.62% a year (Sharpe 0.34), short side 2.00% (Sharpe 1.03; positive = its names lagged the market); long share 24%. Raw: long 1.53%, short 1.10%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 10% | 0.26% | 0.22 | 0.25 |
| mid | 50% | 1.31% | 0.91 | 0.30 |
| high | 40% | 1.06% | 0.89 | 0.45 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BBIO@2019-06-27 | BBIO | -0.412% | -15.6% | 501 |
| CRNCV@2019-09-16 | CRNC | -0.273% | -10.4% | 155 |
| NVAX@2004-01-02 | NVAX | -0.250% | -9.5% | 298 |
| PYPL@2015-07-20 | PYPL | 0.224% | 8.5% | 475 |
| AFRM@2021-01-13 | AFRM | 0.222% | 8.4% | 456 |
| SIVB@2004-01-02 |  | 0.204% | 7.7% | 166 |
| RPD@2015-07-17 | RPD | -0.173% | -6.6% | 501 |
| CVNA@2017-04-28 | CVNA | -0.167% | -6.3% | 168 |
| WFII@2004-01-02 | KTOS | 0.154% | 5.8% | 422 |
| GRPN@2011-11-04 | GRPN | 0.150% | 5.7% | 262 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-06 | BBIO@2019-06-27 | BBIO | -0.00429 | 52.0% | -0.2229% | -4.3% |  |
| 2023-03-09 | SIVB@2004-01-02 | SIVB | -0.00352 | -60.4% | 0.2129% | 4.1% |  |
| 2023-03-10 | SIVB@2004-01-02 |  | -0.00356 | -55.0% | 0.1957% | 3.7% |  |
| 2022-08-03 | PING@2019-09-19 | PING | -0.00305 | 60.7% | -0.1854% | -3.5% |  |
| 2023-08-04 | USM@2004-01-02 | USM | 0.00196 | 92.9% | 0.1825% | 3.5% |  |
| 2023-11-09 | WOW@2017-05-25 | WOW | -0.00317 | -56.9% | 0.1803% | 3.4% |  |
| 2023-07-17 | BBIO@2019-06-27 | BBIO | -0.00230 | 75.9% | -0.1746% | -3.3% |  |
| 2022-03-01 | GDRX@2020-09-23 | GDRX | -0.00443 | -38.9% | 0.1722% | 3.3% |  |
| 2022-11-01 | ABMD@2004-01-02 | ABMD | 0.00335 | 49.9% | 0.1671% | 3.2% |  |
| 2022-01-10 | ZNGA@2011-12-16 | ZNGA | 0.00410 | 40.7% | 0.1665% | 3.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.92

- Top 1% of name-days: 54% of the gross P&L (12% of the absolute contributions); top 10 names: 1%.
- Returns clipped at ±30%: gross Sharpe 0.91 (return a year 1.85% against 1.95%).
- Against the market: long side 0.85% a year (Sharpe 0.44), short side 1.05% (Sharpe 0.49; positive = its names lagged the market); long share 45%. Raw: long 1.78%, short 0.18%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -5% | -0.10% | -0.08 | 0.24 |
| mid | 55% | 1.07% | 0.70 | 0.30 |
| high | 50% | 0.98% | 0.74 | 0.46 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BBIO@2019-06-27 | BBIO | -0.478% | -24.5% | 498 |
| KCAC@2020-08-17 | QS | 0.310% | 15.9% | 443 |
| CRNCV@2019-09-16 | CRNC | -0.296% | -15.2% | 115 |
| NVAX@2004-01-02 | NVAX | -0.293% | -15.0% | 258 |
| SIVB@2004-01-02 |  | 0.219% | 11.2% | 146 |
| ZI@2020-06-04 | ZI | -0.213% | -10.9% | 320 |
| TRUP@2014-07-18 | TRUP | 0.207% | 10.6% | 436 |
| GRPN@2011-11-04 | GRPN | 0.207% | 10.6% | 226 |
| QNST@2010-02-11 | QNST | 0.192% | 9.8% | 499 |
| BYND@2019-05-02 | BYND | 0.171% | 8.8% | 375 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-08-04 | USM@2004-01-02 | USM | 0.00292 | 92.9% | 0.2711% | 7.0% |  |
| 2022-08-03 | PING@2019-09-19 | PING | -0.00438 | 60.7% | -0.2659% | -6.8% |  |
| 2023-07-17 | BBIO@2019-06-27 | BBIO | -0.00341 | 75.9% | -0.2587% | -6.7% |  |
| 2023-03-06 | BBIO@2019-06-27 | BBIO | -0.00427 | 52.0% | -0.2221% | -5.7% |  |
| 2023-03-09 | SIVB@2004-01-02 | SIVB | -0.00363 | -60.4% | 0.2195% | 5.7% |  |
| 2022-11-02 | ROG@2004-01-02 | ROG | -0.00469 | -44.3% | 0.2079% | 5.4% |  |
| 2023-03-10 | SIVB@2004-01-02 |  | -0.00369 | -55.0% | 0.2031% | 5.2% |  |
| 2023-10-13 | SGH@2017-05-24 | SGH | -0.00404 | -44.4% | 0.1795% | 4.6% |  |
| 2022-11-10 | RNG@2013-09-27 | RNG | -0.00581 | 30.1% | -0.1750% | -4.5% |  |
| 2022-03-01 | GDRX@2020-09-23 | GDRX | -0.00448 | -38.9% | 0.1742% | 4.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.24 | 0.28 | 0.06 |

## Trials

Trials in this window, every evaluation counted: **6,294**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
