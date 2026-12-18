# r2_fq2_cbop_true__cfwc

The paper's CBOP with the working-capital accruals read from the cash-flow statement: (OP + CFO - net income - D&A - stock pay) / assets a year earlier.

Family FU-Q, catalogue idea FQ2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.93** |
| Sharpe, gross, unsmoothed | 0.93 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.91 / 0.91 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.13 / 1.13 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -50% / 12% / 9% |
| rank IC (1 session ahead), mean | 0.0074 |
| IC information ratio, annualised | 2.67 |
| IC t-stat (Newey-West, 10 lags) | 7.92 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0074 / 7.92 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.73 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.93 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.61 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.61 |
| Sharpe, net, traded one session later | 0.55 |
| Sharpe, net of the cost model ($100M) | 0.22 |
| annual return, net of 5 bps | 1.15% |
| daily turnover | 2.8% |
| cost-model cost a year | 1.09% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.17% / 0.58% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 64% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.75.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.93 | 0.44 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.93 | 0.44 |
| residual Sharpe after momentum and reversal | 0.91 | 0.63 |
| Sharpe, gross, returns clipped at ±30% | 1.13 | 0.60 |
| rank IC x 100 | 0.74 | 0.91 |
| IC t-stat | 7.92 | 6.56 |
| P&L t-stat, gross, unsmoothed | 2.73 | 1.26 |
| Sharpe, gross, best-net half-life | 0.93 | 0.44 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.61 | 0.25 |
| best-net half-life | 0 | 0 |
| style R² | 0.23 | 0.63 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.93 | **0.91** | 0.06 | -0.02 | 0.02 |
| unsmoothed (h0) | 0.93 | 0.91 | 0.06 | -0.02 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.10 | -0.26 | 0.06 | 0.02 | -0.13 | 0.12 | 0.03 | 0.04 | 0.14 | -0.01 | -0.10 | 0.33 | -0.02 | 0.02 | 0.23 | 0.45 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.61 | 0.93 | 1.15% | 0.35% | 2.8% |
| 2 | 0.54 | 0.84 | 1.02% | 0.31% | 2.5% |
| 5 | 0.51 | 0.81 | 0.96% | 0.30% | 2.4% |
| 10 | 0.47 | 0.76 | 0.89% | 0.29% | 2.3% |
| 20 | 0.43 | 0.72 | 0.79% | 0.28% | 2.2% |
| 40 | 0.41 | 0.69 | 0.74% | 0.28% | 2.2% |
| 60 | 0.39 | 0.68 | 0.71% | 0.27% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.74 | 0.72 | 0.70 | 0.69 | 0.68 | 0.68 | 0.68 | 0.67 | 0.67 | 0.66 | 0.66 | 0.65 | 0.65 | 0.64 | 0.64 | 0.65 | 0.64 | 0.64 | 0.64 | 0.63 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.42 | -0.75 | -1.10 | -0.75 | -1.10 | -0.75 | -1.10 |
| 2013 | 0.17 | -0.48 | -0.90 | -0.48 | -0.90 | -0.48 | -0.90 |
| 2014 | 0.95 | 0.71 | 0.37 | 0.71 | 0.37 | 0.71 | 0.37 |
| 2015 | 0.75 | 1.70 | 1.33 | 1.70 | 1.33 | 1.70 | 1.33 |
| 2016 | 0.43 | 1.33 | 0.97 | 1.33 | 0.97 | 1.33 | 0.97 |
| 2017 | 0.87 | -0.02 | -0.38 | -0.02 | -0.38 | -0.02 | -0.38 |
| 2018 | 1.42 | 2.86 | 2.52 | 2.86 | 2.52 | 2.86 | 2.52 |
| 2019 | 0.28 | -0.75 | -1.13 | -0.75 | -1.13 | -0.75 | -1.13 |
| 2020 | 0.27 | 0.22 | -0.07 | 0.22 | -0.07 | 0.22 | -0.07 |
| 2021 | 1.88 | 3.16 | 2.93 | 3.16 | 2.93 | 3.16 | 2.93 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.93

- Top 1% of name-days: -50% of the gross P&L (12% of the absolute contributions); top 10 names: 9%.
- Returns clipped at ±30%: gross Sharpe 1.13 (return a year 2.04% against 1.75%).
- Against the market: long side 1.17% a year (Sharpe 0.70), short side 0.58% (Sharpe 0.30; positive = its names lagged the market); long share 67%. Raw: long 9.04%, short -7.28%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 39% | 0.69% | 0.66 | 0.32 |
| mid | 35% | 0.62% | 0.59 | 0.35 |
| high | 25% | 0.45% | 0.46 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.104% | -5.9% | 2285 |
| ALNY@2004-05-28 | ALNY | -0.073% | -4.2% | 2517 |
| STMP@2004-01-02 |  | 0.069% | 3.9% | 2424 |
| MED@2004-01-02 | MED | 0.065% | 3.7% | 2465 |
| PBYI@2012-10-19 | PBYI | -0.057% | -3.3% | 1939 |
| SGMS@2004-01-02 | SGMS | 0.057% | 3.2% | 2358 |
| UBNT@2011-10-14 | UI | 0.055% | 3.1% | 2307 |
| MANH@2004-01-02 | MANH | 0.053% | 3.0% | 2480 |
| NVDA@2004-01-02 | NVDA | 0.050% | 2.9% | 2517 |
| DPZ@2004-07-13 | DPZ | 0.050% | 2.9% | 2477 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00157 | 295.4% | -0.4641% | -2.6% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00205 | 168.1% | -0.3442% | -2.0% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00204 | 146.0% | 0.2973% | 1.7% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00228 | 130.4% | 0.2969% | 1.7% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00162 | 134.8% | -0.2183% | -1.2% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00206 | 97.6% | -0.2013% | -1.1% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00115 | 172.2% | -0.1984% | -1.1% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00182 | 103.9% | -0.1889% | -1.1% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00130 | 145.0% | -0.1879% | -1.1% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00153 | 112.4% | -0.1719% | -1.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.82 | 0.67 | 0.76 |

## Trials

Trials in this window, every evaluation counted: **5,854**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
