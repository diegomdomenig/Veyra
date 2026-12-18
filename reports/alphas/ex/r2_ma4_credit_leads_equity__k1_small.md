# r2_ma4_credit_leads_equity__k1_small

Credit leads equity: stocks' within-industry exposure to the market-purged credit return (HYG - IEF) times the credit shock: IMP_orth(CRD; 1) in half S only (the catalogue expects slower reaction there).

Family MA, catalogue idea MA4; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.09** |
| Sharpe, gross, unsmoothed | 0.09 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.20 / 0.20 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.11 / 0.11 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -58% / 11% / 2% |
| rank IC (1 session ahead), mean | -0.0002 |
| IC information ratio, annualised | -0.10 |
| IC t-stat (Newey-West, 10 lags) | -0.29 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0001 / 0.06 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.28 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.03 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.40 |
| Sharpe, net of 5 bps/side, best-gross half-life | -6.17 |
| Sharpe, net, traded one session later | -1.46 |
| Sharpe, net of the cost model ($100M) | -5.02 |
| annual return, net of 5 bps | -2.56% |
| daily turnover | 17.9% |
| cost-model cost a year | 9.51% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.68% / -0.71% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.84.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.09 | -0.06 |
| best-gross half-life | 0 | 60 |
| Sharpe, gross, unsmoothed | 0.09 | -0.07 |
| residual Sharpe after momentum and reversal | 0.20 | 0.03 |
| Sharpe, gross, returns clipped at ±30% | 0.11 | -0.09 |
| rank IC x 100 | -0.02 | -0.05 |
| IC t-stat | -0.29 | -0.54 |
| P&L t-stat, gross, unsmoothed | 0.28 | -0.21 |
| Sharpe, gross, best-net half-life | -0.03 | -0.06 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.40 | -1.13 |
| best-net half-life | 60 | 60 |
| style R² | 0.15 | 0.27 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.09 | **0.20** | 0.01 | -0.08 | 0.02 |
| unsmoothed (h0) | 0.09 | 0.20 | 0.01 | -0.08 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.09 | -0.17 | 0.04 | 0.01 | 0.03 | -0.06 | 0.27 | 0.07 | 0.22 | -0.01 | -0.15 | -0.22 | -0.16 | -0.20 | 0.16 | 0.15 | -1.49 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -6.17 | 0.09 | -13.07% | 13.00% | 103.2% |
| 2 | -4.35 | 0.01 | -9.88% | 9.65% | 76.6% |
| 5 | -3.54 | -0.15 | -7.10% | 6.56% | 52.0% |
| 10 | -3.01 | -0.37 | -5.77% | 4.82% | 38.3% |
| 20 | -2.37 | -0.31 | -4.39% | 3.56% | 28.3% |
| 40 | -1.81 | -0.16 | -3.30% | 2.75% | 21.8% |
| 60 | -1.40 | -0.03 | -2.56% | 2.25% | 17.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.02 | -0.04 | -0.03 | -0.01 | 0.05 | -0.04 | 0.01 | 0.08 | 0.07 | 0.12 | -0.05 | -0.10 | -0.06 | 0.01 | -0.16 | -0.01 | -0.01 | -0.03 | -0.06 | 0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.37 | -2.12 | -11.24 | -2.12 | -11.24 | 0.79 | -1.69 |
| 2013 | -0.10 | -1.12 | -10.96 | -1.12 | -10.96 | -0.31 | -2.77 |
| 2014 | 0.06 | 0.67 | -8.28 | 0.67 | -8.28 | -0.68 | -2.01 |
| 2015 | -0.34 | -1.02 | -5.98 | -1.02 | -5.98 | 0.56 | -0.35 |
| 2016 | -0.20 | -0.30 | -5.10 | -0.30 | -5.10 | -1.01 | -1.97 |
| 2017 | 0.31 | 0.72 | -7.35 | 0.72 | -7.35 | -0.18 | -0.97 |
| 2018 | 0.24 | 0.94 | -6.28 | 0.94 | -6.28 | -0.26 | -1.82 |
| 2019 | 0.14 | 0.59 | -5.97 | 0.59 | -5.97 | 0.82 | -0.30 |
| 2020 | 0.12 | 1.19 | -2.53 | 1.19 | -2.53 | 0.58 | -0.19 |
| 2021 | -0.08 | 0.34 | -7.03 | 0.34 | -7.03 | -0.63 | -3.13 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.09

- Top 1% of name-days: -58% of the gross P&L (11% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe 0.11 (return a year 0.22% against 0.19%).
- Against the market: long side 1.06% a year (Sharpe 0.46), short side -0.87% (Sharpe -0.37; positive = its names lagged the market); long share 558%. Raw: long 8.94%, short -8.75%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 128% | 0.24% | 0.16 | 0.65 |
| mid | -28% | -0.05% | -0.04 | 0.35 |
| high | 0% | 0.00% | 0.10 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ESPR@2013-06-26 | ESPR | -0.066% | -35.5% | 1034 |
| OFG@2004-01-02 | OFG | 0.065% | 34.6% | 2517 |
| DHC@2004-01-02 |  | 0.062% | 33.1% | 2136 |
| CEMP@2012-02-03 | CEMP | -0.058% | -31.1% | 149 |
| PVAC@2016-12-28 | PVAC | -0.051% | -27.5% | 122 |
| LORL@2005-12-08 | LORL | 0.050% | 26.8% | 2390 |
| GPRE@2006-03-15 | GPRE | 0.048% | 25.9% | 1396 |
| SM@2004-01-02 | SM | -0.046% | -24.6% | 25 |
| IRWD@2010-02-03 | IRWD | 0.046% | 24.5% | 2265 |
| CLW@2008-12-17 | CLW | -0.045% | -23.9% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-11-11 | PTCT@2013-06-20 | PTCT | -0.00384 | 88.3% | -0.3390% | -18.2% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00181 | 171.6% | 0.3099% | 16.6% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00179 | 146.0% | -0.2614% | -14.0% |  |
| 2016-11-02 | CEMP@2012-02-03 | CEMP | 0.00385 | -60.9% | -0.2340% | -12.6% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | 0.00241 | 91.1% | 0.2198% | 11.8% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00173 | 120.1% | 0.2081% | 11.2% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00139 | 145.0% | -0.2010% | -10.8% |  |
| 2020-03-09 | SM@2004-01-02 | SM | 0.00312 | -61.3% | -0.1909% | -10.2% |  |
| 2016-02-23 | PTCT@2013-06-20 | PTCT | -0.00310 | -61.6% | 0.1908% | 10.2% |  |
| 2015-12-10 | BLT@2004-01-02 | BLT | -0.00216 | 84.2% | -0.1817% | -9.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.03 | 0.05 | -0.19 |

## Trials

Trials in this window, every evaluation counted: **15,822**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
