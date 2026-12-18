# r2_in10_buy_dip__ctr1_thr1_h40

IN10: a purchase after a sharp fall. Discretionary open-market purchase owner-days (IN1's EV_BUY: code P, no 10b5-1 flag, priced within 20% of the close, officers and directors who are people) of at least $25,000, known by 15:30; Z = the industry-adjusted log return over the L sessions before the first trade date / (sigma63 sqrt(L)); signed size ln((1 + bps of market cap at K-1) / 2) (IN1's scale) on the events with Z <= -1, L = 10, decayed over 40 sessions.

Family IN, catalogue idea IN10; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.59** |
| Sharpe, gross, unsmoothed | 0.59 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.71 / 0.71 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.60 / 0.60 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 111% / 42% / 13% |
| rank IC (1 session ahead), mean | 0.0036 |
| IC information ratio, annualised | 0.63 |
| IC t-stat (Newey-West, 10 lags) | 2.09 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 97% |
| event IC (scored names only), mean / t-stat | -0.0037 / -1.08 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.75 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.35 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.01 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.05 |
| Sharpe, net, traded one session later | -0.06 |
| Sharpe, net of the cost model ($100M) | -0.57 |
| annual return, net of 5 bps | 0.02% |
| daily turnover | 5.1% |
| cost-model cost a year | 2.12% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.33% / 0.59% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 97% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.69.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.59 | 0.63 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.59 | 0.63 |
| residual Sharpe after momentum and reversal | 0.71 | 0.71 |
| Sharpe, gross, returns clipped at ±30% | 0.60 | 0.60 |
| rank IC x 100 | 0.36 | -0.00 |
| IC t-stat | 2.09 | -0.01 |
| P&L t-stat, gross, unsmoothed | 1.75 | 1.89 |
| Sharpe, gross, best-net half-life | 0.35 | 0.63 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.01 | 0.11 |
| best-net half-life | 10 | 0 |
| style R² | 0.05 | 0.11 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.59 | **0.71** | 0.02 | -0.11 | 0.02 |
| unsmoothed (h0) | 0.59 | 0.71 | 0.02 | -0.11 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.03 | 0.07 | 0.02 | -0.05 | -0.03 | 0.09 | 0.15 | 0.04 | -0.01 | -0.05 | -0.09 | -0.11 | -0.07 | 0.05 | 0.05 | 0.30 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.05 | 0.59 | -0.13% | 1.49% | 11.8% |
| 2 | -0.02 | 0.45 | -0.05% | 1.02% | 8.1% |
| 5 | -0.04 | 0.35 | -0.11% | 0.81% | 6.4% |
| 10 | 0.01 | 0.35 | 0.02% | 0.64% | 5.1% |
| 20 | -0.04 | 0.28 | -0.09% | 0.52% | 4.1% |
| 40 | -0.09 | 0.23 | -0.18% | 0.41% | 3.3% |
| 60 | -0.06 | 0.24 | -0.13% | 0.37% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.36 | 0.36 | 0.34 | 0.33 | 0.35 | 0.36 | 0.34 | 0.43 | 0.48 | 0.40 | 0.39 | 0.43 | 0.46 | 0.47 | 0.50 | 0.55 | 0.58 | 0.57 | 0.58 | 0.58 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.54 | -0.39 | -1.14 | -0.39 | -1.14 | -1.27 | -1.67 |
| 2013 | 0.73 | 1.16 | 0.46 | 1.16 | 0.46 | 0.73 | 0.34 |
| 2014 | 1.05 | -0.60 | -1.32 | -0.60 | -1.32 | 0.03 | -0.37 |
| 2015 | 0.68 | 2.27 | 1.71 | 2.27 | 1.71 | 2.18 | 1.84 |
| 2016 | -0.25 | 0.55 | -0.08 | 0.55 | -0.08 | -0.84 | -1.22 |
| 2017 | 0.60 | 1.57 | 0.96 | 1.57 | 0.96 | 1.68 | 1.34 |
| 2018 | -0.44 | 0.31 | -0.45 | 0.31 | -0.45 | 0.72 | 0.28 |
| 2019 | 0.07 | 1.61 | 0.91 | 1.61 | 0.91 | 0.63 | 0.24 |
| 2020 | 0.22 | 0.86 | 0.38 | 0.86 | 0.38 | 0.51 | 0.23 |
| 2021 | 0.41 | -1.37 | -1.98 | -1.37 | -1.98 | -0.88 | -1.15 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.59

- Top 1% of name-days: 111% of the gross P&L (42% of the absolute contributions); top 10 names: 13%.
- Returns clipped at ±30%: gross Sharpe 0.60 (return a year 1.61% against 1.60%).
- Against the market: long side 0.51% a year (Sharpe 0.18), short side 1.11% (Sharpe 0.38; positive = its names lagged the market); long share 31%. Raw: long 7.43%, short -5.82%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 79% | 1.26% | 0.62 | 0.32 |
| mid | 3% | 0.05% | 0.02 | 0.30 |
| high | 18% | 0.29% | 0.18 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AMRS@2010-09-28 | AMRS | -0.145% | -9.0% | 278 |
| TROX@2012-06-18 | TROX | 0.123% | 7.7% | 1638 |
| MTDR@2012-02-02 | MTDR | 0.122% | 7.6% | 1932 |
| UNT@2004-01-02 | UNT | 0.120% | 7.5% | 1911 |
| CRR@2004-01-02 | CRR | 0.113% | 7.0% | 1703 |
| CPAA@2016-09-15 | SMPL | -0.109% | -6.8% | 740 |
| AAVL@2014-07-31 | ADVM | -0.108% | -6.8% | 610 |
| CLF@2004-01-02 | CLF | -0.108% | -6.7% | 2149 |
| ASPS@2009-08-10 | ASPS | 0.104% | 6.5% | 2185 |
| OPK@2007-06-13 | OPK | 0.103% | 6.4% | 1301 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-04-29 | AAVL@2014-07-31 | ADVM | 0.01706 | -62.3% | -1.0629% | -6.6% |  |
| 2016-05-06 | ENDP@2004-01-02 | ENDP | -0.01742 | -39.2% | 0.6828% | 4.3% |  |
| 2021-05-04 | MAXR@2017-10-10 | MAXR | -0.02405 | -25.9% | 0.6223% | 3.9% |  |
| 2020-11-09 | CCL@2004-01-02 | CCL | -0.01406 | 39.3% | -0.5524% | -3.5% |  |
| 2017-04-20 | ASPS@2009-08-10 | ASPS | 0.01228 | -42.0% | -0.5161% | -3.2% |  |
| 2018-02-09 | WAIR@2011-07-28 | WAIR | -0.01838 | 27.5% | -0.5050% | -3.2% |  |
| 2020-10-01 | AEL@2004-01-02 | AEL | 0.01107 | 44.1% | 0.4879% | 3.1% |  |
| 2016-05-10 | CROX@2006-02-08 | CROX | 0.01475 | 32.7% | 0.4828% | 3.0% |  |
| 2013-10-28 | BTH@2004-01-02 | BTH | 0.02047 | 21.5% | 0.4396% | 2.7% |  |
| 2017-06-23 | PTLA@2013-05-22 | PTLA | 0.00849 | 46.6% | 0.3952% | 2.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.44 | 0.22 | -0.03 |

## Trials

Trials in this window, every evaluation counted: **41,260**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
