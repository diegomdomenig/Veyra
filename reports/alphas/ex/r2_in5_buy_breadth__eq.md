# r2_in5_buy_breadth__eq

IN5: how many insiders are buying. NB = distinct officers and directors (people) with a discretionary open-market purchase owner-day of at least $10,000 (IN1's EV_BUY: code P, no 10b5-1 flag, priced within 20% of the close) known in the last W sessions; ROSTER = officers and directors with a Form 3/4/5 known in the 400 days up to t (every buyer counted once); score NB / sqrt(ROSTER + 1) where NB >= 2; W = 30 sessions.

Family IN, catalogue idea IN5; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.21** |
| Sharpe, gross, unsmoothed | -0.21 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.17 / -0.17 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.14 / -0.14 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -756% / 38% / -165% |
| rank IC (1 session ahead), mean | 0.0032 |
| IC information ratio, annualised | 0.49 |
| IC t-stat (Newey-West, 10 lags) | 1.37 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | 0.0069 / 1.56 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.66 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.25 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.49 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.88 |
| Sharpe, net, traded one session later | -0.50 |
| Sharpe, net of the cost model ($100M) | -0.84 |
| annual return, net of 5 bps | -1.21% |
| daily turnover | 2.8% |
| cost-model cost a year | 1.21% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.63% / -0.01% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 72% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.83.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.21 | -0.02 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | -0.21 | -0.02 |
| residual Sharpe after momentum and reversal | -0.17 | -0.16 |
| Sharpe, gross, returns clipped at ±30% | -0.14 | -0.01 |
| rank IC x 100 | 0.32 | -0.06 |
| IC t-stat | 1.37 | -0.39 |
| P&L t-stat, gross, unsmoothed | -0.66 | -0.06 |
| Sharpe, gross, best-net half-life | -0.25 | -0.03 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.49 | -0.19 |
| best-net half-life | 60 | 60 |
| style R² | 0.41 | 0.66 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.21 | **-0.17** | -0.17 | 0.06 | 0.11 |
| unsmoothed (h0) | -0.21 | -0.17 | -0.17 | 0.06 | 0.11 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.19 | 0.20 | -0.16 | -0.07 | 0.05 | 0.00 | -0.47 | -0.07 | -0.33 | -0.04 | 0.33 | 0.38 | 0.30 | 0.41 | -0.21 | 0.41 | -0.82 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.88 | -0.21 | -2.16% | 1.47% | 11.7% |
| 2 | -1.02 | -0.51 | -2.60% | 1.09% | 8.7% |
| 5 | -0.81 | -0.40 | -2.20% | 0.90% | 7.2% |
| 10 | -0.56 | -0.23 | -1.58% | 0.70% | 5.6% |
| 20 | -0.56 | -0.29 | -1.52% | 0.48% | 3.8% |
| 40 | -0.50 | -0.25 | -1.27% | 0.38% | 3.0% |
| 60 | -0.49 | -0.25 | -1.21% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.32 | 0.42 | 0.44 | 0.35 | 0.33 | 0.35 | 0.43 | 0.54 | 0.64 | 0.63 | 0.72 | 0.74 | 0.75 | 0.71 | 0.72 | 0.71 | 0.60 | 0.60 | 0.61 | 0.60 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.42 | 0.01 | -0.80 | 0.01 | -0.80 | 0.54 | 0.22 |
| 2013 | -0.21 | 0.71 | -0.17 | 0.71 | -0.17 | -0.29 | -0.61 |
| 2014 | 0.54 | -1.12 | -1.69 | -1.12 | -1.69 | -0.78 | -1.04 |
| 2015 | 0.69 | -2.27 | -2.87 | -2.27 | -2.87 | -1.74 | -1.94 |
| 2016 | -1.41 | 0.43 | -0.18 | 0.43 | -0.18 | 1.36 | 1.11 |
| 2017 | 0.44 | 1.42 | 0.75 | 1.42 | 0.75 | -1.02 | -1.30 |
| 2018 | 0.49 | -0.62 | -1.54 | -0.62 | -1.54 | -0.79 | -1.05 |
| 2019 | 0.88 | 0.47 | -0.39 | 0.47 | -0.39 | 1.39 | 1.14 |
| 2020 | 0.81 | -0.38 | -0.95 | -0.38 | -0.95 | -0.57 | -0.77 |
| 2021 | 0.47 | 0.32 | -0.22 | 0.32 | -0.22 | 0.06 | -0.20 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.21

- Top 1% of name-days: -756% of the gross P&L (38% of the absolute contributions); top 10 names: -165%.
- Returns clipped at ±30%: gross Sharpe -0.14 (return a year -0.34% against -0.51%).
- Against the market: long side -0.56% a year (Sharpe -0.16), short side 0.03% (Sharpe 0.01; positive = its names lagged the market); long share 106%. Raw: long 6.11%, short -6.62%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -77% | 0.40% | 0.26 | 0.26 |
| mid | 153% | -0.78% | -0.47 | 0.23 |
| high | 24% | -0.12% | -0.10 | 0.22 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ASPS@2009-08-10 | ASPS | 0.138% | -27.1% | 1644 |
| VRX@2004-01-02 | BHC | 0.126% | -24.7% | 1806 |
| MAXR@2017-10-10 | MAXR | 0.125% | -24.6% | 530 |
| GMCR@2004-01-02 |  | -0.117% | 22.9% | 761 |
| MTDR@2012-02-02 | MTDR | 0.100% | -19.6% | 1444 |
| FNB@2004-01-02 | FNB | 0.097% | -19.0% | 1806 |
| HEES@2006-01-31 | HEES | 0.096% | -18.9% | 1737 |
| CWEI@2004-01-02 | CWEI | 0.093% | -18.3% | 943 |
| CWH@2016-10-07 | CWH | 0.091% | -17.8% | 779 |
| PFS@2004-01-02 | PFS | 0.089% | -17.5% | 1806 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-06-02 | BBBY@2004-01-02 | BBBY | 0.01563 | 62.1% | 0.9707% | -19.1% |  |
| 2016-04-21 | AVII@2004-01-02 | SRPT | 0.01694 | -44.1% | -0.7469% | 14.7% |  |
| 2015-08-03 | BKS@2004-01-02 | BKS | 0.02120 | -34.4% | -0.7298% | 14.3% |  |
| 2020-11-09 | MTDR@2012-02-02 | MTDR | 0.02341 | 28.4% | 0.6647% | -13.0% |  |
| 2016-04-22 | AVII@2004-01-02 | SRPT | 0.01792 | 35.7% | 0.6390% | -12.5% |  |
| 2016-04-07 | RLYP@2013-11-15 | RLYP | 0.00822 | 67.6% | 0.5554% | -10.9% |  |
| 2015-07-30 | HEES@2006-01-31 | HEES | 0.02282 | 23.6% | 0.5380% | -10.6% |  |
| 2019-11-19 | ATNX@2017-06-14 | ATNX | 0.01387 | 35.7% | 0.4948% | -9.7% |  |
| 2016-04-26 | AVII@2004-01-02 | SRPT | 0.01846 | -26.3% | -0.4854% | 9.5% |  |
| 2013-07-02 | ACHN@2006-10-26 | ACHN | 0.01896 | -25.1% | -0.4762% | 9.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.35 | 0.28 | 0.42 |

## Trials

Trials in this window, every evaluation counted: **31,768**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
