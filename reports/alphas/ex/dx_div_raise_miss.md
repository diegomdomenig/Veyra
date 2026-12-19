# dx_div_raise_miss

Missed habitual raise: at a regular ex-date where the firm raised around the same date in at least 2 of the last 3 years, the raise minus the median of those raises; held h sessions [h=63, rank].

Family D, catalogue idea CA12; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.64** |
| Sharpe, gross, unsmoothed | 0.60 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.53 / 0.48 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.67 / 0.62 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -86% / 24% / -41% |
| rank IC (1 session ahead), mean | 0.0035 |
| IC information ratio, annualised | 0.65 |
| IC t-stat (Newey-West, 10 lags) | 2.11 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 93% |
| event IC (scored names only), mean / t-stat | 0.0019 / 0.94 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.91 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.64 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.09 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.05 |
| Sharpe, net, traded one session later | 0.09 |
| Sharpe, net of the cost model ($100M) | -0.23 |
| annual return, net of 5 bps | 0.13% |
| daily turnover | 4.0% |
| cost-model cost a year | 0.96% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.25% / 0.66% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.64 | **0.53** | 0.12 | 0.00 | 0.15 |
| unsmoothed (h0) | 0.60 | 0.48 | 0.12 | 0.00 | 0.15 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.07 | 0.17 | -0.01 | -0.01 | 0.05 | 0.34 | -0.00 | 0.28 | 0.01 | -0.37 | -0.22 | -0.23 | -0.18 | 0.21 | 0.24 | -0.01 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.13 | 0.60 | -0.19% | 0.78% | 6.2% |
| 2 | 0.05 | 0.64 | 0.07% | 0.58% | 4.6% |
| 5 | 0.09 | 0.64 | 0.13% | 0.51% | 4.0% |
| 10 | 0.07 | 0.60 | 0.10% | 0.46% | 3.6% |
| 20 | -0.01 | 0.48 | -0.02% | 0.40% | 3.2% |
| 40 | -0.09 | 0.37 | -0.11% | 0.33% | 2.6% |
| 60 | -0.10 | 0.34 | -0.12% | 0.29% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.35 | 0.39 | 0.38 | 0.40 | 0.40 | 0.37 | 0.37 | 0.37 | 0.38 | 0.39 | 0.40 | 0.42 | 0.40 | 0.42 | 0.42 | 0.43 | 0.43 | 0.43 | 0.44 | 0.42 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.50 | 0.47 | -0.13 | 0.36 | -0.39 | 0.41 | -0.15 |
| 2013 | 0.06 | 0.65 | -0.09 | 0.86 | -0.09 | 0.41 | -0.26 |
| 2014 | 0.71 | 0.17 | -0.53 | 0.04 | -0.82 | 0.31 | -0.34 |
| 2015 | 0.78 | 1.54 | 1.02 | 1.59 | 0.96 | 1.73 | 1.24 |
| 2016 | -0.06 | -0.97 | -1.51 | -0.85 | -1.55 | -1.13 | -1.62 |
| 2017 | 0.30 | 1.17 | 0.45 | 1.13 | 0.24 | 1.10 | 0.44 |
| 2018 | -0.14 | 0.90 | 0.29 | 0.74 | -0.01 | 1.11 | 0.55 |
| 2019 | -0.11 | -0.35 | -0.92 | -0.43 | -1.14 | -0.37 | -0.90 |
| 2020 | 0.03 | 1.36 | 0.88 | 1.22 | 0.65 | 1.30 | 0.85 |
| 2021 | 1.45 | 1.55 | 0.85 | 1.39 | 0.53 | 1.63 | 0.97 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.64

- Top 1% of name-days: -86% of the gross P&L (24% of the absolute contributions); top 10 names: -41%.
- Returns clipped at ±30%: gross Sharpe 0.67 (return a year 0.92% against 0.90%).
- Against the market: long side 0.24% a year (Sharpe 0.12), short side 0.68% (Sharpe 0.27; positive = its names lagged the market); long share 26%. Raw: long 8.10%, short -7.20%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 5% | 0.04% | 0.05 | 0.26 |
| mid | 58% | 0.52% | 0.61 | 0.31 |
| high | 38% | 0.34% | 0.36 | 0.43 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| OKE@2004-01-02 | OKE | -0.083% | -9.2% | 2517 |
| WMB@2004-01-02 | WMB | -0.081% | -9.0% | 2517 |
| CNQ@2004-01-02 | CNQ | -0.067% | -7.5% | 2517 |
| RGR@2004-01-02 | RGR | 0.064% | 7.2% | 2517 |
| CRR@2004-01-02 | CRR | 0.062% | 6.9% | 1721 |
| BMI@2004-01-02 | BMI | -0.056% | -6.2% | 2517 |
| STT@2004-01-02 | STT | -0.056% | -6.2% | 2517 |
| SLF@2004-01-02 | SLF | -0.055% | -6.2% | 2517 |
| RGLD@2004-01-02 | RGLD | -0.051% | -5.7% | 2517 |
| WOR@2004-01-02 | WOR | -0.048% | -5.4% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-11-12 | SUSQ@2004-01-02 | SUSQ | -0.00618 | 32.5% | -0.2010% | -2.2% |  |
| 2013-09-09 | MOLX@2004-01-02 | MOLX | -0.00589 | 31.7% | -0.1863% | -2.1% |  |
| 2016-01-14 | WMB@2004-01-02 | WMB | -0.00518 | 34.4% | -0.1783% | -2.0% |  |
| 2015-07-01 | BAX@2004-01-02 | BAX | -0.00386 | -44.4% | 0.1717% | 1.9% |  |
| 2015-11-19 | STGS@2004-01-02 | SSI | -0.00550 | -30.8% | 0.1693% | 1.9% |  |
| 2017-08-09 | STS@2004-01-02 | STS | -0.00450 | 35.4% | -0.1596% | -1.8% |  |
| 2016-02-08 | WMB@2004-01-02 | WMB | -0.00449 | -34.8% | 0.1561% | 1.7% |  |
| 2012-10-22 | CAE@2004-01-02 | CASC | -0.00800 | 18.0% | -0.1437% | -1.6% |  |
| 2012-05-21 | CBE@2004-01-02 | CBE | -0.00564 | 25.1% | -0.1417% | -1.6% |  |
| 2020-03-19 | CNK@2007-04-24 | CNK | -0.00193 | 73.1% | -0.1409% | -1.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.60

- Top 1% of name-days: -95% of the gross P&L (25% of the absolute contributions); top 10 names: -32%.
- Returns clipped at ±30%: gross Sharpe 0.62 (return a year 0.87% against 0.84%).
- Against the market: long side 0.19% a year (Sharpe 0.09), short side 0.67% (Sharpe 0.27; positive = its names lagged the market); long share 22%. Raw: long 8.05%, short -7.21%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 4% | 0.04% | 0.05 | 0.26 |
| mid | 56% | 0.47% | 0.55 | 0.31 |
| high | 40% | 0.34% | 0.35 | 0.43 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| OKE@2004-01-02 | OKE | -0.085% | -10.0% | 2517 |
| WMB@2004-01-02 | WMB | -0.082% | -9.7% | 2517 |
| CRR@2004-01-02 | CRR | 0.075% | 8.9% | 1721 |
| CNQ@2004-01-02 | CNQ | -0.070% | -8.3% | 2517 |
| RGR@2004-01-02 | RGR | 0.066% | 7.8% | 2517 |
| BMI@2004-01-02 | BMI | -0.057% | -6.8% | 2517 |
| SLF@2004-01-02 | SLF | -0.056% | -6.6% | 2517 |
| STT@2004-01-02 | STT | -0.054% | -6.4% | 2517 |
| RGLD@2004-01-02 | RGLD | -0.051% | -6.1% | 2517 |
| SHW@2004-01-02 | SHW | 0.047% | 5.6% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-11-12 | SUSQ@2004-01-02 | SUSQ | -0.00652 | 32.5% | -0.2120% | -2.5% |  |
| 2013-09-09 | MOLX@2004-01-02 | MOLX | -0.00593 | 31.7% | -0.1878% | -2.2% |  |
| 2016-01-14 | WMB@2004-01-02 | WMB | -0.00507 | 34.4% | -0.1743% | -2.1% |  |
| 2015-07-01 | BAX@2004-01-02 | BAX | -0.00391 | -44.4% | 0.1737% | 2.1% |  |
| 2015-11-19 | STGS@2004-01-02 | SSI | -0.00545 | -30.8% | 0.1677% | 2.0% |  |
| 2017-08-09 | STS@2004-01-02 | STS | -0.00462 | 35.4% | -0.1636% | -1.9% |  |
| 2016-02-08 | WMB@2004-01-02 | WMB | -0.00445 | -34.8% | 0.1549% | 1.8% |  |
| 2012-10-22 | CAE@2004-01-02 | CASC | -0.00810 | 18.0% | -0.1455% | -1.7% |  |
| 2012-05-21 | CBE@2004-01-02 | CBE | -0.00575 | 25.1% | -0.1446% | -1.7% |  |
| 2020-03-19 | CNK@2007-04-24 | CNK | -0.00195 | 73.1% | -0.1422% | -1.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.40 | 0.32 | 0.20 |

## Trials

Trials in this window, every evaluation counted: **74,678**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
