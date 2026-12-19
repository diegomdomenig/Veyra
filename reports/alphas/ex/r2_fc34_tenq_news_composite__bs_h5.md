# r2_fc34_tenq_news_composite__bs_h5

__bs at DECAY 5; other names neutral; no position on sessions with fewer than 50 live names.

Family FU-C, catalogue idea FC34; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.37** |
| Sharpe, gross, unsmoothed | 0.10 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.45 / 0.10 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.24 / 0.11 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 87% / 16% / 56% |
| rank IC (1 session ahead), mean | 0.0013 |
| IC information ratio, annualised | 0.90 |
| IC t-stat (Newey-West, 10 lags) | 1.47 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0046 / 1.32 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.31 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.37 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.00 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.00 |
| Sharpe, net, traded one session later | -0.01 |
| Sharpe, net of the cost model ($100M) | -0.37 |
| annual return, net of 5 bps | 0.01% |
| daily turnover | 3.0% |
| cost-model cost a year | 1.01% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.32% / -0.72% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 32% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.37 | 0.43 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.10 | 0.08 |
| residual Sharpe after momentum and reversal | 0.45 | 0.50 |
| Sharpe, gross, returns clipped at ±30% | 0.24 | 0.30 |
| rank IC x 100 | 0.13 | 0.13 |
| IC t-stat | 1.47 | 1.41 |
| P&L t-stat, gross, unsmoothed | 0.31 | 0.24 |
| Sharpe, gross, best-net half-life | 0.37 | 0.43 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.00 | 0.11 |
| best-net half-life | 60 | 60 |
| style R² | 0.09 | 0.11 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.37 | **0.45** | -0.03 | -0.03 | 0.01 |
| unsmoothed (h0) | 0.10 | 0.10 | -0.01 | -0.00 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | 0.00 | -0.05 | -0.01 | -0.01 | 0.04 | -0.09 | 0.07 | -0.27 | 0.04 | 0.08 | 0.03 | 0.09 | 0.07 | 0.01 | 0.09 | 0.09 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.48 | 0.10 | -3.14% | 3.26% | 25.9% |
| 2 | -1.20 | -0.18 | -2.53% | 2.04% | 16.2% |
| 5 | -1.24 | -0.38 | -2.69% | 1.73% | 13.7% |
| 10 | -1.11 | -0.15 | -1.88% | 1.45% | 11.5% |
| 20 | -0.38 | 0.18 | -0.63% | 0.69% | 5.5% |
| 40 | -0.04 | 0.34 | -0.07% | 0.40% | 3.2% |
| 60 | 0.00 | 0.37 | 0.01% | 0.37% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.13 | 0.03 | -0.03 | -0.06 | -0.05 | 0.02 | 0.00 | 0.04 | 0.03 | -0.02 | -0.14 | -0.08 | -0.07 | 0.01 | -0.02 | 0.08 | -0.04 | 0.02 | -0.14 | 0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.69 | 0.45 | 0.16 | -2.58 | -3.42 | 0.45 | 0.16 |
| 2013 | 0.21 | 0.78 | 0.33 | 0.32 | -1.52 | 0.78 | 0.33 |
| 2014 | 0.27 | 1.46 | 0.98 | -0.90 | -2.73 | 1.46 | 0.98 |
| 2015 | 0.05 | 0.07 | -0.33 | -0.06 | -1.85 | 0.07 | -0.33 |
| 2016 | 0.10 | 1.39 | 0.96 | 1.69 | 0.13 | 1.39 | 0.96 |
| 2017 | 0.58 | -0.33 | -0.71 | 1.40 | -0.71 | -0.33 | -0.71 |
| 2018 | -0.06 | 0.32 | -0.02 | 0.66 | -0.76 | 0.32 | -0.02 |
| 2019 | 0.35 | -0.08 | -0.47 | 0.03 | -1.56 | -0.08 | -0.47 |
| 2020 | -0.09 | -1.35 | -1.68 | -1.14 | -2.38 | -1.35 | -1.68 |
| 2021 | 0.12 | 1.57 | 1.26 | 0.98 | -0.73 | 1.57 | 1.26 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.37

- Top 1% of name-days: 87% of the gross P&L (16% of the absolute contributions); top 10 names: 56%.
- Returns clipped at ±30%: gross Sharpe 0.24 (return a year 0.39% against 0.63%).
- Against the market: long side 1.32% a year (Sharpe 0.79), short side -0.72% (Sharpe -0.39; positive = its names lagged the market); long share 221%. Raw: long 8.60%, short -7.97%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 16% | 0.10% | 0.10 | 0.29 |
| mid | -26% | -0.16% | -0.15 | 0.32 |
| high | 110% | 0.69% | 0.69 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SPWRA@2008-09-30 | SPWR | 0.098% | 15.6% | 2189 |
| FSLR@2006-11-17 | FSLR | 0.094% | 15.1% | 2476 |
| NIHD@2004-01-02 | NIHD | 0.093% | 14.8% | 382 |
| GME@2004-01-02 | GME | 0.078% | 12.5% | 1581 |
| VIA.B@2004-01-02 | VIAC | -0.075% | -12.0% | 2479 |
| RNG@2013-09-27 | RNG | -0.072% | -11.5% | 1471 |
| SOLR@2008-07-24 |  | 0.067% | 10.8% | 311 |
| OMI@2004-01-02 | OMI | 0.065% | 10.3% | 2076 |
| ATI@2004-01-02 | ATI | 0.064% | 10.3% | 2478 |
| PTC@2004-01-02 | PAR | -0.064% | -10.2% | 414 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-07-26 | TEX@2004-01-02 | TEX | 0.01537 | 29.2% | 0.4487% | 7.2% |  |
| 2012-04-02 | AVP@2004-01-02 | AVP | 0.02499 | 17.3% | 0.4311% | 6.9% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00166 | 230.9% | 0.3837% | 6.1% |  |
| 2012-05-07 | CTSH@2004-01-02 | CTSH | -0.01921 | -19.2% | 0.3685% | 5.9% |  |
| 2012-04-26 | NIHD@2004-01-02 | NIHD | -0.01335 | -23.2% | 0.3094% | 4.9% |  |
| 2012-10-31 | WRNC@2004-01-02 | WRC | 0.00719 | 38.7% | 0.2783% | 4.4% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00279 | -92.8% | 0.2589% | 4.1% | yes |
| 2012-10-04 | INFA@2004-01-02 | INFA | -0.01105 | -22.6% | 0.2497% | 4.0% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00178 | 134.8% | 0.2400% | 3.8% |  |
| 2021-05-07 | CCXI@2012-02-08 | CCXI | -0.00373 | -61.9% | 0.2309% | 3.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.10

- Top 1% of name-days: -404% of the gross P&L (16% of the absolute contributions); top 10 names: -78%.
- Returns clipped at ±30%: gross Sharpe 0.11 (return a year 0.22% against 0.20%).
- Against the market: long side 0.81% a year (Sharpe 0.44), short side -0.61% (Sharpe -0.32; positive = its names lagged the market); long share 403%. Raw: long 2.04%, short -1.84%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 347% | 0.70% | 0.50 | 0.09 |
| mid | -184% | -0.37% | -0.27 | 0.10 |
| high | -62% | -0.13% | -0.11 | 0.13 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| VSAT@2004-01-02 | VSAT | -0.126% | -62.5% | 143 |
| ENTA@2013-03-21 | ENTA | 0.123% | 61.3% | 103 |
| TDSC@2004-01-02 | DDD | 0.123% | 61.1% | 152 |
| KMRT@2004-01-02 | SHLD | -0.100% | -49.7% | 15 |
| CREE@2004-01-02 | WOLF | -0.096% | -47.5% | 87 |
| MIK@2014-06-27 | MIK | 0.094% | 46.5% | 14 |
| HZNP@2011-07-28 | HZNP | -0.091% | -45.4% | 125 |
| HOME@2016-08-04 | HOME | 0.088% | 43.6% | 12 |
| ATNX@2017-06-14 | ATNX | -0.085% | -42.4% | 30 |
| DOMO@2018-06-29 | DOMO | -0.085% | -42.4% | 6 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-06-10 | KMRT@2004-01-02 | SHLD | 0.05420 | -19.4% | -1.0497% | -52.2% |  |
| 2020-12-14 | DOMO@2018-06-29 | DOMO | -0.03697 | 20.8% | -0.7703% | -38.3% |  |
| 2019-11-19 | ATNX@2017-06-14 | ATNX | -0.02030 | 35.7% | -0.7241% | -36.0% |  |
| 2020-04-29 | CROX@2006-02-08 | CROX | -0.06793 | 10.4% | -0.7048% | -35.1% |  |
| 2012-07-31 | MGLN@2004-01-06 | MGLN | 0.04892 | -13.2% | -0.6435% | -32.0% |  |
| 2016-09-07 | WDC@2004-01-02 | WDC | -0.05189 | 12.1% | -0.6275% | -31.2% |  |
| 2017-12-13 | FNSR@2004-01-02 | FNSR | -0.02540 | 22.8% | -0.5790% | -28.8% |  |
| 2020-03-09 | MTDR@2012-02-02 | MTDR | -0.00874 | -64.1% | 0.5606% | 27.9% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | -0.00577 | 95.9% | -0.5532% | -27.5% |  |
| 2020-04-29 | FCFS@2004-01-02 | FCFS | -0.05590 | 9.4% | -0.5255% | -26.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.23 | -0.01 | 0.13 |

## Trials

Trials in this window, every evaluation counted: **82,728**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
