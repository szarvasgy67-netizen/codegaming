# tasks.py - A Fintech & Webshop Masterclass Adatbankja (1/2 rész)

ARCHITECTURE_GUIDE = {
    "🐍 Streamlit / Python kód átlátása (30 mp)": {
        "lepesek": [
            "1. Keresd a `st.session_state` sorokat: Ez az app 'memóriája', itt tárolja a pontokat és állapotokat.",
            "2. Keresd a `def ...():` blokkokat: Ezek a háttérben dolgozó 'gépezetek' (adatbetöltés, számítások).",
            "3. Keresd a `st.tabs` és `st.columns` sorokat: Ez a 'kirakat' (elrendezés), itt dől el, mit lát a felhasználó."
        ],
        "pelda": """# Mindig ezt a 3 blokkot keresd egy idegen app.py-ban:
if 'pontszam' not in st.session_state: st.session_state.pontszam = 0  # 1. Memória
def szamolas(x): return x * 1.27                                      # 2. Gépezet
st.metric("Eredmény", szamolas(1000))                                 # 3. Kirakat"""
    },
    "🗄️ Óriási SQL lekérdezés visszafejtése": {
        "lepesek": [
            "1. NE felülről olvasd! Ugorj a `FROM` és `JOIN` sorokra: Melyik táblákból jön az adat?",
            "2. Nézd meg a `WHERE` feltételt: Milyen sorokat dobtunk ki rögtön az elején?",
            "3. Keresd a `GROUP BY`-t: Mi alapján raktuk kupacokba az adatokat?",
            "4. Legvégül nézd a `SELECT` sort: Mit írunk ki a képernyőre?"
        ],
        "pelda": """-- Olvasási sorrend: (2) FROM/JOIN -> (3) WHERE -> (4) GROUP BY -> (1) SELECT
SELECT u.nev, SUM(t.osszeg_huf)       -- 4. Mit mutatunk?
FROM tranzakciok t                    -- 1. Honnan?
JOIN ugyfelek u ON t.ugyfel_id = u.id -- 1. Mivel kötve?
WHERE t.statusz = 'Sikeres'           -- 2. Mit tartunk meg?
GROUP BY u.nev;                       -- 3. Mi szerint összesítünk?"""
    },
    "📊 Power BI riport átlátása": {
        "lepesek": [
            "1. Nyisd meg a Model nézetet (bal oldali 3. ikon): Nézd meg a nyilakat (1 -> *) a táblák között!",
            "2. Keresd a számológép ikonnal jelölt Measure-öket: Ezek a DAX képletek (az üzleti logika).",
            "3. Nézd meg a Slicereket (szűrőket) a riporton: Ezek határozzák meg a Filter Context-et."
        ],
        "pelda": """-- Ha ezt látod egy Power BI fájlban, már érted a lényegét:
VIP Bevetel = CALCULATE(SUM(Tranzakciok[osszeg_huf]), Ugyfelek[szint] = "VIP")"""
    }
}

LEGO_PILLARS = {
    "1. Változók és Típusok (Adattárolás)": {
        "java": 'int ar = 15000;\ndouble afa = 0.27;\nString nev = "Kovács Anna";\nboolean aktiv = true;',
        "sql": "CREATE TABLE termekek (ar INT, nev VARCHAR(100), aktiv BOOLEAN);",
        "python": 'ar = 15000\nafa = 0.27\nnev = "Kovács Anna"\naktiv = True',
        "dax": "NettoAr = VAR Brutto = 15000 RETURN Brutto / 1.27",
        "xray": "A változó egy felcímkézett doboz a memóriában. A Java és az SQL előre megköveteli a doboz típusát, a Python magától kitalálja."
    },
    "2. Feltételek: IF / ELSE (Döntéshozatal)": {
        "java": 'if (osszeg > 200000) {\n    szint = "VIP";\n} else {\n    szint = "Normál";\n}',
        "sql": "SELECT CASE WHEN osszeg_huf > 200000 THEN 'VIP' ELSE 'Normál' END FROM tranzakciok;",
        "python": 'szint = "VIP" if osszeg > 200000 else "Normál"',
        "dax": 'UgyfelSzint = IF(Tranzakciok[osszeg_huf] > 200000, "VIP", "Normál")',
        "xray": "A programozás 80%-a elágazásokból áll: HA a feltétel igaz, az első ág fut le, KÜLÖNBEN a második."
    },
    "3. Ciklusok és Vektorizáció (Ismétlés)": {
        "java": 'for (int ar : arak) {\n    System.out.println(ar * 1.27);\n}',
        "sql": "-- Az SQL nem ciklusban, hanem egyszerre az egész táblán dolgozik:\nUPDATE termekek SET ar = ar * 1.27;",
        "python": "# Pandas vektorizáció (100x gyorsabb a ciklusnál):\ndf['brutto'] = df['osszeg_huf'] * 1.27",
        "dax": "BruttoBevetel = SUMX(Tranzakciok, Tranzakciok[osszeg_huf] * 1.27)",
        "xray": "A ciklus végigmegy egy lista elemein. Adatelemzésben (SQL, Pandas, DAX) mindig táblázatos műveletet használunk kézi ciklus helyett."
    },
    "4. Függvények / Metódusok (Gépezetek)": {
        "java": "public double afaSzamitas(double netto) {\n    return netto * 1.27;\n}",
        "sql": "SELECT AVG(osszeg_huf) AS atlag, COUNT(*) AS darab FROM tranzakciok;",
        "python": "def afa_szamitas(netto):\n    return netto * 1.27",
        "dax": "AtlagKosar = AVERAGE(Tranzakciok[osszeg_huf])",
        "xray": "A függvény egy újrahasznosítható gépezet: kap egy bemenetet, átalakítja, és visszaadja (`return`) az eredményt."
    },
    "5. Táblák összekapcsolása (JOIN / Merge)": {
        "java": "// Java-ban objektum-hivatkozással kötjük össze őket:\nString ugyfelNev = tranzakcio.getUgyfel().getNev();",
        "sql": "SELECT t.id, u.nev FROM tranzakciok t INNER JOIN ugyfelek u ON t.ugyfel_id = u.id;",
        "python": "merged = pd.merge(df_tranzakciok, df_ugyfelek, on='ugyfel_id', how='inner')",
        "dax": "-- Power BI-ban a Model nézetben húzott nyíl + RELATED():\nUgyfelNev = RELATED(Ugyfelek[nev])",
        "xray": "Sosem tárolunk mindent egyetlen óriási táblában. Külön táblákba tesszük az ügyfeleket és a rendeléseket, és ID alapján kapcsoljuk össze őket."
    },
    "6. Hibakezelés (TRY / CATCH)": {
        "java": 'try {\n    int x = 100 / 0;\n} catch (Exception e) {\n    System.out.println("Hiba elkapva!");\n}',
        "sql": "-- SQL-ben COALESCE-szal védjük ki a NULL (üres) értékeket:\nSELECT COALESCE(osszeg_huf, 0) FROM tranzakciok;",
        "python": 'try:\n    x = 100 / 0\nexcept ZeroDivisionError:\n    print("Hiba elkapva, a program fut tovább!")',
        "dax": "-- DAX-ban a DIVIDE() függvény véd a nullával osztástól:\nArany = DIVIDE([Nyereseg], [Bevetel], 0)",
        "xray": "A hibakezelés megakadályozza, hogy egy váratlan adat (pl. nulla vagy üres mező) miatt összeomoljon az egész rendszer."
    }
}
# tasks.py - A Fintech & Webshop Masterclass Adatbankja (2/2 rész)

MYSTERY_CASES = [
    {
        "cim": "1. Helyszín: Java fizetési kapu (Típushiba)",
        "leiras": "A webshop pénztára küldte az utalást a banknak, de a Java modul elutasította.",
        "opciok": [
            "A) double osszeg = 500000.00;",
            'B) int tranzakcioId = "106";',
            'C) String statusz = "Függőben";'
        ],
        "helyes": "B)",
        "magyarazat": "Az `int` csak egész számot vár, de idézőjelek közé téve a Java szövegnek (`String`) látja, ezért eldobja a kérést."
    },
    {
        "cim": "2. Helyszín: SQL adatbázis (OR csapda)",
        "leiras": "A könyvelő csak a sikeres utalásokat kérte, de a 'Függőben' lévő tétel is bekerült.",
        "opciok": [
            "A) SELECT * FROM tranzakciok WHERE statusz = 'Sikeres' AND osszeg_huf > 0;",
            "B) SELECT * FROM tranzakciok WHERE statusz = 'Sikeres' OR kategoria = 'Utalás';",
            "C) SELECT SUM(osszeg_huf) FROM tranzakciok WHERE statusz = 'Sikeres';"
        ],
        "helyes": "B)",
        "magyarazat": "Az `OR` (VAGY) miatt minden olyan sort behúzott, ami 'Utalás' – függetlenül a státusztól."
    },
    {
        "cim": "3. Helyszín: Python Pandas (INNER JOIN adatvesztés)",
        "leiras": "Összekapcsoltad a tranzakciókat az ügyfelekkel, és eltűntek sorok.",
        "opciok": [
            "A) `how='inner'` csak a közös kulcsokat tartja meg, a páratlan sorokat eldobja.",
            "B) `pd.merge()` automatikusan törli a nulla értékeket.",
            "C) A Python nem tud ID oszlopra illeszteni."
        ],
        "helyes": "A)",
        "magyarazat": "Belső egyesítésnél (`inner`) kiesnek azok a tételek, amelyeknek nincs párjuk a másik táblában. Használj `how='left'`-et, ha meg akarod tartani a bal oldali tábla sorait."
    },
    {
        "cim": "4. Helyszín: Power BI DAX (Szűrőfelülírás)",
        "leiras": "A vezető rákattint a 'Könyv' szűrőre, de a kártya nem változik.",
        "opciok": [
            "A) A képletben `ALL(Tranzakciok)` szerepel, ami törli a vizuális szűrőket.",
            "B) A `SUM()` függvény nem működik szöveges oszlopon.",
            "C) A Power BI csak óránként frissíti a szűrőket."
        ],
        "helyes": "A)",
        "magyarazat": "Az `ALL(...)` eltávolítja a szűrőkörnyezetet az adott tábláról vagy oszlopról, így a vizuálon beállított szűrő nem érvényesül."
    },
    {
        "cim": "5. Helyszín: SQL összesítés (HAVING vs WHERE)",
        "leiras": "Csak azokat a kategóriákat szeretnéd látni, ahol az összbevétel > 200 000 Ft.",
        "opciok": [
            "A) `WHERE SUM(osszeg_huf) > 200000` a `GROUP BY` előtt.",
            "B) `HAVING SUM(osszeg_huf) > 200000` a `GROUP BY` után.",
            "C) `ORDER BY SUM(osszeg_huf) > 200000`."
        ],
        "helyes": "B)",
        "magyarazat": "Összesített értékekre (`SUM`, `COUNT`, `AVG`) a `GROUP BY` után a `HAVING` záradékkal szűrünk."
    }
]

SABOTAGE_SCENARIOS = [
    {
        "nev": "Minden rendben (Alapállapot)",
        "szint": "ok",
        "hiba": "Nincs hiba – a rendszer stabil.",
        "leiras": "Az adatok és a lekérdezések rendben vannak.",
        "kod": "SELECT * FROM tranzakciok;",
        "nyelv": "sql"
    },
    {
        "nev": "💣 Szabotázs 1: Üres érték (`None` / `NULL`) összeadása Pythonban",
        "szint": "error",
        "hiba": "TypeError: unsupported operand type(s) for +: 'float' and 'NoneType'",
        "leiras": "Hiányzó (`None`) értékre próbáltunk számot ráadni tisztítás nélkül.",
        "kod": "df['osszeg_huf'] = df['osszeg_huf'].fillna(0)\ndf['brutto'] = df['osszeg_huf'] * 1.27",
        "nyelv": "python"
    },
    {
        "nev": "💣 Szabotázs 2: Hiányzó `GROUP BY` SQL-ben",
        "szint": "error",
        "hiba": "OperationalError: misuse of aggregate function SUM()",
        "leiras": "Kategóriaoszlop mellett `SUM()`-ot használtunk csoportosítás nélkül.",
        "kod": "SELECT kategoria, SUM(osszeg_huf) AS osszesen\nFROM tranzakciok\nGROUP BY kategoria;",
        "nyelv": "sql"
    },
    {
        "nev": "💣 Szabotázs 3: `ALL()` csapda Power BI DAX-ban",
        "szint": "warning",
        "hiba": "Torzult riport: a szűrők (Slicers) nem hatnak a mutatóra.",
        "leiras": "Az `ALL` felülírta a felhasználói szűrést; korlátozott szűréssel javítható.",
        "kod": "VIP Bevetel = CALCULATE(\n    SUM(Tranzakciok[osszeg_huf]),\n    Tranzakciok[statusz] = \"Sikeres\"\n)",
        "nyelv": "dax"
    },
    {
        "nev": "💣 Szabotázs 4: Végtelen ciklus Java-ban",
        "szint": "error",
        "hiba": "CPU 100% / Timeout: a ciklus sosem ér véget.",
        "leiras": "A kilépési feltétel vagy a számláló növelése hiányzott a ciklusból.",
        "kod": "for (int i = 0; i < 5; i++) {\n    System.out.println(\"Futás: \" + i);\n}",
        "nyelv": "java"
    }
]

CEO_CRISES = [
    {
        "cim": "Krízis #1: Duplikált kártyaterhelések a webshopban",
        "leiras": "Hálózati újrapróbálkozás miatt több rendelés duplán került be. Hogyan tisztítod a táblát?",
        "opciok": [
            "Opció 1: `df.dropna()` (minden hiányzó mezős sort töröl)",
            "Opció 2: `df.drop_duplicates(subset=['tranzakcio_id'])`",
            "Opció 3: `df.sort_values(by='osszeg_huf')`"
        ],
        "helyes": "Opció 2",
        "koltseg": 45000,
        "hirnev_buko": 30,
        "siker_uzenet": "A duplikált tranzakció-azonosítók kiszűrve, a dupla terhelések megelőzve!",
        "hiba_uzenet": "Rossz művelet: vagy érvényes sorokat dobtál ki, vagy bent maradtak a duplikációk."
    },
    {
        "cim": "Krízis #2: Egész számú osztás (Java)",
        "leiras": "A jutalékszámításnál `5 / 2` eredményeként `2` jött ki `2.5` helyett. Mi a gond?",
        "opciok": [
            "Opció 1: Két `int` (egész szám) osztása egész számot ad; használj `double`-t vagy `BigDecimal`-t.",
            "Opció 2: A `System.out.println` kerekít lefelé.",
            "Opció 3: A Java nem támogatja a tizedes törteket."
        ],
        "helyes": "Opció 1",
        "koltseg": 40000,
        "hirnev_buko": 25,
        "siker_uzenet": "Típusváltással (`double` / `BigDecimal`) pontosan megmaradtak a tizedesek!",
        "hiba_uzenet": "A hibás diagnózis miatt továbbra is pontatlanok maradtak a számítások."
    },
    {
        "cim": "Krízis #3: Túl széles `UPDATE` / `DELETE` SQL-ben",
        "leiras": "A fejlesztő `WHERE` feltétel nélkül futtatott egy `UPDATE` parancsot. Mi a legbiztonságosabb védelem?",
        "opciok": [
            "Opció 1: Tranzakció (`BEGIN` / `ROLLBACK`), előzetes `SELECT` ellenőrzés és pontos `WHERE` kulcs.",
            "Opció 2: Az adatbázis automatikusan visszacsinálja a `WHERE` nélküli módosítást.",
            "Opció 3: Az `UPDATE` nem módosít sorokat, csak új táblát hoz létre."
        ],
        "helyes": "Opció 1",
        "koltseg": 50000,
        "hirnev_buko": 35,
        "siker_uzenet": "Tranzakciós védelemmel és előzetes `SELECT`-tel megelőzted a tömeges adatvesztést!",
        "hiba_uzenet": "A `WHERE` nélküli módosítás az egész táblát érintette."
    }
]
