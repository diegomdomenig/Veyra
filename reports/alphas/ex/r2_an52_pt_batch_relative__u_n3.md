# r2_an52_pt_batch_relative__u_n3

As u with batches of at least 3 companies.

Family AN, catalogue idea AN52; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.70** |
| Sharpe, gross, unsmoothed | 0.70 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.58 / 0.58 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.71 / 0.71 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 48% / 16% / 16% |
| rank IC (1 session ahead), mean | 0.0010 |
| IC information ratio, annualised | 0.74 |
| IC t-stat (Newey-West, 10 lags) | 2.26 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0024 / 2.04 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.08 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.70 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.19 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.19 |
| Sharpe, net, traded one session later | 0.01 |
| Sharpe, net of the cost model ($100M) | -0.71 |
| annual return, net of 5 bps | 0.65% |
| daily turnover | 11.8% |
| cost-model cost a year | 4.56% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.30% / 1.09% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.46.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.70 | 0.81 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.70 | 0.81 |
| residual Sharpe after momentum and reversal | 0.58 | 0.69 |
| Sharpe, gross, returns clipped at ±30% | 0.71 | 0.83 |
| rank IC x 100 | 0.10 | 0.09 |
| IC t-stat | 2.26 | 2.01 |
| P&L t-stat, gross, unsmoothed | 2.08 | 2.43 |
| Sharpe, gross, best-net half-life | 0.70 | 0.69 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.19 | 0.42 |
| best-net half-life | 0 | 60 |
| style R² | 0.04 | 0.31 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.70 | **0.58** | 0.02 | 0.14 | 0.02 |
| unsmoothed (h0) | 0.70 | 0.58 | 0.02 | 0.14 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.05 | 0.04 | 0.04 | -0.06 | 0.06 | 0.07 | 0.02 | -0.17 | 0.03 | -0.05 | -0.06 | 0.01 | -0.03 | -0.01 | 0.04 | 0.04 | -0.02 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.19 | 0.70 | 0.65% | 1.49% | 11.8% |
| 2 | 0.07 | 0.50 | 0.22% | 1.12% | 8.9% |
| 5 | -0.04 | 0.36 | -0.12% | 0.91% | 7.2% |
| 10 | -0.08 | 0.30 | -0.21% | 0.73% | 5.8% |
| 20 | -0.03 | 0.34 | -0.07% | 0.56% | 4.4% |
| 40 | 0.04 | 0.39 | 0.08% | 0.42% | 3.4% |
| 60 | 0.05 | 0.38 | 0.09% | 0.37% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.10 | 0.09 | 0.07 | 0.08 | 0.06 | 0.06 | 0.05 | 0.04 | 0.04 | 0.06 | 0.06 | 0.06 | 0.06 | 0.07 | 0.07 | 0.06 | 0.06 | 0.06 | 0.08 | 0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.13 | -0.54 | -1.18 | -0.54 | -1.18 | -0.54 | -1.18 |
| 2013 | -0.15 | -1.05 | -1.90 | -1.05 | -1.90 | -1.05 | -1.90 |
| 2014 | 0.16 | 0.41 | -0.25 | 0.41 | -0.25 | 0.41 | -0.25 |
| 2015 | 0.12 | 1.26 | 0.82 | 1.26 | 0.82 | 1.26 | 0.82 |
| 2016 | 0.08 | 0.46 | -0.02 | 0.46 | -0.02 | 0.46 | -0.02 |
| 2017 | 0.14 | 1.24 | 0.96 | 1.24 | 0.96 | 1.24 | 0.96 |
| 2018 | -0.33 | -1.15 | -1.94 | -1.15 | -1.94 | -1.15 | -1.94 |
| 2019 | 0.25 | 1.67 | 1.00 | 1.67 | 1.00 | 1.67 | 1.00 |
| 2020 | 0.39 | 1.65 | 1.11 | 1.65 | 1.11 | 1.65 | 1.11 |
| 2021 | 0.17 | 2.14 | 1.39 | 2.14 | 1.39 | 2.14 | 1.39 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.70

- Top 1% of name-days: 48% of the gross P&L (16% of the absolute contributions); top 10 names: 16%.
- Returns clipped at ±30%: gross Sharpe 0.71 (return a year 2.03% against 2.39%).
- Against the market: long side 1.30% a year (Sharpe 0.37), short side 1.09% (Sharpe 0.36; positive = its names lagged the market); long share 54%. Raw: long 9.18%, short -6.79%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 55% | 1.31% | 0.63 | 0.10 |
| mid | 43% | 1.03% | 0.54 | 0.27 |
| high | 2% | 0.05% | 0.02 | 0.63 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| INSM@2004-01-02 | INSM | 0.609% | 25.5% | 361 |
| WLL@2004-01-02 | WLL | -0.306% | -12.8% | 1176 |
| VRX@2004-01-02 | BHC | 0.218% | 9.1% | 694 |
| BLUE@2013-06-19 | BLUE | -0.193% | -8.1% | 760 |
| LPI@2011-12-15 | LPI | 0.178% | 7.5% | 600 |
| RIG@2004-01-02 | RIG | 0.152% | 6.4% | 817 |
| KMRT@2004-01-02 | SHLD | -0.147% | -6.1% | 42 |
| HPQ@2004-01-02 | HPQ | 0.141% | 5.9% | 932 |
| CLR@2007-05-15 | CLR | -0.141% | -5.9% | 1657 |
| AMLN@2004-01-02 | AMLN | -0.138% | -5.8% | 81 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.04314 | 119.6% | 5.1603% | 21.6% |  |
| 2015-11-02 | HPQ@2004-01-02 | HPQ | -0.02771 | -48.7% | 1.3496% | 5.7% |  |
| 2015-12-07 | BLUE@2013-06-19 | BLUE | 0.02865 | -37.5% | -1.0758% | -4.5% |  |
| 2012-02-23 | VVUS@2004-01-02 | VVUS | -0.01320 | 77.5% | -1.0238% | -4.3% |  |
| 2016-06-07 | LDRH@2013-10-09 | LDRH | 0.01393 | 63.8% | 0.8891% | 3.7% |  |
| 2012-03-28 | AMLN@2004-01-02 | AMLN | -0.01461 | 54.5% | -0.7956% | -3.3% |  |
| 2015-10-23 | HZNP@2011-07-28 | HZNP | 0.02514 | 30.0% | 0.7550% | 3.2% |  |
| 2017-05-02 | THC@2004-01-02 | THC | 0.03500 | 21.6% | 0.7546% | 3.2% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | 0.00888 | 84.4% | 0.7493% | 3.1% |  |
| 2015-11-06 | HZNP@2011-07-28 | HZNP | 0.02971 | 21.7% | 0.6438% | 2.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.15 | 0.14 | 0.05 |

## Trials

Trials in this window, every evaluation counted: **93,207**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
