# dx_cfo_surprise_late10q

EA15 (seasonal CFO surprise over its own std, from the session the 10-Q/10-K value is available, held h) kept only when the earnings release came more than 3 sessions earlier, i.e. the cash-flow statement is new information (catalogue section 4, interaction 5) [h=40, rank].

Family D, catalogue idea EA15x4.5; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.47** |
| Sharpe, gross, unsmoothed | 0.47 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.33 / 0.33 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.50 / 0.50 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -90% / 21% / -3% |
| rank IC (1 session ahead), mean | -0.0005 |
| IC information ratio, annualised | -0.17 |
| IC t-stat (Newey-West, 10 lags) | -0.56 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 77% |
| event IC (scored names only), mean / t-stat | 0.0097 / 6.90 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.57 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.42 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.06 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.85 |
| Sharpe, net, traded one session later | -0.07 |
| Sharpe, net of the cost model ($100M) | -0.42 |
| annual return, net of 5 bps | -0.08% |
| daily turnover | 2.9% |
| cost-model cost a year | 0.83% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.15% / -0.61% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.47 | **0.33** | 0.12 | 0.01 | 0.15 |
| unsmoothed (h0) | 0.47 | 0.33 | 0.12 | 0.01 | 0.15 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.14 | 0.03 | 0.03 | -0.01 | -0.12 | 0.42 | -0.02 | 0.23 | 0.11 | -0.21 | -0.24 | -0.04 | -0.17 | 0.27 | 0.28 | -0.28 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.85 | 0.47 | -1.23% | 1.65% | 13.1% |
| 2 | -0.92 | 0.06 | -1.27% | 1.11% | 8.8% |
| 5 | -0.86 | -0.05 | -1.14% | 0.83% | 6.6% |
| 10 | -0.62 | 0.07 | -0.78% | 0.62% | 4.9% |
| 20 | -0.34 | 0.24 | -0.43% | 0.48% | 3.8% |
| 40 | -0.13 | 0.38 | -0.17% | 0.40% | 3.2% |
| 60 | -0.06 | 0.42 | -0.08% | 0.37% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.05 | -0.13 | -0.16 | -0.14 | -0.13 | -0.17 | -0.21 | -0.21 | -0.24 | -0.21 | -0.18 | -0.21 | -0.15 | -0.18 | -0.17 | -0.17 | -0.15 | -0.14 | -0.16 | -0.20 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.06 | 0.76 | -0.80 | 0.76 | -0.80 | 0.37 | -0.22 |
| 2013 | -0.10 | -2.07 | -3.90 | -2.07 | -3.90 | -2.10 | -2.69 |
| 2014 | -0.04 | -0.08 | -1.76 | -0.08 | -1.76 | -0.05 | -0.63 |
| 2015 | 0.35 | 2.09 | 0.76 | 2.09 | 0.76 | 1.90 | 1.44 |
| 2016 | 0.27 | 0.67 | -0.78 | 0.67 | -0.78 | -0.02 | -0.47 |
| 2017 | -0.53 | 2.76 | 1.18 | 2.76 | 1.18 | 0.95 | 0.47 |
| 2018 | -0.03 | 1.98 | 0.53 | 1.98 | 0.53 | 0.16 | -0.32 |
| 2019 | -0.57 | 0.13 | -1.48 | 0.13 | -1.48 | -0.50 | -1.04 |
| 2020 | -0.52 | -1.84 | -2.63 | -1.84 | -2.63 | -0.52 | -0.93 |
| 2021 | 0.60 | 1.68 | 0.46 | 1.68 | 0.46 | 3.27 | 2.84 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.47

- Top 1% of name-days: -90% of the gross P&L (21% of the absolute contributions); top 10 names: -3%.
- Returns clipped at ±30%: gross Sharpe 0.50 (return a year 0.70% against 0.68%).
- Against the market: long side 0.74% a year (Sharpe 0.42), short side -0.06% (Sharpe -0.03; positive = its names lagged the market); long share 108%. Raw: long 8.62%, short -7.94%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 54% | 0.37% | 0.42 | 0.30 |
| mid | 9% | 0.06% | 0.06 | 0.30 |
| high | 37% | 0.25% | 0.27 | 0.40 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| HIBB@2004-01-02 | HIBB | -0.075% | -11.0% | 2517 |
| AMAT@2004-01-02 | AMAT | 0.059% | 8.7% | 2517 |
| DOMO@2018-06-29 | DOMO | 0.058% | 8.5% | 632 |
| PVH@2004-01-02 | PVH | -0.056% | -8.3% | 2517 |
| KMX@2004-01-02 | KMX | -0.055% | -8.1% | 2517 |
| FL@2004-01-02 | FL | -0.055% | -8.0% | 2517 |
| VEEV@2013-10-16 | VEEV | 0.052% | 7.7% | 1826 |
| ABMD@2004-01-02 | ABMD | 0.052% | 7.7% | 2515 |
| PETS@2004-01-23 | PETS | -0.052% | -7.7% | 2517 |
| ADSK@2004-01-02 | ADSK | 0.052% | 7.6% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-10-08 | EV@2004-01-02 | EV | -0.00666 | 48.1% | -0.3207% | -4.7% |  |
| 2018-10-29 | RHAT@2004-01-02 | RHT | -0.00687 | 45.4% | -0.3118% | -4.6% |  |
| 2012-04-30 | BKS@2004-01-02 | BKS | -0.00484 | 51.7% | -0.2503% | -3.7% |  |
| 2015-10-27 | RAD@2004-01-02 | RAD | -0.00573 | 42.6% | -0.2439% | -3.6% |  |
| 2015-11-02 | HPQ@2004-01-02 | HPQ | -0.00495 | -48.7% | 0.2410% | 3.6% |  |
| 2021-01-28 | PETS@2004-01-23 | PETS | 0.00881 | -26.4% | -0.2322% | -3.4% |  |
| 2018-07-17 | APPY@2007-08-28 | RIOT | -0.00588 | 37.6% | -0.2214% | -3.3% |  |
| 2020-10-12 | DDS@2004-01-02 | DDS | -0.00771 | 27.0% | -0.2083% | -3.1% |  |
| 2016-01-11 | TMSTw@2014-06-19 | TMST | -0.00506 | -41.2% | 0.2083% | 3.1% |  |
| 2017-07-24 | HIBB@2004-01-02 | HIBB | 0.00613 | -33.5% | -0.2054% | -3.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.06 | -0.07 | -0.06 |

## Trials

Trials in this window, every evaluation counted: **78,290**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
