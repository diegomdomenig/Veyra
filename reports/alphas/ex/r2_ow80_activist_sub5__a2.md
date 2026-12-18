# r2_ow80_activist_sub5__a2

13F positions of point-in-time activists (13D filers with at least 3 subject companies with an original activist 13D known in the last 1,000 sessions) with 1% <= Own < 5%, w >= 2%, shares not reduced, no live 13D/G stake: X = sum Own (1 + 1{shares up >= 20%}), held until the filer's next report; A(t): at least 2 subjects, any 13D intent.

Family OW, catalogue idea OW80; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.30** |
| Sharpe, gross, unsmoothed | -0.30 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.37 / -0.37 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.29 / -0.29 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -712% / 30% / -81% |
| rank IC (1 session ahead), mean | -0.0057 |
| IC information ratio, annualised | -1.18 |
| IC t-stat (Newey-West, 10 lags) | -4.02 |
| years with positive IC | 10% |
| share of names scored exactly 0 (sparse above 50%) | 96% |
| event IC (scored names only), mean / t-stat | -0.0038 / -1.53 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.99 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | -0.33 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.63 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.63 |
| Sharpe, net, traded one session later | -0.64 |
| Sharpe, net of the cost model ($100M) | -0.92 |
| annual return, net of 5 bps | -1.39% |
| daily turnover | 3.3% |
| cost-model cost a year | 1.06% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.01% / -0.70% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.30 | -0.14 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | -0.30 | -0.14 |
| residual Sharpe after momentum and reversal | -0.37 | -0.19 |
| Sharpe, gross, returns clipped at ±30% | -0.29 | -0.10 |
| rank IC x 100 | -0.57 | -0.27 |
| IC t-stat | -4.02 | -1.91 |
| P&L t-stat, gross, unsmoothed | -0.99 | -0.44 |
| Sharpe, gross, best-net half-life | -0.33 | -0.14 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.63 | -0.41 |
| best-net half-life | 2 | 0 |
| style R² | 0.11 | 0.15 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.30 | **-0.37** | -0.06 | 0.08 | 0.04 |
| unsmoothed (h0) | -0.30 | -0.37 | -0.06 | 0.08 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.02 | 0.01 | 0.02 | -0.04 | 0.16 | -0.16 | -0.14 | -0.04 | 0.03 | -0.06 | 0.09 | 0.03 | 0.15 | 0.03 | 0.11 | -0.88 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.63 | -0.30 | -1.39% | 0.48% | 3.8% |
| 2 | -0.63 | -0.33 | -1.39% | 0.41% | 3.3% |
| 5 | -0.63 | -0.35 | -1.40% | 0.38% | 3.0% |
| 10 | -0.64 | -0.36 | -1.39% | 0.36% | 2.9% |
| 20 | -0.64 | -0.37 | -1.35% | 0.33% | 2.6% |
| 40 | -0.66 | -0.39 | -1.34% | 0.30% | 2.4% |
| 60 | -0.70 | -0.43 | -1.38% | 0.28% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.57 | -0.56 | -0.57 | -0.56 | -0.56 | -0.58 | -0.57 | -0.56 | -0.57 | -0.55 | -0.56 | -0.54 | -0.54 | -0.56 | -0.56 | -0.55 | -0.56 | -0.59 | -0.58 | -0.56 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.44 | 0.68 | 0.26 | 0.68 | 0.26 | 0.71 | 0.33 |
| 2013 | -0.76 | 0.39 | -0.01 | 0.39 | -0.01 | 0.52 | 0.15 |
| 2014 | -0.71 | 0.06 | -0.32 | 0.06 | -0.32 | 0.20 | -0.14 |
| 2015 | -0.64 | -0.57 | -0.91 | -0.57 | -0.91 | -0.77 | -1.07 |
| 2016 | 0.08 | -1.13 | -1.45 | -1.13 | -1.45 | -1.30 | -1.60 |
| 2017 | -0.39 | -0.64 | -1.02 | -0.64 | -1.02 | -0.61 | -0.96 |
| 2018 | -0.88 | -0.31 | -0.74 | -0.31 | -0.74 | -0.31 | -0.72 |
| 2019 | -0.36 | 0.27 | -0.04 | 0.27 | -0.04 | 0.37 | 0.07 |
| 2020 | -1.34 | -0.41 | -0.65 | -0.41 | -0.65 | -0.45 | -0.67 |
| 2021 | -0.23 | -0.98 | -1.30 | -0.98 | -1.30 | -1.14 | -1.43 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.30

- Top 1% of name-days: -712% of the gross P&L (30% of the absolute contributions); top 10 names: -81%.
- Returns clipped at ±30%: gross Sharpe -0.29 (return a year -0.62% against -0.67%).
- Against the market: long side 0.08% a year (Sharpe 0.03), short side -0.71% (Sharpe -0.67; positive = its names lagged the market); long share -12%. Raw: long 7.90%, short -8.57%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 111% | -0.74% | -0.43 | 0.23 |
| mid | -53% | 0.35% | 0.20 | 0.34 |
| high | 41% | -0.28% | -0.20 | 0.43 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RUBI@2014-04-02 | MGNI | 0.174% | -26.1% | 944 |
| VRX@2004-01-02 | BHC | -0.143% | 21.5% | 2517 |
| WFR@2004-01-02 | SUNE | -0.115% | 17.3% | 671 |
| TSAI@2004-01-02 | ACIW | 0.100% | -15.0% | 2517 |
| STZ@2004-01-02 | STZ | 0.099% | -14.8% | 2517 |
| PETD@2004-01-02 | PDCE | 0.093% | -13.9% | 2517 |
| ALLK@2018-07-19 | ALLK | 0.089% | -13.3% | 610 |
| HZNP@2011-07-28 | HZNP | 0.082% | -12.3% | 2016 |
| VG@2006-05-24 | VG | 0.081% | -12.2% | 1490 |
| SFLY@2006-09-29 |  | 0.081% | -12.2% | 1949 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00834 | 98.0% | 0.8175% | -12.3% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00656 | 110.5% | 0.7250% | -10.9% |  |
| 2016-06-27 | HTWR@2009-02-25 | HTWR | 0.00535 | 92.8% | 0.4959% | -7.4% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | 0.00562 | 86.9% | 0.4881% | -7.3% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | 0.00555 | 74.6% | 0.4143% | -6.2% |  |
| 2012-07-18 | MVSN@2004-01-02 | ROVI | 0.00836 | -43.3% | -0.3619% | 5.4% |  |
| 2020-03-13 | EXTN@2015-11-04 | EXTN | 0.00593 | 55.7% | 0.3303% | -5.0% |  |
| 2020-03-10 | CY@2004-01-02 | CY | 0.00646 | 48.9% | 0.3157% | -4.7% |  |
| 2013-02-14 | STZ@2004-01-02 | STZ | 0.00845 | 37.2% | 0.3147% | -4.7% |  |
| 2012-10-31 | WRNC@2004-01-02 | WRC | 0.00810 | 38.7% | 0.3136% | -4.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.38 | -0.46 | -0.69 |

## Trials

Trials in this window, every evaluation counted: **70,842**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
