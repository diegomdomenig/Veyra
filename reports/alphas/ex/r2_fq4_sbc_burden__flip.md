# r2_fq4_sbc_burden__flip

-1 where stock pay turns a TTM operating loss into an 'adjusted' profit (OI <= 0 < OI + SBC), 0 for other firms with a burden.

Family FU-Q, catalogue idea FQ4; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.59** |
| Sharpe, gross, unsmoothed | -0.59 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.51 / -0.51 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.61 / -0.61 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 264% / 28% / 55% |
| rank IC (1 session ahead), mean | -0.0018 |
| IC information ratio, annualised | -0.28 |
| IC t-stat (Newey-West, 10 lags) | -0.92 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 96% |
| event IC (scored names only), mean / t-stat | 0.0010 / 0.27 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.81 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | -0.60 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.80 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.81 |
| Sharpe, net, traded one session later | -0.79 |
| Sharpe, net of the cost model ($100M) | -1.10 |
| annual return, net of 5 bps | -2.66% |
| daily turnover | 3.2% |
| cost-model cost a year | 1.41% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.73% / -2.77% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 75% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.59 | -0.45 |
| best-gross half-life | 0 | 60 |
| Sharpe, gross, unsmoothed | -0.59 | -0.46 |
| residual Sharpe after momentum and reversal | -0.51 | -0.36 |
| Sharpe, gross, returns clipped at ±30% | -0.61 | -0.42 |
| rank IC x 100 | -0.18 | 0.38 |
| IC t-stat | -0.92 | 2.55 |
| P&L t-stat, gross, unsmoothed | -1.81 | -1.39 |
| Sharpe, gross, best-net half-life | -0.60 | -0.45 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.80 | -0.57 |
| best-net half-life | 2 | 60 |
| style R² | 0.29 | 0.45 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.59 | **-0.51** | -0.24 | 0.02 | 0.11 |
| unsmoothed (h0) | -0.59 | -0.51 | -0.24 | 0.02 | 0.11 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.10 | 0.07 | -0.25 | -0.01 | 0.03 | -0.18 | -0.29 | -0.02 | -0.26 | 0.02 | 0.33 | 0.30 | 0.35 | 0.27 | -0.28 | 0.29 | -1.04 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.81 | -0.59 | -2.69% | 0.47% | 3.7% |
| 2 | -0.80 | -0.60 | -2.66% | 0.40% | 3.2% |
| 5 | -0.80 | -0.62 | -2.69% | 0.38% | 3.0% |
| 10 | -0.82 | -0.63 | -2.73% | 0.37% | 2.9% |
| 20 | -0.81 | -0.63 | -2.69% | 0.36% | 2.8% |
| 40 | -0.82 | -0.63 | -2.68% | 0.35% | 2.8% |
| 60 | -0.81 | -0.62 | -2.63% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.18 | -0.18 | -0.18 | -0.17 | -0.17 | -0.18 | -0.18 | -0.19 | -0.19 | -0.19 | -0.20 | -0.23 | -0.22 | -0.22 | -0.23 | -0.23 | -0.24 | -0.25 | -0.24 | -0.23 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.98 | -0.33 | -0.57 | -0.33 | -0.57 | -0.39 | -0.61 |
| 2013 | -0.62 | -0.58 | -0.84 | -0.58 | -0.84 | -0.42 | -0.65 |
| 2014 | -1.02 | -1.45 | -1.69 | -1.45 | -1.69 | -1.39 | -1.60 |
| 2015 | -0.54 | -0.30 | -0.54 | -0.30 | -0.54 | -0.38 | -0.59 |
| 2016 | 0.42 | 1.01 | 0.80 | 1.01 | 0.80 | 0.95 | 0.76 |
| 2017 | 0.35 | -0.10 | -0.34 | -0.10 | -0.34 | -0.18 | -0.39 |
| 2018 | 0.57 | -2.74 | -2.96 | -2.74 | -2.96 | -2.69 | -2.89 |
| 2019 | 0.86 | 0.31 | 0.09 | 0.31 | 0.09 | 0.33 | 0.14 |
| 2020 | 0.17 | -2.18 | -2.34 | -2.18 | -2.34 | -2.16 | -2.31 |
| 2021 | -1.05 | 1.23 | 1.00 | 1.23 | 1.00 | 1.12 | 0.91 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.59

- Top 1% of name-days: 264% of the gross P&L (28% of the absolute contributions); top 10 names: 55%.
- Returns clipped at ±30%: gross Sharpe -0.61 (return a year -1.99% against -1.96%).
- Against the market: long side 0.75% a year (Sharpe 0.32), short side -2.74% (Sharpe -0.59; positive = its names lagged the market); long share -38%. Raw: long 8.61%, short -10.58%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 39% | -0.76% | -0.41 | 0.36 |
| mid | 49% | -0.96% | -0.57 | 0.34 |
| high | 12% | -0.24% | -0.14 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CRM@2004-06-23 | CRM | -0.245% | 12.5% | 2517 |
| PANW@2012-07-20 | PANW | -0.209% | 10.6% | 2081 |
| RNG@2013-09-27 | RNG | -0.170% | 8.6% | 1616 |
| ABFS@2004-01-02 | ARCB | -0.157% | 8.0% | 2517 |
| OEH@2004-01-02 |  | -0.154% | 7.8% | 1843 |
| DXCM@2005-04-14 | DXCM | -0.134% | 6.8% | 2480 |
| BMRN@2004-01-02 | BMRN | -0.134% | 6.8% | 2517 |
| ELX@2004-01-02 | ELX | -0.134% | 6.8% | 691 |
| PCX@2007-11-01 | PCX | 0.133% | -6.8% | 105 |
| OIS@2004-01-02 | OIS | 0.129% | -6.6% | 2041 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-12-05 | MMR@2004-01-02 | MMR | -0.01109 | 87.0% | -0.9651% | 4.9% |  |
| 2013-07-01 | ONXX@2004-01-02 | ONXX | -0.01076 | 51.3% | -0.5515% | 2.8% |  |
| 2012-01-27 | ELX@2004-01-02 | ELX | -0.03523 | 15.0% | -0.5282% | 2.7% |  |
| 2016-06-27 | HTWR@2009-02-25 | HTWR | -0.00541 | 92.8% | -0.5017% | 2.6% |  |
| 2012-01-10 | ELX@2004-01-02 | ELX | -0.03573 | 13.3% | -0.4739% | 2.4% |  |
| 2013-04-09 | FSLR@2006-11-17 | FSLR | -0.00999 | 45.5% | -0.4550% | 2.3% |  |
| 2014-12-17 | VOLC@2006-06-15 | VOLC | -0.00766 | 55.3% | -0.4232% | 2.2% |  |
| 2017-05-02 | ANGI@2011-11-17 | ANGI | -0.00683 | 61.5% | -0.4199% | 2.1% |  |
| 2012-11-06 | SREV@2011-03-25 | SREV | -0.01106 | -37.9% | 0.4195% | -2.1% |  |
| 2012-08-01 | SREV@2011-03-25 | SREV | -0.01407 | -29.3% | 0.4116% | -2.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.35 | -0.23 | 0.16 |

## Trials

Trials in this window, every evaluation counted: **55,344**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
