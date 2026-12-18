# r2_ea19_streak_break__fade15

EA19 reversed (overreaction to the break): the first miss after K >= 4 beats scores +min(K, 8)/8, the first beat after K >= 3 misses -min(K, 8)/8, from the release's known session, against 0 for the rest of the universe; held 15 sessions.

Family EA, catalogue idea EA19; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.37** |
| Sharpe, gross, unsmoothed | 0.25 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.49 / 0.42 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.39 / 0.32 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 111% / 44% / 28% |
| rank IC (1 session ahead), mean | -0.0065 |
| IC information ratio, annualised | -1.22 |
| IC t-stat (Newey-West, 10 lags) | -2.35 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 97% |
| event IC (scored names only), mean / t-stat | 0.0017 / 0.34 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.91 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.34 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.02 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.13 |
| Sharpe, net, traded one session later | 0.02 |
| Sharpe, net of the cost model ($100M) | -0.34 |
| annual return, net of 5 bps | 0.04% |
| daily turnover | 2.4% |
| cost-model cost a year | 0.90% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.15% / 0.41% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 31% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.37 | 0.27 |
| best-gross half-life | 2 | 60 |
| Sharpe, gross, unsmoothed | 0.25 | 0.16 |
| residual Sharpe after momentum and reversal | 0.49 | 0.40 |
| Sharpe, gross, returns clipped at ±30% | 0.39 | 0.33 |
| rank IC x 100 | -0.65 | -0.69 |
| IC t-stat | -2.35 | -2.85 |
| P&L t-stat, gross, unsmoothed | 0.91 | 0.63 |
| Sharpe, gross, best-net half-life | 0.34 | 0.27 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.02 | 0.01 |
| best-net half-life | 60 | 60 |
| style R² | 0.07 | 0.21 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.37 | **0.49** | -0.02 | -0.06 | 0.02 |
| unsmoothed (h0) | 0.25 | 0.42 | -0.01 | -0.10 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.04 | -0.14 | 0.02 | 0.01 | -0.03 | -0.13 | 0.02 | 0.05 | -0.04 | 0.03 | -0.02 | 0.12 | -0.03 | -0.03 | 0.07 | -0.03 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.39 | 0.25 | -0.72% | 1.12% | 8.9% |
| 2 | -0.13 | 0.37 | -0.24% | 0.83% | 6.6% |
| 5 | -0.15 | 0.31 | -0.28% | 0.75% | 5.9% |
| 10 | -0.11 | 0.35 | -0.21% | 0.73% | 5.8% |
| 20 | -0.11 | 0.29 | -0.23% | 0.65% | 5.1% |
| 40 | -0.08 | 0.24 | -0.13% | 0.32% | 2.6% |
| 60 | 0.02 | 0.34 | 0.04% | 0.30% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.65 | -0.47 | -0.76 | -0.66 | -0.59 | -0.57 | -0.40 | -0.48 | -0.51 | -0.62 | -0.47 | -0.32 | -0.11 | -0.23 | -0.02 | -0.20 | -0.13 | -0.05 | -0.12 | -0.21 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | 0.09 | -0.38 | -0.80 | -0.23 | -0.70 | 1.23 | 0.98 |
| 2014 | -0.51 | -0.29 | -1.02 | -0.92 | -1.80 | 0.50 | 0.10 |
| 2015 | 0.45 | 0.93 | 0.27 | 1.07 | 0.09 | 1.87 | 1.56 |
| 2016 | -0.85 | -0.57 | -1.24 | 0.12 | -0.70 | -0.59 | -0.92 |
| 2017 | -1.50 | 0.64 | 0.02 | 0.68 | -0.15 | 0.24 | -0.13 |
| 2018 | -0.60 | -0.56 | -1.25 | -0.75 | -1.62 | 0.67 | 0.34 |
| 2019 | -1.90 | 0.46 | -0.19 | -0.37 | -1.17 | 0.56 | 0.15 |
| 2020 | -0.12 | 1.66 | 1.35 | 1.14 | 0.75 | -0.04 | -0.35 |
| 2021 | -0.22 | -0.03 | -0.60 | 0.69 | -0.10 | -0.91 | -1.25 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.37

- Top 1% of name-days: 111% of the gross P&L (44% of the absolute contributions); top 10 names: 28%.
- Returns clipped at ±30%: gross Sharpe 0.39 (return a year 0.68% against 0.68%).
- Against the market: long side 0.76% a year (Sharpe 0.50), short side -0.07% (Sharpe -0.04; positive = its names lagged the market); long share 111%. Raw: long 2.95%, short -2.27%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 14% | 0.09% | 0.07 | 0.12 |
| mid | 140% | 0.95% | 0.74 | 0.12 |
| high | -54% | -0.37% | -0.43 | 0.12 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ASPS@2009-08-10 | ASPS | 0.097% | 14.3% | 795 |
| XENT@2014-07-24 | XENT | 0.090% | 13.2% | 712 |
| LXU@2004-01-02 | LXU | -0.089% | -13.1% | 514 |
| CXO@2007-08-03 | CXO | 0.085% | 12.5% | 816 |
| ESPR@2013-06-26 | ESPR | 0.085% | 12.5% | 770 |
| HOC@2004-01-02 | HFC | -0.079% | -11.6% | 921 |
| LPI@2011-12-15 | LPI | 0.076% | 11.2% | 638 |
| AGIO@2013-07-24 | AGIO | -0.073% | -10.8% | 815 |
| FOLD@2007-05-31 | FOLD | 0.066% | 9.7% | 792 |
| EXAS@2004-01-02 | EXAS | -0.065% | -9.6% | 921 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | PCR@2004-01-02 | TPC | -0.01777 | 65.2% | -1.1582% | -17.0% |  |
| 2020-03-18 | PCR@2004-01-02 | TPC | -0.01652 | 60.8% | -1.0048% | -14.8% |  |
| 2020-03-16 | GCA@2005-09-23 | EVRI | 0.01235 | -60.5% | -0.7476% | -11.0% |  |
| 2020-03-17 | PCR@2004-01-02 | TPC | -0.01618 | -45.4% | 0.7344% | 10.8% |  |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | 0.00977 | 74.1% | 0.7241% | 10.6% |  |
| 2020-03-20 | GCA@2005-09-23 | EVRI | 0.01484 | 45.3% | 0.6718% | 9.9% |  |
| 2020-03-24 | PBA@2012-04-02 | PBA | 0.01831 | 35.4% | 0.6484% | 9.5% |  |
| 2020-03-16 | XENT@2014-07-24 | XENT | -0.01570 | -40.1% | 0.6303% | 9.3% |  |
| 2020-03-24 | AGS@2018-01-26 | AGS | -0.01586 | 39.1% | -0.6206% | -9.1% |  |
| 2020-03-18 | AGS@2018-01-26 | AGS | -0.01440 | -41.3% | 0.5953% | 8.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.25

- Top 1% of name-days: 79% of the gross P&L (47% of the absolute contributions); top 10 names: -84%.
- Returns clipped at ±30%: gross Sharpe 0.32 (return a year 0.56% against 0.47%).
- Against the market: long side 0.46% a year (Sharpe 0.32), short side 0.03% (Sharpe 0.01; positive = its names lagged the market); long share 95%. Raw: long 1.74%, short -1.26%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 13% | 0.06% | 0.04 | 0.10 |
| mid | 148% | 0.70% | 0.54 | 0.11 |
| high | -60% | -0.28% | -0.33 | 0.10 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AGS@2018-01-26 | AGS | 0.181% | 38.2% | 97 |
| GCA@2005-09-23 | EVRI | -0.137% | -29.1% | 268 |
| CLHB@2004-01-02 | CLH | -0.136% | -28.8% | 783 |
| TOL@2004-01-02 | TOL | -0.136% | -28.8% | 783 |
| PBA@2012-04-02 | PBA | -0.133% | -28.2% | 676 |
| XENT@2014-07-24 | XENT | 0.130% | 27.6% | 608 |
| HOC@2004-01-02 | HFC | -0.107% | -22.7% | 783 |
| DAR@2004-01-02 | DAR | 0.106% | 22.4% | 783 |
| DK@2006-05-04 | DK | -0.082% | -17.4% | 783 |
| HEI@2004-01-02 | HEI | -0.080% | -16.9% | 783 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | PCR@2004-01-02 | TPC | -0.02002 | 65.2% | -1.3045% | -27.6% |  |
| 2020-03-18 | PCR@2004-01-02 | TPC | -0.01836 | 60.8% | -1.1165% | -23.7% |  |
| 2020-03-16 | GCA@2005-09-23 | EVRI | 0.01414 | -60.5% | -0.8563% | -18.2% |  |
| 2020-03-13 | REGI@2012-01-19 | REGI | -0.01779 | 46.8% | -0.8333% | -17.7% |  |
| 2020-03-17 | PCR@2004-01-02 | TPC | -0.01834 | -45.4% | 0.8326% | 17.6% |  |
| 2020-03-16 | XENT@2014-07-24 | XENT | -0.01775 | -40.1% | 0.7123% | 15.1% |  |
| 2020-03-18 | AGS@2018-01-26 | AGS | -0.01654 | -41.3% | 0.6838% | 14.5% |  |
| 2020-03-16 | PCR@2004-01-02 | TPC | -0.01744 | -36.0% | 0.6282% | 13.3% |  |
| 2020-03-18 | CLHB@2004-01-02 | CLH | 0.01872 | -33.5% | -0.6276% | -13.3% |  |
| 2013-08-21 | INCY@2004-01-02 | INCY | 0.01868 | 33.5% | 0.6254% | 13.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.41 | -0.43 | -0.99 |

## Trials

Trials in this window, every evaluation counted: **50,682**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
