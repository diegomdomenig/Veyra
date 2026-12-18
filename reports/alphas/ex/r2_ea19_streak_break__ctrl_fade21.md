# r2_ea19_streak_break__ctrl_fade21

EA19 control for __fade21: a same-sized miss / beat without a streak (misses after fewer than 4 beats, beats after fewer than 3 misses) scored -BEAT x min(|SZ|, 3); held 21 sessions, against 0 for the rest of the universe.

Family EA, catalogue idea EA19; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.72** |
| Sharpe, gross, unsmoothed | 0.69 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.76 / 0.70 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.68 / 0.64 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -32% / 20% / -21% |
| rank IC (1 session ahead), mean | 0.0041 |
| IC information ratio, annualised | 1.16 |
| IC t-stat (Newey-West, 10 lags) | 3.25 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 74% |
| event IC (scored names only), mean / t-stat | -0.0029 / -1.65 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.79 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.72 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.55 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.55 |
| Sharpe, net, traded one session later | -0.60 |
| Sharpe, net of the cost model ($100M) | -2.36 |
| annual return, net of 5 bps | -0.84% |
| daily turnover | 13.4% |
| cost-model cost a year | 4.42% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.06% / 0.06% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 96% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.72 | 0.41 |
| best-gross half-life | 2 | 0 |
| Sharpe, gross, unsmoothed | 0.69 | 0.41 |
| residual Sharpe after momentum and reversal | 0.76 | 0.35 |
| Sharpe, gross, returns clipped at ±30% | 0.68 | 0.33 |
| rank IC x 100 | 0.41 | 0.05 |
| IC t-stat | 3.25 | 0.39 |
| P&L t-stat, gross, unsmoothed | 1.79 | 1.08 |
| Sharpe, gross, best-net half-life | 0.72 | 0.41 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.55 | -0.58 |
| best-net half-life | 2 | 2 |
| style R² | 0.11 | 0.30 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.72 | **0.76** | -0.08 | 0.04 | 0.07 |
| unsmoothed (h0) | 0.69 | 0.70 | -0.08 | 0.05 | 0.06 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.15 | 0.21 | 0.12 | -0.05 | 0.00 | 0.11 | -0.18 | -0.09 | -0.01 | -0.19 | 0.08 | 0.11 | -0.00 | -0.02 | -0.06 | 0.11 | -0.59 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.95 | 0.69 | -1.58% | 2.49% | 19.8% |
| 2 | -0.55 | 0.72 | -0.84% | 1.69% | 13.4% |
| 5 | -0.63 | 0.44 | -0.87% | 1.25% | 9.9% |
| 10 | -0.75 | 0.12 | -0.97% | 0.89% | 7.0% |
| 20 | -0.80 | -0.14 | -1.06% | 0.63% | 5.0% |
| 40 | -0.86 | -0.36 | -1.24% | 0.48% | 3.8% |
| 60 | -0.92 | -0.47 | -1.38% | 0.42% | 3.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.41 | 0.40 | 0.39 | 0.38 | 0.37 | 0.39 | 0.38 | 0.39 | 0.42 | 0.39 | 0.38 | 0.33 | 0.39 | 0.36 | 0.34 | 0.31 | 0.27 | 0.28 | 0.29 | 0.28 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.49 | 1.71 | 0.77 | 1.46 | 0.26 | 1.71 | 0.77 |
| 2013 | -0.14 | -0.98 | -2.79 | -2.30 | -4.61 | -0.98 | -2.79 |
| 2014 | -0.04 | 0.58 | -1.15 | -0.16 | -2.41 | 0.58 | -1.15 |
| 2015 | 0.11 | -0.69 | -2.10 | -1.82 | -3.74 | -0.69 | -2.10 |
| 2016 | 0.60 | 3.81 | 2.34 | 3.65 | 1.80 | 3.81 | 2.34 |
| 2017 | 0.65 | 0.69 | -0.74 | 1.18 | -0.49 | 0.69 | -0.74 |
| 2018 | 0.33 | -0.17 | -1.60 | 0.14 | -1.75 | -0.17 | -1.60 |
| 2019 | 0.99 | 3.23 | 1.70 | 3.10 | 1.03 | 3.23 | 1.70 |
| 2020 | 1.23 | 2.85 | 1.96 | 3.95 | 2.79 | 2.85 | 1.96 |
| 2021 | -0.08 | -3.41 | -4.50 | -3.26 | -4.67 | -3.41 | -4.50 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.72

- Top 1% of name-days: -32% of the gross P&L (20% of the absolute contributions); top 10 names: -21%.
- Returns clipped at ±30%: gross Sharpe 0.68 (return a year 0.99% against 1.09%).
- Against the market: long side 1.06% a year (Sharpe 0.76), short side 0.06% (Sharpe 0.04; positive = its names lagged the market); long share 95%. Raw: long 8.73%, short -7.64%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 71% | 0.78% | 0.80 | 0.30 |
| mid | 38% | 0.42% | 0.45 | 0.31 |
| high | -10% | -0.11% | -0.12 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.142% | -13.0% | 2176 |
| STRP@2013-08-01 |  | 0.106% | 9.7% | 565 |
| MW@2004-01-02 | TLRD | 0.072% | 6.6% | 1839 |
| COUP@2016-10-06 | COUP | -0.062% | -5.7% | 1070 |
| ADBE@2004-01-02 | ADBE | -0.058% | -5.3% | 2408 |
| WOR@2004-01-02 | WOR | -0.056% | -5.1% | 2408 |
| RH@2012-11-02 | RH | 0.056% | 5.1% | 2055 |
| ACN@2004-01-02 | ACN | -0.051% | -4.6% | 2408 |
| DOMO@2018-06-29 | DOMO | -0.046% | -4.3% | 632 |
| FRAN@2011-07-22 | FRAN | -0.046% | -4.2% | 1424 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00533 | 151.2% | 0.8064% | 7.4% |  |
| 2016-12-20 | FRED@2004-01-02 | FRED | 0.00529 | 81.1% | 0.4291% | 3.9% |  |
| 2013-04-11 | ACAD@2004-05-27 | ACAD | 0.00492 | 64.4% | 0.3167% | 2.9% |  |
| 2017-01-12 | STRP@2013-08-01 | STRP | 0.01016 | 30.9% | 0.3143% | 2.9% |  |
| 2012-06-08 | NAV@2004-01-02 | NAV | 0.01681 | 17.6% | 0.2963% | 2.7% |  |
| 2013-10-09 | MW@2004-01-02 | MW | 0.00941 | 27.8% | 0.2613% | 2.4% |  |
| 2015-01-14 | RIMM@2004-01-02 | BBRY | -0.00853 | 29.7% | -0.2533% | -2.3% |  |
| 2021-01-27 | BBBY@2004-01-02 | BBBY | 0.00474 | 43.4% | 0.2059% | 1.9% |  |
| 2019-07-10 | SGH@2017-05-24 | SGH | 0.00788 | 24.8% | 0.1956% | 1.8% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00132 | 146.0% | -0.1932% | -1.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.69

- Top 1% of name-days: -41% of the gross P&L (22% of the absolute contributions); top 10 names: -8%.
- Returns clipped at ±30%: gross Sharpe 0.64 (return a year 1.03% against 1.16%).
- Against the market: long side 0.94% a year (Sharpe 0.62), short side 0.25% (Sharpe 0.14; positive = its names lagged the market); long share 79%. Raw: long 8.61%, short -7.45%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 85% | 0.99% | 0.93 | 0.30 |
| mid | 35% | 0.40% | 0.41 | 0.31 |
| high | -20% | -0.23% | -0.24 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STRP@2013-08-01 |  | 0.147% | 12.7% | 565 |
| GME@2004-01-02 | GME | -0.120% | -10.4% | 2176 |
| WOR@2004-01-02 | WOR | -0.093% | -8.1% | 2408 |
| MW@2004-01-02 | TLRD | 0.078% | 6.8% | 1839 |
| COUP@2016-10-06 | COUP | -0.069% | -6.0% | 1070 |
| RH@2012-11-02 | RH | 0.061% | 5.3% | 2055 |
| AZZ@2004-01-02 | AZZ | 0.059% | 5.1% | 2408 |
| UNFI@2004-01-02 | UNFI | -0.059% | -5.1% | 2408 |
| ACN@2004-01-02 | ACN | -0.051% | -4.4% | 2408 |
| MDB@2017-10-19 | MDB | -0.051% | -4.4% | 796 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00671 | 151.2% | 1.0143% | 8.8% |  |
| 2016-12-20 | FRED@2004-01-02 | FRED | 0.00594 | 81.1% | 0.4816% | 4.2% |  |
| 2017-01-12 | STRP@2013-08-01 | STRP | 0.01284 | 30.9% | 0.3974% | 3.4% |  |
| 2013-04-11 | ACAD@2004-05-27 | ACAD | 0.00548 | 64.4% | 0.3526% | 3.1% |  |
| 2012-06-08 | NAV@2004-01-02 | NAV | 0.01681 | 17.6% | 0.2963% | 2.6% |  |
| 2013-10-09 | MW@2004-01-02 | MW | 0.01009 | 27.8% | 0.2804% | 2.4% |  |
| 2015-01-14 | RIMM@2004-01-02 | BBRY | -0.00909 | 29.7% | -0.2700% | -2.3% |  |
| 2019-07-10 | SGH@2017-05-24 | SGH | 0.01010 | 24.8% | 0.2506% | 2.2% |  |
| 2019-01-14 | MW@2004-01-02 | TLRD | -0.01178 | -17.8% | 0.2094% | 1.8% |  |
| 2020-09-09 | ITCI@2014-01-31 | ITCI | 0.00277 | 72.9% | 0.2020% | 1.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.57 | 0.32 | 0.04 |

## Trials

Trials in this window, every evaluation counted: **51,046**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
