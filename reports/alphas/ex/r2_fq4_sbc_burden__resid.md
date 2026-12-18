# r2_fq4_sbc_burden__resid

Rank of the main score residualised on the ranks of gross profit / assets and CFO / assets each session (burden net of profitability).

Family FU-Q, catalogue idea FQ4; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.54** |
| Sharpe, gross, unsmoothed | -0.54 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.39 / -0.39 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.56 / -0.56 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 2% / 13% / -10% |
| rank IC (1 session ahead), mean | -0.0039 |
| IC information ratio, annualised | -0.68 |
| IC t-stat (Newey-West, 10 lags) | -2.15 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0039 / -2.15 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.66 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | -0.56 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.71 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.72 |
| Sharpe, net, traded one session later | -0.73 |
| Sharpe, net of the cost model ($100M) | -0.87 |
| annual return, net of 5 bps | -2.52% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.87% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.04% / -1.94% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 59% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.54 | -0.36 |
| best-gross half-life | 0 | 10 |
| Sharpe, gross, unsmoothed | -0.54 | -0.37 |
| residual Sharpe after momentum and reversal | -0.39 | -0.26 |
| Sharpe, gross, returns clipped at ±30% | -0.56 | -0.34 |
| rank IC x 100 | -0.39 | -0.14 |
| IC t-stat | -2.15 | -0.64 |
| P&L t-stat, gross, unsmoothed | -1.66 | -1.19 |
| Sharpe, gross, best-net half-life | -0.56 | -0.36 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.71 | -0.48 |
| best-net half-life | 2 | 10 |
| style R² | 0.70 | 0.72 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.54 | **-0.39** | -0.43 | -0.01 | 0.30 |
| unsmoothed (h0) | -0.54 | -0.39 | -0.43 | -0.01 | 0.30 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.12 | 0.08 | -0.40 | -0.04 | 0.01 | -0.19 | -0.49 | 0.02 | -0.44 | 0.07 | 0.48 | 0.45 | 0.52 | 0.51 | -0.42 | 0.70 | -1.50 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.72 | -0.54 | -2.52% | 0.38% | 3.0% |
| 2 | -0.71 | -0.56 | -2.52% | 0.31% | 2.5% |
| 5 | -0.72 | -0.56 | -2.52% | 0.29% | 2.3% |
| 10 | -0.72 | -0.57 | -2.51% | 0.28% | 2.2% |
| 20 | -0.75 | -0.59 | -2.59% | 0.28% | 2.2% |
| 40 | -0.78 | -0.63 | -2.68% | 0.28% | 2.2% |
| 60 | -0.79 | -0.63 | -2.67% | 0.28% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.39 | -0.40 | -0.40 | -0.40 | -0.40 | -0.40 | -0.40 | -0.39 | -0.40 | -0.40 | -0.39 | -0.39 | -0.39 | -0.39 | -0.38 | -0.40 | -0.40 | -0.40 | -0.40 | -0.40 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.50 | 0.92 | 0.60 | 0.92 | 0.60 | 0.87 | 0.59 |
| 2013 | 0.39 | -0.24 | -0.59 | -0.24 | -0.59 | -0.28 | -0.58 |
| 2014 | -0.40 | -1.08 | -1.34 | -1.08 | -1.34 | -1.09 | -1.32 |
| 2015 | -0.75 | -1.49 | -1.68 | -1.49 | -1.68 | -1.49 | -1.67 |
| 2016 | 0.50 | 1.44 | 1.26 | 1.44 | 1.26 | 1.40 | 1.24 |
| 2017 | -0.90 | -1.20 | -1.40 | -1.20 | -1.40 | -1.20 | -1.39 |
| 2018 | -1.48 | -2.48 | -2.67 | -2.48 | -2.67 | -2.49 | -2.66 |
| 2019 | -0.45 | -0.18 | -0.36 | -0.18 | -0.36 | -0.18 | -0.34 |
| 2020 | -1.41 | -1.41 | -1.53 | -1.41 | -1.53 | -1.45 | -1.55 |
| 2021 | 0.08 | 0.64 | 0.49 | 0.64 | 0.49 | 0.64 | 0.51 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.54

- Top 1% of name-days: 2% of the gross P&L (13% of the absolute contributions); top 10 names: -10%.
- Returns clipped at ±30%: gross Sharpe -0.56 (return a year -1.96% against -1.90%).
- Against the market: long side -0.00% a year (Sharpe -0.00), short side -1.92% (Sharpe -0.81; positive = its names lagged the market); long share 0%. Raw: long 7.87%, short -9.77%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -19% | 0.36% | 0.27 | 0.34 |
| mid | 48% | -0.91% | -0.64 | 0.33 |
| high | 71% | -1.35% | -0.83 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.138% | -7.3% | 2285 |
| TSLA@2010-06-29 | TSLA | -0.135% | 7.1% | 2478 |
| STRP@2013-08-01 |  | 0.097% | -5.1% | 565 |
| AMZN@2004-01-02 | AMZN | -0.083% | 4.4% | 2517 |
| UBNT@2011-10-14 | UI | 0.082% | -4.3% | 2307 |
| HEES@2006-01-31 | HEES | 0.080% | -4.2% | 2412 |
| SGMS@2004-01-02 | SGMS | 0.079% | -4.2% | 2358 |
| WHR@2004-01-02 | WHR | 0.072% | -3.8% | 2517 |
| DXCM@2005-04-14 | DXCM | -0.069% | 3.6% | 2480 |
| FTNT@2009-11-18 | FTNT | -0.065% | 3.4% | 2456 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00240 | 151.2% | 0.3625% | -1.9% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00265 | 134.8% | 0.3578% | -1.9% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00310 | 103.9% | 0.3220% | -1.7% |  |
| 2021-01-26 | GME@2004-01-02 | GME | 0.00264 | 92.7% | 0.2449% | -1.3% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00181 | 112.4% | 0.2034% | -1.1% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00137 | 146.0% | 0.2007% | -1.1% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.00202 | 98.0% | -0.1977% | 1.0% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00111 | 170.8% | -0.1890% | 1.0% |  |
| 2021-01-29 | GME@2004-01-02 | GME | 0.00276 | 67.9% | 0.1875% | -1.0% |  |
| 2017-11-06 | TACX@2004-01-27 | HMNY | 0.00388 | 47.2% | 0.1831% | -1.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.01 | -0.31 | -0.86 |

## Trials

Trials in this window, every evaluation counted: **19,406**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
