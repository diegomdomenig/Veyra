# r2_nw41_rumor_unconfirmed_fade__w30

As main, window 30 rows (variant b).

Family NW, catalogue idea NW41; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.52** |
| Sharpe, gross, unsmoothed | 0.35 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.48 / 0.28 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.70 / 0.63 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -183% / 28% / -94% |
| rank IC (1 session ahead), mean | -0.0005 |
| IC information ratio, annualised | -0.09 |
| IC t-stat (Newey-West, 10 lags) | -0.28 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 97% |
| event IC (scored names only), mean / t-stat | -0.0061 / -1.94 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.12 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.52 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.19 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.19 |
| Sharpe, net, traded one session later | 0.18 |
| Sharpe, net of the cost model ($100M) | -0.13 |
| annual return, net of 5 bps | 0.48% |
| daily turnover | 4.8% |
| cost-model cost a year | 1.42% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.52% / 1.87% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.79.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.52 | 0.54 |
| best-gross half-life | 10 | 10 |
| Sharpe, gross, unsmoothed | 0.35 | 0.41 |
| residual Sharpe after momentum and reversal | 0.48 | 0.63 |
| Sharpe, gross, returns clipped at ±30% | 0.70 | 0.70 |
| rank IC x 100 | -0.05 | -0.02 |
| IC t-stat | -0.28 | -0.16 |
| P&L t-stat, gross, unsmoothed | 1.12 | 1.36 |
| Sharpe, gross, best-net half-life | 0.52 | 0.54 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.19 | 0.32 |
| best-net half-life | 10 | 10 |
| style R² | 0.09 | 0.40 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.52 | **0.48** | -0.02 | 0.05 | 0.01 |
| unsmoothed (h0) | 0.35 | 0.28 | -0.01 | 0.08 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.17 | 0.15 | -0.04 | 0.03 | -0.05 | -0.16 | -0.02 | -0.09 | 0.05 | -0.05 | 0.05 | 0.06 | 0.08 | 0.00 | -0.01 | 0.09 | 0.11 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.16 | 0.35 | -0.48% | 1.28% | 10.2% |
| 2 | 0.02 | 0.41 | 0.06% | 0.87% | 6.9% |
| 5 | 0.13 | 0.49 | 0.36% | 0.72% | 5.7% |
| 10 | 0.19 | 0.52 | 0.48% | 0.61% | 4.8% |
| 20 | 0.17 | 0.47 | 0.40% | 0.49% | 3.9% |
| 40 | 0.01 | 0.29 | 0.03% | 0.41% | 3.2% |
| 60 | -0.10 | 0.17 | -0.23% | 0.37% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.05 | -0.04 | -0.02 | -0.03 | -0.00 | -0.01 | -0.05 | -0.05 | -0.04 | -0.06 | -0.06 | -0.07 | -0.07 | -0.08 | -0.06 | -0.04 | -0.05 | -0.08 | -0.05 | -0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.84 | 0.05 | -0.20 | 0.14 | -0.24 | 0.05 | -0.20 |
| 2013 | -0.53 | -0.59 | -0.92 | -0.27 | -0.84 | -0.59 | -0.92 |
| 2014 | 0.16 | 2.07 | 1.67 | 1.98 | 1.29 | 2.07 | 1.67 |
| 2015 | 0.08 | 2.28 | 1.84 | 1.35 | 0.67 | 2.28 | 1.84 |
| 2016 | -0.55 | 0.69 | 0.30 | 0.51 | -0.15 | 0.69 | 0.30 |
| 2017 | 0.81 | 1.65 | 1.24 | 1.30 | 0.65 | 1.65 | 1.24 |
| 2018 | 0.56 | 0.43 | 0.02 | -0.13 | -0.76 | 0.43 | 0.02 |
| 2019 | 0.69 | 1.30 | 0.92 | 1.09 | 0.50 | 1.30 | 0.92 |
| 2020 | 0.29 | 0.04 | -0.28 | 0.23 | -0.26 | 0.04 | -0.28 |
| 2021 | -1.15 | -0.76 | -1.00 | -0.79 | -1.12 | -0.76 | -1.00 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.52

- Top 1% of name-days: -183% of the gross P&L (28% of the absolute contributions); top 10 names: -94%.
- Returns clipped at ±30%: gross Sharpe 0.70 (return a year 1.65% against 1.34%).
- Against the market: long side -0.52% a year (Sharpe -0.31), short side 1.87% (Sharpe 0.63; positive = its names lagged the market); long share -39%. Raw: long 7.34%, short -5.99%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -36% | -0.49% | -0.46 | 0.18 |
| mid | 87% | 1.17% | 0.66 | 0.27 |
| high | 49% | 0.66% | 0.31 | 0.55 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.312% | -23.2% | 2517 |
| GME@2004-01-02 | GME | -0.186% | -13.8% | 2285 |
| AAPL@2004-01-02 | AAPL | -0.148% | -11.0% | 2517 |
| FB@2012-05-18 | FB | -0.144% | -10.7% | 2162 |
| AVII@2004-01-02 | SRPT | -0.130% | -9.7% | 2328 |
| NFLX@2004-01-02 | NFLX | -0.128% | -9.5% | 2517 |
| TLRY@2018-07-19 | TLRY | -0.114% | -8.5% | 588 |
| NVAX@2004-01-02 | NVAX | -0.099% | -7.4% | 985 |
| W@2014-10-02 | W | -0.097% | -7.2% | 1574 |
| JCP@2004-01-02 | JCP | 0.094% | 7.0% | 1385 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.01089 | 199.7% | -2.1758% | -16.2% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00778 | 103.9% | -0.8091% | -6.0% |  |
| 2021-01-29 | NVAX@2004-01-02 | NVAX | -0.01135 | 64.9% | -0.7361% | -5.5% |  |
| 2018-09-27 | GERN@2004-01-02 | GERN | -0.00989 | -62.9% | 0.6221% | 4.6% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00533 | 112.4% | -0.5991% | -4.5% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00423 | 134.8% | -0.5698% | -4.2% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00525 | 97.6% | -0.5126% | -3.8% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00507 | 95.2% | -0.4824% | -3.6% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00474 | -92.8% | 0.4394% | 3.3% | yes |
| 2015-07-21 | LOCK@2012-10-03 | LOCK | -0.00875 | -49.3% | 0.4310% | 3.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.35

- Top 1% of name-days: -303% of the gross P&L (33% of the absolute contributions); top 10 names: -147%.
- Returns clipped at ±30%: gross Sharpe 0.63 (return a year 1.70% against 1.05%).
- Against the market: long side -0.49% a year (Sharpe -0.29), short side 1.55% (Sharpe 0.45; positive = its names lagged the market); long share -46%. Raw: long 7.37%, short -6.32%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -46% | -0.48% | -0.41 | 0.18 |
| mid | 87% | 0.92% | 0.47 | 0.27 |
| high | 59% | 0.62% | 0.25 | 0.55 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.316% | -30.0% | 2285 |
| TSLA@2010-06-29 | TSLA | -0.288% | -27.3% | 2517 |
| AVII@2004-01-02 | SRPT | -0.273% | -25.9% | 2328 |
| AAPL@2004-01-02 | AAPL | -0.174% | -16.5% | 2517 |
| AMC@2013-12-18 | AMC | -0.146% | -13.8% | 1491 |
| FB@2012-05-18 | FB | -0.129% | -12.3% | 2162 |
| NVAX@2004-01-02 | NVAX | -0.123% | -11.7% | 985 |
| SOLR@2008-07-24 |  | 0.122% | 11.5% | 506 |
| W@2014-10-02 | W | -0.114% | -10.8% | 1574 |
| LEAP@2005-06-29 |  | -0.111% | -10.6% | 564 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.01336 | 199.7% | -2.6685% | -25.3% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00981 | 134.8% | -1.3222% | -12.6% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00899 | 112.4% | -1.0109% | -9.6% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.01082 | 92.7% | -1.0032% | -9.5% |  |
| 2016-09-19 | AVII@2004-01-02 | SRPT | -0.01065 | 73.9% | -0.7869% | -7.5% |  |
| 2021-01-29 | NVAX@2004-01-02 | NVAX | -0.01202 | 64.9% | -0.7800% | -7.4% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00744 | 103.9% | -0.7729% | -7.3% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00752 | 95.2% | -0.7159% | -6.8% |  |
| 2021-01-29 | GME@2004-01-02 | GME | -0.01002 | 67.9% | -0.6802% | -6.5% |  |
| 2018-09-27 | GERN@2004-01-02 | GERN | -0.01029 | -62.9% | 0.6473% | 6.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.56 | -0.42 | -0.06 |

## Trials

Trials in this window, every evaluation counted: **79,067**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
