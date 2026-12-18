# r2_in10_buy_dip__bps1_h10

IN10: a purchase after a sharp fall. Discretionary open-market purchase owner-days (IN1's EV_BUY: code P, no 10b5-1 flag, priced within 20% of the close, officers and directors who are people) of at least $25,000, known by 15:30; Z = the industry-adjusted log return over the L sessions before the first trade date / (sigma63 sqrt(L)); events with Z <= -2, x = min(-Z, 4) / 2, only purchases of at least 1 bp of market cap at K-1, L = 10, decayed over 10 sessions.

Family IN, catalogue idea IN10; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **-0.00** |
| Sharpe, gross, unsmoothed | -0.07 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | -0.10 / -0.20 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.10 / 0.00 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -122193% / 37% / 3474% |
| rank IC (1 session ahead), mean | 0.0182 |
| IC information ratio, annualised | 2.00 |
| IC t-stat (Newey-West, 10 lags) | 1.10 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | 0.0055 / 0.25 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.29 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | -0.00 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.09 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.09 |
| Sharpe, net, traded one session later | -0.16 |
| Sharpe, net of the cost model ($100M) | -0.56 |
| annual return, net of 5 bps | -0.13% |
| daily turnover | 0.8% |
| cost-model cost a year | 0.80% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.25% / -0.26% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 2% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.81.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.00 | 0.29 |
| best-gross half-life | 20 | 20 |
| Sharpe, gross, unsmoothed | -0.07 | -0.10 |
| residual Sharpe after momentum and reversal | -0.10 | 0.11 |
| Sharpe, gross, returns clipped at ±30% | 0.10 | 0.33 |
| rank IC x 100 | 1.82 | 0.12 |
| IC t-stat | 1.10 | 0.15 |
| P&L t-stat, gross, unsmoothed | -0.29 | -0.40 |
| Sharpe, gross, best-net half-life | -0.00 | 0.29 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.09 | 0.25 |
| best-net half-life | 20 | 20 |
| style R² | 0.13 | 0.32 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | -0.00 | **-0.10** | -0.04 | 0.07 | 0.05 |
| unsmoothed (h0) | -0.07 | -0.20 | -0.00 | 0.04 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.19 | 0.19 | -0.06 | -0.08 | 0.01 | 0.06 | -0.11 | -0.21 | -0.10 | -0.01 | 0.14 | 0.15 | 0.19 | 0.12 | -0.09 | 0.13 | -0.46 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.18 | -0.07 | -0.17% | 0.10% | 0.8% |
| 2 | -0.44 | -0.35 | -0.44% | 0.09% | 0.7% |
| 5 | -0.24 | -0.16 | -0.27% | 0.09% | 0.7% |
| 10 | -0.39 | -0.31 | -0.48% | 0.09% | 0.7% |
| 20 | -0.09 | -0.00 | -0.13% | 0.10% | 0.8% |
| 40 | -0.26 | -0.16 | -0.46% | 0.13% | 1.0% |
| 60 | -0.13 | -0.02 | -0.27% | 0.16% | 1.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 1.82 | 0.59 | 0.21 | 0.59 | -0.38 | 0.11 | -0.26 | -2.11 | -1.08 | -1.09 | -0.57 | 0.06 | -0.25 | -0.06 | -1.02 | -1.54 | -1.39 | -0.45 | -0.25 | 1.81 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2014 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2015 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2016 | 0.26 | 1.55 | 1.40 | 0.45 | -0.04 | 1.55 | 1.40 |
| 2017 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2018 | -1.81 | -1.54 | -1.71 | -1.31 | -1.56 | -1.54 | -1.71 |
| 2019 | 1.07 | 0.84 | 0.63 | 1.88 | 1.65 | 0.84 | 0.63 |
| 2020 | 4.23 | -0.08 | -0.20 | -0.25 | -0.41 | -0.08 | -0.20 |
| 2021 | nan | n/a | n/a | n/a | n/a | n/a | n/a |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe -0.00

- Top 1% of name-days: -122193% of the gross P&L (37% of the absolute contributions); top 10 names: 3474%.
- Returns clipped at ±30%: gross Sharpe 0.10 (return a year 0.13% against -0.00%).
- Against the market: long side 0.25% a year (Sharpe 0.10), short side -0.26% (Sharpe -0.17; positive = its names lagged the market); long share -6981%. Raw: long 1.98%, short -1.98%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -17850% | 0.26% | 0.24 | 0.04 |
| mid | -51% | 0.00% | 0.00 | 0.03 |
| high | 18001% | -0.26% | -0.43 | 0.02 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MTDR@2012-02-02 | MTDR | -0.182% | 12559.1% | 207 |
| LPI@2011-12-15 | LPI | 0.143% | -9852.0% | 100 |
| RLGY@2012-10-11 | RLGY | -0.129% | 8940.3% | 187 |
| BGC@2004-01-02 |  | 0.121% | -8341.2% | 74 |
| VVI@2004-01-02 | VVI | -0.104% | 7181.7% | 251 |
| OLG@2004-01-02 | BRS | 0.098% | -6756.6% | 100 |
| SCTY@2012-12-13 | SCTY | 0.097% | -6728.1% | 44 |
| MRC@2012-04-12 | MRC | -0.096% | 6602.6% | 207 |
| KPPC@2007-05-29 |  | 0.095% | -6567.1% | 100 |
| TPGE@2017-06-29 | MGY | -0.093% | 6435.8% | 71 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-09 | MTDR@2012-02-02 | MTDR | 0.01796 | -64.1% | -1.1513% | 7959.8% |  |
| 2020-03-09 | MRC@2012-04-12 | MRC | 0.01892 | -51.4% | -0.9722% | 6721.5% |  |
| 2020-03-09 | CLR@2007-05-15 | CLR | 0.01834 | -52.5% | -0.9633% | 6660.0% |  |
| 2020-03-10 | CLR@2007-05-15 | CLR | 0.01727 | 33.2% | 0.5732% | -3963.1% |  |
| 2020-03-06 | MTDR@2012-02-02 | MTDR | 0.02035 | -27.9% | -0.5686% | 3931.0% |  |
| 2019-09-16 | CRC@2014-12-01 | CRC | 0.01417 | 38.0% | 0.5384% | -3722.0% |  |
| 2020-03-12 | AMHC@2004-01-02 | TVTY | 0.01432 | -37.6% | -0.5383% | 3721.8% |  |
| 2020-03-19 | UCO@2004-01-02 | AROC | 0.00730 | 66.2% | 0.4830% | -3339.3% |  |
| 2020-03-19 | EBIX@2004-01-02 | EBIX | 0.00780 | 58.6% | 0.4571% | -3160.4% |  |
| 2018-12-21 | PRGO@2004-01-02 | PRGO | 0.01499 | -29.3% | -0.4389% | 3034.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.07

- Top 1% of name-days: 1499% of the gross P&L (38% of the absolute contributions); top 10 names: 1410%.
- Returns clipped at ±30%: gross Sharpe 0.00 (return a year 0.00% against -0.06%).
- Against the market: long side -0.39% a year (Sharpe -0.21), short side 0.32% (Sharpe 0.27; positive = its names lagged the market); long share 612%. Raw: long -1.21%, short 1.15%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -59% | 0.04% | 0.05 | 0.01 |
| mid | 125% | -0.08% | -0.17 | 0.01 |
| high | 34% | -0.02% | -0.05 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MTDR@2012-02-02 | MTDR | -0.153% | 245.2% | 47 |
| CHGO@2004-01-02 | BJRI | -0.102% | 164.0% | 51 |
| VVI@2004-01-02 | VVI | -0.100% | 160.4% | 51 |
| RLGY@2012-10-11 | RLGY | -0.093% | 149.0% | 47 |
| AMHC@2004-01-02 | TVTY | -0.085% | 136.7% | 51 |
| CLR@2007-05-15 | CLR | -0.078% | 125.5% | 51 |
| USCR@2011-02-01 | USCR | -0.070% | 112.5% | 51 |
| TPGE@2017-06-29 | MGY | -0.069% | 111.3% | 31 |
| MRC@2012-04-12 | MRC | -0.065% | 104.8% | 47 |
| SIX@2010-06-21 | SIX | -0.063% | 100.6% | 51 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-09 | MTDR@2012-02-02 | MTDR | 0.01443 | -64.1% | -0.9252% | 148.5% |  |
| 2020-03-09 | MRC@2012-04-12 | MRC | 0.01515 | -51.4% | -0.7786% | 125.0% |  |
| 2020-03-09 | CLR@2007-05-15 | CLR | 0.01481 | -52.5% | -0.7780% | 124.9% |  |
| 2020-03-06 | MTDR@2012-02-02 | MTDR | 0.01969 | -27.9% | -0.5502% | 88.3% |  |
| 2020-03-10 | CLR@2007-05-15 | CLR | 0.01472 | 33.2% | 0.4886% | -78.4% |  |
| 2020-04-06 | PLCE@2004-01-02 | PLCE | 0.01297 | 33.9% | 0.4392% | -70.5% |  |
| 2020-03-09 | UCO@2004-01-02 | AROC | 0.01514 | -26.2% | -0.3967% | 63.7% |  |
| 2020-04-07 | GIII@2004-01-02 | GIII | 0.01673 | 23.3% | 0.3895% | -62.5% |  |
| 2020-04-06 | GIII@2004-01-02 | GIII | 0.01223 | 30.8% | 0.3767% | -60.5% |  |
| 2020-03-19 | CNK@2007-04-24 | CNK | 0.00475 | 73.1% | 0.3476% | -55.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 1.93 | 0.10 | 1.96 |

## Trials

Trials in this window, every evaluation counted: **41,078**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
