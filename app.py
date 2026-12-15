import random
import pandas as pd
import streamlit as st

from tasks import (
    ARCHITECTURE_GUIDE,
    CEO_CRISES,
    LEGO_PILLARS,
    MYSTERY_CASES,
    SABOTAGE_SCENARIOS,
)

# --- 1. MEMÓRIA (SESSION STATE) ---
if "xp" not in st.session_state:
    st.session_state.xp = 0
if "ceo_budget" not in st.session_state:
    st.session_state.ceo_budget = 100000
if "ceo_reputation" not in st.session_state:
    st.session_state.ceo_reputation = 100
if "mystery_idx" not in st.session_state:
    st.session_state.mystery_idx = 0
if "crisis_idx" not in st.session_state:
    st.session_state.crisis_idx = 0


def add_xp(points: int) -> None:
    st.session_state.xp += points


# --- 2. GÉPEZETEK (ADATBETÖLTÉS) ---
@st.cache_data
def get_base_data():
    tranzakciok = pd.DataFrame({
        "tranzakcio_id": list(range(101, 107)),
        "ugyfel_id": list((1, 2, 1, 3, 4, 2)),
        "kategoria": ["Elektronika", "Könyv", "Elektronika", "Utalás", "Divat", "Utalás"],
        "osszeg_huf": [150000, 8500, 320000, 500000, 25000, None],
        "statusz": ["Sikeres", "Sikeres", "Sikeres", "Függőben", "Sikeres", "Hibás"],
    })
    ugyfelek = pd.DataFrame({
        "ugyfel_id": list(range(1, 5)),
        "nev": ["Kovács Anna", "Nagy Péter", "Tóth Gábor", "Kiss Mária"],
        "szint": ["VIP", "Normál", "VIP", "Normál"],
    })
    return tranzakciok, ugyfelek


# --- 3. KIRAKAT (OLDAL ÉS HUD) ---
st.set_page_config(
    page_title="Fintech & Webshop Masterclass",
    page_icon="🏦",
    layout="wide",
)

df_tranzakciok, df_ugyfelek = get_base_data()

st.title("🏦 Fintech & Webshop: A Programozás 90%-a")
st.caption("Moduláris motor (`app.py`) + Adatbank (`tasks.py`) • Java • SQL • Python • Power BI")

c1, c2, c3, c4 = st.columns(4)
c1.metric("⭐ XP", f"{st.session_state.xp}")
c2.metric("💰 CEO Tőke", f"${st.session_state.ceo_budget:,}")
c3.metric("🛡️ Hírnév", f"{st.session_state.ceo_reputation}%")
xray_mode = c4.toggle("🩻 Röntgen-mód", value=True)

st.divider()

tab1, tab2, tab3, tab4, tab5, tab6, tab7 = st.tabs([
    "🧱 1. City Lego (6 Alapelv)",
    "🔍 2. Nyomozás",
    "💥 3. Káosz-mérnök",
    "💼 4. CEO Szimulátor",
    "🏗️ 5. Kód-Röntgen (30 mp)",
    "🛠️ 6. Hibakereső & Pipeline",
    "⚡ 7. Kódszó-Szótár (Villám)",
])

# --- 1. FÜL: CITY LEGO ---
with tab1:
    st.header("🧱 City Lego: A programozás 6 építőköve")
    pillar_name = st.selectbox("Válassz építőkövet:", list(LEGO_PILLARS.keys()))
    pillar = LEGO_PILLARS[pillar_name]

    col_a, col_b = st.columns(2)
    with col_a:
        st.subheader("☕ Java")
        st.code(pillar["java"], language="java")
        st.subheader("🗄️ SQL")
        st.code(pillar["sql"], language="sql")
    with col_b:
        st.subheader("🐍 Python")
        st.code(pillar["python"], language="python")
        st.subheader("📊 Power BI (DAX)")
        st.code(pillar["dax"], language="dax")

    if xray_mode:
        st.info(f"🩻 **Miért így működik?** {pillar['xray']}")

    if st.button("✅ Rögzítettem (+15 XP)"):
        add_xp(15)
        st.toast("+15 XP jóváírva!")

# --- 2. FÜL: NYOMOZÁS ---
with tab2:
    st.header("🔍 Nyomozás a cégben")
    top_l, top_r = st.columns([3, 1])
    with top_r:
        if st.button("🎲 Véletlen ügy"):
            st.session_state.mystery_idx = random.randrange(len(MYSTERY_CASES))
            st.rerun()

    case = MYSTERY_CASES[st.session_state.mystery_idx]
    st.subheader(case["cim"])
    st.write(case["leiras"])

    chosen_m = st.radio("Válaszd ki a megoldást:", case["opciok"], key=f"m_{st.session_state.mystery_idx}")
    if st.button("🔎 Nyom ellenőrzése"):
        if chosen_m.startswith(case["helyes"]):
            st.success(f"🎯 **Találat! (+25 XP)** {case['magyarazat']}")
            add_xp(25)
        else:
            st.error("❌ Nem ez a hiba oka. Próbálj egy másik opciót!")

# --- 3. FÜL: KÁOSZ-MÉRNÖK ---
with tab3:
    st.header("💥 Káosz-mérnök")
    scenario_names = [s["nev"] for s in SABOTAGE_SCENARIOS]
    picked_name = st.selectbox("Válassz forgatókönyvet:", scenario_names)
    sc = next(s for s in SABOTAGE_SCENARIOS if s["nev"] == picked_name)

    if sc["szint"] == "ok":
        st.success(f"✅ {sc['hiba']}")
        st.dataframe(df_tranzakciok, use_container_width=True)
    elif sc["szint"] == "warning":
        st.warning(f"⚠️ {sc['hiba']}")
        st.write(sc["leiras"])
    else:
        st.error(f"💥 {sc['hiba']}")
        st.write(sc["leiras"])

    st.code(sc["kod"], language=sc["nyelv"])

# --- 4. FÜL: CEO SZIMULÁTOR ---
with tab4:
    st.header("💼 CEO Szimulátor")
    if st.button("🎲 Véletlen krízis"):
        st.session_state.crisis_idx = random.randrange(len(CEO_CRISES))
        st.rerun()

    crisis = CEO_CRISES[st.session_state.crisis_idx]
    st.subheader(crisis["cim"])
    st.write(crisis["leiras"])

    chosen_c = st.radio("Döntésed:", crisis["opciok"], key=f"c_{st.session_state.crisis_idx}")
    if st.button("🚀 Döntés élesítése"):
        if chosen_c.startswith(crisis["helyes"]):
            st.balloons()
            st.success(f"🏆 **Helyes döntés! (+50 XP)** {crisis['siker_uzenet']}")
            add_xp(50)
        else:
            st.session_state.ceo_budget -= crisis["koltseg"]
            st.session_state.ceo_reputation = max(0, st.session_state.ceo_reputation - crisis["hirnev_buko"])
            st.error(
                f"💸 **(-${crisis['koltseg']:,} | -{crisis['hirnev_buko']}% Hírnév)** {crisis['hiba_uzenet']}"
            )
            st.rerun()

# --- 5. FÜL: KÓD-RÖNTGEN (30 MP) ---
with tab5:
    st.header("🏗️ Interaktív Kód-Röntgen: Mi micsoda a komplex kódban?")
    st.write("Válassz egy éles, több rétegű kódot, kattints végig a röntgen-zónákon, majd oldd meg a mini-kihívást!")

    guide_key = st.selectbox("Válassz technológiát:", list(ARCHITECTURE_GUIDE.keys()))
    guide = ARCHITECTURE_GUIDE[guide_key]

    st.info(f"💡 **Alapelv:** {guide['leiras']}")

    lang = "python"
    if "Java" in guide_key:
        lang = "java"
    elif "SQL" in guide_key:
        lang = "sql"
    elif "Power BI" in guide_key:
        lang = "dax"

    col_code, col_xray = st.columns([3, 2])

    with col_code:
        st.subheader("📄 Éles kódrészlet")
        st.code(guide["pelda"], language=lang, line_numbers=True)

    with col_xray:
        st.subheader("🩻 Réteg-szkenner (Mi micsoda?)")
        zona = st.radio(
            "Válassz egy építőelemet a kód boncolásához:",
            list(guide["terkep"].keys()),
            key=f"xray_zone_{guide_key}"
        )
        st.success(guide["terkep"][zona])

    st.divider()
    st.subheader("🎯 Röntgen-teszt (+30 XP)")
    st.write(f"**Kérdés:** {guide['kviz_kerdes']}")
    valasz = st.radio("Válaszd ki a helyes választ:", guide["kviz_opciok"], key=f"xray_q_{guide_key}")

    if st.button("🧪 Diagnózis ellenőrzése", key=f"xray_btn_{guide_key}"):
        if valasz.startswith(guide["kviz_helyes"]):
            st.success(f"✅ **Telitalálat! (+30 XP)** {guide['kviz_magyarazat']}")
            add_xp(30)
        else:
            st.error("❌ Nem egészen. Nézd meg újra a jobb oldali réteg-szkennert!")

# --- 6. FÜL: HIBAKERESŐ & 4 TECHNOLÓGIA ÖSSZEKAPCSOLÁSA ---
with tab6:
    st.header("🛠️ Mestervizsga: Élő Hibakereső & End-to-End Pipeline")
    st.write("Itt dől el a 7-es szint: javíts ki valós kódbugokat, és kösd össze a teljes vállalati adatfolyamot!")

    mode = st.radio(
        "Válassz játékmódot:",
        ["🐛 1. Élő Hibakereső (Javítsd ki a kódot!)", "🔗 2. A 4 Technológia Összekapcsolása (End-to-End)"],
        horizontal=True
    )

    st.divider()

    # === JÁTÉKMÓD 1: ÉLŐ HIBAKERESŐ ===
    if "Hibakereső" in mode:
        st.subheader("🐛 Élő Kód-sebészet (+40 XP / hiba)")
        st.info("Az alábbi kódrészletek éles rendszerben elszállnak vagy hibás eredményt adnak. Írd át a kódot a szerkesztőben, majd futtasd a tesztet!")

        bug_choice = st.selectbox(
            "Válassz egy elromlott modult:",
            [
                "🐍 Python / Pandas: Elromlott VIP bevétel számítás",
                "🗄️ SQL: Hibás kategória-szűrés (HAVING csapda)",
                "☕ Java: Kerekítési hiba a jutalékszámításban",
            ]
        )

        # 1. PYTHON HIBA
        if "Python" in bug_choice:
            st.markdown("**Feladat:** A `osszeg_huf` oszlopban van egy `None` (hiányzó) érték, és csak a `'Sikeres'` státuszú sorokat szabad összeadni. Javítsd ki a kódot!")
            default_py = """# HIBÁS KÓD: Kezeld a hiányzó értékeket (fillna) és szűrj a 'Sikeres' státuszra!
df = df_tranzakciok.copy()
sikeres_df = df[df["statusz"] == "Hibás"]
osszesen = sikeres_df["osszeg_huf"].sum()
"""
            user_py = st.text_area("Szerkeszthető Python kód:", value=default_py, height=140, key="bug_py")

            if st.button("▶️ Python kód futtatása és ellenőrzése"):
                try:
                    local_env = {"df_tranzakciok": df_tranzakciok.copy(), "pd": pd}
                    exec(user_py, {}, local_env)
                    eredmeny = local_env.get("osszesen", None)

                    if eredmeny == 503500:
                        st.success(f"🎯 **Tökéletes! (+40 XP)** A sikeres tranzakciók összege pontosan {eredmeny:,.0f} Ft!")
                        add_xp(40)
                    else:
                        st.warning(f"⚠️ A kód lefutott, de az `osszesen` értéke `{eredmeny}` lett (elvárt: `503500`). Ellenőrizd a szűrést!")
                except Exception as e:
                    st.error(f"💥 Futási hiba: `{e}`")

        # 2. SQL HIBA
        elif "SQL" in bug_choice:
            st.markdown("**Feladat:** Csak azokat a kategóriákat szeretnénk látni, ahol az összbevétel nagyobb, mint `200000`. Javítsd ki a hibás záradékot!")
            default_sql = """SELECT kategoria, SUM(osszeg_huf) AS bevetel
FROM tranzakciok
GROUP BY kategoria
WHERE SUM(osszeg_huf) > 200000;"""
            user_sql = st.text_area("Szerkeszthető SQL lekérdezés:", value=default_sql, height=130, key="bug_sql")

            if st.button("▶️ SQL lekérdezés ellenőrzése"):
                clean_sql = " ".join(user_sql.upper().split())
                if "HAVING SUM(OSSZEG_HUF) > 200000" in clean_sql and "WHERE SUM" not in clean_sql:
                    st.success("🎯 **Szép munka! (+40 XP)** A `GROUP BY` utáni összesített szűréshez mindig `HAVING` kell, nem `WHERE`!")
                    add_xp(40)
                else:
                    st.error("❌ Még hibás: a `WHERE` nem tud összesítő függvényre (`SUM`) szűrni. Használd a megfelelő záradékot a `GROUP BY` után!")

        # 3. JAVA HIBA
        elif "Java" in bug_choice:
            st.markdown("**Feladat:** A `jutalek` változó értéke `0.0` lesz, mert a `5 / 100` egész számként osztódik. Javítsd ki úgy, hogy `0.05`-öt adjon!")
            default_java = """public double jutalekSzamitas(double osszeg) {
    double kulcs = 5 / 100;
    return osszeg * kulcs;
}"""
            user_java = st.text_area("Szerkeszthető Java metódus:", value=default_java, height=130, key="bug_java")

            if st.button("▶️ Java kód fordítása és tesztje"):
                if "5.0" in user_java or "100.0" in user_java or "(double)" in user_java or "0.05" in user_java:
                    st.success("🎯 **Fordítás sikeres! (+40 XP)** Lebegőpontos (`double`) osztással már pontosan 5%-ot számol a rendszer!")
                    add_xp(40)
                else:
                    st.error("❌ A `5 / 100` továbbra is egész számú osztás marad (`0`). Használj tizedespontot (pl. `5.0 / 100`)!")

    # === JÁTÉKMÓD 2: A 4 TECHNOLÓGIA ÖSSZEKAPCSOLÁSA ===
    else:
        st.subheader("🔗 Egy tranzakció útja a cégben (Java ➡️ SQL ➡️ Python ➡️ Power BI)")
        st.write("Kattints végig a 4 állomáson, nézd meg, hogyan adja át egyik rendszer a másiknak az adatot, majd válaszolj a zárókérdésre!")

        step_col1, step_col2, step_col3, step_col4 = st.columns(4)
        with step_col1:
            st.info("**1. ☕ Java (Webshop)**\n\nVásárló fizet ➡️ JSON kérés validálása ➡️ Mentés indítása")
        with step_col2:
            st.info("**2. 🗄️ SQL (Adatbázis)**\n\n`INSERT INTO tranzakciok` ➡️ Relációs táblák tárolása")
        with step_col3:
            st.info("**3. 🐍 Python (ETL)**\n\nAdatbázis kiolvasás ➡️ `fillna(0)` tisztítás ➡️ ÁFA számítás")
        with step_col4:
            st.info("**4. 📊 Power BI (Riport)**\n\n`CALCULATE` DAX mutatók ➡️ CEO döntéshozatal")

        st.divider()
        st.markdown("### 🧩 Architektúra-szimulátor: Hol szakad meg a lánc?")
        st.write("Tegyük fel, hogy a **Java pénztár** sikeresen rögzít egy új utalást `NULL` (üres) összeggel, az **SQL** eltárolja, a **Python** nem tisztítja (`fillna` nélkül továbbengedi), és így jut el a **Power BI**-ba.")

        pipeline_q = st.radio(
            "Mi fog történni a lánc végén a Power BI riportban, ha a Python ETL nem tisztította az adatot?",
            [
                "A) A Power BI automatikusan kitörli a hibás ügyfelet az SQL adatbázisból.",
                "B) Az átlagos kosárérték (`AVERAGE`) torzulni fog, vagy a DAX osztás hibát dobhat, miközben a CEO azt hiszi, minden rendben.",
                "C) A Java szerver azonnal újraindul."
            ],
            key="pipeline_quiz"
        )

        if st.button("🚀 Adatfolyam ellenőrzése (+50 XP)"):
            if pipeline_q.startswith("B)"):
                st.balloons()
                st.success("🏆 **Mesteri átlátás! (+50 XP)** Ez a 'Garbage In, Garbage Out' elv: ha az SQL/Python rétegben nem fogod meg a hibás adatot, a legszebb Power BI riport is hazudni fog!")
                add_xp(50)
            else:
                st.error("❌ Gondold végig: a Power BI csak olvasni tudja az adatot, de a rossz bemenetből torz statisztikát számol.")
# --- 7. FÜL: TOP 90% PARANCSOK (PÁRHUZAMOS ROSETTA-KŐ & VILLÁM-ARÉNA) ---
with tab7:
    st.header("⚡ A Programozás 90%-a: Top 10 Parancs 4 Nyelven")
    st.write("A legtöbb kód ugyanazt a 10 parancsot ismétli, csak más ruhában. Válassz egy küldetést, és nézd meg egymás mellett a 4 szoftver leggyakoribb parancsait!")

    TOP_90_COMMANDS = {
        "1. 🎯 SZŰRÉS (Csak a VIP tételek kellenek)": {
            "sztori": "A főnök csak a 100.000 Ft feletti, sikeres tranzakciókat akarja látni.",
            "parancsok": {
                "🐍 Python (Pandas)": ("df[df['osszeg'] > 100000]", "Szögletes zárójeles maszk (`df[...]`) vagy `.query()`"),
                "🗄️ SQL": ("WHERE osszeg > 100000", "A `WHERE` a kapuőr: a nem megfelelő sorokat be sem engedi."),
                "☕ Java (Stream)": (".filter(t -> t.getOsszeg() > 100000)", "A `.filter()` átengedi az igaz feltételű objektumokat."),
                "📊 Power BI (DAX)": ("FILTER(Tabla, Tabla[osszeg] > 100000)", "Vagy `CALCULATE(..., Tabla[osszeg] > 100000)`")
            },
            "kviz": "Melyik parancs szűr soronként az SQL-ben, még az összesítés előtt?",
            "opciok": ["A) WHERE", "B) GROUP BY", "C) ORDER BY"],
            "helyes": "A)"
        },
        "2. 🧮 ÖSSZESÍTÉS (Mennyi a bevétel kategóriánként?)": {
            "sztori": "Csoportosítsd az adatokat kategóriánként, és add össze a bevételt!",
            "parancsok": {
                "🐍 Python (Pandas)": ("df.groupby('kategoria')['osszeg'].sum()", "Előbb kupacokba rakjuk (`groupby`), utána összeadjuk (`.sum()`)."),
                "🗄️ SQL": ("SELECT kategoria, SUM(osszeg) FROM t GROUP BY kategoria", "Két kötelező pár: a `SUM()` és a `GROUP BY`."),
                "☕ Java (Stream)": (".collect(groupingBy(T::getKat, summingDouble(T::getOsszeg)))", "A `Collectors.groupingBy` csinálja a csoportosítást."),
                "📊 Power BI (DAX)": ("SUMMARIZE(Tabla, Tabla[kat], \"Ossz\", SUM(Tabla[osszeg]))", "Vagy egyszerűen egy mátrix vizuál + `SUM()` measure.")
            },
            "kviz": "Mi történik a Pandasban, ha csak `df.groupby('kategoria')`-t írsz összesítő függvény (`.sum()`, `.count()`) nélkül?",
            "opciok": ["A) Nem ír ki táblázatot, csak egy várakozó `DataFrameGroupBy` objektumot ad.", "B) Törli a kategóriákat.", "C) Átlagot számol."],
            "helyes": "A)"
        },
        "3. ➕ ÚJ OSZLOP / SZÁMÍTÁS (Bruttó ár = Nettó * 1.27)": {
            "sztori": "Számold ki minden sorra az ÁFÁ-s árat egy új oszlopba!",
            "parancsok": {
                "🐍 Python (Pandas)": ("df['brutto'] = df['netto'] * 1.27", "Vektorizált művelet: egyszerre szorozza meg az egész oszlopot."),
                "🗄️ SQL": ("SELECT netto, netto * 1.27 AS brutto FROM termekek", "Az `AS` adja az új számított oszlop nevét."),
                "☕ Java (Stream)": (".map(ar -> ar * 1.27)", "A `.map()` minden elemet átalakít egy új értékké."),
                "📊 Power BI (DAX)": ("Brutto = Tabla[netto] * 1.27", "Számított oszlopnál soronként szoroz.")
            },
            "kviz": "Melyik Java Stream parancs alakítja át a lista minden elemét (pl. nettóból bruttóba)?",
            "opciok": ["A) .filter()", "B) .map()", "C) .delete()"],
            "helyes": "B)"
        },
        "4. 🔗 ÖSSZEKAPCSOLÁS (Tranzakció + Ügyfél neve)": {
            "sztori": "A tranzakciók táblában csak az `ugyfel_id` van meg. Hozd át mellé az ügyfél nevét!",
            "parancsok": {
                "🐍 Python (Pandas)": ("pd.merge(tranz, ugyfel, on='ugyfel_id', how='left')", "A `merge` az Excel FKERES / SQL JOIN megfelelője."),
                "🗄️ SQL": ("FROM tranz t LEFT JOIN ugyfel u ON t.ugyfel_id = u.id", "Az `ON` mondja meg, melyik két kulcs ér össze."),
                "☕ Java": ("tranzakcio.getUgyfel().getNev()", "Objektum-orientált világban közvetlen hivatkozással lépünk át."),
                "📊 Power BI (DAX)": ("UgyfelNev = RELATED(Ugyfel[nev])", "A Model nézetben behúzott nyíl mentén nyúl át.")
            },
            "kviz": "Melyik DAX függvény húzza át a kapcsolt táblából az ügyfél nevét?",
            "opciok": ["A) MERGE()", "B) RELATED()", "C) JOIN()"],
            "helyes": "B)"
        },
        "5. 🛡️ ÜRES ÉRTÉK MENTÉSE (NULL / NaN bombák hatástalanítása)": {
            "sztori": "Ha egy mező üres (`NULL` / `None`), ne omoljon össze a matek, hanem legyen `0`!",
            "parancsok": {
                "🐍 Python (Pandas)": ("df['osszeg'] = df['osszeg'].fillna(0)", "A `.fillna()` betömi a lyukakat a táblázatban."),
                "🗄️ SQL": ("SELECT COALESCE(osszeg, 0) FROM tranzakciok", "Ha az első paraméter NULL, a másodikat adja vissza."),
                "☕ Java": ("Optional.ofNullable(osszeg).orElse(0.0)", "Az `Optional` véd a rettegett `NullPointerException` ellen."),
                "📊 Power BI (DAX)": ("Osszeg = COALESCE(SUM(Tabla[osszeg]), 0)", "Ugyanaz a parancs, mint SQL-ben: üres helyett 0-t mutat.")
            },
            "kviz": "Melyik parancs neve azonos az SQL-ben és a Power BI DAX-ban is az üres értékek cseréjére?",
            "opciok": ["A) fillna()", "B) COALESCE()", "C) Optional()"],
            "helyes": "B)"
        },
        "6. 🏆 RENDEZÉS & TOP LISTA (Ki a Top 3 vásárló?)": {
            "sztori": "Rendezd csökkenő sorrendbe a költéseket, és csak az első 3-at mutasd!",
            "parancsok": {
                "🐍 Python (Pandas)": ("df.sort_values('osszeg', ascending=False).head(3)", "`ascending=False` = csökkenő, `.head(3)` = első 3 sor."),
                "🗄️ SQL": ("ORDER BY osszeg DESC LIMIT 3", "`DESC` = csökkenő (Descending), `LIMIT 3` = top 3."),
                "☕ Java (Stream)": (".sorted(Comparator.reverseOrder()).limit(3)", "A `.limit(3)` itt is levágja a lista végét."),
                "📊 Power BI (DAX)": ("TOPN(3, Tabla, Tabla[osszeg], DESC)", "Közvetlenül egy Top N virtuális táblát ad vissza.")
            },
            "kviz": "Mit jelent az SQL-ben és a DAX-ban is a `DESC` kulcsszó?",
            "opciok": ["A) Csökkenő sorrendet (legnagyobbtól a legkisebbig).", "B) Növekvő sorrendet.", "C) A tábla leírását."],
            "helyes": "A)"
        },
        "7. 🔀 DÖNTÉS / ELÁGAZÁS (VIP vagy Normál?)": {
            "sztori": "Ha az összeg > 200.000 Ft, legyen 'VIP', különben 'Normál'!",
            "parancsok": {
                "🐍 Python": ("np.where(df['osszeg'] > 200000, 'VIP', 'Normál')", "Vagy egysoros Python: `'VIP' if x > 200000 else 'Normál'`"),
                "🗄️ SQL": ("CASE WHEN osszeg > 200000 THEN 'VIP' ELSE 'Normál' END", "Az SQL-ben a `CASE WHEN ... END` a feltételes elágazás."),
                "☕ Java": ("String szint = (osszeg > 200000) ? \"VIP\" : \"Normál\";", "Klasszikus `if / else` vagy rövidített `? :` operátor."),
                "📊 Power BI (DAX)": ("IF(Tabla[osszeg] > 200000, \"VIP\", \"Normál\")", "Pontosan úgy működik, mint az Excel `HA` függvénye.")
            },
            "kviz": "Hogyan írjuk az `IF / ELSE` logikát egy SQL `SELECT` lekérdezésen belül?",
            "opciok": ["A) IF ... ENDIF", "B) CASE WHEN ... THEN ... ELSE ... END", "C) SWITCH ... STOP"],
            "helyes": "B)"
        },
        "8. 🧹 DUPLIKÁCIÓ-IRTÁS (Egyedi értékek kinyerése)": {
            "sztori": "Szűrd ki a többször szereplő ügyfeleket vagy kategóriákat!",
            "parancsok": {
                "🐍 Python (Pandas)": ("df.drop_duplicates(subset=['ugyfel_id'])", "Vagy egyedi értékek listája: `df['kategoria'].unique()`"),
                "🗄️ SQL": ("SELECT DISTINCT kategoria FROM tranzakciok", "A `DISTINCT` csak az egyedi sorokat hagyja meg."),
                "☕ Java (Stream)": (".distinct()", "Vagy beteheted az elemeket egy `Set<String>` halmazba."),
                "📊 Power BI (DAX)": ("DISTINCTCOUNT(Tabla[ugyfel_id])", "Megszámolja, hány különböző ügyfél vásárolt.")
            },
            "kviz": "Melyik parancs szerepel pontosan ugyanazzal a szóval (`distinct`) az SQL-ben és a Java Stream-ben is?",
            "opciok": ["A) unique", "B) distinct", "C) drop_duplicates"],
            "helyes": "B)"
        }
    }

    mission = st.selectbox("🎯 Válassz műveletet (A programozás 90%-a ebből áll):", list(TOP_90_COMMANDS.keys()))
    data = TOP_90_COMMANDS[mission]

    st.info(f"📖 **Üzleti helyzet:** {data['sztori']}")

    # 2x2-es kártyarács a 4 szoftver párhuzamos összehasonlításához
    r1_c1, r1_c2 = st.columns(2)
    r2_c1, r2_c2 = st.columns(2)
    cards = [r1_c1, r1_c2, r2_c1, r2_c2]

    for idx, (tech_name, (cmd, desc)) in enumerate(data["parancsok"].items()):
        with cards[idx]:
            st.subheader(tech_name)
            lang_code = "python" if "Python" in tech_name else ("sql" if "SQL" in tech_name else ("java" if "Java" in tech_name else "dax"))
            st.code(cmd, language=lang_code)
            st.caption(f"💡 {desc}")

    st.divider()
    st.subheader("⚡ Gyors-teszt (+25 XP)")
    st.write(f"**{data['kviz']}**")
    q_ans = st.radio("Válaszd ki a helyes parancsot:", data["opciok"], key=f"top90_q_{mission}")

    if st.button("🚀 Válasz ellenőrzése", key=f"top90_btn_{mission}"):
        if q_ans.startswith(data["helyes"]):
            st.success("🎯 **Telitalálat! (+25 XP)** Ez a parancs már a kisujjadban van!")
            add_xp(25)
        else:
            st.error("❌ Nézd meg újra a fenti 4 kártyát, ott van a megoldás!")

