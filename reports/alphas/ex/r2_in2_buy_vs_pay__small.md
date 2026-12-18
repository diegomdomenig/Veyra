# r2_in2_buy_vs_pay__small

IN2: discretionary open-market purchases (as IN1: code P, no 10b5-1 flag, priced within 20% of the close, officers and directors who are people, owner-days of at least $10,000) measured against the buyer's own equity pay: r = value / max(PAY, $50,000), PAY = grants of stock, units and options (at 0.35) in the 400 days before (else the same-tier roster median); x = ln(1 + r) capped at ln 6, decayed over 60 sessions, traded in the less liquid half only.

Family IN, catalogue idea IN2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.14** |
| Sharpe, gross, unsmoothed | 0.00 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.27 / 0.10 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.23 / 0.22 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 437% / 17% / 52% |
| rank IC (1 session ahead), mean | 0.0025 |
| IC information ratio, annualised | 0.54 |
| IC t-stat (Newey-West, 10 lags) | 1.79 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 87% |
| event IC (scored names only), mean / t-stat | 0.0019 / 0.80 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.01 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.14 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.18 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.18 |
| Sharpe, net, traded one session later | -0.19 |
| Sharpe, net of the cost model ($100M) | -0.76 |
| annual return, net of 5 bps | -0.35% |
| daily turnover | 2.9% |
| cost-model cost a year | 1.49% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.33% / -0.09% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.14 | 0.21 |
| best-gross half-life | 40 | 40 |
| Sharpe, gross, unsmoothed | 0.00 | 0.14 |
| residual Sharpe after momentum and reversal | 0.27 | 0.17 |
| Sharpe, gross, returns clipped at ±30% | 0.23 | 0.25 |
| rank IC x 100 | 0.25 | 0.16 |
| IC t-stat | 1.79 | 1.22 |
| P&L t-stat, gross, unsmoothed | 0.01 | 0.43 |
| Sharpe, gross, best-net half-life | 0.14 | 0.21 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.18 | -0.04 |
| best-net half-life | 40 | 40 |
| style R² | 0.22 | 0.43 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.14 | **0.27** | -0.17 | 0.03 | 0.16 |
| unsmoothed (h0) | 0.00 | 0.10 | -0.14 | 0.02 | 0.10 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.17 | 0.13 | -0.10 | -0.09 | 0.02 | -0.00 | -0.35 | -0.07 | -0.19 | -0.09 | 0.23 | 0.27 | 0.18 | 0.25 | -0.15 | 0.22 | -0.37 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.53 | 0.00 | -1.06% | 0.81% | 6.5% |
| 2 | -0.50 | -0.07 | -1.00% | 0.60% | 4.8% |
| 5 | -0.42 | -0.03 | -0.84% | 0.53% | 4.2% |
| 10 | -0.33 | 0.03 | -0.66% | 0.47% | 3.8% |
| 20 | -0.25 | 0.10 | -0.48% | 0.42% | 3.3% |
| 40 | -0.18 | 0.14 | -0.35% | 0.37% | 2.9% |
| 60 | -0.19 | 0.12 | -0.36% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.25 | 0.24 | 0.24 | 0.25 | 0.25 | 0.26 | 0.27 | 0.26 | 0.26 | 0.25 | 0.28 | 0.28 | 0.30 | 0.27 | 0.28 | 0.30 | 0.29 | 0.30 | 0.30 | 0.31 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.27 | 1.03 | 0.64 | 1.09 | 0.43 | 1.03 | 0.64 |
| 2013 | 0.04 | 0.61 | 0.24 | -0.07 | -0.70 | 0.61 | 0.24 |
| 2014 | 0.62 | -1.18 | -1.56 | -1.18 | -1.83 | -1.18 | -1.56 |
| 2015 | 0.03 | -0.39 | -0.69 | -0.58 | -1.08 | -0.39 | -0.69 |
| 2016 | -0.53 | 1.30 | 0.97 | -0.08 | -0.57 | 1.30 | 0.97 |
| 2017 | 0.55 | 1.00 | 0.63 | -0.20 | -0.86 | 1.00 | 0.63 |
| 2018 | 0.03 | -0.43 | -0.77 | 0.51 | -0.07 | -0.43 | -0.77 |
| 2019 | 0.87 | 2.04 | 1.77 | 2.02 | 1.54 | 2.04 | 1.77 |
| 2020 | 0.39 | -1.09 | -1.36 | -0.77 | -1.21 | -1.09 | -1.36 |
| 2021 | 0.19 | -1.17 | -1.50 | -0.49 | -0.97 | -1.17 | -1.50 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.14

- Top 1% of name-days: 437% of the gross P&L (17% of the absolute contributions); top 10 names: 52%.
- Returns clipped at ±30%: gross Sharpe 0.23 (return a year 0.42% against 0.27%).
- Against the market: long side 0.33% a year (Sharpe 0.12), short side -0.09% (Sharpe -0.04; positive = its names lagged the market); long share 137%. Raw: long 8.21%, short -7.94%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 29% | 0.08% | 0.05 | 0.68 |
| mid | 86% | 0.23% | 0.22 | 0.32 |
| high | -15% | -0.04% | -0.35 | 0.01 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TROX@2012-06-18 | TROX | -0.085% | -31.8% | 1655 |
| FFIN@2004-01-02 | FFIN | 0.081% | 30.3% | 2517 |
| ESPR@2013-06-26 | ESPR | 0.078% | 29.4% | 1761 |
| DBD@2004-01-02 | DBD | -0.076% | -28.7% | 1931 |
| AXSM@2015-11-19 | AXSM | 0.073% | 27.5% | 694 |
| PAH@2014-01-23 | ESI | 0.067% | 25.2% | 1741 |
| STRP@2013-08-01 |  | -0.066% | -24.7% | 564 |
| HEES@2006-01-31 | HEES | 0.065% | 24.6% | 2411 |
| ITCI@2014-01-31 | ITCI | 0.061% | 23.0% | 1594 |
| RCAP@2013-06-05 | RCAP | -0.060% | -22.5% | 251 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00338 | 193.5% | 0.6542% | 24.6% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00312 | 119.6% | 0.3737% | 14.1% |  |
| 2021-03-01 | ATNX@2017-06-14 | ATNX | 0.00613 | -54.9% | -0.3366% | -12.7% |  |
| 2021-04-29 | AAVL@2014-07-31 | ADVM | 0.00535 | -62.3% | -0.3336% | -12.6% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | 0.00365 | 87.7% | 0.3200% | 12.0% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | 0.00326 | 95.1% | 0.3100% | 11.7% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00372 | -81.2% | -0.3022% | -11.4% | yes |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00200 | 146.0% | 0.2917% | 11.0% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | 0.00367 | 76.3% | 0.2801% | 10.5% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00115 | 230.9% | -0.2661% | -10.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.00

- Top 1% of name-days: 25046% of the gross P&L (16% of the absolute contributions); top 10 names: 2701%.
- Returns clipped at ±30%: gross Sharpe 0.22 (return a year 0.41% against 0.01%).
- Against the market: long side 0.33% a year (Sharpe 0.11), short side -0.34% (Sharpe -0.14; positive = its names lagged the market); long share -3186%. Raw: long 8.21%, short -8.21%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 5118% | 0.28% | 0.17 | 0.68 |
| mid | -5012% | -0.27% | -0.22 | 0.32 |
| high | -6% | -0.00% | -0.31 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MWK@2019-06-12 | ATER | -0.092% | -1709.6% | 110 |
| AXK@2004-01-02 | AXDX | 0.082% | 1524.4% | 1301 |
| ARVN@2018-09-27 | ARVN | 0.075% | 1388.3% | 427 |
| CVM@2004-01-02 | CVM | 0.074% | 1381.6% | 587 |
| PAH@2014-01-23 | ESI | 0.070% | 1299.1% | 1188 |
| HEES@2006-01-31 | HEES | 0.068% | 1256.5% | 2411 |
| REXX@2007-07-25 | REXX | -0.066% | -1232.8% | 838 |
| INSY@2013-05-02 | INSY | -0.066% | -1229.0% | 1085 |
| ASPS@2009-08-10 | ASPS | 0.065% | 1215.3% | 1886 |
| AAVL@2014-07-31 | ADVM | -0.064% | -1192.5% | 648 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-12-14 | ARVN@2018-09-27 | ARVN | 0.00517 | 95.1% | 0.4915% | 914.2% |  |
| 2021-04-29 | AAVL@2014-07-31 | ADVM | 0.00630 | -62.3% | -0.3927% | -730.5% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | 0.00394 | 87.7% | 0.3458% | 643.1% |  |
| 2021-03-01 | ATNX@2017-06-14 | ATNX | 0.00581 | -54.9% | -0.3186% | -592.6% |  |
| 2021-01-27 | CVM@2004-01-02 | CVM | 0.00406 | 72.5% | 0.2944% | 547.6% |  |
| 2013-09-30 | ACHN@2006-10-26 | ACHN | 0.00493 | -58.3% | -0.2876% | -535.0% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00248 | 114.4% | -0.2836% | -527.5% |  |
| 2016-11-04 | MDCA@2004-01-02 | MDCA | 0.00440 | -59.5% | -0.2617% | -486.8% |  |
| 2021-08-09 | AXSM@2015-11-19 | AXSM | 0.00558 | -46.5% | -0.2595% | -482.7% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00152 | 168.1% | -0.2555% | -475.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.17 | -0.03 | -0.27 |

## Trials

Trials in this window, every evaluation counted: **22,444**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
