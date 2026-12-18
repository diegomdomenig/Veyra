# r2_ow80_activist_sub5__a2_pers

13F positions of point-in-time activists (13D filers with at least 3 subject companies with an original activist 13D known in the last 1,000 sessions) with 1% <= Own < 5%, w >= 2%, shares not reduced, no live 13D/G stake: X = sum Own (1 + 1{shares up >= 20%}), held until the filer's next report; A(t) at least 2 subjects, any intent; reporting-person names matched.

Family OW, catalogue idea OW80; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.25** |
| Sharpe, gross, unsmoothed | -0.25 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.33 / -0.33 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.24 / -0.24 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -839% / 29% / -93% |
| rank IC (1 session ahead), mean | -0.0054 |
| IC information ratio, annualised | -1.16 |
| IC t-stat (Newey-West, 10 lags) | -3.90 |
| years with positive IC | 10% |
| share of names scored exactly 0 (sparse above 50%) | 96% |
| event IC (scored names only), mean / t-stat | -0.0033 / -1.41 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.82 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | -0.27 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.58 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.59 |
| Sharpe, net, traded one session later | -0.59 |
| Sharpe, net of the cost model ($100M) | -0.88 |
| annual return, net of 5 bps | -1.24% |
| daily turnover | 3.3% |
| cost-model cost a year | 1.05% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.11% / -0.65% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.25 | -0.09 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | -0.25 | -0.09 |
| residual Sharpe after momentum and reversal | -0.33 | -0.14 |
| Sharpe, gross, returns clipped at ±30% | -0.24 | -0.05 |
| rank IC x 100 | -0.54 | -0.25 |
| IC t-stat | -3.90 | -1.86 |
| P&L t-stat, gross, unsmoothed | -0.82 | -0.27 |
| Sharpe, gross, best-net half-life | -0.27 | -0.10 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.58 | -0.37 |
| best-net half-life | 2 | 2 |
| style R² | 0.12 | 0.16 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.25 | **-0.33** | -0.07 | 0.09 | 0.04 |
| unsmoothed (h0) | -0.25 | -0.33 | -0.07 | 0.09 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.02 | 0.00 | 0.02 | -0.04 | 0.16 | -0.17 | -0.15 | -0.07 | 0.04 | -0.05 | 0.11 | 0.02 | 0.17 | 0.03 | 0.12 | -0.83 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.59 | -0.25 | -1.26% | 0.47% | 3.8% |
| 2 | -0.58 | -0.27 | -1.24% | 0.41% | 3.3% |
| 5 | -0.59 | -0.29 | -1.25% | 0.38% | 3.0% |
| 10 | -0.60 | -0.31 | -1.26% | 0.36% | 2.8% |
| 20 | -0.60 | -0.32 | -1.23% | 0.33% | 2.6% |
| 40 | -0.62 | -0.34 | -1.22% | 0.30% | 2.4% |
| 60 | -0.67 | -0.39 | -1.29% | 0.28% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.54 | -0.53 | -0.54 | -0.54 | -0.54 | -0.55 | -0.55 | -0.54 | -0.54 | -0.50 | -0.52 | -0.50 | -0.50 | -0.52 | -0.52 | -0.51 | -0.53 | -0.54 | -0.52 | -0.52 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.16 | 1.60 | 1.17 | 1.60 | 1.17 | 1.54 | 1.15 |
| 2013 | -0.77 | -0.08 | -0.49 | -0.08 | -0.49 | 0.09 | -0.28 |
| 2014 | -0.47 | 0.58 | 0.17 | 0.58 | 0.17 | 0.71 | 0.35 |
| 2015 | -0.59 | -0.36 | -0.70 | -0.36 | -0.70 | -0.57 | -0.89 |
| 2016 | 0.01 | -0.66 | -1.01 | -0.66 | -1.01 | -0.77 | -1.09 |
| 2017 | -0.33 | -0.52 | -0.89 | -0.52 | -0.89 | -0.55 | -0.89 |
| 2018 | -0.89 | -0.78 | -1.21 | -0.78 | -1.21 | -0.75 | -1.14 |
| 2019 | -0.38 | 0.19 | -0.14 | 0.19 | -0.14 | 0.31 | -0.00 |
| 2020 | -1.30 | -0.75 | -1.00 | -0.75 | -1.00 | -0.75 | -0.97 |
| 2021 | -0.49 | -1.07 | -1.40 | -1.07 | -1.40 | -1.25 | -1.56 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.25

- Top 1% of name-days: -839% of the gross P&L (29% of the absolute contributions); top 10 names: -93%.
- Returns clipped at ±30%: gross Sharpe -0.24 (return a year -0.50% against -0.53%).
- Against the market: long side 0.17% a year (Sharpe 0.08), short side -0.67% (Sharpe -0.67; positive = its names lagged the market); long share -35%. Raw: long 8.00%, short -8.53%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 123% | -0.65% | -0.39 | 0.23 |
| mid | -49% | 0.26% | 0.16 | 0.34 |
| high | 26% | -0.14% | -0.10 | 0.43 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RUBI@2014-04-02 | MGNI | 0.159% | -29.9% | 944 |
| VRX@2004-01-02 | BHC | -0.138% | 26.1% | 2517 |
| WFR@2004-01-02 | SUNE | -0.112% | 21.0% | 671 |
| PETD@2004-01-02 | PDCE | 0.094% | -17.7% | 2517 |
| TSAI@2004-01-02 | ACIW | 0.091% | -17.2% | 2517 |
| STZ@2004-01-02 | STZ | 0.087% | -16.3% | 2517 |
| PCS@2007-04-19 | TMUS | 0.082% | -15.5% | 2517 |
| ALLK@2018-07-19 | ALLK | 0.081% | -15.2% | 610 |
| SFLY@2006-09-29 |  | 0.074% | -13.9% | 1949 |
| VG@2006-05-24 | VG | 0.074% | -13.9% | 1490 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00751 | 98.0% | 0.7364% | -13.9% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00597 | 110.5% | 0.6592% | -12.4% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | 0.00555 | 86.9% | 0.4824% | -9.1% |  |
| 2016-06-27 | HTWR@2009-02-25 | HTWR | 0.00467 | 92.8% | 0.4333% | -8.2% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | 0.00511 | 74.6% | 0.3811% | -7.2% |  |
| 2016-09-19 | AVII@2004-01-02 | SRPT | 0.00435 | 73.9% | 0.3210% | -6.1% |  |
| 2020-03-13 | EXTN@2015-11-04 | EXTN | 0.00559 | 55.7% | 0.3113% | -5.9% |  |
| 2012-07-18 | MVSN@2004-01-02 | ROVI | 0.00700 | -43.3% | -0.3030% | 5.7% |  |
| 2020-03-10 | CY@2004-01-02 | CY | 0.00604 | 48.9% | 0.2952% | -5.6% |  |
| 2019-05-09 | STMP@2004-01-02 | STMP | 0.00524 | -55.8% | -0.2923% | 5.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.35 | -0.44 | -0.64 |

## Trials

Trials in this window, every evaluation counted: **70,940**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
