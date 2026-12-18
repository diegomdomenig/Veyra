# r2_fc8_profit_trend__q12

Gross-profit slope over 12 quarters with quarter-of-year intercepts (FC8 d; reads 13 quarters, blanked past the 4-year cap).

Family FU-C, catalogue idea FC8; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.39** |
| Sharpe, gross, unsmoothed | 0.28 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.30 / 0.18 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.43 / 0.31 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 30% / 16% / -22% |
| rank IC (1 session ahead), mean | 0.0023 |
| IC information ratio, annualised | 0.76 |
| IC t-stat (Newey-West, 10 lags) | 2.13 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0023 / 1.85 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.80 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.39 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.13 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.13 |
| Sharpe, net, traded one session later | 0.18 |
| Sharpe, net of the cost model ($100M) | -0.13 |
| annual return, net of 5 bps | 0.29% |
| daily turnover | 2.7% |
| cost-model cost a year | 0.91% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.93% / -0.05% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 43% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.84.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.39 | 0.20 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.28 | 0.08 |
| residual Sharpe after momentum and reversal | 0.30 | 0.14 |
| Sharpe, gross, returns clipped at ±30% | 0.43 | 0.24 |
| rank IC x 100 | 0.23 | 0.26 |
| IC t-stat | 2.13 | 2.20 |
| P&L t-stat, gross, unsmoothed | 0.80 | 0.26 |
| Sharpe, gross, best-net half-life | 0.39 | 0.20 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.13 | -0.02 |
| best-net half-life | 60 | 60 |
| style R² | 0.05 | 0.09 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.39 | **0.30** | 0.06 | 0.04 | 0.02 |
| unsmoothed (h0) | 0.28 | 0.18 | 0.08 | 0.04 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.06 | 0.02 | 0.01 | 0.01 | 0.01 | 0.01 | 0.13 | -0.06 | 0.15 | -0.04 | 0.03 | -0.04 | -0.01 | -0.04 | 0.09 | 0.05 | -0.06 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.01 | 0.28 | -0.02% | 0.44% | 3.5% |
| 2 | 0.01 | 0.27 | 0.02% | 0.38% | 3.0% |
| 5 | -0.00 | 0.25 | -0.01% | 0.36% | 2.9% |
| 10 | -0.01 | 0.24 | -0.03% | 0.35% | 2.8% |
| 20 | 0.02 | 0.28 | 0.05% | 0.35% | 2.8% |
| 40 | 0.09 | 0.36 | 0.21% | 0.35% | 2.8% |
| 60 | 0.13 | 0.39 | 0.29% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.23 | 0.24 | 0.24 | 0.25 | 0.24 | 0.25 | 0.25 | 0.26 | 0.25 | 0.24 | 0.23 | 0.26 | 0.25 | 0.25 | 0.25 | 0.25 | 0.24 | 0.25 | 0.24 | 0.25 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.05 | 0.28 | 0.06 | -0.07 | -0.32 | 0.28 | 0.06 |
| 2013 | 0.34 | 0.22 | -0.11 | 0.48 | 0.08 | 0.22 | -0.11 |
| 2014 | 0.66 | 2.28 | 1.90 | 2.74 | 2.30 | 2.28 | 1.90 |
| 2015 | 0.92 | 2.42 | 2.11 | 1.74 | 1.39 | 2.42 | 2.11 |
| 2016 | 0.03 | -0.48 | -0.79 | -0.38 | -0.73 | -0.48 | -0.79 |
| 2017 | 0.33 | 0.35 | 0.06 | 0.25 | -0.07 | 0.35 | 0.06 |
| 2018 | 0.17 | 0.67 | 0.37 | 0.79 | 0.43 | 0.67 | 0.37 |
| 2019 | -0.09 | 0.31 | -0.06 | -0.62 | -1.04 | 0.31 | -0.06 |
| 2020 | -0.74 | -1.35 | -1.62 | -2.02 | -2.30 | -1.35 | -1.62 |
| 2021 | 0.55 | 0.80 | 0.53 | 2.13 | 1.83 | 0.80 | 0.53 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.39

- Top 1% of name-days: 30% of the gross P&L (16% of the absolute contributions); top 10 names: -22%.
- Returns clipped at ±30%: gross Sharpe 0.43 (return a year 0.95% against 0.87%).
- Against the market: long side 0.93% a year (Sharpe 0.43), short side -0.05% (Sharpe -0.02; positive = its names lagged the market); long share 105%. Raw: long 8.80%, short -7.93%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -7% | -0.06% | -0.06 | 0.28 |
| mid | 37% | 0.32% | 0.25 | 0.30 |
| high | 70% | 0.61% | 0.36 | 0.42 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GPS@2004-01-02 | GPS | -0.270% | -31.0% | 2517 |
| TGT@2004-01-02 | TGT | 0.232% | 26.6% | 1842 |
| FD@2004-01-02 | M | 0.226% | 26.0% | 2496 |
| JNY@2004-01-02 |  | -0.206% | -23.7% | 585 |
| BBY@2004-01-02 | BBY | 0.194% | 22.3% | 1991 |
| VFC@2004-01-02 | VFC | 0.148% | 16.9% | 2517 |
| SHW@2004-01-02 | SHW | -0.132% | -15.2% | 2517 |
| WMT@2004-01-02 | WMT | -0.132% | -15.1% | 2517 |
| ERTS@2004-01-02 | EA | -0.128% | -14.7% | 2415 |
| NFLX@2004-01-02 | NFLX | -0.120% | -13.7% | 2094 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-01-26 | JCP@2004-01-02 | JCP | -0.07150 | 18.8% | -1.3432% | -15.4% |  |
| 2012-02-03 | KSS@2004-01-02 | KSS | -0.15480 | 4.9% | -0.7613% | -8.7% |  |
| 2012-02-23 | KSS@2004-01-02 | KSS | -0.12266 | -5.9% | 0.7239% | 8.3% |  |
| 2012-05-02 | RRD@2004-03-01 | RRD | 0.10471 | -6.9% | -0.7184% | -8.3% |  |
| 2012-02-21 | WMT@2004-01-02 | WMT | -0.17458 | -3.9% | 0.6734% | 7.7% |  |
| 2012-03-29 | BBY@2004-01-02 | BBY | -0.09645 | -6.9% | 0.6703% | 7.7% |  |
| 2012-01-05 | TGT@2004-01-02 | TGT | 0.21799 | -3.0% | -0.6496% | -7.5% |  |
| 2012-02-02 | GPS@2004-01-02 | GPS | -0.05718 | 10.6% | -0.6086% | -7.0% |  |
| 2012-01-05 | FD@2004-01-02 | M | 0.15084 | 3.9% | 0.5867% | 6.7% |  |
| 2012-07-19 | ERTS@2004-01-02 | EA | 0.08440 | 6.7% | 0.5651% | 6.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.28

- Top 1% of name-days: 41% of the gross P&L (16% of the absolute contributions); top 10 names: -32%.
- Returns clipped at ±30%: gross Sharpe 0.31 (return a year 0.73% against 0.67%).
- Against the market: long side 0.95% a year (Sharpe 0.42), short side -0.27% (Sharpe -0.11; positive = its names lagged the market); long share 139%. Raw: long 8.82%, short -8.14%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -12% | -0.08% | -0.09 | 0.28 |
| mid | 41% | 0.28% | 0.21 | 0.30 |
| high | 71% | 0.48% | 0.26 | 0.42 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GPS@2004-01-02 | GPS | -0.399% | -59.4% | 2517 |
| JNY@2004-01-02 |  | -0.230% | -34.1% | 585 |
| VFC@2004-01-02 | VFC | 0.205% | 30.5% | 2517 |
| SHW@2004-01-02 | SHW | -0.187% | -27.7% | 2517 |
| TGT@2004-01-02 | TGT | 0.185% | 27.5% | 1602 |
| LTD@2004-01-02 |  | 0.168% | 25.0% | 2433 |
| BBY@2004-01-02 | BBY | 0.167% | 24.8% | 1871 |
| NFLX@2004-01-02 | NFLX | -0.121% | -18.0% | 1395 |
| ERTS@2004-01-02 | EA | -0.115% | -17.1% | 2415 |
| FD@2004-01-02 | M | 0.113% | 16.8% | 2496 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-01-26 | JCP@2004-01-02 | JCP | -0.09275 | 18.8% | -1.7425% | -25.9% |  |
| 2012-05-16 | JCP@2004-01-02 | JCP | -0.05339 | -19.7% | 1.0527% | 15.7% |  |
| 2012-02-02 | GPS@2004-01-02 | GPS | -0.09672 | 10.6% | -1.0293% | -15.3% |  |
| 2012-03-29 | BBY@2004-01-02 | BBY | -0.11293 | -6.9% | 0.7849% | 11.7% |  |
| 2012-02-03 | JNY@2004-01-02 | JNY | -0.07965 | 8.5% | -0.6777% | -10.1% |  |
| 2012-03-15 | BBY@2004-01-02 | BBY | -0.12590 | 5.4% | -0.6737% | -10.0% |  |
| 2012-02-21 | WMT@2004-01-02 | WMT | -0.17282 | -3.9% | 0.6666% | 9.9% |  |
| 2012-04-10 | BBY@2004-01-02 | BBY | -0.10971 | -5.9% | 0.6442% | 9.6% |  |
| 2012-02-08 | JNY@2004-01-02 | JNY | -0.09646 | 6.6% | -0.6370% | -9.5% |  |
| 2012-03-22 | RRD@2004-03-01 | RRD | 0.13568 | -4.4% | -0.6005% | -8.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.03 | 0.41 | 0.24 |

## Trials

Trials in this window, every evaluation counted: **38,824**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
