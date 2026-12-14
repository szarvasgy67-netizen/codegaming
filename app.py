import streamlit as st
import pandas as pd

# --- OLDAL BEÁLLÍTÁSA ---
st.set_page_config(
    page_title="Fintech & Webshop Masterclass",
    page_icon="🏦",
    layout="wide"
)

# --- SESSION STATE (Játékállás) ---
if 'xp' not in st.session_state:
    st.session_state.xp = 0
if 'ceo_budget' not in st.session_state:
    st.session_state.ceo_budget = 100000
if 'ceo_reputation' not in st.session_state:
    st.session_state.ceo_reputation = 100

def add_xp(points):
    st.session_state.xp += points

# --- KÖZÖS ADATBÁZIS (Bank + Webshop) ---
@st.cache_data
def get_base_data():
    tranzakciok = pd.DataFrame({
        'tranzakcio_id': list(range(101, 107)),
        'ugyfel_id': list((1, 2, 1, 3, 4, 2)),
        'kategoria': ['Elektronika', 'Könyv', 'Elektronika', 'Utalás', 'Divat', 'Utalás'],
        'osszeg_huf': [150000, 8500, 320000, 500000, 25000, None],
        'statusz': ['Sikeres', 'Sikeres', 'Sikeres', 'Függőben', 'Sikeres', 'Hibás']
    })
    ugyfelek = pd.DataFrame({
        'ugyfel_id': list(range(1, 5)),
        'nev': ['Kovács Anna', 'Nagy Péter', 'Tóth Gábor', 'Kiss Mária'],
        'szint': ['VIP', 'Normál', 'VIP', 'Normál']
    })
    return tranzakciok, ugyfelek


df_tranzakciok, df_ugyfelek = get_base_data()

# --- FELSŐ ÁLLAPOTSOR (HUD) ---
st.title("🏦 Fintech & Webshop: A Programozás 90%-a Játékosan")
st.caption("Java • SQL • Python • Power BI – A 6 legfontosabb programozási alapelv egyetlen rendszerben.")

col1, col2, col3, col4 = st.columns(4)
col1.metric("⭐ Tanulói XP", f"{st.session_state.xp} XP")
col2.metric("💰 CEO Tőke", f"${st.session_state.ceo_budget:,}")
col3.metric("🛡️ Cég Hírnév", f"{st.session_state.ceo_reputation}%")
xray_mode = col4.toggle("🩻 Röntgen-mód (Magyarázatok)", value=True)

st.divider()

# --- 4 FÜL ---
tab1, tab2, tab3, tab4 = st.tabs([
    "🧱 1. City Lego (A 6 Alapelv)",
    "🔍 2. Nyomozás a cégben",
    "💥 3. Káosz-mérnök",
    "💼 4. CEO Szimulátor"
])

# ==============================================================================
# 1. FÜL: CITY LEGO (A PROGRAMOZÁS 90%-A) - ELSŐ FELE
# ==============================================================================
with tab1:
    st.header("🧱 City Lego: A programozás 6 építőköve")
    st.write("Minden szoftver ebből a 6 elemből áll. Válassz egyet, és nézd meg, hogyan működik a 4 technológiában!")

    lego_pillar = st.selectbox(
        "Válassz építőkövet:",
        [
            "1. Változók és Adattípusok (Hogyan tárol a gép adatot?)",
            "2. Feltételek: IF / ELSE (Hogyan dönt a gép?)",
            "3. Ciklusok: FOR / WHILE (Hogyan ismétel a gép ezerszer 1 mp alatt?)",
            "4. Függvények / Metódusok (Hogyan építünk újrahasznosítható gépezetet?)",
            "5. Táblák összekapcsolása: JOIN & Kapcsolatok (Hogyan kötünk össze adatokat?)",
            "6. Hibakezelés: TRY / CATCH (Hogyan akadályozzuk meg az összeomlást?)"
        ]
    )

    c1, c2 = st.columns(2)

    # --- 1. PILLÉR: VÁLTOZÓK ---
    if "1. Változók" in lego_pillar:
        with c1:
            st.subheader("☕ Java (Szigorú dobozok)")
            st.code("""
int ar = 15000;          // Csak egész szám
double afa = 0.27;       // Tört szám
String termek = "Laptop";// Szöveg (idézőjelben)
boolean raktaron = true; // Igaz vagy Hamis
            """, language="java")
            if xray_mode:
                st.info("🩻 **Miért így?** A változó olyan, mint egy felcímkézett doboz a memóriában. A Java előre megköveteli, hogy ráírd a dobozra, mi kerülhet bele.")

            st.subheader("🗄️ SQL (Oszloptípusok)")
            st.code("""
CREATE TABLE termekek (
    ar INT,
    termek VARCHAR(100),
    raktaron BOOLEAN
);
            """, language="sql")

        with c2:
            st.subheader("🐍 Python (Okos dobozok)")
            st.code("""
ar = 15000          # A Python magától kitalálja, hogy ez int
afa = 0.27          # Ez float (tört)
termek = "Laptop"   # Ez str (szöveg)
raktaron = True     # Ez bool (logikai)
            """, language="python")
            if xray_mode:
                st.info("🩻 **Miért így?** A Python dinamikus: nem kell kiírnod a típust, a gép futás közben találja ki. Gyorsabb írni, de könnyebb elrontani!")

            st.subheader("📊 Power BI / DAX")
            st.code("""
-- A DAX-ban a VAR kulcsszóval hozunk létre ideiglenes változót:
NettoAr = 
VAR Brutto = 15000
RETURN Brutto / 1.27
            """, language="dax")

    # --- 2. PILLÉR: FELTÉTELEK ---
    elif "2. Feltételek" in lego_pillar:
        with c1:
            st.subheader("☕ Java (IF / ELSE)")
            st.code("""
if (osszeg > 200000) {
    statusz = "VIP";
} else {
    statusz = "Normál";
}
            """, language="java")
            st.subheader("🗄️ SQL (CASE WHEN)")
            st.code("""
SELECT ugyfel_id,
  CASE 
    WHEN osszeg_huf > 200000 THEN 'VIP' 
    ELSE 'Normál' 
  END AS kategoria
FROM tranzakciok;
            """, language="sql")
        with c2:
            st.subheader("🐍 Python (IF / ELIF / ELSE)")
            st.code("""
if osszeg > 200000:
    statusz = "VIP"
elif osszeg > 50000:
    statusz = "Kiemelt"
else:
    statusz = "Normál"
            """, language="python")
            st.subheader("📊 Power BI / DAX (IF)")
            st.code("""
UgyfelTipus = IF(Tranzakciok[osszeg_huf] > 200000, "VIP", "Normál")
            """, language="dax")
        if xray_mode:
            st.success("🩻 **Lényeg:** A programozás 80%-a elágazásokból áll. Ha a feltétel IGAZ, az első ág fut le; ha HAMIS, az `else` ág.")

    # --- 3. PILLÉR: CIKLUSOK ---
    elif "3. Ciklusok" in lego_pillar:
        with c1:
            st.subheader("☕ Java (FOR ciklus)")
            st.code("""
int[] arak = {1000, 2000, 3000};
for (int ar : arak) {
    System.out.println(ar * 1.27); // Minden árra rátesszük az ÁFÁ-t
}
            """, language="java")
            st.subheader("🗄️ SQL (Halmazművelet – nincs ciklus!)")
            st.code("""
-- Az SQL-ben NEM írunk ciklust! Egyszerre módosít minden sort:
UPDATE termekek SET ar = ar * 1.27;
            """, language="sql")
        with c2:
            st.subheader("🐍 Python (FOR ciklus és Pandas vektorizáció)")
            st.code("""
# Hagyományos ciklus:
arak = [1000, 2000, 3000]
for ar in arak:
    print(ar * 1.27)

# Pandas (ciklus nélkül, 100x gyorsabban):
df['brutto'] = df['osszeg_huf'] * 1.27
            """, language="python")
            st.subheader("📊 Power BI / DAX (Iterátorok: SUMX)")
            st.code("""
-- A SUMX sorról sorra végigmegy a táblán (ez a DAX ciklusa):
BruttoBevetel = SUMX(Tranzakciok, Tranzakciok[osszeg_huf] * 1.27)
            """, language="dax")
        if xray_mode:
            st.info("🩻 **Miért így?** A ciklus végigmegy egy lista összes elemén. Az adatelemzésben (SQL, Pandas, DAX) viszont kerüld a kézi ciklust, mert a táblázatos műveletek ezerszer gyorsabbak!")
    # --- 4. PILLÉR: FÜGGVÉNYEK ---
    elif "4. Függvények" in lego_pillar:
        with c1:
            st.subheader("☕ Java (Metódus)")
            st.code("""
// Bemenet: nettoAr -> Kimenet: bruttoAr
public double bruttoSzamitas(double nettoAr) {
    return nettoAr * 1.27;
}
            """, language="java")
            st.subheader("🗄️ SQL (Beépített függvények)")
            st.code("""
SELECT AVG(osszeg_huf) AS atlag, COUNT(*) AS darab FROM tranzakciok;
            """, language="sql")
        with c2:
            st.subheader("🐍 Python (def függvény)")
            st.code("""
def brutto_szamitas(netto_ar):
    return netto_ar * 1.27

# Meghívás:
vegosszeg = brutto_szamitas(10000) # Eredmény: 12700
            """, language="python")
            st.subheader("📊 Power BI / DAX (Measure)")
            st.code("""
-- A Measure egy újrafelhasználható függvény a riportban:
AtlagKosarertek = AVERAGE(Tranzakciok[osszeg_huf])
            """, language="dax")
        if xray_mode:
            st.info("🩻 **Miért így?** A függvény olyan, mint egy húsdaráló: bedobsz egy nyers adatot (paraméter), bent átalakítja, és kiköpi a kész eredményt (`return`). Nem kell százszor leírnod ugyanazt a képletet.")

    # --- 5. PILLÉR: JOIN & KAPCSOLATOK ---
    elif "5. Táblák összekapcsolása" in lego_pillar:
        st.write("**Élő példa: Összekötjük a `Tranzakciók` és az `Ügyfelek` táblát az `ugyfel_id` alapján!**")
        merged = pd.merge(df_tranzakciok, df_ugyfelek, on='ugyfel_id', how='inner')
        st.dataframe(merged[['tranzakcio_id', 'nev', 'szint', 'kategoria', 'osszeg_huf']], use_container_width=True)

        with c1:
            st.subheader("🗄️ SQL (INNER JOIN)")
            st.code("""
SELECT t.tranzakcio_id, u.nev, u.szint, t.osszeg_huf
FROM tranzakciok t
INNER JOIN ugyfelek u ON t.ugyfel_id = u.ugyfel_id;
            """, language="sql")
        with c2:
            st.subheader("🐍 Python / Pandas (pd.merge)")
            st.code("""
osszekotott = pd.merge(df_tranzakciok, df_ugyfelek, on='ugyfel_id', how='inner')
            """, language="python")
        if xray_mode:
            st.success("🩻 **Ez az adatbázisok lelke!** Nem tároljuk minden vásárlásnál újra az ügyfél nevét és címét. Külön táblában vannak, és az `ID` (azonosító) segítségével kapcsoljuk össze őket.")

    # --- 6. PILLÉR: HIBAKEZELÉS ---
    elif "6. Hibakezelés" in lego_pillar:
        with c1:
            st.subheader("☕ Java (TRY / CATCH)")
            st.code("""
try {
    int eredmeny = 100 / 0; // Nullával osztás!
} catch (ArithmeticException e) {
    System.out.println("Hiba: Nullával nem osztunk!");
}
            """, language="java")
        with c2:
            st.subheader("🐍 Python (TRY / EXCEPT)")
            st.code("""
try:
    eredmeny = 100 / 0
except ZeroDivisionError:
    print("Hiba: Nullával nem osztunk, de a program fut tovább!")
            """, language="python")
        if xray_mode:
            st.warning("🩻 **Miért életmentő?** Ha egy banki appban hiba történik, a `try-catch` elkapja a hibát, kiír egy barátságos üzenetet, és **nem engedi, hogy az egész szerver leálljon**.")

    if st.button("✅ Rögzítettem ezt az alapelvet! (+15 XP)"):
        add_xp(15)
        st.toast("Szuper! +15 XP jóváírva!")

# ==============================================================================
# 2. FÜL: NYOMOZÁS A CÉGBEN (MYSTERY & DEBUGGING)
# ==============================================================================
with tab2:
    st.header("🔍 Nyomozás: Hová tűnt 500 000 Ft a banki átutalásokból?")
    st.warning("🚨 **RIADÓ:** A reggeli riportban a 500 000 Ft-os utalás eltűnt, a rendszer pedig összeomlott. Kövesd a nyomot a rendszereken át!")

    st.write("### 1. Helyszín: A Java fizetési kapu")
    java_suspect = st.radio(
        "Válaszd ki a hibás Java kódrészletet:",
        [
            "A) double utalasOsszeg = 500000.00;",
            "B) int tranzakcioId = \"106\";",
            "C) String statusz = \"Függőben\";"
        ],
        key="m_java"
    )
    if st.button("🔎 1. nyom ellenőrzése"):
        if "B)" in java_suspect:
            st.success("🎯 **TALÁLAT! (+25 XP)** Az `int` csak számot fogad el, de idézőjelek közé (`\"106\"`) téve a Java szövegnek (`String`) látja! Ezért dobott `TypeMismatch` hibát.")
            add_xp(25)
        else:
            st.error("❌ Ez a sor hibátlan! Nézd meg jobban a típusokat és az idézőjeleket.")

    st.divider()
    st.write("### 2. Helyszín: Az SQL Adatbázis")
    sql_suspect = st.radio(
        "Válaszd ki a hibás SQL lekérdezést:",
        [
            "A) SELECT * FROM tranzakciok WHERE statusz = 'Sikeres' AND osszeg_huf > 0;",
            "B) SELECT * FROM tranzakciok WHERE statusz = 'Sikeres' OR kategoria = 'Utalás';",
            "C) SELECT SUM(osszeg_huf) FROM tranzakciok WHERE statusz = 'Sikeres';"
        ],
        key="m_sql"
    )
    if st.button("🔎 2. nyom ellenőrzése"):
        if "B)" in sql_suspect:
            st.success("🎯 **Zseniális! (+25 XP)** Az `OR` (VAGY) feltétel miatt minden 'Utalás' tételt behozott – a 'Függőben' lévőt is!")
            add_xp(25)
        else:
            st.error("❌ Nem ez a tettes. Keresd a logikai kaput (AND / OR), ami túl sok adatot enged át!")

    st.divider()
    st.write("### 3. Helyszín: A Python DataFrame (Összekapcsolás)")
    py_suspect = st.radio(
        "Válaszd ki, miért tűnt el egy ügyfél a riportból összekapcsolás (merge) után:",
        [
            "A) `how='inner'` csak azokat tartja meg, akik MINDKÉT táblában szerepelnek.",
            "B) `pd.merge()` automatikusan törli a 100 000 Ft alatti tételeket.",
            "C) A Python nem tud szöveges oszlopot összekapcsolni."
        ],
        key="m_py"
    )
    if st.button("🔎 3. nyom ellenőrzése"):
        if "A)" in py_suspect:
            st.success("🎯 **MESTERMUNKA! (+25 XP)** Az `inner` join (belső egyesítés) kidobja azokat a sorokat, amelyeknek nincs párjuk a másik táblában. Ilyenkor segít a `how='left'`!")
            add_xp(25)
        else:
            st.error("❌ Nem egészen. Gondold át, hogyan működik a két tábla metszete (`inner`).")
# ==============================================================================
# 3. FÜL: KÁOSZ-MÉRNÖK (SZABOTÁZS SZIMULÁTOR)
# ==============================================================================
with tab3:
    st.header("💥 Káosz-mérnök: Tedd tönkre a rendszert, hogy megértsd!")
    st.write("Kattints egy szabotázs-akcióra, és figyeld meg, hogyan reagál a Python/SQL/Power BI motor!")

    sabotage = st.selectbox(
        "Melyik alkatrészt ütöd ki a rendszerből?",
        [
            "Minden rendben (Alapállapot)",
            "💣 Szabotázs 1: Töröld ki a NULL (üres) értékek kezelését Pythonban!",
            "💣 Szabotázs 2: Vedd ki a GROUP BY záradékot az SQL-ből!",
            "💣 Szabotázs 3: Kapcsold ki a szűrőkörnyezetet (ALL) a Power BI DAX képletben!",
            "💣 Szabotázs 4: Csinálj végtelen ciklust (while True) Java-ban!"
        ]
    )

    if "Alapállapot" in sabotage:
        st.success("✅ A rendszer stabil. Minden adat tiszta, a riportok pontosak.")
        st.dataframe(df_tranzakciok, use_container_width=True)
    
    elif "Szabotázs 1" in sabotage:
        st.error("💥 **PYTHON HIBA: `TypeError: unsupported operand type(s) for +: 'float' and 'NoneType'`**")
        st.write("**Mi történt?** A 106-os tranzakciónál az összeg `None` (üres). Mivel nem használtad a `df['osszeg_huf'].fillna(0)` parancsot, a Python megpróbált egy számot hozzáadni a 'semmihez', és összeomlott.")
        st.code("# A javítás:\ndf['osszeg_huf'] = df['osszeg_huf'].fillna(0)", language="python")

    elif "Szabotázs 2" in sabotage:
        st.error("💥 **SQL HIBA: `OperationalError: misuse of aggregate function SUM()`**")
        st.write("**Mi történt?** Megpróbáltad összeadni a pénzt (`SUM(osszeg_huf)`), miközben kiírattad a kategóriákat is, de nem mondtad meg az adatbázisnak, hogyan csoportosítsa őket (`GROUP BY kategoria`).")
        st.code("-- A javítás:\nSELECT kategoria, SUM(osszeg_huf) FROM tranzakciok GROUP BY kategoria;", language="sql")

    elif "Szabotázs 3" in sabotage:
        st.warning("⚠️ **POWER BI CSAPDA: Torzult grafikonok!**")
        st.write("**Mi történt?** A DAX képletbe beírtad az `ALL(Tranzakciok)` függvényt. Hiába kattint a vezető a 'Könyv' szűrőre, a kártya továbbra is az egész cég összes bevételét mutatja, mert az `ALL` felülírta a felhasználó szűrőjét!")
        st.code("// Hibás képlet:\nBevetel = CALCULATE(SUM(Tranzakciok[osszeg_huf]), ALL(Tranzakciok))", language="dax")

    elif "Szabotázs 4" in sabotage:
        st.error("💥 **JAVA HIBA: `OutOfMemoryError / CPU 100%`**")
        st.write("**Mi történt?** Elindítottál egy `while (true)` ciklust kilépési feltétel (`break`) nélkül. A banki szerver másodpercenként milliószor futtatta le ugyanazt a sort, amíg teljesen lefagyott.")
        st.code("// A javítás (mindig kell kilépési feltétel):\nint probalkozas = 0;\nwhile (probalkozas < 3) {\n    probalkozas++;\n}", language="java")

# ==============================================================================
# 4. FÜL: CEO SZIMULÁTOR (VÁLASZTÁS ÉS KÖVETKEZMÉNY)
# ==============================================================================
with tab4:
    st.header("💼 CEO Szimulátor: Dönts kóddal, viseld a következményét!")
    st.write("Minden rossz kódolási döntés pénzbe és hírnévbe kerül. Válassz okosan!")

    # --- KRÍZIS 1 ---
    st.subheader("Krízis #1: Duplikált kártyaterhelés a webshopban")
    st.write("A szerver akadozása miatt néhány vásárló tranzakciója kétszer került be a Python DataFrame-be. Hogyan tisztítod meg az adatbázist, mielőtt a bank levonja a pénzt?")

    ceo_choice_1 = st.radio(
        "Válaszd ki a futtatandó Python parancsot:",
        [
            "Opció 1: df.dropna()  --> Töröljünk minden sort, ahol bármilyen hiányzó adat van.",
            "Opció 2: df.drop_duplicates(subset=['tranzakcio_id'])  --> Töröljük az azonos tranzakció ID-val rendelkező másolatokat.",
            "Opció 3: df.sort_values(by='osszeg_huf')  --> Rendezzük sorba az összegeket, hátha megoldódik."
        ],
        key="ceo_1"
    )

    if st.button("🚀 1. döntés élesítése a banki rendszerben"):
        if "Opció 2" in ceo_choice_1:
            st.balloons()
            st.success("🏆 **TÖKÉLETES DÖNTÉS!** A `drop_duplicates(subset=['tranzakcio_id'])` pontosan a duplikált terheléseket szedte ki. (+50 XP)")
            add_xp(50)
        elif "Opció 1" in ceo_choice_1:
            st.session_state.ceo_budget -= 35000
            st.session_state.ceo_reputation -= 20
            st.error("💸 **KATASZTRÓFA! (-$35,000 | -20% Hírnév)** A `dropna()` minden olyan ügyfelet kidobott, akinél egyetlen mező üres volt! Elvesztettél 1200 valódi rendelést.")
            st.rerun()
        else:
            st.session_state.ceo_budget -= 50000
            st.session_state.ceo_reputation -= 40
            st.error("🔥 **BOTRÁNY A HÍRADÓBAN! (-$50,000 | -40% Hírnév)** A sorbarendezés nem törölt semmit! 500 ügyféltől kétszer vontad le a pénzt.")
            st.rerun()

    st.divider()

    # --- KRÍZIS 2 ---
    st.subheader("Krízis #2: Kerekítési hiba a devizautalásoknál (Java)")
    st.write("A nemzetközi utalásoknál a rendszer levágja a filléreket/centeket, és milliós eltérés keletkezett a könyvelésben. Mi okozza a hibát a Java kódban?")

    ceo_choice_2 = st.radio(
        "Válaszd ki a helyes diagnózist és javítást:",
        [
            "Opció 1: `int` típust használtak `double` helyett, így az osztás levágta a tizedesjegyeket (pl. 5 / 2 = 2).",
            "Opció 2: Túl hosszú a változó neve, ezért a Java levágta a szám végét.",
            "Opció 3: A `System.out.println()` parancs megváltoztatta a szám értékét."
        ],
        key="ceo_2"
    )

    if st.button("🚀 2. döntés élesítése a banki rendszerben"):
        if "Opció 1" in ceo_choice_2:
            st.balloons()
            st.success("🏆 **Zseniális mérnöki meglátás!** Egész számok (`int`) osztásánál a Java eldobja a maradékot. `double` vagy pénzügyeknél `BigDecimal` kell! (+50 XP)")
            add_xp(50)
        else:
            st.session_state.ceo_budget -= 40000
            st.session_state.ceo_reputation -= 25
            st.error("💸 **ROSSZ DIAGNÓZIS! (-$40,000 | -25% Hírnév)** A könyvelési hiány tovább nőtt, az auditorok felfüggesztették a devizautalásokat.")
            st.rerun()
