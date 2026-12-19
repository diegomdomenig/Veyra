# r2_fc32_cash_confirmation__xint_h5

__xint (|e| c residualised on e and c) held 5 sessions; other names neutral; no position on sessions with fewer than 50 live names.

Family FU-C, catalogue idea FC32; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.16** |
| Sharpe, gross, unsmoothed | -0.60 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.25 / -0.68 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.08 / -0.57 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 125% / 15% / 94% |
| rank IC (1 session ahead), mean | -0.0018 |
| IC information ratio, annualised | -1.31 |
| IC t-stat (Newey-West, 10 lags) | -2.43 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0040 / -1.44 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.91 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.16 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.36 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.41 |
| Sharpe, net, traded one session later | -0.33 |
| Sharpe, net of the cost model ($100M) | -0.90 |
| annual return, net of 5 bps | -0.47% |
| daily turnover | 3.4% |
| cost-model cost a year | 1.12% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.40% / -0.17% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 42% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.16 | 0.25 |
| best-gross half-life | 40 | 60 |
| Sharpe, gross, unsmoothed | -0.60 | -0.72 |
| residual Sharpe after momentum and reversal | 0.25 | 0.29 |
| Sharpe, gross, returns clipped at ±30% | 0.08 | 0.15 |
| rank IC x 100 | -0.18 | -0.21 |
| IC t-stat | -2.43 | -2.88 |
| P&L t-stat, gross, unsmoothed | -1.91 | -2.27 |
| Sharpe, gross, best-net half-life | 0.16 | 0.25 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.36 | -0.24 |
| best-net half-life | 60 | 60 |
| style R² | 0.04 | 0.06 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.16 | **0.25** | -0.05 | -0.01 | 0.03 |
| unsmoothed (h0) | -0.60 | -0.68 | 0.03 | 0.05 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | 0.02 | -0.03 | -0.01 | -0.03 | -0.02 | -0.12 | 0.02 | -0.02 | -0.05 | 0.12 | 0.09 | 0.07 | 0.07 | -0.10 | 0.04 | -0.34 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.09 | -0.60 | -5.96% | 4.15% | 33.0% |
| 2 | -1.43 | -0.31 | -3.43% | 2.55% | 20.3% |
| 5 | -1.58 | -0.28 | -2.27% | 1.70% | 13.5% |
| 10 | -1.42 | -0.22 | -1.84% | 1.35% | 10.7% |
| 20 | -0.67 | 0.09 | -0.78% | 0.65% | 5.1% |
| 40 | -0.41 | 0.16 | -0.51% | 0.46% | 3.6% |
| 60 | -0.36 | 0.16 | -0.47% | 0.42% | 3.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.18 | -0.18 | -0.10 | -0.08 | -0.05 | -0.06 | -0.11 | -0.09 | -0.10 | -0.05 | -0.10 | -0.04 | -0.08 | -0.02 | 0.00 | 0.04 | 0.12 | 0.05 | 0.07 | 0.00 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.64 | 0.45 | -0.01 | 1.99 | -0.01 | 0.41 | -0.04 |
| 2013 | -0.17 | -0.46 | -1.11 | -0.07 | -2.91 | -0.44 | -1.05 |
| 2014 | -0.12 | -0.22 | -0.91 | 0.44 | -1.51 | -0.40 | -1.01 |
| 2015 | -0.28 | -0.60 | -1.21 | -0.87 | -2.95 | -0.56 | -1.11 |
| 2016 | -0.36 | 0.33 | -0.26 | 0.46 | -1.38 | 0.42 | -0.13 |
| 2017 | -0.54 | 0.65 | 0.07 | -0.28 | -2.84 | 0.94 | 0.42 |
| 2018 | -0.10 | -0.23 | -0.86 | -0.77 | -2.67 | -0.27 | -0.83 |
| 2019 | -0.11 | -0.39 | -0.94 | -0.42 | -2.32 | -0.28 | -0.76 |
| 2020 | 0.02 | 1.07 | 0.57 | -1.83 | -2.69 | 0.71 | 0.24 |
| 2021 | -0.34 | 0.42 | -0.16 | -1.57 | -2.56 | 0.68 | 0.14 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.16

- Top 1% of name-days: 125% of the gross P&L (15% of the absolute contributions); top 10 names: 94%.
- Returns clipped at ±30%: gross Sharpe 0.08 (return a year 0.09% against 0.20%).
- Against the market: long side 0.38% a year (Sharpe 0.36), short side -0.15% (Sharpe -0.15; positive = its names lagged the market); long share 170%. Raw: long 8.23%, short -8.03%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 159% | 0.32% | 0.40 | 0.31 |
| mid | -191% | -0.38% | -0.46 | 0.32 |
| high | 132% | 0.27% | 0.37 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| DVAX@2004-02-19 | DVAX | 0.061% | 30.7% | 991 |
| GME@2004-01-02 | GME | 0.050% | 24.8% | 2085 |
| EDMC@2009-10-02 | EDMC | 0.048% | 23.8% | 56 |
| NIHD@2004-01-02 | NIHD | 0.045% | 22.6% | 420 |
| TEX@2004-01-02 | TEX | -0.045% | -22.6% | 2517 |
| SPWRA@2008-09-30 | SPWR | -0.043% | -21.5% | 2189 |
| CF@2005-08-11 | CF | 0.038% | 19.1% | 2517 |
| WLT@2004-01-02 | WLT | -0.037% | -18.5% | 629 |
| TASR@2004-01-02 | AXON | 0.036% | 18.0% | 2115 |
| RF@2004-01-02 | RF | 0.035% | 17.7% | 2479 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-09-18 | VKTX@2015-04-29 | VKTX | -0.00321 | 87.3% | -0.2799% | -14.0% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00084 | 295.4% | 0.2490% | 12.4% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | -0.00194 | 101.1% | -0.1966% | -9.8% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00170 | 112.4% | 0.1913% | 9.6% |  |
| 2012-04-18 | GNW@2004-05-25 | GNW | -0.00747 | -23.8% | 0.1775% | 8.9% |  |
| 2020-12-07 | KODK@2013-11-01 | KODK | 0.00288 | 59.9% | 0.1726% | 8.6% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00196 | -84.5% | 0.1660% | 8.3% | yes |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00149 | 108.0% | -0.1614% | -8.1% |  |
| 2012-07-26 | TEX@2004-01-02 | TEX | -0.00543 | 29.2% | -0.1587% | -7.9% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00117 | 134.8% | 0.1583% | 7.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.60

- Top 1% of name-days: 55% of the gross P&L (23% of the absolute contributions); top 10 names: 23%.
- Returns clipped at ±30%: gross Sharpe -0.57 (return a year -1.52% against -1.70%).
- Against the market: long side -0.14% a year (Sharpe -0.06), short side -1.55% (Sharpe -0.63; positive = its names lagged the market); long share 8%. Raw: long 0.07%, short -1.77%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 45% | -0.77% | -0.39 | 0.12 |
| mid | 23% | -0.39% | -0.25 | 0.13 |
| high | 31% | -0.53% | -0.35 | 0.17 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CHUY@2012-07-24 | CHUY | -0.251% | 14.8% | 127 |
| LTD@2004-01-02 | LB | -0.181% | 10.6% | 104 |
| ITEK@2015-02-18 | RCKT | 0.169% | -9.9% | 40 |
| LE@2014-04-07 | LE | 0.149% | -8.7% | 71 |
| FLXN@2014-02-12 |  | -0.147% | 8.7% | 98 |
| CMN@2004-01-02 |  | -0.138% | 8.1% | 80 |
| VEEV@2013-10-16 | VEEV | 0.125% | -7.4% | 82 |
| GMS@2016-05-26 | GMS | 0.123% | -7.2% | 40 |
| DOMO@2018-06-29 | DOMO | -0.119% | 7.0% | 12 |
| AVM@2004-01-02 |  | -0.115% | 6.8% | 105 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-06-02 | PETS@2004-01-23 | PETS | -0.03851 | 58.4% | -2.2489% | 13.2% |  |
| 2020-03-16 | CAKE@2004-01-02 | CAKE | -0.04627 | -28.1% | 1.2989% | -7.6% |  |
| 2020-03-16 | CHUY@2012-07-24 | CHUY | 0.06206 | -20.7% | -1.2835% | 7.5% |  |
| 2020-03-16 | FLXN@2014-02-12 | FLXN | 0.03896 | -32.2% | -1.2559% | 7.4% |  |
| 2020-03-18 | CHUY@2012-07-24 | CHUY | 0.03682 | -31.1% | -1.1461% | 6.7% |  |
| 2020-03-13 | REGI@2012-01-19 | REGI | -0.02402 | 46.8% | -1.1250% | 6.6% |  |
| 2020-03-16 | REGI@2012-01-19 | REGI | -0.04219 | -26.6% | 1.1222% | -6.6% |  |
| 2020-03-16 | ITEK@2015-02-18 | RCKT | -0.05087 | -22.0% | 1.1171% | -6.6% |  |
| 2021-06-03 | PETS@2004-01-23 | PETS | -0.03657 | -28.3% | 1.0361% | -6.1% |  |
| 2020-03-16 | CMN@2004-01-02 | CMD | 0.04566 | -22.5% | -1.0268% | 6.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.29 | -0.03 | -0.18 |

## Trials

Trials in this window, every evaluation counted: **79,711**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
