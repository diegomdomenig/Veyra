# r2_fl78_lockup_predrift

FL78 lock-up pre-drift: -1 on the 10 sessions before an IPO lock-up expiry X (the pricing session plus the prospectus lock-up length, else 180 days), so the expiry day's return is the last earned; members only, from the row's known session; others 0, sessions with no live name NaN (members almost never have one: see the report).

Family FL, catalogue idea FL78; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.40** |
| Sharpe, gross, unsmoothed | 0.40 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.39 / 0.39 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.40 / 0.40 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 130% / 54% / 131% |
| rank IC (1 session ahead), mean | -0.0219 |
| IC information ratio, annualised | -6.94 |
| IC t-stat (Newey-West, 10 lags) | -3.10 |
| years with positive IC | 0% |
| share of names scored exactly 0 (sparse above 50%) | 100% |
| event IC (scored names only), mean / t-stat | n/a / n/a |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.08 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.40 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.38 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.38 |
| Sharpe, net, traded one session later | 0.26 |
| Sharpe, net of the cost model ($100M) | -0.12 |
| annual return, net of 5 bps | 0.19% |
| daily turnover | 0.1% |
| cost-model cost a year | 0.31% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.01% / 0.21% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 0% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 1.00.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.40 | 0.39 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.40 | 0.39 |
| residual Sharpe after momentum and reversal | 0.39 | 0.38 |
| Sharpe, gross, returns clipped at ±30% | 0.40 | 0.39 |
| rank IC x 100 | -2.19 | -1.62 |
| IC t-stat | -3.10 | -0.63 |
| P&L t-stat, gross, unsmoothed | 1.08 | 1.08 |
| Sharpe, gross, best-net half-life | 0.40 | 0.39 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.38 | 0.37 |
| best-net half-life | 0 | 0 |
| style R² | 0.01 | 0.01 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.40 | **0.39** | 0.00 | 0.00 | 0.00 |
| unsmoothed (h0) | 0.40 | 0.39 | 0.00 | 0.00 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | 0.01 | 0.01 | -0.00 | -0.01 | -0.02 | -0.00 | -0.02 | -0.03 | 0.05 | 0.00 | 0.01 | 0.02 | 0.02 | -0.03 | 0.01 | 0.40 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.38 | 0.40 | 0.19% | 0.01% | 0.1% |
| 2 | 0.02 | 0.04 | 0.01% | 0.01% | 0.1% |
| 5 | -0.01 | 0.00 | -0.01% | 0.01% | 0.1% |
| 10 | 0.12 | 0.13 | 0.21% | 0.01% | 0.1% |
| 20 | -0.03 | -0.02 | -0.06% | 0.02% | 0.1% |
| 40 | -0.41 | -0.40 | -1.35% | 0.02% | 0.2% |
| 60 | -0.39 | -0.37 | -1.34% | 0.03% | 0.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -2.19 | -3.13 | 1.81 | 0.19 | 1.45 | 3.12 | 3.03 | 5.89 | 3.75 | 6.19 | 2.88 | 2.32 | 3.63 | 2.15 | -0.07 | -2.53 | -2.79 | -5.57 | -7.27 | -6.33 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2014 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2015 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2016 | -2.19 | 1.27 | 1.20 | 1.27 | 1.20 | 1.27 | 1.20 |
| 2017 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2018 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2019 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2020 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2021 | nan | n/a | n/a | n/a | n/a | n/a | n/a |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.40

- Top 1% of name-days: 130% of the gross P&L (54% of the absolute contributions); top 10 names: 131%.
- Returns clipped at ±30%: gross Sharpe 0.40 (return a year 0.20% against 0.20%).
- Against the market: long side -0.01% a year (Sharpe -0.09), short side 0.21% (Sharpe 0.38; positive = its names lagged the market); long share -5%. Raw: long -0.09%, short 0.29%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 117% | 0.23% | 0.40 | 0.00 |
| mid | -14% | -0.03% | -0.21 | 0.00 |
| high | -3% | -0.01% | -0.22 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ETSY@2015-04-16 | ETSY | 0.265% | 133.5% | 6 |
| AFOP@2004-01-02 | AFOP | 0.005% | 2.6% | 6 |
| BLOX@2012-04-20 | BLOX | -0.003% | -1.5% | 6 |
| Z@2011-07-20 | Z | -0.003% | -1.5% | 6 |
| CWEI@2004-01-02 | CWEI | 0.003% | 1.4% | 6 |
| RECN@2004-01-02 | RECN | -0.002% | -1.2% | 6 |
| FLTX@2012-10-05 | FLTX | -0.002% | -1.1% | 6 |
| MKTO@2013-05-17 | MKTO | 0.002% | 1.0% | 6 |
| TRIP@2011-12-21 | TRIP | -0.002% | -0.9% | 6 |
| MMS@2004-01-02 | MMS | -0.002% | -0.9% | 6 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-04-05 | ETSY@2015-04-16 | ETSY | -0.36626 | -4.5% | 1.6400% | 82.7% |  |
| 2016-04-11 | ETSY@2015-04-16 | ETSY | -0.36605 | -2.5% | 0.9306% | 46.9% |  |
| 2016-04-06 | ETSY@2015-04-16 | ETSY | -0.36737 | 1.9% | -0.7065% | -35.6% |  |
| 2016-04-08 | ETSY@2015-04-16 | ETSY | -0.36503 | -1.4% | 0.5227% | 26.4% |  |
| 2016-04-07 | ETSY@2015-04-16 | ETSY | -0.36354 | -1.2% | 0.4287% | 21.6% |  |
| 2016-04-04 | ETSY@2015-04-16 | ETSY | -0.36646 | 0.5% | -0.1691% | -8.5% |  |
| 2016-04-08 | AFOP@2004-01-02 | AFOP | 0.00201 | 19.3% | 0.0389% | 2.0% |  |
| 2016-04-08 | SALE@2013-07-19 | SALE | 0.00213 | 13.5% | 0.0287% | 1.4% |  |
| 2016-04-08 | MKTO@2013-05-17 | MKTO | 0.00196 | 12.9% | 0.0252% | 1.3% |  |
| 2016-04-08 | RECN@2004-01-02 | RECN | 0.00184 | -9.7% | -0.0179% | -0.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.79 | 0.14 | -2.48 |

## Trials

Trials in this window, every evaluation counted: **68,826**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
