# tasks.py - A Fintech & Webshop Masterclass Teljes Adatbankja (1/3 rész)

ARCHITECTURE_GUIDE = {
    "🐍 Komplex Streamlit App (Állapot + Cache + UI)": {
        "leiras": "Egy éles Streamlit appban a kód fentről lefelé fut minden kattintáskor. A trükk: szétválasztani a memóriát, a nehéz számításokat és a kirakatot.",
        "pelda": """import streamlit as st
import pandas as pd

# 1. MEMÓRIA (Session State) - Ezt nem törli a kattintás
if "kosar" not in st.session_state:
    st.session_state.kosar = []

# 2. GÉPEZET (Cache) - Csak egyszer fut le, nem lassítja az appot
@st.cache_data(ttl=3600)
def adatok_betoltese(fajl):
    df = pd.read_csv(fajl)
    return df[df["statusz"] == "Aktiv"]

# 3. ESEMÉNYKEZELŐ (Callback) - Gombnyomásra lefutó logika
def hozzaad(termek):
    st.session_state.kosar.append(termek)

# 4. KIRAKAT (Layout & Widgetek) - Amit a felhasználó lát
df = adatok_betoltese("termekek.csv")
col1, col2 = st.columns([2, 1])
with col1:
    valasztott = st.selectbox("Termék:", df["nev"])
    st.button("Kosárba", on_click=hozzaad, args=(valasztott,))
with col2:
    st.metric("Kosár tartalma", f"{len(st.session_state.kosar)} db")""",
        "terkep": {
            "🧠 1. Memória (`st.session_state`)": "Sorok: 5-6. Mivel a Streamlit minden kattintáskor újrafuttatja az egész fájlt, csak az marad meg, amit ide mentesz.",
            "⚙️ 2. Gyorsítótár (`@st.cache_data`)": "Sorok: 9-12. Megakadályozza, hogy minden gombnyomásnál újra beolvassa a CSV-t vagy az adatbázist.",
            "⚡ 3. Esemény (`on_click` callback)": "Sorok: 15-16 és 22. A gombnyomás pillanatában lefutó függvény, még mielőtt az oldal újrarajzolódna.",
            "🖼️ 4. Kirakat (`st.columns`, `metric`)": "Sorok: 19-24. A vizuális elrendezés. Mindig a fájl alján van, miután az adatok már elkészültek."
        },
        "kviz_kerdes": "Mi történne, ha kivennénk a `@st.cache_data` dekorátort a 9. sorból?",
        "kviz_opciok": [
            "A) Minden egyes gombnyomáskor újra beolvasná a teljes CSV fájlt, és belassulna az app.",
            "B) Nem jelenne meg a `st.selectbox` a képernyőn.",
            "C) Kiürülne a `st.session_state.kosar` lista."
        ],
        "kviz_helyes": "A)",
        "kviz_magyarazat": "Cache nélkül a Streamlit minden interakciónál újra lefuttatja a fájl olvasását."
    },

    "☕ Komplex Java Backend (Spring Boot Rétegek)": {
        "leiras": "A vállalati Java kódokban (pl. Spring Boot) sosem ömlesztjük egy helyre a kódot. Három fő réteget keress: Controller (kapu), Service (agy), Repository (adatbázis).",
        "pelda": """@RestController
@RequestMapping("/api/utalas")
public class UtalasController {

    private final UtalasService service; // Függőség befecskendezése

    public UtalasController(UtalasService service) {
        this.service = service;
    }

    // 1. BELÉPÉSI PONT (API Végpont)
    @PostMapping("/inditas")
    public ResponseEntity<String> utalasInditas(@RequestBody UtalasKeres keres) {
        // 2. VALIDÁCIÓ (Első védelmi vonal)
        if (keres.getOsszeg() <= 0) {
            return ResponseEntity.badRequest().body("Hibás összeg!");
        }
        // 3. ÜZLETI LOGIKA HÍVÁSA (A tényleges munka átadása)
        boolean siker = service.tranzakcioVegrehajtas(keres);
        return siker ? ResponseEntity.ok("Sikeres") : ResponseEntity.status(500).build();
    }
}""",
        "terkep": {
            "🚪 1. API Kapu (`@RestController`, `@PostMapping`)": "Sorok: 1-2 és 12-13. Ez köti össze a külvilágot (webshop/mobilapp) a Java szerverrel a `/api/utalas/inditas` címen.",
            "📦 2. Bejövő adat (`@RequestBody`)": "Sor: 13. A webshop által küldött JSON csomagot automatikusan Java objektummá (`UtalasKeres`) alakítja.",
            "🛡️ 3. Validáció (`if (osszeg <= 0)`)": "Sorok: 15-17. Azonnal visszadobja a hibás kérést (`400 Bad Request`), mielőtt még terhelné az adatbázist.",
            "🧠 4. Üzleti logika (`service.tranzakcio...`)": "Sor: 19. A Controller csak forgalomirányító; a valódi banki szabályokat a `Service` osztály végzi el."
        },
        "kviz_kerdes": "Hol történik a tényleges banki egyenleg-ellenőrzés és levonás ebben a kódban?",
        "kviz_opciok": [
            "A) A `@PostMapping` annotációban.",
            "B) Az `UtalasService` osztály `tranzakcioVegrehajtas` metódusában (19. sor).",
            "C) A `ResponseEntity.badRequest()` hívásban."
        ],
        "kviz_helyes": "B)",
        "kviz_magyarazat": "A Controller csak fogadja és ellenőrzi a kérést, a valódi üzleti folyamatot mindig a Service réteg végzi."
    },

    "🗄️ Komplex SQL (CTE + JOIN + Ablakfüggvény)": {
        "leiras": "Egy 20 soros SQL-t sosem felülről olvasunk! Keresd a `WITH` blokkokat (ideiglenes táblák), a `FROM/JOIN` kapcsolatokat és az `OVER(...)` ablakfüggvényeket.",
        "pelda": """-- 1. LÉPÉS: Ideiglenes tábla (CTE) a tiszta adatoknak
WITH AktivUgyfelek AS (
    SELECT ugyfel_id, nev, szint
    FROM ugyfelek
    WHERE statusz = 'Aktiv'
)
-- 2. LÉPÉS: Fő lekérdezés és rangsorolás
SELECT 
    u.nev,
    t.kategoria,
    t.osszeg_huf,
    -- Ablakfüggvény: Ügyfelenkénti összköltés sorok összevonása nélkül!
    SUM(t.osszeg_huf) OVER(PARTITION BY u.ugyfel_id) AS ugyfel_osszkoltes
FROM tranzakciok t
INNER JOIN AktivUgyfelek u ON t.ugyfel_id = u.ugyfel_id
WHERE t.datum >= '2026-01-01'
ORDER BY ugyfel_osszkoltes DESC;""",
        "terkep": {
            "📦 1. Ideiglenes tábla (`WITH AktivUgyfelek AS`)": "Sorok: 2-6. Előszűri az ügyfeleket, hogy a fő lekérdezés már csak az aktívakkal dolgozzon (olvashatóbb, mint az al-lekérdezés).",
            "🔗 2. Táblakapcsolat (`FROM` + `INNER JOIN`)": "Sorok: 14-15. Összeköti a tranzakciókat az előszűrt aktív ügyfelekkel az `ugyfel_id` mentén.",
            "🪟 3. Ablakfüggvény (`SUM(...) OVER(PARTITION BY...)`)": "Sor: 13. Kiszámolja az ügyfél összes költését úgy, hogy közben megtartja az egyes tranzakciók részletes sorait (`GROUP BY` nélkül!).",
            "🎯 4. Időszaki szűrés és rendezés (`WHERE`, `ORDER BY`)": "Sorok: 16-17. Csak a 2026-os tételeket hagyja meg, és a legnagyobb költőket teszi előre."
        },
        "kviz_kerdes": "Miért nincs `GROUP BY` ebben a lekérdezésben, pedig használunk `SUM()` függvényt?",
        "kviz_opciok": [
            "A) Mert a `WITH` blokk helyettesíti a csoportosítást.",
            "B) Mert az `OVER(PARTITION BY ...)` ablakfüggvény soronként számol összesítést, nem vonja össze a sorokat.",
            "C) Mert az SQLite nem támogatja a `GROUP BY`-t."
        ],
        "kviz_helyes": "B)",
        "kviz_magyarazat": "Az `OVER(PARTITION BY ...)` a modern SQL egyik legerősebb eszköze: megmaradnak az egyedi tranzakciók, mégis látod mellettük az ügyfél teljes összegét."
    },

    "📊 Komplex Power BI DAX (CALCULATE + Szűrőmódosítás)": {
        "leiras": "A DAX képletek lelke a Filter Context (szűrőkörnyezet). Ha bonyolult DAX-ot látsz, mindig belülről kifelé olvasd, és keresd a `CALCULATE` függvényt!",
        "pelda": """VIP Reszesedes % = 
-- 1. VÁLTOZÓK (VAR): Részeredmények tárolása a gyorsaságért
VAR VipBevetel = 
    CALCULATE(
        SUM(Tranzakciok[osszeg_huf]),
        Ugyfelek[szint] = "VIP",          -- Szűrő hozzáadása
        ALL(Tranzakciok[kategoria])        -- Kategória szűrő törlése!
    )
VAR TeljesBevetel = 
    CALCULATE(
        SUM(Tranzakciok[osszeg_huf]),
        REMOVEFILTERS(Ugyfelek)            -- Minden ügyfélszűrő törlése
    )
-- 2. VÉGEREDMÉNY (RETURN): Biztonságos osztás
RETURN
    DIVIDE(VipBevetel, TeljesBevetel, 0)""",
        "terkep": {
            "📌 1. Változók (`VAR` és `RETURN`)": "Sorok: 3, 9, 15. Szétdarabolja a bonyolult képletet olvasható részekre, és gyorsítja a számítást.",
            "🎛️ 2. Kontextus-módosító (`CALCULATE`)": "Sorok: 4 és 10. A DAX legfontosabb függvénye: felülírja a riporton beállított szűrőket a számítás erejéig.",
            "🧹 3. Szűrőtörlés (`ALL` / `REMOVEFILTERS`)": "Sorok: 7 és 12. Figyelmen kívül hagyja a felhasználó által kiválasztott kategóriát, hogy megkapjuk a teljes tortát a nevezőhöz.",
            "🛡️ 4. Biztonságos osztás (`DIVIDE(..., 0)`)": "Sor: 16. Ha a teljes bevétel 0 lenne, nem dob `Infinity` hibát, hanem szépen 0-t ad vissza."
        },
        "kviz_kerdes": "Miért van szükség a `REMOVEFILTERS(Ugyfelek)` sorra a `TeljesBevetel` változóban?",
        "kviz_opciok": [
            "A) Különben a nevező is csak a VIP ügyfelekre szűrne, így az arány mindig 100% lenne.",
            "B) Mert a `DIVIDE` függvény csak így fogadja el a változót.",
            "C) Törli a hibás sorokat az adatmodellből."
        ],
        "kviz_helyes": "A)",
        "kviz_magyarazat": "Ahhoz, hogy a VIP bevételt a teljes cég bevételéhez viszonyítsuk, a nevezőből ki kell kapcsolni az ügyfélszint szerinti szűrést."
    }
}
# tasks.py - 2/3 rész (LEGO_PILLARS)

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
# tasks.py - 3/3 rész (MYSTERY_CASES, SABOTAGE_SCENARIOS, CEO_CRISES)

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
        "kod": 'VIP Bevetel = CALCULATE(\n    SUM(Tranzakciok[osszeg_huf]),\n    Tranzakciok[statusz] = "Sikeres"\n)',
        "nyelv": "dax"
    },
    {
        "nev": "💣 Szabotázs 4: Végtelen ciklus Java-ban",
        "szint": "error",
        "hiba": "CPU 100% / Timeout: a ciklus sosem ér véget.",
        "leiras": "A kilépési feltétel vagy a számláló növelése hiányzott a ciklusból.",
        "kod": 'for (int i = 0; i < 5; i++) {\n    System.out.println("Futás: " + i);\n}',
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
    },
    # === ÚJ TÉMÁK HOZZÁADÁSA (GITHUB, ÉLESÍTÉS, SAP) ===

ARCHITECTURE_GUIDE["🐙 Éles GitHub & Fizetési Kapu (Python + Webhook + .env)"] = {
    "leiras": "Egy fizetős weboldalon a bank/Stripe titkosított 'Webhook' üzenetben szól a szerverednek, ha megérkezett a pénz.",
    "pelda": """import os, hmac, hashlib
from decimal import Decimal
from flask import Flask, request, abort

app = Flask(__name__)
WEBHOOK_SECRET = os.getenv("STRIPE_WEBHOOK_SECRET").encode()

@app.route("/webhook/fizetes", methods=["POST"])
def fizetes_feldolgozas():
    alairas = request.headers.get("X-Signature", "")
    elvart = hmac.new(WEBHOOK_SECRET, request.data, hashlib.sha256).hexdigest()
    if not hmac.compare_digest(alairas, elvart):
        abort(403)
    osszeg = Decimal(str(request.json["amount"]))
    if request.json["status"] == "succeeded" and osszeg > Decimal("0"):
        return {"uzenet": "VIP aktivalva, szamla kiallitva"}, 200
    return {"uzenet": "Sikertelen tranzakcio"}, 400""",
    "terkep": {
        "🔒 1. Környezeti változók (`os.getenv`)": "Sor: 6. A titkos kulcs a `.env` fájlból töltődik be, amit a `.gitignore` elrejt a GitHub elől.",
        "🛡️ 2. Aláírás-ellenőrzés (`hmac.compare_digest`)": "Sorok: 10-13. Megakadályozza a hamis fizetési kéréseket.",
        "💰 3. Fillérpontos matek (`Decimal`)": "Sor: 14. Pénzügyeknél tilos `float`-ot használni a kerekítési hibák miatt.",
        "🧾 4. Üzleti automatizmus": "Sorok: 15-16. Csak valódi fizetés után aktiváljuk a VIP fiókot."
    },
    "kviz_kerdes": "Mi történne, ha kihagynánk a 10-13. sorban lévő digitális aláírás-ellenőrzést?",
    "kviz_opciok": [
        "A) Bárki küldhetne hamis POST kérést, és ingyen aktiválná magának a VIP fiókot.",
        "B) A Python nem tudná beolvasni a `Decimal` csomagot.",
        "C) A GitHub automatikusan törölné a repót."
    ],
    "kviz_helyes": "A)",
    "kviz_magyarazat": "Aláírás-ellenőrzés nélkül a végpont nem tudja megkülönböztetni a valódi bankot egy támadótól."
}

LEGO_PILLARS["7. Külső Csomagok & API-k (import)"] = {
    "java": 'import java.net.http.HttpClient;\nimport java.math.BigDecimal;\n// Függőségek: pom.xml (Maven)',
    "sql": "-- Külső szerver elérése Linked Server / FDW segítségével:\nSELECT * FROM kulso_arfolyam.dbo.eur_huf;",
    "python": 'import os, requests\nfrom decimal import Decimal\napi_kulcs = os.getenv("BANK_KEY")',
    "dax": '// Power Query (M nyelv) külső API hívás:\nSource = Json.Document(Web.Contents("https://arfolyam.hu"))',
    "xray": "Külső csomagokat (`import`) használunk, a titkos kulcsokat pedig `.env` fájlban rejtjük el a GitHub elől."
}

MYSTERY_CASES.append({
    "cim": "6. Helyszín: GitHub Repó Szivárgás (Biztonság)",
    "leiras": "A junior fejlesztő feltöltötte a kódot GitHubra, 5 perc múlva feltörték a cég fizetési fiókját.",
    "opciok": [
        "A) Nem tette bele a `.env` fájlt a `.gitignore`-ba, így kikerült a titkos API-kulcs.",
        "B) Túl sok `import` utasítást használt.",
        "C) Nem írt `README.md` fájlt."
    ],
    "helyes": "A)",
    "magyarazat": "A `.gitignore` akadályozza meg, hogy a jelszavakat tartalmazó `.env` felkerüljön a nyilvános GitHubra."
})

SABOTAGE_SCENARIOS.append({
    "nev": "💣 Szabotázs 5: Összeomló szerver GitHub feltöltés után",
    "szint": "error",
    "hiba": "ModuleNotFoundError: No module named 'pandas'",
    "leiras": "A fejlesztő gépén futott a kód, de a felhő szerveren hiányzott a csomaglista.",
    "kod": "# requirements.txt tartalma:\npandas==2.2.0\nrequests==2.31.0",
    "nyelv": "python"
})

CEO_CRISES.append({
    "cim": "Krízis #4: GDPR Adatvédelmi Bírság Fenyegetés",
    "leiras": "Egy felhasználó kérte az adatai törlését, de nincs Adatkezelési tájékoztató és törlési funkció az oldalon.",
    "opciok": [
        "Opció 1: Bevezetjük a GDPR tájékoztatót, Cookie kezelőt és a 'Fiók törlése' funkciót.",
        "Opció 2: Figyelmen kívül hagyjuk az e-mailt.",
        "Opció 3: Átnevezzük a domaint, de az adatbázist változatlanul hagyjuk."
    ],
    "helyes": "Opció 1",
    "koltseg": 60000,
    "hirnev_buko": 40,
    "siker_uzenet": "A GDPR megfelelőség helyreállítva, elkerültük a milliós hatósági bírságot!",
    "hiba_uzenet": "A jogszabályok megsértése miatt a hatóság megbírságolta a céget."
})

]
