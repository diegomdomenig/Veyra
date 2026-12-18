# r2_in10_buy_dip__h10

IN10: a purchase after a sharp fall. Discretionary open-market purchase owner-days (IN1's EV_BUY: code P, no 10b5-1 flag, priced within 20% of the close, officers and directors who are people) of at least $25,000, known by 15:30; Z = the industry-adjusted log return over the L sessions before the first trade date / (sigma63 sqrt(L)); events with Z <= -2, x = min(-Z, 4) / 2, L = 10, decayed over 10 sessions (variant d).

Family IN, catalogue idea IN10; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.01** |
| Sharpe, gross, unsmoothed | 0.01 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.12 / -0.12 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.08 / 0.08 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 4002% / 41% / -1805% |
| rank IC (1 session ahead), mean | -0.0009 |
| IC information ratio, annualised | -0.13 |
| IC t-stat (Newey-West, 10 lags) | -0.14 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | -0.0062 / -0.52 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.04 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.01 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.38 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.38 |
| Sharpe, net, traded one session later | -0.77 |
| Sharpe, net of the cost model ($100M) | -1.99 |
| annual return, net of 5 bps | -0.50% |
| daily turnover | 3.9% |
| cost-model cost a year | 3.15% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.03% / 0.04% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 10% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.45.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.01 | 0.16 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.01 | 0.16 |
| residual Sharpe after momentum and reversal | -0.12 | -0.13 |
| Sharpe, gross, returns clipped at ±30% | 0.08 | 0.19 |
| rank IC x 100 | -0.09 | -0.37 |
| IC t-stat | -0.14 | -0.86 |
| P&L t-stat, gross, unsmoothed | 0.04 | 0.46 |
| Sharpe, gross, best-net half-life | 0.01 | 0.10 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.38 | -0.03 |
| best-net half-life | 0 | 20 |
| style R² | 0.09 | 0.37 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.01 | **-0.12** | -0.02 | 0.07 | 0.05 |
| unsmoothed (h0) | 0.01 | -0.12 | -0.02 | 0.07 | 0.05 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.14 | 0.13 | -0.03 | -0.03 | 0.01 | 0.10 | -0.07 | -0.22 | -0.03 | 0.03 | 0.08 | 0.14 | 0.11 | 0.09 | 0.00 | 0.09 | -0.83 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.38 | 0.01 | -0.50% | 0.50% | 3.9% |
| 2 | -0.57 | -0.26 | -0.82% | 0.40% | 3.2% |
| 5 | -0.63 | -0.36 | -1.02% | 0.39% | 3.1% |
| 10 | -0.58 | -0.33 | -1.08% | 0.39% | 3.1% |
| 20 | -0.39 | -0.16 | -0.91% | 0.43% | 3.4% |
| 40 | -0.71 | -0.51 | -1.83% | 0.34% | 2.7% |
| 60 | -0.58 | -0.39 | -1.47% | 0.31% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.09 | 0.42 | 0.18 | -0.06 | 0.01 | 0.16 | 0.15 | 0.10 | 0.23 | 0.22 | -0.11 | -0.35 | -0.04 | -0.07 | -0.22 | 0.37 | 0.32 | 0.39 | 0.31 | -0.07 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 1.47 | -0.98 | -1.39 | -0.98 | -1.39 | -0.98 | -1.39 |
| 2013 | -1.70 | 1.00 | 0.47 | 1.00 | 0.47 | 1.00 | 0.47 |
| 2014 | 1.72 | 1.67 | 1.21 | 1.67 | 1.21 | 1.67 | 1.21 |
| 2015 | 0.07 | 0.59 | 0.15 | 0.59 | 0.15 | 0.59 | 0.15 |
| 2016 | -2.85 | 1.24 | 0.77 | 1.24 | 0.77 | 1.24 | 0.77 |
| 2017 | -0.62 | 0.17 | -0.37 | 0.17 | -0.37 | 0.17 | -0.37 |
| 2018 | -0.77 | -0.43 | -1.19 | -0.43 | -1.19 | -0.43 | -1.19 |
| 2019 | 0.83 | -0.79 | -1.41 | -0.79 | -1.41 | -0.79 | -1.41 |
| 2020 | 1.73 | -0.63 | -0.83 | -0.63 | -0.83 | -0.63 | -0.83 |
| 2021 | nan | n/a | n/a | n/a | n/a | n/a | n/a |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.01

- Top 1% of name-days: 4002% of the gross P&L (41% of the absolute contributions); top 10 names: -1805%.
- Returns clipped at ±30%: gross Sharpe 0.08 (return a year 0.10% against 0.02%).
- Against the market: long side -0.03% a year (Sharpe -0.01), short side 0.04% (Sharpe 0.04; positive = its names lagged the market); long share -138%. Raw: long 1.04%, short -1.02%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -269% | -0.05% | -0.06 | 0.04 |
| mid | -292% | -0.05% | -0.06 | 0.04 |
| high | 661% | 0.12% | 0.17 | 0.03 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| VVI@2004-01-02 | VVI | -0.100% | -542.8% | 263 |
| LPI@2011-12-15 | LPI | 0.094% | 512.8% | 173 |
| MTDR@2012-02-02 | MTDR | -0.092% | -501.3% | 235 |
| SM@2004-01-02 | SM | 0.079% | 431.6% | 258 |
| RRGB@2004-01-02 | RRGB | -0.079% | -427.2% | 263 |
| RLGY@2012-10-11 | RLGY | -0.076% | -414.1% | 235 |
| CHGO@2004-01-02 | BJRI | -0.075% | -409.1% | 263 |
| EAT@2004-01-02 | EAT | -0.075% | -406.8% | 263 |
| AMHC@2004-01-02 | TVTY | -0.074% | -405.0% | 263 |
| WPXw@2011-12-12 | WPX | 0.066% | 357.1% | 232 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-09 | MTDR@2012-02-02 | MTDR | 0.00910 | -64.1% | -0.5837% | -317.8% |  |
| 2020-03-09 | SM@2004-01-02 | SM | 0.00894 | -61.3% | -0.5474% | -298.0% |  |
| 2020-03-09 | MRC@2012-04-12 | MRC | 0.00954 | -51.4% | -0.4901% | -266.8% |  |
| 2020-03-09 | CLR@2007-05-15 | CLR | 0.00928 | -52.5% | -0.4875% | -265.4% |  |
| 2016-03-03 | SM@2004-01-02 | SM | 0.01441 | 31.8% | 0.4578% | 249.3% |  |
| 2015-11-30 | ACTY@2004-02-05 | PEIX | 0.01815 | 21.1% | 0.3833% | 208.7% |  |
| 2020-03-06 | MTDR@2012-02-02 | MTDR | 0.01107 | -27.9% | -0.3094% | -168.4% |  |
| 2020-04-06 | PLCE@2004-01-02 | PLCE | 0.00878 | 33.9% | 0.2972% | 161.8% |  |
| 2016-03-04 | SM@2004-01-02 | SM | 0.01547 | 18.6% | 0.2882% | 156.9% |  |
| 2016-03-04 | LPI@2011-12-15 | LPI | 0.01507 | 18.9% | 0.2850% | 155.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.09 | -0.76 | 0.17 |

## Trials

Trials in this window, every evaluation counted: **39,706**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
