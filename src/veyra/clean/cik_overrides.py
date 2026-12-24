"""Reviewed corrections of security CIKs (2026-12-17).

The security master takes each security's CIK from Massive's ticker records, and for names
that stopped trading long ago those are often another filer's: a later company that reused
the ticker (Alexion carried Vanda's CIK, Macromedia Northwest Airlines', Terra Industries
Trump Entertainment's), a 13F filer that held the stock (Renaissance Technologies for twelve
names, Westfield Capital, Champlain), a predecessor that stopped filing (old Aetna), or none.
The CIK keys the SEC fundamentals, filings and events of the security, so a wrong one gives it
another company's data or none.

Found among the securities that were ever top-2000 members, flagged when the master CIK's
EDGAR names share no distinctive word with the security's names, when that CIK filed no 10-K,
10-Q, 20-F, 40-F, 8-K, 6-K or proxy during the security's life, or when there is none
(288 flagged). Each was matched by name to the issuer filers in the local SEC full-index that
filed during the security's life: a single exact name match was taken, the rest were searched
by hand. 264 fixed here (and 5 securities the identity re-cut creates); 20 kept (the CIK was
right, or a bank that files with banking regulators); 4 left (no clear single CIK on disk:
ANR and SDRL each had two issuer CIKs in their life; PBCT and NAB have no issuer filer on
disk). The review is ``docs/alpha_research/data_fixes/cik_review.csv``; the extension's is
``cik_review_top2000.csv``.

After the top-2000 extension (2026-12-17): 4 master CIKs that were right but failed the name
check are listed with their own CIK (REAL, SONE, TSYS, WHI); ANR and SDRL get a dated CIK
for each issuer (``DATED_CIKS``, their master the later one); one re-cut id (SDRL@2022-10-14)
is added; and 10 accepted non-master pairs that belong to another company are dropped
(``CIK_REJECTS``). Of the 148 pairs the extension's name check rejected, 106 were masters
already corrected here, 38 non-master pairs rightly rejected (13F filers, later reusers of
the ticker), and 4 the false rejects above. Of 41 accepted pairs flagged as possible leaks,
19 are moot after the identity re-cut (the CIK stays on the old line, which is its company),
10 are rejected, and 12 are kept: a predecessor of the same line (the SPAC of the line's own
deal: CCC, CLAC, BSGA, SCRM, TOH, WLAC; AMVESCAP for Invesco, Arch Wireless for USA
Mobility, Cedar Fair for Six Flags, Liberty Media for the Braves tracking stock, Roto-Rooter
for Chemed) or the fund's own CIK (HYV).

After the wrong-company scan (2026-12-24): every ever-member and near-member was checked again,
this time also where the names agree, since a namesake, a subsidiary, a holding company's
predecessor or a merger partner passes the name check. Each CIK was set against the security
by facts without names: periodic reports in every month of membership, two CIKs reporting at
once, and Form 4 trades (the issuer's ticker, and whether the prices paid lie inside our bar
of the day). 26 masters of members are corrected, listed for the first time or pinned, 37
members get dated CIKs, 27 pairs are rejected, and of 71 never-members 70 get their own CIK
and one (a bank that files with the FDIC) none.

``identity.build_master`` and ``sec.ciks.build`` apply the list: the master CIK becomes the
listed one (or none), which ``sec.ciks`` keeps without the name check. Other CIKs the
monthly snapshots give the security still go through that check.
(security_id, CIK or None, note).
"""

from __future__ import annotations

from datetime import date

import polars as pl

CIK_OVERRIDES: tuple[tuple[str, str | None, str], ...] = (
    ("AATI@2005-08-04", "0001104042", "Advanced Analogic Technologies Inc; was 0000850579 PLX TECHNOLOGY INC"),
    ("ABGX@2004-01-02", "0001052837", "Abgenix Inc; was 0000865231 CELL GENESYS INC"),
    ("ABI@2004-01-02", "0000077551", "Applied Biosystems Inc.; was 0000719545 APPLIED BIOSYSTEMS INC"),
    ("ABLE@2004-01-02", "0001065728", "Able Energy Inc; was none"),
    ("ABP@2004-01-02", "0000867665", "Abraxas Petroleum Corp; was 0001006438 APPALOOSA MANAGEMENT LP"),
    ("ACF@2004-01-02", "0000804269", "Americredit Corp; was 0001405287 Global BPO Services Corp"),
    ("ACLI@2005-10-07", "0001324479", "American Commercial Lines Inc.; was 0001068078 AMERICAN COMMERCIAL LINES LLC"),
    ("ACMR@2004-01-02", "0001042809", "A C Moore Arts & Crafts Inc; was 0001385534 TIGER CONSUMER MANAGEMENT, L.P."),
    ("ACO@2004-01-02", "0000813621", "AMCOL International; was 0000919991 NEVSUN RESOURCES LTD"),
    ("ACTL@2004-01-02", "0000907687", "Actel Corp; was 0001037389 RENAISSANCE TECHNOLOGIES CORP"),
    ("ADLR@2004-01-02", "0001076167", "Adolor Corp; was 0001037389 RENAISSANCE TECHNOLOGIES CORP"),
    ("ADY@2005-06-02", "0000789868", "Feihe International Inc; was 0001434708 HAMON INVESTMENT GROUP PTE LTD"),
    ("AEC@2004-01-02", "0000911635", "Associated Estates Realty Corp; was 0001204560 MAGUIRE PROPERTIES INC"),
    ("AET@2004-01-02", "0001122304", "Aetna Inc; was 0000002648 AETNA LIFE & CASUALTY CO"),
    ("AFAM@2004-01-02", "0000799231", "Almost Family Inc; was 0000919012 AMERICAN EAGLE OUTFITTERS INC"),
    ("AFOP@2004-01-02", "0001122342", "Alliance Fiber Optic Products Inc; was 0001056923 DATALINK CORP"),
    ("AHD@2006-07-21", "0001623595", "Atlas Energy Group, LLC; was 0001347218 Atlas Pipeline Holdings, L.P.; dated, see DATED_CIKS"),
    ("AIRM@2004-01-02", "0000816159", "Air Methods Corp; was 0000723574 IMAGE SOFTWARE INC"),
    ("AKS@2004-01-02", "0000918160", "Ak Steel Holding Corp; was 0000918192 AK STEEL CORP"),
    ("ALXN@2004-01-02", "0000899866", "Alexion Pharmaceuticals Inc; was 0001347178 Vanda Pharmaceuticals Inc."),
    ("AMH@2004-01-02", "0001051717", "Amerus Group Co; was 0001051767 AMERUS GROUP CO"),
    ("AMMD@2004-01-02", "0001114200", "American Medical Systems Holdings; was 0001049332 LIONS GATE ENTERTAINMENT CORP /NY"),
    ("ANTP@2004-01-02", "0000724267", "Phazar Corp; was none"),
    ("APHA@2018-11-02", "0001733418", "Aphria Inc.; was none"),
    ("APOL@2004-01-02", "0000929887", "Apollo Education Group Inc; was 0000815094 ABIOMED INC"),
    ("AREX@2007-11-08", "0001405073", "Approach Resources Inc; was 0001315478 Champlain Investment Partners, LLC"),
    ("ARQL@2004-01-02", "0001019695", "Arqule Inc; was 0000078003 PFIZER INC"),
    ("ARRY@2004-01-02", "0001100412", "Array Biopharma Inc; was 0000711665 FC Global Realty Inc"),
    ("ASPV@2005-03-04", "0001314026", "Aspreva Pharmaceuticals Corp; was none"),
    ("ATK@2004-01-02", "0000866121", "Alliant Techsystems Inc; was 0001007280 PUBLIC EMPLOYEES RETIREMENT SYSTEM OF OH"),
    ("ATLS@2004-05-11", "0001279228", "Atlas Energy, Inc.; was 0001042810 EQUITY ONE INC"),
    ("AVIV@2013-03-21", "0001499686", "Aviv Reit, Inc.; was 0001438236 Aviv REIT, Inc."),
    ("AVO@2004-01-02", "0001168335", "Advanced Medical Optics Inc; was 0001357326 Riverbed Technology, Inc."),
    ("AXCA@2004-01-02", "0001116094", "Axcan Pharma Inc; was 0001156388 BIG 5 HOLDINGS CORP"),
    ("BBOX@2004-01-02", "0000849547", "Black Box Corp; was 0000887211 LOMBARDIA CAPITAL PARTNERS LLC"),
    ("BBX@2004-01-02", "0000921768", "BankAtlantic Bancorp, renamed BBX Capital (2004-2016); was 0000202890 Aleris International, Inc."),
    ("BCEI@2011-12-15", "0001509589", "Bonanza Creek Energy, Inc.; was 0001496707 Bonanza Creek Energy, Inc."),
    ("BCR@2004-01-02", "0000009892", "C. R. Bard; was 0000275110 BARD C R INC                            "),
    ("BDE@2005-05-06", "0001304069", "Bois D Arc Energy, Inc.; was none"),
    ("BDSI@2004-01-02", "0001103021", "Biodelivery Sciences International Inc; was 0001328003 Redpoint Bio CORP"),
    ("BEAT@2008-03-19", "0001574774", "Biotelemetry, Inc.; was 0001009215 COLUMBIA PARTNERS L L C INVESTMENT MANAG"),
    ("BFAM@2004-01-02", "0001060559", "Bright Horizons Family Solutions (to 2008); was 0001025702 BRIGHT HORIZONS CHILDRENS CENTERS INC"),
    ("BFD@2007-03-28", "0001386369", "BlackRock Global Equity Income Trust; was none"),
    ("BGG@2004-01-02", "0000014195", "Briggs & Stratton Corp; was 0001162663 PIONEER GLOBAL ASSET MANAGEMENT SPA"),
    ("BKC@2006-05-18", "0001352801", "Burger King Holdings Inc; was 0001547282 Burger King Worldwide, Inc."),
    ("BKI@2004-01-02", "0000899597", "Buckeye Technologies; was 0001133999 BUCKHEAD CAPITAL MANAGEMENT LLC"),
    ("BODY@2010-10-15", "0001379246", "Body Central Corp; was 0001043186 AMERICAN ACCESS TECHNOLOGIES INC"),
    ("BOT@2005-10-19", "0001161448", "Cbot Holdings  Inc; was none"),
    ("BRE@2004-01-02", "0001011174", "Bre Properties Inc; was 0000009677 BRE PROPERTIES INC"),
    ("BRP@2011-04-01", "0001502554", "Brookfield Residential Properties Inc.; was none"),
    ("BRSS@2013-05-23", "0001533526", "Global Brass & Copper Holdings, Inc.; was 0001567940 Allianz Global Investors U.S. Holdings L"),
    ("BSC@2004-01-02", "0000777001", "Bear Stearns Companies Inc; was 0000918134 BEAR STEARNS & CO INC /NY/"),
    ("BZ@2008-02-25", "0001391390", "Boise Inc.; was 0001475448 BZ INTERMEDIATE HOLDINGS LLC"),
    ("CAB@2004-06-25", "0001267130", "Cabelas Inc; was 0001606498 AVANOS MEDICAL, INC."),
    ("CALL@2010-07-19", "0001005699", "Magicjack Vocaltec Ltd; was 0001626971 Corvus Pharmaceuticals, Inc."),
    ("CATT@2004-01-02", "0001063085", "Catapult Communications Corp; was 0001037389 RENAISSANCE TECHNOLOGIES CORP"),
    ("CBH@2004-01-02", "0000715096", "Commerce Bancorp (NJ); was 0001396009 Virginia Holdco, Inc."),
    ("CBSS@2004-01-02", "0000018568", "Compass Bancshares Inc; was none"),
    ("CCC@2004-01-02", "0000812701", "Calgon Carbon Corporation; was 0001080171 ARISTEIA CAPITAL LLC"),
    ("CDL@2004-01-02", "0001174527", "Citadel Broadcasting Corp; was 0001042742 CITADEL BROADCASTING CO"),
    ("CDX@2004-01-02", "0001228862", "Catellus Development Corp; was 0000865937 CATELLUS DEVELOPMENT CORP"),
    ("CHAP@2005-08-01", "0001319048", "Chaparral Steel Co; was 0000833226 CHAPARRAL STEEL CO"),
    ("CHIC@2004-01-02", "0001092006", "Charlotte Russe Holding; was 0001037389 RENAISSANCE TECHNOLOGIES CORP"),
    ("CHUX@2004-01-02", "0000864233", "O'Charley's Inc (WageWorks, linked to it by mistake, is cut off in identity); was 0001350381 INNERWORKINGS INC"),
    ("CKH@2004-01-02", "0000859598", "Seacor Holdings Inc; was 0001177719 WESTFIELD CAPITAL MANAGEMENT CO LLC"),
    ("CLP@2004-01-02", "0000909111", "Colonial Properties Trust; was 0000948046 DEUTSCHE BANK AG"),
    ("CN@2004-11-16", "0001305755", "China Netcom Group Corp (Hong Kong) Ltd; was none"),
    ("CNE@2006-02-15", "0001349237", "Canetic Resources Trust; was none"),
    ("CNQR@2004-01-02", "0001066026", "Concur Technologies Inc; was 0001177719 WESTFIELD CAPITAL MANAGEMENT CO LLC"),
    ("CONE@2013-01-18", "0001553023", "CyrusOne Inc.; was 0001374170 NORGES BANK"),
    ("CPWM@2004-01-02", "0000798955", "Cost Plus Inc; was 0001177719 WESTFIELD CAPITAL MANAGEMENT CO LLC"),
    ("CREAF@2004-01-02", "0000888295", "Creative Technology Ltd; was none"),
    ("CRN@2004-01-02", "0001016152", "Cornell Companies Inc; was 0001127696 HEALTH SCIENCES GROUP INC"),
    ("CSR@2007-10-29", "0001260625", "China Security & Surveillance Technology, Inc; was 0001384206 CHINA SECURITY & SURVEILLANCE TECHNOLOGY"),
    ("CTCI@2004-01-02", "0000023259", "CT Communications; was 0001087397 GENERAL BOARD OF GLOBAL MINISTRIES"),
    ("CXR@2004-01-02", "0001018522", "Cox Radio Inc; was 0000040570 GEE Group Inc."),
    ("DADE@2004-01-02", "0001183920", "Dade Behring Holdings Inc; was 0000942307 DADE BEHRING INC"),
    ("DISCA@2005-07-21", "0001437107", "Discovery Communications (Discovery Holding Co before 2008); was 0001024333 DISCOVERY COMMUNICATIONS INC"),
    ("DISCK@2008-09-18", "0001437107", "Discovery Communications; was 0001024333 DISCOVERY COMMUNICATIONS INC"),
    ("DNDN@2004-01-02", "0001107332", "Dendreon Corp; was 0000800083 EDGE ASSET MANAGEMENT, INC."),
    ("DOLE@2009-10-23", "0000018169", "Dole Food Co Inc; was 0000802555 SCOTT & STRINGFELLOW FINANCIAL INC"),
    ("DRC@2005-08-05", "0001316656", "Dresser-Rand Group Inc.; was 0001010643 ARTISAN PARTNERS HOLDINGS LP"),
    ("DUF@2007-09-28", "0001397821", "Duff & Phelps Corp; was 0001380846 TriState Capital Holdings Inc"),
    ("DVR@2006-12-14", "0001364100", "Cal Dive International, Inc.; was 0001593195 Tribune Publishing Co"),
    ("EFII@2004-01-02", "0000867374", "Electronics For Imaging Inc; was 0001483934 Scorpio Tankers Inc."),
    ("ELK@2004-01-02", "0000032017", "Elkcorp; was 0001280529 DELAWARE CHARTER GUARANTEE & TRUST CO"),
    ("ELNK@2004-01-02", "0001102541", "Earthlink Inc; was 0001580345 TriplePoint Venture Growth BDC Corp."),
    ("ELOS@2004-08-06", "0001291361", "Syneron Medical Ltd.; was 0000866842 DALTON GREINER HARTMAN MAHER & CO"),
    ("EMC@2004-01-02", "0000790070", "Emc Corp; was 0001124610 VMWARE LLC"),
    ("ENWV@2004-01-02", "0001118941", "Endwave Corp; was 0001269841 PATE CAPITAL PARTNERS LP"),
    ("EPAY@2004-01-02", "0001073349", "Bottomline Technologies Inc; was 0001315478 Champlain Investment Partners, LLC"),
    ("EPIX@2004-01-02", "0001027702", "EPIX Pharmaceuticals; was 0000949858 ACHIEVE LIFE SCIENCES, INC."),
    ("EQY@2004-01-02", "0001042810", "Equity One Inc; was 0001072034 INCAM AG"),
    ("ESC@2004-01-02", "0001001604", "Emeritus Corp; was 0001292426 GFI Group Inc."),
    ("EV@2004-01-02", "0000350797", "Eaton Vance Corp; was 0000779991 Eaton Vance Investment Trust (found 2026-12-17 by the BDC and fund check: the fund trust files N-CSR)"),
    ("FBN@2004-01-02", "0000050957", "Furniture Brands International; was 0000062996 MASCO CORP /DE/"),
    ("FCS@2004-01-02", "0001036960", "Fairchild Semiconductor International; was 0001038272 FAIRCHILD SEMICONDUCTOR CORP"),
    ("FIF@2004-01-02", "0000854711", "Financial Federal Corp; was 0001082045 WEATHERBIE CAPITAL, LLC"),
    ("FLB@2004-01-02", "0001267969", "First National Bankshares Of Florida Inc; was none"),
    ("FLE@2004-01-02", "0000314132", "Fleetwood Enterprises Inc; was 0000817785 IMMUNE RESPONSE CORP"),
    ("FMR@2006-10-18", "0000929186", "First Mercury Financial Corp; was 0001315478 Champlain Investment Partners, LLC"),
    ("FRE@2004-01-02", "0001026214", "Freddie Mac (SEC filer from 2008); was 0001434754 SAFE BULKERS, INC."),
    ("FWONA@2017-01-25", "0001560385", "Liberty Media Corp; was 0000869614 LIBERTY MEDIA CORPORATION"),
    ("GDP@2004-01-02", "0000943861", "Goodrich Petroleum Corp; was 0001470944 LMCG INVESTMENTS, LLC"),
    ("GNA@2004-10-15", "0001203748", "Gerdau Ameristeel Corp; was none"),
    ("GPOR@2006-02-28", "0000874499", "Gulfport Energy Corp; was 0001555074 Altisource Asset Management Corp"),
    ("GRA@2004-01-02", "0001045309", "W R Grace & Co; was 0000899647 RIVIERA HOLDINGS CORP"),
    ("GRP@2004-01-02", "0001097313", "Grant Prideco Inc; was 0001049210 DIVERSA CORP"),
    ("GRT@2004-01-02", "0000912898", "Glimcher Realty Trust; was 0001085601 LASALLE INVESTMENT MANAGEMENT SECURITIES"),
    ("GTRC@2004-01-02", "0001021113", "Guitar Center Inc; was 0001177719 WESTFIELD CAPITAL MANAGEMENT CO LLC"),
    ("HCC@2004-01-02", "0000888919", "Hcc Insurance Holdings Inc; was 0000798085 CENTRIS GROUP INC"),
    ("HIH@2004-01-02", "0001262415", "Highland Hospitality Corp; was 0001085601 LASALLE INVESTMENT MANAGEMENT SECURITIES"),
    ("HLYW@2004-01-02", "0000905895", "Hollywood Entertainment Corp; was 0000800083 EDGE ASSET MANAGEMENT, INC."),
    ("HME@2004-01-02", "0000923118", "Home Properties Inc; was 0001007280 PUBLIC EMPLOYEES RETIREMENT SYSTEM OF OH"),
    ("HOKU@2005-08-05", "0001178336", "Hoku Corp; was none"),
    ("HOS@2004-03-26", "0001131227", "Hornbeck Offshore Services Inc; was 0000354359 HORNBECK OFFSHORE SERVICES INC"),
    ("HYSL@2004-01-02", "0001001113", "Hyperion Solutions Corp; was 0001056294 BRIO SOFTWARE INC"),
    ("IDBE@2004-01-02", "0000889330", "Id Biomedical Corp; was none"),
    ("IDC@2004-01-02", "0000888165", "Interactive Data Corp; was none"),
    ("INTL@2004-01-02", "0000350066", "Inter Tel (Delaware), Inc; was 0001372656 INTER TEL DELAWARE INC"),
    ("IRI@2004-01-02", "0000319240", "Iris International Inc; was 0000935113 BJURMAN BARRY & ASSOCIATES"),
    ("ISIL@2004-01-02", "0001096325", "Intersil Corp; was 0001319644 IXI Mobile, Inc."),
    ("ISSI@2004-01-02", "0000854701", "Integrated Silicon Solution Inc; was 0000887211 LOMBARDIA CAPITAL PARTNERS LLC"),
    ("ITMN@2004-01-02", "0001087432", "Intermune Inc; was 0001398161 Targanta Therapeutics Corp."),
    ("JAG@2007-07-23", "0001333849", "Jaguar Mining Inc; was 0001427405 IMS Empreendimentos Ltda."),
    ("JH@2004-01-02", "0000045599", "John H. Harland; was 0001014473 VERISIGN INC/CA"),
    ("KBW@2006-11-09", "0001063494", "Kbw, Inc.; was 0001350173 KBW, Inc."),
    ("KEM@2004-01-02", "0000887730", "Kemet Corp; was 0000832988 SIGNET GROUP PLC"),
    ("KMG@2004-01-02", "0001141185", "Kerr Mcgee Corp; was 0000055458 KERR MCGEE CHEMICAL WORLDWIDE LLC"),
    ("KMI@2004-01-02", "0000054502", "Kinder Morgan Inc; was 0001031188 KC LIQUIDS HOLDING CORP"),
    ("KSE@2004-01-02", "0001062379", "Keyspan Corp; was 0001012393 KEYSTONE AUTOMOTIVE INDUSTRIES INC"),
    ("KWK@2004-01-02", "0001060990", "Quicksilver Resources Inc; was 0000072931 NORTHGATE EXPLORATION LTD"),
    ("LAF@2004-01-02", "0000716783", "Lafarge North America; was none"),
    ("LF@2004-01-02", "0001138951", "Leapfrog Enterprises Inc; was 0001332201 LeapFrog Enterprises, Inc."),
    ("LFG@2004-01-02", "0000877355", "LandAmerica Financial Group; was 0000940332 ANADIGICS INC"),
    ("LIN@2004-01-02", "0001023052", "Linens N Things Inc; was 0001145020 THORNBURG INVESTMENT MANAGEMENT INC"),
    ("LIOX@2004-01-02", "0001058299", "Lionbridge Technologies Inc; was 0000800083 EDGE ASSET MANAGEMENT, INC."),
    ("LLYVK@2023-08-04", "0002078416", "Liberty Live Holdings, Inc.; was the same; dated, see DATED_CIKS"),
    ("LMCK@2014-07-24", "0001560385", "Liberty Media Corp; was 0001805284 Rocket Companies, Inc."),
    ("LMDIA@2008-03-04", "0001355096", "Liberty Media Corp, issuer of the Liberty Entertainment tracking stock; was 0000869614 LIBERTY MEDIA CORPORATION"),
    ("LMS@2004-01-02", "0000057497", "Lamson & Sessions Co; was 0000792161 MAUNA LOA MACADAMIA PARTNERS LP"),
    ("LNCR@2004-01-02", "0000882235", "Lincare Holdings Inc; was 0001056288 FEDERATED HERMES, INC."),
    ("LNET@2004-01-02", "0000911002", "Lodgenet Interactive Corp; was 0000848865 ALLIED WASTE INDUSTRIES INC"),
    ("LOOP@2006-06-07", "0001353209", "Loopnet, Inc.; was 0001405277 Constant Contact, Inc."),
    ("LRY@2004-01-02", "0000921112", "Liberty Property Trust; was 0000913414 BARCLAYS GLOBAL INVESTORS NA /CA/"),
    ("LVLT@2004-01-02", "0000794323", "Level 3 Communications Inc; was 0000746515 EXPEDITORS INTERNATIONAL OF WASHINGTON I"),
    ("MACR@2004-01-02", "0000913949", "Macromedia Inc; was 0001058033 NEWBRIDGE PARENT CORP"),
    ("MAKO@2008-02-14", "0001411861", "Mako Surgical Corp.; was 0001324691 MAKO SURGICAL CORP"),
    ("MAXY@2004-01-02", "0001068796", "Maxygen Inc; was 0001178336 HOKU SCIENTIFIC INC"),
    ("MAY@2004-01-02", "0000063416", "May Department Stores Co; was 0001018099 MILLENIUM CHEMICALS INC"),
    ("MCC@2011-01-20", "0001490349", "Medley Capital Corp; was 0001009215 COLUMBIA PARTNERS L L C INVESTMENT MANAG"),
    ("MCF@2004-01-02", "0001071993", "Contango Oil & Gas Co; was 0001319418 Sellers Capital Fund LLC"),
    ("MDP@2004-01-02", "0000065011", "Meredith Corp; was 0000923338 KOCH INDUSTRIES INC"),
    ("MDSO@2009-06-25", "0001453814", "Medidata Solutions, Inc.; was 0001362004 ICF International, Inc."),
    ("MDZ@2004-01-02", "0001057698", "Mds Inc; was 0001200045 MDS CANADA INC"),
    ("MFW@2004-01-02", "0000945235", "M & F Worldwide; was 0000918939 MAFCO HOLDINGS INC"),
    ("MIPS@2004-01-02", "0001059786", "Mips Technologies Inc; was 0001315478 Champlain Investment Partners, LLC"),
    ("MNST@2004-01-02", "0001020416", "Monster Worldwide Inc; was 0000895421 DEAN WITTER DISCOVER & CO"),
    ("MOLAE@2004-11-17", "0000067472", "Molex Inc; was 0000764532 FIDUCIARY MANAGEMENT INC /WI/"),
    ("MRBK@2004-01-02", "0000064908", "Mercantile Bankshares Corp; was none"),
    ("MRH@2004-01-02", "0001165880", "Montpelier Re Holdings Ltd; was 0001534287 BioAmber Inc."),
    ("MSS@2004-01-02", "0000778734", "Measurement Specialties Inc; was 0001315478 Champlain Investment Partners, LLC"),
    ("MTSC@2004-01-02", "0000068709", "Mts Systems Corp; was 0001082327 FULLER & THALER ASSET MANAGEMENT /CA"),
    ("MTXX@2004-01-02", "0001006195", "Matrixx Initiatives Inc; was 0000935113 BJURMAN BARRY & ASSOCIATES"),
    ("MVC@2004-01-02", "0001099941", "Mvc Capital, Inc.; was 0001322550 MVC Capital Inc"),
    ("MWV@2004-01-02", "0001159297", "Meadwestvaco Corp; was 0000106498 WESTVACO CORP"),
    ("NAFC@2004-01-02", "0000069671", "Nash Finch Co; was 0000887211 LOMBARDIA CAPITAL PARTNERS LLC"),
    ("NAVG@2004-01-02", "0000793547", "Navigators Group Inc; was 0001315478 Champlain Investment Partners, LLC"),
    ("NCC@2004-01-02", "0000069970", "National City Corp; was 0001010247 FPIC INSURANCE GROUP INC"),
    ("NDN@2004-01-02", "0001011290", "99 Cents Only Stores; was 0001209028 Arlington Asset Investment Corp."),
    ("NRD@2004-01-02", "0000889211", "Noranda, renamed Falconbridge Ltd; was none"),
    ("NRMX@2004-01-02", "0001259942", "Neurochem Inc; was 0001265430 P P LUXCO HOLDINGS II SARL"),
    ("NST@2004-01-02", "0001035675", "Nstar; was 0001085871 NSTAR"),
    ("NTLS@2006-02-09", "0001328571", "Ntelos Holdings Corp; was 0000941560 GARDNER LEWIS ASSET MANAGEMENT L P"),
    ("NUVO@2004-01-02", "0000907654", "Nuvelo Inc; was 0001037389 RENAISSANCE TECHNOLOGIES CORP"),
    ("NWSB@2004-01-02", "0001042064", "Northwest Bancorp Inc; was none"),
    ("NXL@2004-01-02", "0000798288", "New Plan Excel Realty Trust; was 0001085601 LASALLE INVESTMENT MANAGEMENT SECURITIES"),
    ("OATS@2004-01-02", "0000909990", "Wild Oats Markets Inc; was 0000095585 PATHMARK STORES INC"),
    ("OCR@2004-01-02", "0000353230", "Omnicare Inc; was 0001007280 PUBLIC EMPLOYEES RETIREMENT SYSTEM OF OH"),
    ("OMTR@2006-06-28", "0001357525", "Omniture, Inc.; was 0001288936 Omniture Inc"),
    ("OPEN@2004-01-02", "0000873538", "Open Solutions Inc; was 0001291067 5Bridge Open Solutions Inc"),
    ("OPTR@2007-02-09", "0001142576", "Optimer Pharmaceuticals Inc; was 0001410471 IPC Healthcare, Inc."),
    ("OS@2004-01-02", "0000830260", "Oregon Steel Mills Inc; was 0000800083 EDGE ASSET MANAGEMENT, INC."),
    ("OZRK@2004-01-02", "0001038205", "Bank Of The Ozarks Inc; was 0001569650 Bank OZK"),
    ("PARL@2004-01-02", "0000802356", "Parlux Fragrances Inc; was 0000935113 BJURMAN BARRY & ASSOCIATES"),
    ("PCG@2004-01-02", "0001004980", "PG&E Corp (the holding company, not the utility); was 0000075488 PACIFIC GAS & ELECTRIC CO"),
    ("PCYC@2004-01-02", "0000949699", "Pharmacyclics Inc; was 0000800083 EDGE ASSET MANAGEMENT, INC."),
    ("PCZ@2004-01-02", "0000795615", "Petro Canada; was none"),
    ("PDG@2004-01-02", "0000819996", "Placer Dome Inc; was none"),
    ("PE@2014-05-23", "0001594466", "Parsley Energy, Inc.; was 0001527709 Mid-Con Energy Partners, LP"),
    ("PER@2011-08-11", "0001521168", "Sandridge Permian Trust; was none"),
    ("PETM@2004-01-02", "0000863157", "Petsmart Inc; was 0001056288 FEDERATED HERMES, INC."),
    ("PHH@2005-02-01", "0000077776", "Phh Corp; was 0001303202 EVOLVING GOLD CORP"),
    ("PKD@2004-01-02", "0000076321", "Parker Drilling Co; was 0000897723 SANMINA CORP"),
    ("PKS@2004-01-02", "0000701374", "Six Flags Inc; was 0001037389 RENAISSANCE TECHNOLOGIES CORP"),
    ("PKT@2007-09-20", "0001165231", "Procera Networks Inc; was 0001228773 COLUMBUS CIRCLE INVESTORS"),
    ("PLFE@2004-01-02", "0000080124", "Presidential Life Corp; was 0000834162 MTR GAMING GROUP INC"),
    ("PLMD@2004-01-02", "0000878748", "Polymedica Corp; was 0001082045 WEATHERBIE CAPITAL, LLC"),
    ("PP@2004-01-02", "0001011699", "Prentiss Properties Trust; was 0001033984 CBRE CLARION SECURITIES LLC"),
    ("PRC@2006-08-29", "0001335190", "Magnum Hunter Resources Corp; was 0000854271 MAGNUM ALAMO RESOURCES INC"),
    ("PSSI@2004-01-02", "0000920527", "Pss World Medical Inc; was 0001177719 WESTFIELD CAPITAL MANAGEMENT CO LLC"),
    ("PSUN@2004-01-02", "0000874841", "Pacific Sunwear Of California Inc; was 0001534653 Skandinaviska Enskilda Banken AB (publ)"),
    ("PTRY@2004-01-02", "0000915862", "Pantry Inc; was 0001470944 LMCG INVESTMENTS, LLC"),
    ("PTZ@2004-01-02", "0001068848", "Pulitzer Inc; was 0001080169 TRINITY CAPITAL OF JACKSONVILLE INC"),
    ("PVX@2004-01-02", "0001142229", "Provident Energy Ltd; was none"),
    ("PXR@2004-01-02", "0000075681", "Paxar Corp; was 0001157972 DJ ORTHOPEDICS INC"),
    ("QSII@2004-01-02", "0000708818", "Quality Systems Inc; was 0000935113 BJURMAN BARRY & ASSOCIATES"),
    ("RI@2004-01-02", "0000068270", "Ruby Tuesday Inc; was 0000808326 EMCORE CORP"),
    ("RLD@2010-07-16", "0001327471", "Reald Inc.; was 0001490983 Campus Crest Communities, Inc."),
    ("ROIAK@2004-01-02", "0001041657", "Radio One Inc; was 0000790526 PRIMEDEX HEALTH SYSTEMS INC"),
    ("ROS@2004-01-02", "0001054487", "Rostelecom (the ADR program's CIK files nothing); was 0001200806 OPEN JOINT STOCK CO ROSTELECOM/ADR"),
    ("ROSE@2006-02-13", "0001340282", "Rosetta Resources Inc.; was 0001334809 ROSETTA RESURCES INC"),
    ("RSYS@2004-01-02", "0000873044", "Radisys Corp; was 0000948669 PARNASSUS INVESTMENTS /CA"),
    ("RTN@2004-01-02", "0001047122", "Raytheon Co; was 0000082267 RAYTHEON CO"),
    ("SC@2004-01-02", "0000089635", "Shell Transport & Trading; was none"),
    ("SCMR@2004-01-02", "0001092367", "Sycamore Networks Inc; was 0000854852 EMRISE Corp"),
    ("SE@2004-01-02", "0000092344", "7 Eleven Inc; was none"),
    ("SEM@2004-01-02", "0001035688", "Select Medical Corp; was 0001177719 WESTFIELD CAPITAL MANAGEMENT CO LLC"),
    ("SFN@2004-01-02", "0000914536", "Sfn Group Inc.; was 0001065059 CENTRUS ENERGY CORP"),
    ("SFY@2004-01-02", "0000351817", "Swift Energy Co; was 0000947772 RAINIER INVESTMENT MANAGEMENT INC/"),
    ("SIMGE@2004-01-02", "0001003214", "Silicon Image Inc; was 0001037389 RENAISSANCE TECHNOLOGIES CORP"),
    ("SMA@2004-12-09", "0001292055", "Symmetry Medical Inc.; was 0000887211 LOMBARDIA CAPITAL PARTNERS LLC"),
    ("SNI@2008-07-01", "0001430602", "Scripps Networks Interactive, Inc.; was 0000924168 ENERGY FOCUS, INC/DE"),
    ("SNOW@2014-01-31", "0001587755", "Intrawest Resorts Holdings, Inc.; was none"),
    ("SRVY@2004-07-16", "0001108906", "Greenfield Online Inc; was 0001347788 Burda Digital Ventures GmbH"),
    ("SSCC@2004-01-02", "0000919226", "Smurfit Stone Container Corp; was 0001190858 AON FIDUCIARY COUNSELORS INC"),
    ("STMP@2004-01-02", "0001082923", "Stamps Com Inc; was 0001037389 RENAISSANCE TECHNOLOGIES CORP"),
    ("STRI@2009-11-06", "0001473597", "Str Holdings, Inc.; was 0001610495 Downriver Capital Management"),
    ("STU@2004-01-02", "0000893955", "Student Loan Corp; was none"),
    ("TCO@2004-01-02", "0000890319", "Taubman Centers Inc; was 0001085601 LASALLE INVESTMENT MANAGEMENT SECURITIES"),
    ("TCR@2004-01-02", "0000854875", "Cornerstone Realty Income Trust; was none"),
    ("TESOF@2004-01-02", "0001022705", "Tesco Corp; was 0001495222 Oxford Lane Capital Corp."),
    ("THI@2006-03-24", "0001345111", "Tim Hortons Inc.; was 0001163648 CI INVESTMENTS INC."),
    ("TKTX@2004-01-02", "0000885259", "Transkaryotic Therapies Inc; was 0001123274 BANQUE PICTET S A"),
    ("TOWN@2007-10-09", None, "TowneBank files with the FDIC, not the SEC; was 0001170279 WHIRLPOOL CORP"),
    ("TRA@2004-01-02", "0000722079", "Terra Industries Inc; was 0000943320 TRUMP ENTERTAINMENT RESORTS, INC."),
    ("TRAK@2005-12-13", "0001333513", "Dealertrack Holdings, Inc.; was 0001164941 DEALERTRACK HOLDINGS INC"),
    ("TRGT@2006-04-12", "0001124105", "Targacept Inc; was 0000891293 CELL THERAPEUTICS INC"),
    ("TRMS@2004-01-02", "0000911326", "Trimeris Inc; was 0001037389 RENAISSANCE TECHNOLOGIES CORP"),
    ("TSAI@2004-01-02", "0000935036", "Transaction Systems Architects Inc; was 0000803227 INTERTAN INC"),
    ("UN@2004-01-02", "0000110390", "Unilever N.V.; was none"),
    ("UPCS@2004-01-02", "0001108487", "Ubiquitel Inc; was 0001000368 FIRSTPLUS FINANCIAL GROUP INC"),
    ("URS@2004-01-02", "0000102379", "Urs Corp; was 0001092043 URS CORP"),
    ("USCR@2011-02-01", "0001073429", "U.S. Concrete, Inc.; was 0001307784 U.S. Concrete, Inc."),
    ("VCLK@2004-01-02", "0001080034", "Conversant, Inc.; was 0001529462 ValueClick, Inc."),
    ("VIGN@2004-01-02", "0001042185", "Vignette Corp; was 0001037389 RENAISSANCE TECHNOLOGIES CORP"),
    ("VLTR@2004-07-29", "0001050550", "Volterra Semiconductor Corp; was 0001037389 RENAISSANCE TECHNOLOGIES CORP"),
    ("VNE@2018-07-02", "0001733186", "Veoneer, Inc.; was 0001218210 NORDEA INVESTMENT MANAGEMENT AB"),
    ("VOL@2004-01-02", "0000103872", "Volt Information Sciences Inc; was 0001512162 COOPER CREEK PARTNERS MANAGEMENT LLC"),
    ("VRC@2004-01-02", "0000860097", "Varco International Inc; was 0000102993 VARCO INTERNATIONAL INC"),
    ("VSEA@2004-01-02", "0001079023", "Varian Semiconductor Equipment Associates; was 0001177719 WESTFIELD CAPITAL MANAGEMENT CO LLC"),
    ("VSI@2009-10-28", "0001360530", "Vitamin Shoppe, Inc.; was 0001082327 FULLER & THALER ASSET MANAGEMENT /CA"),
    ("WB@2004-01-02", "0000036995", "Wachovia Corp New; was 0001208211 RYDEX ETF TRUST"),
    ("WC@2004-01-02", "0001184702", "Wellchoice Inc; was none"),
    ("WCRX@2006-09-21", "0001323854", "Warner Chilcott Ltd; was 0001042459 WARNER CHILCOTT PLC"),
    ("WEBM@2004-01-02", "0001035096", "Webmethods Inc; was 0001121439 EMAGEON INC"),
    ("WMG@2005-05-11", "0001319161", "Warner Music Group Corp.; was 0001352801 Burger King Holdings Inc"),
    ("WRNC@2004-01-02", "0000801351", "Warnaco Group Inc; was 0000104628 WARNACO INC"),
    ("WSC@2004-01-02", "0000105729", "Wesco Financial Corp; was none"),
    ("WTSLA@2004-01-02", "0000863456", "Wet Seal Inc; was 0001158202 PENN CAPITAL MANAGEMENT CO INC"),
    ("WWCA@2004-01-02", "0000930738", "Western Wireless Corp; was 0000065873 ALLTEL CORP"),
    ("YCC@2004-01-02", "0001084242", "Yankee Candle Co Inc; was 0000858558 READERS DIGEST ASSOCIATION INC"),
    ("ZINC@2007-08-10", "0001385544", "Horsehead Holding Corp; was 0001086762 COBALT CAPITAL MANAGEMENT INC"),
    ("ZLC@2004-01-02", "0000109156", "Zale Corp; was 0001534653 Skandinaviska Enskilda Banken AB (publ)"),
    ("ZRAN@2004-01-02", "0001003022", "Zoran Corp; was 0001000688 ALKERMES CLINICAL PARTNERS LP"),
    # Top-2000 extension (2026-12-17): master CIKs that are right but fail the name check
    # (``sec.ciks``: "The RealReal" vs "TheRealReal", a one-letter name, an abbreviation, a
    # misspelt listing name). Listing them skips the check.
    ("REAL@2019-06-28", "0001573221", "TheRealReal, Inc.; was the same, rejected on name"),
    ("SONE@2004-01-02", "0001063254", "S1 Corp (listed as SI CORPORATION); was the same, rejected on name"),
    ("TSYS@2004-01-02", "0001111665", "TeleCommunication Systems Inc; was the same, rejected on name"),
    ("WHI@2004-01-02", "0001084887", "W Holding Co Inc; was the same, rejected on name"),
    # Two issuer CIKs over the security's life: the master is the later one, and
    # ``DATED_CIKS`` bounds both.
    ("ANR@2005-02-15", "0001301063", "Alpha Natural Resources (Foundation Coal renamed, 2009); was 0001037389 RENAISSANCE TECHNOLOGIES; dated, see DATED_CIKS"),
    # Eclipse Resources, which runs on as Montage Resources (identity.MANUAL_LINKS, 2019).
    ("ECR@2014-06-20", "0001600470", "Eclipse Resources, renamed Montage Resources 2019; was the same, pinned for the ECR->MR link"),
    ("SDRL@2010-04-15", "0001737706", "Seadrill Ltd (new, 2018); was 0001744866 SEADRILL NEW FINANCE LTD; dated, see DATED_CIKS"),
    # Securities that the identity re-cut (``identity.IDENTITY_BREAKS``) creates: their
    # segments carry another filer's CIK or none. No effect before the identity rebuild.
    ("CFSG@2007-07-16", "0001271940", "China Fire & Security Group; was none"),
    ("FG@2017-12-01", "0001668428", "CF Corp, renamed FGL Holdings; was 0001585064 Fidelity & Guaranty Life; no such id once the CFCO->FG link (identity.MANUAL_LINKS) is built"),
    ("CFCO@2016-07-20", "0001668428", "CF Corp, renamed FGL Holdings (identity.MANUAL_LINKS CFCO->FG, 2017); its FG segment carries old FGL's 0001585064"),
    ("MR@2019-03-01", "0001600470", "Montage Resources (Eclipse Resources renamed); was none; no such id once the ECR->MR link (identity.MANUAL_LINKS) is built"),
    # Acquirers that took the target's ticker (identity.IDENTITY_BREAKS and MANUAL_LINKS,
    # 2026-12-18): the master takes the last segment's CIK, which the snapshots give as the
    # target's.
    ("CHFC@2004-01-02", "0000019612", "Chemical Financial, renamed TCF Financial 2019 (CHFC->TCF link); its TCF segment carries old TCF's 0000814184"),
    ("AM@2014-11-05", "0001598968", "Antero Midstream Partners LP (to 2019-03-12); its segment carries AMGP's 0001623925 (AMGP->AM link)"),
    ("WAGE@2012-05-10", "0001158863", "WageWorks; was 0001350381 InnerWorkings"),
    ("WPT@2013-08-09", "0001574963", "World Point Terminals; was none"),
    ("SDRL@2022-10-14", "0001737706", "Seadrill Ltd, re-listed 2022 (cut from ALPpQ@2017-09-12, which carried Alabama Power's 0000003153)"),
    # Point-in-time company review (2026-12-19, ``research.panel.company_keys``). A master CIK
    # that passed the name check but is another company's: Varian Inc. carried Varian
    # Medical's, so the two were one company and only one tradable while both were members.
    ("VARI@2004-01-02", "0001079028", "Varian Inc (acquired by Agilent 2010); was 0000203527 VARIAN MEDICAL SYSTEMS INC"),
    # Lines that ran on as the merged company under the other party's CIK; their own
    # pre-merger CIK Massive gave as a 13F filer's (Westfield Capital): dated, see DATED_CIKS.
    ("WCN@2004-01-02", "0001318220", "Waste Connections Inc (Progressive Waste renamed, 2016-06-01); was the same; dated, see DATED_CIKS"),
    ("WMGI@2004-01-02", "0001492658", "Wright Medical Group NV (Tornier renamed, 2015-10-01); was the same; dated, see DATED_CIKS"),
    # Acquirers that took the target's ticker (identity.IDENTITY_BREAKS and MANUAL_LINKS,
    # 2026-12-19): each line pinned to its own issuer, the acquirer's line under the renamed
    # company's CIK, the target's old line under its own.
    ("SBC@2004-01-02", "0000732717", "SBC Communications, renamed AT&T Inc 2005 (SBC->T link)"),
    ("T@2004-01-02", "0000005907", "AT&T Corp, to its purchase by SBC (2005-11-30); was 0000732717 AT&T INC"),
    ("PBCP@2004-01-02", "0001070154", "Provident New York Bancorp, renamed Sterling Bancorp 2013 (PBNY->STL link)"),
    ("STL@2004-01-02", "0000093451", "Sterling Bancorp (NY), to its merger into Provident (2013-10-31); was 0001070154"),
    ("RCKB@2005-05-23", "0001501364", "Rockville Financial, renamed United Financial Bancorp 2014 (RCKB->UBNK link)"),
    ("UBNK@2005-07-13", "0001405049", "United Financial Bancorp, Inc.; was 0001319572 United Financial Bancorp Inc; dated, see DATED_CIKS"),
    ("ACE@2004-01-02", "0000896159", "ACE Ltd, renamed Chubb Ltd 2016 (ACE->CB link)"),
    ("CB@2004-01-02", "0000020171", "Chubb Corp, to its purchase by ACE (2016-01-14); was 0000896159 Chubb Ltd"),
    ("BDGE@2008-06-09", "0000846617", "Bridge Bancorp, renamed Dime Community Bancshares 2021 (BDGE->DCOM link)"),
    ("CR@2004-01-02", "0000025445", "Crane Co / Crane Holdings, Crane NXT from 2023-04-04 (PARENT_LINKS CR -> CXT); the spun-off Crane Company (0001944013) is CR@2023-04-04"),
    ("DCOM@2004-01-02", "0001005409", "Dime Community Bancshares (old), to its merger into Bridge (2021-01-29); was 0000846617"),
    # Wrong-company scan of every ever-member and near-member (2026-12-24): EDGAR names over
    # time, periodic reports and Form 4 trades of each CIK set against the security's life and
    # its bars. A wrong CIK whose EDGAR name passes the name check is in CIK_REJECTS too.
    ("WRD@2009-08-20", "0001681714", "WildHorse Resource Development Corp; was 0000828916 WEINGARTEN REALTY INVESTORS /TX/: 0 of 29 of its Form 4 prices are on our bars, 18 of 18 of the right one"),
    ("CLNY@2009-09-24", "0001467076", "Colony Financial, Inc.; was 0001163648 CI INVESTMENTS INC.: a 13F filer; Form 4 prices 16 of 18"),
    ("OSG@2004-01-02", "0000075208", "OVERSEAS SHIPHOLDING GROUP INC; was 0001512590 Oslo Asset Management ASA: a 13F filer; Form 4 prices 621 of 623"),
    ("OKSB@2004-01-02", "0000914374", "SOUTHWEST BANCORP INC; was 0000728575 CS MCKEE LP: a 13F filer; Form 4 prices 249 of 252"),
    ("ERES@2004-01-02", "0001026650", "ERESEARCHTECHNOLOGY INC /DE/; was 0001108888 ERESEARCHTECHNOLOGY INC: an S-1 shell without reports; Form 4 prices 104 of 104"),
    ("JOSB@2004-01-02", "0000920033", "BANK JOS A CLOTHIERS INC /DE/; was 0000814675 JOS A BANK CLOTHIERS INC: only 13Gs; Form 4 prices 304 of 305"),
    ("ORBC@2006-11-03", "0001361983", "ORBCOMM Inc.; was 0001058416 ORBCOMM CORP: the bankrupt first ORBCOMM; Form 4 prices 167 of 169"),
    ("FTD@2013-11-01", "0001575360", "FTD Companies, Inc.; was 0000944537 FTD INC: the FTD Inc taken private in 2004; Form 4 prices 42 of 42"),
    ("CVC@2004-01-02", "0001053112", "CABLEVISION SYSTEMS CORP /NY; was 0000784681 CSC HOLDINGS LLC: the debt-filing subsidiary; Form 4 prices 214 of 217"),
    ("IBI@2004-12-16", "0001292900", "INTERLINE BRANDS, INC./DE; was 0001250189 INTERLINE BRANDS INC: the operating subsidiary; Form 4 prices 182 of 184"),
    ("NSM@2012-03-08", "0001520566", "Nationstar Mortgage Holdings Inc.; was 0001507951 Nationstar Mortgage LLC: the operating subsidiary; Form 4 prices 23 of 26"),
    ("ACV@2006-11-17", "0001368457", "Alberto-Culver CO; was 0000003327 New Alberto-Culver LLC: the company before the November 2006 separation of Sally; Form 4 prices 109 of 109"),
    ("HCA@2004-01-02", "0000860730", "HCA INC/TN; was 0000732872 HCA INC: an empty namesake; Form 4 prices 36 of 36"),
    ("CNXS@2004-01-02", "0000814258", "CNS INC /DE/; was 0000862846 CNS INC: an empty namesake"),
    ("JILL@2004-01-02", "0000910721", "J JILL GROUP INC; was 0000800083 WM ADVISORS INC: a 13F filer"),
    ("AXYX@2004-01-02", "0001070698", "AXONYX INC; was 0001216199 Security With Advanced Technology, Inc.: a later user of the ticker, 0 of 17 Form 4 prices"),
    ("GKIS@2004-10-07", "0001292215", "Gold Kist Inc.; was 0000215994 GOLD KIST INC: the cooperative before the 2004 conversion; Form 4 prices 16 of 16"),
    ("CHKR@2011-11-11", "0001524769", "CHESAPEAKE GRANITE WASH TRUST; was none"),
    ("SYUT@2007-04-12", "0001293593", "Synutra International, Inc.; was none"),
    ("KCLI@2004-01-02", "0000054473", "KANSAS CITY LIFE INSURANCE CO; was none"),
    ("BTFG@2004-01-02", "0000783739", "BANCTRUST FINANCIAL GROUP INC; was none"),
    ("CZR@2004-01-06", "0001070794", "CAESARS ENTERTAINMENT INC; was none"),
    ("TRBS@2004-01-02", "0000787648", "TEXAS REGIONAL BANCSHARES INC; was none"),
    ("NAB@2004-01-02", "0000833029", "NATIONAL AUSTRALIA BANK LTD; was none"),
    ("UBS@2004-01-02", "0001114446", "UBS AG; was the same: right, but its name failed the check in sec.ciks"),
    ("HXM@2004-06-29", "0001293153", "Homex Development Corp.; was the same: right, but its name failed the check in sec.ciks"),
    # Securities whose issuer's CIK changed during their life: the latest one, dated in DATED_CIKS.
    ("DIS@2004-01-02", "0001744489", "Walt Disney Co; was the same; dated, see DATED_CIKS"),
    ("ISBC@2005-10-12", "0001594012", "Investors Bancorp, Inc.; was 0001326807 Investors Bancorp Inc; dated, see DATED_CIKS"),
    ("WW@2004-01-02", "0001470215", "Towers Watson & Co.; was 0001103126 Watson Wyatt Worldwide, Inc.; dated, see DATED_CIKS"),
    ("SWX@2004-01-02", "0001692115", "Southwest Gas Holdings, Inc.; was the same; dated, see DATED_CIKS"),
    ("PNK@2004-01-02", "0001656239", "Pinnacle Entertainment, Inc.; was the same; dated, see DATED_CIKS"),
    ("ININ@2004-01-02", "0001517650", "Interactive Intelligence Group, Inc.; was the same; dated, see DATED_CIKS"),
    ("OTTR@2004-01-02", "0001466593", "Otter Tail Corp; was the same; dated, see DATED_CIKS"),
    ("KRNY@2005-02-24", "0001617242", "Kearny Financial Corp.; was the same; dated, see DATED_CIKS"),
    ("ORIT@2007-01-24", "0001483195", "Oritani Financial Corp; was the same; dated, see DATED_CIKS"),
    ("ABBC@2004-12-17", "0001397533", "ABINGTON BANCORP, INC./PA; was the same; dated, see DATED_CIKS"),
    ("CFFN@2004-01-02", "0001490906", "Capitol Federal Financial Inc; was the same; dated, see DATED_CIKS"),
    ("TBSI@2005-06-24", "0001479920", "TBS International plc; was the same; dated, see DATED_CIKS"),
    ("VMC@2004-01-02", "0001396009", "Vulcan Materials CO; was the same; dated, see DATED_CIKS"),
    ("IDCC@2004-01-02", "0001405495", "InterDigital, Inc.; was the same; dated, see DATED_CIKS"),
    ("MI@2004-01-02", "0001399315", "MARSHALL & ILSLEY CORP; was the same; dated, see DATED_CIKS"),
    ("TVL@2004-01-02", "0001575571", "LIN Media LLC; was the same; dated, see DATED_CIKS"),
    ("RKT@2004-01-02", "0002005951", "Smurfit Westrock plc; was the same; dated, see DATED_CIKS"),
    ("FRNT@2004-01-02", "0001351548", "Frontier Airlines Holdings, Inc.; was 0000921929 FRONTIER AIRLINES INC /CO/; dated, see DATED_CIKS"),
    ("LLL@2004-01-02", "0001039101", "L 3 COMMUNICATIONS CORP; was the same; dated, see DATED_CIKS"),
    ("CLWR@2007-03-08", "0001442505", "Clearwire Corp /DE; was 0001285551 CLEARWIRE CORP; dated, see DATED_CIKS"),
    ("EIGI@2013-10-25", "0001811063", "Panacea Acquisition Corp, renamed Nuvation Bio; was the same; dated, see DATED_CIKS"),
    ("MIC@2004-12-16", "0001845290", "Macquarie Infrastructure Holdings, LLC; was the same; dated, see DATED_CIKS"),
    ("IHS@2005-11-11", "0001598014", "Markit Ltd, renamed IHS Markit; was 0001316360 IHS Inc.; dated, see DATED_CIKS"),
    ("CCE@2010-10-04", "0001650107", "COCA-COLA EUROPACIFIC PARTNERS plc; was the same; dated, see DATED_CIKS"),
    ("SSYS@2004-01-02", "0001517396", "STRATASYS LTD.; was the same; dated, see DATED_CIKS"),
    ("LPNT@2004-01-02", "0001301611", "LifePoint Hospitals, Inc. (new), later LifePoint Health; was 0001074772 HISTORIC LIFEPOINT HOSPITALS, INC; dated, see DATED_CIKS"),
    ("APPX@2004-01-02", "0001409012", "Abraxis BioScience, Inc.; was 0001141399 AMERICAN PHARMACEUTICAL PARTNERS INC /DE/; dated, see DATED_CIKS"),
    ("VRX@2004-01-02", "0000885590", "Biovail, renamed Valeant, then Bausch Health; was the same; dated, see DATED_CIKS"),
    ("WEN@2004-01-02", "0000030697", "Triarc, renamed Wendy's/Arby's, then The Wendy's Company; was the same; dated, see DATED_CIKS"),
    ("PX@2004-01-02", "0001707925", "Linde plc; its filings before the merger are a shell's; was the same; dated, see DATED_CIKS"),
    ("DWSN@2004-01-02", "0000799165", "TGC Industries, renamed Dawson Geophysical; was the same; dated, see DATED_CIKS"),
    ("LCAPA@2006-05-10", "0001507934", "Liberty Media Corp (split off 2011-09-23), later Starz; was the same; dated, see DATED_CIKS"),
    ("HCII@2008-09-15", "0001538849", "CrossAmerica Partners LP; was the same; dated, see DATED_CIKS"),
    ("OMAM@2014-10-09", "0001748824", "BrightSphere Investment Group Inc.; was the same; dated, see DATED_CIKS"),
    # Never members so far (only their master CIK is read): another company's CIK, an empty
    # namesake, or none.
    ("BMTC@2004-01-02", "0000802681", "BRYN MAWR BANK CORP; was 0000700564 FULTON FINANCIAL CORP"),
    ("CFNL@2004-01-02", "0001060523", "CARDINAL FINANCIAL CORP; was 0001127924 LEE MUNDER INVESTMENTS LTD"),
    ("PRMW@2010-11-05", "0001365101", "Primo Water Corp; was 0001096376 NUTRI SYSTEM INC /DE/"),
    ("ACTU@2004-01-02", "0001062478", "ACTUATE CORP; was 0001066194 EGAIN COMMUNICATIONS CORP"),
    ("KONA@2005-08-16", "0001265572", "KONA GRILL INC; was 0001158202 PENN CAPITAL MANAGEMENT CO INC"),
    ("OTT@2004-12-16", "0001288359", "OTELCO INC.; was 0001163648 CI INVESTMENTS INC."),
    ("SNAK@2004-01-02", "0000944508", "INVENTURE FOODS, INC.; was 0000003197 CECO ENVIRONMENTAL CORP"),
    ("ARA@2016-04-21", "0001498068", "American Renal Associates Holdings, Inc.; was 0001524408 Van Berkom & Associates Inc."),
    ("OMED@2013-07-18", "0001302573", "OncoMed Pharmaceuticals Inc; was 0001403708 Evoke Pharma Inc"),
    ("WEH@2004-01-02", "0001052595", "Red Lion Hotels CORP; was 0000800083 WM ADVISORS INC"),
    ("HOME@2008-01-22", "0001413440", "Home Federal Bancorp, Inc.; was 0001283858 HOME FEDERAL BANCORP INC"),
    ("TGE@2005-04-18", "0000799165", "TGC INDUSTRIES INC; was 0001455731 KLD Investment Management, LLC"),
    ("VTL@2014-04-17", "0001280776", "VITAL THERAPIES INC; was 0001725255 DFB Healthcare Acquisitions Corp."),
    ("EOPN@2012-07-26", "0001540400", "E2open Inc; was 0001345016 YELP INC"),
    ("RURL@2004-12-27", "0000906326", "RURAL/METRO CORP /DE/; was 0000792487 RURAL METRO CORP"),
    ("IMDZ@2014-07-24", "0001437786", "Immune Design Corp.; was 0001444663 IMMUNE DESIGN CORP"),
    ("APFC@2004-01-02", "0000350832", "AMERICAN PACIFIC CORP; was 0001057949 (no EDGAR index name)"),
    ("TSPT@2009-02-02", "0001178711", "Transcept Pharmaceuticals Inc; was 0001453938 Prosight Fund, LP"),
    ("ICLK@2009-11-05", "0001378846", "interclick, inc.; was 0001379009 Gazit-Globe Ltd"),
    ("BOO@2004-01-02", "0000828747", "COLLEGIATE PACIFIC INC; was 0000872855 SPORT SUPPLY GROUP INC"),
    ("DFZ@2005-12-02", "0000749872", "BARRY R G CORP /OH/; was 0000927693 R G BARRY CORP"),
    ("FUBC@2009-09-18", "0001415277", "1st United Bancorp, Inc.; was 0000883900 1ST UNITED BANCORP /FL/"),
    ("NGA@2004-01-02", "0000055805", "NORTH AMERICAN GALVANIZING & COATINGS INC; was 0000008947 AZZ INC"),
    ("BARI@2004-01-02", "0001109525", "BANCORP RHODE ISLAND INC; was 0001341318 Lake Shore Bancorp, Inc."),
    ("AMFI@2004-01-02", "0000714756", "AMCORE FINANCIAL INC; was 0001027846 AMCORE INVESTMENT GROUP N A"),
    ("TUC@2004-01-02", "0001038280", "MAC-GRAY CORP; was 0001338885 Mac-Gray Services, Inc."),
    ("PRCP@2004-01-02", "0000887226", "PERCEPTRON INC/MI; was 0000885074 AUTHENTIDATE HOLDING CORP"),
    ("NGSX@2007-05-02", "0001385830", "NeurogesX Inc; was 0001653343 Henriques Charles A."),
    ("NEFF@2014-11-21", "0001617667", "Neff Corp; was 0001082506 UNWIRED PLANET, INC."),
    ("TRR@2004-01-02", "0000103096", "TRC COMPANIES INC /DE/; was 0000926771 TRC COMPANIES INC"),
    ("REXI@2004-01-02", "0000083402", "RESOURCE AMERICA INC; was 0000837173 Walter Energy, Inc."),
    ("INMD@2004-01-02", "0000885988", "INTEGRAMED AMERICA INC; was 0000935113 BJURMAN BARRY & ASSOCIATES"),
    ("FTGX@2004-01-02", "0001001868", "FIBERNET TELECOM GROUP INC; was 0001037389 RENAISSANCE TECHNOLOGIES CORP"),
    ("UNCA@2005-08-03", "0001138804", "UNICA CORP; was 0001094007 RAINMAKER SYSTEMS INC"),
    ("NSPH@2007-11-01", "0001105184", "NANOSPHERE INC; was 0000941560 GARDNER LEWIS ASSET MANAGEMENT L P"),
    ("GLBKV@2025-07-11", "0002057463", "GCI Liberty, Inc.; was 0000808461 GRIZZLY MERGER SUB 1, LLC"),
    ("LLYVA@2023-08-04", "0002078416", "Liberty Live Holdings, Inc.; was 0000869614 LIBERTY MEDIA CORPORATION"),
    ("WWVY@2004-01-02", "0000104777", "WARWICK VALLEY TELEPHONE CO; was 0000732712 VERIZON COMMUNICATIONS INC"),
    ("VIRL@2004-01-02", "0001050776", "VIRAGE LOGIC CORP; was 0000859475 TRIDENT MICROSYSTEMS INC"),
    ("OCNW@2006-10-09", "0001108185", "OCCAM NETWORKS INC/DE; was 0001108450 OCCAM NETWORKS INC"),
    ("CVVT@2009-11-16", "0001080360", "CHINA VALVES TECHNOLOGY, INC; was 0001434708 HAMON INVESTMENT GROUP PTE LTD"),
    ("VWKS@2004-01-02", "0001028584", "AMICAS, Inc.; was 0000062039 MANNING & NAPIER ADVISORS INC"),
    ("ROYL@2004-01-02", "0000864839", "ROYALE ENERGY INC; was 0000319458 ASPEN EXPLORATION CORP"),
    ("UWBK@2006-09-07", "0000944725", "UNITED WESTERN BANCORP INC; was 0000822418 BIO IMAGING TECHNOLOGIES INC"),
    ("HBMD@2012-07-25", "0001390162", "Howard Bancorp Inc; was 0001019650 CENTRUE FINANCIAL CORP"),
    ("ALXA@2006-03-08", "0001344413", "Alexza Pharmaceuticals Inc.; was 0001318641 CLEVELAND BIOLABS INC"),
    ("VRS@2008-05-15", "0001421182", "Verso Paper Corp.; was 0001126216 XFONE INC."),
    ("VITA@2004-01-02", "0000913756", "ORTHOVITA INC; was 0000849448 LIFECELL CORP"),
    ("RLOG@2007-03-07", "0001294250", "Rand Logistics, Inc.; was 0001567233 JWEST, LLC"),
    ("MFI@2004-01-02", "0000827230", "MICROFINANCIAL INC; was 0001206284 LEONIDAS OPPORTUNITY FUND LP"),
    ("DEXO@2010-02-01", "0000030419", "DEX ONE Corp; was 0001061630 CAPITAL TRUST INC"),
    ("VM@2007-10-11", "0001396546", "Virgin Mobile USA, Inc.; was 0000918509 STICHTING PENSIOENFONDS ABP"),
    ("VIDE@2004-01-02", "0000758743", "VIDEO DISPLAY CORP; was 0000935113 BJURMAN BARRY & ASSOCIATES"),
    ("NUHC@2004-01-02", "0000718074", "NU HORIZONS ELECTRONICS CORP; was 0000850414 NEW HORIZONS WORLDWIDE INC"),
    ("NSTR@2006-05-05", "0001351509", "Northstar Neuroscience, Inc.; was 0000716054 CYPRESS BIOSCIENCE INC"),
    ("ALDA@2004-01-02", "0000902272", "ALDILA INC; was 0000935113 BJURMAN BARRY & ASSOCIATES"),
    ("ASMI@2004-01-02", "0000351483", "ASM INTERNATIONAL N V; was 0000354655 BOLT TECHNOLOGY CORP"),
    ("INZY@2020-07-24", "0001693011", "Inozyme Pharma, Inc.; was 0002054507 Hotel101 Global Holdings Corp."),
    ("RTLX@2004-01-02", "0001064060", "RETALIX LTD; was 0001005516 BOS BETTER ONLINE SOLUTIONS LTD"),
    ("MAM@2004-01-02", "0001222497", "MAINE & MARITIMES CORP; was 0001037389 RENAISSANCE TECHNOLOGIES CORP"),
    ("HIFS@2004-01-05", None, "Hingham Institution for Savings files with the FDIC; was 0001961415 Maren Capital LLC"),
    ("GNI@2004-01-02", "0000043410", "GREAT NORTHERN IRON ORE PROPERTIES; was none"),
    ("WHX@2008-04-25", "0001417003", "WHITING USA TRUST I; was none"),
    ("DOM@2004-01-02", "0000923680", "DOMINION RESOURCES BLACK WARRIOR TRUST; was none"),
    ("SORL@2006-04-18", "0000714284", "SORL Auto Parts Inc; was none"),
    ("CTFO@2008-07-31", "0001081206", "China TransInfo Technology Corp.; was none"),
    ("NASB@2004-01-02", "0001059131", "NASB FINANCIAL INC; was none"),
    ("PBTH@2010-03-29", "0001268659", "PROLOR Biotech, Inc.; was none"),
    ("BBX@2017-07-13", "0000315858", "BBX Capital Corp; was none"),
    ("FSBK@2004-01-02", "0001027183", "FIRST SOUTH BANCORP INC /VA/; was none"),
    ("AUTC@2009-10-06", "0001417370", "AutoChina International Ltd; was none"),
    # From the audit of the scan (2026-12-24).
    ("NBN@2004-01-02", "0000811831", "NORTHEAST BANCORP /ME/; was 0000060519 LOUISIANA-PACIFIC CORP"),
)  # fmt: skip

# Non-master (security, CIK) pairs that pass the name check in ``sec.ciks`` but belong to
# another company (top-2000 extension review, 2026-12-17). Nearly all are SPAC leaks: a
# ticker held first by one SPAC and then by another, so the line carries the first SPAC's
# CIK, which went on to merge with an unrelated company (Double Eagle into WillScot, the line
# becoming Target Hospitality). A SPAC CIK of the line's own deal (Hicks I into Resolute,
# Capitol III into Cision) stays. ``sec.ciks.build`` drops these pairs, on the listed
# security and on the securities the identity re-cut makes of it. Nine of the ten lines were
# then cut in two (``identity.IDENTITY_BREAKS``, 2026-12-17), so their pairs are keyed to the
# new security.
# (security_id, CIK, note).
CIK_REJECTS: tuple[tuple[str, str, str], ...] = (
    ("GBL@2004-01-02", "0000783898", "Gabelli Asset Fund, a mutual fund; the line is GAMCO Investors"),
    # Keyed to the new security of an identity break (2026-12-17): the old line is now the
    # first company, whose CIK is right for it; the new line must not take it.
    ("NSH.WS@2020-11-03", "0000910612", "CBL & Associates; the new line is NavSight warrants, then Spire Global"),
    ("CLAC@2015-12-07", "0001512499", "Capitol Acquisition II, became Lindblad; the new line is Capitol III, then Cision"),
    ("EAGL@2018-03-08", "0001647088", "Double Eagle Acquisition, became WillScot; the new line is Platinum Eagle, then Target Hospitality"),
    ("FMCI@2018-09-12", "0001697152", "Forum Merger I, became ConvergeOne; the new line is Forum Merger II, then Tattooed Chef"),
    ("GSAH@2020-08-20", "0001674101", "GS Acquisition Holdings I, became Vertiv; the new line is GSAH II, then Mirion"),
    ("HCACU@2019-03-01", "0001642453", "Hennessy Capital II, became Daseke; the new line is Hennessy IV, then Canoo"),
    ("KGS@2023-06-29", "0001389030", "Quicksilver Gas Services / Crestwood Midstream; the new line is Kodiak Gas Services (2023)"),
    ("LCA@2019-06-06", "0001653247", "Landcadia I, became Waitr; the new line is Landcadia II, then Golden Nugget Online"),
    ("MOTV@2021-02-01", "0001112422", "Motive Inc (2004-05); the new line is Motive Capital Corp (2020), then Forge Global"),
    # Merger ticker takeovers (identity.IDENTITY_BREAKS, 2026-12-18): the target's CIK on
    # the acquirer's line from the snapshots of the shared ticker, and the reverse.
    ("CHFC@2004-01-02", "0000814184", "old TCF Financial; the TCF segment from 2019-08-01 is Chemical renamed"),
    ("AM@2014-11-05", "0001623925", "Antero Midstream GP / Corp; the AM LP line ends 2019-03-12"),
    # Point-in-time company review (2026-12-19): CIKs that would make a line another company
    # than its siblings on a date (``research.panel.company_keys``).
    ("VARI@2004-01-02", "0000203527", "Varian Medical Systems; the line is Varian Inc (0001079028)"),
    ("LINTA@2006-05-10", "0001669600", "Liberty Expedia Holdings (from 2016); the line is Liberty Interactive / QVC Group (0001355096)"),
    ("LMDIA@2008-03-04", "0000869614", "an older Liberty Media Corporation filer; Liberty Entertainment was a tracking stock of 0001355096"),
    ("FWONK@2017-01-25", "0000869614", "an older Liberty Media Corporation filer; the line is Liberty Media Corp (0001560385)"),
    ("FWONA@2017-01-25", "0000869614", "an older Liberty Media Corporation filer; the line is Liberty Media Corp (0001560385)"),
    # Wrong-company scan (2026-12-24). First the CIKs replaced in CIK_OVERRIDES the same day,
    # whose EDGAR names share a word with the security's.
    ("WRD@2009-08-20", "0000828916", "WEINGARTEN REALTY INVESTORS /TX/; the line is WildHorse Resource Development Corp (0001681714)"),
    ("CLNY@2009-09-24", "0001163648", "CI INVESTMENTS INC.; the line is Colony Financial, Inc. (0001467076)"),
    ("OSG@2004-01-02", "0001512590", "Oslo Asset Management ASA; the line is OVERSEAS SHIPHOLDING GROUP INC (0000075208)"),
    ("OKSB@2004-01-02", "0000728575", "CS MCKEE LP; the line is SOUTHWEST BANCORP INC (0000914374)"),
    ("ERES@2004-01-02", "0001108888", "ERESEARCHTECHNOLOGY INC; the line is ERESEARCHTECHNOLOGY INC /DE/ (0001026650)"),
    ("JOSB@2004-01-02", "0000814675", "JOS A BANK CLOTHIERS INC; the line is BANK JOS A CLOTHIERS INC /DE/ (0000920033)"),
    ("ORBC@2006-11-03", "0001058416", "ORBCOMM CORP; the line is ORBCOMM Inc. (0001361983)"),
    ("FTD@2013-11-01", "0000944537", "FTD INC; the line is FTD Companies, Inc. (0001575360)"),
    ("CVC@2004-01-02", "0000784681", "CSC HOLDINGS LLC; the line is CABLEVISION SYSTEMS CORP /NY (0001053112)"),
    ("IBI@2004-12-16", "0001250189", "INTERLINE BRANDS INC; the line is INTERLINE BRANDS, INC./DE (0001292900)"),
    ("NSM@2012-03-08", "0001507951", "Nationstar Mortgage LLC; the line is Nationstar Mortgage Holdings Inc. (0001520566)"),
    ("ACV@2006-11-17", "0000003327", "New Alberto-Culver LLC; the line is Alberto-Culver CO (0001368457)"),
    ("HCA@2004-01-02", "0000732872", "HCA INC; the line is HCA INC/TN (0000860730)"),
    ("CNXS@2004-01-02", "0000862846", "CNS INC; the line is CNS INC /DE/ (0000814258)"),
    ("JILL@2004-01-02", "0000800083", "WM ADVISORS INC; the line is J JILL GROUP INC (0000910721)"),
    ("AXYX@2004-01-02", "0001216199", "Security With Advanced Technology, Inc.; the line is AXONYX INC (0001070698)"),
    ("GKIS@2004-10-07", "0000215994", "GOLD KIST INC; the line is Gold Kist Inc. (0001292215)"),
    # Pairs that are not the master: another company, or a subsidiary with reports of its own.
    ("LACO@2004-01-02", "0000911002", "LodgeNet; the line is Lakes Entertainment, then Golden Entertainment (0001071255)"),
    ("CHK@2004-01-02", "0000019731", "Chesapeake Corp, a packaging company in Virginia; the line is Chesapeake Energy (0000895126)"),
    ("TSEM@2004-01-02", "0000913293", "Alliance Semiconductor (ticker ALSC); the line is Tower Semiconductor (0000928876)"),
    ("AXON@2015-06-11", "0001740547", "Urovant Sciences (UROV), a sister company; the line is Axovant / Sio Gene Therapies (0001636050)"),
    ("TYC@2004-01-02", "0001385157", "Tyco Electronics (TEL), spun off in 2007; the line is Tyco International (0000833444)"),
    ("EV@2004-01-02", "0000779991", "a mutual fund trust; the line is Eaton Vance Corp (0000350797)"),
    ("PVR@2004-01-02", "0001366292", "Penn Virginia GP Holdings (PVG), the general partner; the line is Penn Virginia Resource Partners (0001144945)"),
    ("LG@2004-01-02", "0000057183", "Laclede Gas / Spire Missouri, the utility subsidiary; the line is Laclede Group / Spire (0001126956)"),
    ("CMS@2004-01-02", "0000201533", "Consumers Energy, the utility subsidiary; the line is CMS Energy (0000811156)"),
    ("LMC.B@2004-01-02", "0000869614", "an older Liberty Media Corporation filer without reports; the line is Liberty Capital B, then Liberty Media (0001560385)"),
    ("PAX@2007-12-03", "0001415362", "Overture Acquisition Corp., another SPAC; the line is Prospect Acquisition, then Kennedy-Wilson (0001408100)"),
)  # fmt: skip

# Securities with two issuer CIKs in their life, each valid only in its window (filing
# dates, inclusive): ``sec.ciks.build`` replaces every other CIK row of these securities with
# these rows (``dated``), and ``sec.ciks.for_ids`` bounds them exactly, without its usual
# slack. (security_id, CIK, first, last, note).
DATED_CIKS: tuple[tuple[str, str, str, str, str], ...] = (
    ("ANR@2005-02-15", "0001310243", "2004-01-01", "2009-07-30", "Alpha Natural Resources (old), merged into Foundation Coal 2009-07-31"),
    ("ANR@2005-02-15", "0001301063", "2009-07-31", "2016-12-31", "Foundation Coal Holdings, renamed Alpha Natural Resources at the merger"),
    ("SDRL@2010-04-15", "0001351413", "2010-01-01", "2018-07-01", "Seadrill Ltd (old), to the 2018 restructuring"),
    ("SDRL@2010-04-15", "0001737706", "2018-07-02", "2020-12-31", "Seadrill Ltd (new SDRL Ltd), listed 2018-07-02"),
    # Point-in-time company review (2026-12-19): the line ran on as the merged company, whose
    # CIK is the other party's; before the merger it was its own issuer, which Massive gives
    # as a 13F filer's CIK (Westfield Capital), so it had no CIK of its own and the two
    # members were one company.
    ("WCN@2004-01-02", "0001057058", "2004-01-01", "2016-06-01", "Waste Connections Inc (Delaware), to its merger with Progressive Waste (BIN)"),
    ("WCN@2004-01-02", "0001318220", "2016-06-02", "2099-12-31", "Progressive Waste Solutions, renamed Waste Connections at the merger"),
    ("WMGI@2004-01-02", "0001137861", "2004-01-01", "2015-10-01", "Wright Medical Group Inc, to its merger with Tornier (TRNX)"),
    ("WMGI@2004-01-02", "0001492658", "2015-10-02", "2020-12-31", "Tornier NV, renamed Wright Medical Group NV at the merger"),
    # Wrong-company scan (2026-12-24): lines whose successor or predecessor CIK had no row, or
    # was read outside its own years (a merger partner's reports before the merger, a shell's).
    ("DIS@2004-01-02", "0001001039", "2000-01-01", "2019-03-19", "WALT DISNEY CO/, to the holding company set up for the Fox purchase"),
    ("DIS@2004-01-02", "0001744489", "2019-03-20", "2099-12-31", "Walt Disney Co"),
    ("ISBC@2005-10-12", "0001326807", "2000-01-01", "2014-05-11", "Investors Bancorp Inc, to its second-step conversion"),
    ("ISBC@2005-10-12", "0001594012", "2014-05-12", "2099-12-31", "Investors Bancorp, Inc."),
    ("WW@2004-01-02", "0001103126", "2000-01-01", "2009-12-31", "Watson Wyatt, to its merger with Towers Perrin"),
    ("WW@2004-01-02", "0001470215", "2010-01-01", "2099-12-31", "Towers Watson & Co."),
    ("SWX@2004-01-02", "0000092416", "2000-01-01", "2016-12-31", "SOUTHWEST GAS CORP, to its holding company reorganisation"),
    ("SWX@2004-01-02", "0001692115", "2017-01-01", "2099-12-31", "Southwest Gas Holdings, Inc."),
    ("PNK@2004-01-02", "0000356213", "2000-01-01", "2016-04-27", "PINNACLE ENTERTAINMENT INC, to the spin-off and sale of its real estate to Gaming & Leisure Properties"),
    ("PNK@2004-01-02", "0001656239", "2016-04-28", "2099-12-31", "Pinnacle Entertainment, Inc."),
    ("ININ@2004-01-02", "0001083318", "2000-01-01", "2011-06-30", "INTERACTIVE INTELLIGENCE INC, to its holding company reorganisation"),
    ("ININ@2004-01-02", "0001517650", "2011-07-01", "2099-12-31", "Interactive Intelligence Group, Inc."),
    ("OTTR@2004-01-02", "0000075129", "2000-01-01", "2009-06-30", "OTTER TAIL CORP, to its holding company reorganisation"),
    ("OTTR@2004-01-02", "0001466593", "2009-07-01", "2099-12-31", "Otter Tail Corp"),
    ("KRNY@2005-02-24", "0001295664", "2000-01-01", "2015-05-17", "Kearny Financial Corp., to its second-step conversion"),
    ("KRNY@2005-02-24", "0001617242", "2015-05-18", "2099-12-31", "Kearny Financial Corp."),
    ("ORIT@2007-01-24", "0001374756", "2000-01-01", "2010-06-23", "Oritani Financial Corp., to its second-step conversion"),
    ("ORIT@2007-01-24", "0001483195", "2010-06-24", "2099-12-31", "Oritani Financial Corp"),
    ("ABBC@2004-12-17", "0001292898", "2000-01-01", "2007-06-25", "Abington Community Bancorp, to its second-step conversion"),
    ("ABBC@2004-12-17", "0001397533", "2007-06-26", "2099-12-31", "ABINGTON BANCORP, INC./PA"),
    ("CFFN@2004-01-02", "0001074433", "2000-01-01", "2010-12-21", "CAPITOL FEDERAL FINANCIAL, to its second-step conversion"),
    ("CFFN@2004-01-02", "0001490906", "2010-12-22", "2099-12-31", "Capitol Federal Financial Inc"),
    ("TBSI@2005-06-24", "0001065648", "2000-01-01", "2010-01-07", "TBS International Ltd, to its move to Ireland"),
    ("TBSI@2005-06-24", "0001479920", "2010-01-08", "2099-12-31", "TBS International plc"),
    ("VMC@2004-01-02", "0000103973", "2000-01-01", "2007-11-15", "VULCAN MATERIALS CO, to the purchase of Florida Rock"),
    ("VMC@2004-01-02", "0001396009", "2007-11-16", "2099-12-31", "Vulcan Materials CO"),
    ("IDCC@2004-01-02", "0000354913", "2000-01-01", "2007-07-01", "INTERDIGITAL INC., to its holding company reorganisation"),
    ("IDCC@2004-01-02", "0001405495", "2007-07-02", "2099-12-31", "InterDigital, Inc."),
    ("MI@2004-01-02", "0000062741", "2000-01-01", "2007-10-31", "MARSHALL & ILSLEY CORP/WI/, to the spin-off of Metavante"),
    ("MI@2004-01-02", "0001399315", "2007-11-01", "2099-12-31", "MARSHALL & ILSLEY CORP"),
    ("TVL@2004-01-02", "0001166789", "2000-01-01", "2013-07-30", "LIN TV Corp, to its merger into LIN Media LLC"),
    ("TVL@2004-01-02", "0001575571", "2013-07-31", "2099-12-31", "LIN Media LLC"),
    ("RKT@2004-01-02", "0000230498", "2000-01-01", "2015-07-01", "Rock-Tenn, to its merger with MeadWestvaco"),
    ("RKT@2004-01-02", "0001636023", "2015-07-02", "2018-11-01", "WestRock, to its purchase of KapStone"),
    ("RKT@2004-01-02", "0001732845", "2018-11-02", "2024-07-07", "WestRock (new), to its merger with Smurfit Kappa"),
    ("RKT@2004-01-02", "0002005951", "2024-07-08", "2099-12-31", "Smurfit Westrock plc"),
    ("FRNT@2004-01-02", "0000921929", "2000-01-01", "2006-04-02", "FRONTIER AIRLINES INC /CO/, to its holding company reorganisation"),
    ("FRNT@2004-01-02", "0001351548", "2006-04-03", "2099-12-31", "Frontier Airlines Holdings, Inc."),
    ("LLL@2004-01-02", "0001056239", "2000-01-01", "2016-12-31", "L-3 Communications Holdings, to its merger into L-3 Communications Corp"),
    ("LLL@2004-01-02", "0001039101", "2017-01-01", "2099-12-31", "L 3 COMMUNICATIONS CORP"),
    ("CLWR@2007-03-08", "0001285551", "2000-01-01", "2008-11-28", "CLEARWIRE CORP, to its merger with the Sprint WiMAX business"),
    ("CLWR@2007-03-08", "0001442505", "2008-11-29", "2099-12-31", "Clearwire Corp /DE"),
    ("EIGI@2013-10-25", "0001237746", "2000-01-01", "2021-02-10", "Endurance International, to its sale; the line goes on as Panacea / Nuvation Bio"),
    ("EIGI@2013-10-25", "0001811063", "2021-02-11", "2099-12-31", "Panacea Acquisition Corp, renamed Nuvation Bio"),
    ("LLYVK@2023-08-04", "0001560385", "2000-01-01", "2025-12-14", "Liberty Media Corp, whose tracking stock it was, to the split-off"),
    ("LLYVK@2023-08-04", "0002078416", "2025-12-15", "2099-12-31", "Liberty Live Holdings, Inc."),
    ("MIC@2004-12-16", "0001289788", "2000-01-01", "2007-06-24", "Macquarie Infrastructure Company Trust, whose stock it was, to its exchange for LLC interests; the two filed as one"),
    ("MIC@2004-12-16", "0001289790", "2007-06-25", "2021-09-21", "Macquarie Infrastructure Co LLC, to its holding company reorganisation"),
    ("MIC@2004-12-16", "0001845290", "2021-09-22", "2099-12-31", "Macquarie Infrastructure Holdings, LLC"),
    ("IHS@2005-11-11", "0001316360", "2000-01-01", "2016-07-11", "IHS Inc, to its merger with Markit"),
    ("IHS@2005-11-11", "0001598014", "2016-07-12", "2099-12-31", "Markit Ltd, renamed IHS Markit"),
    ("CCE@2010-10-04", "0001491675", "2000-01-01", "2016-05-27", "Coca-Cola Enterprises, to its merger into Coca-Cola European Partners"),
    ("CCE@2010-10-04", "0001650107", "2016-05-28", "2099-12-31", "COCA-COLA EUROPACIFIC PARTNERS plc"),
    ("SSYS@2004-01-02", "0000915735", "2000-01-01", "2012-11-30", "Stratasys Inc, to its merger with Objet"),
    ("SSYS@2004-01-02", "0001517396", "2012-12-01", "2099-12-31", "STRATASYS LTD."),
    ("LPNT@2004-01-02", "0001074772", "2000-01-01", "2005-04-14", "HISTORIC LIFEPOINT HOSPITALS, INC, to the purchase of Province Healthcare"),
    ("LPNT@2004-01-02", "0001301611", "2005-04-15", "2099-12-31", "LifePoint Hospitals, Inc. (new), later LifePoint Health"),
    ("APPX@2004-01-02", "0001141399", "2000-01-01", "2007-11-13", "Abraxis (later APP Pharmaceuticals), to the spin-off of the new Abraxis BioScience"),
    ("APPX@2004-01-02", "0001409012", "2007-11-14", "2099-12-31", "Abraxis BioScience, Inc."),
    ("AHD@2006-07-21", "0001347218", "2000-01-01", "2015-02-27", "Atlas Pipeline Holdings / Atlas Energy LP, to its purchase by Targa"),
    ("AHD@2006-07-21", "0001623595", "2015-02-28", "2099-12-31", "Atlas Energy Group, LLC"),
    ("UBNK@2005-07-13", "0001319572", "2000-01-01", "2007-12-02", "United Financial Bancorp Inc, to its second-step conversion"),
    ("UBNK@2005-07-13", "0001405049", "2007-12-03", "2099-12-31", "United Financial Bancorp, Inc."),
    ("VRX@2004-01-02", "0000930184", "2000-01-01", "2010-09-27", "Valeant (old), to its merger with Biovail"),
    ("VRX@2004-01-02", "0000885590", "2010-09-28", "2099-12-31", "Biovail, renamed Valeant, then Bausch Health"),
    ("WEN@2004-01-02", "0000105668", "2000-01-01", "2008-09-29", "Wendy's International, to its merger with Triarc"),
    ("WEN@2004-01-02", "0000030697", "2008-09-30", "2099-12-31", "Triarc, renamed Wendy's/Arby's, then The Wendy's Company"),
    ("PX@2004-01-02", "0000884905", "2000-01-01", "2018-11-09", "Praxair, to its merger with Linde AG"),
    ("PX@2004-01-02", "0001707925", "2018-11-10", "2099-12-31", "Linde plc; its filings before the merger are a shell's"),
    ("DWSN@2004-01-02", "0000351231", "2000-01-01", "2015-02-11", "Dawson (old), to its merger with TGC Industries"),
    ("DWSN@2004-01-02", "0000799165", "2015-02-12", "2099-12-31", "TGC Industries, renamed Dawson Geophysical"),
    ("LCAPA@2006-05-10", "0001355096", "2000-01-01", "2011-09-22", "Liberty Media (old), whose tracking stock it was, to the split-off of Liberty Capital and Starz"),
    ("LCAPA@2006-05-10", "0001507934", "2011-09-23", "2099-12-31", "Liberty Media Corp (split off 2011-09-23), later Starz"),
    ("HCII@2008-09-15", "0001400810", "2000-01-01", "2012-10-24", "Homeowners Choice, which left the ticker; the line goes on as Lehigh Gas / CrossAmerica Partners"),
    ("HCII@2008-09-15", "0001538849", "2012-10-25", "2099-12-31", "CrossAmerica Partners LP"),
    ("OMAM@2014-10-09", "0001611702", "2000-01-01", "2019-07-11", "OM Asset Management / BrightSphere plc, to its move to Delaware"),
    ("OMAM@2014-10-09", "0001748824", "2019-07-12", "2099-12-31", "BrightSphere Investment Group Inc."),
)  # fmt: skip


# Tracking stocks: share classes of one issuer (one CIK) that track separate businesses, each
# a company of its own for the panel's one-primary-line-per-company rule
# (``research.panel.company_keys``), while share classes of the same tracking stock stay one
# company (FWONA with FWONK, like GOOG with GOOGL). Owner decision 2026-12-19. Rows:
# (security_id, first, last, group, note); a line is in ``group`` on formation dates in
# [first, last], so a line whose tracking stock changes (LMCA became the Media Group stock in
# the 2016 recapitalisation) has one row per stock. Lines of one CIK outside every row stay
# one company. Reviewed against the universe through 2023: only Liberty Media (0001560385)
# and Liberty Interactive (0001355096) have tracking stocks among lines that share a latest
# CIK (Liberty Global's LiLAC, Loews' Carolina Group, Applera's Celera and the Braves and Live
# groups already have CIKs of their own). Bump ``research.panel.CACHE_VERSION`` on a change.
TRACKING_STOCKS: tuple[tuple[str, str, str, str, str], ...] = (
    # Liberty Media Corp (2006 restructuring, CIK 0001355096 to 2011, then Liberty Interactive)
    ("LINTA@2006-05-10", "2006-05-10", "2099-12-31", "Liberty Interactive",
     "Liberty Interactive group, QVC Group from 2014-10, Qurate Retail from 2018-04"),
    ("LINTB@2006-05-10", "2006-05-10", "2099-12-31", "Liberty Interactive", "class B"),
    ("QRTEB@2018-03-16", "2018-03-16", "2099-12-31", "Liberty Interactive", "class B"),
    ("LCAPA@2006-05-10", "2006-05-10", "2011-09-22", "Liberty Capital",
     "split off with Liberty Starz as Liberty Media Corp 2011-09-23"),
    ("LMC.B@2004-01-02", "2006-05-10", "2011-09-22", "Liberty Capital", "LCAPB"),
    ("LMDIA@2008-03-04", "2008-03-04", "2009-11-19", "Liberty Entertainment",
     "split off 2009-11-19 (Liberty Entertainment Inc, merged into DirecTV)"),
    ("LMDIB@2008-03-06", "2008-03-06", "2009-11-19", "Liberty Entertainment", "class B"),
    ("LSTZA@2009-11-20", "2009-11-20", "2011-09-22", "Liberty Starz", "LSTZA"),
    ("LSTZB@2009-11-24", "2009-11-24", "2011-09-22", "Liberty Starz", "class B"),
    ("LVNTA@2012-08-10", "2012-08-10", "2018-03-09", "Liberty Ventures",
     "split off as GCI Liberty 2018-03"),
    ("LVNTB@2012-08-15", "2012-08-15", "2018-03-09", "Liberty Ventures", "class B"),
    # Liberty Media Corp (0001560385): the 2016-04-15 recapitalisation into three groups
    ("LSTZA@2009-11-20", "2016-04-18", "2099-12-31", "Liberty SiriusXM", "LSXMA"),
    ("LSXMK@2016-04-18", "2016-04-18", "2099-12-31", "Liberty SiriusXM", "class C"),
    ("LSXMB@2016-04-21", "2016-04-21", "2099-12-31", "Liberty SiriusXM", "class B"),
    ("LMC.B@2004-01-02", "2016-04-18", "2099-12-31", "Liberty Media Group",
     "LMCA: the Media Group stock, renamed Formula One Group (FWONA) 2017-01-24"),
    ("LMCK@2014-07-24", "2016-04-18", "2099-12-31", "Liberty Media Group",
     "LMCK, renamed FWONK 2017-01-24"),
    ("FWONA@2017-01-25", "2017-01-25", "2099-12-31", "Liberty Media Group", "Formula One"),
    ("FWONK@2017-01-25", "2017-01-25", "2099-12-31", "Liberty Media Group", "Formula One"),
    ("BATRA@2016-04-18", "2016-04-18", "2023-07-18", "Liberty Braves",
     "split off as Atlanta Braves Holdings 2023-07-18"),
    ("BATRK@2016-04-18", "2016-04-18", "2023-07-18", "Liberty Braves", "class C"),
    ("LLYVA@2023-08-04", "2023-08-04", "2099-12-31", "Liberty Live", "created 2023-08-03"),
    ("LLYVK@2023-08-04", "2023-08-04", "2099-12-31", "Liberty Live", "class C"),
)  # fmt: skip


def tracking() -> pl.DataFrame:
    """``TRACKING_STOCKS`` as (security_id, first, last, group)."""
    return pl.DataFrame(
        [(s, date.fromisoformat(a), date.fromisoformat(b), g) for s, a, b, g, _ in TRACKING_STOCKS],
        schema={"security_id": pl.String, "first": pl.Date, "last": pl.Date, "group": pl.String},
        orient="row",
    )


def table() -> pl.DataFrame:
    """``CIK_OVERRIDES`` as (security_id, cik)."""
    return pl.DataFrame(
        [(s, c) for s, c, _ in CIK_OVERRIDES],
        schema={"security_id": pl.String, "cik": pl.String},
        orient="row",
    )


def rejects() -> pl.DataFrame:
    """``CIK_REJECTS`` as (security_id, cik)."""
    return pl.DataFrame(
        [(s, c) for s, c, _ in CIK_REJECTS],
        schema={"security_id": pl.String, "cik": pl.String},
        orient="row",
    )


def dated() -> pl.DataFrame:
    """``DATED_CIKS`` as (security_id, cik, first, last)."""
    return pl.DataFrame(
        [(s, c, date.fromisoformat(a), date.fromisoformat(b)) for s, c, a, b, _ in DATED_CIKS],
        schema={"security_id": pl.String, "cik": pl.String, "first": pl.Date, "last": pl.Date},
        orient="row",
    )


def with_recut(df: pl.DataFrame, tmap: pl.DataFrame) -> pl.DataFrame:
    """Rows of ``df`` (security_id, ...) keyed to a security from before the identity re-cut,
    repeated for every security the re-cut makes of it (the holders of its break bars in
    ``tmap``). Unchanged before the identity rebuild."""
    from veyra.clean import identity

    h = identity._break_holders(tmap).filter(pl.col("holder") != pl.col("security_id"))
    extra = (
        df.join(h.select("security_id", "holder").unique(), on="security_id")
        .with_columns(pl.col("holder").alias("security_id"))
        .drop("holder")
    )
    return pl.concat([df, extra]).unique(maintain_order=True)


def apply(master: pl.DataFrame) -> pl.DataFrame:
    """Set the ``cik`` of the listed securities in ``master`` (security_id, cik, ...)."""
    t = table().rename({"cik": "_cik"}).with_columns(pl.lit(True).alias("_hit"))
    return (
        master.join(t, on="security_id", how="left")
        .with_columns(
            pl.when(pl.col("_hit").fill_null(False))
            .then(pl.col("_cik"))
            .otherwise(pl.col("cik"))
            .cast(master.schema["cik"])
            .alias("cik")
        )
        .drop("_cik", "_hit")
    )
