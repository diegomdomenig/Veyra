# r2_fl28_rare_item_reaction_drift__level_late

FL28 rarity level: u - 0.5 summed over non-earnings 8-Ks (no reaction), u the rank of the filing's item surprisal for the firm among the prior 231 sessions' filings; only sessions with an 8-K accepted after the previous session's 15:30 cut-off; held sessions t0+1 .. t0+10.

Family FL, catalogue idea FL28; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.92** |
| Sharpe, gross, unsmoothed | 0.92 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.86 / 0.86 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.94 / 0.94 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 73% / 22% / 4% |
| rank IC (1 session ahead), mean | -0.0003 |
| IC information ratio, annualised | -0.09 |
| IC t-stat (Newey-West, 10 lags) | -0.30 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 84% |
| event IC (scored names only), mean / t-stat | 0.0046 / 4.65 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.09 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.62 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.00 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.34 |
| Sharpe, net, traded one session later | -0.03 |
| Sharpe, net of the cost model ($100M) | -0.58 |
| annual return, net of 5 bps | -0.00% |
| daily turnover | 3.9% |
| cost-model cost a year | 1.19% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.23% / 0.54% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.92 | 1.01 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.92 | 1.01 |
| residual Sharpe after momentum and reversal | 0.86 | 0.99 |
| Sharpe, gross, returns clipped at ±30% | 0.94 | 1.04 |
| rank IC x 100 | -0.03 | 0.00 |
| IC t-stat | -0.30 | 0.04 |
| P&L t-stat, gross, unsmoothed | 3.09 | 3.42 |
| Sharpe, gross, best-net half-life | 0.62 | 0.52 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.00 | -0.05 |
| best-net half-life | 60 | 60 |
| style R² | 0.10 | 0.16 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.92 | **0.86** | 0.02 | 0.02 | 0.01 |
| unsmoothed (h0) | 0.92 | 0.86 | 0.02 | 0.02 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.09 | -0.02 | 0.08 | -0.03 | -0.13 | 0.17 | 0.07 | 0.16 | 0.08 | -0.13 | -0.16 | -0.03 | -0.17 | 0.08 | 0.10 | -0.00 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.34 | 0.92 | -2.07% | 3.25% | 25.8% |
| 2 | -1.16 | 0.63 | -1.69% | 2.35% | 18.6% |
| 5 | -1.18 | 0.34 | -1.58% | 1.79% | 14.2% |
| 10 | -0.93 | 0.28 | -1.17% | 1.28% | 10.2% |
| 20 | -0.55 | 0.36 | -0.67% | 0.87% | 6.9% |
| 40 | -0.21 | 0.50 | -0.25% | 0.60% | 4.7% |
| 60 | -0.00 | 0.62 | -0.00% | 0.49% | 3.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.03 | -0.00 | -0.08 | -0.06 | -0.06 | -0.06 | -0.01 | -0.04 | -0.04 | -0.10 | -0.10 | -0.03 | 0.01 | -0.04 | -0.07 | -0.07 | -0.04 | -0.02 | -0.09 | 0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.45 | -0.51 | -3.20 | -0.51 | -3.20 | 0.50 | -0.17 |
| 2013 | -0.06 | 1.78 | -1.08 | 1.78 | -1.08 | 0.09 | -0.66 |
| 2014 | 0.48 | 1.71 | -1.05 | 1.71 | -1.05 | -0.24 | -0.99 |
| 2015 | -0.28 | 0.97 | -1.46 | 0.97 | -1.46 | 1.73 | 1.10 |
| 2016 | -0.07 | 0.63 | -1.58 | 0.63 | -1.58 | -0.03 | -0.63 |
| 2017 | -0.52 | 0.53 | -2.02 | 0.53 | -2.02 | 0.48 | -0.22 |
| 2018 | 0.32 | 0.48 | -1.71 | 0.48 | -1.71 | 1.02 | 0.40 |
| 2019 | 0.03 | 0.72 | -1.41 | 0.72 | -1.41 | -0.43 | -1.08 |
| 2020 | -0.05 | 1.17 | -0.44 | 1.17 | -0.44 | 1.40 | 0.89 |
| 2021 | 0.26 | 1.77 | -0.36 | 1.77 | -0.36 | 1.06 | 0.50 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.92

- Top 1% of name-days: 73% of the gross P&L (22% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 0.94 (return a year 1.40% against 1.42%).
- Against the market: long side 0.61% a year (Sharpe 0.48), short side 0.87% (Sharpe 0.71; positive = its names lagged the market); long share 41%. Raw: long 8.43%, short -7.01%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 12% | 0.17% | 0.17 | 0.30 |
| mid | 51% | 0.72% | 0.71 | 0.32 |
| high | 37% | 0.53% | 0.56 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SM@2004-01-02 | SM | -0.073% | -5.1% | 2307 |
| OMI@2004-01-02 | OMI | -0.067% | -4.7% | 2367 |
| X@2004-01-02 | X | -0.063% | -4.4% | 2517 |
| PBYI@2012-10-19 | PBYI | 0.062% | 4.3% | 1951 |
| FLR@2004-01-02 | FLR | 0.053% | 3.7% | 2517 |
| CDIS@2004-01-02 | HLX | 0.050% | 3.5% | 1968 |
| ROL@2004-01-02 | ROL | -0.049% | -3.5% | 2517 |
| ZGNX@2010-11-23 | ZGNX | 0.047% | 3.3% | 1574 |
| HZNP@2011-07-28 | HZNP | 0.046% | 3.3% | 2016 |
| ACTG@2004-01-02 | ACTG | 0.046% | 3.3% | 1007 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00275 | 172.2% | 0.4730% | 3.3% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00192 | 230.9% | -0.4432% | -3.1% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00283 | 130.4% | 0.3697% | 2.6% |  |
| 2020-07-21 | OMI@2004-01-02 | OMI | -0.00390 | 81.4% | -0.3170% | -2.2% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | 0.00289 | 103.9% | 0.2997% | 2.1% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | 0.00269 | 87.7% | 0.2363% | 1.7% |  |
| 2020-11-06 | VTUS@2010-12-17 | ASMB | -0.00326 | -69.4% | 0.2263% | 1.6% |  |
| 2021-01-29 | NVAX@2004-01-02 | NVAX | -0.00322 | 64.9% | -0.2089% | -1.5% |  |
| 2012-02-23 | VVUS@2004-01-02 | VVUS | 0.00263 | 77.5% | 0.2040% | 1.4% |  |
| 2019-01-07 | LOXO@2014-08-01 | LOXO | 0.00300 | 66.3% | 0.1990% | 1.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.00 | -0.14 | -0.07 |

## Trials

Trials in this window, every evaluation counted: **24,390**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
