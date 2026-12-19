# r2_in61_gift_family_transfer__wide_prompt

IN61: stock moved to the family when it is cheap. Family transfer: a code G disposal by an officer or director (person) whose own nature names a GRAT or annuity, or with a G acquisition by the same owner in an indirect account of any nature but a charity's (the stock stays in the insider's reported holdings) dated within 3 calendar days (counted from the later K of the pair); per owner and known session, worth >= $500,000 at the trade's close or >= 5% of the owner's stake; x = 1 per owner, score DEC(x, H) from the event's K, H = 120; only events whose earliest trade date is at most 5 sessions before E (prompt reports).

Family IN, catalogue idea IN61; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.79** |
| Sharpe, gross, unsmoothed | 0.79 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.75 / 0.75 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.83 / 0.83 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 288% / 29% / 81% |
| rank IC (1 session ahead), mean | -0.0061 |
| IC information ratio, annualised | -1.11 |
| IC t-stat (Newey-West, 10 lags) | -3.60 |
| years with positive IC | 10% |
| share of names scored exactly 0 (sparse above 50%) | 96% |
| event IC (scored names only), mean / t-stat | -0.0043 / -1.42 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.56 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.79 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.36 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.36 |
| Sharpe, net, traded one session later | 0.26 |
| Sharpe, net of the cost model ($100M) | -0.09 |
| annual return, net of 5 bps | 0.62% |
| daily turnover | 3.8% |
| cost-model cost a year | 1.25% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.32% / 0.04% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.83.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.79 | 0.55 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.79 | 0.55 |
| residual Sharpe after momentum and reversal | 0.75 | 0.64 |
| Sharpe, gross, returns clipped at ±30% | 0.83 | 0.62 |
| rank IC x 100 | -0.61 | -0.20 |
| IC t-stat | -3.60 | -1.78 |
| P&L t-stat, gross, unsmoothed | 2.56 | 1.74 |
| Sharpe, gross, best-net half-life | 0.79 | 0.55 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.36 | 0.24 |
| best-net half-life | 0 | 0 |
| style R² | 0.04 | 0.32 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.79 | **0.75** | 0.05 | -0.01 | 0.02 |
| unsmoothed (h0) | 0.79 | 0.75 | 0.05 | -0.01 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.05 | 0.02 | -0.03 | 0.05 | -0.04 | 0.13 | 0.01 | 0.11 | -0.00 | -0.13 | -0.06 | -0.10 | -0.04 | 0.10 | 0.04 | 0.34 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.36 | 0.79 | 0.62% | 0.48% | 3.8% |
| 2 | 0.32 | 0.69 | 0.54% | 0.38% | 3.0% |
| 5 | 0.29 | 0.64 | 0.49% | 0.34% | 2.7% |
| 10 | 0.25 | 0.58 | 0.42% | 0.32% | 2.5% |
| 20 | 0.19 | 0.52 | 0.32% | 0.29% | 2.3% |
| 40 | 0.18 | 0.50 | 0.29% | 0.27% | 2.1% |
| 60 | 0.20 | 0.52 | 0.32% | 0.25% | 2.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.61 | -0.62 | -0.65 | -0.66 | -0.65 | -0.64 | -0.65 | -0.64 | -0.62 | -0.61 | -0.62 | -0.61 | -0.63 | -0.64 | -0.66 | -0.68 | -0.68 | -0.70 | -0.70 | -0.72 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.63 | 0.98 | 0.47 | 0.98 | 0.47 | 0.98 | 0.47 |
| 2013 | -0.48 | -0.99 | -1.47 | -0.99 | -1.47 | -0.99 | -1.47 |
| 2014 | -0.97 | 2.05 | 1.57 | 2.05 | 1.57 | 2.05 | 1.57 |
| 2015 | -0.64 | -0.65 | -1.06 | -0.65 | -1.06 | -0.65 | -1.06 |
| 2016 | 0.20 | -0.56 | -0.95 | -0.56 | -0.95 | -0.56 | -0.95 |
| 2017 | -0.77 | 0.69 | 0.24 | 0.69 | 0.24 | 0.69 | 0.24 |
| 2018 | -0.44 | 1.39 | 1.01 | 1.39 | 1.01 | 1.39 | 1.01 |
| 2019 | -1.06 | 1.03 | 0.59 | 1.03 | 0.59 | 1.03 | 0.59 |
| 2020 | -0.78 | 2.41 | 2.02 | 2.41 | 2.02 | 2.41 | 2.02 |
| 2021 | -0.57 | 1.25 | 0.83 | 1.25 | 0.83 | 1.25 | 0.83 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.79

- Top 1% of name-days: 288% of the gross P&L (29% of the absolute contributions); top 10 names: 81%.
- Returns clipped at ±30%: gross Sharpe 0.83 (return a year 1.37% against 1.35%).
- Against the market: long side 1.32% a year (Sharpe 0.61), short side 0.04% (Sharpe 0.03; positive = its names lagged the market); long share 97%. Raw: long 9.17%, short -7.82%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 41% | 0.55% | 0.54 | 0.22 |
| mid | 11% | 0.15% | 0.13 | 0.29 |
| high | 48% | 0.64% | 0.51 | 0.49 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TWLO@2016-06-23 | TWLO | 0.163% | 12.1% | 1133 |
| ACAD@2004-05-27 | ACAD | 0.128% | 9.5% | 2245 |
| XLNX@2004-01-02 | XLNX | 0.109% | 8.1% | 2517 |
| AMZN@2004-01-02 | AMZN | 0.108% | 8.1% | 2517 |
| SCSS@2004-01-02 | SNBR | 0.107% | 7.9% | 2517 |
| TTWO@2004-01-02 | TTWO | 0.107% | 7.9% | 2517 |
| IDXX@2004-01-02 | IDXX | 0.099% | 7.4% | 2517 |
| ATVI@2004-01-02 | ATVI | 0.097% | 7.2% | 2517 |
| NEWR@2014-12-12 | NEWR | 0.088% | 6.5% | 1532 |
| CEY@2004-01-02 | FIS | 0.088% | 6.5% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-01-29 | TMSTw@2014-06-19 | TMST | 0.00735 | 75.0% | 0.5510% | 4.1% |  |
| 2013-10-09 | ARIA@2004-01-02 | ARIA | 0.00701 | -66.0% | -0.4626% | -3.4% |  |
| 2019-09-16 | SEMG@2010-11-11 | SEMG | 0.00694 | 60.5% | 0.4200% | 3.1% |  |
| 2018-11-12 | APTI@2016-09-23 | APTI | 0.00778 | 51.5% | 0.4006% | 3.0% |  |
| 2019-10-15 | RETA@2016-05-26 | RETA | 0.00701 | 57.0% | 0.3995% | 3.0% |  |
| 2018-09-20 | CRBP@2015-04-16 | CRBP | 0.00663 | 53.6% | 0.3558% | 2.6% |  |
| 2015-11-06 | MW@2004-01-02 | MW | 0.00813 | -43.4% | -0.3526% | -2.6% |  |
| 2017-04-04 | GNCMA@2004-01-02 | GNCMA | 0.00541 | 62.4% | 0.3378% | 2.5% |  |
| 2013-10-31 | ARIA@2004-01-02 | ARIA | 0.00739 | -44.4% | -0.3283% | -2.4% |  |
| 2019-06-06 | HOME@2016-08-04 | HOME | 0.00573 | -57.2% | -0.3276% | -2.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.65 | -0.50 | -0.42 |

## Trials

Trials in this window, every evaluation counted: **85,549**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
