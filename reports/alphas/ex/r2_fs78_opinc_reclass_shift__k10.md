# r2_fs78_opinc_reclass_shift__k10

As the main score, recasts first shown in a 10-K only.

Family FU-S, catalogue idea FS78; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.19** |
| Sharpe, gross, unsmoothed | 0.02 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.12 / -0.03 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.19 / 0.03 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -183% / 50% / -75% |
| rank IC (1 session ahead), mean | 0.0006 |
| IC information ratio, annualised | 0.10 |
| IC t-stat (Newey-West, 10 lags) | 0.29 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | -0.0032 / -0.64 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.07 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.19 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.04 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.04 |
| Sharpe, net, traded one session later | 0.07 |
| Sharpe, net of the cost model ($100M) | -0.19 |
| annual return, net of 5 bps | 0.16% |
| daily turnover | 2.6% |
| cost-model cost a year | 1.21% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.23% / 0.48% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 63% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.98.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.19 | 0.17 |
| best-gross half-life | 40 | 40 |
| Sharpe, gross, unsmoothed | 0.02 | 0.02 |
| residual Sharpe after momentum and reversal | 0.12 | 0.09 |
| Sharpe, gross, returns clipped at ±30% | 0.19 | 0.17 |
| rank IC x 100 | 0.06 | 0.05 |
| IC t-stat | 0.29 | 0.26 |
| P&L t-stat, gross, unsmoothed | 0.07 | 0.07 |
| Sharpe, gross, best-net half-life | 0.19 | 0.17 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.04 | 0.06 |
| best-net half-life | 40 | 40 |
| style R² | 0.03 | 0.06 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.19 | **0.12** | 0.09 | 0.03 | 0.01 |
| unsmoothed (h0) | 0.02 | -0.03 | 0.08 | 0.03 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | -0.02 | 0.07 | -0.05 | 0.01 | 0.05 | 0.12 | -0.03 | 0.10 | -0.03 | -0.02 | -0.05 | -0.05 | -0.04 | 0.10 | 0.03 | -0.09 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.15 | 0.02 | -0.55% | 0.44% | 3.5% |
| 2 | -0.12 | 0.04 | -0.44% | 0.37% | 2.9% |
| 5 | -0.04 | 0.10 | -0.17% | 0.35% | 2.8% |
| 10 | -0.02 | 0.12 | -0.08% | 0.34% | 2.7% |
| 20 | -0.00 | 0.14 | -0.00% | 0.33% | 2.6% |
| 40 | 0.04 | 0.19 | 0.16% | 0.33% | 2.6% |
| 60 | 0.02 | 0.17 | 0.09% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.06 | 0.05 | 0.05 | 0.05 | 0.07 | 0.11 | 0.08 | 0.08 | 0.09 | 0.11 | 0.07 | 0.09 | 0.05 | 0.07 | 0.07 | 0.06 | 0.11 | 0.12 | 0.12 | 0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.55 | -0.31 | -0.49 | -0.17 | -0.36 | -0.31 | -0.49 |
| 2013 | -0.15 | 0.23 | 0.00 | -0.82 | -1.09 | 0.23 | 0.00 |
| 2014 | 0.89 | 0.44 | 0.25 | 0.39 | 0.16 | 0.44 | 0.25 |
| 2015 | 0.94 | 0.32 | 0.14 | 0.30 | 0.10 | 0.32 | 0.14 |
| 2016 | -0.12 | 0.58 | 0.43 | -0.31 | -0.49 | 0.58 | 0.43 |
| 2017 | -0.77 | 1.05 | 0.92 | 1.41 | 1.25 | 1.05 | 0.92 |
| 2018 | -0.30 | -0.57 | -0.74 | -1.56 | -1.79 | -0.57 | -0.74 |
| 2019 | 0.67 | 0.79 | 0.59 | 1.07 | 0.87 | 0.79 | 0.59 |
| 2020 | 0.23 | -0.14 | -0.25 | -0.24 | -0.36 | -0.14 | -0.25 |
| 2021 | -0.13 | -0.23 | -0.32 | 0.01 | -0.07 | -0.23 | -0.32 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.19

- Top 1% of name-days: -183% of the gross P&L (50% of the absolute contributions); top 10 names: -75%.
- Returns clipped at ±30%: gross Sharpe 0.19 (return a year 0.70% against 0.71%).
- Against the market: long side 0.23% a year (Sharpe 0.09), short side 0.48% (Sharpe 0.14; positive = its names lagged the market); long share 32%. Raw: long 7.70%, short -6.99%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 22% | 0.16% | 0.05 | 0.28 |
| mid | -69% | -0.49% | -0.18 | 0.30 |
| high | 147% | 1.04% | 0.45 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BCEI@2011-12-15 | BCEI | -0.540% | -76.2% | 1174 |
| DAR@2004-01-02 | DAR | -0.452% | -63.7% | 2233 |
| NGVT@2016-05-16 | NGVT | -0.348% | -49.1% | 933 |
| SGMS@2004-01-02 | SGMS | 0.345% | 48.7% | 2233 |
| REZI@2018-10-29 | REZI | -0.309% | -43.6% | 23 |
| CLF@2004-01-02 | CLF | 0.272% | 38.3% | 1939 |
| ENDP@2004-01-02 | ENDP | 0.253% | 35.7% | 1848 |
| SAM@2004-01-02 | SAM | 0.252% | 35.6% | 2233 |
| AXK@2004-01-02 | AXDX | -0.246% | -34.8% | 1191 |
| KITE@2014-06-20 |  | 0.242% | 34.2% | 590 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-07 | NLNK@2011-11-11 | NLNK | -0.02778 | 74.6% | -2.0719% | -29.2% |  |
| 2020-03-09 | WPXw@2011-12-12 | WPX | 0.03278 | -45.8% | -1.5030% | -21.2% |  |
| 2012-09-04 | MRX@2004-01-02 | MRX | -0.03636 | 38.3% | -1.3929% | -19.7% |  |
| 2020-03-19 | WPXw@2011-12-12 | WPX | 0.03604 | 37.4% | 1.3495% | 19.1% |  |
| 2020-03-24 | JBLU@2004-01-02 | JBLU | 0.03531 | 37.0% | 1.3073% | 18.5% |  |
| 2020-03-13 | WPXw@2011-12-12 | WPX | 0.03423 | 36.0% | 1.2307% | 17.4% |  |
| 2020-12-10 | EGHT@2004-01-02 | EGHT | -0.03348 | 34.7% | -1.1615% | -16.4% |  |
| 2020-03-09 | BCEI@2011-12-15 | BCEI | -0.03298 | -33.0% | 1.0881% | 15.4% |  |
| 2018-02-12 | CSRA@2015-11-30 | CSRA | 0.03284 | 31.1% | 1.0197% | 14.4% |  |
| 2020-03-18 | WPXw@2011-12-12 | WPX | 0.03604 | -27.5% | -0.9908% | -14.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.02

- Top 1% of name-days: -1767% of the gross P&L (53% of the absolute contributions); top 10 names: -1549%.
- Returns clipped at ±30%: gross Sharpe 0.03 (return a year 0.10% against 0.09%).
- Against the market: long side -0.11% a year (Sharpe -0.04), short side 0.21% (Sharpe 0.06; positive = its names lagged the market); long share -108%. Raw: long 6.75%, short -6.66%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 704% | 0.63% | 0.22 | 0.26 |
| mid | -1178% | -1.05% | -0.39 | 0.28 |
| high | 574% | 0.51% | 0.22 | 0.29 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| DAR@2004-01-02 | DAR | -0.410% | -458.0% | 2073 |
| EGHT@2004-01-02 | EGHT | -0.369% | -412.1% | 1903 |
| BCEI@2011-12-15 | BCEI | -0.356% | -397.7% | 1014 |
| SGMS@2004-01-02 | SGMS | 0.306% | 341.9% | 2073 |
| REZI@2018-10-29 | REZI | -0.302% | -337.2% | 23 |
| NGVT@2016-05-16 | NGVT | -0.280% | -313.2% | 773 |
| DGI@2009-05-14 |  | 0.278% | 310.2% | 1428 |
| JOYG@2004-01-02 |  | -0.267% | -298.2% | 1300 |
| KITE@2014-06-20 |  | 0.252% | 281.7% | 590 |
| AXK@2004-01-02 | AXDX | -0.239% | -266.6% | 1067 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-07 | NLNK@2011-11-11 | NLNK | -0.02885 | 74.6% | -2.1513% | -240.7% |  |
| 2020-03-09 | WPXw@2011-12-12 | WPX | 0.03669 | -45.8% | -1.6823% | -188.2% |  |
| 2012-09-04 | MRX@2004-01-02 | MRX | -0.03912 | 38.3% | -1.4984% | -167.6% |  |
| 2020-03-19 | WPXw@2011-12-12 | WPX | 0.03785 | 37.4% | 1.4172% | 158.5% |  |
| 2020-03-13 | WPXw@2011-12-12 | WPX | 0.03655 | 36.0% | 1.3140% | 147.0% |  |
| 2020-03-09 | BCEI@2011-12-15 | BCEI | -0.03692 | -33.0% | 1.2179% | 136.2% |  |
| 2020-03-24 | JBLU@2004-01-02 | JBLU | 0.03286 | 37.0% | 1.2166% | 136.1% |  |
| 2020-12-10 | EGHT@2004-01-02 | EGHT | -0.03447 | 34.7% | -1.1958% | -133.8% |  |
| 2017-06-08 | NLNK@2011-11-11 | NLNK | -0.02840 | -41.2% | 1.1714% | 131.0% |  |
| 2020-03-18 | WPXw@2011-12-12 | WPX | 0.03795 | -27.5% | -1.0434% | -116.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.06 | 0.19 | 0.20 |

## Trials

Trials in this window, every evaluation counted: **39,104**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
