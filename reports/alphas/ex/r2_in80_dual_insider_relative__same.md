# r2_in80_dual_insider_relative__same

IN80: one person, several companies: which one do they favour? Officers and directors (people, same reporting-owner CIK) on the roster of 2 or more universe companies at t; a(o, i) = (discretionary purchases - discretionary sales by the owner at i with K in the last W sessions) / max(STAKEV(o, i), $50,000), clipped to +-1, 0 where the owner did not trade there; rel(o, i) = a(o, i) - the mean of a(o, j) over the owner's other companies, for owners with a trade at one of them in the window, W = 63; the other companies in the same 2-digit SIC only (variant c); score = sum of rel over owners (0 for names without one).

Family IN, catalogue idea IN80; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.39** |
| Sharpe, gross, unsmoothed | -0.39 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.33 / -0.33 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.25 / -0.25 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -48% / 45% / 12% |
| rank IC (1 session ahead), mean | 0.0059 |
| IC information ratio, annualised | 0.84 |
| IC t-stat (Newey-West, 10 lags) | 2.69 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 95% |
| event IC (scored names only), mean / t-stat | -0.0014 / -0.70 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.24 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | -0.39 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.75 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.75 |
| Sharpe, net, traded one session later | -0.84 |
| Sharpe, net of the cost model ($100M) | -1.64 |
| annual return, net of 5 bps | -2.42% |
| daily turnover | 7.2% |
| cost-model cost a year | 3.79% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.98% / -0.27% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.39 | -0.24 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | -0.39 | -0.24 |
| residual Sharpe after momentum and reversal | -0.33 | -0.28 |
| Sharpe, gross, returns clipped at ±30% | -0.25 | -0.12 |
| rank IC x 100 | 0.59 | -0.01 |
| IC t-stat | 2.69 | -0.08 |
| P&L t-stat, gross, unsmoothed | -1.24 | -0.75 |
| Sharpe, gross, best-net half-life | -0.39 | -0.24 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.75 | -0.50 |
| best-net half-life | 0 | 0 |
| style R² | 0.04 | 0.14 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.39 | **-0.33** | -0.12 | -0.01 | 0.03 |
| unsmoothed (h0) | -0.39 | -0.33 | -0.12 | -0.01 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | 0.06 | -0.01 | -0.01 | 0.02 | 0.04 | -0.14 | 0.03 | -0.10 | -0.04 | 0.10 | 0.06 | 0.02 | 0.08 | -0.05 | 0.04 | -0.67 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.75 | -0.39 | -2.42% | 0.90% | 7.2% |
| 2 | -0.78 | -0.49 | -2.51% | 0.69% | 5.4% |
| 5 | -0.80 | -0.53 | -2.52% | 0.60% | 4.8% |
| 10 | -0.83 | -0.57 | -2.55% | 0.54% | 4.3% |
| 20 | -0.87 | -0.62 | -2.52% | 0.47% | 3.8% |
| 40 | -0.84 | -0.59 | -2.25% | 0.40% | 3.2% |
| 60 | -0.79 | -0.55 | -2.06% | 0.37% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.59 | 0.52 | 0.51 | 0.53 | 0.54 | 0.53 | 0.54 | 0.54 | 0.55 | 0.46 | 0.44 | 0.48 | 0.53 | 0.52 | 0.52 | 0.47 | 0.45 | 0.48 | 0.41 | 0.42 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 1.07 | -0.35 | -0.72 | -0.35 | -0.72 | -0.35 | -0.72 |
| 2013 | 0.56 | -0.05 | -0.45 | -0.05 | -0.45 | -0.05 | -0.45 |
| 2014 | 0.38 | -1.84 | -2.15 | -1.84 | -2.15 | -1.84 | -2.15 |
| 2015 | 1.07 | -0.89 | -1.23 | -0.89 | -1.23 | -0.89 | -1.23 |
| 2016 | 0.28 | 1.32 | 0.97 | 1.32 | 0.97 | 1.32 | 0.97 |
| 2017 | 0.78 | 0.42 | 0.02 | 0.42 | 0.02 | 0.42 | 0.02 |
| 2018 | 0.57 | -1.34 | -1.70 | -1.34 | -1.70 | -1.34 | -1.70 |
| 2019 | 1.38 | -0.25 | -0.68 | -0.25 | -0.68 | -0.25 | -0.68 |
| 2020 | -0.48 | -1.49 | -1.83 | -1.49 | -1.83 | -1.49 | -1.83 |
| 2021 | 0.27 | 0.83 | 0.49 | 0.83 | 0.49 | 0.83 | 0.49 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.39

- Top 1% of name-days: -48% of the gross P&L (45% of the absolute contributions); top 10 names: 12%.
- Returns clipped at ±30%: gross Sharpe -0.25 (return a year -0.74% against -1.27%).
- Against the market: long side -0.98% a year (Sharpe -0.31), short side -0.27% (Sharpe -0.08; positive = its names lagged the market); long share 78%. Raw: long 6.90%, short -8.17%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 129% | -1.64% | -0.85 | 0.25 |
| mid | -98% | 1.24% | 0.53 | 0.34 |
| high | 69% | -0.87% | -0.46 | 0.41 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | -0.269% | 21.2% | 2014 |
| GEVA@2011-11-04 |  | -0.181% | 14.2% | 669 |
| OII@2004-01-02 | OII | 0.146% | -11.5% | 2075 |
| ANAC@2010-11-24 |  | 0.144% | -11.3% | 568 |
| AKAM@2004-01-02 | AKAM | 0.143% | -11.2% | 2517 |
| RNG@2013-09-27 | RNG | -0.142% | 11.2% | 1616 |
| LSCC@2004-01-02 | LSCC | 0.140% | -11.0% | 1933 |
| MDCO@2004-01-02 |  | 0.138% | -10.9% | 2034 |
| TROX@2012-06-18 | TROX | -0.133% | 10.5% | 1658 |
| LNKD@2011-05-19 |  | -0.133% | 10.5% | 1154 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00910 | 281.1% | -2.5579% | 20.2% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00878 | 112.2% | -0.9848% | 7.8% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00627 | 146.0% | -0.9162% | 7.2% |  |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | -0.00790 | -85.4% | 0.6747% | -5.3% | yes |
| 2013-04-11 | ACAD@2004-05-27 | ACAD | -0.01003 | 64.4% | -0.6454% | 5.1% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | 0.00712 | -89.9% | -0.6403% | 5.1% | yes |
| 2013-09-30 | ACHN@2006-10-26 | ACHN | 0.01080 | -58.3% | -0.6297% | 5.0% |  |
| 2021-01-29 | NVAX@2004-01-02 | NVAX | -0.00882 | 64.9% | -0.5724% | 4.5% |  |
| 2020-07-21 | OMI@2004-01-02 | OMI | 0.00701 | 81.4% | 0.5706% | -4.5% |  |
| 2014-01-10 | ICPT@2012-10-11 | ICPT | -0.00909 | 61.6% | -0.5601% | 4.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.59 | 0.51 | 0.34 |

## Trials

Trials in this window, every evaluation counted: **88,811**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
