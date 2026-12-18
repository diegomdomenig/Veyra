# r2_ps56_rev_gate_ac_lag__top

PS56 main within the more liquid half.

Family PS, catalogue idea PS56; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.16** |
| Sharpe, gross, unsmoothed | 0.16 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.28 / 0.28 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.12 / 0.12 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 18% / 11% / 43% |
| rank IC (1 session ahead), mean | 0.0002 |
| IC information ratio, annualised | 0.10 |
| IC t-stat (Newey-West, 10 lags) | 0.31 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0003 / 0.45 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.50 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.13 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.25 |
| Sharpe, net of 5 bps/side, best-gross half-life | -10.63 |
| Sharpe, net, traded one session later | -1.42 |
| Sharpe, net of the cost model ($100M) | -1.95 |
| annual return, net of 5 bps | -2.18% |
| daily turnover | 17.1% |
| cost-model cost a year | 3.38% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.24% / -0.03% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.16 | 0.11 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.16 | 0.11 |
| residual Sharpe after momentum and reversal | 0.28 | 0.28 |
| Sharpe, gross, returns clipped at ±30% | 0.12 | 0.06 |
| rank IC x 100 | 0.02 | 0.03 |
| IC t-stat | 0.31 | 0.55 |
| P&L t-stat, gross, unsmoothed | 0.50 | 0.35 |
| Sharpe, gross, best-net half-life | 0.13 | -0.06 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.25 | -1.18 |
| best-net half-life | 60 | 60 |
| style R² | 0.14 | 0.24 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.16 | **0.28** | -0.01 | -0.05 | 0.02 |
| unsmoothed (h0) | 0.16 | 0.28 | -0.01 | -0.05 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.02 | -0.07 | 0.02 | 0.03 | -0.01 | -0.33 | 0.12 | -0.17 | -0.06 | 0.16 | 0.10 | 0.04 | 0.05 | -0.10 | 0.14 | -1.05 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -10.63 | 0.16 | -16.03% | 16.02% | 127.2% |
| 2 | -6.00 | 0.05 | -10.50% | 10.35% | 82.1% |
| 5 | -4.37 | -0.08 | -7.51% | 7.11% | 56.5% |
| 10 | -3.25 | -0.00 | -5.40% | 5.15% | 40.9% |
| 20 | -2.30 | 0.07 | -3.81% | 3.67% | 29.1% |
| 40 | -1.56 | 0.12 | -2.66% | 2.61% | 20.7% |
| 60 | -1.25 | 0.13 | -2.18% | 2.16% | 17.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.02 | 0.05 | -0.05 | 0.05 | -0.11 | -0.05 | -0.05 | -0.01 | -0.13 | 0.03 | 0.05 | 0.03 | -0.01 | 0.03 | -0.01 | 0.01 | -0.12 | 0.03 | 0.05 | 0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.22 | 0.94 | -13.43 | 0.94 | -13.43 | 0.63 | -0.81 |
| 2013 | 0.17 | 1.16 | -14.68 | 1.16 | -14.68 | 0.28 | -1.70 |
| 2014 | 0.06 | -1.35 | -16.86 | -1.35 | -16.86 | -1.16 | -3.08 |
| 2015 | -0.30 | -1.44 | -14.80 | -1.44 | -14.80 | -0.59 | -2.13 |
| 2016 | 0.25 | 1.83 | -9.92 | 1.83 | -9.92 | 0.83 | -0.79 |
| 2017 | -0.18 | -1.60 | -17.35 | -1.60 | -17.35 | -1.37 | -3.18 |
| 2018 | 0.21 | 1.79 | -12.71 | 1.79 | -12.71 | -0.48 | -2.47 |
| 2019 | -0.18 | -0.23 | -14.85 | -0.23 | -14.85 | 0.62 | -1.15 |
| 2020 | 0.07 | 0.03 | -5.72 | 0.03 | -5.72 | 0.10 | -0.83 |
| 2021 | -0.18 | 0.33 | -7.54 | 0.33 | -7.54 | 1.12 | 0.26 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.16

- Top 1% of name-days: 18% of the gross P&L (11% of the absolute contributions); top 10 names: 43%.
- Returns clipped at ±30%: gross Sharpe 0.12 (return a year 0.17% against 0.25%).
- Against the market: long side -0.01% a year (Sharpe -0.00), short side 0.25% (Sharpe 0.14; positive = its names lagged the market); long share -2%. Raw: long 7.87%, short -7.63%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 0% | 0.00% | n/a | 0.00 |
| mid | 92% | 0.23% | 0.26 | 0.33 |
| high | 8% | 0.02% | 0.02 | 0.67 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.064% | 25.7% | 2249 |
| TRGP@2010-12-07 | TRGP | -0.057% | -22.9% | 1912 |
| ARIA@2004-01-02 |  | 0.055% | 22.1% | 1113 |
| RRC@2004-01-02 | RRC | -0.052% | -20.9% | 2329 |
| LPI@2011-12-15 | LPI | 0.049% | 19.8% | 1324 |
| CVNA@2017-04-28 | CVNA | 0.045% | 18.2% | 889 |
| ZEN@2014-05-15 | ZEN | 0.044% | 17.9% | 1177 |
| THC@2004-01-02 | THC | -0.044% | -17.5% | 2443 |
| GPS@2004-01-02 | GPS | 0.042% | 16.9% | 2517 |
| OLN@2004-01-02 | OLN | -0.040% | -16.1% | 1741 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-26 | GME@2004-01-02 | GME | 0.00292 | 92.7% | 0.2705% | 10.9% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00178 | 134.8% | 0.2394% | 9.7% |  |
| 2021-01-29 | GME@2004-01-02 | GME | 0.00322 | 67.9% | 0.2183% | 8.8% |  |
| 2020-03-19 | FLR@2004-01-02 | FLR | 0.00242 | 76.2% | 0.1847% | 7.5% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | 0.00195 | -92.8% | -0.1813% | -7.3% | yes |
| 2012-02-23 | VVUS@2004-01-02 | VVUS | -0.00225 | 77.5% | -0.1741% | -7.0% |  |
| 2021-02-02 | GME@2004-01-02 | GME | 0.00289 | -60.0% | -0.1736% | -7.0% |  |
| 2020-03-19 | CNK@2007-04-24 | CNK | -0.00233 | 73.1% | -0.1705% | -6.9% |  |
| 2021-06-02 | BBBY@2004-01-02 | BBBY | -0.00258 | 62.1% | -0.1605% | -6.5% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00052 | 295.4% | -0.1540% | -6.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| nan | -0.01 | 0.05 |

## Trials

Trials in this window, every evaluation counted: **66,355**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
