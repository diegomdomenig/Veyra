# r2_in10_buy_dip__top

IN10: a purchase after a sharp fall. Discretionary open-market purchase owner-days (IN1's EV_BUY: code P, no 10b5-1 flag, priced within 20% of the close, officers and directors who are people) of at least $25,000, known by 15:30; Z = the industry-adjusted log return over the L sessions before the first trade date / (sigma63 sqrt(L)); events with Z <= -2, x = min(-Z, 4) / 2, CEO, CFO, COO, president or chair only (variant c), L = 10, decayed over 20 sessions.

Family IN, catalogue idea IN10; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.04** |
| Sharpe, gross, unsmoothed | -0.04 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.21 / -0.21 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.01 / 0.01 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 867% / 41% / 818% |
| rank IC (1 session ahead), mean | 0.0039 |
| IC information ratio, annualised | 0.50 |
| IC t-stat (Newey-West, 10 lags) | 0.50 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | 0.0020 / 0.13 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.14 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.05 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.17 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.19 |
| Sharpe, net, traded one session later | -0.23 |
| Sharpe, net of the cost model ($100M) | -0.51 |
| annual return, net of 5 bps | -0.44% |
| daily turnover | 1.7% |
| cost-model cost a year | 1.11% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.09% / -0.06% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 6% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.51.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.04 | 0.10 |
| best-gross half-life | 0 | 20 |
| Sharpe, gross, unsmoothed | -0.04 | 0.05 |
| residual Sharpe after momentum and reversal | -0.21 | -0.08 |
| Sharpe, gross, returns clipped at ±30% | 0.01 | 0.11 |
| rank IC x 100 | 0.39 | 0.52 |
| IC t-stat | 0.50 | 0.97 |
| P&L t-stat, gross, unsmoothed | -0.14 | 0.16 |
| Sharpe, gross, best-net half-life | -0.05 | 0.10 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.17 | 0.04 |
| best-net half-life | 60 | 20 |
| style R² | 0.16 | 0.35 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.04 | **-0.21** | -0.03 | 0.09 | 0.07 |
| unsmoothed (h0) | -0.04 | -0.21 | -0.03 | 0.09 | 0.07 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.15 | 0.16 | -0.05 | -0.08 | 0.03 | 0.04 | -0.29 | -0.11 | -0.19 | -0.04 | 0.18 | 0.25 | 0.15 | 0.23 | -0.13 | 0.16 | -0.34 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.19 | -0.04 | -0.26% | 0.19% | 1.5% |
| 2 | -0.45 | -0.33 | -0.64% | 0.15% | 1.2% |
| 5 | -0.34 | -0.23 | -0.51% | 0.15% | 1.2% |
| 10 | -0.20 | -0.08 | -0.32% | 0.16% | 1.3% |
| 20 | -0.18 | -0.06 | -0.36% | 0.18% | 1.5% |
| 40 | -0.27 | -0.16 | -0.66% | 0.20% | 1.6% |
| 60 | -0.17 | -0.05 | -0.44% | 0.22% | 1.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.39 | 0.10 | 0.70 | 0.57 | 0.49 | -0.31 | -0.46 | -0.45 | 0.29 | 0.30 | 0.86 | 0.51 | 1.75 | 1.45 | 1.38 | 0.41 | 0.29 | 0.60 | 0.84 | 0.89 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | 0.10 | -0.05 |
| 2013 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2014 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2015 | -2.20 | -0.46 | -0.75 | -0.46 | -0.75 | -1.45 | -1.56 |
| 2016 | 1.39 | 0.69 | 0.47 | 0.69 | 0.47 | 0.97 | 0.80 |
| 2017 | -0.34 | -1.34 | -1.53 | -1.34 | -1.53 | -0.83 | -0.97 |
| 2018 | 0.51 | -0.72 | -1.01 | -0.72 | -1.01 | 0.52 | 0.40 |
| 2019 | -0.49 | 2.09 | 1.90 | 2.09 | 1.90 | 0.27 | 0.08 |
| 2020 | 2.32 | -0.82 | -0.95 | -0.82 | -0.95 | -0.04 | -0.22 |
| 2021 | nan | n/a | n/a | n/a | n/a | n/a | n/a |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.04

- Top 1% of name-days: 867% of the gross P&L (41% of the absolute contributions); top 10 names: 818%.
- Returns clipped at ±30%: gross Sharpe 0.01 (return a year 0.02% against -0.06%).
- Against the market: long side -0.20% a year (Sharpe -0.09), short side 0.14% (Sharpe 0.12; positive = its names lagged the market); long share 346%. Raw: long -0.78%, short 0.72%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -272% | 0.16% | 0.21 | 0.02 |
| mid | 399% | -0.23% | -0.22 | 0.02 |
| high | -27% | 0.02% | 0.03 | 0.02 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MTDR@2012-02-02 | MTDR | -0.167% | 288.2% | 127 |
| EAT@2004-01-02 | EAT | -0.101% | 173.8% | 139 |
| RLGY@2012-10-11 | RLGY | -0.096% | 166.6% | 119 |
| USCR@2011-02-01 | USCR | -0.089% | 153.7% | 121 |
| AMHC@2004-01-02 | TVTY | -0.082% | 142.2% | 139 |
| TPGE@2017-06-29 | MGY | -0.079% | 136.7% | 44 |
| TSE@2014-06-12 | TSE | 0.075% | -128.8% | 107 |
| VSAT@2004-01-02 | VSAT | -0.074% | 127.3% | 139 |
| LPI@2011-12-15 | LPI | 0.073% | -126.8% | 75 |
| LL@2007-11-09 | LL | 0.066% | -114.6% | 127 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-09 | MTDR@2012-02-02 | MTDR | 0.01496 | -64.1% | -0.9591% | 165.8% |  |
| 2020-03-09 | SM@2004-01-02 | SM | 0.01476 | -61.3% | -0.9040% | 156.3% |  |
| 2020-03-09 | CLR@2007-05-15 | CLR | 0.01524 | -52.5% | -0.8007% | 138.4% |  |
| 2016-03-03 | SM@2004-01-02 | SM | 0.02054 | 31.8% | 0.6525% | -112.8% |  |
| 2020-03-06 | MTDR@2012-02-02 | MTDR | 0.02080 | -27.9% | -0.5813% | 100.5% |  |
| 2020-03-10 | CLR@2007-05-15 | CLR | 0.01430 | 33.2% | 0.4746% | -82.1% |  |
| 2020-03-09 | UCO@2004-01-02 | AROC | 0.01610 | -26.2% | -0.4218% | 72.9% |  |
| 2016-03-04 | LPI@2011-12-15 | LPI | 0.02056 | 18.9% | 0.3888% | -67.2% |  |
| 2016-03-04 | SM@2004-01-02 | SM | 0.02056 | 18.6% | 0.3831% | -66.2% |  |
| 2016-11-30 | CRR@2004-01-02 | CRR | 0.01757 | 21.4% | 0.3759% | -65.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.54 | -0.08 | 0.78 |

## Trials

Trials in this window, every evaluation counted: **39,678**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
