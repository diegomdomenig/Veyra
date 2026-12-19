# r2_in80_dual_insider_relative__z

IN80: one person, several companies: which one do they favour? Officers and directors (people, same reporting-owner CIK) on the roster of 2 or more universe companies at t; a(o, i) = (discretionary purchases - discretionary sales by the owner at i with K in the last W sessions) / max(STAKEV(o, i), $50,000), clipped to +-1, 0 where the owner did not trade there; rel(o, i) = a(o, i) - the mean of a(o, j) over the owner's other companies, for owners with a trade at one of them in the window, W = 63; score = sum of rel over owners (0 for names without one); z transform.

Family IN, catalogue idea IN80; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.40** |
| Sharpe, gross, unsmoothed | -0.40 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.36 / -0.36 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.31 / -0.31 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -132% / 24% / 43% |
| rank IC (1 session ahead), mean | 0.0016 |
| IC information ratio, annualised | 0.46 |
| IC t-stat (Newey-West, 10 lags) | 1.56 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 73% |
| event IC (scored names only), mean / t-stat | -0.0028 / -2.56 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.26 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.56 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.95 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.11 |
| Sharpe, net, traded one session later | -0.96 |
| Sharpe, net of the cost model ($100M) | -1.25 |
| annual return, net of 5 bps | -1.40% |
| daily turnover | 2.6% |
| cost-model cost a year | 0.77% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.10% / -0.93% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.40 | -0.11 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | -0.40 | -0.11 |
| residual Sharpe after momentum and reversal | -0.36 | -0.24 |
| Sharpe, gross, returns clipped at ±30% | -0.31 | -0.07 |
| rank IC x 100 | 0.16 | 0.00 |
| IC t-stat | 1.56 | 0.05 |
| P&L t-stat, gross, unsmoothed | -1.26 | -0.35 |
| Sharpe, gross, best-net half-life | -0.56 | -0.21 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.95 | -0.50 |
| best-net half-life | 60 | 60 |
| style R² | 0.27 | 0.53 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.40 | **-0.36** | -0.12 | 0.04 | 0.12 |
| unsmoothed (h0) | -0.40 | -0.36 | -0.12 | 0.04 | 0.12 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.12 | 0.13 | -0.10 | -0.12 | 0.08 | -0.01 | -0.44 | -0.07 | -0.24 | -0.14 | 0.25 | 0.22 | 0.13 | 0.21 | -0.17 | 0.27 | -1.08 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.11 | -0.40 | -1.85% | 0.94% | 7.5% |
| 2 | -1.05 | -0.50 | -1.75% | 0.68% | 5.4% |
| 5 | -1.07 | -0.56 | -1.75% | 0.58% | 4.6% |
| 10 | -1.08 | -0.60 | -1.71% | 0.51% | 4.0% |
| 20 | -1.02 | -0.58 | -1.58% | 0.44% | 3.5% |
| 40 | -0.96 | -0.55 | -1.44% | 0.36% | 2.9% |
| 60 | -0.95 | -0.56 | -1.40% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.16 | 0.12 | 0.11 | 0.10 | 0.10 | 0.08 | 0.07 | 0.07 | 0.06 | 0.05 | 0.08 | 0.11 | 0.11 | 0.10 | 0.10 | 0.11 | 0.13 | 0.13 | 0.15 | 0.15 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.14 | 0.50 | -0.37 | 0.50 | -0.37 | 0.85 | 0.34 |
| 2013 | 0.06 | 0.69 | -0.25 | 0.69 | -0.25 | -0.67 | -1.14 |
| 2014 | 0.19 | -1.14 | -2.11 | -1.14 | -2.11 | -1.12 | -1.65 |
| 2015 | 0.59 | 0.09 | -0.66 | 0.09 | -0.66 | 0.21 | -0.21 |
| 2016 | -0.18 | -0.40 | -1.22 | -0.40 | -1.22 | -0.44 | -0.88 |
| 2017 | 0.39 | 0.21 | -0.64 | 0.21 | -0.64 | -1.02 | -1.48 |
| 2018 | 0.04 | -0.11 | -0.86 | -0.11 | -0.86 | -0.59 | -1.02 |
| 2019 | 0.49 | -0.47 | -1.18 | -0.47 | -1.18 | 0.23 | -0.15 |
| 2020 | -0.08 | -1.26 | -1.74 | -1.26 | -1.74 | -1.30 | -1.59 |
| 2021 | -0.08 | -1.10 | -1.71 | -1.10 | -1.71 | -1.24 | -1.58 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.40

- Top 1% of name-days: -132% of the gross P&L (24% of the absolute contributions); top 10 names: 43%.
- Returns clipped at ±30%: gross Sharpe -0.31 (return a year -0.50% against -0.66%).
- Against the market: long side 0.07% a year (Sharpe 0.05), short side -0.73% (Sharpe -0.56; positive = its names lagged the market); long share -10%. Raw: long 7.94%, short -8.60%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 111% | -0.73% | -0.77 | 0.24 |
| mid | -79% | 0.52% | 0.48 | 0.31 |
| high | 69% | -0.45% | -0.39 | 0.45 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.220% | 33.3% | 2285 |
| RNG@2013-09-27 | RNG | -0.065% | 9.8% | 1616 |
| ROKU@2017-09-28 | ROKU | -0.063% | 9.5% | 819 |
| USCR@2011-02-01 |  | 0.061% | -9.2% | 1490 |
| CD@2004-01-02 | CAR | -0.057% | 8.7% | 2517 |
| LSCC@2004-01-02 | LSCC | 0.056% | -8.5% | 1933 |
| ROG@2004-01-02 | ROG | -0.055% | 8.3% | 2517 |
| OIS@2004-01-02 | OIS | 0.053% | -8.0% | 2075 |
| SGMO@2004-01-02 | SGMO | 0.051% | -7.7% | 1890 |
| MED@2004-01-02 | MED | -0.049% | 7.3% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.00460 | 134.8% | -0.6201% | 9.4% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00491 | 103.9% | -0.5103% | 7.7% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00509 | 92.7% | -0.4715% | 7.2% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | 0.00469 | 88.3% | 0.4140% | -6.3% |  |
| 2021-12-27 | BBIO@2019-06-27 | BBIO | -0.00439 | -72.0% | 0.3164% | -4.8% |  |
| 2021-01-22 | GME@2004-01-02 | GME | -0.00512 | 51.1% | -0.2613% | 4.0% |  |
| 2015-12-02 | ZFGN@2014-06-19 | ZFGN | -0.00429 | -60.6% | 0.2602% | -3.9% |  |
| 2021-04-29 | AAVL@2014-07-31 | ADVM | 0.00417 | -62.3% | -0.2597% | 3.9% |  |
| 2021-05-07 | CCXI@2012-02-08 | CCXI | -0.00393 | -61.9% | 0.2432% | -3.7% |  |
| 2016-07-21 | RLYP@2013-11-15 | RLYP | -0.00404 | 59.0% | -0.2384% | 3.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.11 | 0.19 | 0.09 |

## Trials

Trials in this window, every evaluation counted: **88,629**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
