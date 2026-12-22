### Three facts that bother me

1. **News is not the border.** A fall of 8% inside the session comes back with news (31.7, t 4.5) and without it (44.6). News halts: following the reopening loses 112-201 bp (TS61), fading earns ~100. Overnight, the same kind of news goes on for 71. So one story continues or reverses depending on *how the price got there*. The table calls it "session or night"; I doubt that this is the cause.
2. **The up side is not dull, it cancels.** Up 8%, bought: 0.8 for the decade, but +21.7 in 2012-17 and -17.9 in 2018-21. Something positive and something negative, with changing weights. The down side stayed at 70 and 71.
3. **Our most interesting hours are censored.** NE68 sold at 09:35 has 225 trades against 5,701 in the auction: Rule 201 removed the rest. CF11b "from 10:00 to the close, 4.6" has 3,129 of 5,105 trades: the shallow ones. NE68 itself earns 32 by 10:00 and 71 by the close, so 39 *after* 10:00 on the full set. Nobody has seen what the restricted names do after the open, and any statement such as "it's over by 10:00" is about the wrong stocks.

### What I think causes them: four actors

- **The slow holder.** An institution can't sell 1% of a company in the opening auction (5-10% of the day's volume). It needs a meeting, then a schedule. His unsold rest is the drift. Only falls have him: you can only be forced to sell what you own. Nobody is forced to buy a riser.
- **The attentive household.** Buys whatever is on the list, up *or* down (a gap of 8% either way is on it), at the open. Call its overpricing `a`, and the institutions' unfinished business `u`. Down: -(u + a) = -71. Up: u - a = 0.8. So u = a = 35. By halves: u 46, a 24, then u 27, a 45. Reading got faster, households got louder. That is arithmetic, not proof, but it makes a hard prediction: split risers by household interest and you get +35 and -35, not two zeros.
- **The stop and the margin desk.** Only exist on a *path*. A gap contains no cascade: all stops fire in one print.
- **The risk model.** Reacts to the size of a move, not to its sign.

### Ideas

**A1 · Two crowds in every gap.** 09:25, news, up 8%. Trailing 20-session retail share of volume (sub-penny, known the evening before): bottom third bought in the auction, top third sold; falls: top third should fall most. *Why nobody:* everybody saw "mirror 0.8" and closed the file. *Kills it:* low-retail risers under +15.

**A2 · Who is left to sell.** Falls on news, ranked by days-to-sell: shares held by active 13F managers over 21-day volume. Same story, but the fuel is measured. Also gives the exit: a two-day hold only for the top group. *Kills it:* no slope after controlling for size rank.

**A3 · No shorts, no bid.** On a bad morning the only natural buyer is the short who takes profit. Falls in names with *low* short crowding have none; crowded ones have a bid. Short NE68 only where nobody was short (also the cheap borrow, which solves half of our practical problem). For risers the crowded group should keep going. *Kills it:* crowded fallers fall as much.

**A4 · The second morning.** Reports at 07:00 leave analysts no time; their target cuts and downgrades come out the *next* morning. Reports at 16:05 have them before the first open. So falls after morning reports should have a second leg (day-0 close to day-1 open and close), evening ones none. Timing comes from the release minute, known. *Kills it:* the same second leg after evening reports.

**A5 · The risk model does not know the sign.** After a five-sigma day, up or down, every quant book's risk estimate for that name jumps, and positions are cut at the next rebalancing, long *and* short ones. So the next session's flow has the opposite sign of the crowd's position, whatever the direction of the move: crowded shorts are bought back, names those funds own are sold. Open to close of day 1, sign = short crowding (short volume and interest) minus hedge-fund ownership. *Kills it:* the same sort earns as much without the move the day before.

**A6 · A real cascade, not a touch.** First-touch triggers select local extremes: of course they bounce. At a *fixed* clock (12:00, 14:00) take names down 8% since the open that opened flat. If those bounce too, there is a forced seller; if not, PF45 is partly a price of standing in front of a moving price. Then split by shape: one burst of 15 minutes against a slide of three hours.

**A7 · Bounce by day, give back by night, again.** PF45: 44.6 at the close, 26.0 at the next open. The night takes 18.6, and TS96 earns 16.6 the next morning after 10:00. Day traders who bought the fall go home flat; margin calls are met in the morning. Three legs: long from the touch, short from close to open (names that did not reach -10%), long again at 10:00. The night leg costs two auctions, 5 bp. *Kills it:* names down 8% at the open and flat since show the same night.

**A8 · The first crack.** Same -8%, two pasts: a stock at its high (holders with a gain, quality and low-volatility mandates, first disappointment) or one already 40% down (holders with a loss don't sell, shorts have won). Two theories predict opposite signs: Frazzini's disposition says losers drift further, mandates say winners do. We have never sorted falls by what the stock did before.

**A9 · Buy before the Form 4.** Insiders may trade two sessions after results. Companies whose officers bought after an earlier fall will buy this one. Long from the open of day 2, before their filings on days 3-5 (which earn 32 to the close, 72 in three sessions). *Kills it:* fallers whose insiders never bought do as well.

**A10 · Nobody wants to show it.** A holding that crashes in the last two weeks of a quarter must be gone by the date of the 13F and the fund report. Falls there should drift until quarter end and stop on day one; the same falls in weeks 1-6 shouldn't.