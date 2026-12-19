# r2_an1_rc_quiet_signed__muted_h5

As muted, DECAY 5.

Family AN, catalogue idea AN1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.90** |
| Sharpe, gross, unsmoothed | 0.90 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.80 / 0.80 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.90 / 0.90 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -4% / 13% / -36% |
| rank IC (1 session ahead), mean | 0.0015 |
| IC information ratio, annualised | 1.17 |
| IC t-stat (Newey-West, 10 lags) | 2.85 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0138 / 3.17 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.65 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.52 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.08 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.21 |
| Sharpe, net, traded one session later | -0.02 |
| Sharpe, net of the cost model ($100M) | -0.80 |
| annual return, net of 5 bps | 0.26% |
| daily turnover | 9.9% |
| cost-model cost a year | 4.27% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.71% / 1.03% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 63% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.76.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.90 | 0.59 |
| best-gross half-life | 0 | 20 |
| Sharpe, gross, unsmoothed | 0.90 | 0.16 |
| residual Sharpe after momentum and reversal | 0.80 | 0.46 |
| Sharpe, gross, returns clipped at ±30% | 0.90 | 0.64 |
| rank IC x 100 | 0.15 | 0.05 |
| IC t-stat | 2.85 | 0.85 |
| P&L t-stat, gross, unsmoothed | 2.65 | 0.53 |
| Sharpe, gross, best-net half-life | 0.52 | 0.59 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.08 | 0.28 |
| best-net half-life | 10 | 20 |
| style R² | 0.04 | 0.09 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.90 | **0.80** | -0.04 | 0.25 | 0.03 |
| unsmoothed (h0) | 0.90 | 0.80 | -0.04 | 0.25 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.13 | 0.09 | 0.05 | -0.01 | 0.01 | 0.04 | -0.03 | -0.18 | 0.01 | -0.09 | -0.00 | 0.01 | 0.01 | 0.00 | 0.03 | 0.04 | -0.12 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.21 | 0.90 | -1.23% | 6.46% | 51.3% |
| 2 | -0.35 | 0.30 | -2.19% | 3.85% | 30.5% |
| 5 | -0.26 | 0.23 | -1.35% | 2.29% | 18.2% |
| 10 | 0.08 | 0.52 | 0.26% | 1.25% | 9.9% |
| 20 | -0.02 | 0.37 | -0.06% | 0.77% | 6.1% |
| 40 | -0.14 | 0.23 | -0.29% | 0.54% | 4.3% |
| 60 | -0.25 | 0.11 | -0.50% | 0.47% | 3.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.15 | 0.09 | 0.04 | 0.04 | -0.10 | 0.04 | -0.05 | 0.04 | 0.00 | -0.02 | 0.01 | 0.06 | 0.14 | 0.11 | 0.07 | 0.09 | -0.04 | -0.05 | -0.03 | 0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.34 | 0.50 | -0.61 | 0.50 | -0.61 | 1.24 | 0.83 |
| 2013 | 0.11 | 0.56 | -1.28 | 0.56 | -1.28 | -0.19 | -0.83 |
| 2014 | 0.13 | 0.02 | -0.88 | 0.02 | -0.88 | -0.58 | -0.98 |
| 2015 | 0.08 | 0.01 | -1.20 | 0.01 | -1.20 | 0.29 | -0.18 |
| 2016 | 0.08 | 0.70 | -0.65 | 0.70 | -0.65 | 0.16 | -0.28 |
| 2017 | 0.17 | 1.19 | 0.10 | 1.19 | 0.10 | 1.43 | 0.97 |
| 2018 | 0.30 | 0.95 | -0.42 | 0.95 | -0.42 | 1.12 | 0.61 |
| 2019 | 0.14 | 1.53 | 0.08 | 1.53 | 0.08 | 0.92 | 0.44 |
| 2020 | 0.07 | 1.42 | 0.66 | 1.42 | 0.66 | 0.11 | -0.24 |
| 2021 | 0.22 | 2.67 | 1.68 | 2.67 | 1.68 | 1.05 | 0.67 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.90

- Top 1% of name-days: -4% of the gross P&L (13% of the absolute contributions); top 10 names: -36%.
- Returns clipped at ±30%: gross Sharpe 0.90 (return a year 5.20% against 5.36%).
- Against the market: long side 2.65% a year (Sharpe 0.50), short side 2.67% (Sharpe 0.52; positive = its names lagged the market); long share 50%. Raw: long 7.41%, short -2.06%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 15% | 0.82% | 0.36 | 0.04 |
| mid | 41% | 2.21% | 0.48 | 0.14 |
| high | 43% | 2.32% | 0.49 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| EV@2004-01-02 | EV | 0.599% | 11.2% | 39 |
| SM@2004-01-02 | SM | -0.573% | -10.7% | 60 |
| JOYG@2004-01-02 | JOY | 0.454% | 8.5% | 33 |
| EOG@2004-01-02 | EOG | -0.399% | -7.5% | 114 |
| GDP@2004-01-02 | GDP | -0.388% | -7.2% | 10 |
| ANR@2005-02-15 | ANR | -0.356% | -6.6% | 35 |
| CSTM@2013-05-23 | CSTM | -0.347% | -6.5% | 11 |
| HP@2004-01-02 | HP | -0.318% | -5.9% | 116 |
| SN@2011-12-14 | SN | -0.314% | -5.9% | 25 |
| GG@2004-01-02 | GG | -0.304% | -5.7% | 72 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-10-08 | EV@2004-01-02 | EV | 0.11037 | 48.1% | 5.3138% | 9.9% |  |
| 2020-03-09 | CF@2005-08-11 | CF | 0.24048 | -15.4% | -3.7011% | -6.9% |  |
| 2014-11-19 | CSTM@2013-05-23 | CSTM | 0.24152 | -14.5% | -3.5013% | -6.5% |  |
| 2018-12-26 | NBL@2004-01-02 | NBL | 0.28342 | 9.9% | 2.8081% | 5.2% |  |
| 2020-03-13 | CXO@2007-08-03 | CXO | 0.15034 | 18.6% | 2.7916% | 5.2% |  |
| 2019-04-25 | VC@2011-01-10 | VC | 0.11512 | -23.5% | -2.7105% | -5.1% |  |
| 2014-10-13 | GDP@2004-01-02 | GDP | 0.09217 | -29.4% | -2.7063% | -5.1% |  |
| 2012-01-25 | NUVA@2004-05-13 | NUVA | 0.13626 | 19.0% | 2.5954% | 4.9% |  |
| 2020-03-19 | KMI@2011-02-11 | KMI | 0.18944 | 12.2% | 2.3158% | 4.3% |  |
| 2015-01-28 | NBR@2004-01-02 | NBR | 0.19598 | -11.7% | -2.2930% | -4.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.08 | 0.17 | 0.17 |

## Trials

Trials in this window, every evaluation counted: **87,187**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
