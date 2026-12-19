# r2_fq90_profit_threshold_cross__oi

Operating income (op_income_q, 10-Q dated) in place of net income, streak 8.

Family FU-Q, catalogue idea FQ90; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.02** |
| Sharpe, gross, unsmoothed | 0.02 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.15 / -0.15 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.00 / 0.00 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -3175% / 45% / 484% |
| rank IC (1 session ahead), mean | -0.0024 |
| IC information ratio, annualised | -0.36 |
| IC t-stat (Newey-West, 10 lags) | -1.15 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | -0.0010 / -0.30 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.06 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.02 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.23 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.23 |
| Sharpe, net, traded one session later | -0.28 |
| Sharpe, net of the cost model ($100M) | -0.94 |
| annual return, net of 5 bps | -0.86% |
| daily turnover | 5.5% |
| cost-model cost a year | 3.39% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.04% / 0.09% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.02 | -0.15 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.02 | -0.15 |
| residual Sharpe after momentum and reversal | -0.15 | -0.20 |
| Sharpe, gross, returns clipped at ±30% | 0.00 | -0.16 |
| rank IC x 100 | -0.24 | -0.01 |
| IC t-stat | -1.15 | -0.08 |
| P&L t-stat, gross, unsmoothed | 0.06 | -0.46 |
| Sharpe, gross, best-net half-life | 0.02 | -0.15 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.23 | -0.32 |
| best-net half-life | 0 | 0 |
| style R² | 0.18 | 0.30 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.02 | **-0.15** | 0.32 | 0.02 | 0.15 |
| unsmoothed (h0) | 0.02 | -0.15 | 0.32 | 0.02 | 0.15 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.08 | 0.13 | -0.04 | -0.00 | 0.04 | 0.35 | -0.02 | 0.15 | 0.04 | -0.15 | -0.23 | -0.05 | -0.16 | 0.24 | 0.18 | -0.34 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.23 | 0.02 | -0.86% | 0.69% | 5.5% |
| 2 | -0.24 | -0.03 | -0.90% | 0.54% | 4.3% |
| 5 | -0.24 | -0.05 | -0.92% | 0.48% | 3.8% |
| 10 | -0.30 | -0.11 | -1.11% | 0.45% | 3.5% |
| 20 | -0.38 | -0.20 | -1.37% | 0.41% | 3.3% |
| 40 | -0.44 | -0.25 | -1.48% | 0.38% | 3.0% |
| 60 | -0.44 | -0.25 | -1.43% | 0.36% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.24 | -0.22 | -0.22 | -0.24 | -0.23 | -0.24 | -0.25 | -0.25 | -0.27 | -0.28 | -0.26 | -0.24 | -0.20 | -0.17 | -0.16 | -0.19 | -0.19 | -0.24 | -0.20 | -0.20 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -1.42 | 1.44 | 1.17 | 1.44 | 1.17 | 1.44 | 1.17 |
| 2013 | -0.71 | -1.83 | -2.18 | -1.83 | -2.18 | -1.83 | -2.18 |
| 2014 | -0.78 | 0.16 | -0.08 | 0.16 | -0.08 | 0.16 | -0.08 |
| 2015 | -0.72 | -0.28 | -0.53 | -0.28 | -0.53 | -0.28 | -0.53 |
| 2016 | 0.20 | -2.06 | -2.28 | -2.06 | -2.28 | -2.06 | -2.28 |
| 2017 | -1.09 | 0.32 | 0.05 | 0.32 | 0.05 | 0.32 | 0.05 |
| 2018 | 0.42 | -0.46 | -0.73 | -0.46 | -0.73 | -0.46 | -0.73 |
| 2019 | -0.01 | 1.08 | 0.83 | 1.08 | 0.83 | 1.08 | 0.83 |
| 2020 | -0.62 | 0.41 | 0.21 | 0.41 | 0.21 | 0.41 | 0.21 |
| 2021 | 2.13 | 0.67 | 0.40 | 0.67 | 0.40 | 0.67 | 0.40 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.02

- Top 1% of name-days: -3175% of the gross P&L (45% of the absolute contributions); top 10 names: 484%.
- Returns clipped at ±30%: gross Sharpe 0.00 (return a year 0.00% against 0.07%).
- Against the market: long side -0.04% a year (Sharpe -0.01), short side 0.09% (Sharpe 0.02; positive = its names lagged the market); long share -81%. Raw: long 7.07%, short -7.00%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -505% | -0.36% | -0.15 | 0.35 |
| mid | -15% | -0.01% | -0.00 | 0.33 |
| high | 620% | 0.44% | 0.21 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CENX@2004-01-02 | CENX | -0.199% | -279.3% | 1926 |
| VRTX@2004-01-02 | VRTX | 0.198% | 278.0% | 2470 |
| ANR@2005-02-15 | ANR | 0.195% | 273.1% | 518 |
| APA@2004-01-02 | APA | 0.181% | 254.0% | 2449 |
| CRK@2004-01-02 | CRK | -0.179% | -251.7% | 792 |
| TMSTw@2014-06-19 | TMST | -0.167% | -233.9% | 1174 |
| SM@2004-01-02 | SM | -0.166% | -232.7% | 2260 |
| MNK@2013-07-01 | MNK | 0.165% | 231.8% | 1302 |
| SPWRA@2008-09-30 | SPWR | 0.161% | 226.2% | 2285 |
| RMBS@2004-01-02 | RMBS | 0.156% | 218.2% | 2226 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-05-07 | VRTX@2004-01-02 | VRTX | 0.02176 | 55.4% | 1.2046% | 169.2% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00727 | 114.4% | -0.8312% | -116.8% |  |
| 2016-10-27 | CYH@2004-01-02 | CYH | -0.01516 | -49.7% | 0.7529% | 105.8% |  |
| 2020-03-09 | APA@2004-01-02 | APA | -0.01377 | -53.9% | 0.7417% | 104.2% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | -0.00872 | 83.0% | -0.7233% | -101.6% |  |
| 2015-12-10 | BLT@2004-01-02 | BLT | -0.00842 | 84.2% | -0.7086% | -99.5% |  |
| 2017-04-27 | SNCR@2006-06-15 | SNCR | -0.01484 | -46.0% | 0.6828% | 95.9% |  |
| 2020-03-09 | GPRE@2006-03-15 | GPRE | -0.01514 | -43.2% | 0.6533% | 91.8% |  |
| 2018-02-15 | AVM@2004-01-02 | AMAG | -0.02227 | 29.1% | -0.6490% | -91.2% |  |
| 2021-12-16 | QURE@2014-02-05 | QURE | 0.02188 | -29.6% | -0.6477% | -91.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.11 | -0.18 | -0.17 |

## Trials

Trials in this window, every evaluation counted: **91,170**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
