# JOURNAL — „Ententýky nejsou los“

Start 10. 12. 2026 11:04, konec nejpozději 12:04.

## 10:5x — návrh tématu (před schválením)

- Přečten `KICKOFF2.md`, `ABOUT_ME.md`, seznam hotových experimentů v `../../aixp.github.io/_experiments` (hry, fronty, PSČ, názvy obcí… rozpočítadla tam nejsou).
- Ruční sonda premisy: spočítal jsem slabiky a doby u pěti říkadel zpaměti. Ententýky (26 slabik / 14 dob) ukáže při 3, 4 i 6 dětech vždy na druhého v řadě, v obou způsobech počítání. Signál existuje → téma předloženo.
- Přiznaná rizika: novost netvrdím (Josephův problém), délky říkadel nejsou jednoznačné, může vyjít „jen tabulka zbytků“.

## 11:04 — schváleno („jo“)

Rozhodnutí o postupu:

- **Datový formát** určuji já, aby šlo pracovat souběžně: `data/rhymes.json`, každý řádek říkadla rozepsaný na slabiky (`·` uvnitř slova, mezera mezi slovy), slabika, na kterou padá ukázání „po dobách“, má před sebou `*`. Počet slabik i dob se tedy počítá ze stejného zápisu a dá se ručně zkontrolovat.
- **Tři subagenti souběžně** (menší model): (A) sběr textů říkadel s prameny, (B) rešerše předchozí práce, (C) výpočetní skript v Pythonu + stránka s nezávislým výpočtem v JS.
- **Dva nezávislé výpočty** (Python a JS) musí dát stejné tabulky — osvědčilo se minule.
- 11:09 spuštěn čtvrtý subagent (D) na hratelnou stránku `docs/index.html`; vyvíjí proti `data/sample.json`, finální data se přilijí přes `build_data.py`. Stránka počítá sama v JS a vypíše `results/js_table.json` pro porovnání s Pythonem.
- 11:07 `analyze.py` hotov (zatím nad ukázkou). Vnitřní kontroly: vzorec = kroková simulace, Josephus simulací = rekurencí. Vedlejší zjištění: délky 2, 23, 38, 47, 59 při 3–8 dětech nikdy neukážou na první ani poslední pozici, tedy nikdy na rozpočítávajícího.
- 11:09 rešerše hotova (`research/prior_work.md`). Determinismus rozpočítadel je znám (Wikipedie „Counting-out game“, Josephus zmíněn jednou větou); česká analýza po slabikách nenalezena. Folkloristika (Goldstein 1971, Arleo 1991 — obojí jen ze sekundárních zdrojů): děti výsledek ovlivňují dovětky, přeskakováním sebe a volbou říkadla. Wikipedie cituje Opieovy, že počet určují přízvučné slabiky; měření, na co děti skutečně ukazují, nenalezeno. → Novost netvrdit obecně; obě metriky ponechat; **přidat analýzu dovětků** („a ty jsi ven“), protože to je doložený skutečný způsob podvádění.
- 11:10 stránka `docs/index.html` hotova nad ukázkovými daty. Subagent ji proklikal v Playwrightu (bez chyb v konzoli, 360 px bez přetoku); neověřeno: vzhled očima, tmavý režim, vstup u říkadel s otevřeným koncem, otevření z file://. Časy 11:07 a 11:09 výše jsem původně odhadl špatně (11:12, 11:16) a opravil podle hodin.
- Značkování dob po agentovi A sám namátkově zkontroluji; je to nejslabší místo celé věci.

## 11:11 — data dorazila, kontrola značkování

- Agent A dodal 19 říkadel (`data/rhymes.json`): 5 z webů pro rodiče, 1 z české Wikipedie, 11 z Erbena 1864 (Wikizdroje), zbytek kombinace. „Mexiko“ a „Angličané z Anglie“ z mé sondy na webu nedohledal → nejsou v datech (správně; z paměti je nevracím).
- **Zásah do dat (můj):** prošel jsem značkování všech 19 říkadel a 16 jich přeznačil. Důvody:
  - chyby ve slabikách: „ábr, fábr“ jsou dvouslabičná (á·br), „sedm, osm“ také (se·dm, o·sm) → Enyky benyky 27→29 slabik, Cos to Janku 53→55;
  - nejednotné doby: agent dal Ententýkům dvě doby na čtyřslabičné slovo, ale jinde předložky a konce řádků vynechával („U potoka roste kvítí“ mělo 11 dob místo 16). Sjednotil jsem na jedno pravidlo (trochej: doba na první slabice řádku a dál ob slabiku; daktylské řádky ob dvě; pravidlo je zapsané v `_beat_rule` v datech).
  - Důsledek: počty dob jsou **můj odhad skandování, ne měření**. Slabiky jsou tvrdé, doby měkké. Všechna hlavní tvrzení proto stavím na slabikách nebo na případech, kde obě metriky dávají totéž.
- Kontrolní skript po opravě: 19 říkadel, 0 chyb (přidal jsem „m“ mezi slabikotvorné kvůli sedm/osm).
- **Python × JS: 570 porovnaných hodnot (první vypadlý n=2–10 a poslední zbylý n=3–8, obě metriky), 0 neshod.**

## 11:14 — co z čísel leze

- Sonda potvrzena na ověřeném textu: Ententýky 26/14 → při 2, 3, 4, 6 dětech vždy druhé dítě. Důvod: 26 − 14 = 12.
- Nečekané: stejný rozměr 26/14 má Erbenovo „Andělíky, dva špalíky“ (předchůdce z r. 1864) i „Reje, reje černá svině“.
- **Nulový výsledek:** hypotéza „rozpočítadla jsou vybroušená tak, aby šetřila rozpočítávajícího“ nevyšla. Sám sebe vyřadí ve 25/114 případů (22 %) proti 20 % při losu; při začátku od souseda 21/114 (18 %). Žádný systematický sklon.
- Jednotlivosti: „Jedna, dvanda“ (25/13) je past na rozpočítávajícího (2, 3, 4, 6 dětí, obě metriky); „Unus, duo, tres“ (23) a „Stojí buk“ (38) po slabikách při 3–8 dětech nikdy nepadnou na první ani poslední místo.
- Výběr oběti: jen po slabikách je třeba n říkadel na n dětí (triviálně, každé míří na jedno místo). S volbou způsobu ukazování stačí 3 říkadla pro 5–6 dětí, 4 pro 7–8; pětice říkadel pokryje všechna místa pro 3–8 dětí kromě třetího z osmi, na které nemíří nic.
- **Změna plánu:** rešerše ukázala, že skutečné děti podvádějí hlavně dovětky. Ručně jsem spočítal, že Ententýky se dvěma doloženými dovětky („Boule byla veliká…“ +14 slabik, „En ten ten…“ +10) dávají délky 26/36/40/50 a ve třech dětech zasáhnou všechna tři místa. Zadáno subagentovi E: dovětky do dat, do Pythonu i do stránky, vložení textů zjištění, screenshoty.
## 11:19 — subagent E hotov, kontrola a další směr

- Dovětky jsou v datech, v Pythonu i ve stránce; porovnání Python × JS 652 hodnot, 0 neshod. Ruční propočet potvrzen: Ententýky 26 / 36 / 40 / 50 slabik → ve třech dětech místa 2 / 3 / 1 / 2.
- Subagent mi opravil dvě nepřesnosti v textech (správně): „n říkadel na n dětí“ platí jen pro 3–7 dětí (pro osm sedm, protože třetí místo nezasáhne nic); a třetí z osmi je nedosažitelné při obou způsobech ukazování, ne jen po slabikách.
- Subagent hlásil, že mu systém zamítl hromadné ukončení procesů python (správně, že to neprošlo); server ukončil podle PID. Do dalšího zadání jsem dal výslovný zákaz.
- Screenshoty jsem prohlédl sám (desktop, mobil, tmavý režim): hřiště a výběr oběti v pořádku. Vada: velká tabulka vypisuje pracovní poznámky k pramenům a anglické štítky jistoty → do posledního průchodu.
- **Sám jsem do stránky dopsal dvě věci:** (1) proč dvanáct — sloka 8-8-5-5 slabik se 4-4-3-3 dobami má rozdíl vždy 12; (2) co by hlavní tvrzení zvrátilo — ukazování i do pomlk dává Ententýkům 16 ukázání a ve třech dětech pak vypadne první, ne druhý. To je třetí metrika, kterou nepočítám, a hlavní tvrzení na ní neplatí.
- **Rozhodnutí: rozšířit data.** Soubor byl z větší části Erben 1864; subagent F hledal novodobá. Dodal 9 kusů z promaminky.cz. Zařadil jsem jen 5 (Šiška liška pampeliška, En ten tíky dva špendlíky, Ben ben ben, An don dydyón, Aka fuka). Vyřadil jsem 4: „Jup jup“ a „Va va va“ (logopedické říkanky bez vyřazovacího konce), „Čáry máry bič“ (není rozpočítadlo), „Kolo kolo sýra“ (podezření na autorský text bez uvedeného autora). „Angličané z Anglie“ a „Mexiko“ se nenašly ani napodruhé.
- Po přilití: 24 říkadel, Python × JS 802 hodnot, 0 neshod. Čísla se posunula: rozpočítávající vyřadí sám sebe ve 28/144 (19 %, los 20 %); shoda obou metrik 43/216; repertoár pro všechny skupiny 3–8 dětí se zmenšil z pěti říkadel na čtyři (ale opírá se o „An don, dydyón“, které má nejméně jisté znění).
- **Třetí dějství (11:23):** „Plave mýdlo po Vltavě“ je jediné říkadlo, kde nerozhoduje rozpočítávající, ale tázané dítě — řekne barvu a ta se odpočítá. Zadal jsem subagentovi G sekci „Jakou barvu má mýdlo“ (15 barev, slabikování i hláskování, kdo koho může vyřadit a jestli se tázaný zachrání), plus úklid tabulky a přepis čísel na 24 říkadel.
## 11:27 — mýdlo hotovo, korektura, útok na nejslabší místo

- Subagent G dodal sekci o mýdle, úklid tabulky a přepis čísel. Jeho čísla sedí s mým ručním propočtem (hláskování: při 4, 5, 6 dětech všichni; slabikování: nejvýš tři děti). Řetěz jsem spustil znovu sám: 1020 hodnot, 0 neshod; data OK; server neběží.
- Korektura celého textu stránky: doplnil jsem pátý bod o mýdle do „Co vyšlo“, nahradil vymyšlený příklad otevřeného konce („a ty budeš číslo“) skutečným říkadlem ze souboru a k větě o nezávislém výpočtu připsal, že shoda ověřuje aritmetiku, ne data.
- Kontrola designu hlásila „těsný okraj“ u dvou segmentových přepínačů — ponecháno, je to záměr (výplň sahá k rámečku, text má okraj 9 × 14 px).
- **Rozhodnutí: zbylý čas dát do nejslabšího místa** — na co děti doopravdy ukazují. Rešerše (subagent H, `research/pointing.md`): žádný zdroj mezi slabikou a dobou nerozhoduje. České weby: „po slabikách“ (prodeticokoliv.cz) a „při každém slově nebo slabice“ (Pohádkozem); anglická literatura: přízvučné slabiky (Opieovi, z druhé ruky) i „each word“ (Wikipedie, Bolton 1888 — čteno jen zčásti). O ukazování do pomlk nenašel nic.
- **Důsledek:** objevil se třetí doložený způsob — po slovech. Rychlý propočet: Ententýky mají 12 slov (předložka „z“ připojená k „elektriky“), takže ve 2, 3, 4 a 6 dětech vypadne vždy **poslední** dítě. Hlavní tvrzení se tím nezboří, ale změní: výsledek je předem daný při všech třech způsobech, jen po slovech je to jiné místo. S předložkou jako samostatným slovem (13) by ve třech vypadl první.
- 11:30 zadáno subagentovi I: metrika „na každé slovo“ do Pythonu, JS, stránky i porovnání; přepis dotčených textů. Tvrdý limit 12 minut, zálohy stránky a skriptu před úpravou.
## 11:32 — metrika po slovech hotova, závěrečná kontrola

- Subagent I dodal počítání po slovech do Pythonu, JS i stránky. Řetěz jsem spustil znovu sám: **1528 porovnaných hodnot, 0 neshod**; kontrola dat OK.
- Nová čísla: Ententýky 12 slov → ve 2, 3, 4, 6 dětech poslední dítě; Andělíky 11 a Reje reje 16 slov (shoda tří říkadel tedy platí jen pro slabiky a doby); rozpočítávající po slovech vyřadí sám sebe ve 33/144 (23 %); všechny tři způsoby se shodnou u 14 z 216 dvojic; s volbou ze tří způsobů stačí na všechna místa ve skupinách 3–8 tři říkadla a nedosažitelné místo (třetí z osmi) zmizí.
- Subagent tvrdil, že kontrolní skript dat nenašel (je v `data/check_rhymes.py`); spustil jsem ho sám, OK.
- Sám jsem opravil šest formulací na stránce, které se třetí metrikou přestaly platit („při obou způsobech“, „druhý způsob“, „třetí způsob“ u pomlk). „Jedna, dvanda“ má 13 slov, takže past na rozpočítávajícího platí při všech třech způsobech — doplněno.
- Zálohy `docs/index.backup.html` a `analyze.backup.py` po ověření smazány (vznikly v této relaci).
- 11:33 konečný stav stránky jsem otevřel sám v Playwrightu: 24 říkadel, 6 sekcí, tři přepínače, 0 chyb a varování v konzoli, Ententýky po slovech ve 3 dětech → pozice 3. Dočasný server ukončen podle PID, port neposlouchá, dočasná složka prohlížeče smazána.
- **11:36 konec.** Schválené téma je vyčerpané do míry, kterou umím podložit; další krok (změřit, jak děti doopravdy ukazují) nejde udělat od stolu. Zbylý čas nevyplňuji.
- Otevřená slabina z rešerše: Arleo (sekundárně) tvrdí, že počet dob tíhne k sudému číslu / mocnině dvou. V mém značení je 16 dob jen dvakrát; čtyřřádkové říkadlo 4+4+3+3 má ale 16 „taktových míst“ včetně pomlk. Pokud děti ukazují i na pomlky, existuje třetí metrika, kterou nepočítám.

## 11:50 — opravy po připomínkách zadavatele

- Mýdlo: barvy se na stránce vypisují ve 4. pádě („bílou“), výpočet s akuzativem počítal už dřív; nápověda u říkadla v datech též. Příklad slabikování z Wikipedie přepsán ze „ze-le-ná“ na „ze-le-nou“ (odchylka od doslovného znění pramene).
- Podtrhávání: zrušeno trvalé zvýraznění dob; jedna čárka pod textem = jedno ukázání při zvoleném způsobu (slabika / doba / celé slovo). Ententýky: 26 / 14 / 12 čárek, ověřeno v prohlížeči.
- Šipka: kumulativní úhel, točí se vždy ve směru počítání; ověřeno vzorkováním vykresleného úhlu přes přechod poslední → první dítě.
- Práci provedl subagent (fast-worker), ověření v Chromiu já. Python × JS 1528 hodnot, 0 neshod; konzole bez chyb.

## 12:12 — popularizační stránka (/popularizuj)

- Hratelná stránka přejmenována na `docs/hriste.html`; nová `docs/index.html` je výklad s jednou ukázkou (4 říkadla, výpočet v prohlížeči). Podklady zkopírovány do `docs/podklady/`, přidán `docs/.nojekyll`, záhlaví „Domů“ a měřicí kód na obou stránkách.
- Stránku napsal subagent (fast-worker) podle mého zadání; odkazy na Wikipedii jsem předem načetl. Po přečtení jsem upravil 9 formulací: hlavní věta a titulek tvrdily „druhé dítě“ bez výhrady (platí jen pro slabiky a doby), box o dobách zaměňoval dobu a trochej, sekce o autorství přisuzovala psaní stránky hlavnímu modelu.
- Ověřeno v Chromiu (1280 a 390 px): ukázka dává 26 : 3 → č. 2, čárky 26/14/12, šipka se točí dopředu, místní odkazy 200, bez přetoku, konzole bez chyb. Tmavý režim, file:// a jiné prohlížeče neověřeny.
