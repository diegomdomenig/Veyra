# r2_in10_buy_dip__ctr1_h5

IN10: a purchase after a sharp fall. Discretionary open-market purchase owner-days (IN1's EV_BUY: code P, no 10b5-1 flag, priced within 20% of the close, officers and directors who are people) of at least $25,000, known by 15:30; Z = the industry-adjusted log return over the L sessions before the first trade date / (sigma63 sqrt(L)); signed size ln((1 + bps of market cap at K-1) / 2) (IN1's scale: purchases above 1 bp count for, smaller ones against) on the events with Z <= -2, L = 10, decayed over 5 sessions.

Family IN, catalogue idea IN10; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.10** |
| Sharpe, gross, unsmoothed | 1.10 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.23 / 1.23 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.01 / 1.01 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 100% / 51% / 7% |
| rank IC (1 session ahead), mean | 0.0156 |
| IC information ratio, annualised | 2.96 |
| IC t-stat (Newey-West, 10 lags) | 1.46 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | 0.0174 / 1.08 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.77 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 1.10 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.84 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.84 |
| Sharpe, net, traded one session later | -0.03 |
| Sharpe, net of the cost model ($100M) | -0.90 |
| annual return, net of 5 bps | 0.71% |
| daily turnover | 1.9% |
| cost-model cost a year | 1.81% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.02% / 0.97% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 3% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.10 | 0.96 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.10 | 0.96 |
| residual Sharpe after momentum and reversal | 1.23 | 0.99 |
| Sharpe, gross, returns clipped at ±30% | 1.01 | 0.85 |
| rank IC x 100 | 1.56 | -0.18 |
| IC t-stat | 1.46 | -0.22 |
| P&L t-stat, gross, unsmoothed | 1.77 | 1.64 |
| Sharpe, gross, best-net half-life | 1.10 | 0.96 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.84 | 0.74 |
| best-net half-life | 0 | 0 |
| style R² | 0.08 | 0.06 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.10 | **1.23** | -0.00 | -0.03 | 0.02 |
| unsmoothed (h0) | 1.10 | 1.23 | -0.00 | -0.03 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.18 | -0.10 | 0.02 | -0.03 | 0.00 | -0.10 | -0.01 | 0.17 | 0.02 | 0.01 | -0.04 | -0.01 | -0.06 | -0.10 | 0.03 | 0.08 | 1.26 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.84 | 1.10 | 0.71% | 0.24% | 1.9% |
| 2 | 0.10 | 0.32 | 0.09% | 0.19% | 1.5% |
| 5 | -0.20 | -0.02 | -0.20% | 0.17% | 1.4% |
| 10 | -0.41 | -0.24 | -0.48% | 0.18% | 1.4% |
| 20 | -0.22 | -0.06 | -0.32% | 0.19% | 1.5% |
| 40 | -0.16 | -0.03 | -0.34% | 0.21% | 1.7% |
| 60 | 0.12 | 0.26 | 0.28% | 0.23% | 1.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 1.56 | 1.71 | 2.19 | 2.20 | 1.46 | 1.11 | -0.13 | -1.40 | -1.15 | -1.41 | -1.72 | -0.97 | -1.34 | 0.01 | -0.64 | 0.95 | 0.82 | 1.92 | 0.55 | -0.99 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2014 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2015 | 4.52 | 1.43 | 1.06 | 1.43 | 1.06 | 1.43 | 1.06 |
| 2016 | -0.11 | -0.17 | -0.78 | -0.17 | -0.78 | -0.17 | -0.78 |
| 2017 | -7.74 | 1.00 | 0.48 | 1.00 | 0.48 | 1.00 | 0.48 |
| 2018 | -1.53 | -0.74 | -1.76 | -0.74 | -1.76 | -0.74 | -1.76 |
| 2019 | 2.81 | 1.85 | 1.37 | 1.85 | 1.37 | 1.85 | 1.37 |
| 2020 | 3.31 | 3.22 | 3.07 | 3.22 | 3.07 | 3.22 | 3.07 |
| 2021 | nan | n/a | n/a | n/a | n/a | n/a | n/a |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.10

- Top 1% of name-days: 100% of the gross P&L (51% of the absolute contributions); top 10 names: 7%.
- Returns clipped at ±30%: gross Sharpe 1.01 (return a year 0.87% against 0.95%).
- Against the market: long side -0.02% a year (Sharpe -0.01), short side 0.97% (Sharpe 0.65; positive = its names lagged the market); long share -2%. Raw: long -1.19%, short 2.15%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 19% | 0.18% | 0.21 | 0.01 |
| mid | 72% | 0.69% | 0.59 | 0.01 |
| high | 9% | 0.09% | 0.12 | 0.01 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MTDR@2012-02-02 | MTDR | 0.158% | 16.6% | 67 |
| CHGO@2004-01-02 | BJRI | -0.093% | -9.8% | 67 |
| RRGB@2004-01-02 | RRGB | 0.081% | 8.5% | 67 |
| CLR@2007-05-15 | CLR | -0.074% | -7.8% | 67 |
| RLGY@2012-10-11 | RLGY | -0.072% | -7.6% | 67 |
| SM@2004-01-02 | SM | 0.072% | 7.5% | 67 |
| AMHC@2004-01-02 | TVTY | -0.070% | -7.4% | 67 |
| SGMS@2004-01-02 | SGMS | 0.064% | 6.7% | 67 |
| USCR@2011-02-01 | USCR | -0.064% | -6.7% | 60 |
| UNVR@2015-06-18 | UNVR | 0.062% | 6.5% | 54 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-09 | MTDR@2012-02-02 | MTDR | -0.01473 | -64.1% | 0.9443% | 9.9% |  |
| 2020-03-09 | SM@2004-01-02 | SM | -0.01474 | -61.3% | 0.9027% | 9.5% |  |
| 2020-03-09 | CLR@2007-05-15 | CLR | 0.01623 | -52.5% | -0.8525% | -9.0% |  |
| 2020-03-06 | MTDR@2012-02-02 | MTDR | -0.01766 | -27.9% | 0.4934% | 5.2% |  |
| 2020-03-10 | CLR@2007-05-15 | CLR | 0.01362 | 33.2% | 0.4521% | 4.8% |  |
| 2020-03-19 | CNK@2007-04-24 | CNK | 0.00587 | 73.1% | 0.4292% | 4.5% |  |
| 2020-03-09 | UCO@2004-01-02 | AROC | 0.01494 | -26.2% | -0.3915% | -4.1% |  |
| 2020-03-05 | RRGB@2004-01-02 | RRGB | -0.01735 | -21.2% | 0.3682% | 3.9% |  |
| 2020-03-24 | LACO@2004-01-02 | GDEN | 0.00669 | 51.8% | 0.3464% | 3.6% |  |
| 2020-03-09 | ASIXw@2016-09-15 | ASIX | 0.01531 | -22.3% | -0.3411% | -3.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 1.87 | 0.79 | 1.74 |

## Trials

Trials in this window, every evaluation counted: **40,924**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
