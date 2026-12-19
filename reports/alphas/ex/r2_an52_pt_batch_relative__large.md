# r2_an52_pt_batch_relative__large

As main, ranks 1-1,000 only (market cap at t-1).

Family AN, catalogue idea AN52; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.28** |
| Sharpe, gross, unsmoothed | 0.27 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.22 / 0.22 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.27 / 0.26 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -68% / 27% / -66% |
| rank IC (1 session ahead), mean | 0.0011 |
| IC information ratio, annualised | 0.86 |
| IC t-stat (Newey-West, 10 lags) | 2.24 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0075 / 2.53 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.97 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.22 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.03 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.02 |
| Sharpe, net, traded one session later | 0.10 |
| Sharpe, net of the cost model ($100M) | -0.06 |
| annual return, net of 5 bps | 0.07% |
| daily turnover | 2.9% |
| cost-model cost a year | 0.60% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.87% / -0.31% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 53% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.72.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.28 | 0.07 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.27 | 0.04 |
| residual Sharpe after momentum and reversal | 0.22 | 0.08 |
| Sharpe, gross, returns clipped at ±30% | 0.27 | 0.07 |
| rank IC x 100 | 0.11 | 0.03 |
| IC t-stat | 2.24 | 0.56 |
| P&L t-stat, gross, unsmoothed | 0.97 | 0.13 |
| Sharpe, gross, best-net half-life | 0.22 | 0.07 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.03 | -0.12 |
| best-net half-life | 20 | 5 |
| style R² | 0.20 | 0.16 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.28 | **0.22** | 0.22 | -0.06 | 0.15 |
| unsmoothed (h0) | 0.27 | 0.22 | 0.22 | -0.06 | 0.13 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.08 | 0.11 | 0.05 | -0.05 | -0.01 | 0.40 | 0.04 | 0.18 | 0.11 | -0.20 | -0.19 | -0.17 | -0.11 | 0.17 | 0.20 | -0.03 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.13 | 0.27 | -0.37% | 1.02% | 8.1% |
| 2 | -0.03 | 0.28 | -0.08% | 0.71% | 5.6% |
| 5 | 0.02 | 0.28 | 0.04% | 0.58% | 4.6% |
| 10 | -0.10 | 0.13 | -0.26% | 0.46% | 3.7% |
| 20 | 0.03 | 0.22 | 0.07% | 0.37% | 2.9% |
| 40 | 0.01 | 0.18 | 0.02% | 0.29% | 2.3% |
| 60 | -0.02 | 0.15 | -0.04% | 0.26% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.11 | 0.10 | 0.08 | 0.10 | 0.11 | 0.14 | 0.12 | 0.12 | 0.09 | 0.10 | 0.13 | 0.09 | 0.09 | 0.10 | 0.10 | 0.07 | 0.12 | 0.08 | 0.08 | 0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.08 | 0.78 | 0.39 | -0.41 | -1.03 | 0.16 | -0.08 |
| 2013 | 0.10 | 0.55 | 0.12 | 0.82 | 0.20 | 0.76 | 0.39 |
| 2014 | 0.07 | 0.09 | -0.14 | 0.36 | 0.04 | 0.38 | 0.21 |
| 2015 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2016 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2017 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2018 | -0.03 | -0.43 | -0.69 | -0.27 | -0.60 | 0.04 | -0.18 |
| 2019 | 0.07 | 0.70 | 0.38 | 0.75 | 0.26 | 0.11 | -0.11 |
| 2020 | 0.11 | 0.39 | 0.10 | 0.51 | 0.07 | 0.16 | -0.05 |
| 2021 | 0.25 | 0.08 | -0.29 | 0.26 | -0.32 | 0.61 | 0.35 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.28

- Top 1% of name-days: -68% of the gross P&L (27% of the absolute contributions); top 10 names: -66%.
- Returns clipped at ±30%: gross Sharpe 0.27 (return a year 0.72% against 0.77%).
- Against the market: long side 0.85% a year (Sharpe 0.27), short side -0.12% (Sharpe -0.04; positive = its names lagged the market); long share 117%. Raw: long 5.90%, short -5.14%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -10% | -0.08% | -0.25 | 0.00 |
| mid | 61% | 0.47% | 0.43 | 0.09 |
| high | 49% | 0.38% | 0.15 | 0.46 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BLUE@2013-06-19 | BLUE | -0.244% | -31.9% | 624 |
| CXO@2007-08-03 |  | -0.222% | -29.0% | 968 |
| APA@2004-01-02 | APA | -0.214% | -28.0% | 1147 |
| ZS@2018-03-16 | ZS | 0.196% | 25.6% | 525 |
| WPXw@2011-12-12 | WPX | -0.174% | -22.8% | 251 |
| SAGE@2014-07-18 | SAGE | 0.160% | 20.9% | 459 |
| NTNX@2016-09-30 | NTNX | -0.146% | -19.1% | 525 |
| ZION@2004-01-02 | ZION | -0.142% | -18.5% | 990 |
| BAX@2004-01-02 | BAX | 0.141% | 18.4% | 796 |
| TWTR@2013-11-07 | TWTR | 0.140% | 18.3% | 507 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-10-04 | RNG@2013-09-27 | RNG | 0.03313 | 28.0% | 0.9288% | 12.2% |  |
| 2012-01-09 | QSC@2004-01-02 | QCOR | 0.10656 | 8.2% | 0.8727% | 11.4% |  |
| 2020-03-09 | WPXw@2011-12-12 | WPX | 0.01792 | -45.8% | -0.8214% | -10.7% |  |
| 2019-08-06 | PODD@2007-05-15 | PODD | 0.03787 | 21.4% | 0.8092% | 10.6% |  |
| 2019-03-22 | ZS@2018-03-16 | ZS | 0.14238 | -5.6% | -0.7962% | -10.4% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | -0.01024 | 74.6% | -0.7640% | -10.0% |  |
| 2013-10-18 | CMG@2006-01-26 | CMG | -0.04561 | 16.1% | -0.7341% | -9.6% |  |
| 2019-01-14 | PCG@2004-01-02 | PCG | -0.01384 | -52.4% | 0.7249% | 9.5% |  |
| 2019-01-04 | SQ@2015-11-19 | SQ | 0.06378 | 11.0% | 0.7009% | 9.2% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | 0.00779 | 87.0% | 0.6773% | 8.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.27

- Top 1% of name-days: -19% of the gross P&L (16% of the absolute contributions); top 10 names: -13%.
- Returns clipped at ±30%: gross Sharpe 0.26 (return a year 0.74% against 0.78%).
- Against the market: long side -0.00% a year (Sharpe -0.00), short side 0.76% (Sharpe 0.27; positive = its names lagged the market); long share -1%. Raw: long 4.46%, short -3.68%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -13% | -0.10% | -0.33 | 0.00 |
| mid | 58% | 0.46% | 0.39 | 0.09 |
| high | 54% | 0.43% | 0.16 | 0.44 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CXO@2007-08-03 |  | -0.219% | -28.0% | 619 |
| BLUE@2013-06-19 | BLUE | -0.194% | -24.8% | 171 |
| APA@2004-01-02 | APA | -0.163% | -20.8% | 850 |
| BAX@2004-01-02 | BAX | 0.160% | 20.5% | 375 |
| ACI@2004-01-02 | ACI | 0.154% | 19.7% | 26 |
| CLR@2007-05-15 | CLR | 0.152% | 19.4% | 728 |
| EXC@2004-01-02 | EXC | 0.144% | 18.4% | 784 |
| SAGE@2014-07-18 | SAGE | 0.143% | 18.3% | 153 |
| WPXw@2011-12-12 | WPX | -0.143% | -18.3% | 154 |
| NTNX@2016-09-30 | NTNX | -0.138% | -17.6% | 157 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-10-18 | CMG@2006-01-26 | CMG | -0.06470 | 16.1% | -1.0414% | -13.3% |  |
| 2019-03-11 | ZS@2018-03-16 | ZS | 0.18340 | 4.6% | 0.8482% | 10.9% |  |
| 2019-10-04 | RNG@2013-09-27 | RNG | 0.02646 | 28.0% | 0.7419% | 9.5% |  |
| 2018-12-26 | BLUE@2013-06-19 | BLUE | -0.08837 | 8.4% | -0.7419% | -9.5% |  |
| 2019-08-06 | PODD@2007-05-15 | PODD | 0.03272 | 21.4% | 0.6992% | 8.9% |  |
| 2018-12-04 | SQ@2015-11-19 | SQ | 0.05849 | -11.7% | -0.6861% | -8.8% |  |
| 2013-02-28 | GRPN@2011-11-04 | GRPN | 0.02741 | -24.3% | -0.6654% | -8.5% |  |
| 2019-05-13 | NOW@2012-06-29 | NOW | 0.12353 | -5.4% | -0.6641% | -8.5% |  |
| 2018-11-19 | SQ@2015-11-19 | SQ | 0.06048 | -10.8% | -0.6529% | -8.4% |  |
| 2018-12-26 | SQ@2015-11-19 | SQ | 0.07057 | 9.1% | 0.6400% | 8.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.03 | 0.30 | 0.10 |

## Trials

Trials in this window, every evaluation counted: **93,067**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
