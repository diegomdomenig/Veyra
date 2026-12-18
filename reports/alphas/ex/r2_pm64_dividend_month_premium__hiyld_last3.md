# r2_pm64_dividend_month_premium__hiyld_last3

Top-third yield payers, last 3 sessions before the predicted ex-date only.

Family PM, catalogue idea PM64; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.53** |
| Sharpe, gross, unsmoothed | 0.53 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.35 / 0.35 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.54 / 0.54 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 55% / 22% / -33% |
| rank IC (1 session ahead), mean | 0.0017 |
| IC information ratio, annualised | 0.47 |
| IC t-stat (Newey-West, 10 lags) | 1.61 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 84% |
| event IC (scored names only), mean / t-stat | 0.0060 / 1.64 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.73 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.42 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.18 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.43 |
| Sharpe, net, traded one session later | 0.20 |
| Sharpe, net of the cost model ($100M) | 0.00 |
| annual return, net of 5 bps | 0.40% |
| daily turnover | 2.1% |
| cost-model cost a year | 0.66% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.42% / 0.51% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.85.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.53 | 0.30 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.53 | 0.30 |
| residual Sharpe after momentum and reversal | 0.35 | 0.21 |
| Sharpe, gross, returns clipped at ±30% | 0.54 | 0.28 |
| rank IC x 100 | 0.17 | -0.25 |
| IC t-stat | 1.61 | -2.74 |
| P&L t-stat, gross, unsmoothed | 1.73 | 0.99 |
| Sharpe, gross, best-net half-life | 0.42 | 0.12 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.18 | -0.06 |
| best-net half-life | 60 | 60 |
| style R² | 0.74 | 0.69 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.53 | **0.35** | 0.24 | 0.02 | 0.32 |
| unsmoothed (h0) | 0.53 | 0.35 | 0.24 | 0.02 | 0.32 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.09 | -0.16 | 0.20 | 0.08 | -0.07 | 0.04 | 0.58 | -0.09 | 0.46 | 0.10 | -0.69 | -0.37 | -0.31 | -0.31 | 0.38 | 0.74 | -0.18 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.43 | 0.53 | -2.75% | 3.51% | 27.9% |
| 2 | -0.56 | 0.33 | -1.10% | 1.51% | 12.0% |
| 5 | -0.23 | 0.30 | -0.48% | 0.85% | 6.8% |
| 10 | -0.06 | 0.30 | -0.12% | 0.54% | 4.3% |
| 20 | 0.06 | 0.34 | 0.14% | 0.36% | 2.9% |
| 40 | 0.15 | 0.39 | 0.32% | 0.29% | 2.3% |
| 60 | 0.18 | 0.42 | 0.40% | 0.27% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.17 | 0.09 | 0.23 | 0.22 | 0.24 | 0.29 | 0.24 | 0.26 | 0.12 | 0.21 | 0.12 | 0.17 | 0.10 | 0.13 | 0.10 | 0.11 | 0.07 | 0.14 | 0.10 | 0.14 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.38 | 0.64 | -2.12 | 0.64 | -2.12 | 0.36 | -0.07 |
| 2013 | 0.59 | 0.83 | -2.05 | 0.83 | -2.05 | 0.90 | 0.47 |
| 2014 | -0.45 | -2.03 | -5.16 | -2.03 | -5.16 | 0.37 | -0.05 |
| 2015 | 0.20 | 0.59 | -1.56 | 0.59 | -1.56 | 1.15 | 0.83 |
| 2016 | -0.54 | -2.10 | -4.03 | -2.10 | -4.03 | -2.11 | -2.37 |
| 2017 | 0.18 | 2.87 | 0.41 | 2.87 | 0.41 | 1.55 | 1.25 |
| 2018 | -0.04 | 0.33 | -1.86 | 0.33 | -1.86 | 0.62 | 0.35 |
| 2019 | 0.15 | 1.15 | -0.92 | 1.15 | -0.92 | 0.69 | 0.45 |
| 2020 | 0.42 | 1.79 | 0.68 | 1.79 | 0.68 | 1.05 | 0.90 |
| 2021 | 0.79 | 0.23 | -1.58 | 0.23 | -1.58 | 0.08 | -0.13 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.53

- Top 1% of name-days: 55% of the gross P&L (22% of the absolute contributions); top 10 names: -33%.
- Returns clipped at ±30%: gross Sharpe 0.54 (return a year 1.03% against 1.01%).
- Against the market: long side 0.56% a year (Sharpe 0.25), short side 0.47% (Sharpe 0.15; positive = its names lagged the market); long share 54%. Raw: long 8.42%, short -7.41%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 53% | 0.54% | 0.55 | 0.32 |
| mid | -7% | -0.07% | -0.07 | 0.30 |
| high | 53% | 0.54% | 0.48 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CY@2004-01-02 |  | -0.089% | -8.8% | 2067 |
| CNQ@2004-01-02 | CNQ | -0.086% | -8.6% | 2483 |
| BLX@2004-01-02 | BLX | -0.079% | -7.8% | 2254 |
| DVN@2004-01-02 | DVN | -0.078% | -7.8% | 2483 |
| TRGP@2010-12-07 | TRGP | 0.076% | 7.5% | 2483 |
| TK@2004-01-02 | TK | -0.070% | -7.0% | 1719 |
| QUAD@2010-07-06 | QUAD | 0.070% | 6.9% | 1944 |
| PETS@2004-01-23 | PETS | -0.068% | -6.7% | 2483 |
| AEOS@2004-01-02 | AEO | -0.068% | -6.7% | 2483 |
| KRFT@2012-10-02 |  | 0.059% | 5.9% | 456 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-09 | OXY@2004-01-02 | OXY | 0.01816 | -50.5% | -0.9168% | -9.1% |  |
| 2015-03-25 | KRFT@2012-10-02 | KRFT | 0.01834 | 35.6% | 0.6533% | 6.5% |  |
| 2020-03-09 | CNQ@2004-01-02 | CNQ | 0.01844 | -30.4% | -0.5605% | -5.6% |  |
| 2016-12-08 | MW@2004-01-02 | TLRD | 0.01215 | 39.7% | 0.4820% | 4.8% |  |
| 2020-03-16 | BLI@2004-01-02 | BIG | 0.01880 | -24.6% | -0.4624% | -4.6% |  |
| 2020-06-05 | OXY@2004-01-02 | OXY | 0.01268 | 33.7% | 0.4272% | 4.3% |  |
| 2016-08-05 | CPSI@2004-01-02 | CPSI | 0.01300 | -29.7% | -0.3867% | -3.9% |  |
| 2020-03-17 | BLI@2004-01-02 | BIG | 0.01332 | 28.5% | 0.3793% | 3.8% |  |
| 2013-05-30 | SRP@2004-01-02 | NVE | 0.01619 | 22.5% | 0.3644% | 3.6% |  |
| 2020-03-16 | LVS@2004-12-15 | LVS | 0.01995 | -17.6% | -0.3509% | -3.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.11 | 0.15 | 0.28 |

## Trials

Trials in this window, every evaluation counted: **58,620**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
