# r2_in61_gift_family_transfer__large

IN61: stock moved to the family when it is cheap. Family transfer: a code G disposal by an officer or director (person) whose own nature names a GRAT or annuity, or with a G acquisition by the same owner in an indirect account named as a trust, GRAT, annuity, family member, LLC or partnership dated within 3 calendar days (counted from the later K of the pair); per owner and known session, worth >= $500,000 at the trade's close or >= 5% of the owner's stake; x = 1 per owner, score DEC(x, H) from the event's K, H = 120; traded in the more liquid half of the universe only (63-session dollar volume through t-1).

Family IN, catalogue idea IN61; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.52** |
| Sharpe, gross, unsmoothed | 0.34 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.39 / 0.23 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.57 / 0.40 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 352% / 24% / 226% |
| rank IC (1 session ahead), mean | -0.0055 |
| IC information ratio, annualised | -1.04 |
| IC t-stat (Newey-West, 10 lags) | -3.47 |
| years with positive IC | 10% |
| share of names scored exactly 0 (sparse above 50%) | 94% |
| event IC (scored names only), mean / t-stat | -0.0018 / -0.57 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.13 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.52 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.21 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.21 |
| Sharpe, net, traded one session later | 0.19 |
| Sharpe, net of the cost model ($100M) | 0.15 |
| annual return, net of 5 bps | 0.34% |
| daily turnover | 2.0% |
| cost-model cost a year | 0.35% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.25% / -0.40% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.82.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.52 | 0.54 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.34 | 0.34 |
| residual Sharpe after momentum and reversal | 0.39 | 0.59 |
| Sharpe, gross, returns clipped at ±30% | 0.57 | 0.62 |
| rank IC x 100 | -0.55 | -0.35 |
| IC t-stat | -3.47 | -2.45 |
| P&L t-stat, gross, unsmoothed | 1.13 | 1.07 |
| Sharpe, gross, best-net half-life | 0.52 | 0.54 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.21 | 0.31 |
| best-net half-life | 60 | 60 |
| style R² | 0.07 | 0.32 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.52 | **0.39** | 0.08 | 0.03 | 0.05 |
| unsmoothed (h0) | 0.34 | 0.23 | 0.07 | 0.03 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.00 | -0.03 | 0.04 | 0.02 | -0.02 | 0.04 | 0.20 | -0.05 | 0.14 | 0.07 | -0.12 | -0.10 | -0.08 | -0.03 | 0.14 | 0.07 | 0.02 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.09 | 0.34 | -0.18% | 0.58% | 4.6% |
| 2 | -0.02 | 0.34 | -0.03% | 0.43% | 3.4% |
| 5 | 0.03 | 0.36 | 0.05% | 0.38% | 3.0% |
| 10 | 0.05 | 0.37 | 0.10% | 0.34% | 2.7% |
| 20 | 0.11 | 0.42 | 0.19% | 0.30% | 2.4% |
| 40 | 0.18 | 0.49 | 0.30% | 0.27% | 2.2% |
| 60 | 0.21 | 0.52 | 0.34% | 0.25% | 2.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.55 | -0.54 | -0.54 | -0.55 | -0.54 | -0.55 | -0.55 | -0.54 | -0.54 | -0.53 | -0.55 | -0.55 | -0.55 | -0.56 | -0.57 | -0.58 | -0.58 | -0.59 | -0.59 | -0.59 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.59 | -0.12 | -0.46 | 0.09 | -0.45 | -0.12 | -0.46 |
| 2013 | -0.04 | -0.56 | -0.95 | -0.41 | -0.87 | -0.56 | -0.95 |
| 2014 | -1.65 | 0.46 | 0.08 | 0.75 | 0.23 | 0.46 | 0.08 |
| 2015 | -0.74 | -0.13 | -0.45 | 0.19 | -0.24 | -0.13 | -0.45 |
| 2016 | 0.37 | 0.51 | 0.20 | 0.50 | 0.06 | 0.51 | 0.20 |
| 2017 | -0.78 | -0.14 | -0.48 | -0.73 | -1.20 | -0.14 | -0.48 |
| 2018 | -0.04 | 0.99 | 0.66 | 0.64 | 0.18 | 0.99 | 0.66 |
| 2019 | -0.99 | 0.25 | -0.06 | -0.36 | -0.76 | 0.25 | -0.06 |
| 2020 | -0.73 | 2.15 | 1.91 | 1.98 | 1.65 | 2.15 | 1.91 |
| 2021 | -0.28 | 0.41 | 0.14 | 0.03 | -0.40 | 0.41 | 0.14 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.52

- Top 1% of name-days: 352% of the gross P&L (24% of the absolute contributions); top 10 names: 226%.
- Returns clipped at ±30%: gross Sharpe 0.57 (return a year 0.92% against 0.85%).
- Against the market: long side 1.25% a year (Sharpe 0.45), short side -0.40% (Sharpe -0.18; positive = its names lagged the market); long share 147%. Raw: long 9.11%, short -8.26%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 9% | 0.08% | 0.58 | 0.01 |
| mid | -16% | -0.13% | -0.14 | 0.24 |
| high | 107% | 0.91% | 0.57 | 0.76 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ENPH@2012-03-30 | ENPH | 0.268% | 31.6% | 653 |
| NVDA@2004-01-02 | NVDA | 0.252% | 29.6% | 2517 |
| TWLO@2016-06-23 | TWLO | 0.216% | 25.5% | 1132 |
| FB@2012-05-18 | FB | 0.214% | 25.2% | 2161 |
| W@2014-10-02 | W | 0.212% | 24.9% | 1573 |
| TSS@2004-01-02 |  | 0.181% | 21.4% | 1949 |
| WHR@2004-01-02 | WHR | 0.163% | 19.2% | 2517 |
| ORLY@2004-01-02 | ORLY | 0.159% | 18.8% | 2517 |
| AMZN@2004-01-02 | AMZN | 0.130% | 15.3% | 2517 |
| IDXX@2004-01-02 | IDXX | 0.124% | 14.6% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-01-07 | LOXO@2014-08-01 | LOXO | 0.00781 | 66.3% | 0.5181% | 6.1% |  |
| 2020-03-24 | W@2014-10-02 | W | 0.01079 | 42.8% | 0.4624% | 5.5% |  |
| 2020-02-19 | ENPH@2012-03-30 | ENPH | 0.01043 | 42.4% | 0.4425% | 5.2% |  |
| 2020-05-07 | TWLO@2016-06-23 | TWLO | 0.01017 | 39.6% | 0.4028% | 4.7% |  |
| 2020-04-06 | W@2014-10-02 | W | 0.00916 | 41.2% | 0.3775% | 4.5% |  |
| 2020-03-02 | FTSV@2018-06-28 | FTSV | 0.00607 | 61.9% | 0.3757% | 4.4% |  |
| 2014-11-07 | SLXP@2004-01-02 | SLXP | 0.00983 | -34.0% | -0.3340% | -3.9% |  |
| 2020-03-12 | W@2014-10-02 | W | 0.01151 | -26.7% | -0.3070% | -3.6% |  |
| 2012-07-18 | MVSN@2004-01-02 | ROVI | 0.00697 | -43.3% | -0.3019% | -3.6% |  |
| 2013-10-09 | ARIA@2004-01-02 | ARIA | 0.00441 | -66.0% | -0.2912% | -3.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.34

- Top 1% of name-days: 439% of the gross P&L (26% of the absolute contributions); top 10 names: 263%.
- Returns clipped at ±30%: gross Sharpe 0.40 (return a year 0.74% against 0.65%).
- Against the market: long side 1.12% a year (Sharpe 0.37), short side -0.46% (Sharpe -0.20; positive = its names lagged the market); long share 170%. Raw: long 8.97%, short -8.32%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 0% | 0.00% | n/a | 0.00 |
| mid | 19% | 0.12% | 0.11 | 0.23 |
| high | 81% | 0.53% | 0.29 | 0.77 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TWLO@2016-06-23 | TWLO | 0.273% | 41.8% | 1132 |
| NVDA@2004-01-02 | NVDA | 0.229% | 35.2% | 2517 |
| FB@2012-05-18 | FB | 0.225% | 34.5% | 2161 |
| ENPH@2012-03-30 | ENPH | 0.161% | 24.7% | 653 |
| ANET@2014-06-06 | ANET | 0.155% | 23.8% | 1659 |
| AMZN@2004-01-02 | AMZN | 0.147% | 22.5% | 2517 |
| ORLY@2004-01-02 | ORLY | 0.146% | 22.4% | 2517 |
| TSS@2004-01-02 |  | 0.145% | 22.2% | 1920 |
| PANL@2004-01-02 | OLED | 0.121% | 18.5% | 2083 |
| CEY@2004-01-02 | FIS | 0.117% | 18.0% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-10-09 | ARIA@2004-01-02 | ARIA | 0.01038 | -66.0% | -0.6848% | -10.5% |  |
| 2020-03-02 | FTSV@2018-06-28 | FTSV | 0.00925 | 61.9% | 0.5725% | 8.8% |  |
| 2013-10-31 | ARIA@2004-01-02 | ARIA | 0.01116 | -44.4% | -0.4960% | -7.6% |  |
| 2014-11-07 | SLXP@2004-01-02 | SLXP | 0.01406 | -34.0% | -0.4777% | -7.3% |  |
| 2016-11-03 | FIT@2015-06-18 | FIT | 0.01357 | -33.6% | -0.4556% | -7.0% |  |
| 2013-10-18 | ARIA@2004-01-02 | ARIA | 0.01020 | -40.7% | -0.4146% | -6.4% |  |
| 2015-11-17 | FTK@2005-07-27 | FTK | 0.02149 | 18.0% | 0.3864% | 5.9% |  |
| 2019-10-30 | ENPH@2012-03-30 | ENPH | 0.01440 | -25.5% | -0.3676% | -5.6% |  |
| 2012-08-07 | BSFT@2010-06-16 | BSFT | 0.01023 | 34.2% | 0.3503% | 5.4% |  |
| 2020-05-07 | TWLO@2016-06-23 | TWLO | 0.00880 | 39.6% | 0.3486% | 5.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| nan | -0.40 | -0.61 |

## Trials

Trials in this window, every evaluation counted: **85,318**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
