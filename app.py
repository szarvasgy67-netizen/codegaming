import streamlit as st
import pandas as pd
import sqlite3

# --- OLDAL BEÁLLÍTÁSA ---
st.set_page_config(
    page_title="Fintech & Webshop Code Playground",
    page_icon="🏦",
    layout="wide"
)

# --- SESSION STATE (Állapotok és Játékállás mentése) ---
if 'xp' not in st.session_state:
    st.session_state.xp = 0
if 'ceo_budget' not in st.session_state:
    st.session_state.ceo_budget = 100000
if 'ceo_reputation' not in st.session_state:
    st.session_state.ceo_reputation = 100
if 'mystery_step' not in st.session_state:
    st.session_state.mystery_step = 1

def add_xp(points):
    st.session_state.xp += points

# --- KÖZÖS ADATBÁZIS LÉTREHOZÁSA ---
@st.cache_data
def get_base_data():
    data = {
        'tranzakcio_id':,
        'ugyfel': ['Kovács Anna', 'Nagy Péter', 'Szabó Éva', 'Tóth Gábor', 'Kiss Mária', 'Varga Bence'],
        'kategoria': ['Elektronika', 'Könyv', 'Elektronika', 'Utalás', 'Divat', 'Utalás'],
        'osszeg_huf': [150000, 8500, 320000, 500000, 25000, None],
        'statusz': ['Sikeres', 'Sikeres', 'Sikeres', 'Függőben', 'Sikeres', 'Hibás']
    }
    return pd.DataFrame(data)

df_base = get_base_data()

# --- FELSŐ ÁLLAPOTSOR (HUD) ---
st.title("🏦 Fintech & Webshop: Code Lego & Detektív")
st.caption("Tanulj meg Java, SQL, Python és Power BI logikával gondolkodni – kattintgatással, felesleges magolás nélkül.")

col1, col2, col3, col4 = st.columns(4)
col1.metric("⭐ Tanulói XP", f"{st.session_state.xp} XP")
col2.metric("💰 CEO Tőke", f"${st.session_state.ceo_budget:,}")
col3.metric("🛡️ Cég Hírnév", f"{st.session_state.ceo_reputation}%")
xray_mode = col4.toggle("🩻 Röntgen-mód (Magyarázatok)", value=True)

st.divider()

# --- 4 JÁTÉKOS FÜL ---
tab1, tab2, tab3, tab4 = st.tabs([
    "🧱 1. City Lego (Alapozó)",
    "🔍 2. Nyomozás a cégben",
    "💥 3. Káosz-mérnök",
    "💼 4. CEO Szimulátor"
])

# ==============================================================================
# 1. FÜL: CITY LEGO (ALAPOZÓ - BEÉGETŐ MÓD)
# ==============================================================================
with tab1:
    st.header("🧱 City Lego: Építsd össze a 4 nyelvet!")
    st.write("Válassz ki egy üzleti szabályt, és nézd meg, hogyan épül fel ugyanaz a logika **Java, SQL, Python és Power BI (DAX)** nyelven.")

    lego_task = st.selectbox(
        "Mit szeretnél megépíteni a banki/webshop adatokon?",
        [
            "1. Szűrés: Csak a 100 000 Ft feletti tranzakciók kellenek",
            "2. Feltétel (IF): Ha az összeg > 200 000 Ft, akkor 'VIP', amúgy 'Normál'",
            "3. Összesítés: Mennyi a teljes bevétel kategóriánként?"
        ]
    )

    c1, c2 = st.columns(2)

    if "1. Szűrés" in lego_task:
        with c1:
            st.subheader("☕ Java (Szigorú típusok)")
            st.code("""
// A Java előre megköveteli a típusokat (int, boolean)
int osszeg = 150000;
if (osszeg > 100000) {
    System.out.println("Nagy összegű tranzakció!");
}
            """, language="java")
            if xray_mode:
                st.info("🩻 **Miért így?** A Java memóriabiztos. Az `int` megmondja a gépnek, hogy itt csak egész szám lehet, különben el sem indul a program.")

            st.subheader("🗄️ SQL (Adatbázis lekérdezés)")
            st.code("""
SELECT ugyfel, osszeg_huf 
FROM tranzakciok 
WHERE osszeg_huf > 100000;
            """, language="sql")
            if xray_mode:
                st.info("🩻 **Miért így?** Az SQL halmazokban gondolkodik. A `WHERE` kulcsszó soronként kidobja a 100 ezer alatti tételeket.")

        with c2:
            st.subheader("🐍 Python / Pandas (Adatelemzés)")
            st.code("""
# A Pandas táblázatként (DataFrame) kezeli az adatot
nagy_tetelek = df[df['osszeg_huf'] > 100000]
            """, language="python")
            if xray_mode:
                st.info("🩻 **Miért így?** A `df[...]` egy maszkolás: a belső rész igaz/hamis (True/False) listát csinál, a külső csak az igazakat tartja meg.")

            st.subheader("📊 Power BI / DAX (Riportolás)")
            st.code("""
Nagy Tetelek Osszege = 
CALCULATE(
    SUM(Tranzakciok[osszeg_huf]), 
    Tranzakciok[osszeg_huf] > 100000
)
            """, language="dax")
            if xray_mode:
                st.info("🩻 **Miért így?** A `CALCULATE` a DAX legfontosabb parancsa: megváltoztatja a szűrőkörnyezetet, mielőtt összeadná a számokat.")

    elif "2. Feltétel" in lego_task:
        with c1:
            st.subheader("☕ Java (Háromoperandusú operátor / If-Else)")
            st.code("""
String kategoria = (osszeg > 200000) ? "VIP" : "Normál";
            """, language="java")
            st.subheader("🗄️ SQL (CASE WHEN)")
            st.code("""
SELECT ugyfel,
  CASE WHEN osszeg_huf > 200000 THEN 'VIP' ELSE 'Normál' END AS szint
FROM tranzakciok;
            """, language="sql")
        with c2:
            st.subheader("🐍 Python (NumPy / Pandas)")
            st.code("""
df['szint'] = df['osszeg_huf'].apply(lambda x: 'VIP' if x > 200000 else 'Normál')
            """, language="python")
            st.subheader("📊 Power BI / DAX")
            st.code("""
Ugyfel Szint = IF(Tranzakciok[osszeg_huf] > 200000, "VIP", "Normál")
            """, language="dax")
        if xray_mode:
            st.success("🩻 **Látod a mintát?** Mind a 4 nyelv ugyanazt a `HA -> AKKOR -> KÜLÖNBEN` logikát használja, csak más a csomagolás!")

    elif "3. Összesítés" in lego_task:
        st.write("**Élő eredmény a webshop/bank adatbázisból:**")
        grouped = df_base.groupby('kategoria')['osszeg_huf'].sum().reset_index()
        st.dataframe(grouped, use_container_width=True)
        
        c1, c2 = st.columns(2)
        with c1:
            st.code("SELECT kategoria, SUM(osszeg_huf) FROM tranzakciok GROUP BY kategoria;", language="sql")
        with c2:
            st.code("df.groupby('kategoria')['osszeg_huf'].sum()", language="python")
        if xray_mode:
            st.info("🩻 **Miért így?** Mind az SQL `GROUP BY`, mind a Python `.groupby()` először 'kupacokba' rendezi a sorokat kategória szerint, és csak utána adja össze őket.")

    if st.button("✅ Megértettem ezt a Lego blokkot! (+10 XP)"):
        add_xp(10)
        st.toast("Szép munka! +10 XP jóváírva!")

# ==============================================================================
# 2. FÜL: NYOMOZÁS A CÉGBEN (MYSTERY & DEBUGGING)
# ==============================================================================
with tab2:
    st.header("🔍 Nyomozás: Hová tűnt 500 000 Ft a banki átutalásokból?")
    st.warning("🚨 **RIADÓ:** A reggeli riportban Varga Bence 500 000 Ft-os utalása eltűnt, a rendszer pedig összeomlott. Kövesd a nyomot a 4 rendszeren át!")

    st.write("### 1. Helyszín: A Java fizetési kapu")
    st.write("A webshop pénztára küldte az adatot a banknak, de a Java modul elutasította. Melyik kódsor okozta a hibát?")
    
    java_suspect = st.radio(
        "Válaszd ki a hibás Java kódrészletet:",
        [
            "A) double utalasOsszeg = 500000.00;",
            "B) int tranzakcioId = \"106\";",
            "C) String statusz = \"Függőben\";"
        ],
        key="m_java"
    )

    if st.button("🔎 Java nyom ellenőrzése"):
        if "B)" in java_suspect:
            st.success("🎯 **TALÁLAT! (+25 XP)** Az `int` csak számot fogad el, de idézőjelek közé (`\"106\"`) téve a Java szövegnek (`String`) látja! Ezért dobott `TypeMismatch` hibát és dobta el a tranzakciót.")
            add_xp(25)
        else:
            st.error("❌ Ez a sor hibátlan! Nézd meg jobban a típusokat és az idézőjeket.")

    st.divider()
    st.write("### 2. Helyszín: Az SQL Adatbázis")
    st.write("A könyvelő lekérte a sikeres tranzakciókat, de a 'Függőben' lévő 500 000 Ft-os utalást is beleszámolta. Miért?")
    
    sql_suspect = st.radio(
        "Válaszd ki a hibás SQL lekérdezést:",
        [
            "A) SELECT * FROM tranzakciok WHERE statusz = 'Sikeres' AND osszeg_huf > 0;",
            "B) SELECT * FROM tranzakciok WHERE statusz = 'Sikeres' OR kategoria = 'Utalás';",
            "C) SELECT SUM(osszeg_huf) FROM tranzakciok WHERE statusz = 'Sikeres';"
        ],
        key="m_sql"
    )

    if st.button("🔎 SQL nyom ellenőrzése"):
        if "B)" in sql_suspect:
            st.success("🎯 **Zseniális! (+25 XP)** Az `OR` (VAGY) feltétel miatt minden olyan tételt behozott, ami 'Utalás' kategóriájú volt – függetlenül attól, hogy sikeres volt-e vagy sem!")
            add_xp(25)
        else:
            st.error("❌ Nem ez a tettes. Keresd a logikai kaput (AND / OR), ami túl sok adatot enged át!")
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
            "💣 Szabotázs 3: Kapcsold ki a szűrőkörnyezetet (ALL) a Power BI DAX képletben!"
        ]
    )

    if "Alapállapot" in sabotage:
        st.success("✅ A rendszer stabil. Minden adat tiszta, a riportok pontosak.")
        st.dataframe(df_base, use_container_width=True)
    
    elif "Szabotázs 1" in sabotage:
        st.error("💥 **PYTHON HIBA: `TypeError: unsupported operand type(s) for +: 'float' and 'NoneType'`**")
        st.write("**Mi történt?** A 106-os tranzakciónál az összeg `None` (üres). Mivel nem használtad a `df['osszeg_huf'].fillna(0)` parancsot, a Python megpróbált egy számot hozzáadni a 'semmihez', és összeomlott.")
        st.code("# A javítás:\ndf['osszeg_huf'] = df['osszeg_huf'].fillna(0)", language="python")

    elif "Szabotázs 2" in sabotage:
        st.error("💥 **SQL HIBA: `OperationalError: misuse of aggregate function SUM()`**")
        st.write("**Mi történt?** Megpróbáltad összeadni a pénzt (`SUM(osszeg_huf)`), miközben kiírattad a kategóriákat is, de nem mondtad meg az adatbázisnak, hogyan csoportosítsa őket (`GROUP BY kategoria`). Az SQL nem tudja, hogy egyetlen végösszeget kérsz, vagy kategóriánkéntit.")
        st.code("-- A javítás:\nSELECT kategoria, SUM(osszeg_huf) FROM tranzakciok GROUP BY kategoria;", language="sql")

    elif "Szabotázs 3" in sabotage:
        st.warning("⚠️ **POWER BI CSAPDA: Torzult grafikonok!**")
        st.write("**Mi történt?** A DAX képletbe beírtad az `ALL(Tranzakciok)` függvényt. Hiába kattint a vezető a 'Könyv' szűrőre, a kártya továbbra is az egész cég összes bevételét (1 003 500 Ft) mutatja, mert az `ALL` felülírta a felhasználó szűrőjét!")
        st.code("// Hibás képlet:\nBevetel = CALCULATE(SUM(Tranzakciok[osszeg_huf]), ALL(Tranzakciok))", language="dax")

# ==============================================================================
# 4. FÜL: CEO SZIMULÁTOR (VÁLASZTÁS ÉS KÖVETKEZMÉNY)
# ==============================================================================
with tab4:
    st.header("💼 CEO Szimulátor: Dönts kóddal, viseld a következményét!")
    st.write("Minden rossz kódolási döntés pénzbe és hírnévbe kerül. Válassz okosan!")

    st.subheader("Krízis #1: Duplikált kártyaterhelés a webshopban")
    st.write("A szerver akadozása miatt néhány vásárló tranzakciója kétszer került be a Python DataFrame-be. Hogyan tisztítod meg az adatbázist, mielőtt a bank levonja a pénzt?")

    ceo_choice = st.radio(
        "Válaszd ki a futtatandó Python parancsot:",
        [
            "Opció 1: df.dropna()  --> Töröljünk minden sort, ahol bármilyen hiányzó adat van.",
            "Opció 2: df.drop_duplicates(subset=['tranzakcio_id'])  --> Töröljük az azonos tranzakció ID-val rendelkező másolatokat.",
            "Opció 3: df.sort_values(by='osszeg_huf')  --> Rendezzük sorba az összegeket, hátha megoldódik."
        ]
    )

    if st.button("🚀 Kód élesítése a banki rendszerben"):
        if "Opció 2" in ceo_choice:
            st.balloons()
            st.success("🏆 **TÖKÉLETES DÖNTÉS!** A `drop_duplicates(subset=['tranzakcio_id'])` pontosan a duplikált terheléseket szedte ki. Az ügyfelek elégedettek, a cég megmenekült! (+50 XP)")
            add_xp(50)
        elif "Opció 1" in ceo_choice:
            st.session_state.ceo_budget -= 35000
            st.session_state.ceo_reputation -= 20
            st.error("💸 **KATASZTRÓFA! (-$35,000 | -20% Hírnév)** A `dropna()` nem a duplikációkat törölte, hanem minden olyan ügyfelet kidobott a rendszerből, akinél egyetlen mező (pl. megjegyzés) üres volt! Elvesztettél 1200 valódi rendelést.")
            st.rerun()
        else:
            st.session_state.ceo_budget -= 50000
            st.session_state.ceo_reputation -= 40
            st.error("🔥 **BOTRÁNY A HÍRADÓBAN! (-$50,000 | -40% Hírnév)** A sorbarendezés nem törölt semmit! 500 ügyféltől kétszer vontad le a pénzt. Az MNB bírságot szabott ki.")
            st.rerun()
