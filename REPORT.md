# REPORT — „Ententýky nejsou los“

Autonomní experiment, 10. 12. 2026, zahájen 11:04, uzavřen 11:36 (z 60 minut využito 32). Téma schváleno zadavatelem („jo“).

## Co jsem si vybral a proč

Česká dětská rozpočítadla. Vypadají jako los, ale mají pevný počet slabik a dob, takže o tom, kdo vypadne, rozhoduje jen počet dětí a místo, kde se začne. Chtěl jsem to spočítat na skutečných textech a udělat z toho věc, kterou si lze vyzkoušet.

Důvody: každý to zná z dětství, výsledek se dá ověřit na prstech, není to obor se znalci, kteří by zjednodušený model roztrhali, a mezi dosavadními experimenty to není. Před návrhem jsem si ručně ověřil, že signál existuje (Ententýky ve 3, 4 a 6 dětech míří na stejné místo).

## Co vzniklo

| Soubor | Co to je |
|---|---|
| `docs/index.html` | Popularizační stránka pro čtenáře, který u práce nebyl (přidána po skončení experimentu příkazem /popularizuj). |
| `docs/hriste.html` (+ `docs/data.js`) | Hratelná stránka (původně `docs/index.html`). Hřiště s animací rozpočítávání, „Kam si stoupnout“, „Vyberte si oběť“, „Jakou barvu má mýdlo“, velká tabulka, metoda a omezení. |
| `data/rhymes.json` | 24 rozpočítadel rozepsaných na slabiky s vyznačenými dobami, u každého pramen a jistota znění. |
| `analyze.py` → `results/results.md`, `results.json` | Výpočet v Pythonu: kdo vypadne, kdy vypadne rozpočítávající, pokrytí míst, repertoáry, dovětky, mýdlo, Josephus. |
| `docs/selftest.mjs`, `results/compare.py` | Tentýž výpočet nezávisle v JavaScriptu (kód stránky) a porovnání s Pythonem. |
| `research/prior_work.md`, `research/pointing.md` | Rešerše předchozí práce a rešerše toho, na co děti při rozpočítávání ukazují; obojí s rozlišením doloženo / sekundární zdroj / nenalezeno. |
| `screens/` | Screenshoty stránky (desktop, mobil, tmavý režim). |
| `JOURNAL.md` | Průběžná rozhodnutí a změny směru. |

Nic jsem nezveřejnil ani necommitoval.

## Co vyšlo

**Doloženo výpočtem (dvě nezávislé implementace se shodují):**

1. **Ententýky mají jasno předem.** Mají 26 slabik, 14 dob a 12 slov. Ve 2, 3, 4 a 6 dětech vypadne druhé dítě od začátku, ať se ukazuje na každou slabiku, nebo na každou dobu; když se ukazuje na každé slovo, vypadne v těchto skupinách vždy poslední dítě.
2. **Tři říkadla, jeden rozměr.** Stejných 26 slabik a 14 dob má Erbenovo „Andělíky, dva špalíky“ z roku 1864 (předchůdce Ententýků) a „Reje, reje černá svině“. Počtem slov se liší (12, 11, 16), takže shoda platí jen pro slabiky a doby.
3. **Proč dvanáct.** Sloka o řádcích 8-8-5-5 slabik se 4-4-3-3 dobami má rozdíl slabik a dob vždy 12. Každé říkadlo tohoto tvaru se proto ve 2, 3, 4 a 6 dětech chová stejně při obou způsobech ukazování.
4. **Dovětky stačí k výběru oběti.** Ententýky se dvěma doloženými dovětky („Boule byla veliká…“, „En ten ten…“) mají 26, 36, 40 nebo 50 slabik; ve třech dětech tak zasáhnou kterékoli místo.
5. **Past a bezpečí.** „Jedna, dvanda, třinda, čtrnda“ (25 slabik, 13 dob): kdo začne od sebe, vyřadí ve 2, 3, 4 a 6 dětech sám sebe, a to při všech třech způsobech ukazování (má i 13 slov). Naopak říkadla o 23 a 38 slabikách (čtyři v souboru) při 3–8 dětech nikdy nepadnou na první ani poslední místo.
6. **Výběr oběti z repertoáru.** Jen po slabikách je na n dětí potřeba n říkadel (pro 3–7 dětí). Kdo si volí mezi slabikami a dobami, vystačí se čtyřmi říkadly pro všechny skupiny 3–8 dětí, jen třetí dítě z osmi nevyřadí ničím. Kdo si volí ze všech tří způsobů, vystačí se třemi říkadly (Leze ježek, Jedna dvě Honza jde, Ententýky) a zasáhne každé místo; méně nestačí.

7. **U mýdla rozhoduje ten, kdo odpovídá.** „Plave mýdlo po Vltavě“ je jediné říkadlo v souboru, kde výsledek neurčuje rozpočítávající, ale tázané dítě volbou barvy. Z 15 běžných barev (můj výběr): když se barva hláskuje, vyřadí tázaný ve skupině do šesti dětí kohokoli; když se slabikuje, vybírá nejvýš ze tří dětí. Sám sebe vyřadit nemusí nikdy.

**Nulový výsledek:**

8. **Rozpočítadla rozpočítávajícímu nestraní.** Čekal jsem, že by tradice mohla vybrousit délky, které počítajícího šetří. Nevyšlo to: sám sebe vyřadí po slabikách ve 28 ze 144 případů (19 %), po slovech ve 33 ze 144 (23 %); při losu 20 %. Rozdíly jsou v řádu několika případů.

**Z rešerše (ne můj výsledek):**

9. Že rozpočítadlo není los, je známo (anglická Wikipedie, heslo Counting-out game). Podle folkloristiky (Goldstein 1971, Arleo 1991) děti výsledek skutečně ovlivňují dovětky, přeskakováním a volbou říkadla — obě studie znám jen ze sekundárních zdrojů. Český rozbor po slabikách jsem nenašel; to neznamená, že neexistuje. Novost netvrdím.

## Jak moc se tomu dá věřit

- **Slabiky a slova jsou tvrdé, doby měkké.** Počty slabik a slov plynou z textu (slabiky hlídá kontrolní skript; u slov nepočítám neslabičnou předložku zvlášť — s ní by Ententýky měly 13 slov a ve třech dětech by vypadl první). Počty dob jsou můj odhad skandování podle jednoho pravidla (trochej), ne měření dětí. Značkování od subagenta bylo nejednotné a 16 z původních 19 říkadel jsem přeznačil sám; pět později přidaných značkoval subagent podle téhož pravidla a já je jen přehlédl.
- **Nevím, jak děti doopravdy ukazují.** Cílená rešerše nenašla zdroj, který by pro česká rozpočítadla rozhodl mezi slabikou, dobou a slovem: jeden rodičovský web píše „po slabikách“, jiný „při každém slově nebo slabice“, anglická literatura (Opieovi, z druhé ruky) mluví o přízvučných slabikách. Proto stránka počítá všechny tři. Čtvrtý myslitelný způsob, ukazování i do pomlk na konci kratších řádků, nepočítám a doklad pro něj jsem nenašel; Ententýky by při něm měly 16 ukázání a ve třech dětech by vypadl první.
- **Znění má varianty.** U každého říkadla je pramen; 15 má znění doslova z pramene, zbytek je běžná nebo nejistá varianta. Erbenovy texty jsou z Wikizdrojů a ve dvou jsem opravil zjevné chyby přepisu.
- **Soubor není reprezentativní.** 11 z 24 kusů je z Erbena 1864, novodobá jsou skoro všechna ze dvou webů pro rodiče (promaminky.cz, rodinaaja.cz). „Angličané z Anglie“ a „My jsme žáci z Mexika“ z mé úvodní sondy se na webu nepodařilo doložit, takže v datech nejsou.
- **Výpočet:** Python a JavaScript se shodují ve všech 1528 porovnávaných hodnotách (`python results/compare.py`). To ověřuje aritmetiku, ne vstupní data.
- **Stránka:** prošla v Playwrightu (Chromium, přes lokální server) bez chyb v konzoli a bez vodorovného přetoku na 390 px; screenshoty jsem viděl. Jiný prohlížeč a otevření přímo z `file://` nikdo nezkoušel (data se načítají přes `<script src>`, takže by to fungovat mělo). Konečný stav jsem v 11:33 otevřel sám: 24 říkadel načteno, tři způsoby ukazování, 0 chyb a varování v konzoli, Ententýky po slovech ve třech dětech → třetí dítě.

## Co nefungovalo

- Subagentovo značkování dob nebylo použitelné bez zásahu (viz výše).
- Hypotéza o zvýhodnění rozpočítávajícího nevyšla.
- Úvodní formulace „Ententýky vždy vyřadí druhé dítě“ neobstála v původní podobě: platí pro slabiky a doby, po slovech vypadne poslední. Na třetí způsob ukazování mě přivedla až cílená rešerše ke konci práce.
- Dvě říkadla, na kterých jsem stavěl úvodní sondu, se nepodařilo doložit.
- Časy v deníku jsem zpočátku psal odhadem a byly špatně; opravil jsem je podle hodin.
- Velká tabulka na stránce nejdřív vypisovala pracovní poznámky k pramenům; uklizeno v posledním průchodu.

## Čemu bych se věnoval další hodinu

1. **Změřit, jak děti doopravdy ukazují.** Je to jediná věc, na které hlavní tvrzení stojí a padá. Stačilo by pár videí nebo jedna školní družina.
2. **Varianty znění vedle sebe**: totéž říkadlo ve dvou třech zněních a co která slabika navíc udělá s výsledkem.
3. **Větší a vyváženější soubor**: Plicka–Volf, Bartoš, regionální sbírky; dohledat „Angličany“ a „Mexiko“ v tištěném prameni.
4. **Primární zdroje**: Goldstein 1971 a Arleo 1997 přečíst, ne citovat z druhé ruky.
