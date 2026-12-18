# r2_fl34_nt_late_filing_drift__bin63_f10

FL34 late-filing drift, plain: -1 for a firm with an NT 10-K / NT 10-Q notice (known by 15:30, member on the known day) known on rows t-62 .. t (held 63 sessions); others 0, sessions with none NaN; breadth floor: a session with fewer than 10 such members is NaN (no position).

Family FL, catalogue idea FL34; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.61** |
| Sharpe, gross, unsmoothed | 0.45 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.55 / 0.40 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.53 / 0.42 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -91% / 42% / -25% |
| rank IC (1 session ahead), mean | -0.0044 |
| IC information ratio, annualised | -0.69 |
| IC t-stat (Newey-West, 10 lags) | -1.86 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | -0.0111 / -1.77 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.52 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.61 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.45 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.45 |
| Sharpe, net, traded one session later | 0.42 |
| Sharpe, net of the cost model ($100M) | 0.12 |
| annual return, net of 5 bps | 1.67% |
| daily turnover | 3.1% |
| cost-model cost a year | 1.63% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.16% / 2.45% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 73% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.61 | 0.57 |
| best-gross half-life | 40 | 60 |
| Sharpe, gross, unsmoothed | 0.45 | 0.41 |
| residual Sharpe after momentum and reversal | 0.55 | 0.63 |
| Sharpe, gross, returns clipped at ±30% | 0.53 | 0.52 |
| rank IC x 100 | -0.44 | 0.25 |
| IC t-stat | -1.86 | 1.30 |
| P&L t-stat, gross, unsmoothed | 1.52 | 1.32 |
| Sharpe, gross, best-net half-life | 0.61 | 0.57 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.45 | 0.45 |
| best-net half-life | 40 | 40 |
| style R² | 0.06 | 0.19 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.61 | **0.55** | 0.18 | -0.01 | 0.05 |
| unsmoothed (h0) | 0.45 | 0.40 | 0.10 | 0.00 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.05 | -0.03 | 0.04 | 0.00 | -0.05 | 0.19 | 0.02 | 0.05 | 0.07 | -0.11 | -0.11 | -0.08 | -0.11 | 0.05 | 0.06 | 0.43 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.20 | 0.45 | 0.77% | 0.76% | 6.0% |
| 2 | 0.36 | 0.56 | 1.43% | 0.60% | 4.7% |
| 5 | 0.42 | 0.60 | 1.68% | 0.55% | 4.4% |
| 10 | 0.31 | 0.47 | 1.30% | 0.47% | 3.7% |
| 20 | 0.26 | 0.41 | 1.06% | 0.43% | 3.4% |
| 40 | 0.45 | 0.61 | 1.67% | 0.39% | 3.1% |
| 60 | 0.41 | 0.59 | 1.44% | 0.37% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.44 | -0.45 | -0.39 | -0.36 | -0.37 | -0.41 | -0.40 | -0.41 | -0.45 | -0.41 | -0.42 | -0.38 | -0.38 | -0.37 | -0.28 | -0.31 | -0.27 | -0.37 | -0.34 | -0.30 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.88 | -1.19 | -1.36 | -1.51 | -1.85 | -1.19 | -1.36 |
| 2013 | -0.24 | 0.75 | 0.54 | 1.26 | 0.97 | 0.75 | 0.54 |
| 2014 | -1.39 | 1.92 | 1.69 | 1.61 | 1.26 | 1.92 | 1.69 |
| 2015 | -0.40 | 0.80 | 0.65 | 0.60 | 0.36 | 0.80 | 0.65 |
| 2016 | 0.27 | -0.38 | -0.56 | -0.65 | -0.92 | -0.38 | -0.56 |
| 2017 | -0.16 | 1.59 | 1.41 | 0.72 | 0.50 | 1.59 | 1.41 |
| 2018 | 1.52 | 2.69 | 2.52 | 1.52 | 1.36 | 2.69 | 2.52 |
| 2019 | 0.12 | -0.24 | -0.45 | 1.02 | 0.70 | -0.24 | -0.45 |
| 2020 | -1.17 | 0.77 | 0.64 | 0.01 | -0.20 | 0.77 | 0.64 |
| 2021 | -2.27 | -0.03 | -0.16 | -0.03 | -0.18 | -0.03 | -0.16 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.61

- Top 1% of name-days: -91% of the gross P&L (42% of the absolute contributions); top 10 names: -25%.
- Returns clipped at ±30%: gross Sharpe 0.53 (return a year 1.90% against 2.30%).
- Against the market: long side -0.16% a year (Sharpe -0.09), short side 2.45% (Sharpe 0.60; positive = its names lagged the market); long share -7%. Raw: long 7.16%, short -4.85%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 95% | 2.19% | 0.78 | 0.43 |
| mid | -39% | -0.89% | -0.39 | 0.31 |
| high | 43% | 1.00% | 0.57 | 0.23 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FLR@2004-01-02 | FLR | -0.328% | -14.2% | 2439 |
| PUMP@2017-03-17 | PUMP | 0.327% | 14.2% | 466 |
| BE@2018-07-25 | BE | -0.319% | -13.9% | 521 |
| GVA@2004-01-02 | GVA | -0.283% | -12.3% | 2439 |
| APYw@2018-04-27 |  | 0.208% | 9.0% | 295 |
| ZAGG@2009-11-10 | ZAGG | -0.203% | -8.8% | 1029 |
| SUPN@2012-05-01 | SUPN | -0.199% | -8.6% | 1560 |
| MX@2011-03-11 | MX | 0.198% | 8.6% | 1156 |
| TWGP@2004-10-21 | TWGP | 0.195% | 8.5% | 462 |
| TSLA@2010-06-29 | TSLA | -0.183% | -8.0% | 2439 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-02-13 | MX@2011-03-11 | MX | -0.03488 | -49.9% | 1.7415% | 7.6% |  |
| 2020-03-09 | PUMP@2017-03-17 | PUMP | -0.03205 | -41.8% | 1.3384% | 5.8% |  |
| 2021-09-13 | MWK@2019-06-12 | ATER | -0.02376 | 52.4% | -1.2444% | -5.4% |  |
| 2020-03-19 | PUMP@2017-03-17 | PUMP | -0.03044 | 39.7% | -1.2096% | -5.3% |  |
| 2021-08-27 | MWK@2019-06-12 | ATER | -0.02382 | 47.2% | -1.1248% | -4.9% |  |
| 2016-03-22 | AKN@2004-11-24 | AKRX | -0.02650 | 40.6% | -1.0758% | -4.7% |  |
| 2017-10-30 | CAND@2004-01-02 | ICON | -0.01699 | -62.3% | 1.0591% | 4.6% |  |
| 2020-03-16 | PUMP@2017-03-17 | PUMP | -0.03125 | -33.5% | 1.0471% | 4.6% |  |
| 2015-11-06 | CAND@2004-01-02 | ICON | -0.01823 | -57.2% | 1.0439% | 4.5% |  |
| 2012-02-09 | DMND@2005-07-21 | DMND | -0.02783 | -36.9% | 1.0273% | 4.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.45

- Top 1% of name-days: -87% of the gross P&L (49% of the absolute contributions); top 10 names: 69%.
- Returns clipped at ±30%: gross Sharpe 0.42 (return a year 1.54% against 1.71%).
- Against the market: long side 0.20% a year (Sharpe 0.12), short side 1.51% (Sharpe 0.37; positive = its names lagged the market); long share 12%. Raw: long 5.11%, short -3.40%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 92% | 1.58% | 0.57 | 0.31 |
| mid | -13% | -0.22% | -0.09 | 0.24 |
| high | 21% | 0.36% | 0.20 | 0.18 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PUMP@2017-03-17 | PUMP | 0.321% | 18.7% | 325 |
| CAND@2004-01-02 | ICON | 0.310% | 18.1% | 1296 |
| MWK@2019-06-12 | ATER | 0.309% | 18.0% | 90 |
| TWGP@2004-10-21 | TWGP | 0.308% | 18.0% | 343 |
| FLR@2004-01-02 | FLR | -0.208% | -12.1% | 1839 |
| MX@2011-03-11 | MX | -0.194% | -11.3% | 915 |
| BE@2018-07-25 | BE | -0.193% | -11.3% | 299 |
| HGR@2004-01-02 |  | 0.190% | 11.1% | 884 |
| SRNE@2013-10-25 | SRNE | 0.175% | 10.2% | 627 |
| AKN@2004-11-24 | AKRX | 0.171% | 10.0% | 1413 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-10-01 | AVM@2004-01-02 | AMAG | -0.04170 | 45.2% | -1.8853% | -11.0% |  |
| 2015-11-06 | CAND@2004-01-02 | ICON | -0.03195 | -57.2% | 1.8289% | 10.7% |  |
| 2017-10-30 | CAND@2004-01-02 | ICON | -0.02904 | -62.3% | 1.8096% | 10.6% |  |
| 2020-03-19 | FLR@2004-01-02 | FLR | -0.01598 | 76.2% | -1.2176% | -7.1% |  |
| 2018-07-02 | MDXG@2013-04-25 | MDXG | -0.02970 | -38.5% | 1.1434% | 6.7% |  |
| 2017-06-23 | SNCR@2006-06-15 | SNCR | -0.03371 | 33.3% | -1.1237% | -6.6% |  |
| 2018-07-17 | APPY@2007-08-28 | RIOT | -0.02942 | 37.6% | -1.1074% | -6.5% |  |
| 2016-08-10 | DXPE@2004-01-02 | DXPE | -0.01883 | 58.3% | -1.0973% | -6.4% |  |
| 2014-11-28 | SFY@2004-01-02 | SFY | -0.03632 | -29.8% | 1.0822% | 6.3% |  |
| 2013-10-08 | TWGP@2004-10-21 | TWGP | -0.02603 | -40.8% | 1.0611% | 6.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.23 | -0.38 | -0.35 |

## Trials

Trials in this window, every evaluation counted: **40,252**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
