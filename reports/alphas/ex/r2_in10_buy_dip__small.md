# r2_in10_buy_dip__small

IN10: a purchase after a sharp fall. Discretionary open-market purchase owner-days (IN1's EV_BUY: code P, no 10b5-1 flag, priced within 20% of the close, officers and directors who are people) of at least $25,000, known by 15:30; Z = the industry-adjusted log return over the L sessions before the first trade date / (sigma63 sqrt(L)); events with Z <= -2, x = min(-Z, 4) / 2, L = 10, decayed over 20 sessions, traded in the less liquid half only.

Family IN, catalogue idea IN10; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.35** |
| Sharpe, gross, unsmoothed | -0.20 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.45 / -0.27 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.46 / -0.12 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 231% / 26% / 101% |
| rank IC (1 session ahead), mean | 0.0001 |
| IC information ratio, annualised | 0.02 |
| IC t-stat (Newey-West, 10 lags) | 0.04 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | 0.0018 / 0.20 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.59 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.35 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.16 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.16 |
| Sharpe, net, traded one session later | 0.15 |
| Sharpe, net of the cost model ($100M) | -0.37 |
| annual return, net of 5 bps | 0.49% |
| daily turnover | 3.0% |
| cost-model cost a year | 2.04% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.14% / -0.07% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 29% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.83.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.35 | 0.36 |
| best-gross half-life | 60 | 40 |
| Sharpe, gross, unsmoothed | -0.20 | -0.10 |
| residual Sharpe after momentum and reversal | 0.45 | 0.31 |
| Sharpe, gross, returns clipped at ±30% | 0.46 | 0.40 |
| rank IC x 100 | 0.01 | -0.27 |
| IC t-stat | 0.04 | -1.04 |
| P&L t-stat, gross, unsmoothed | -0.59 | -0.31 |
| Sharpe, gross, best-net half-life | 0.35 | 0.36 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.16 | 0.22 |
| best-net half-life | 60 | 40 |
| style R² | 0.20 | 0.33 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.35 | **0.45** | -0.23 | 0.06 | 0.12 |
| unsmoothed (h0) | -0.20 | -0.27 | -0.05 | 0.08 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.14 | 0.11 | -0.19 | -0.05 | 0.03 | -0.02 | -0.31 | -0.09 | -0.16 | 0.00 | 0.21 | 0.27 | 0.24 | 0.27 | -0.15 | 0.20 | -0.12 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.62 | -0.20 | -1.41% | 0.88% | 7.0% |
| 2 | -0.58 | -0.28 | -1.44% | 0.67% | 5.3% |
| 5 | -0.50 | -0.22 | -1.29% | 0.62% | 4.9% |
| 10 | -0.41 | -0.14 | -1.15% | 0.62% | 4.9% |
| 20 | 0.07 | 0.30 | 0.23% | 0.54% | 4.3% |
| 40 | 0.14 | 0.33 | 0.46% | 0.41% | 3.3% |
| 60 | 0.16 | 0.35 | 0.49% | 0.38% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.01 | -0.02 | -0.09 | -0.20 | -0.27 | -0.30 | -0.19 | -0.08 | -0.11 | -0.16 | -0.14 | -0.11 | -0.09 | 0.18 | 0.26 | 0.33 | 0.44 | 0.42 | 0.35 | 0.39 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.58 | 1.12 | 0.88 | -1.48 | -1.86 | 1.12 | 0.88 |
| 2013 | 0.22 | 2.15 | 1.88 | -0.02 | -0.32 | 2.15 | 1.88 |
| 2014 | 0.48 | 0.33 | 0.12 | 0.42 | -0.13 | 0.33 | 0.12 |
| 2015 | 0.34 | -0.45 | -0.64 | 0.28 | -0.19 | -0.45 | -0.64 |
| 2016 | -1.43 | 1.27 | 1.06 | 0.62 | 0.17 | 1.27 | 1.06 |
| 2017 | -0.23 | -0.59 | -0.82 | -0.20 | -0.64 | -0.59 | -0.82 |
| 2018 | -0.50 | -0.09 | -0.31 | 0.75 | 0.22 | -0.09 | -0.31 |
| 2019 | 0.48 | -0.02 | -0.21 | -1.42 | -2.01 | -0.02 | -0.21 |
| 2020 | 1.64 | -1.33 | -1.52 | -1.83 | -2.03 | -1.33 | -1.52 |
| 2021 | 1.51 | 1.85 | 1.76 | 1.04 | 0.78 | 1.85 | 1.76 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.35

- Top 1% of name-days: 231% of the gross P&L (26% of the absolute contributions); top 10 names: 101%.
- Returns clipped at ±30%: gross Sharpe 0.46 (return a year 1.34% against 1.10%).
- Against the market: long side 1.14% a year (Sharpe 0.32), short side -0.07% (Sharpe -0.03; positive = its names lagged the market); long share 106%. Raw: long 7.14%, short -6.04%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 54% | 0.60% | 0.23 | 0.61 |
| mid | 52% | 0.58% | 0.37 | 0.28 |
| high | -7% | -0.07% | -0.33 | 0.01 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AMHC@2004-01-02 | TVTY | 0.292% | 26.5% | 2272 |
| DRNA@2014-01-30 |  | 0.254% | 23.1% | 544 |
| ARNA@2004-01-02 | ARNA | 0.176% | 16.0% | 878 |
| AMRX@2018-05-07 | AMRX | -0.153% | -13.9% | 41 |
| IG@2004-01-02 | TLGT | 0.146% | 13.3% | 221 |
| DCO@2004-01-02 | DCO | 0.143% | 13.0% | 706 |
| SGMS@2004-01-02 | SGMS | 0.132% | 11.9% | 2176 |
| INSY@2013-05-02 | INSY | 0.127% | 11.5% | 1166 |
| HERO@2005-10-27 | HERO | -0.127% | -11.5% | 258 |
| HRIw@2016-06-20 | HRI | 0.122% | 11.1% | 895 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-11-18 | DRNA@2014-01-30 | DRNA | 0.03077 | 78.7% | 2.4219% | 22.0% |  |
| 2021-12-13 | ARNA@2004-01-02 | ARNA | 0.01648 | 80.4% | 1.3250% | 12.0% |  |
| 2014-02-06 | ZONA@2004-01-02 | RPRX | 0.05018 | 15.8% | 0.7914% | 7.2% |  |
| 2017-08-10 | BW@2015-07-01 | BW | 0.01091 | -72.3% | -0.7886% | -7.2% |  |
| 2017-03-01 | BW@2015-07-01 | BW | 0.02008 | -37.4% | -0.7508% | -6.8% |  |
| 2019-07-10 | AMRX@2018-05-07 | AMRX | 0.02024 | -36.0% | -0.7280% | -6.6% |  |
| 2015-07-24 | IG@2004-01-02 | IG | 0.03744 | 19.0% | 0.7123% | 6.5% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | 0.00773 | 87.7% | 0.6777% | 6.2% |  |
| 2019-07-22 | LCI@2004-01-02 | LCI | 0.01628 | 40.8% | 0.6641% | 6.0% |  |
| 2014-01-23 | HERO@2005-10-27 | HERO | 0.04384 | -15.1% | -0.6633% | -6.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.20

- Top 1% of name-days: -36% of the gross P&L (37% of the absolute contributions); top 10 names: 68%.
- Returns clipped at ±30%: gross Sharpe -0.12 (return a year -0.28% against -0.46%).
- Against the market: long side -0.10% a year (Sharpe -0.03), short side -0.36% (Sharpe -0.19; positive = its names lagged the market); long share 21%. Raw: long 1.23%, short -1.69%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 105% | -0.48% | -0.25 | 0.20 |
| mid | -5% | 0.02% | 0.02 | 0.10 |
| high | -0% | 0.00% | 0.32 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| VVI@2004-01-02 | VVI | -0.166% | 36.1% | 732 |
| IVC@2004-01-02 | IVC | -0.150% | 32.6% | 550 |
| CRK@2004-01-02 | CRK | 0.123% | -26.9% | 69 |
| UNT@2004-01-02 | UNT | -0.123% | 26.8% | 617 |
| EXTR@2004-01-02 | EXTR | -0.112% | 24.5% | 326 |
| GTT@2013-06-17 | GTT | 0.112% | -24.4% | 324 |
| AXK@2004-01-02 | AXDX | 0.107% | -23.3% | 407 |
| CHGO@2004-01-02 | BJRI | -0.106% | 23.0% | 726 |
| LPI@2011-12-15 | LPI | 0.104% | -22.6% | 81 |
| NGVT@2016-05-16 | NGVT | -0.101% | 22.0% | 340 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-12-17 | CRK@2004-01-02 | CRK | 0.03391 | 23.6% | 0.8018% | -17.5% |  |
| 2020-03-09 | SM@2004-01-02 | SM | 0.01267 | -61.3% | -0.7760% | 16.9% |  |
| 2014-12-19 | CRK@2004-01-02 | CRK | 0.03173 | 22.5% | 0.7153% | -15.6% |  |
| 2020-03-09 | MRC@2012-04-12 | MRC | 0.01269 | -51.4% | -0.6523% | 14.2% |  |
| 2018-12-26 | LE@2014-04-07 | LE | 0.04681 | 13.7% | 0.6415% | -14.0% |  |
| 2019-11-13 | PRTY@2015-04-16 | PRTY | 0.02744 | -22.2% | -0.6097% | 13.3% |  |
| 2016-12-20 | KNDI@2008-03-18 | KNDI | 0.05431 | 10.4% | 0.5657% | -12.3% |  |
| 2013-03-05 | ZOLT@2004-01-02 | ZOLT | 0.04042 | 13.7% | 0.5550% | -12.1% |  |
| 2013-03-26 | LOGM@2009-07-01 | LOGM | 0.02785 | 19.6% | 0.5451% | -11.9% |  |
| 2015-01-05 | HEES@2006-01-31 | HEES | 0.04684 | -11.4% | -0.5352% | 11.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.07 | -0.12 | 3.84 |

## Trials

Trials in this window, every evaluation counted: **40,210**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
