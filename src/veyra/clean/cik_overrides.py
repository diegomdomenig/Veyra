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
    ("AHD@2006-07-21", "0001347218", "Atlas Pipeline Holdings, renamed Atlas Energy L.P. (2006-2015); was 0000205055 ATLAS ENERGY GROUP INC"),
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
    ("LLYVK@2023-08-04", "0002078416", "Liberty Live Holdings, Inc.; was 0000869614 LIBERTY MEDIA CORPORATION"),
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
    ("UBNK@2005-07-13", "0001319572", "United Financial Bancorp (old), to its merger into Rockville (2014-04-30); was 0001501364"),
    ("ACE@2004-01-02", "0000896159", "ACE Ltd, renamed Chubb Ltd 2016 (ACE->CB link)"),
    ("CB@2004-01-02", "0000020171", "Chubb Corp, to its purchase by ACE (2016-01-14); was 0000896159 Chubb Ltd"),
    ("BDGE@2008-06-09", "0000846617", "Bridge Bancorp, renamed Dime Community Bancshares 2021 (BDGE->DCOM link)"),
    ("CR@2004-01-02", "0000025445", "Crane Co / Crane Holdings, Crane NXT from 2023-04-04 (PARENT_LINKS CR -> CXT); the spun-off Crane Company (0001944013) is CR@2023-04-04"),
    ("DCOM@2004-01-02", "0001005409", "Dime Community Bancshares (old), to its merger into Bridge (2021-01-29); was 0000846617"),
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
