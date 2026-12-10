# Rozpočítadla: kdo vypadne

Zdroj dat: `data\rhymes.json`, počet říkadel: 24. Model: n dětí v kruhu, první ukázání na pozici 1; délka k = počet slabik (S), dob (B) nebo slov (W); vypadne pozice ((k-1) mod n)+1.

## a) Přehled říkadel

| id | název | S | B | W | S%2 | S%3 | S%4 | S%5 | S%6 | S%7 | S%8 | S%9 | S%10 | B%2 | B%3 | B%4 | B%5 | B%6 | B%7 | B%8 | B%9 | B%10 | W%2 | W%3 | W%4 | W%5 | W%6 | W%7 | W%8 | W%9 | W%10 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ententyky | Ententýky, dva špalíky | 26 | 14 | 12 | 0 | 2 | 2 | 1 | 2 | 5 | 2 | 8 | 6 | 0 | 2 | 2 | 4 | 2 | 0 | 6 | 5 | 4 | 0 | 0 | 0 | 2 | 0 | 5 | 4 | 3 | 2 |
| enyky-benyky | Enyky beniky kliky bé | 29 | 15 | 14 | 1 | 2 | 1 | 4 | 5 | 1 | 5 | 2 | 9 | 1 | 0 | 3 | 0 | 3 | 1 | 7 | 6 | 5 | 0 | 2 | 2 | 4 | 2 | 0 | 6 | 5 | 4 |
| jedna-dve-honza-jde | Jedna, dvě, Honza jde | 40 | 25 | 27 | 0 | 1 | 0 | 0 | 4 | 5 | 0 | 4 | 0 | 1 | 1 | 1 | 0 | 1 | 4 | 1 | 7 | 5 | 1 | 0 | 3 | 2 | 3 | 6 | 3 | 0 | 7 |
| cos-to-janku | Jedna dva tři čtyři pět, cos to Janku cos to sněd | 55 | 30 | 31 | 1 | 1 | 3 | 0 | 1 | 6 | 7 | 1 | 5 | 0 | 0 | 2 | 0 | 0 | 2 | 6 | 3 | 0 | 1 | 1 | 3 | 1 | 1 | 3 | 7 | 4 | 1 |
| ene-bene-rexa | Ene bene rexa | 33 | 17 | 21 | 1 | 0 | 1 | 3 | 3 | 5 | 1 | 6 | 3 | 1 | 2 | 1 | 2 | 5 | 3 | 1 | 8 | 7 | 1 | 0 | 1 | 1 | 3 | 0 | 5 | 3 | 1 |
| en-ten-tyny | En, ten, týny | 42 | 22 | 28 | 0 | 0 | 2 | 2 | 0 | 0 | 2 | 6 | 2 | 0 | 1 | 2 | 2 | 4 | 1 | 6 | 4 | 2 | 0 | 1 | 0 | 3 | 4 | 0 | 4 | 1 | 8 |
| petrklic | U potoka roste kvítí | 30 | 16 | 17 | 0 | 0 | 2 | 0 | 0 | 2 | 6 | 3 | 0 | 0 | 1 | 0 | 1 | 4 | 2 | 0 | 7 | 6 | 1 | 2 | 1 | 2 | 5 | 3 | 1 | 8 | 7 |
| plave-mydlo | Plave mýdlo po Vltavě | 15 | 8 | 8 | 1 | 0 | 3 | 0 | 3 | 1 | 7 | 6 | 5 | 0 | 2 | 0 | 3 | 2 | 1 | 0 | 8 | 8 | 0 | 2 | 0 | 3 | 2 | 1 | 0 | 8 | 8 |
| jeden-dva-tri-bratri | Jeden, dva, tři — my jsme bratři | 36 | 21 | 25 | 0 | 0 | 0 | 1 | 0 | 1 | 4 | 0 | 6 | 1 | 0 | 1 | 1 | 3 | 0 | 5 | 3 | 1 | 1 | 1 | 1 | 0 | 1 | 4 | 1 | 7 | 5 |
| co-s-to-jed | Jeden, dva, tři, čtyry, pět — Co's to jed? | 29 | 15 | 17 | 1 | 2 | 1 | 4 | 5 | 1 | 5 | 2 | 9 | 1 | 0 | 3 | 0 | 3 | 1 | 7 | 6 | 5 | 1 | 2 | 1 | 2 | 5 | 3 | 1 | 8 | 7 |
| kominik | Jeden, dva, tři, čtyry, pět, šest — kominík měl hezkou dceru | 28 | 16 | 17 | 0 | 1 | 0 | 3 | 4 | 0 | 4 | 1 | 8 | 0 | 1 | 0 | 1 | 4 | 2 | 0 | 7 | 6 | 1 | 2 | 1 | 2 | 5 | 3 | 1 | 8 | 7 |
| jedna-dvanda | Jedna, dvanda, třinda, čtrnda | 25 | 13 | 13 | 1 | 1 | 1 | 0 | 1 | 4 | 1 | 7 | 5 | 1 | 1 | 1 | 3 | 1 | 6 | 5 | 4 | 3 | 1 | 1 | 1 | 3 | 1 | 6 | 5 | 4 | 3 |
| unus-duo-tres | Unus, duo, tres | 23 | 13 | 15 | 1 | 2 | 3 | 3 | 5 | 2 | 7 | 5 | 3 | 1 | 1 | 1 | 3 | 1 | 6 | 5 | 4 | 3 | 1 | 0 | 3 | 0 | 3 | 1 | 7 | 6 | 5 |
| andeliky | Andělíky, dva špalíky | 26 | 14 | 11 | 0 | 2 | 2 | 1 | 2 | 5 | 2 | 8 | 6 | 0 | 2 | 2 | 4 | 2 | 0 | 6 | 5 | 4 | 1 | 2 | 3 | 1 | 5 | 4 | 3 | 2 | 1 |
| hraly-dudy | Hrály dudy u pobudy | 37 | 20 | 23 | 1 | 1 | 1 | 2 | 1 | 2 | 5 | 1 | 7 | 0 | 2 | 0 | 0 | 2 | 6 | 4 | 2 | 0 | 1 | 2 | 3 | 3 | 5 | 2 | 7 | 5 | 3 |
| reje-reje | Reje, reje černá svině | 26 | 14 | 16 | 0 | 2 | 2 | 1 | 2 | 5 | 2 | 8 | 6 | 0 | 2 | 2 | 4 | 2 | 0 | 6 | 5 | 4 | 0 | 1 | 0 | 1 | 4 | 2 | 0 | 7 | 6 |
| stoji-buk | Stojí buk prostřed luk | 38 | 21 | 21 | 0 | 2 | 2 | 3 | 2 | 3 | 6 | 2 | 8 | 1 | 0 | 1 | 1 | 3 | 0 | 5 | 3 | 1 | 1 | 0 | 1 | 1 | 3 | 0 | 5 | 3 | 1 |
| rak-leze | Rak leze z díry | 34 | 15 | 14 | 0 | 1 | 2 | 4 | 4 | 6 | 2 | 7 | 4 | 1 | 0 | 3 | 0 | 3 | 1 | 7 | 6 | 5 | 0 | 2 | 2 | 4 | 2 | 0 | 6 | 5 | 4 |
| leze-jezek | Leze ježek podlé meze | 45 | 22 | 23 | 1 | 0 | 1 | 0 | 3 | 3 | 5 | 0 | 5 | 0 | 1 | 2 | 2 | 4 | 1 | 6 | 4 | 2 | 1 | 2 | 3 | 3 | 5 | 2 | 7 | 5 | 3 |
| liska-siska-pampeliska | Šiška, liška, pampeliška | 26 | 15 | 13 | 0 | 2 | 2 | 1 | 2 | 5 | 2 | 8 | 6 | 1 | 0 | 3 | 0 | 3 | 1 | 7 | 6 | 5 | 1 | 1 | 1 | 3 | 1 | 6 | 5 | 4 | 3 |
| en-ten-tiky | En ten tíky, dva špendlíky | 38 | 21 | 23 | 0 | 2 | 2 | 3 | 2 | 3 | 6 | 2 | 8 | 1 | 0 | 1 | 1 | 3 | 0 | 5 | 3 | 1 | 1 | 2 | 3 | 3 | 5 | 2 | 7 | 5 | 3 |
| ben-ben-ben | Ben, ben, ben | 15 | 10 | 10 | 1 | 0 | 3 | 0 | 3 | 1 | 7 | 6 | 5 | 0 | 1 | 2 | 0 | 4 | 3 | 2 | 1 | 0 | 0 | 1 | 2 | 0 | 4 | 3 | 2 | 1 | 0 |
| an-don-dydyon | An don, dydyón | 23 | 12 | 11 | 1 | 2 | 3 | 3 | 5 | 2 | 7 | 5 | 3 | 0 | 0 | 0 | 2 | 0 | 5 | 4 | 3 | 2 | 1 | 2 | 3 | 1 | 5 | 4 | 3 | 2 | 1 |
| aka-fuka | Aka fuka | 28 | 15 | 16 | 0 | 1 | 0 | 3 | 4 | 0 | 4 | 1 | 8 | 1 | 0 | 3 | 0 | 3 | 1 | 7 | 6 | 5 | 0 | 1 | 0 | 1 | 4 | 2 | 0 | 7 | 6 |

## b) Která pozice vypadne

### Metrika: slabiky

| říkadlo | k | n=2 | n=3 | n=4 | n=5 | n=6 | n=7 | n=8 | n=9 | n=10 |
|---|---|---|---|---|---|---|---|---|---|---|
| Ententýky, dva špalíky | 26 | 2 | 2 | 2 | 1 | 2 | 5 | 2 | 8 | 6 |
| Enyky beniky kliky bé | 29 | 1 | 2 | 1 | 4 | 5 | 1 | 5 | 2 | 9 |
| Jedna, dvě, Honza jde | 40 | 2 | 1 | 4 | 5 | 4 | 5 | 8 | 4 | 10 |
| Jedna dva tři čtyři pět, cos to Janku cos to sněd | 55 | 1 | 1 | 3 | 5 | 1 | 6 | 7 | 1 | 5 |
| Ene bene rexa | 33 | 1 | 3 | 1 | 3 | 3 | 5 | 1 | 6 | 3 |
| En, ten, týny | 42 | 2 | 3 | 2 | 2 | 6 | 7 | 2 | 6 | 2 |
| U potoka roste kvítí | 30 | 2 | 3 | 2 | 5 | 6 | 2 | 6 | 3 | 10 |
| Plave mýdlo po Vltavě | 15 | 1 | 3 | 3 | 5 | 3 | 1 | 7 | 6 | 5 |
| Jeden, dva, tři — my jsme bratři | 36 | 2 | 3 | 4 | 1 | 6 | 1 | 4 | 9 | 6 |
| Jeden, dva, tři, čtyry, pět — Co's to jed? | 29 | 1 | 2 | 1 | 4 | 5 | 1 | 5 | 2 | 9 |
| Jeden, dva, tři, čtyry, pět, šest — kominík měl hezkou dceru | 28 | 2 | 1 | 4 | 3 | 4 | 7 | 4 | 1 | 8 |
| Jedna, dvanda, třinda, čtrnda | 25 | 1 | 1 | 1 | 5 | 1 | 4 | 1 | 7 | 5 |
| Unus, duo, tres | 23 | 1 | 2 | 3 | 3 | 5 | 2 | 7 | 5 | 3 |
| Andělíky, dva špalíky | 26 | 2 | 2 | 2 | 1 | 2 | 5 | 2 | 8 | 6 |
| Hrály dudy u pobudy | 37 | 1 | 1 | 1 | 2 | 1 | 2 | 5 | 1 | 7 |
| Reje, reje černá svině | 26 | 2 | 2 | 2 | 1 | 2 | 5 | 2 | 8 | 6 |
| Stojí buk prostřed luk | 38 | 2 | 2 | 2 | 3 | 2 | 3 | 6 | 2 | 8 |
| Rak leze z díry | 34 | 2 | 1 | 2 | 4 | 4 | 6 | 2 | 7 | 4 |
| Leze ježek podlé meze | 45 | 1 | 3 | 1 | 5 | 3 | 3 | 5 | 9 | 5 |
| Šiška, liška, pampeliška | 26 | 2 | 2 | 2 | 1 | 2 | 5 | 2 | 8 | 6 |
| En ten tíky, dva špendlíky | 38 | 2 | 2 | 2 | 3 | 2 | 3 | 6 | 2 | 8 |
| Ben, ben, ben | 15 | 1 | 3 | 3 | 5 | 3 | 1 | 7 | 6 | 5 |
| An don, dydyón | 23 | 1 | 2 | 3 | 3 | 5 | 2 | 7 | 5 | 3 |
| Aka fuka | 28 | 2 | 1 | 4 | 3 | 4 | 7 | 4 | 1 | 8 |

### Metrika: doby

| říkadlo | k | n=2 | n=3 | n=4 | n=5 | n=6 | n=7 | n=8 | n=9 | n=10 |
|---|---|---|---|---|---|---|---|---|---|---|
| Ententýky, dva špalíky | 14 | 2 | 2 | 2 | 4 | 2 | 7 | 6 | 5 | 4 |
| Enyky beniky kliky bé | 15 | 1 | 3 | 3 | 5 | 3 | 1 | 7 | 6 | 5 |
| Jedna, dvě, Honza jde | 25 | 1 | 1 | 1 | 5 | 1 | 4 | 1 | 7 | 5 |
| Jedna dva tři čtyři pět, cos to Janku cos to sněd | 30 | 2 | 3 | 2 | 5 | 6 | 2 | 6 | 3 | 10 |
| Ene bene rexa | 17 | 1 | 2 | 1 | 2 | 5 | 3 | 1 | 8 | 7 |
| En, ten, týny | 22 | 2 | 1 | 2 | 2 | 4 | 1 | 6 | 4 | 2 |
| U potoka roste kvítí | 16 | 2 | 1 | 4 | 1 | 4 | 2 | 8 | 7 | 6 |
| Plave mýdlo po Vltavě | 8 | 2 | 2 | 4 | 3 | 2 | 1 | 8 | 8 | 8 |
| Jeden, dva, tři — my jsme bratři | 21 | 1 | 3 | 1 | 1 | 3 | 7 | 5 | 3 | 1 |
| Jeden, dva, tři, čtyry, pět — Co's to jed? | 15 | 1 | 3 | 3 | 5 | 3 | 1 | 7 | 6 | 5 |
| Jeden, dva, tři, čtyry, pět, šest — kominík měl hezkou dceru | 16 | 2 | 1 | 4 | 1 | 4 | 2 | 8 | 7 | 6 |
| Jedna, dvanda, třinda, čtrnda | 13 | 1 | 1 | 1 | 3 | 1 | 6 | 5 | 4 | 3 |
| Unus, duo, tres | 13 | 1 | 1 | 1 | 3 | 1 | 6 | 5 | 4 | 3 |
| Andělíky, dva špalíky | 14 | 2 | 2 | 2 | 4 | 2 | 7 | 6 | 5 | 4 |
| Hrály dudy u pobudy | 20 | 2 | 2 | 4 | 5 | 2 | 6 | 4 | 2 | 10 |
| Reje, reje černá svině | 14 | 2 | 2 | 2 | 4 | 2 | 7 | 6 | 5 | 4 |
| Stojí buk prostřed luk | 21 | 1 | 3 | 1 | 1 | 3 | 7 | 5 | 3 | 1 |
| Rak leze z díry | 15 | 1 | 3 | 3 | 5 | 3 | 1 | 7 | 6 | 5 |
| Leze ježek podlé meze | 22 | 2 | 1 | 2 | 2 | 4 | 1 | 6 | 4 | 2 |
| Šiška, liška, pampeliška | 15 | 1 | 3 | 3 | 5 | 3 | 1 | 7 | 6 | 5 |
| En ten tíky, dva špendlíky | 21 | 1 | 3 | 1 | 1 | 3 | 7 | 5 | 3 | 1 |
| Ben, ben, ben | 10 | 2 | 1 | 2 | 5 | 4 | 3 | 2 | 1 | 10 |
| An don, dydyón | 12 | 2 | 3 | 4 | 2 | 6 | 5 | 4 | 3 | 2 |
| Aka fuka | 15 | 1 | 3 | 3 | 5 | 3 | 1 | 7 | 6 | 5 |

### Metrika: slova

| říkadlo | k | n=2 | n=3 | n=4 | n=5 | n=6 | n=7 | n=8 | n=9 | n=10 |
|---|---|---|---|---|---|---|---|---|---|---|
| Ententýky, dva špalíky | 12 | 2 | 3 | 4 | 2 | 6 | 5 | 4 | 3 | 2 |
| Enyky beniky kliky bé | 14 | 2 | 2 | 2 | 4 | 2 | 7 | 6 | 5 | 4 |
| Jedna, dvě, Honza jde | 27 | 1 | 3 | 3 | 2 | 3 | 6 | 3 | 9 | 7 |
| Jedna dva tři čtyři pět, cos to Janku cos to sněd | 31 | 1 | 1 | 3 | 1 | 1 | 3 | 7 | 4 | 1 |
| Ene bene rexa | 21 | 1 | 3 | 1 | 1 | 3 | 7 | 5 | 3 | 1 |
| En, ten, týny | 28 | 2 | 1 | 4 | 3 | 4 | 7 | 4 | 1 | 8 |
| U potoka roste kvítí | 17 | 1 | 2 | 1 | 2 | 5 | 3 | 1 | 8 | 7 |
| Plave mýdlo po Vltavě | 8 | 2 | 2 | 4 | 3 | 2 | 1 | 8 | 8 | 8 |
| Jeden, dva, tři — my jsme bratři | 25 | 1 | 1 | 1 | 5 | 1 | 4 | 1 | 7 | 5 |
| Jeden, dva, tři, čtyry, pět — Co's to jed? | 17 | 1 | 2 | 1 | 2 | 5 | 3 | 1 | 8 | 7 |
| Jeden, dva, tři, čtyry, pět, šest — kominík měl hezkou dceru | 17 | 1 | 2 | 1 | 2 | 5 | 3 | 1 | 8 | 7 |
| Jedna, dvanda, třinda, čtrnda | 13 | 1 | 1 | 1 | 3 | 1 | 6 | 5 | 4 | 3 |
| Unus, duo, tres | 15 | 1 | 3 | 3 | 5 | 3 | 1 | 7 | 6 | 5 |
| Andělíky, dva špalíky | 11 | 1 | 2 | 3 | 1 | 5 | 4 | 3 | 2 | 1 |
| Hrály dudy u pobudy | 23 | 1 | 2 | 3 | 3 | 5 | 2 | 7 | 5 | 3 |
| Reje, reje černá svině | 16 | 2 | 1 | 4 | 1 | 4 | 2 | 8 | 7 | 6 |
| Stojí buk prostřed luk | 21 | 1 | 3 | 1 | 1 | 3 | 7 | 5 | 3 | 1 |
| Rak leze z díry | 14 | 2 | 2 | 2 | 4 | 2 | 7 | 6 | 5 | 4 |
| Leze ježek podlé meze | 23 | 1 | 2 | 3 | 3 | 5 | 2 | 7 | 5 | 3 |
| Šiška, liška, pampeliška | 13 | 1 | 1 | 1 | 3 | 1 | 6 | 5 | 4 | 3 |
| En ten tíky, dva špendlíky | 23 | 1 | 2 | 3 | 3 | 5 | 2 | 7 | 5 | 3 |
| Ben, ben, ben | 10 | 2 | 1 | 2 | 5 | 4 | 3 | 2 | 1 | 10 |
| An don, dydyón | 11 | 1 | 2 | 3 | 1 | 5 | 4 | 3 | 2 | 1 |
| Aka fuka | 16 | 2 | 1 | 4 | 1 | 4 | 2 | 8 | 7 | 6 |

## c) Robustní případy (slabiky i doby ukážou na stejnou pozici, (S−B) dělitelné n)

| říkadlo | n | S | B | pozice |
|---|---|---|---|---|
| Ententýky, dva špalíky | 2 | 26 | 14 | 2 |
| Ententýky, dva špalíky | 3 | 26 | 14 | 2 |
| Ententýky, dva špalíky | 4 | 26 | 14 | 2 |
| Ententýky, dva špalíky | 6 | 26 | 14 | 2 |
| Enyky beniky kliky bé | 2 | 29 | 15 | 1 |
| Enyky beniky kliky bé | 7 | 29 | 15 | 1 |
| Jedna, dvě, Honza jde | 3 | 40 | 25 | 1 |
| Jedna, dvě, Honza jde | 5 | 40 | 25 | 5 |
| Jedna dva tři čtyři pět, cos to Janku cos to sněd | 5 | 55 | 30 | 5 |
| Ene bene rexa | 2 | 33 | 17 | 1 |
| Ene bene rexa | 4 | 33 | 17 | 1 |
| Ene bene rexa | 8 | 33 | 17 | 1 |
| En, ten, týny | 2 | 42 | 22 | 2 |
| En, ten, týny | 4 | 42 | 22 | 2 |
| En, ten, týny | 5 | 42 | 22 | 2 |
| En, ten, týny | 10 | 42 | 22 | 2 |
| U potoka roste kvítí | 2 | 30 | 16 | 2 |
| U potoka roste kvítí | 7 | 30 | 16 | 2 |
| Plave mýdlo po Vltavě | 7 | 15 | 8 | 1 |
| Jeden, dva, tři — my jsme bratři | 3 | 36 | 21 | 3 |
| Jeden, dva, tři — my jsme bratři | 5 | 36 | 21 | 1 |
| Jeden, dva, tři, čtyry, pět — Co's to jed? | 2 | 29 | 15 | 1 |
| Jeden, dva, tři, čtyry, pět — Co's to jed? | 7 | 29 | 15 | 1 |
| Jeden, dva, tři, čtyry, pět, šest — kominík měl hezkou dceru | 2 | 28 | 16 | 2 |
| Jeden, dva, tři, čtyry, pět, šest — kominík měl hezkou dceru | 3 | 28 | 16 | 1 |
| Jeden, dva, tři, čtyry, pět, šest — kominík měl hezkou dceru | 4 | 28 | 16 | 4 |
| Jeden, dva, tři, čtyry, pět, šest — kominík měl hezkou dceru | 6 | 28 | 16 | 4 |
| Jedna, dvanda, třinda, čtrnda | 2 | 25 | 13 | 1 |
| Jedna, dvanda, třinda, čtrnda | 3 | 25 | 13 | 1 |
| Jedna, dvanda, třinda, čtrnda | 4 | 25 | 13 | 1 |
| Jedna, dvanda, třinda, čtrnda | 6 | 25 | 13 | 1 |
| Unus, duo, tres | 2 | 23 | 13 | 1 |
| Unus, duo, tres | 5 | 23 | 13 | 3 |
| Unus, duo, tres | 10 | 23 | 13 | 3 |
| Andělíky, dva špalíky | 2 | 26 | 14 | 2 |
| Andělíky, dva špalíky | 3 | 26 | 14 | 2 |
| Andělíky, dva špalíky | 4 | 26 | 14 | 2 |
| Andělíky, dva špalíky | 6 | 26 | 14 | 2 |
| Reje, reje černá svině | 2 | 26 | 14 | 2 |
| Reje, reje černá svině | 3 | 26 | 14 | 2 |
| Reje, reje černá svině | 4 | 26 | 14 | 2 |
| Reje, reje černá svině | 6 | 26 | 14 | 2 |
| Ben, ben, ben | 5 | 15 | 10 | 5 |

Celkem 43 dvojic (říkadlo, n) z 216.

## c2) Robustní případy ve všech třech metrikách (slabiky, doby i slova ukážou na stejnou pozici)

| říkadlo | n | S | B | W | pozice |
|---|---|---|---|---|---|
| Ententýky, dva špalíky | 2 | 26 | 14 | 12 | 2 |
| Ene bene rexa | 2 | 33 | 17 | 21 | 1 |
| Ene bene rexa | 4 | 33 | 17 | 21 | 1 |
| En, ten, týny | 2 | 42 | 22 | 28 | 2 |
| Plave mýdlo po Vltavě | 7 | 15 | 8 | 8 | 1 |
| Jeden, dva, tři, čtyry, pět — Co's to jed? | 2 | 29 | 15 | 17 | 1 |
| Jedna, dvanda, třinda, čtrnda | 2 | 25 | 13 | 13 | 1 |
| Jedna, dvanda, třinda, čtrnda | 3 | 25 | 13 | 13 | 1 |
| Jedna, dvanda, třinda, čtrnda | 4 | 25 | 13 | 13 | 1 |
| Jedna, dvanda, třinda, čtrnda | 6 | 25 | 13 | 13 | 1 |
| Unus, duo, tres | 2 | 23 | 13 | 15 | 1 |
| Andělíky, dva špalíky | 3 | 26 | 14 | 11 | 2 |
| Reje, reje černá svině | 2 | 26 | 14 | 16 | 2 |
| Ben, ben, ben | 5 | 15 | 10 | 10 | 5 |

Celkem 14 dvojic (říkadlo, n) z 216 shodných ve všech třech metrikách (ze 43 shodných ve slabikách a dobách).

## d) Kdy rozpočítávající vyřadí sám sebe

### Metrika: slabiky

Hodnoty n (2..10), při nichž vypadne rozpočítávající.

| říkadlo | od sebe (poz. 1) | od souseda (poz. n) |
|---|---|---|
| Ententýky, dva špalíky | 5 | 2 |
| Enyky beniky kliky bé | 2, 4, 7 | - |
| Jedna, dvě, Honza jde | 3 | 2, 4, 5, 8, 10 |
| Jedna dva tři čtyři pět, cos to Janku cos to sněd | 2, 3, 6, 9 | 5 |
| Ene bene rexa | 2, 4, 8 | 3 |
| En, ten, týny | - | 2, 3, 6, 7 |
| U potoka roste kvítí | - | 2, 3, 5, 6, 10 |
| Plave mýdlo po Vltavě | 2, 7 | 3, 5 |
| Jeden, dva, tři — my jsme bratři | 5, 7 | 2, 3, 4, 6, 9 |
| Jeden, dva, tři, čtyry, pět — Co's to jed? | 2, 4, 7 | - |
| Jeden, dva, tři, čtyry, pět, šest — kominík měl hezkou dceru | 3, 9 | 2, 4, 7 |
| Jedna, dvanda, třinda, čtrnda | 2, 3, 4, 6, 8 | 5 |
| Unus, duo, tres | 2 | - |
| Andělíky, dva špalíky | 5 | 2 |
| Hrály dudy u pobudy | 2, 3, 4, 6, 9 | - |
| Reje, reje černá svině | 5 | 2 |
| Stojí buk prostřed luk | - | 2 |
| Rak leze z díry | 3 | 2 |
| Leze ježek podlé meze | 2, 4 | 3, 5, 9 |
| Šiška, liška, pampeliška | 5 | 2 |
| En ten tíky, dva špendlíky | - | 2 |
| Ben, ben, ben | 2, 7 | 3, 5 |
| An don, dydyón | 2 | - |
| Aka fuka | 3, 9 | 2, 4, 7 |

### Metrika: doby

Hodnoty n (2..10), při nichž vypadne rozpočítávající.

| říkadlo | od sebe (poz. 1) | od souseda (poz. n) |
|---|---|---|
| Ententýky, dva špalíky | - | 2, 7 |
| Enyky beniky kliky bé | 2, 7 | 3, 5 |
| Jedna, dvě, Honza jde | 2, 3, 4, 6, 8 | 5 |
| Jedna dva tři čtyři pět, cos to Janku cos to sněd | - | 2, 3, 5, 6, 10 |
| Ene bene rexa | 2, 4, 8 | - |
| En, ten, týny | 3, 7 | 2 |
| U potoka roste kvítí | 3, 5 | 2, 4, 8 |
| Plave mýdlo po Vltavě | 7 | 2, 4, 8 |
| Jeden, dva, tři — my jsme bratři | 2, 4, 5, 10 | 3, 7 |
| Jeden, dva, tři, čtyry, pět — Co's to jed? | 2, 7 | 3, 5 |
| Jeden, dva, tři, čtyry, pět, šest — kominík měl hezkou dceru | 3, 5 | 2, 4, 8 |
| Jedna, dvanda, třinda, čtrnda | 2, 3, 4, 6 | - |
| Unus, duo, tres | 2, 3, 4, 6 | - |
| Andělíky, dva špalíky | - | 2, 7 |
| Hrály dudy u pobudy | - | 2, 4, 5, 10 |
| Reje, reje černá svině | - | 2, 7 |
| Stojí buk prostřed luk | 2, 4, 5, 10 | 3, 7 |
| Rak leze z díry | 2, 7 | 3, 5 |
| Leze ježek podlé meze | 3, 7 | 2 |
| Šiška, liška, pampeliška | 2, 7 | 3, 5 |
| En ten tíky, dva špendlíky | 2, 4, 5, 10 | 3, 7 |
| Ben, ben, ben | 3, 9 | 2, 5, 10 |
| An don, dydyón | - | 2, 3, 4, 6 |
| Aka fuka | 2, 7 | 3, 5 |

### Metrika: slova

Hodnoty n (2..10), při nichž vypadne rozpočítávající.

| říkadlo | od sebe (poz. 1) | od souseda (poz. n) |
|---|---|---|
| Ententýky, dva špalíky | - | 2, 3, 4, 6 |
| Enyky beniky kliky bé | - | 2, 7 |
| Jedna, dvě, Honza jde | 2 | 3, 9 |
| Jedna dva tři čtyři pět, cos to Janku cos to sněd | 2, 3, 5, 6, 10 | - |
| Ene bene rexa | 2, 4, 5, 10 | 3, 7 |
| En, ten, týny | 3, 9 | 2, 4, 7 |
| U potoka roste kvítí | 2, 4, 8 | - |
| Plave mýdlo po Vltavě | 7 | 2, 4, 8 |
| Jeden, dva, tři — my jsme bratři | 2, 3, 4, 6, 8 | 5 |
| Jeden, dva, tři, čtyry, pět — Co's to jed? | 2, 4, 8 | - |
| Jeden, dva, tři, čtyry, pět, šest — kominík měl hezkou dceru | 2, 4, 8 | - |
| Jedna, dvanda, třinda, čtrnda | 2, 3, 4, 6 | - |
| Unus, duo, tres | 2, 7 | 3, 5 |
| Andělíky, dva špalíky | 2, 5, 10 | - |
| Hrály dudy u pobudy | 2 | - |
| Reje, reje černá svině | 3, 5 | 2, 4, 8 |
| Stojí buk prostřed luk | 2, 4, 5, 10 | 3, 7 |
| Rak leze z díry | - | 2, 7 |
| Leze ježek podlé meze | 2 | - |
| Šiška, liška, pampeliška | 2, 3, 4, 6 | - |
| En ten tíky, dva špendlíky | 2 | - |
| Ben, ben, ben | 3, 9 | 2, 5, 10 |
| An don, dydyón | 2, 5, 10 | - |
| Aka fuka | 3, 5 | 2, 4, 8 |

### Souhrn (říkadlo × n=3..8)

Očekávání při náhodě: průměr 1/n přes n=3..8 = 0.203.

| metrika | varianta | zásahů | případů | podíl | očekáváno |
|---|---|---|---|---|---|
| slabiky | od sebe | 28 | 144 | 0.194 | 0.203 |
| slabiky | od souseda | 25 | 144 | 0.174 | 0.203 |
| doby | od sebe | 33 | 144 | 0.229 | 0.203 |
| doby | od souseda | 35 | 144 | 0.243 | 0.203 |
| slova | od sebe | 33 | 144 | 0.229 | 0.203 |
| slova | od souseda | 22 | 144 | 0.153 | 0.203 |

## e) Pokrytí pozic

Dosažitelné pozice = aspoň jedním říkadlem ze souboru. Min. počet = nejmenší množina říkadel, která zasáhne všechny dosažitelné pozice (přesné řešení). Varianta „volba“: říkadlo nabízí délky (S i B; SBW: S, B i W).

### slabiky

| n | dosažitelné | nedosažitelné | min. počet říkadel | příklad množiny |
|---|---|---|---|---|
| 2 | 1, 2 | - | 2 | Enyky beniky kliky bé, Ententýky, dva špalíky |
| 3 | 1, 2, 3 | - | 3 | Jedna, dvě, Honza jde, Ententýky, dva špalíky, Ene bene rexa |
| 4 | 1, 2, 3, 4 | - | 4 | Enyky beniky kliky bé, Ententýky, dva špalíky, Jedna dva tři čtyři pět, cos to Janku cos to sněd, Jedna, dvě, Honza jde |
| 5 | 1, 2, 3, 4, 5 | - | 5 | Ententýky, dva špalíky, En, ten, týny, Ene bene rexa, Enyky beniky kliky bé, Jedna, dvě, Honza jde |
| 6 | 1, 2, 3, 4, 5, 6 | - | 6 | Jedna dva tři čtyři pět, cos to Janku cos to sněd, Ententýky, dva špalíky, Ene bene rexa, Jedna, dvě, Honza jde, Enyky beniky kliky bé, En, ten, týny |
| 7 | 1, 2, 3, 4, 5, 6, 7 | - | 7 | Enyky beniky kliky bé, U potoka roste kvítí, Stojí buk prostřed luk, Jedna, dvanda, třinda, čtrnda, Ententýky, dva špalíky, Jedna dva tři čtyři pět, cos to Janku cos to sněd, En, ten, týny |
| 8 | 1, 2, 4, 5, 6, 7, 8 | 3 | 7 | Ene bene rexa, Ententýky, dva špalíky, Jeden, dva, tři — my jsme bratři, Enyky beniky kliky bé, U potoka roste kvítí, Jedna dva tři čtyři pět, cos to Janku cos to sněd, Jedna, dvě, Honza jde |
| 9 | 1, 2, 3, 4, 5, 6, 7, 8, 9 | - | 9 | Jedna dva tři čtyři pět, cos to Janku cos to sněd, Enyky beniky kliky bé, U potoka roste kvítí, Jedna, dvě, Honza jde, Unus, duo, tres, Ene bene rexa, Jedna, dvanda, třinda, čtrnda, Ententýky, dva špalíky, Jeden, dva, tři — my jsme bratři |
| 10 | 2, 3, 4, 5, 6, 7, 8, 9, 10 | 1 | 9 | En, ten, týny, Ene bene rexa, Rak leze z díry, Jedna dva tři čtyři pět, cos to Janku cos to sněd, Ententýky, dva špalíky, Hrály dudy u pobudy, Jeden, dva, tři, čtyry, pět, šest — kominík měl hezkou dceru, Enyky beniky kliky bé, Jedna, dvě, Honza jde |

### doby

| n | dosažitelné | nedosažitelné | min. počet říkadel | příklad množiny |
|---|---|---|---|---|
| 2 | 1, 2 | - | 2 | Enyky beniky kliky bé, Ententýky, dva špalíky |
| 3 | 1, 2, 3 | - | 3 | Jedna, dvě, Honza jde, Ententýky, dva špalíky, Enyky beniky kliky bé |
| 4 | 1, 2, 3, 4 | - | 4 | Jedna, dvě, Honza jde, Ententýky, dva špalíky, Enyky beniky kliky bé, U potoka roste kvítí |
| 5 | 1, 2, 3, 4, 5 | - | 5 | U potoka roste kvítí, Ene bene rexa, Plave mýdlo po Vltavě, Ententýky, dva špalíky, Enyky beniky kliky bé |
| 6 | 1, 2, 3, 4, 5, 6 | - | 6 | Jedna, dvě, Honza jde, Ententýky, dva špalíky, Enyky beniky kliky bé, En, ten, týny, Ene bene rexa, Jedna dva tři čtyři pět, cos to Janku cos to sněd |
| 7 | 1, 2, 3, 4, 5, 6, 7 | - | 7 | Enyky beniky kliky bé, Jedna dva tři čtyři pět, cos to Janku cos to sněd, Ene bene rexa, Jedna, dvě, Honza jde, An don, dydyón, Jedna, dvanda, třinda, čtrnda, Ententýky, dva špalíky |
| 8 | 1, 2, 4, 5, 6, 7, 8 | 3 | 7 | Jedna, dvě, Honza jde, Ben, ben, ben, Hrály dudy u pobudy, Jeden, dva, tři — my jsme bratři, Ententýky, dva špalíky, Enyky beniky kliky bé, U potoka roste kvítí |
| 9 | 1, 2, 3, 4, 5, 6, 7, 8 | 9 | 8 | Ben, ben, ben, Hrály dudy u pobudy, Jedna dva tři čtyři pět, cos to Janku cos to sněd, En, ten, týny, Ententýky, dva špalíky, Enyky beniky kliky bé, Jedna, dvě, Honza jde, Ene bene rexa |
| 10 | 1, 2, 3, 4, 5, 6, 7, 8, 10 | 9 | 9 | Jeden, dva, tři — my jsme bratři, En, ten, týny, Jedna, dvanda, třinda, čtrnda, Ententýky, dva špalíky, Enyky beniky kliky bé, U potoka roste kvítí, Ene bene rexa, Plave mýdlo po Vltavě, Jedna dva tři čtyři pět, cos to Janku cos to sněd |

### slova

| n | dosažitelné | nedosažitelné | min. počet říkadel | příklad množiny |
|---|---|---|---|---|
| 2 | 1, 2 | - | 2 | Jedna, dvě, Honza jde, Ententýky, dva špalíky |
| 3 | 1, 2, 3 | - | 3 | Jedna dva tři čtyři pět, cos to Janku cos to sněd, Enyky beniky kliky bé, Ententýky, dva špalíky |
| 4 | 1, 2, 3, 4 | - | 4 | Ene bene rexa, Enyky beniky kliky bé, Jedna, dvě, Honza jde, Ententýky, dva špalíky |
| 5 | 1, 2, 3, 4, 5 | - | 5 | Jedna dva tři čtyři pět, cos to Janku cos to sněd, Ententýky, dva špalíky, En, ten, týny, Enyky beniky kliky bé, Jeden, dva, tři — my jsme bratři |
| 6 | 1, 2, 3, 4, 5, 6 | - | 6 | Jedna dva tři čtyři pět, cos to Janku cos to sněd, Enyky beniky kliky bé, Jedna, dvě, Honza jde, En, ten, týny, U potoka roste kvítí, Ententýky, dva špalíky |
| 7 | 1, 2, 3, 4, 5, 6, 7 | - | 7 | Plave mýdlo po Vltavě, Hrály dudy u pobudy, Jedna dva tři čtyři pět, cos to Janku cos to sněd, Jeden, dva, tři — my jsme bratři, Ententýky, dva špalíky, Jedna, dvě, Honza jde, Enyky beniky kliky bé |
| 8 | 1, 2, 3, 4, 5, 6, 7, 8 | - | 8 | U potoka roste kvítí, Ben, ben, ben, Jedna, dvě, Honza jde, Ententýky, dva špalíky, Ene bene rexa, Enyky beniky kliky bé, Jedna dva tři čtyři pět, cos to Janku cos to sněd, Plave mýdlo po Vltavě |
| 9 | 1, 2, 3, 4, 5, 6, 7, 8, 9 | - | 9 | En, ten, týny, Andělíky, dva špalíky, Ententýky, dva špalíky, Jedna dva tři čtyři pět, cos to Janku cos to sněd, Enyky beniky kliky bé, Unus, duo, tres, Jeden, dva, tři — my jsme bratři, U potoka roste kvítí, Jedna, dvě, Honza jde |
| 10 | 1, 2, 3, 4, 5, 6, 7, 8, 10 | 9 | 9 | Jedna dva tři čtyři pět, cos to Janku cos to sněd, Ententýky, dva špalíky, Jedna, dvanda, třinda, čtrnda, Enyky beniky kliky bé, Jeden, dva, tři — my jsme bratři, Reje, reje černá svině, Jedna, dvě, Honza jde, En, ten, týny, Ben, ben, ben |

### volba slabiky/doby (stará dvojvolba)

| n | dosažitelné | nedosažitelné | min. počet říkadel | příklad množiny |
|---|---|---|---|---|
| 2 | 1, 2 | - | 1 | Jedna, dvě, Honza jde |
| 3 | 1, 2, 3 | - | 2 | Jedna dva tři čtyři pět, cos to Janku cos to sněd, Enyky beniky kliky bé |
| 4 | 1, 2, 3, 4 | - | 2 | Enyky beniky kliky bé, U potoka roste kvítí |
| 5 | 1, 2, 3, 4, 5 | - | 3 | Ententýky, dva špalíky, Ene bene rexa, Enyky beniky kliky bé |
| 6 | 1, 2, 3, 4, 5, 6 | - | 3 | Jedna, dvě, Honza jde, Plave mýdlo po Vltavě, An don, dydyón |
| 7 | 1, 2, 3, 4, 5, 6, 7 | - | 4 | En, ten, týny, Jedna dva tři čtyři pět, cos to Janku cos to sněd, Ene bene rexa, Jedna, dvě, Honza jde |
| 8 | 1, 2, 4, 5, 6, 7, 8 | 3 | 4 | Jedna, dvě, Honza jde, Ententýky, dva špalíky, Jeden, dva, tři — my jsme bratři, Enyky beniky kliky bé |
| 9 | 1, 2, 3, 4, 5, 6, 7, 8, 9 | - | 5 | Jedna dva tři čtyři pět, cos to Janku cos to sněd, Enyky beniky kliky bé, Jedna, dvě, Honza jde, Ententýky, dva špalíky, Jeden, dva, tři — my jsme bratři |
| 10 | 1, 2, 3, 4, 5, 6, 7, 8, 9, 10 | - | 5 | Stojí buk prostřed luk, An don, dydyón, Ententýky, dva špalíky, Enyky beniky kliky bé, Hrály dudy u pobudy |

### volba slabiky/doby/slova

| n | dosažitelné | nedosažitelné | min. počet říkadel | příklad množiny |
|---|---|---|---|---|
| 2 | 1, 2 | - | 1 | Enyky beniky kliky bé |
| 3 | 1, 2, 3 | - | 1 | U potoka roste kvítí |
| 4 | 1, 2, 3, 4 | - | 2 | Enyky beniky kliky bé, Jedna, dvě, Honza jde |
| 5 | 1, 2, 3, 4, 5 | - | 2 | Ententýky, dva špalíky, Hrály dudy u pobudy |
| 6 | 1, 2, 3, 4, 5, 6 | - | 2 | Šiška, liška, pampeliška, U potoka roste kvítí |
| 7 | 1, 2, 3, 4, 5, 6, 7 | - | 3 | Jeden, dva, tři — my jsme bratři, Jedna dva tři čtyři pět, cos to Janku cos to sněd, Jedna, dvě, Honza jde |
| 8 | 1, 2, 3, 4, 5, 6, 7, 8 | - | 3 | Jedna, dvě, Honza jde, Ententýky, dva špalíky, Enyky beniky kliky bé |
| 9 | 1, 2, 3, 4, 5, 6, 7, 8, 9 | - | 3 | En, ten, týny, Andělíky, dva špalíky, Jeden, dva, tři — my jsme bratři |
| 10 | 1, 2, 3, 4, 5, 6, 7, 8, 9, 10 | - | 4 | Jedna dva tři čtyři pět, cos to Janku cos to sněd, Ententýky, dva špalíky, En ten tíky, dva špendlíky, Jeden, dva, tři, čtyry, pět — Co's to jed? |

## f) Repertoár pro všechna n=3..8 současně

Prvky k pokrytí jsou dvojice (n, pozice); pokrývají se jen ty, které lze v souboru vůbec zasáhnout.

| metrika | velikost | metoda | množina | nedosažitelných prvků (z 33) |
|---|---|---|---|---|
| slabiky | 10 | hladove (horni mez; presne <= 6 nenalezeno/zadne<=6) | Ententýky, dva špalíky, Jedna dva tři čtyři pět, cos to Janku cos to sněd, Enyky beniky kliky bé, Jeden, dva, tři, čtyry, pět, šest — kominík měl hezkou dceru, U potoka roste kvítí, Ene bene rexa, Jedna, dvě, Honza jde, En, ten, týny, Jedna, dvanda, třinda, čtrnda, Stojí buk prostřed luk | 1 |
| doby | 8 | hladove (horni mez; presne <= 6 nenalezeno/zadne<=6) | Ententýky, dva špalíky, Enyky beniky kliky bé, U potoka roste kvítí, Ene bene rexa, Jedna, dvanda, třinda, čtrnda, An don, dydyón, Jedna, dvě, Honza jde, Ben, ben, ben | 1 |
| slova | 9 | hladove (horni mez; presne <= 6 nenalezeno/zadne<=6) | Ententýky, dva špalíky, Enyky beniky kliky bé, Jedna dva tři čtyři pět, cos to Janku cos to sněd, Jeden, dva, tři — my jsme bratři, Jedna, dvě, Honza jde, Plave mýdlo po Vltavě, Hrály dudy u pobudy, Ben, ben, ben, Ene bene rexa | 0 |
| volba slabiky/doby (stará dvojvolba) | 4 | presne (hrubou silou) | Rak leze z díry, Stojí buk prostřed luk, An don, dydyón, Jedna, dvě, Honza jde | 1 |
| volba slabiky/doby/slova | 3 | presne (hrubou silou) | Leze ježek podlé meze, Jedna, dvě, Honza jde, Ententýky, dva špalíky | 0 |

Pokud je metoda „hladově“, velikost je jen horní mez.

## g) Spravedlnost

### slabiky: vyřazená pozice pro n=3..8

| říkadlo | k | n=3 | n=4 | n=5 | n=6 | n=7 | n=8 | sám (od sebe) | sám (od souseda) |
|---|---|---|---|---|---|---|---|---|---|
| Ententýky, dva špalíky | 26 | 2 | 2 | 1 | 2 | 5 | 2 | 1/6 | 0/6 |
| Enyky beniky kliky bé | 29 | 2 | 1 | 4 | 5 | 1 | 5 | 2/6 | 0/6 |
| Jedna, dvě, Honza jde | 40 | 1 | 4 | 5 | 4 | 5 | 8 | 1/6 | 3/6 |
| Jedna dva tři čtyři pět, cos to Janku cos to sněd | 55 | 1 | 3 | 5 | 1 | 6 | 7 | 2/6 | 1/6 |
| Ene bene rexa | 33 | 3 | 1 | 3 | 3 | 5 | 1 | 2/6 | 1/6 |
| En, ten, týny | 42 | 3 | 2 | 2 | 6 | 7 | 2 | 0/6 | 3/6 |
| U potoka roste kvítí | 30 | 3 | 2 | 5 | 6 | 2 | 6 | 0/6 | 3/6 |
| Plave mýdlo po Vltavě | 15 | 3 | 3 | 5 | 3 | 1 | 7 | 1/6 | 2/6 |
| Jeden, dva, tři — my jsme bratři | 36 | 3 | 4 | 1 | 6 | 1 | 4 | 2/6 | 3/6 |
| Jeden, dva, tři, čtyry, pět — Co's to jed? | 29 | 2 | 1 | 4 | 5 | 1 | 5 | 2/6 | 0/6 |
| Jeden, dva, tři, čtyry, pět, šest — kominík měl hezkou dceru | 28 | 1 | 4 | 3 | 4 | 7 | 4 | 1/6 | 2/6 |
| Jedna, dvanda, třinda, čtrnda | 25 | 1 | 1 | 5 | 1 | 4 | 1 | 4/6 | 1/6 |
| Unus, duo, tres | 23 | 2 | 3 | 3 | 5 | 2 | 7 | 0/6 | 0/6 |
| Andělíky, dva špalíky | 26 | 2 | 2 | 1 | 2 | 5 | 2 | 1/6 | 0/6 |
| Hrály dudy u pobudy | 37 | 1 | 1 | 2 | 1 | 2 | 5 | 3/6 | 0/6 |
| Reje, reje černá svině | 26 | 2 | 2 | 1 | 2 | 5 | 2 | 1/6 | 0/6 |
| Stojí buk prostřed luk | 38 | 2 | 2 | 3 | 2 | 3 | 6 | 0/6 | 0/6 |
| Rak leze z díry | 34 | 1 | 2 | 4 | 4 | 6 | 2 | 1/6 | 0/6 |
| Leze ježek podlé meze | 45 | 3 | 1 | 5 | 3 | 3 | 5 | 1/6 | 2/6 |
| Šiška, liška, pampeliška | 26 | 2 | 2 | 1 | 2 | 5 | 2 | 1/6 | 0/6 |
| En ten tíky, dva špendlíky | 38 | 2 | 2 | 3 | 2 | 3 | 6 | 0/6 | 0/6 |
| Ben, ben, ben | 15 | 3 | 3 | 5 | 3 | 1 | 7 | 1/6 | 2/6 |
| An don, dydyón | 23 | 2 | 3 | 3 | 5 | 2 | 7 | 0/6 | 0/6 |
| Aka fuka | 28 | 1 | 4 | 3 | 4 | 7 | 4 | 1/6 | 2/6 |

Vzdálenost vyřazeného od rozpočítávajícího (0 = on sám; od sebe: pozice−1, od souseda: (pozice−n) mod n):

| říkadlo | n=3 (sebe/soused) | n=4 (sebe/soused) | n=5 (sebe/soused) | n=6 (sebe/soused) | n=7 (sebe/soused) | n=8 (sebe/soused) |
|---|---|---|---|---|---|---|
| Ententýky, dva špalíky | 1/2 | 1/2 | 0/1 | 1/2 | 4/5 | 1/2 |
| Enyky beniky kliky bé | 1/2 | 0/1 | 3/4 | 4/5 | 0/1 | 4/5 |
| Jedna, dvě, Honza jde | 0/1 | 3/0 | 4/0 | 3/4 | 4/5 | 7/0 |
| Jedna dva tři čtyři pět, cos to Janku cos to sněd | 0/1 | 2/3 | 4/0 | 0/1 | 5/6 | 6/7 |
| Ene bene rexa | 2/0 | 0/1 | 2/3 | 2/3 | 4/5 | 0/1 |
| En, ten, týny | 2/0 | 1/2 | 1/2 | 5/0 | 6/0 | 1/2 |
| U potoka roste kvítí | 2/0 | 1/2 | 4/0 | 5/0 | 1/2 | 5/6 |
| Plave mýdlo po Vltavě | 2/0 | 2/3 | 4/0 | 2/3 | 0/1 | 6/7 |
| Jeden, dva, tři — my jsme bratři | 2/0 | 3/0 | 0/1 | 5/0 | 0/1 | 3/4 |
| Jeden, dva, tři, čtyry, pět — Co's to jed? | 1/2 | 0/1 | 3/4 | 4/5 | 0/1 | 4/5 |
| Jeden, dva, tři, čtyry, pět, šest — kominík měl hezkou dceru | 0/1 | 3/0 | 2/3 | 3/4 | 6/0 | 3/4 |
| Jedna, dvanda, třinda, čtrnda | 0/1 | 0/1 | 4/0 | 0/1 | 3/4 | 0/1 |
| Unus, duo, tres | 1/2 | 2/3 | 2/3 | 4/5 | 1/2 | 6/7 |
| Andělíky, dva špalíky | 1/2 | 1/2 | 0/1 | 1/2 | 4/5 | 1/2 |
| Hrály dudy u pobudy | 0/1 | 0/1 | 1/2 | 0/1 | 1/2 | 4/5 |
| Reje, reje černá svině | 1/2 | 1/2 | 0/1 | 1/2 | 4/5 | 1/2 |
| Stojí buk prostřed luk | 1/2 | 1/2 | 2/3 | 1/2 | 2/3 | 5/6 |
| Rak leze z díry | 0/1 | 1/2 | 3/4 | 3/4 | 5/6 | 1/2 |
| Leze ježek podlé meze | 2/0 | 0/1 | 4/0 | 2/3 | 2/3 | 4/5 |
| Šiška, liška, pampeliška | 1/2 | 1/2 | 0/1 | 1/2 | 4/5 | 1/2 |
| En ten tíky, dva špendlíky | 1/2 | 1/2 | 2/3 | 1/2 | 2/3 | 5/6 |
| Ben, ben, ben | 2/0 | 2/3 | 4/0 | 2/3 | 0/1 | 6/7 |
| An don, dydyón | 1/2 | 2/3 | 2/3 | 4/5 | 1/2 | 6/7 |
| Aka fuka | 0/1 | 3/0 | 2/3 | 3/4 | 6/0 | 3/4 |

### doby: vyřazená pozice pro n=3..8

| říkadlo | k | n=3 | n=4 | n=5 | n=6 | n=7 | n=8 | sám (od sebe) | sám (od souseda) |
|---|---|---|---|---|---|---|---|---|---|
| Ententýky, dva špalíky | 14 | 2 | 2 | 4 | 2 | 7 | 6 | 0/6 | 1/6 |
| Enyky beniky kliky bé | 15 | 3 | 3 | 5 | 3 | 1 | 7 | 1/6 | 2/6 |
| Jedna, dvě, Honza jde | 25 | 1 | 1 | 5 | 1 | 4 | 1 | 4/6 | 1/6 |
| Jedna dva tři čtyři pět, cos to Janku cos to sněd | 30 | 3 | 2 | 5 | 6 | 2 | 6 | 0/6 | 3/6 |
| Ene bene rexa | 17 | 2 | 1 | 2 | 5 | 3 | 1 | 2/6 | 0/6 |
| En, ten, týny | 22 | 1 | 2 | 2 | 4 | 1 | 6 | 2/6 | 0/6 |
| U potoka roste kvítí | 16 | 1 | 4 | 1 | 4 | 2 | 8 | 2/6 | 2/6 |
| Plave mýdlo po Vltavě | 8 | 2 | 4 | 3 | 2 | 1 | 8 | 1/6 | 2/6 |
| Jeden, dva, tři — my jsme bratři | 21 | 3 | 1 | 1 | 3 | 7 | 5 | 2/6 | 2/6 |
| Jeden, dva, tři, čtyry, pět — Co's to jed? | 15 | 3 | 3 | 5 | 3 | 1 | 7 | 1/6 | 2/6 |
| Jeden, dva, tři, čtyry, pět, šest — kominík měl hezkou dceru | 16 | 1 | 4 | 1 | 4 | 2 | 8 | 2/6 | 2/6 |
| Jedna, dvanda, třinda, čtrnda | 13 | 1 | 1 | 3 | 1 | 6 | 5 | 3/6 | 0/6 |
| Unus, duo, tres | 13 | 1 | 1 | 3 | 1 | 6 | 5 | 3/6 | 0/6 |
| Andělíky, dva špalíky | 14 | 2 | 2 | 4 | 2 | 7 | 6 | 0/6 | 1/6 |
| Hrály dudy u pobudy | 20 | 2 | 4 | 5 | 2 | 6 | 4 | 0/6 | 2/6 |
| Reje, reje černá svině | 14 | 2 | 2 | 4 | 2 | 7 | 6 | 0/6 | 1/6 |
| Stojí buk prostřed luk | 21 | 3 | 1 | 1 | 3 | 7 | 5 | 2/6 | 2/6 |
| Rak leze z díry | 15 | 3 | 3 | 5 | 3 | 1 | 7 | 1/6 | 2/6 |
| Leze ježek podlé meze | 22 | 1 | 2 | 2 | 4 | 1 | 6 | 2/6 | 0/6 |
| Šiška, liška, pampeliška | 15 | 3 | 3 | 5 | 3 | 1 | 7 | 1/6 | 2/6 |
| En ten tíky, dva špendlíky | 21 | 3 | 1 | 1 | 3 | 7 | 5 | 2/6 | 2/6 |
| Ben, ben, ben | 10 | 1 | 2 | 5 | 4 | 3 | 2 | 1/6 | 1/6 |
| An don, dydyón | 12 | 3 | 4 | 2 | 6 | 5 | 4 | 0/6 | 3/6 |
| Aka fuka | 15 | 3 | 3 | 5 | 3 | 1 | 7 | 1/6 | 2/6 |

Vzdálenost vyřazeného od rozpočítávajícího (0 = on sám; od sebe: pozice−1, od souseda: (pozice−n) mod n):

| říkadlo | n=3 (sebe/soused) | n=4 (sebe/soused) | n=5 (sebe/soused) | n=6 (sebe/soused) | n=7 (sebe/soused) | n=8 (sebe/soused) |
|---|---|---|---|---|---|---|
| Ententýky, dva špalíky | 1/2 | 1/2 | 3/4 | 1/2 | 6/0 | 5/6 |
| Enyky beniky kliky bé | 2/0 | 2/3 | 4/0 | 2/3 | 0/1 | 6/7 |
| Jedna, dvě, Honza jde | 0/1 | 0/1 | 4/0 | 0/1 | 3/4 | 0/1 |
| Jedna dva tři čtyři pět, cos to Janku cos to sněd | 2/0 | 1/2 | 4/0 | 5/0 | 1/2 | 5/6 |
| Ene bene rexa | 1/2 | 0/1 | 1/2 | 4/5 | 2/3 | 0/1 |
| En, ten, týny | 0/1 | 1/2 | 1/2 | 3/4 | 0/1 | 5/6 |
| U potoka roste kvítí | 0/1 | 3/0 | 0/1 | 3/4 | 1/2 | 7/0 |
| Plave mýdlo po Vltavě | 1/2 | 3/0 | 2/3 | 1/2 | 0/1 | 7/0 |
| Jeden, dva, tři — my jsme bratři | 2/0 | 0/1 | 0/1 | 2/3 | 6/0 | 4/5 |
| Jeden, dva, tři, čtyry, pět — Co's to jed? | 2/0 | 2/3 | 4/0 | 2/3 | 0/1 | 6/7 |
| Jeden, dva, tři, čtyry, pět, šest — kominík měl hezkou dceru | 0/1 | 3/0 | 0/1 | 3/4 | 1/2 | 7/0 |
| Jedna, dvanda, třinda, čtrnda | 0/1 | 0/1 | 2/3 | 0/1 | 5/6 | 4/5 |
| Unus, duo, tres | 0/1 | 0/1 | 2/3 | 0/1 | 5/6 | 4/5 |
| Andělíky, dva špalíky | 1/2 | 1/2 | 3/4 | 1/2 | 6/0 | 5/6 |
| Hrály dudy u pobudy | 1/2 | 3/0 | 4/0 | 1/2 | 5/6 | 3/4 |
| Reje, reje černá svině | 1/2 | 1/2 | 3/4 | 1/2 | 6/0 | 5/6 |
| Stojí buk prostřed luk | 2/0 | 0/1 | 0/1 | 2/3 | 6/0 | 4/5 |
| Rak leze z díry | 2/0 | 2/3 | 4/0 | 2/3 | 0/1 | 6/7 |
| Leze ježek podlé meze | 0/1 | 1/2 | 1/2 | 3/4 | 0/1 | 5/6 |
| Šiška, liška, pampeliška | 2/0 | 2/3 | 4/0 | 2/3 | 0/1 | 6/7 |
| En ten tíky, dva špendlíky | 2/0 | 0/1 | 0/1 | 2/3 | 6/0 | 4/5 |
| Ben, ben, ben | 0/1 | 1/2 | 4/0 | 3/4 | 2/3 | 1/2 |
| An don, dydyón | 2/0 | 3/0 | 1/2 | 5/0 | 4/5 | 3/4 |
| Aka fuka | 2/0 | 2/3 | 4/0 | 2/3 | 0/1 | 6/7 |

### slova: vyřazená pozice pro n=3..8

| říkadlo | k | n=3 | n=4 | n=5 | n=6 | n=7 | n=8 | sám (od sebe) | sám (od souseda) |
|---|---|---|---|---|---|---|---|---|---|
| Ententýky, dva špalíky | 12 | 3 | 4 | 2 | 6 | 5 | 4 | 0/6 | 3/6 |
| Enyky beniky kliky bé | 14 | 2 | 2 | 4 | 2 | 7 | 6 | 0/6 | 1/6 |
| Jedna, dvě, Honza jde | 27 | 3 | 3 | 2 | 3 | 6 | 3 | 0/6 | 1/6 |
| Jedna dva tři čtyři pět, cos to Janku cos to sněd | 31 | 1 | 3 | 1 | 1 | 3 | 7 | 3/6 | 0/6 |
| Ene bene rexa | 21 | 3 | 1 | 1 | 3 | 7 | 5 | 2/6 | 2/6 |
| En, ten, týny | 28 | 1 | 4 | 3 | 4 | 7 | 4 | 1/6 | 2/6 |
| U potoka roste kvítí | 17 | 2 | 1 | 2 | 5 | 3 | 1 | 2/6 | 0/6 |
| Plave mýdlo po Vltavě | 8 | 2 | 4 | 3 | 2 | 1 | 8 | 1/6 | 2/6 |
| Jeden, dva, tři — my jsme bratři | 25 | 1 | 1 | 5 | 1 | 4 | 1 | 4/6 | 1/6 |
| Jeden, dva, tři, čtyry, pět — Co's to jed? | 17 | 2 | 1 | 2 | 5 | 3 | 1 | 2/6 | 0/6 |
| Jeden, dva, tři, čtyry, pět, šest — kominík měl hezkou dceru | 17 | 2 | 1 | 2 | 5 | 3 | 1 | 2/6 | 0/6 |
| Jedna, dvanda, třinda, čtrnda | 13 | 1 | 1 | 3 | 1 | 6 | 5 | 3/6 | 0/6 |
| Unus, duo, tres | 15 | 3 | 3 | 5 | 3 | 1 | 7 | 1/6 | 2/6 |
| Andělíky, dva špalíky | 11 | 2 | 3 | 1 | 5 | 4 | 3 | 1/6 | 0/6 |
| Hrály dudy u pobudy | 23 | 2 | 3 | 3 | 5 | 2 | 7 | 0/6 | 0/6 |
| Reje, reje černá svině | 16 | 1 | 4 | 1 | 4 | 2 | 8 | 2/6 | 2/6 |
| Stojí buk prostřed luk | 21 | 3 | 1 | 1 | 3 | 7 | 5 | 2/6 | 2/6 |
| Rak leze z díry | 14 | 2 | 2 | 4 | 2 | 7 | 6 | 0/6 | 1/6 |
| Leze ježek podlé meze | 23 | 2 | 3 | 3 | 5 | 2 | 7 | 0/6 | 0/6 |
| Šiška, liška, pampeliška | 13 | 1 | 1 | 3 | 1 | 6 | 5 | 3/6 | 0/6 |
| En ten tíky, dva špendlíky | 23 | 2 | 3 | 3 | 5 | 2 | 7 | 0/6 | 0/6 |
| Ben, ben, ben | 10 | 1 | 2 | 5 | 4 | 3 | 2 | 1/6 | 1/6 |
| An don, dydyón | 11 | 2 | 3 | 1 | 5 | 4 | 3 | 1/6 | 0/6 |
| Aka fuka | 16 | 1 | 4 | 1 | 4 | 2 | 8 | 2/6 | 2/6 |

Vzdálenost vyřazeného od rozpočítávajícího (0 = on sám; od sebe: pozice−1, od souseda: (pozice−n) mod n):

| říkadlo | n=3 (sebe/soused) | n=4 (sebe/soused) | n=5 (sebe/soused) | n=6 (sebe/soused) | n=7 (sebe/soused) | n=8 (sebe/soused) |
|---|---|---|---|---|---|---|
| Ententýky, dva špalíky | 2/0 | 3/0 | 1/2 | 5/0 | 4/5 | 3/4 |
| Enyky beniky kliky bé | 1/2 | 1/2 | 3/4 | 1/2 | 6/0 | 5/6 |
| Jedna, dvě, Honza jde | 2/0 | 2/3 | 1/2 | 2/3 | 5/6 | 2/3 |
| Jedna dva tři čtyři pět, cos to Janku cos to sněd | 0/1 | 2/3 | 0/1 | 0/1 | 2/3 | 6/7 |
| Ene bene rexa | 2/0 | 0/1 | 0/1 | 2/3 | 6/0 | 4/5 |
| En, ten, týny | 0/1 | 3/0 | 2/3 | 3/4 | 6/0 | 3/4 |
| U potoka roste kvítí | 1/2 | 0/1 | 1/2 | 4/5 | 2/3 | 0/1 |
| Plave mýdlo po Vltavě | 1/2 | 3/0 | 2/3 | 1/2 | 0/1 | 7/0 |
| Jeden, dva, tři — my jsme bratři | 0/1 | 0/1 | 4/0 | 0/1 | 3/4 | 0/1 |
| Jeden, dva, tři, čtyry, pět — Co's to jed? | 1/2 | 0/1 | 1/2 | 4/5 | 2/3 | 0/1 |
| Jeden, dva, tři, čtyry, pět, šest — kominík měl hezkou dceru | 1/2 | 0/1 | 1/2 | 4/5 | 2/3 | 0/1 |
| Jedna, dvanda, třinda, čtrnda | 0/1 | 0/1 | 2/3 | 0/1 | 5/6 | 4/5 |
| Unus, duo, tres | 2/0 | 2/3 | 4/0 | 2/3 | 0/1 | 6/7 |
| Andělíky, dva špalíky | 1/2 | 2/3 | 0/1 | 4/5 | 3/4 | 2/3 |
| Hrály dudy u pobudy | 1/2 | 2/3 | 2/3 | 4/5 | 1/2 | 6/7 |
| Reje, reje černá svině | 0/1 | 3/0 | 0/1 | 3/4 | 1/2 | 7/0 |
| Stojí buk prostřed luk | 2/0 | 0/1 | 0/1 | 2/3 | 6/0 | 4/5 |
| Rak leze z díry | 1/2 | 1/2 | 3/4 | 1/2 | 6/0 | 5/6 |
| Leze ježek podlé meze | 1/2 | 2/3 | 2/3 | 4/5 | 1/2 | 6/7 |
| Šiška, liška, pampeliška | 0/1 | 0/1 | 2/3 | 0/1 | 5/6 | 4/5 |
| En ten tíky, dva špendlíky | 1/2 | 2/3 | 2/3 | 4/5 | 1/2 | 6/7 |
| Ben, ben, ben | 0/1 | 1/2 | 4/0 | 3/4 | 2/3 | 1/2 |
| An don, dydyón | 1/2 | 2/3 | 0/1 | 4/5 | 3/4 | 2/3 |
| Aka fuka | 0/1 | 3/0 | 0/1 | 3/4 | 1/2 | 7/0 |

### Délky k (1..60), které při n=3..8 nikdy neukážou na pozici 1 ani n

| k | říkadla s touto délkou |
|---|---|
| 2 | žádné |
| 23 | Unus, duo, tres (slabiky), Hrály dudy u pobudy (slova), Leze ježek podlé meze (slova), En ten tíky, dva špendlíky (slova), An don, dydyón (slabiky) |
| 38 | Stojí buk prostřed luk (slabiky), En ten tíky, dva špendlíky (slabiky) |
| 47 | žádné |
| 59 | žádné |

## h) Histogram délek

### slabiky

| délka | počet říkadel |  |
|---|---|---|
| 15 | 2 | ██ |
| 23 | 2 | ██ |
| 25 | 1 | █ |
| 26 | 4 | ████ |
| 28 | 2 | ██ |
| 29 | 2 | ██ |
| 30 | 1 | █ |
| 33 | 1 | █ |
| 34 | 1 | █ |
| 36 | 1 | █ |
| 37 | 1 | █ |
| 38 | 2 | ██ |
| 40 | 1 | █ |
| 42 | 1 | █ |
| 45 | 1 | █ |
| 55 | 1 | █ |

### doby

| délka | počet říkadel |  |
|---|---|---|
| 8 | 1 | █ |
| 10 | 1 | █ |
| 12 | 1 | █ |
| 13 | 2 | ██ |
| 14 | 3 | ███ |
| 15 | 5 | █████ |
| 16 | 2 | ██ |
| 17 | 1 | █ |
| 20 | 1 | █ |
| 21 | 3 | ███ |
| 22 | 2 | ██ |
| 25 | 1 | █ |
| 30 | 1 | █ |

### slova

| délka | počet říkadel |  |
|---|---|---|
| 8 | 1 | █ |
| 10 | 1 | █ |
| 11 | 2 | ██ |
| 12 | 1 | █ |
| 13 | 2 | ██ |
| 14 | 2 | ██ |
| 15 | 1 | █ |
| 16 | 2 | ██ |
| 17 | 3 | ███ |
| 21 | 2 | ██ |
| 23 | 3 | ███ |
| 25 | 1 | █ |
| 27 | 1 | █ |
| 28 | 1 | █ |
| 31 | 1 | █ |

## i) Josephus (původní pozice posledního zbylého)

Začíná se od pozice 1, po vyřazení od dalšího dítěte. Pořadí vyřazování je v `results.json`.

### slabiky

| říkadlo | k | n=3 | n=4 | n=5 | n=6 | n=7 | n=8 |
|---|---|---|---|---|---|---|---|
| Ententýky, dva špalíky | 26 | 3 | 1 | 2 | 4 | 2 | 4 |
| Enyky beniky kliky bé | 29 | 1 | 2 | 1 | 6 | 7 | 4 |
| Jedna, dvě, Honza jde | 40 | 2 | 2 | 2 | 6 | 4 | 4 |
| Jedna dva tři čtyři pět, cos to Janku cos to sněd | 55 | 3 | 2 | 2 | 3 | 2 | 1 |
| Ene bene rexa | 33 | 2 | 3 | 1 | 4 | 2 | 3 |
| En, ten, týny | 42 | 1 | 3 | 5 | 5 | 5 | 7 |
| U potoka roste kvítí | 30 | 1 | 3 | 3 | 3 | 5 | 3 |
| Plave mýdlo po Vltavě | 15 | 2 | 1 | 1 | 4 | 5 | 4 |
| Jeden, dva, tři — my jsme bratři | 36 | 1 | 1 | 2 | 2 | 3 | 7 |
| Jeden, dva, tři, čtyry, pět — Co's to jed? | 29 | 1 | 2 | 1 | 6 | 7 | 4 |
| Jeden, dva, tři, čtyry, pět, šest — kominík měl hezkou dceru | 28 | 2 | 2 | 5 | 3 | 3 | 7 |
| Jedna, dvanda, třinda, čtrnda | 25 | 3 | 4 | 4 | 5 | 2 | 3 |
| Unus, duo, tres | 23 | 1 | 4 | 2 | 1 | 3 | 2 |
| Andělíky, dva špalíky | 26 | 3 | 1 | 2 | 4 | 2 | 4 |
| Hrály dudy u pobudy | 37 | 3 | 4 | 1 | 2 | 4 | 1 |
| Reje, reje černá svině | 26 | 3 | 1 | 2 | 4 | 2 | 4 |
| Stojí buk prostřed luk | 38 | 3 | 1 | 4 | 6 | 2 | 8 |
| Rak leze z díry | 34 | 2 | 4 | 3 | 1 | 7 | 1 |
| Leze ježek podlé meze | 45 | 2 | 3 | 3 | 6 | 2 | 7 |
| Šiška, liška, pampeliška | 26 | 3 | 1 | 2 | 4 | 2 | 4 |
| En ten tíky, dva špendlíky | 38 | 3 | 1 | 4 | 6 | 2 | 8 |
| Ben, ben, ben | 15 | 2 | 1 | 1 | 4 | 5 | 4 |
| An don, dydyón | 23 | 1 | 4 | 2 | 1 | 3 | 2 |
| Aka fuka | 28 | 2 | 2 | 5 | 3 | 3 | 7 |

### doby

| říkadlo | k | n=3 | n=4 | n=5 | n=6 | n=7 | n=8 |
|---|---|---|---|---|---|---|---|
| Ententýky, dva špalíky | 14 | 3 | 1 | 5 | 1 | 1 | 7 |
| Enyky beniky kliky bé | 15 | 2 | 1 | 1 | 4 | 5 | 4 |
| Jedna, dvě, Honza jde | 25 | 3 | 4 | 4 | 5 | 2 | 3 |
| Jedna dva tři čtyři pět, cos to Janku cos to sněd | 30 | 1 | 3 | 3 | 3 | 5 | 3 |
| Ene bene rexa | 17 | 1 | 2 | 4 | 3 | 6 | 7 |
| En, ten, týny | 22 | 2 | 4 | 1 | 5 | 6 | 4 |
| U potoka roste kvítí | 16 | 2 | 2 | 3 | 1 | 3 | 3 |
| Plave mýdlo po Vltavě | 8 | 3 | 3 | 1 | 3 | 4 | 4 |
| Jeden, dva, tři — my jsme bratři | 21 | 2 | 3 | 4 | 1 | 1 | 6 |
| Jeden, dva, tři, čtyry, pět — Co's to jed? | 15 | 2 | 1 | 1 | 4 | 5 | 4 |
| Jeden, dva, tři, čtyry, pět, šest — kominík měl hezkou dceru | 16 | 2 | 2 | 3 | 1 | 3 | 3 |
| Jedna, dvanda, třinda, čtrnda | 13 | 3 | 4 | 2 | 3 | 2 | 7 |
| Unus, duo, tres | 13 | 3 | 4 | 2 | 3 | 2 | 7 |
| Andělíky, dva špalíky | 14 | 3 | 1 | 5 | 1 | 1 | 7 |
| Hrály dudy u pobudy | 20 | 3 | 3 | 3 | 5 | 4 | 8 |
| Reje, reje černá svině | 14 | 3 | 1 | 5 | 1 | 1 | 7 |
| Stojí buk prostřed luk | 21 | 2 | 3 | 4 | 1 | 1 | 6 |
| Rak leze z díry | 15 | 2 | 1 | 1 | 4 | 5 | 4 |
| Leze ježek podlé meze | 22 | 2 | 4 | 1 | 5 | 6 | 4 |
| Šiška, liška, pampeliška | 15 | 2 | 1 | 1 | 4 | 5 | 4 |
| En ten tíky, dva špendlíky | 21 | 2 | 3 | 4 | 1 | 1 | 6 |
| Ben, ben, ben | 10 | 2 | 4 | 4 | 2 | 5 | 7 |
| An don, dydyón | 12 | 1 | 1 | 3 | 3 | 1 | 5 |
| Aka fuka | 15 | 2 | 1 | 1 | 4 | 5 | 4 |

### slova

| říkadlo | k | n=3 | n=4 | n=5 | n=6 | n=7 | n=8 |
|---|---|---|---|---|---|---|---|
| Ententýky, dva špalíky | 12 | 1 | 1 | 3 | 3 | 1 | 5 |
| Enyky beniky kliky bé | 14 | 3 | 1 | 5 | 1 | 1 | 7 |
| Jedna, dvě, Honza jde | 27 | 2 | 1 | 3 | 6 | 5 | 8 |
| Jedna dva tři čtyři pět, cos to Janku cos to sněd | 31 | 3 | 2 | 3 | 4 | 7 | 6 |
| Ene bene rexa | 21 | 2 | 3 | 4 | 1 | 1 | 6 |
| En, ten, týny | 28 | 2 | 2 | 5 | 3 | 3 | 7 |
| U potoka roste kvítí | 17 | 1 | 2 | 4 | 3 | 6 | 7 |
| Plave mýdlo po Vltavě | 8 | 3 | 3 | 1 | 3 | 4 | 4 |
| Jeden, dva, tři — my jsme bratři | 25 | 3 | 4 | 4 | 5 | 2 | 3 |
| Jeden, dva, tři, čtyry, pět — Co's to jed? | 17 | 1 | 2 | 4 | 3 | 6 | 7 |
| Jeden, dva, tři, čtyry, pět, šest — kominík měl hezkou dceru | 17 | 1 | 2 | 4 | 3 | 6 | 7 |
| Jedna, dvanda, třinda, čtrnda | 13 | 3 | 4 | 2 | 3 | 2 | 7 |
| Unus, duo, tres | 15 | 2 | 1 | 1 | 4 | 5 | 4 |
| Andělíky, dva špalíky | 11 | 1 | 4 | 5 | 4 | 1 | 4 |
| Hrály dudy u pobudy | 23 | 1 | 4 | 2 | 1 | 3 | 2 |
| Reje, reje černá svině | 16 | 2 | 2 | 3 | 1 | 3 | 3 |
| Stojí buk prostřed luk | 21 | 2 | 3 | 4 | 1 | 1 | 6 |
| Rak leze z díry | 14 | 3 | 1 | 5 | 1 | 1 | 7 |
| Leze ježek podlé meze | 23 | 1 | 4 | 2 | 1 | 3 | 2 |
| Šiška, liška, pampeliška | 13 | 3 | 4 | 2 | 3 | 2 | 7 |
| En ten tíky, dva špendlíky | 23 | 1 | 4 | 2 | 1 | 3 | 2 |
| Ben, ben, ben | 10 | 2 | 4 | 4 | 2 | 5 | 7 |
| An don, dydyón | 11 | 1 | 4 | 5 | 4 | 1 | 4 |
| Aka fuka | 16 | 2 | 2 | 3 | 1 | 3 | 3 |

## j) Dovětky

Děti prodlužují říkadlo dovětkem; délka k = délka základu + délky zvolených dovětků. Zde všechny podmnožiny dovětků (v pořadí, jak jsou v datech).

### Ententýky, dva špalíky

| dovětek | slabik | dob | slov |
|---|---|---|---|
| Boule byla veliká… | 14 | 8 | 6 |
| En ten ten… | 10 | 7 | 8 |

#### Metrika: slabiky

| varianta | k | n=2 | n=3 | n=4 | n=5 | n=6 | n=7 | n=8 | n=9 | n=10 |
|---|---|---|---|---|---|---|---|---|---|---|
| bez dovětku | 26 | 2 | 2 | 2 | 1 | 2 | 5 | 2 | 8 | 6 |
| Boule byla veliká… | 40 | 2 | 1 | 4 | 5 | 4 | 5 | 8 | 4 | 10 |
| En ten ten… | 36 | 2 | 3 | 4 | 1 | 6 | 1 | 4 | 9 | 6 |
| Boule byla veliká… + En ten ten… | 50 | 2 | 2 | 2 | 5 | 2 | 1 | 2 | 5 | 10 |

Pozice dosažitelné jen tímto říkadlem s volbou dovětků (slabiky):

| n | dosažitelné pozice | kolik z n |
|---|---|---|
| 2 | 2 | 1 z 2 |
| 3 | 1, 2, 3 | 3 z 3 |
| 4 | 2, 4 | 2 z 4 |
| 5 | 1, 5 | 2 z 5 |
| 6 | 2, 4, 6 | 3 z 6 |
| 7 | 1, 5 | 2 z 7 |
| 8 | 2, 4, 8 | 3 z 8 |
| 9 | 4, 5, 8, 9 | 4 z 9 |
| 10 | 6, 10 | 2 z 10 |

#### Metrika: doby

| varianta | k | n=2 | n=3 | n=4 | n=5 | n=6 | n=7 | n=8 | n=9 | n=10 |
|---|---|---|---|---|---|---|---|---|---|---|
| bez dovětku | 14 | 2 | 2 | 2 | 4 | 2 | 7 | 6 | 5 | 4 |
| Boule byla veliká… | 22 | 2 | 1 | 2 | 2 | 4 | 1 | 6 | 4 | 2 |
| En ten ten… | 21 | 1 | 3 | 1 | 1 | 3 | 7 | 5 | 3 | 1 |
| Boule byla veliká… + En ten ten… | 29 | 1 | 2 | 1 | 4 | 5 | 1 | 5 | 2 | 9 |

Pozice dosažitelné jen tímto říkadlem s volbou dovětků (doby):

| n | dosažitelné pozice | kolik z n |
|---|---|---|
| 2 | 1, 2 | 2 z 2 |
| 3 | 1, 2, 3 | 3 z 3 |
| 4 | 1, 2 | 2 z 4 |
| 5 | 1, 2, 4 | 3 z 5 |
| 6 | 2, 3, 4, 5 | 4 z 6 |
| 7 | 1, 7 | 2 z 7 |
| 8 | 5, 6 | 2 z 8 |
| 9 | 2, 3, 4, 5 | 4 z 9 |
| 10 | 1, 2, 4, 9 | 4 z 10 |

#### Metrika: slova

| varianta | k | n=2 | n=3 | n=4 | n=5 | n=6 | n=7 | n=8 | n=9 | n=10 |
|---|---|---|---|---|---|---|---|---|---|---|
| bez dovětku | 12 | 2 | 3 | 4 | 2 | 6 | 5 | 4 | 3 | 2 |
| Boule byla veliká… | 18 | 2 | 3 | 2 | 3 | 6 | 4 | 2 | 9 | 8 |
| En ten ten… | 20 | 2 | 2 | 4 | 5 | 2 | 6 | 4 | 2 | 10 |
| Boule byla veliká… + En ten ten… | 26 | 2 | 2 | 2 | 1 | 2 | 5 | 2 | 8 | 6 |

Pozice dosažitelné jen tímto říkadlem s volbou dovětků (slova):

| n | dosažitelné pozice | kolik z n |
|---|---|---|
| 2 | 2 | 1 z 2 |
| 3 | 2, 3 | 2 z 3 |
| 4 | 2, 4 | 2 z 4 |
| 5 | 1, 2, 3, 5 | 4 z 5 |
| 6 | 2, 6 | 2 z 6 |
| 7 | 4, 5, 6 | 3 z 7 |
| 8 | 2, 4 | 2 z 8 |
| 9 | 2, 3, 8, 9 | 4 z 9 |
| 10 | 2, 6, 8, 10 | 4 z 10 |

## k) Plave mýdlo

Jediné říkadlo, u něhož výsledek určuje dítě, na které padne poslední slovo („…jakou barvu asi má?“): řekne barvu a ta se odpočítá od dalšího dítěte, buď po slabikách, nebo po písmenech (každé písmeno zvlášť, „ou“ = 2). Tázané dítě a = ((k−1) mod n)+1, vypadne pozice ((a−1+L) mod n)+1; tázaný vyřadí sám sebe právě když L je dělitelné n. Seznam 15 barev je náš výběr.

| barva | akuzativ | slabik | písmen |
|---|---|---|---|
| bílá | bílou | 2 | 5 |
| černá | černou | 2 | 6 |
| červená | červenou | 3 | 8 |
| modrá | modrou | 2 | 6 |
| zelená | zelenou | 3 | 7 |
| žlutá | žlutou | 2 | 6 |
| hnědá | hnědou | 2 | 6 |
| šedá | šedou | 2 | 5 |
| růžová | růžovou | 3 | 7 |
| fialová | fialovou | 4 | 8 |
| oranžová | oranžovou | 4 | 9 |
| zlatá | zlatou | 2 | 6 |
| stříbrná | stříbrnou | 3 | 9 |
| tyrkysová | tyrkysovou | 4 | 10 |
| béžová | béžovou | 3 | 7 |

### Pevná část: slabiky (k = 15)

| n | tázaná pozice | slabikování: dosažitelné pozice | slabikování: kolik | slabikování: barvy → sám sebe | hláskování: dosažitelné pozice | hláskování: kolik | hláskování: barvy → sám sebe |
|---|---|---|---|---|---|---|---|
| 2 | 1 | 1, 2 | 2 z 2 | bílá, černá, modrá, žlutá, hnědá, šedá, fialová, oranžová, zlatá, tyrkysová | 1, 2 | 2 z 2 | černá, červená, modrá, žlutá, hnědá, fialová, zlatá, tyrkysová |
| 3 | 3 | 1, 2, 3 | 3 z 3 | červená, zelená, růžová, stříbrná, béžová | 1, 2, 3 | 3 z 3 | černá, modrá, žlutá, hnědá, oranžová, zlatá, stříbrná |
| 4 | 3 | 1, 2, 3 | 3 z 4 | fialová, oranžová, tyrkysová | 1, 2, 3, 4 | 4 z 4 | červená, fialová |
| 5 | 5 | 2, 3, 4 | 3 z 5 | žádná | 1, 2, 3, 4, 5 | 5 z 5 | bílá, šedá, tyrkysová |
| 6 | 3 | 1, 5, 6 | 3 z 6 | žádná | 1, 2, 3, 4, 5, 6 | 6 z 6 | černá, modrá, žlutá, hnědá, zlatá |
| 7 | 1 | 3, 4, 5 | 3 z 7 | žádná | 1, 2, 3, 4, 6, 7 | 6 z 7 | zelená, růžová, béžová |
| 8 | 7 | 1, 2, 3 | 3 z 8 | žádná | 1, 4, 5, 6, 7, 8 | 6 z 8 | červená, fialová |
| 9 | 6 | 1, 8, 9 | 3 z 9 | žádná | 2, 3, 4, 5, 6, 7 | 6 z 9 | oranžová, stříbrná |
| 10 | 5 | 7, 8, 9 | 3 z 10 | žádná | 1, 2, 3, 4, 5, 10 | 6 z 10 | tyrkysová |

Vypadlá pozice pro každou barvu, slabikování:

| barva | n=2 | n=3 | n=4 | n=5 | n=6 | n=7 | n=8 | n=9 | n=10 |
|---|---|---|---|---|---|---|---|---|---|
| bílá | 1 | 2 | 1 | 2 | 5 | 3 | 1 | 8 | 7 |
| černá | 1 | 2 | 1 | 2 | 5 | 3 | 1 | 8 | 7 |
| červená | 2 | 3 | 2 | 3 | 6 | 4 | 2 | 9 | 8 |
| modrá | 1 | 2 | 1 | 2 | 5 | 3 | 1 | 8 | 7 |
| zelená | 2 | 3 | 2 | 3 | 6 | 4 | 2 | 9 | 8 |
| žlutá | 1 | 2 | 1 | 2 | 5 | 3 | 1 | 8 | 7 |
| hnědá | 1 | 2 | 1 | 2 | 5 | 3 | 1 | 8 | 7 |
| šedá | 1 | 2 | 1 | 2 | 5 | 3 | 1 | 8 | 7 |
| růžová | 2 | 3 | 2 | 3 | 6 | 4 | 2 | 9 | 8 |
| fialová | 1 | 1 | 3 | 4 | 1 | 5 | 3 | 1 | 9 |
| oranžová | 1 | 1 | 3 | 4 | 1 | 5 | 3 | 1 | 9 |
| zlatá | 1 | 2 | 1 | 2 | 5 | 3 | 1 | 8 | 7 |
| stříbrná | 2 | 3 | 2 | 3 | 6 | 4 | 2 | 9 | 8 |
| tyrkysová | 1 | 1 | 3 | 4 | 1 | 5 | 3 | 1 | 9 |
| béžová | 2 | 3 | 2 | 3 | 6 | 4 | 2 | 9 | 8 |

Vypadlá pozice pro každou barvu, hláskování:

| barva | n=2 | n=3 | n=4 | n=5 | n=6 | n=7 | n=8 | n=9 | n=10 |
|---|---|---|---|---|---|---|---|---|---|
| bílá | 2 | 2 | 4 | 5 | 2 | 6 | 4 | 2 | 10 |
| černá | 1 | 3 | 1 | 1 | 3 | 7 | 5 | 3 | 1 |
| červená | 1 | 2 | 3 | 3 | 5 | 2 | 7 | 5 | 3 |
| modrá | 1 | 3 | 1 | 1 | 3 | 7 | 5 | 3 | 1 |
| zelená | 2 | 1 | 2 | 2 | 4 | 1 | 6 | 4 | 2 |
| žlutá | 1 | 3 | 1 | 1 | 3 | 7 | 5 | 3 | 1 |
| hnědá | 1 | 3 | 1 | 1 | 3 | 7 | 5 | 3 | 1 |
| šedá | 2 | 2 | 4 | 5 | 2 | 6 | 4 | 2 | 10 |
| růžová | 2 | 1 | 2 | 2 | 4 | 1 | 6 | 4 | 2 |
| fialová | 1 | 2 | 3 | 3 | 5 | 2 | 7 | 5 | 3 |
| oranžová | 2 | 3 | 4 | 4 | 6 | 3 | 8 | 6 | 4 |
| zlatá | 1 | 3 | 1 | 1 | 3 | 7 | 5 | 3 | 1 |
| stříbrná | 2 | 3 | 4 | 4 | 6 | 3 | 8 | 6 | 4 |
| tyrkysová | 1 | 1 | 1 | 5 | 1 | 4 | 1 | 7 | 5 |
| béžová | 2 | 1 | 2 | 2 | 4 | 1 | 6 | 4 | 2 |

### Pevná část: doby (k = 8)

| n | tázaná pozice | slabikování: dosažitelné pozice | slabikování: kolik | slabikování: barvy → sám sebe | hláskování: dosažitelné pozice | hláskování: kolik | hláskování: barvy → sám sebe |
|---|---|---|---|---|---|---|---|
| 2 | 2 | 1, 2 | 2 z 2 | bílá, černá, modrá, žlutá, hnědá, šedá, fialová, oranžová, zlatá, tyrkysová | 1, 2 | 2 z 2 | černá, červená, modrá, žlutá, hnědá, fialová, zlatá, tyrkysová |
| 3 | 2 | 1, 2, 3 | 3 z 3 | červená, zelená, růžová, stříbrná, béžová | 1, 2, 3 | 3 z 3 | černá, modrá, žlutá, hnědá, oranžová, zlatá, stříbrná |
| 4 | 4 | 2, 3, 4 | 3 z 4 | fialová, oranžová, tyrkysová | 1, 2, 3, 4 | 4 z 4 | červená, fialová |
| 5 | 3 | 1, 2, 5 | 3 z 5 | žádná | 1, 2, 3, 4, 5 | 5 z 5 | bílá, šedá, tyrkysová |
| 6 | 2 | 4, 5, 6 | 3 z 6 | žádná | 1, 2, 3, 4, 5, 6 | 6 z 6 | černá, modrá, žlutá, hnědá, zlatá |
| 7 | 1 | 3, 4, 5 | 3 z 7 | žádná | 1, 2, 3, 4, 6, 7 | 6 z 7 | zelená, růžová, béžová |
| 8 | 8 | 2, 3, 4 | 3 z 8 | žádná | 1, 2, 5, 6, 7, 8 | 6 z 8 | červená, fialová |
| 9 | 8 | 1, 2, 3 | 3 z 9 | žádná | 4, 5, 6, 7, 8, 9 | 6 z 9 | oranžová, stříbrná |
| 10 | 8 | 1, 2, 10 | 3 z 10 | žádná | 3, 4, 5, 6, 7, 8 | 6 z 10 | tyrkysová |

Vypadlá pozice pro každou barvu, slabikování:

| barva | n=2 | n=3 | n=4 | n=5 | n=6 | n=7 | n=8 | n=9 | n=10 |
|---|---|---|---|---|---|---|---|---|---|
| bílá | 2 | 1 | 2 | 5 | 4 | 3 | 2 | 1 | 10 |
| černá | 2 | 1 | 2 | 5 | 4 | 3 | 2 | 1 | 10 |
| červená | 1 | 2 | 3 | 1 | 5 | 4 | 3 | 2 | 1 |
| modrá | 2 | 1 | 2 | 5 | 4 | 3 | 2 | 1 | 10 |
| zelená | 1 | 2 | 3 | 1 | 5 | 4 | 3 | 2 | 1 |
| žlutá | 2 | 1 | 2 | 5 | 4 | 3 | 2 | 1 | 10 |
| hnědá | 2 | 1 | 2 | 5 | 4 | 3 | 2 | 1 | 10 |
| šedá | 2 | 1 | 2 | 5 | 4 | 3 | 2 | 1 | 10 |
| růžová | 1 | 2 | 3 | 1 | 5 | 4 | 3 | 2 | 1 |
| fialová | 2 | 3 | 4 | 2 | 6 | 5 | 4 | 3 | 2 |
| oranžová | 2 | 3 | 4 | 2 | 6 | 5 | 4 | 3 | 2 |
| zlatá | 2 | 1 | 2 | 5 | 4 | 3 | 2 | 1 | 10 |
| stříbrná | 1 | 2 | 3 | 1 | 5 | 4 | 3 | 2 | 1 |
| tyrkysová | 2 | 3 | 4 | 2 | 6 | 5 | 4 | 3 | 2 |
| béžová | 1 | 2 | 3 | 1 | 5 | 4 | 3 | 2 | 1 |

Vypadlá pozice pro každou barvu, hláskování:

| barva | n=2 | n=3 | n=4 | n=5 | n=6 | n=7 | n=8 | n=9 | n=10 |
|---|---|---|---|---|---|---|---|---|---|
| bílá | 1 | 1 | 1 | 3 | 1 | 6 | 5 | 4 | 3 |
| černá | 2 | 2 | 2 | 4 | 2 | 7 | 6 | 5 | 4 |
| červená | 2 | 1 | 4 | 1 | 4 | 2 | 8 | 7 | 6 |
| modrá | 2 | 2 | 2 | 4 | 2 | 7 | 6 | 5 | 4 |
| zelená | 1 | 3 | 3 | 5 | 3 | 1 | 7 | 6 | 5 |
| žlutá | 2 | 2 | 2 | 4 | 2 | 7 | 6 | 5 | 4 |
| hnědá | 2 | 2 | 2 | 4 | 2 | 7 | 6 | 5 | 4 |
| šedá | 1 | 1 | 1 | 3 | 1 | 6 | 5 | 4 | 3 |
| růžová | 1 | 3 | 3 | 5 | 3 | 1 | 7 | 6 | 5 |
| fialová | 2 | 1 | 4 | 1 | 4 | 2 | 8 | 7 | 6 |
| oranžová | 1 | 2 | 1 | 2 | 5 | 3 | 1 | 8 | 7 |
| zlatá | 2 | 2 | 2 | 4 | 2 | 7 | 6 | 5 | 4 |
| stříbrná | 1 | 2 | 1 | 2 | 5 | 3 | 1 | 8 | 7 |
| tyrkysová | 2 | 3 | 2 | 3 | 6 | 4 | 2 | 9 | 8 |
| béžová | 1 | 3 | 3 | 5 | 3 | 1 | 7 | 6 | 5 |

### Pevná část: slova (k = 8)

| n | tázaná pozice | slabikování: dosažitelné pozice | slabikování: kolik | slabikování: barvy → sám sebe | hláskování: dosažitelné pozice | hláskování: kolik | hláskování: barvy → sám sebe |
|---|---|---|---|---|---|---|---|
| 2 | 2 | 1, 2 | 2 z 2 | bílá, černá, modrá, žlutá, hnědá, šedá, fialová, oranžová, zlatá, tyrkysová | 1, 2 | 2 z 2 | černá, červená, modrá, žlutá, hnědá, fialová, zlatá, tyrkysová |
| 3 | 2 | 1, 2, 3 | 3 z 3 | červená, zelená, růžová, stříbrná, béžová | 1, 2, 3 | 3 z 3 | černá, modrá, žlutá, hnědá, oranžová, zlatá, stříbrná |
| 4 | 4 | 2, 3, 4 | 3 z 4 | fialová, oranžová, tyrkysová | 1, 2, 3, 4 | 4 z 4 | červená, fialová |
| 5 | 3 | 1, 2, 5 | 3 z 5 | žádná | 1, 2, 3, 4, 5 | 5 z 5 | bílá, šedá, tyrkysová |
| 6 | 2 | 4, 5, 6 | 3 z 6 | žádná | 1, 2, 3, 4, 5, 6 | 6 z 6 | černá, modrá, žlutá, hnědá, zlatá |
| 7 | 1 | 3, 4, 5 | 3 z 7 | žádná | 1, 2, 3, 4, 6, 7 | 6 z 7 | zelená, růžová, béžová |
| 8 | 8 | 2, 3, 4 | 3 z 8 | žádná | 1, 2, 5, 6, 7, 8 | 6 z 8 | červená, fialová |
| 9 | 8 | 1, 2, 3 | 3 z 9 | žádná | 4, 5, 6, 7, 8, 9 | 6 z 9 | oranžová, stříbrná |
| 10 | 8 | 1, 2, 10 | 3 z 10 | žádná | 3, 4, 5, 6, 7, 8 | 6 z 10 | tyrkysová |

Vypadlá pozice pro každou barvu, slabikování:

| barva | n=2 | n=3 | n=4 | n=5 | n=6 | n=7 | n=8 | n=9 | n=10 |
|---|---|---|---|---|---|---|---|---|---|
| bílá | 2 | 1 | 2 | 5 | 4 | 3 | 2 | 1 | 10 |
| černá | 2 | 1 | 2 | 5 | 4 | 3 | 2 | 1 | 10 |
| červená | 1 | 2 | 3 | 1 | 5 | 4 | 3 | 2 | 1 |
| modrá | 2 | 1 | 2 | 5 | 4 | 3 | 2 | 1 | 10 |
| zelená | 1 | 2 | 3 | 1 | 5 | 4 | 3 | 2 | 1 |
| žlutá | 2 | 1 | 2 | 5 | 4 | 3 | 2 | 1 | 10 |
| hnědá | 2 | 1 | 2 | 5 | 4 | 3 | 2 | 1 | 10 |
| šedá | 2 | 1 | 2 | 5 | 4 | 3 | 2 | 1 | 10 |
| růžová | 1 | 2 | 3 | 1 | 5 | 4 | 3 | 2 | 1 |
| fialová | 2 | 3 | 4 | 2 | 6 | 5 | 4 | 3 | 2 |
| oranžová | 2 | 3 | 4 | 2 | 6 | 5 | 4 | 3 | 2 |
| zlatá | 2 | 1 | 2 | 5 | 4 | 3 | 2 | 1 | 10 |
| stříbrná | 1 | 2 | 3 | 1 | 5 | 4 | 3 | 2 | 1 |
| tyrkysová | 2 | 3 | 4 | 2 | 6 | 5 | 4 | 3 | 2 |
| béžová | 1 | 2 | 3 | 1 | 5 | 4 | 3 | 2 | 1 |

Vypadlá pozice pro každou barvu, hláskování:

| barva | n=2 | n=3 | n=4 | n=5 | n=6 | n=7 | n=8 | n=9 | n=10 |
|---|---|---|---|---|---|---|---|---|---|
| bílá | 1 | 1 | 1 | 3 | 1 | 6 | 5 | 4 | 3 |
| černá | 2 | 2 | 2 | 4 | 2 | 7 | 6 | 5 | 4 |
| červená | 2 | 1 | 4 | 1 | 4 | 2 | 8 | 7 | 6 |
| modrá | 2 | 2 | 2 | 4 | 2 | 7 | 6 | 5 | 4 |
| zelená | 1 | 3 | 3 | 5 | 3 | 1 | 7 | 6 | 5 |
| žlutá | 2 | 2 | 2 | 4 | 2 | 7 | 6 | 5 | 4 |
| hnědá | 2 | 2 | 2 | 4 | 2 | 7 | 6 | 5 | 4 |
| šedá | 1 | 1 | 1 | 3 | 1 | 6 | 5 | 4 | 3 |
| růžová | 1 | 3 | 3 | 5 | 3 | 1 | 7 | 6 | 5 |
| fialová | 2 | 1 | 4 | 1 | 4 | 2 | 8 | 7 | 6 |
| oranžová | 1 | 2 | 1 | 2 | 5 | 3 | 1 | 8 | 7 |
| zlatá | 2 | 2 | 2 | 4 | 2 | 7 | 6 | 5 | 4 |
| stříbrná | 1 | 2 | 1 | 2 | 5 | 3 | 1 | 8 | 7 |
| tyrkysová | 2 | 3 | 2 | 3 | 6 | 4 | 2 | 9 | 8 |
| béžová | 1 | 3 | 3 | 5 | 3 | 1 | 7 | 6 | 5 |

