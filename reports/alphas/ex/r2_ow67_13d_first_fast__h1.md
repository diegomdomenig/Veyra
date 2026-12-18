# r2_ow67_13d_first_fast__h1

First 13D of a stake (non-index holder, pct >= 5, no pure deal 13D), v = 1 + clip((pct - 5) / 5, 0, 2) held H sessions from the entry row; H = 1: the first session after entry only.

Family OW, catalogue idea OW67; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.09** |
| Sharpe, gross, unsmoothed | -0.09 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.04 / -0.04 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.04 / -0.04 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -82% / 56% / 80% |
| rank IC (1 session ahead), mean | 0.0084 |
| IC information ratio, annualised | 1.14 |
| IC t-stat (Newey-West, 10 lags) | 1.87 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 100% |
| event IC (scored names only), mean / t-stat | n/a / n/a |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.26 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | -0.13 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.63 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.07 |
| Sharpe, net, traded one session later | -0.55 |
| Sharpe, net of the cost model ($100M) | -4.70 |
| annual return, net of 5 bps | -4.83% |
| daily turnover | 28.5% |
| cost-model cost a year | 42.38% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.83% / -0.20% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 27% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.09 | -0.17 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | -0.09 | -0.17 |
| residual Sharpe after momentum and reversal | -0.04 | -0.15 |
| Sharpe, gross, returns clipped at ±30% | -0.04 | -0.12 |
| rank IC x 100 | 0.84 | -0.00 |
| IC t-stat | 1.87 | -0.00 |
| P&L t-stat, gross, unsmoothed | -0.26 | -0.53 |
| Sharpe, gross, best-net half-life | -0.13 | -0.24 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.63 | -0.56 |
| best-net half-life | 2 | 2 |
| style R² | 0.01 | 0.03 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.09 | **-0.04** | -0.10 | -0.04 | 0.01 |
| unsmoothed (h0) | -0.09 | -0.04 | -0.10 | -0.04 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.03 | -0.01 | 0.01 | 0.04 | -0.03 | -0.05 | 0.02 | -0.02 | 0.03 | 0.01 | 0.00 | -0.00 | -0.01 | 0.02 | 0.01 | -0.60 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.07 | -0.09 | -7.24% | 6.59% | 52.3% |
| 2 | -0.63 | -0.13 | -4.83% | 3.59% | 28.5% |
| 5 | -0.72 | -0.41 | -4.19% | 1.59% | 12.6% |
| 10 | -0.72 | -0.49 | -3.39% | 0.84% | 6.6% |
| 20 | -0.82 | -0.61 | -3.39% | 0.63% | 5.0% |
| 40 | -0.78 | -0.58 | -3.15% | 0.55% | 4.3% |
| 60 | -0.75 | -0.55 | -3.02% | 0.52% | 4.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.84 | 0.68 | 0.44 | 0.86 | -0.08 | 0.77 | -0.07 | -0.16 | -0.15 | -0.02 | 0.34 | -0.39 | 0.37 | 0.68 | 0.40 | 0.63 | 0.44 | 1.12 | -0.10 | 0.20 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -1.68 | -1.53 | -2.56 | -1.53 | -2.56 | -2.59 | -3.13 |
| 2013 | 1.81 | -0.30 | -0.83 | -0.30 | -0.83 | -0.14 | -0.60 |
| 2014 | -0.25 | 1.55 | 0.08 | 1.55 | 0.08 | 0.23 | -0.53 |
| 2015 | 1.96 | -0.56 | -2.08 | -0.56 | -2.08 | 0.72 | 0.17 |
| 2016 | 2.32 | 0.55 | -0.58 | 0.55 | -0.58 | 0.97 | 0.45 |
| 2017 | -0.12 | 0.81 | -0.47 | 0.81 | -0.47 | -0.64 | -1.14 |
| 2018 | -0.49 | 0.21 | -0.96 | 0.21 | -0.96 | 1.30 | 0.82 |
| 2019 | 1.81 | -1.39 | -2.47 | -1.39 | -2.47 | -1.46 | -1.98 |
| 2020 | 0.97 | -0.78 | -1.47 | -0.78 | -1.47 | -1.06 | -1.38 |
| 2021 | 2.42 | 1.22 | 0.18 | 1.22 | 0.18 | 1.15 | 0.68 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.09

- Top 1% of name-days: -82% of the gross P&L (56% of the absolute contributions); top 10 names: 80%.
- Returns clipped at ±30%: gross Sharpe -0.04 (return a year -0.24% against -0.58%).
- Against the market: long side -1.64% a year (Sharpe -0.23), short side 1.05% (Sharpe 0.40; positive = its names lagged the market); long share 277%. Raw: long 2.37%, short -2.96%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -94% | 0.55% | 0.13 | 0.09 |
| mid | 146% | -0.85% | -0.20 | 0.09 |
| high | 48% | -0.28% | -0.06 | 0.09 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ARIA@2004-01-02 |  | -1.062% | 181.7% | 350 |
| CAKE@2004-01-02 | CAKE | 0.541% | -92.6% | 689 |
| OXY@2004-01-02 | OXY | 0.532% | -91.0% | 689 |
| BNFT@2013-09-18 | BNFT | -0.529% | 90.5% | 382 |
| GTT@2013-06-17 | GTT | 0.431% | -73.8% | 226 |
| WPXw@2011-12-12 |  | -0.398% | 68.1% | 555 |
| CWEI@2004-01-02 | CWEI | 0.322% | -55.0% | 375 |
| CRZO@2004-01-02 |  | -0.307% | 52.5% | 568 |
| USFD@2016-05-26 | USFD | 0.306% | -52.4% | 303 |
| DK@2006-05-04 | DK | -0.302% | 51.7% | 689 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-10-31 | ARIA@2004-01-02 | ARIA | 0.23966 | -44.4% | -10.6515% | 182.4% |  |
| 2020-06-11 | BNFT@2013-09-18 | BNFT | 0.29357 | -19.4% | -5.6906% | 97.5% |  |
| 2020-04-29 | CAKE@2004-01-02 | CAKE | 0.36671 | 14.2% | 5.2093% | -89.2% |  |
| 2020-03-13 | OXY@2004-01-02 | OXY | 0.25980 | 19.9% | 5.1785% | -88.7% |  |
| 2020-03-17 | WPXw@2011-12-12 | WPX | 0.32131 | -14.7% | -4.7113% | 80.7% |  |
| 2020-04-24 | GTT@2013-06-17 | GTT | 0.28646 | 15.3% | 4.3773% | -75.0% |  |
| 2020-03-23 | DK@2006-05-04 | DK | 0.30304 | -11.9% | -3.6172% | 62.0% |  |
| 2016-03-29 | CWEI@2004-01-02 | CWEI | 0.23370 | 13.7% | 3.2076% | -54.9% |  |
| 2020-01-22 | EOLS@2018-02-08 | EOLS | 0.30648 | -9.5% | -2.9110% | 49.9% |  |
| 2012-08-22 | CAS@2004-01-02 | CAS | 0.25261 | 11.5% | 2.8956% | -49.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.72 | 0.78 | 1.15 |

## Trials

Trials in this window, every evaluation counted: **52,614**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
