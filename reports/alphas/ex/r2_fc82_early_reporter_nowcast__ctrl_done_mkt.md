# r2_fc82_early_reporter_nowcast__ctrl_done_mkt

Control: firms already out, for 20 sessions after their own release: the mean clipped revenue_sue of their KNN peers for the same quarter (period ends within 45 days of their own latest; at least 3); other names neutral; no position on sessions with fewer than 30 such names; neutralised to market + style.

Family FU-C, catalogue idea FC82; neutralisation: market+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.70** |
| Sharpe, gross, unsmoothed | 0.66 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.53 / 0.51 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.68 / 0.62 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 64% / 31% / -3% |
| rank IC (1 session ahead), mean | 0.0028 |
| IC information ratio, annualised | 0.96 |
| IC t-stat (Newey-West, 10 lags) | 3.05 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0088 / 3.76 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.13 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.61 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.43 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.03 |
| Sharpe, net, traded one session later | 0.43 |
| Sharpe, net of the cost model ($100M) | 0.30 |
| annual return, net of 5 bps | 1.50% |
| daily turnover | 2.9% |
| cost-model cost a year | 0.84% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.70% / 0.43% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 97% |

## Two neutralisations

Headline: **market+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: market. Correlation of their daily gross P&L: 0.92.

| metric | **market+style** (headline) | market |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.70 | 0.51 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.66 | 0.46 |
| residual Sharpe after momentum and reversal | 0.53 | 0.53 |
| Sharpe, gross, returns clipped at ±30% | 0.68 | 0.50 |
| rank IC x 100 | 0.28 | 0.31 |
| IC t-stat | 3.05 | 2.77 |
| P&L t-stat, gross, unsmoothed | 2.13 | 1.49 |
| Sharpe, gross, best-net half-life | 0.61 | 0.36 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.43 | 0.23 |
| best-net half-life | 40 | 40 |
| style R² | 0.56 | 0.64 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (market+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.70 | **0.53** | 0.33 | 0.02 | 0.24 |
| unsmoothed (h0) | 0.66 | 0.51 | 0.31 | 0.01 | 0.18 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.11 | -0.16 | 0.17 | 0.04 | -0.03 | 0.10 | 0.51 | -0.01 | 0.52 | -0.01 | -0.43 | -0.44 | -0.30 | -0.36 | 0.42 | 0.56 | 0.37 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.29 | 0.66 | -1.24% | 3.78% | 30.0% |
| 2 | 0.03 | 0.70 | 0.12% | 2.33% | 18.5% |
| 5 | -0.02 | 0.44 | -0.09% | 1.36% | 10.8% |
| 10 | 0.23 | 0.54 | 0.76% | 0.80% | 6.4% |
| 20 | 0.39 | 0.61 | 1.30% | 0.51% | 4.0% |
| 40 | 0.43 | 0.61 | 1.50% | 0.37% | 2.9% |
| 60 | 0.43 | 0.59 | 1.51% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.28 | 0.30 | 0.29 | 0.31 | 0.30 | 0.31 | 0.34 | 0.37 | 0.37 | 0.38 | 0.32 | 0.28 | 0.30 | 0.27 | 0.24 | 0.20 | 0.22 | 0.18 | 0.17 | 0.18 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.10 | 0.68 | -0.33 | 0.77 | -0.55 | 1.52 | 1.22 |
| 2013 | 0.12 | -0.16 | -1.29 | 0.24 | -1.37 | 0.90 | 0.50 |
| 2014 | 0.19 | 1.74 | 0.74 | 1.50 | 0.20 | 1.31 | 1.03 |
| 2015 | 0.22 | 0.16 | -0.45 | -0.23 | -1.15 | 1.00 | 0.86 |
| 2016 | -0.17 | -0.76 | -1.42 | -0.43 | -1.40 | -1.39 | -1.53 |
| 2017 | 0.48 | 1.48 | 0.85 | 1.11 | 0.22 | 2.50 | 2.31 |
| 2018 | 0.67 | 2.52 | 1.68 | 2.57 | 1.42 | 2.25 | 2.05 |
| 2019 | 0.95 | 0.90 | 0.19 | 0.77 | -0.24 | -0.33 | -0.55 |
| 2020 | 0.19 | 1.30 | 0.86 | 0.91 | 0.26 | 1.14 | 1.01 |
| 2021 | 0.04 | -0.26 | -0.81 | -0.03 | -0.84 | -1.03 | -1.20 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.70

- Top 1% of name-days: 64% of the gross P&L (31% of the absolute contributions); top 10 names: -3%.
- Returns clipped at ±30%: gross Sharpe 0.68 (return a year 2.57% against 2.70%).
- Against the market: long side 1.55% a year (Sharpe 0.55), short side 1.16% (Sharpe 0.43; positive = its names lagged the market); long share 57%. Raw: long 9.14%, short -6.44%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 12% | 0.33% | 0.20 | 0.28 |
| mid | 60% | 1.62% | 0.85 | 0.32 |
| high | 28% | 0.76% | 0.35 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STRP@2013-08-01 |  | 0.212% | 7.8% | 415 |
| GME@2004-01-02 | GME | -0.194% | -7.2% | 1986 |
| RH@2012-11-02 | RH | -0.184% | -6.8% | 1692 |
| ARWR@2004-09-03 | ARWR | -0.170% | -6.3% | 1182 |
| HRB@2004-01-02 | HRB | -0.157% | -5.8% | 2234 |
| NAV@2004-01-02 |  | 0.148% | 5.5% | 2101 |
| JOYG@2004-01-02 |  | 0.135% | 5.0% | 1176 |
| NKE@2004-01-02 | NKE | -0.133% | -4.9% | 2355 |
| CASY@2004-01-02 | CASY | 0.129% | 4.8% | 2179 |
| ORCL@2004-01-02 | ORCL | 0.129% | 4.8% | 2016 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.01186 | 151.2% | 1.7927% | 6.7% |  |
| 2021-01-13 | GME@2004-01-02 | GME | -0.01725 | 57.4% | -0.9898% | -3.7% |  |
| 2021-01-26 | FCEL@2004-01-02 | FCEL | -0.03043 | 19.9% | -0.6052% | -2.2% |  |
| 2021-01-27 | BBBY@2004-01-02 | BBBY | -0.01283 | 43.4% | -0.5575% | -2.1% |  |
| 2020-10-14 | NAV@2004-01-02 | NAV | -0.02927 | -19.0% | 0.5570% | 2.1% |  |
| 2020-07-15 | HRB@2004-01-02 | HRB | -0.04454 | 12.1% | -0.5400% | -2.0% |  |
| 2017-01-20 | RAD@2004-01-02 | RAD | 0.04072 | -13.3% | -0.5397% | -2.0% |  |
| 2016-01-19 | ARWR@2004-09-03 | ARWR | 0.03278 | -16.2% | -0.5297% | -2.0% |  |
| 2013-10-09 | MW@2004-01-02 | MW | 0.01845 | 27.8% | 0.5126% | 1.9% |  |
| 2012-07-06 | NAV@2004-01-02 | NAV | -0.03324 | -15.2% | 0.5045% | 1.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.66

- Top 1% of name-days: 66% of the gross P&L (23% of the absolute contributions); top 10 names: 32%.
- Returns clipped at ±30%: gross Sharpe 0.62 (return a year 2.56% against 2.78%).
- Against the market: long side 1.29% a year (Sharpe 0.41), short side 1.51% (Sharpe 0.49; positive = its names lagged the market); long share 46%. Raw: long 8.39%, short -5.61%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 0% | 0.01% | 0.01 | 0.27 |
| mid | 58% | 1.63% | 0.74 | 0.31 |
| high | 41% | 1.14% | 0.49 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STRP@2013-08-01 | STRP | 0.317% | 11.4% | 121 |
| JOYG@2004-01-02 | JOY | 0.200% | 7.2% | 446 |
| COUP@2016-10-06 | COUP | 0.192% | 6.9% | 292 |
| FIVE@2012-07-19 | FIVE | 0.176% | 6.3% | 632 |
| CASY@2004-01-02 | CASY | 0.171% | 6.1% | 835 |
| WAG@2004-01-02 | WBA | -0.165% | -5.9% | 779 |
| HRB@2004-01-02 | HRB | -0.159% | -5.7% | 810 |
| NAV@2004-01-02 |  | 0.158% | 5.7% | 791 |
| MDB@2017-10-19 | MDB | 0.157% | 5.6% | 210 |
| CWEI@2004-01-02 | CWEI | -0.152% | -5.5% | 379 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.01613 | 151.2% | 2.4390% | 8.8% |  |
| 2017-01-12 | STRP@2013-08-01 | STRP | 0.02469 | 30.9% | 0.7642% | 2.7% |  |
| 2017-01-20 | RAD@2004-01-02 | RAD | 0.05214 | -13.3% | -0.6912% | -2.5% |  |
| 2021-07-20 | RIMM@2004-01-02 | BB | -0.09175 | 7.5% | -0.6872% | -2.5% |  |
| 2020-07-15 | HRB@2004-01-02 | HRB | -0.05469 | 12.1% | -0.6630% | -2.4% |  |
| 2021-01-26 | FCEL@2004-01-02 | FCEL | -0.03258 | 19.9% | -0.6480% | -2.3% |  |
| 2013-10-09 | MW@2004-01-02 | MW | 0.02257 | 27.8% | 0.6269% | 2.3% |  |
| 2016-07-06 | VRX@2004-01-02 | VRX | 0.03887 | 15.6% | 0.6060% | 2.2% |  |
| 2020-04-15 | MOV@2004-01-02 | MOV | 0.03981 | -14.7% | -0.5867% | -2.1% |  |
| 2021-04-14 | GME@2004-01-02 | GME | -0.03211 | 18.1% | -0.5817% | -2.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.18 | 0.24 | 0.43 |

## Trials

Trials in this window, every evaluation counted: **90,519**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
