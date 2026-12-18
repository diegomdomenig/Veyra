# r2_pm64_dividend_month_premium__large

Main within the more liquid half of the regular payers.

Family PM, catalogue idea PM64; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.37** |
| Sharpe, gross, unsmoothed | 0.27 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.29 / 0.19 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.39 / 0.26 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 116% / 13% / 107% |
| rank IC (1 session ahead), mean | -0.0013 |
| IC information ratio, annualised | -0.45 |
| IC t-stat (Newey-West, 10 lags) | -1.49 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0001 / -0.11 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.87 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.24 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.77 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.02 |
| Sharpe, net, traded one session later | -0.78 |
| Sharpe, net of the cost model ($100M) | -0.83 |
| annual return, net of 5 bps | -1.06% |
| daily turnover | 9.0% |
| cost-model cost a year | 1.21% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.09% / 0.42% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.82.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.37 | 0.22 |
| best-gross half-life | 10 | 0 |
| Sharpe, gross, unsmoothed | 0.27 | 0.22 |
| residual Sharpe after momentum and reversal | 0.29 | 0.24 |
| Sharpe, gross, returns clipped at ±30% | 0.39 | 0.21 |
| rank IC x 100 | -0.13 | -0.15 |
| IC t-stat | -1.49 | -1.62 |
| P&L t-stat, gross, unsmoothed | 0.87 | 0.71 |
| Sharpe, gross, best-net half-life | 0.24 | -0.10 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.77 | -0.85 |
| best-net half-life | 60 | 60 |
| style R² | 0.04 | 0.21 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.37 | **0.29** | 0.02 | 0.02 | 0.01 |
| unsmoothed (h0) | 0.27 | 0.19 | 0.01 | 0.03 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.04 | -0.08 | -0.00 | 0.01 | 0.01 | 0.07 | 0.01 | 0.02 | 0.08 | 0.07 | -0.04 | 0.03 | -0.03 | 0.07 | 0.04 | -0.87 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.71 | 0.27 | -2.07% | 2.15% | 17.0% |
| 2 | -1.23 | 0.26 | -1.53% | 1.60% | 12.7% |
| 5 | -1.05 | 0.35 | -1.30% | 1.49% | 11.8% |
| 10 | -1.02 | 0.37 | -1.25% | 1.45% | 11.5% |
| 20 | -1.02 | 0.32 | -1.26% | 1.40% | 11.1% |
| 40 | -0.88 | 0.28 | -1.15% | 1.26% | 10.0% |
| 60 | -0.77 | 0.24 | -1.06% | 1.13% | 9.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.13 | -0.13 | -0.17 | -0.19 | -0.18 | -0.18 | -0.19 | -0.19 | -0.20 | -0.20 | -0.21 | -0.19 | -0.17 | -0.19 | -0.19 | -0.20 | -0.18 | -0.19 | -0.18 | -0.19 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.09 | 1.72 | 0.21 | 1.26 | -0.83 | 0.68 | -0.37 |
| 2013 | 0.12 | 1.62 | -0.00 | 2.31 | 0.01 | 1.37 | 0.18 |
| 2014 | -0.42 | -0.10 | -1.77 | 0.99 | -1.35 | -0.30 | -1.58 |
| 2015 | -0.22 | -0.63 | -2.08 | -1.70 | -3.73 | -1.27 | -2.40 |
| 2016 | -0.16 | -0.72 | -2.12 | -0.90 | -2.98 | -0.55 | -1.47 |
| 2017 | -0.04 | -0.00 | -1.70 | 0.20 | -1.99 | 0.21 | -1.10 |
| 2018 | -0.20 | 0.40 | -1.18 | -1.52 | -3.60 | 1.67 | 0.58 |
| 2019 | -0.06 | 0.73 | -0.69 | -0.82 | -2.88 | 0.46 | -0.69 |
| 2020 | 0.12 | 0.43 | -0.49 | 0.82 | -0.50 | 0.66 | -0.03 |
| 2021 | -0.40 | 0.45 | -0.89 | 2.24 | 0.07 | -0.35 | -1.15 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.37

- Top 1% of name-days: 116% of the gross P&L (13% of the absolute contributions); top 10 names: 107%.
- Returns clipped at ±30%: gross Sharpe 0.39 (return a year 0.48% against 0.45%).
- Against the market: long side -0.06% a year (Sharpe -0.02), short side 0.53% (Sharpe 0.20; positive = its names lagged the market); long share -13%. Raw: long 7.79%, short -7.34%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 1% | 0.01% | 0.38 | 0.00 |
| mid | 47% | 0.21% | 0.26 | 0.28 |
| high | 52% | 0.24% | 0.21 | 0.72 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SM@2004-01-02 | SM | 0.084% | 18.6% | 2297 |
| OKE@2004-01-02 | OKE | 0.066% | 14.5% | 2517 |
| LNC@2004-01-02 | LNC | 0.065% | 14.2% | 2517 |
| TRGP@2010-12-07 | TRGP | 0.062% | 13.7% | 1912 |
| MWD@2004-01-02 | MS | 0.056% | 12.4% | 2517 |
| SPR@2006-11-21 | SPR | -0.052% | -11.5% | 1145 |
| LSI@2004-01-02 |  | 0.052% | 11.4% | 606 |
| NSC@2004-01-02 | NSC | 0.051% | 11.3% | 2517 |
| EIX@2004-01-02 | EIX | 0.051% | 11.2% | 2517 |
| FRC@2010-12-09 | FRC | 0.051% | 11.2% | 2186 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-09 | OXY@2004-01-02 | OXY | 0.00454 | -50.5% | -0.2291% | -5.1% |  |
| 2020-03-19 | AL@2011-04-19 | AL | 0.00501 | 38.0% | 0.1905% | 4.2% |  |
| 2020-03-24 | AL@2011-04-19 | AL | 0.00407 | 45.4% | 0.1848% | 4.1% |  |
| 2015-03-25 | KRFT@2012-10-02 | KRFT | 0.00511 | 35.6% | 0.1822% | 4.0% |  |
| 2013-12-02 | CNI@2004-01-02 | CNI | 0.00341 | -48.6% | -0.1658% | -3.7% |  |
| 2020-09-24 | OMI@2004-01-02 | OMI | 0.00345 | 47.3% | 0.1632% | 3.6% |  |
| 2020-03-09 | SM@2004-01-02 | SM | -0.00264 | -61.3% | 0.1616% | 3.6% |  |
| 2020-03-09 | CVEw@2009-11-17 | CVE | 0.00292 | -52.5% | -0.1531% | -3.4% |  |
| 2020-03-09 | DVN@2004-01-02 | DVN | 0.00408 | -37.4% | -0.1528% | -3.4% |  |
| 2021-02-09 | HBI@2006-09-06 | HBI | 0.00584 | 24.9% | 0.1455% | 3.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.27

- Top 1% of name-days: 214% of the gross P&L (12% of the absolute contributions); top 10 names: 122%.
- Returns clipped at ±30%: gross Sharpe 0.26 (return a year 0.31% against 0.33%).
- Against the market: long side -0.10% a year (Sharpe -0.04), short side 0.44% (Sharpe 0.16; positive = its names lagged the market); long share -29%. Raw: long 7.75%, short -7.42%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 0% | 0.00% | n/a | 0.00 |
| mid | -17% | -0.06% | -0.07 | 0.27 |
| high | 117% | 0.39% | 0.35 | 0.73 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SM@2004-01-02 | SM | 0.091% | 27.4% | 2281 |
| AVGO@2009-08-06 | AVGO | 0.076% | 22.8% | 2517 |
| X@2004-01-02 | X | 0.071% | 21.3% | 2517 |
| DDS@2004-01-02 | DDS | -0.064% | -19.3% | 2016 |
| EWBC@2004-01-02 | EWBC | 0.061% | 18.5% | 2179 |
| MWD@2004-01-02 | MS | 0.058% | 17.4% | 2517 |
| FRC@2010-12-09 | FRC | 0.055% | 16.7% | 2186 |
| OKE@2004-01-02 | OKE | 0.055% | 16.5% | 2517 |
| EOG@2004-01-02 | EOG | 0.053% | 15.9% | 2517 |
| DVN@2004-01-02 | DVN | -0.052% | -15.6% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-16 | PLAY@2014-10-10 | PLAY | 0.00543 | -45.7% | -0.2482% | -7.5% |  |
| 2020-03-19 | AL@2011-04-19 | AL | 0.00603 | 38.0% | 0.2293% | 6.9% |  |
| 2015-12-07 | GMCR@2004-01-02 | GMCR | 0.00315 | 71.9% | 0.2267% | 6.8% |  |
| 2020-03-24 | TOL@2004-01-02 | TOL | 0.00566 | 39.1% | 0.2210% | 6.7% |  |
| 2020-03-09 | OXY@2004-01-02 | OXY | 0.00414 | -50.5% | -0.2092% | -6.3% |  |
| 2020-03-19 | BYD@2004-01-02 | BYD | 0.00485 | 43.0% | 0.2085% | 6.3% |  |
| 2013-12-16 | LSI@2004-01-02 | LSI | 0.00524 | 38.6% | 0.2020% | 6.1% |  |
| 2020-03-18 | SABR@2014-04-17 | SABR | 0.00609 | -31.8% | -0.1941% | -5.9% |  |
| 2020-03-24 | LNC@2004-01-02 | LNC | 0.00600 | 31.7% | 0.1901% | 5.7% |  |
| 2020-03-18 | AL@2011-04-19 | AL | 0.00585 | -31.0% | -0.1815% | -5.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| nan | -0.17 | 0.01 |

## Trials

Trials in this window, every evaluation counted: **57,724**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
