# r2_fq90_profit_threshold_cross

Trailing-year net income (sum of the last four release-dated net_income_q) turns positive, latest quarter positive, after 8 quarters at or below 0 (+1), or turns negative after 8 quarters above 0 (-1); sign x exp(-age / 42) from the release, 0 after 3h; incl. financials.

Family FU-Q, catalogue idea FQ90; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.08** |
| Sharpe, gross, unsmoothed | -0.08 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.34 / -0.34 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.07 / -0.07 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 1102% / 39% / -84% |
| rank IC (1 session ahead), mean | -0.0014 |
| IC information ratio, annualised | -0.23 |
| IC t-stat (Newey-West, 10 lags) | -0.72 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 97% |
| event IC (scored names only), mean / t-stat | -0.0016 / -0.53 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.25 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | -0.09 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.31 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.34 |
| Sharpe, net, traded one session later | -0.31 |
| Sharpe, net of the cost model ($100M) | -0.70 |
| annual return, net of 5 bps | -1.06% |
| daily turnover | 4.0% |
| cost-model cost a year | 1.81% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.04% / -0.28% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.08 | -0.16 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | -0.08 | -0.16 |
| residual Sharpe after momentum and reversal | -0.34 | -0.27 |
| Sharpe, gross, returns clipped at ±30% | -0.07 | -0.15 |
| rank IC x 100 | -0.14 | 0.01 |
| IC t-stat | -0.72 | 0.08 |
| P&L t-stat, gross, unsmoothed | -0.25 | -0.52 |
| Sharpe, gross, best-net half-life | -0.09 | -0.18 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.31 | -0.35 |
| best-net half-life | 2 | 2 |
| style R² | 0.27 | 0.37 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.08 | **-0.34** | 0.37 | 0.04 | 0.24 |
| unsmoothed (h0) | -0.08 | -0.34 | 0.37 | 0.04 | 0.24 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.09 | 0.13 | -0.03 | -0.00 | 0.06 | 0.45 | -0.06 | 0.20 | 0.06 | -0.19 | -0.27 | -0.09 | -0.20 | 0.27 | 0.27 | -0.53 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.34 | -0.08 | -1.16% | 0.63% | 5.0% |
| 2 | -0.31 | -0.09 | -1.06% | 0.50% | 4.0% |
| 5 | -0.32 | -0.11 | -1.07% | 0.45% | 3.6% |
| 10 | -0.33 | -0.13 | -1.12% | 0.42% | 3.4% |
| 20 | -0.36 | -0.16 | -1.17% | 0.39% | 3.1% |
| 40 | -0.35 | -0.15 | -1.06% | 0.36% | 2.8% |
| 60 | -0.34 | -0.13 | -0.97% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.14 | -0.10 | -0.12 | -0.11 | -0.11 | -0.11 | -0.13 | -0.13 | -0.14 | -0.16 | -0.14 | -0.13 | -0.11 | -0.13 | -0.10 | -0.09 | -0.10 | -0.10 | -0.08 | -0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.92 | 1.16 | 0.91 | 1.16 | 0.91 | 1.39 | 1.18 |
| 2013 | -0.13 | -1.07 | -1.45 | -1.07 | -1.45 | -1.28 | -1.61 |
| 2014 | -1.07 | -0.55 | -0.88 | -0.55 | -0.88 | -0.71 | -0.98 |
| 2015 | -0.70 | 0.84 | 0.61 | 0.84 | 0.61 | 0.68 | 0.49 |
| 2016 | 0.42 | -2.43 | -2.65 | -2.43 | -2.65 | -2.32 | -2.52 |
| 2017 | -0.60 | -0.48 | -0.80 | -0.48 | -0.80 | -0.49 | -0.76 |
| 2018 | 0.45 | -0.33 | -0.66 | -0.33 | -0.66 | -0.48 | -0.75 |
| 2019 | 0.15 | 0.16 | -0.11 | 0.16 | -0.11 | 0.39 | 0.15 |
| 2020 | -0.81 | -0.10 | -0.30 | -0.10 | -0.30 | -0.08 | -0.24 |
| 2021 | 1.87 | 1.58 | 1.29 | 1.58 | 1.29 | 1.41 | 1.16 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.08

- Top 1% of name-days: 1102% of the gross P&L (39% of the absolute contributions); top 10 names: -84%.
- Returns clipped at ±30%: gross Sharpe -0.07 (return a year -0.22% against -0.27%).
- Against the market: long side -0.10% a year (Sharpe -0.04), short side -0.19% (Sharpe -0.05; positive = its names lagged the market); long share 34%. Raw: long 7.78%, short -8.05%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 198% | -0.54% | -0.26 | 0.35 |
| mid | 23% | -0.06% | -0.03 | 0.34 |
| high | -120% | 0.33% | 0.20 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MARA@2014-07-28 | MARA | 0.177% | -65.1% | 251 |
| EDMC@2009-10-02 | EDMC | 0.161% | -59.5% | 147 |
| AMD@2004-01-02 | AMD | 0.159% | -58.7% | 1532 |
| ANR@2005-02-15 | ANR | 0.151% | -55.6% | 564 |
| SM@2004-01-02 | SM | -0.137% | 50.7% | 2307 |
| BCEI@2011-12-15 |  | 0.111% | -40.8% | 1590 |
| CVI@2007-10-23 | CVI | -0.102% | 37.4% | 2517 |
| RUBI@2014-04-02 | MGNI | -0.101% | 37.1% | 944 |
| CUTR@2004-03-31 | CUTR | -0.098% | 36.0% | 1007 |
| VIRT@2015-04-16 | VIRT | -0.094% | 34.8% | 1219 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00673 | 114.4% | -0.7692% | 28.4% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00841 | -87.3% | 0.7349% | -27.1% | yes |
| 2012-05-07 | VRTX@2004-01-02 | VRTX | 0.01301 | 55.4% | 0.7200% | -26.6% |  |
| 2012-07-18 | MVSN@2004-01-02 | ROVI | -0.01578 | -43.3% | 0.6831% | -25.2% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | -0.00740 | 83.0% | -0.6140% | 22.7% |  |
| 2015-12-10 | BLT@2004-01-02 | BLT | -0.00674 | 84.2% | -0.5674% | 20.9% |  |
| 2020-03-13 | EXTN@2015-11-04 | EXTN | -0.00928 | 55.7% | -0.5168% | 19.1% |  |
| 2018-10-31 | OMI@2004-01-02 | OMI | -0.01163 | -44.4% | 0.5159% | -19.0% |  |
| 2016-01-29 | TMSTw@2014-06-19 | TMST | -0.00653 | 75.0% | -0.4891% | 18.0% |  |
| 2020-03-19 | RRR@2016-04-27 | RRR | -0.00873 | 53.7% | -0.4690% | 17.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.03 | -0.11 | 0.05 |

## Trials

Trials in this window, every evaluation counted: **90,764**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
