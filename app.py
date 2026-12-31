import random
import pandas as pd
import streamlit as st

from rosetta_bank import ROSETTA_MISSIONS
from tasks import (
    ARCHITECTURE_GUIDE,
    CEO_CRISES,
    LEGO_PILLARS,
    MYSTERY_CASES,
    SABOTAGE_SCENARIOS,
)
# --- EU-S JOGI NYILATKOZAT ÉS JELSZAVAS VÉDELEM ---
def check_auth_and_terms():
    """Jelszó és kötelező EU-s / oktatási nyilatkozat ellenőrzése."""
    if st.session_state.get("authenticated", False):
        return True

    st.title("💻 SQL • Python • Power BI • Java Gyakorló")
    st.subheader("Belépés és Kötelező Tájékoztató")

    # EU AI Act, GDPR és Szoftverfejlesztési/Oktatási Disclaimer doboz
    with st.container(border=True):
        st.markdown("### 🇪🇺 Kötelező EU-s és Szakmai Tájékoztató")
        st.markdown("""
        * **Átláthatóság (EU AI Act – 2024/1689 rendelet 50. cikk):** Az alkalmazás automatizált / mesterséges intelligencia alapú algoritmusokat használ a programozási feladatok, SQL-lekérdezések, DAX-képletek és magyarázatok összeállításához. A generált kódok tartalmazhatnak szintaktikai, logikai vagy verzióeltérésből adódó hibákat.
        * **Oktatási és technikai felelősségkizárás:** Ez az eszköz kizárólag egyéni tanulást és gyakorlást segítő segédanyag. **Nem helyettesíti** a hivatalos szoftverdokumentációkat és az akkreditált tananyagokat. A generált kódokat és lekérdezéseket éles (produkciós) adatbázisokon vagy rendszereken kizárólag alapos tesztelés után, saját felelősségre használd!
        * **Adatvédelem (GDPR – 2016/679 rendelet):** Az alkalmazás nem gyűjt és nem tárol személyes adatokat vagy feltöltött üzleti adatbázisokat, a felület működéséhez kizárólag a munkamenet fenntartásához szükséges technikai munkamenet-azonosítókat (session state) használja.
        """)

        accepted = st.checkbox(
            "Elolvastam és tudomásul vettem a fenti EU-s átláthatósági, adatvédelmi és szakmai feltételeket."
        )

    password = st.text_input("Hozzáférési jelszó", type="password", placeholder="Add meg a jelszót...")

    if st.button("Belépés az alkalmazásba", type="primary"):
        if not accepted:
            st.warning("⚠️ A belépéshez el kell fogadnod a kötelező tájékoztatót!")
        elif password == st.secrets["APP_PASSWORD"]:
            st.session_state["authenticated"] = True
            st.rerun()
        else:
            st.error("❌ Hibás jelszó!")

    return False

# Ha nincs hitelesítve, megállítjuk az app futását
if not check_auth_and_terms():
    st.stop()
# --------------------------------------------------

# --- 1. MEMÓRIA (SESSION STATE) ---
if "xp" not in st.session_state:
    st.session_state.xp = 0
if "completed_tasks" not in st.session_state:
    st.session_state.completed_tasks = set()
if "ceo_budget" not in st.session_state:
    st.session_state.ceo_budget = 100000
if "ceo_reputation" not in st.session_state:
    st.session_state.ceo_reputation = 100
if "mystery_idx" not in st.session_state:
    st.session_state.mystery_idx = 0
if "crisis_idx" not in st.session_state:
    st.session_state.crisis_idx = 0


def add_xp(points: int, task_id: str | None = None) -> None:
    if task_id:
        if task_id in st.session_state.completed_tasks:
            st.toast("ℹ️ Ezt a feladatot már teljesítetted (XP már jóváírva)!")
            return
        st.session_state.completed_tasks.add(task_id)
    st.session_state.xp += points
    st.toast(f"🎉 +{points} XP jóváírva!")


def get_rank_info(xp: int):
    if xp < 100:
        return "🌱 Gyakornok", xp / 100, "Következő szint: Junior (100 XP)"
    elif xp < 250:
        return "💻 Junior Fejlesztő", (xp - 100) / 150, "Következő szint: Medior (250 XP)"
    elif xp < 450:
        return "🏗️ Medior Architekt", (xp - 250) / 200, "Következő szint: Fintech CTO (450 XP)"
    else:
        return "👑 Fintech CTO (Mester)", 1.0, "Elérted a legmagasabb rangot!"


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
st.caption("Interaktív Masterclass • Java • SQL • Python • Power BI • Algoritmusok")

rank_title, rank_progress, rank_next = get_rank_info(st.session_state.xp)

c1, c2, c3, c4, c5 = st.columns([1.2, 1, 1, 1, 1])
c1.metric("🏅 Rang", rank_title)
c2.metric("⭐ XP", f"{st.session_state.xp}")
c3.metric("💰 CEO Tőke", f"${st.session_state.ceo_budget:,}")
c4.metric("🛡️ Hírnév", f"{st.session_state.ceo_reputation}%")
xray_mode = c5.toggle("🩻 Röntgen-mód", value=True)

st.progress(rank_progress, text=f"{rank_next} | Teljesített feladatok: {len(st.session_state.completed_tasks)} db")
st.divider()

tab1, tab2, tab3, tab4, tab5, tab6, tab7, tab8, tab9, tab10, tab11, tab12, tab13 = st.tabs([
    "🧱 1. City Lego",
    "🔍 2. Nyomozás",
    "💥 3. Káosz-mérnök",
    "💼 4. CEO Szimulátor",
    "🏗️ 5. Kód-Röntgen",
    "🛠️ 6. Hibakereső",
    "⚡ 7. Top 90% & Nyelvtan",
    "🧠 8. Algoritmusok",
    "🎓 9. Mestervizsga",
    "🧩 10. Kód-Legó Sandbox",
    "🐙 11. GitHub & Importok",
    "🚀 12. Élesítés & Üzlet",
    "🏢 13. Nagyvállalati ERP (SAP)"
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
        add_xp(15, f"lego_{pillar_name}")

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
            add_xp(25, f"mystery_{st.session_state.mystery_idx}")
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
            add_xp(50, f"crisis_{st.session_state.crisis_idx}")
        else:
            st.session_state.ceo_budget -= crisis["koltseg"]
            st.session_state.ceo_reputation = max(0, st.session_state.ceo_reputation - crisis["hirnev_buko"])
            st.error(
                f"💸 **(-${crisis['koltseg']:,} | -{crisis['hirnev_buko']}% Hírnév)** {crisis['hiba_uzenet']}"
            )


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
# --- 7. FÜL: TOP 90% PARANCSOK + NYELVTANI MONDATELEMZŐ ---
with tab7:
    st.header("⚡ A Programozás 90%-a: 12 Alapművelet 4 Nyelven")
    st.write("Ha tudod, hol az **Alany**, az **Állítmány** és a **Tárgy**, bármilyen kódot azonnal összeraksz!")

    with st.expander("📖 Nyelvtani Röntgen: Alany, Állítmány, Tárgy a 4 nyelvben (Kattints a puskához!)", expanded=False):
        st.markdown("""

        | Nyelv | Mondatszerkezet (Szórend) | Példa mondatrészekre bontva |
        | :--- | :--- | :--- |
        | **🐍 Python** | `ALANY . ÁLLÍTMÁNY ( TÁRGY )` | **`df`** *(Alany)* **`.groupby`** *(Állítmány)* **`('kategoria')`** *(Tárgy)* |
        | **🗄️ SQL** | `ÁLLÍTMÁNY + TÁRGY + HELYHATÁROZÓ + FELTÉTEL` | **`SELECT`** *(Állítmány)* **`nev`** *(Tárgy)* **`FROM ugyfelek`** *(Honnan?)* **`WHERE ...`** *(Feltétel)* |
        | **☕ Java** | `ALANY . ÁLLÍTMÁNY ( BEMENET -> KIMENET )` | **`stream`** *(Alany)* **`.map`** *(Állítmány)* **`(ar -> ar * 1.27)`** *(Miből -> Mi lesz)* |
        | **📊 DAX** | `ÚJ ALANY = ÁLLÍTMÁNY ( TÁRGY , FELTÉTEL )` | **`VIP =`** *(Új fogalom)* **`CALCULATE`** *(Állítmány)* **`(SUM(...), Szint="VIP")`** *(Mit, Feltétel)* |
        
        ---
        ### 🧠 Miért pont ez a szórendjük? (A 4 nyelv "személyisége")
        * **🐍 Python (Recept-logika):** Általános nyelv, meg kell szólítanod az eszközt (`pd` vagy `df`), beteszed a tálba az alapanyagot, majd fűszerezed a paraméterekkel (*hogyan* csinálja).
        * **🗄️ SQL (Kívánságlista):** Nem érdekli a *hogyan*, csak a végeredmény. Élőbeszédszerűen azzal kezdi, **mit kérsz** (`SELECT`), utána mondja meg, **honnan** (`FROM`), és végül a **feltételt** (`WHERE`). *(Érdekesség: a gép hátulról előre hajtja végre!)*
        * **☕ Java (Tárgy-láncolás):** Valódi objektumokban gondolkodik, nem táblázatokban. Birtokos szerkezettel lépkedsz egyik tárgyból a másikba (`tranzakcio.getUgyfel().getNev()`).
        * **📊 DAX (Excel-egyenlet):** Előre összekötött adatmodellben él. Bal oldalon az új oszlop neve áll (`UgyfelNev =`), jobb oldalon a képlet – a kapcsolatokat már behúztad korábban, így csak hivatkozol rájuk (`RELATED`).
        """)

    mission = st.selectbox("🎯 Válassz műveletet (12 alapvető építőkő):", list(ROSETTA_MISSIONS.keys()), key="t7_mission")
    data = ROSETTA_MISSIONS[mission]

    st.info(f"📖 **Üzleti helyzet:** {data['sztori']}")

    r1_c1, r1_c2 = st.columns(2)
    r2_c1, r2_c2 = st.columns(2)
    cards = [r1_c1, r1_c2, r2_c1, r2_c2]

    for idx, (tech_name, (cmd, desc)) in enumerate(data["parancsok"].items()):
        with cards[idx]:
            st.subheader(tech_name)
            lang_code = "python" if "Python" in tech_name else ("sql" if "SQL" in tech_name else ("java" if "Java" in tech_name else "dax"))
            st.code(cmd, language=lang_code)
            st.caption(f"🧩 **Nyelvtan:** {desc}")

    # --- ÚJ RÉSZ: MÉLYEBB LOGIKAI MAGYARÁZAT A KÁRTYÁK ALATT ---
    with st.expander("💡 Miért így épülnek fel ezek az utasítások? (Fordítás emberi nyelvre)"):
        st.markdown("""
        Minden nyelv más programozási szemléletre épül. Így mondaná ki hangosan ugyanazt a feladatot a 4 nyelv:

        * 🐍 **Python (Procedurális / Eszközközpontú):** *„Pandas, fogd ezt a táblázatot, és lépésről lépésre hajtsd végre rajta ezeket a műveleteket!”*
        * 🗄️ **SQL (Deklaratív / Eredményközpontú):** *„Add ide ezeket az adatokat ebből a táblából, ezekkel a feltételekkel – te pedig (adatbázis) oldd meg, hogyan keresed ki!”*
        * ☕ **Java (Objektumorientált / Tárgyközpontú):** *„Fogd ezt a konkrét objektumot, nyúlj bele a zsebébe a következő tárgyért, és kérd el annak a tulajdonságát!”*
        * 📊 **Power BI / DAX (Funkcionális / Modellközpontú):** *„Ez az új fogalom legyen egyenlő azzal a számítással, ami a már előre összekötött táblákból következik!”*
        """)

    st.divider()

    # === MONDATELEMZŐ KÓD-KIRAKÓ MINIJÁTÉK (MIND A 4 NYELVEN!) ===
    st.subheader("🧩 Mondatelemző Kód-Kirakó (Válassz nyelvet!) — +35 XP")

    kirako_tech = st.radio(
        "Melyik nyelven szeretnéd összerakni a mondatot?",
        list(data["parancsok"].keys()),
        horizontal=True,
        key=f"kirako_lang_{mission}"
    )

    AUTO_PUZZLES = {
        "1. 🎯 SZŰRÉS (Csak a VIP tételek kellenek)": {
            "🐍 Python (Pandas)": ["df[ (Alany: táblázat nyitás)", "df['osszeg'] > 100000 (Feltétel)", "] (Zárás)"],
            "🗄️ SQL": ["SELECT * (Állítmány + Tárgy)", "FROM tranzakciok (Honnan)", "WHERE osszeg > 100000 (Feltétel)"],
            "☕ Java (Stream)": ["tranzakciok.stream() (Alany + Futószalag)", ".filter( (Állítmány)", "t -> t.getOsszeg() > 100000) (Mellékmondat)"],
            "📊 Power BI (DAX)": ["VIP = CALCULATE( (Új alany + Állítmány)", "SUM(Tabla[osszeg]), (Tárgy)", "Tabla[osszeg] > 100000) (Feltétel)"]
        },
        "2. 🎯 TÖBBSZÖRÖS SZŰRÉS (ÉS / VAGY feltételek)": {
            "🐍 Python (Pandas)": ["df[ (Alany)", "(df['statusz'] == 'Sikeres') (1. Feltétel)", "& (df['kat'] == 'Elektronika')] (ÉS + 2. Feltétel)"],
            "🗄️ SQL": ["SELECT * FROM t (Alap lekérdezés)", "WHERE statusz = 'Sikeres' (1. Feltétel)", "AND kat = 'Elektronika' (2. Feltétel)"],
            "☕ Java (Stream)": [".filter(t -> (Állítmány + Elem)", "t.isSikeres() (1. Feltétel)", "&& t.getKat().equals(\"Elektronika\")) (ÉS + 2. Feltétel)"],
            "📊 Power BI (DAX)": ["Szurt = CALCULATE(SUM(T[osszeg]), (Alap számítás)", "T[statusz]=\"Sikeres\", (1. Feltétel)", "T[kat]=\"Elektronika\") (2. Feltétel)"]
        },
        "3. 🧮 ÖSSZESÍTÉS (Mennyi a bevétel kategóriánként?)": {
            "🐍 Python (Pandas)": ["df (Alany)", ".groupby('kategoria') (1. Állítmány: csoportosítsd)", "['osszeg'] (Tárgy)", ".sum() (2. Állítmány: add össze)"],
            "🗄️ SQL": ["SELECT kategoria, SUM(osszeg) (Állítmány + Tárgyak)", "FROM t (Honnan)", "GROUP BY kategoria (Csoportosítás)"],
            "☕ Java (Stream)": ["lista.stream() (Alany + Futószalag)", ".collect( (Állítmány)", "groupingBy(T::getKat)) (Csoportosító szabály)"],
            "📊 Power BI (DAX)": ["Ossz = SUMMARIZE(Tabla, (Új alany + Állítmány + Tábla)", "Tabla[kat], (Csoportosító oszlop)", "\"Bev\", SUM(Tabla[osszeg])) (Új oszlop + Összeg)"]
        },
        "4. 🔎 ÖSSZESÍTÉS UTÁNI SZŰRÉS (Csak a 500e Ft feletti kategóriák)": {
            "🐍 Python (Pandas)": ["df.groupby('kat')['osszeg'].sum() (Alap összesítés)", ".loc[ (Szűrő nyitás)", "lambda x: x > 500000] (Utószűrő feltétel)"],
            "🗄️ SQL": ["SELECT kat, SUM(osszeg) FROM t (Alap + Összeg)", "GROUP BY kat (Csoportosítás)", "HAVING SUM(osszeg) > 500000 (Utószűrő)"],
            "☕ Java (Stream)": [".entrySet().stream() (Map futószalagra)", ".filter( (Állítmány)", "e -> e.getValue() > 500000) (Érték szűrés)"],
            "📊 Power BI (DAX)": ["NagyKat = FILTER( (Új alany + Állítmány)", "VALUES(T[kat]), (Egyedi kategóriák)", "[OsszBevetel] > 500000) (Utószűrő feltétel)"]
        },
        "5. ➕ ÚJ OSZLOP / SZÁMÍTÁS (Bruttó ár = Nettó * 1.27)": {
            "🐍 Python (Pandas)": ["df['brutto'] = (Cél-doboz)", "df['netto'] (Forrás-alany)", "* 1.27 (Művelet)"],
            "🗄️ SQL": ["SELECT netto * 1.27 (Állítmány + Képlet)", "AS brutto (Új oszlopnév)", "FROM termekek (Honnan)"],
            "☕ Java (Stream)": ["arak.stream() (Alany + Futószalag)", ".map( (Állítmány)", "ar -> ar * 1.27) (Átalakítás)"],
            "📊 Power BI (DAX)": ["Brutto = (Új alany)", "Tabla[netto] (Tábla[Oszlop])", "* 1.27 (Művelet)"]
        },
        "6. 🔗 ÖSSZEKAPCSOLÁS (Tranzakció + Ügyfél neve)": {
            "🐍 Python (Pandas)": ["pd.merge(tranz, ugyfel, (Állítmány + Két tábla)", "on='ugyfel_id', (Kapocs kulcs)", "how='left') (Illesztés módja)"],
            "🗄️ SQL": ["SELECT * FROM tranz t (Alap tábla)", "LEFT JOIN ugyfel u (Kapcsolt tábla)", "ON t.ugyfel_id = u.id (Kapocs feltétel)"],
            "☕ Java": ["tranzakcio (Alany)", ".getUgyfel() (1. Lépés: átlépés)", ".getNev() (2. Lépés: adat lekérés)"],
            "📊 Power BI (DAX)": ["UgyfelNev = (Új alany)", "RELATED( (Állítmány)", "Ugyfel[nev]) (Tábla[Oszlop])"]
        }
    }

    mission_puzzles = AUTO_PUZZLES.get(mission, {})
    helyes_sorrend = mission_puzzles.get(kirako_tech, data["kirako_elemek"])

    kevert_opciok = helyes_sorrend[1:] + [helyes_sorrend[0]] if len(helyes_sorrend) > 1 else helyes_sorrend

    user_order = st.multiselect(
        f"Rakd helyes sorrendbe a(z) **{kirako_tech}** mondatrészeket (1. lépéstől az utolsóig):",
        options=kevert_opciok,
        key=f"kirako_{mission}_{kirako_tech}"
    )

    if user_order:
        assembled = " ".join([item.split(" (")[0] for item in user_order])
        st.caption("👀 **Így áll össze a kódod eddig:**")
        st.code(
            assembled,
            language="sql" if "SQL" in kirako_tech else ("python" if "Python" in kirako_tech else ("java" if "Java" in kirako_tech else "dax"))
        )

    if st.button("✅ Mondatszerkezet ellenőrzése", key=f"kirako_btn_{mission}_{kirako_tech}"):
        if user_order == helyes_sorrend:
            st.balloons()
            st.success(f"🏆 **Tökéletes {kirako_tech} mondatszerkezet! (+35 XP)**")
            add_xp(35)
        elif len(user_order) < len(helyes_sorrend):
            st.warning("⚠️ Még nem választottad ki az összes mondatrészt!")
        else:
            st.error("❌ A sorrend még nem stimmel! Nézd meg a fenti kártyákon a mondatrészeket.")


# --- 8. FÜL: JÁTÉKOS ALGORITMUS ARÉNA (1/2 rész) ---
with tab8:
    st.header("🧠 Algoritmus Aréna: Hogyan gondolkodik a gép villámgyorsan?")
    st.write("Az egyetemi algoritmusokat itt nem száraz matekkal, hanem **lépésről lépésre lebontott gépi működéssel és sebesség-tesztekkel** érted meg!")

    algo_topic = st.selectbox(
        "Válassz egy kulcsfontosságú algoritmust / elvet:",
        [
            "🔍 1. Lineáris vs. Bináris keresés (1 millió tranzakció átkutatása)",
            "⚡ 2. Hash Map / Dictionary (O(1) azonnali csalás-ellenőrzés)",
            "🐢 3. Big-O Sebességmérő (Miért fagy le a dupla ciklus?)",
            "🔄 4. Rekurzió (Mappák és céges hierarchia bejárása)",
            "📊 5. Sorba rendezés: Bubble Sort vs. QuickSort (Oszd meg és uralkodj!)",
            "🕸️ 6. Gráfok & Útvonalkeresés (Pénzmosási láncok felderítése)",

        ]
    )

    st.divider()

    # === 1. BINÁRIS KERESÉS SZIMULÁTOR ===
    if "Bináris" in algo_topic:
        st.subheader("🔍 Keresés 1.000.000 rendezett tranzakció között")
        st.info("💡 **Alapelv:** Ha a lista sorba van rendezve, sosem egyesével nézzük végig (`O(n)`), hanem mindig középen felezzük (`O(log n)` – mint a telefonkönyvet).")

        c_lin, c_bin = st.columns(2)
        with c_lin:
            st.warning("🐢 **Lineáris keresés (Egyesével)**\n\n1.000.000 elemnél legrosszabb esetben **1.000.000 lépés**.")
            st.code("for id in tranzakcio_ids:\n    if id == keresett: return True", language="python")
        with c_bin:
            st.success("🚀 **Bináris keresés (Felező)**\n\n1.000.000 elemnél legrosszabb esetben is csak **20 lépés**!")
            st.code("while bal <= jobb:\n    kozep = (bal + jobb) // 2\n    # Mindig eldobjuk a lista felét!", language="python")

        st.markdown("### 🎮 Próbáld ki élőben! Találd meg a `73`-as tranzakciót felezéssel:")
        lista = [10, 22, 35, 48, 51, 64, 73, 89, 95]
        st.write(f"**Rendezett lista (9 elem):** `{lista}`")

        lepes = st.radio(
            "1. lépés: A lista középső eleme az `51` (index: 4). A `73` nagyobb, mint `51`. Merre megy tovább az algoritmus?",
            [
                "A) Eldobja a bal oldalt (`10..51`), és csak a jobb oldali `[64, 73, 89, 95]` részben keres tovább.",
                "B) Újrakezdi az elejéről (`10`-től).",
                "C) Összekeveri a listát."
            ],
            key="bin_q"
        )
        if st.button("🔎 Lépés ellenőrzése (+30 XP)", key="bin_btn"):
            if lepes.startswith("A)"):
                st.success("🎯 **Telitalálat! (+30 XP)** Egyetlen összehasonlítással kidobtuk a fél adatbázist!")
                add_xp(30)
            else:
                st.error("❌ Mivel a lista rendezett, az `51`-nél kisebb számok között biztosan nincs ott a `73`!")

    # === 2. HASH MAP / DICTIONARY ===
    elif "Hash Map" in algo_topic:
        st.subheader("⚡ Hash Map (Python `dict` / Java `HashMap`): Azonnali találat")
        st.info("💡 **Alapelv:** A lista (`list`) olyan, mint egy kupac számla az asztalon: végig kell túrni. A Hash Map (`dict` / `set`) egy **matematikai postafiók-rendszer**, ami keresgélés nélkül azonnal a pontos fiókra ugrik!")

        with st.expander("⚙️ Hogyan csinálja ezt a gép? (A Hash-függvény titka)", expanded=True):
            st.markdown("""
            1. **Matematikai ujjlenyomat (Hash):** Amikor beteszed a `"4532-8811"` kártyaszámot a `set`-be, a gép egy villámgyors képlettel (Hash-függvénnyel) kiszámol belőle egy **memória-fiók számot** (pl. `42-es fiók`), és beteszi oda.
            2. **Nincs végigolvasás kereséskor:** Amikor 5 perc múlva megkérdezed: *„Benne van a `4532-8811`?”*, a gép **nem kezdi el elölről olvasni** a 100.000 kártyát!
            3. **Azonnali ugrás (`O(1)`):** Újra lefuttatja ugyanazt a képletet, megkapja, hogy `42-es fiók`, benéz a 42-es fiókba, és **1etlen lépésből** megmondja, hogy ott van-e. Akár 100 elem van, akár 100 millió, mindig 1 ugrás!
            """)

        col1, col2 = st.columns(2)
        with col1:
            st.error("🐢 **Lassú lista-keresés (`O(n)`)**")
            st.code("tiltott_kartyak = ['1111', '2222', ...]\nif kartya in tiltott_kartyak: # 1-től 100.000-ig egyesével nézi!", language="python")
        with col2:
            st.success("⚡ **Villámgyors Hash Set (`O(1)`)**")
            st.code("tiltott_set = {'1111', '2222', ...}\nif kartya in tiltott_set: # Kiszámolja a fiókot és odaugrik!", language="python")

        q_hash = st.radio(
            "Egy fizetési kapun másodpercenként 5.000 kártyát ellenőrzünk egy 100.000 elemű tiltólistán. Melyik adatszerkezetet használod?",
            [
                "A) Sima Python `list` vagy Java `ArrayList`.",
                "B) Hash-alapú `set` vagy `dict` (`HashMap`), mert a fiók-számítás miatt 1 lépésből megtalálja az adatot.",
                "C) Szöveges fájlt minden kérésnél."
            ],
            key="hash_q"
        )
        if st.button("⚡ Válasz ellenőrzése (+30 XP)", key="hash_btn"):
            if q_hash.startswith("B)"):
                st.success("🎯 **Helyes! (+30 XP)** A Hash-tábla a modern szoftverek leggyakoribb gyorsító trükkje!")
                add_xp(30)
            else:
                st.error("❌ Listánál 100.000 elem átvizsgálása minden egyes fizetésnél lefagyasztaná a szervert.")
    # === 3. BIG-O SEBESSÉGMÉRŐ ===
    elif "Big-O" in algo_topic:
        st.subheader("🐢 Big-O Komplexitás: Hány műveletet végez a gép?")
        st.write("Húzd a csúszkát, és nézd meg, hogyan robban fel a műveletszám, ha **ciklusba ágyazol egy másik ciklust (`O(n²)`)**!")

        with st.expander("⚙️ Miért ennyire lassú a dupla ciklus, és hogyan csinálja gyorsan az SQL / Pandas?", expanded=True):
            st.markdown("""
            * **Mi a baj a dupla ciklussal (`O(n²)`)?** Képzelj el 1.000 ügyfelet és 1.000 számlát két külön papírkupacban. A dupla ciklus megfogja az **1. ügyfelet**, és egyesével végignézi mind az **1.000 számlát**. Aztán megfogja a **2. ügyfelet**, és megint végignézi mind az **1.000 számlát**. Ez `1.000 × 1.000 = 1.000.000` összehasonlítás!
            * **Hogyan gyorsítja fel a `JOIN` / `merge()` (`O(n)`-re)?** Előbb csinál a számlákból egy **Hash Map (postafiók) indexet** ügyfél-ID alapján (`1.000 lépés`). Ezután végigmegy az ügyfeleken, és mindegyikhez **1 ugrással** kiveszi a fiókból a számláit (`1.000 lépés`). Összesen `2.000 lépés` az `1.000.000` helyett!
            """)

        n_elems = st.slider("Adatsorok száma (N):", min_value=10, max_value=10000, value=1000, step=100)

        m1, m2, m3 = st.columns(3)
        m1.metric("⚡ O(1) - Hash lookup", "1 művelet", "Azonnali")
        m2.metric("🚗 O(n) - Indexelt JOIN", f"{n_elems*2:,} művelet", "Lineáris (Villámgyors)")
        m3.metric("💥 O(n²) - Dupla ciklus", f"{n_elems**2:,} művelet", "Veszélyes!", delta_color="inverse")

        st.code("""# VESZÉLYES O(n²) MINTA (Ciklus a ciklusban):
for u in ugyfelek:          # 1.000-szer fut
    for t in tranzakciok:   # Minden körben 1.000-szer fut -> 1.000.000 lépés!
        if u.id == t.ugyfel_id: ...""", language="python")

        q_bigo = st.radio(
            "Hogyan váltod ki a lassú `O(n²)` dupla ciklust két tábla összekapcsolásánál?",
            [
                "A) Gyorsabb processzort veszel.",
                "B) SQL `JOIN`-nal, Pandas `merge()`-dzsel vagy Hash Map (`dict`) indexeléssel `O(n)`-re gyorsítod.",
                "C) Ráteszel még egy harmadik ciklust."
            ],
            key="bigo_q"
        )
        if st.button("🚀 Optimalizálás ellenőrzése (+35 XP)", key="bigo_btn"):
            if q_bigo.startswith("B)"):
                st.balloons()
                st.success("🏆 **Senior gondolkodás! (+35 XP)** Ezért használunk JOIN-t és Hash-indexet dupla ciklus helyett!")
                add_xp(35)
            else:
                st.error("❌ A hardver nem ment meg egy négyzetes (`O(n²)`) algoritmustól!")

    # === 4. REKURZIÓ ===
    elif "Rekurzió" in algo_topic:
        st.subheader("🔄 Rekurzió: Amikor egy függvény önmagát hívja meg")
        st.info("💡 **Alapelv:** Akkor használjuk, ha egy fa-szerkezetben nem tudjuk előre, milyen mélyre kell lemenni (pl. mappák a mappákban, vagy leányvállalatok alatt lévő újabb cégek).")

        with st.expander("⚙️ Mi történik a gép memóriájában rekurzió közben? (A Hívási Verem / Call Stack)", expanded=True):
            st.markdown("""
            1. **Lefelé menet (Feladatok félretétele):** A `mappa_meret("Céges_Adatok")` elindul, látja, hogy van benne egy `"2026"` almappa. Félreteszi a számolást egy **várólistára (Call Stack)**, és elindítja önmagát a `"2026"` mappára.
            2. **Eléri az alját (Base Case / Kilépési pont):** A `"2026"` mappában már nincs több almappa! Itt megáll a lefelé ásás, és visszaadja a saját méretét (`50 MB`).
            3. **Visszafelé menet (Összeadás):** A félretett `"Céges_Adatok"` megkapja az `50 MB`-ot, hozzáadja a saját fájljai méretét (`10 MB`), és kész a `60 MB`-os végeredmény!
            * **Miért jobb ez, mint a `for` ciklus?** Mert egy sima `for` ciklussal csak 1 szint mélyre látnál be, de nem tudod előre, hogy 2 vagy 15 almappa van egymásba ágyazva!
            """)

        st.code("""def mappa_meret(mappa):
    osszeg = mappa.sajat_meret
    for almappa in mappa.almappak:
        osszeg += mappa_meret(almappa)  # <--- Félreteszi a jelenlegit, és lejjebb ás!
    return osszeg                       # <--- Kilépési pont (Base Case), ha nincs több almappa""", language="python")

        q_rec = st.radio(
            "Mi a legfontosabb szabály minden rekurzív algoritmusnál, különben `RecursionError` (végtelen hívás) lesz a vége?",
            [
                "A) Kell egy kilépési feltétel (Base Case), ahol már nem hívja meg újra önmagát.",
                "B) Mindig `for` ciklust kell írni elé.",
                "C) Csak egész számokkal működik."
            ],
            key="rec_q"
        )
        if st.button("🔄 Rekurzió ellenőrzése (+30 XP)", key="rec_btn"):
            if q_rec.startswith("A)"):
                st.success("🎯 **Tökéletes! (+30 XP)** Kilépési feltétel nélkül a rekurzió megtölti a várólistát (Stack Overflow)!")
                add_xp(30)
            else:
                st.error("❌ Kilépési feltétel (Base Case) nélkül a függvény a végtelenségig hívná önmagát.")

    # === 5. SORBA RENDEZÉS (QUICKSORT) ===
    elif "Sorba rendezés" in algo_topic:
        st.subheader("📊 Sorba rendezés: Lassú cserebere vs. QuickSort (Oszd meg és uralkodj!)")
        st.info("💡 **Alapelv:** A `ORDER BY` és a `.sort_values()` a motorháztető alatt nem szomszédos elemeket cserélget (`O(n²)`), hanem **kiválaszt egy vezérelemet (Pivot)**, és kettévágja a listát (`O(n log n)`).")

        with st.expander("⚙️ Hogyan csinálja ezt a QuickSort 3 lépésben?", expanded=True):
            st.markdown("""
            1. **Vezérelem (Pivot) választás:** Kiválaszt egy számot a listából (pl. `50.000 Ft`).
            2. **Kettéválogatás:** Minden `50.000`-nél kisebb összeget balra dob, minden nagyobbat jobbra. *(Máris a végleges helyére került az `50.000`, és a bal oldaliaknak soha többé nem kell találkozniuk a jobb oldaliakkal!)*
            3. **Ismétlés (Rekurzió):** Ugyanezt megcsinálja külön a bal kupacra és külön a jobb kupacra, amíg minden sorba nem áll.
            """)

        st.code("""# Pythonban a beépített .sort() / sorted() a Timsort (Merge + Insertion Sort) hibridet használja:
tranzakciok.sort(key=lambda t: t["osszeg"], reverse=True)""", language="python")

        q_sort = st.radio(
            "Miért gyorsabb sokkal az 'Oszd meg és uralkodj' rendezés (QuickSort/Timsort), mint a szomszédos elemek cserélgetése (Bubble Sort)?",
            [
                "A) Mert a kettéosztás után a kisebb és nagyobb elemek csoportjait már soha nem kell egymással összehasonlítani.",
                "B) Mert kitörli a páratlan számokat.",
                "C) Mert csak 10 elemig működik."
            ],
            key="sort_q"
        )
        if st.button("📊 Rendezés ellenőrzése (+35 XP)", key="sort_btn"):
            if q_sort.startswith("A)"):
                st.success("🎯 **Telitalálat! (+35 XP)** Ez az 'Oszd meg és uralkodj' (Divide & Conquer) elv lényege!")
                add_xp(35, "algo_quicksort")
            else:
                st.error("❌ Gondolj a Pivot elemre: ami tőle balra van, az biztosan kisebb annál, ami jobbra van!")

    # === 6. GRÁFOK & ÚTVONALKERESÉS ===
    elif "Gráfok" in algo_topic:
        st.subheader("🕸️ Gráf-algoritmusok (BFS / Dijkstra): Rejtett kapcsolatok nyomában")
        st.info("💡 **Alapelv:** A gráf csúcspontokból (számlák/ügyfelek) és élekből (utalások) áll. Banki csalásfigyelésnél ezzel derítjük fel, ha egy lopott összeg 4 strómanon keresztül visszajut az eredeti számlára!")

        with st.expander("⚙️ Hogyan járja be a gráfot a Szélességi keresés (BFS)?", expanded=True):
            st.markdown("""
            * **Hullámterjedés (BFS):** Mint amikor kavicsot dobsz a vízbe. Először megnézi az összes **1 lépésre** lévő számlát (kinek utalt közvetlenül).
            * **2. hullám:** Utána megnézi, azok kinek utaltak tovább (**2 lépés** távolság).
            * **Meglátogatott lista (`visited` set):** Hogy ne körözzön végtelenségig egy körbeutalásnál (`A -> B -> C -> A`), egy Hash Set-ben feljegyzi, melyik számlán járt már!
            """)

        st.code("""# Gráf tárolása Hash Map-ben (Ki kinek utalt?):
utalas_graf = {
    "Szamla_A": ["Szamla_B", "Szamla_C"],
    "Szamla_B": ["Szamla_D"],
    "Szamla_C": ["Szamla_A"]  # <-- Körbeutalás! A 'visited' set fogja meg!
}""", language="python")

        q_graph = st.radio(
            "Mi történne a gráfbejáró algoritmussal egy körbeutalásnál (`A -> B -> C -> A`), ha nem használnánk `visited` (meglátogatott) halmazt?",
            [
                "A) Végtelen ciklusba kerülne, mert újra és újra bejárná ugyanazt a kört.",
                "B) Automatikusan leállna 3 lépés után.",
                "C) Törölné a számlákat."
            ],
            key="graph_q"
        )
        if st.button("🕸️ Gráf-logika ellenőrzése (+35 XP)", key="graph_btn"):
            if q_graph.startswith("A)"):
                st.balloons()
                st.success("🏆 **Mesteri! (+35 XP)** A `visited` Hash Set védi meg a gráf-algoritmusokat a köröktől!")
                add_xp(35, "algo_graph")
            else:
                st.error("❌ Ha nem jegyzi fel, hol járt már, a `C -> A` utalásnál visszaugrik az elejére és sosem áll meg!")
# --- 9. FÜL: DINAMIKUS MESTERVIZSGA ARÉNA (3 ÉLETTEL + GENERÁLT KÉRDÉSEK) ---
with tab9:
    st.header("🎓 Dinamikus Mestervizsga Aréna: Mindig új kérdéssor!")
    st.write("A rendszer az összes modulból és egy dinamikus feladatgenerátorból állít össze neked egyedi vizsgát **3 élettel**. Szerezz **5 helyes választ** az oklevélért!")

    def generate_dynamic_exam_pool():
        pool = []

        for c in MYSTERY_CASES:
            helyes_szoveg = next(opt[3:] for opt in c["opciok"] if opt.startswith(c["helyes"]))
            rosszak = [opt[3:] for opt in c["opciok"] if not opt.startswith(c["helyes"])]
            pool.append({
                "kategoria": "🔍 Nyomozás",
                "kerdes": f"{c['leiras']} Melyik kód/állítás okozza vagy oldja meg?",
                "helyes_valasz": helyes_szoveg,
                "rossz_valaszok": rosszak,
                "magyarazat": c["magyarazat"]
            })

        for tech, g in ARCHITECTURE_GUIDE.items():
            helyes_szoveg = next(opt[3:] for opt in g["kviz_opciok"] if opt.startswith(g["kviz_helyes"]))
            rosszak = [opt[3:] for opt in g["kviz_opciok"] if not opt.startswith(g["kviz_helyes"])]
            pool.append({
                "kategoria": f"🏗️ Kód-Röntgen ({tech.split()[1]})",
                "kerdes": g["kviz_kerdes"],
                "helyes_valasz": helyes_szoveg,
                "rossz_valaszok": rosszak,
                "magyarazat": g["kviz_magyarazat"]
            })

        for m_name, m_data in ROSETTA_MISSIONS.items():
            techs = list(m_data["parancsok"].keys())
            chosen_tech = random.choice(techs)
            other_techs = [t for t in techs if t != chosen_tech]
            helyes_cmd = m_data["parancsok"][chosen_tech][0]
            rossz_cmds = [m_data["parancsok"][t][0] for t in random.sample(other_techs, 2)]

            pool.append({
                "kategoria": f"⚡ Top 90% ({chosen_tech})",
                "kerdes": f"Feladat: {m_data['sztori']} Melyik a helyes **{chosen_tech}** parancs?",
                "helyes_valasz": helyes_cmd,
                "rossz_valaszok": rossz_cmds,
                "magyarazat": m_data["parancsok"][chosen_tech][1]
            })

        n_val = random.choice([100, 500, 2000, 5000])
        pool.append({
            "kategoria": "🐢 Big-O Sebesség",
            "kerdes": f"Hány műveletet végez egy `O(n²)` dupla ciklus, ha az adatsor mérete N = {n_val:,}?",
            "helyes_valasz": f"{n_val**2:,} műveletet",
            "rossz_valaszok": [f"{n_val:,} műveletet", f"{n_val * 2:,} műveletet"],
            "magyarazat": f"Négyzetes komplexitásnál N × N = {n_val:,} × {n_val:,} = {n_val**2:,} lépés történik."
        })

        a_int, b_int = random.choice([(7, 2), (9, 2), (5, 2), (11, 4)])
        pool.append({
            "kategoria": "☕ Java Típusok",
            "kerdes": f"Mennyi lesz a `double eredmeny = {a_int} / {b_int};` kifejezés értéke Java-ban?",
            "helyes_valasz": f"{float(a_int // b_int)} (mert két int osztása egész számot ad)",
            "rossz_valaszok": [f"{a_int / b_int}", "Fordítási hibát dob"],
            "magyarazat": f"Mivel mindkét szám `int`, a Java levágja a tizedesrészt ({a_int // b_int}), és csak utána teszi `double`-be."
        })

        final_questions = []
        for item in random.sample(pool, min(10, len(pool))):
            options = [item["helyes_valasz"]] + item["rossz_valaszok"]
            random.shuffle(options)
            final_questions.append({
                "kategoria": item["kategoria"],
                "kerdes": item["kerdes"],
                "opciok": options,
                "helyes_valasz": item["helyes_valasz"],
                "magyarazat": item["magyarazat"]
            })
        return final_questions

    if "exam_lives" not in st.session_state:
        st.session_state.exam_lives = 3
    if "exam_score" not in st.session_state:
        st.session_state.exam_score = 0
    if "exam_q_idx" not in st.session_state:
        st.session_state.exam_q_idx = 0
    if "dynamic_exam_pool" not in st.session_state:
        st.session_state.dynamic_exam_pool = generate_dynamic_exam_pool()

    e1, e2, e3 = st.columns([1, 1, 1])
    hearts = "❤️" * st.session_state.exam_lives + "🖤" * (3 - st.session_state.exam_lives)
    e1.metric("Életek", hearts)
    e2.metric("Helyes válaszok", f"{st.session_state.exam_score} / 5")
    with e3:
        if st.button("🎲 Új, véletlenszerű vizsgasor"):
            st.session_state.exam_lives = 3
            st.session_state.exam_score = 0
            st.session_state.exam_q_idx = 0
            st.session_state.dynamic_exam_pool = generate_dynamic_exam_pool()
            st.rerun()

    st.divider()

    if st.session_state.exam_lives <= 0:
        st.error("💀 **Elfogyott mind a 3 életed!** Kattints az **Új, véletlenszerű vizsgasor** gombra egy friss feladatsorhoz!")
    elif st.session_state.exam_score >= 5:
        st.balloons()
        st.success("🏆 **GRATULÁLOK! SIKERES MESTERVIZSGA (+100 XP)!** Teljesítetted mind az 5 dinamikus kihívást!")
        add_xp(100, f"master_exam_{st.session_state.xp}")

        st.subheader("🎓 Hivatalos Oklevél Kiállítása")
        student_name = st.text_input("✍️ Írd be a neved az oklevélre:", value="Kovács Anna", key="cert_name_input")
        today_str = "2026. 12. 31."
        cert_id = f"FW-2026-{st.session_state.xp}-{random.randint(1000, 9999)}"

        # Látványos, arany-sötétkék prémium HTML oklevél (képernyőn és letöltve is gyönyörű!)
        cert_html = f"""
        <div style="
            background: linear-gradient(135deg, #0f172a 0%, #1e293b 100%);
            border: 4px solid #f59e0b;
            border-radius: 16px;
            padding: 36px;
            color: #f8fafc;
            text-align: center;
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            box-shadow: 0 10px 25px rgba(0,0,0,0.4);
            margin: 15px 0;
        ">
            <div style="color: #fbbf24; font-size: 14px; letter-spacing: 3px; text-transform: uppercase; font-weight: bold;">
                🏦 Fintech & Webshop Interactive Masterclass
            </div>
            <h1 style="color: #ffffff; font-size: 34px; margin: 12px 0; letter-spacing: 1px;">
                HIVATALOS MESTERVIZSGA OKLEVÉL
            </h1>
            <p style="color: #cbd5e1; font-size: 16px; margin-bottom: 20px;">
                Ezúton igazoljuk, hogy
            </p>
            <div style="
                font-size: 32px;
                font-weight: bold;
                color: #fbbf24;
                border-bottom: 2px solid #f59e0b;
                display: inline-block;
                padding: 4px 32px;
                margin-bottom: 20px;
            ">
                {student_name}
            </div>
            <p style="color: #e2e8f0; font-size: 16px; max-width: 650px; margin: 0 auto 24px auto; line-height: 1.6;">
                sikeresen teljesítette a <b>Full-Stack, Data & Enterprise Architektúra</b> vizsgakövetelményeket
                (Python, SQL, Java, Power BI DAX, Algoritmusok, GitHub CI/CD, SaaS Élesítés & SAP S/4HANA Finance).
            </p>
            <div style="display: flex; justify-content: space-around; flex-wrap: wrap; background: rgba(255,255,255,0.06); border-radius: 10px; padding: 14px; margin-bottom: 20px;">
                <div><span style="color: #94a3b8; font-size: 12px;">ELÉRT RANG</span><br><b>{rank_title}</b></div>
                <div><span style="color: #94a3b8; font-size: 12px;">ÖSSZEGYŰJTÖTT XP</span><br><b>{st.session_state.xp} XP</b></div>
                <div><span style="color: #94a3b8; font-size: 12px;">VIZSGA EREDMÉNY</span><br><b>5 / 5 (100%)</b></div>
            </div>
            <div style="color: #94a3b8; font-size: 12px; display: flex; justify-content: space-between; margin-top: 10px;">
                <span>Kiállítva: {today_str}</span>
                <span>Tanúsítvány ID: {cert_id}</span>
            </div>
        </div>
        """

        st.markdown(cert_html, unsafe_allow_html=True)

        full_download_html = f"<!DOCTYPE html><html lang='hu'><head><meta charset='UTF-8'><title>Oklevél - {student_name}</title></head><body style='background:#020617; padding:40px;'>{cert_html}</body></html>"

        st.download_button(
            label="📥 Prémium Oklevél Letöltése (Nyomtatható / PDF-be menthető)",
            data=full_download_html,
            file_name=f"Fintech_Masterclass_Oklevel_{student_name.replace(' ', '_')}.html",
            mime="text/html",
            type="primary"
        )

# --- 10. FÜL: KÓD-LEGÓ SANDBOX (SAJÁT KÓD ÍRÁSA + 50% CSALI-SZAVAK) ---
with tab10:
    st.header("🧩 Kód-Legó Sandbox: Építs saját kódot (50% csali-szóval!)")
    st.write("Kattints a szó-kockákra (vagy írd át szabadon a szerkesztőben), és rakd össze a működő kódot! Vigyázat: **a szavak fele más nyelvekből származó csapda**!")

    SANDBOX_CHALLENGES = {
        "🐍 Python (Pandas): VIP tételek szűrése és összegzése": {
            "nyelv": "python",
            "feladat": "Írj egy Python kifejezést, ami kiszűri az `osszeg_huf > 100000` sorokat a `df_tranzakciok` táblából, és összeadja (`sum()`) az összegeket!",
            "valodi_kockak": ["df_tranzakciok[", "df_tranzakciok['osszeg_huf']", "> 100000", "]['osszeg_huf']", ".sum()"],
            "csali_kockak": ["SELECT", "WHERE", "SUM(osszeg_huf)", "CALCULATE(", "GROUP BY"],
            "tipp": "Szintaxis: `tabla[tabla['oszlop'] > ertek]['oszlop'].sum()`",
            "elvart_eredmeny": 970000
        },
        "🗄️ SQL: Kategóriánkénti átlagbevétel": {
            "nyelv": "sql",
            "feladat": "Állíts össze egy SQL lekérdezést, ami lekéri a `kategoria` és az átlagos (`AVG(osszeg_huf)`) összeget a `tranzakciok` táblából, kategóriánként csoportosítva!",
            "valodi_kockak": ["SELECT", "kategoria,", "AVG(osszeg_huf)", "FROM tranzakciok", "GROUP BY kategoria;"],
            "csali_kockak": [".groupby('kategoria')", "df['osszeg_huf']", "AVERAGE(", "RELATED(", ".mean()"],
            "tipp": "Szórend: `SELECT oszlop, AVG(...) FROM tabla GROUP BY oszlop;`",
            "kotelezo_reszek": ["SELECT", "KATEGORIA", "AVG(OSSZEG_HUF)", "FROM TRANZAKCIOK", "GROUP BY KATEGORIA"]
        },
        "☕ Java: Nettó ár bruttósítása (27% ÁFA) metódusban": {
            "nyelv": "java",
            "feladat": "Rakd össze a Java metódus törzsét, ami visszaadja (`return`) a `netto * 1.27` értéket pontosvesszővel a végén!",
            "valodi_kockak": ["public double", "bruttoAr(double netto) {", "return", "netto * 1.27;", "}"],
            "csali_kockak": ["def brutto_ar(netto):", "SELECT", "AS brutto", "VAR Netto =", "COALESCE("],
            "tipp": "Java-ban kötelező a visszatérési típus (`public double`), a kapcsos zárójel `{}` és a `;`!",
            "kotelezo_reszek": ["PUBLIC DOUBLE", "DOUBLE NETTO", "RETURN", "NETTO * 1.27;"]
        },
        "📊 Power BI (DAX): Csak a 'Sikeres' tranzakciók bevétele": {
            "nyelv": "dax",
            "feladat": "Építsd fel a DAX measure-t, ami a `CALCULATE` segítségével kiszámolja a `SUM(Tranzakciok[osszeg_huf])` értékét ott, ahol a `Tranzakciok[statusz] = \"Sikeres\"`!",
            "valodi_kockak": ["SikeresBevetel =", "CALCULATE(", "SUM(Tranzakciok[osszeg_huf]),", "Tranzakciok[statusz] = \"Sikeres\"", ")"],
            "csali_kockak": ["WHERE statusz = 'Sikeres'", "df[df['statusz']", ".filter(t ->", "GROUP BY", ".sum()"],
            "tipp": "DAX képlet: `Nev = CALCULATE( SUM(Tabla[oszlop]), Tabla[oszlop] = \"Ertek\" )`",
            "kotelezo_reszek": ["CALCULATE(", "SUM(TRANZAKCIOK[OSSZEG_HUF])", "TRANZAKCIOK[STATUSZ]", "\"SIKERES\""]
        }
    }

    sb_choice = st.selectbox("🎯 Válassz kódépítő kihívást:", list(SANDBOX_CHALLENGES.keys()), key="sb_select")
    sb = SANDBOX_CHALLENGES[sb_choice]
    st.info(f"📋 **Küldetés:** {sb['feladat']}")

    editor_key = f"editor_{sb_choice}"
    pool_key = f"sb_pool_{sb_choice}"

    if editor_key not in st.session_state:
        st.session_state[editor_key] = ""
    if pool_key not in st.session_state:
        combined = sb["valodi_kockak"] + sb["csali_kockak"]
        random.shuffle(combined)
        st.session_state[pool_key] = combined

    st.markdown("**🧱 Kattintható szó-kockák (50% valódi + 50% más nyelvű csali):**")
    cols = st.columns(5)
    for i, token in enumerate(st.session_state[pool_key]):
        with cols[i % 5]:
            if st.button(f"`{token}`", key=f"tok_{sb_choice}_{i}", width="stretch"):
                current_val = st.session_state[editor_key]
                sep = " " if current_val and not current_val.endswith("\n") else ""
                st.session_state[editor_key] = current_val + sep + token
                st.rerun()

    user_built_code = st.text_area(
        "✍️ Kód-szerkesztő (A kockák ide pakolnak, de szabadon bele is írhatsz / javíthatsz!):",
        height=110,
        key=editor_key
    )

    b_col1, b_col2, b_col3 = st.columns([1.2, 1, 2])
    with b_col1:
        run_check = st.button("🚀 Kód futtatása & Kiértékelés (+50 XP)", key=f"sb_run_{sb_choice}", type="primary")
    with b_col2:
        if st.button("🗑️ Kód törlése / Újrakeverés", key=f"sb_clear_{sb_choice}"):
            st.session_state[editor_key] = ""
            combined = sb["valodi_kockak"] + sb["csali_kockak"]
            random.shuffle(combined)
            st.session_state[pool_key] = combined
            st.rerun()
    with b_col3:
        with st.expander("💡 Elakadtál? Kattints a szerkezeti puskához!"):
            st.code(sb["tipp"], language=sb["nyelv"])

    if run_check:
        code_clean = user_built_code.strip()
        if not code_clean:
            st.warning("⚠️ Előbb rakj össze vagy írj be egy kódot a szerkesztőbe!")
        elif sb["nyelv"] == "python":
            try:
                local_ns = {"df_tranzakciok": df_tranzakciok.copy(), "pd": pd}
                result = eval(code_clean, {}, local_ns)
                if result == sb["elvart_eredmeny"]:
                    st.balloons()
                    st.success(f"🏆 **HIBÁTLAN ÉLŐ FUTÁS! (+50 XP)** A kódod lefutott, az eredmény pontosan `{result:,.0f}` Ft!")
                    add_xp(50, f"sandbox_{sb_choice}")
                else:
                    st.warning(f"⚠️ A Python kód szintaktikailag jó és lefutott, de az eredmény `{result}` lett (elvárt: `{sb['elvart_eredmeny']}`).")
            except Exception as e:
                st.error(f"💥 **Szintaktikai vagy futási hiba:** `{e}` — Ellenőrizd, nem maradt-e benne SQL/DAX csali-szó!")
        else:
            upper_code = " ".join(code_clean.upper().split())
            hianyzo = [req for req in sb["kotelezo_reszek"] if req not in upper_code]
            csali_talalat = [c for c in sb["csali_kockak"] if c.upper() in upper_code]

            if csali_talalat:
                st.error(f"🚨 **Csali-szó csapda!** Más nyelvből származó elemet hagytál a kódban: `{', '.join(csali_talalat)}`")
            elif hianyzo:
                st.warning(f"⚠️ Majdnem jó, de még hiányzik vagy hibás ez a rész: `{hianyzo[0]}`")
            else:
                st.balloons()
                st.success("🏆 **TÖKÉLETES KÓD! (+50 XP)** Kiszűrted az összes csali-szót, és hibátlan szintaxist építettél!")
                add_xp(50, f"sandbox_{sb_choice}")
# --- 11. FÜL: GITHUB & PYTHON CSOMAGOK (8.5/10 MÉLYSÉG) ---
with tab11:
    st.header("🐙 GitHub & Python Ökoszisztéma: A csapatmunkától a szerverig")
    st.write("Egy profi fejlesztő nem e-mailben küldözgeti a `.py` fájlokat. Így működik a verziókezelés és a csomagkezelés a valóságban:")

    # 1. GIT MUNKAFOLYAMAT (BRANCH -> COMMIT -> PR)
    with st.expander("🌿 1. A Git Munkafolyamat (Hogyan fejlesztünk anélkül, hogy leállna az éles oldal?)", expanded=True):
        g1, g2, g3, g4 = st.columns(4)
        g1.info("**1. `git checkout -b uj-fizetes`**\n\nLétrehozol egy saját, biztonságos mellékágat (`branch`), így az éles (`main`) kód érintetlen marad.")
        g2.info("**2. `git add .` & `git commit`**\n\nKészítesz egy visszatölthető „időkapszulát” (mentési pontot) a változtatásaidról.")
        g3.info("**3. `git push origin uj-fizetes`**\n\nFeltöltöd a saját ágadat a felhőbe (GitHubra), hogy a csapat is lássa.")
        g4.success("**4. `Pull Request (PR)` & `Merge`**\n\nA senior fejlesztő átnézi a kódodat (Code Review), lefuttatja az automata teszteket, majd összeolvasztja a főággal.")

    # 2. KÖTELEZŐ FÁJLOK ÉS IMPORT CSOMAGOK
    gh_col1, gh_col2 = st.columns(2)
    with gh_col1:
        st.subheader("📁 Egy éles Python repó anatómiája")
        st.markdown("""
        * **`main.py`**: A fő programkód (soha nincs benne jelszó!).
        * **`requirements.txt`**: A szerver bevásárlólistája (`pandas==2.2.0`, `requests==2.31.0`). A felhő szerver ebből telepít: `pip install -r requirements.txt`.
        * **`.env` (TITKOS!)**: Lokális jelszótároló (`STRIPE_KEY=sk_live_998...`).
        * **`.gitignore`**: A tűzfal a Git és a GitHub között. Ami ide be van írva, azt a Git **láthatatlanná teszi** feltöltéskor.
        """)

    with gh_col2:
        st.subheader("📦 Fintech & Web `import` eszköztár")
        st.markdown("""
        * **`import os` + `dotenv`**: `os.getenv("STRIPE_KEY")` – kiolvassa a `.env` fájlt.
        * **`import requests`**: HTTP kérések (`GET`, `POST`) küldése külső API-knak.
        * **`from decimal import Decimal`**: Pénzügyi aritmetika (`Decimal("10.50")`), kerekítési hiba nélkül.
        * **`import logging`**: Nem `print()`-et használunk élesben, hanem strukturált naplózást!
        """)

       st.divider()
    st.subheader("🎲 Dinamikus GitHub & Szerver Incidens Szimulátor (+60 XP)")

    if "gh_dyn" not in st.session_state:
        st.session_state.gh_dyn = {
            "secret_file": random.choice([".env", "bank_secret.pem", "aws_keys.json", "stripe_token.env"]),
            "pkgs": random.sample(["pandas", "requests", "psycopg2", "stripe", "boto3", "openpyxl"], 2)
        }

    if st.button("🔄 Új véletlenszerű GitHub feladat generálása", key="btn_new_gh_dyn"):
        st.session_state.gh_dyn = {
            "secret_file": random.choice([".env", "bank_secret.pem", "aws_keys.json", "stripe_token.env"]),
            "pkgs": random.sample(["pandas", "requests", "psycopg2", "stripe", "boto3", "openpyxl"], 2)
        }
        st.rerun()

    gh_task = st.session_state.gh_dyn
    st.info(f"📋 **Aktuális küldetés:** A `main.py` kódod importálja a **`{gh_task['pkgs'][0]}`** és **`{gh_task['pkgs'][1]}`** csomagokat, a titkos banki jelszavad pedig a **`{gh_task['secret_file']}`** fájlban van!")

    sim_c1, sim_c2 = st.columns(2)
    with sim_c1:
        gi_in = st.text_area("🛡️ `.gitignore` (Mit tilts le a GitHub elől?):", value="__pycache__/", height=95, key=f"gi_{gh_task['secret_file']}")
    with sim_c2:
        req_in = st.text_area("📦 `requirements.txt` (Mit telepítsen a szerver?):", value="streamlit", height=95, key=f"req_{gh_task['pkgs'][0]}")

    if st.button("🚀 `git push` & Élő Röntgen Elemzés (+60 XP)", key="gh_dyn_run", type="primary"):
        gi_lines = [l.strip() for l in gi_in.splitlines()]
        req_low = req_in.lower()

        secret_ok = gh_task["secret_file"] in gi_lines
        missing_pkgs = [p for p in gh_task["pkgs"] if p not in req_low]

        if secret_ok and not missing_pkgs:
            st.balloons()
            st.success("🏆 **HIBÁTLAN DEPLOYMENT! (+60 XP)**")
            add_xp(60, f"gh_dyn_{gh_task['secret_file']}_{gh_task['pkgs'][0]}")
        else:
            st.error("💥 **A DEPLOYMENT ELHASALT!** Nézd meg alul a Röntgen-elemzést:")

        # AKTÍV MAGYARÁZÓ RÉSZ (MI TÖRTÉNIK A VÁLASZTÁSOD ALAPJÁN?)
        with st.expander("🩻 Aktív Röntgen-elemzés: Mi történt pontosan a választásod után?", expanded=True):
            if secret_ok:
                st.success(f"✅ **`.gitignore` ellenőrzés:** Mivel beírtad a `{gh_task['secret_file']}` nevet, a Git figyelmen kívül hagyta feltöltéskor – a jelszavaid biztonságban maradtak a saját gépeden.")
            else:
                st.error(f"❌ **Kritikus biztonsági hiba:** Mivel a `{gh_task['secret_file']}` NEM szerepel a `.gitignore`-ban, a `git push` feltöltötte a nyilvános internetre! Automatizált hacker-botok másodpercek alatt ellopják a kulcsokat.")

            if not missing_pkgs:
                st.success(f"✅ **`requirements.txt` ellenőrzés:** A felhő szerver sikeresen lefuttatta a `pip install` parancsot a `{gh_task['pkgs'][0]}` és `{gh_task['pkgs'][1]}` csomagokra.")
            else:
                st.warning(f"⚠️ **Szerver leállás (`ModuleNotFoundError`):** A felhő szerver egy üres gép. Mivel kihagytad a `{', '.join(missing_pkgs)}` csomagot a `requirements.txt`-ből, a Python az `import` sornál azonnal összeomlott.")

# --- 12. FÜL: ÉLESÍTÉS & ÜZLET (8.5/10 MÉLYSÉG - WEBHOOK & JOGI SZIMULÁTOR) ---
with tab12:
    st.header("🚀 Élesítés & Üzlet: Hogyan lesz a kódból legális, bevételt termelő SaaS?")
    st.write("A helyi gépen futó kód (`localhost:8501`) még csak egy prototípus. Így épül fel egy éles, bankkártyás fizetést fogadó webalkalmazás:")

    l_col1, l_col2 = st.columns(2)

    with l_col1:
        with st.expander("🌐 1. Szerver, Domain, DNS & SSL (HTTPS)", expanded=True):
            st.markdown("""
            * **Felhő szerver (Hosting):** AWS EC2, DigitalOcean vagy Render – fix IP-címmel (`185.42.11.90`), ahol a Python/Java backend 0–24-ben fut.
            * **DNS A-Rekord:** Összeköti a megvásárolt domaint (`app.cegem.hu`) a szerver IP-címével.
            * **SSL / TLS Tanúsítvány (HTTPS):** Titkosítja a böngésző és a szerver közötti adatforgalmat (pl. Let's Encrypt). **Enélkül a fizetési szolgáltatók blokkolják az API-hívásokat!**
            """)

        with st.expander("💳 2. Fizetési Kapu & Webhook Architektúra", expanded=True):
            st.markdown("""
            * **PCI-DSS Szabály:** SOHA nem küldöd át a vevő kártyaszámát a saját szervereden! A vevő a **Stripe / Barion / SimplePay** védett oldalán fizet.
            * **Webhook (Visszahívás):** Sikeres fizetés után a Stripe küld egy titkosított HTTP `POST` JSON üzenetet a te `/webhook` végpontodra.
            * **Idempotencia (Dupla jóváírás ellen):** A Stripe néha kétszer küldi el ugyanazt a Webhookot hálózati hiba miatt – a kódodnak ellenőriznie kell az `event_id`-t, nehogy kétszer adjon VIP-et!
            """)

    with l_col2:
        with st.expander("🔒 3. Kiberbiztonság (OWASP Védelem)", expanded=True):
            st.markdown("""
            * **Jelszó-hashelés (`bcrypt` / `Argon2`):** A jelszavakból visszafejthetetlen lenyomatot készítünk (sóval / *Salt*-tal).
            * **SQL Injection & XSS védelem:** Paraméterezett SQL lekérdezések (`WHERE id = %s`) használata összefűzés helyett.
            * **Rate Limiting & Backup:** IP-alapú kéréskorlátozás támadások ellen + napi titkosított adatbázis-mentés külön szerverre.
            """)

        with st.expander("⚖️ 4. GDPR, ÁSZF & Open Source Licencek", expanded=True):
            st.markdown("""
            * **GDPR megfelelőség:** Adatkezelési tájékoztató, Cookie hozzájárulás, **„Elfeledtetéshez való jog”** (adatbázis-törlés funkció) és adatfeldolgozói szerződések (pl. szerver, számlázó).
            * **Kötelező dokumentumok:** ÁSZF (lemondás, elállási jog), impresszum és automatikus e-számla kiállítás (Számlázz.hu / Billingo API).
            * **Licenc-audit:** Az `MIT` és `Apache 2.0` csomagok szabadon eladhatók, de a `GPL` licencű csomagok megkövetelhetik, hogy a saját kódodat is nyílttá tedd!
            """)

    st.divider()
    st.subheader("🎲 Dinamikus Webhook & SaaS Bevétel Szimulátor (+65 XP)")

    def gen_webhook_case():
        cases = [
            {
                "nev": "🚨 Támadás: Hamisított aláírású fizetés",
                "event_id": f"evt_{random.randint(10000,99999)}",
                "type": "payment_intent.succeeded",
                "sig_valid": False,
                "is_duplicate": False,
                "amount_cents": random.choice([990000, 1990000, 4990000]),
                "helyes_akcio": "403 Forbidden: Elutasítom a kérést (hamis HMAC aláírás)."
            },
            {
                "nev": "🔁 Hálózati hiba: Duplán érkező sikeres fizetés",
                "event_id": f"evt_{random.randint(10000,99999)}_DUP",
                "type": "payment_intent.succeeded",
                "sig_valid": True,
                "is_duplicate": True,
                "amount_cents": random.choice([1490000, 2990000]),
                "helyes_akcio": "200 OK (Idempotencia): Már feldolgoztam ezt az ID-t, nem adok dupla VIP-et."
            },
            {
                "nev": "✅ Valódi új előfizetés (HUF fillérben)",
                "event_id": f"evt_{random.randint(10000,99999)}",
                "type": "payment_intent.succeeded",
                "sig_valid": True,
                "is_duplicate": False,
                "amount_cents": random.choice([1290000, 2490000, 3990000]),
                "helyes_akcio": "200 OK: Decimal(amount)/100 számlázás + VIP aktiválás."
            }
        ]
        return random.choice(cases)

    if "wh_dyn_case" not in st.session_state:
        st.session_state.wh_dyn_case = gen_webhook_case()

    if st.button("🔄 Új véletlenszerű Webhook csomag fogadása", key="btn_new_wh"):
        st.session_state.wh_dyn_case = gen_webhook_case()
        st.rerun()

    wh = st.session_state.wh_dyn_case
    w_col1, w_col2 = st.columns([1.1, 1])

    with w_col1:
        st.markdown("**📥 Bejövő HTTP POST JSON a szerveredre:**")
        st.code(f"""{{
  "event_id": "{wh['event_id']}",
  "type": "{wh['type']}",
  "security_check": {{
    "hmac_signature_valid": {str(wh['sig_valid']).lower()},
    "already_in_database": {str(wh['is_duplicate']).lower()}
  }},
  "data": {{
    "amount_cents": {wh['amount_cents']},
    "currency": "HUF"
  }}
}}""", language="json")

    with w_col2:
        st.markdown("**⚙️ Mit csináljon a Python backend kódod?**")
        wh_choice = st.radio(
            "Válaszd ki a biztonságos és jogszerű reakciót:",
            [
                "403 Forbidden: Elutasítom a kérést (hamis HMAC aláírás).",
                "200 OK (Idempotencia): Már feldolgoztam ezt az ID-t, nem adok dupla VIP-et.",
                "200 OK: Decimal(amount)/100 számlázás + VIP aktiválás.",
                "Vak-aktiválás: Ha 'succeeded', azonnal VIP-et adok és float(amount)-tal számlázok."
            ],
            key=f"wh_rad_{wh['event_id']}"
        )

    if st.button("⚡ Backend Válasz Futtatása & Röntgen (+65 XP)", key="wh_dyn_run", type="primary"):
        is_right = (wh_choice == wh["helyes_akcio"])
        if is_right:
            st.balloons()
            st.success("🏆 **TÖKÉLETES BACKEND DÖNTÉS! (+65 XP)**")
            add_xp(65, f"wh_dyn_{wh['event_id']}")
        else:
            st.error("💥 **HIBÁS KEZELÉS!** Nézd meg alul, mi történt a rendszeredben:")

        # AKTÍV MAGYARÁZÓ RÉSZ
        with st.expander("🩻 Aktív Röntgen-elemzés: Mi történt a választásod után?", expanded=True):
            if wh_choice.startswith("Vak-aktiválás"):
                st.error("❌ **Súlyos pénzügyi és biztonsági hiba:** Egyrészt nem ellenőrizted az aláírást, másrészt `float`-tal és 100-zal való osztás nélkül számláztál – így százszoros összegű számlát küldtél ki a vevőnek!")
            elif not wh["sig_valid"] and not wh_choice.startswith("403"):
                st.error("❌ **Hacker támadás sikeres!** A `hmac_signature_valid` értéke `false` volt, tehát egy támadó hamisította a kérést. Mivel nem 403-as hibával dobtad vissza, ingyen adtál neki VIP hozzáférést.")
            elif wh["is_duplicate"] and not wh_choice.startswith("200 OK (Idempotencia)"):
                st.warning("⚠️ **Dupla jóváírás és dupla számla!** Az `already_in_database` értéke `true` volt (a Stripe hálózati hiba miatt újraküldte a csomagot). Mivel újra feldolgoztad, kétszer számláztál és dupla időtartamot írtál jóvá.")
            elif wh["sig_valid"] and not wh["is_duplicate"] and not wh_choice.startswith("200 OK: Decimal"):
                st.warning("⚠️ **Elveszett bevétel!** Ez egy teljesen legális, új, hitelesített fizetés volt, mégis elutasítottad vagy figyelmen kívül hagytad – a vevő fizetett, de nem kapta meg a szolgáltatást.")
            else:
                st.success(f"✅ **Helyes mérnöki logika:** Pontosan a bejövő JSON biztonsági mezői (`hmac_signature_valid={wh['sig_valid']}`, `already_in_database={wh['is_duplicate']}`) alapján jártál el, így a könyvelés és a biztonság is 100%-os.")


# --- 13. FÜL: NAGYVÁLLALATI ERP & SAP (8.5/10 MÉLYSÉG - TRANZAKCIÓS SZIMULÁTOR) ---
with tab13:
    st.header("🏢 Nagyvállalati ERP & SAP: Így működik az Enterprise világ")
    st.write("Egy multinacionális vállalatnál (bank, autógyár, energiaszektor) nem különálló kis táblázatok vannak, hanem egy központi idegrendszer: az **SAP S/4HANA**.")

    # 1. STARTUP VS MULTI ÖSSZEHASONLÍTÓ TÁBLÁZAT
    st.subheader("⚖️ Startup Webshop vs. Nagyvállalati ERP (SAP)")
    st.table({
        "Szempont": [
            "Központi rendszer",
            "Programozási nyelvek",
            "Adatbázis",
            "Környezetek (Pipeline)",
            "Jogosultság & Audit"
        ],
        "🚀 Startup / KKV Webshop": [
            "Egyedi webalkalmazás + külső API-k",
            "Python, JavaScript, SQL",
            "PostgreSQL / MySQL (pár százezer sor)",
            "Saját gép (Local) ➔ Éles szerver (Prod)",
            "Szabadabb hozzáférés a fejlesztőknek"
        ],
        "🏢 Nagyvállalat (SAP S/4HANA)": [
            "Integrált modulok: FI (Pénzügy), MM (Raktár), SD (Értékesítés), HR",
            "ABAP (klasszikus SAP) + Java / Python (SAP BTP felhőben)",
            "SAP HANA (In-Memory szupergyors SQL, milliárdos sorok)",
            "DEV (Fejlesztés) ➔ QAS (Teszt) ➔ PROD (Éles) szigorú kapukkal",
            "Szigorú szerepkörök (RBAC) + teljes könyvvizsgálói naplózás"
        ]
    })

    # 2. A HÁROM KÖRNYEZET ÉS A SEPARATION OF DUTIES
    with st.expander("🛡️ 1. A Nagyvállalati 3-Lépcsős Rendszer (DEV ➔ QAS ➔ PROD) & Audit", expanded=True):
        e1, e2, e3 = st.columns(3)
        e1.info("**1. DEV (Development)**\n\nItt írják a fejlesztők a Python/Java/ABAP kódot tesztadatokkal. Ide nincs bekötve valódi pénz vagy valódi raktár.")
        e2.warning("**2. QAS (Quality Assurance)**\n\nA tesztelők és az üzleti elemzők itt szimulálják a hibákat és a terhelést. Csak sikeres teszt után mehet tovább a kód!")
        e3.error("**3. PROD (Production - Éles)**\n\nIde a fejlesztő **NEM írhat be kézzel adatot**! Ez a *Separation of Duties* elve: megakadályozza a csalást és a véletlen adattörlést.")

    # 3. SAP INTEGRÁCIÓS FOLYAMAT
    with st.expander("🔌 2. Hogyan beszélget a külső Webshop az SAP-val? (OData API & RFC)", expanded=True):
        st.markdown("""
        Egy modern nagyvállalatnál a webshopot Pythonban vagy Javában írják, de a raktárkészlet és a könyvelés az **SAP**-ban él. A kettőt **OData / REST API** köti össze:
        1. **Szinkron készletellenőrzés (`MM` modul):** Fizetés előtt a webshop megkérdezi az SAP-t, van-e valóban készleten a termék.
        2. **Pénzügyi könyvelés (`FI` modul):** Sikeres fizetéskor az SAP automatikusan létrehozza a főkönyvi bizonylatot.
        3. **ACID Tranzakció & `ROLLBACK`:** Ha a folyamat bármelyik lépése elhasal (pl. az SAP szerver `timeout`-ot dob), a rendszer **visszagörgeti (`ROLLBACK`)** az egész műveletet, így sosem marad félkész állapot!
        """)

    st.divider()
    st.subheader("🏭 Élő SAP Black Friday Integrációs Szimulátor (+70 XP)")
    st.write("Black Friday van: egy vevő épp most nyomott rá a **Fizetés** gombra az utolsó darab `LAPTOP-PRO-2026` termékre, miközben az SAP szerver túlterhelt. Állítsd be a nagyvállalati backend viselkedését!")

    sap_c1, sap_c2 = st.columns([1.1, 1])
    with sap_c1:
        st.markdown("**📡 Kimenő SAP OData API Kérés (JSON):**")
        st.code("""POST /sap/opu/odata/sap/API_STOCK_RESERVE
Headers:
  Authorization: Bearer SAP_BTP_TOKEN
  X-Correlation-ID: "ORD-2026-88412"
Body:
  {
    "Material": "LAPTOP-PRO-2026",
    "Plant": "HU01_GYOR_RAKTÁR",
    "Quantity": 1
  }""", language="http")

    with sap_c2:
        st.markdown("**⚙️ Enterprise Architekt Döntések:**")
        sap_order = st.selectbox(
            "1. Milyen sorrendben hajtod végre a lépéseket?",
            [
                "Előbb levonom a pénzt a vevő kártyájáról, és majd éjszaka elküldöm az SAP-nak Excelben.",
                "Szinkron OData API-val lefoglalom a készletet az SAP-ban, és csak sikeres foglalás után terhelem a kártyát."
            ],
            key="sap_ord_sel"
        )
        sap_timeout = st.selectbox(
            "2. Az SAP szerver 5 másodperc után nem válaszol (`Timeout`). Mi történjen?",
            [
                "Tranzakciós ROLLBACK: Megszakítom a folyamatot, nem terhelem a kártyát, és naplózom az `X-Correlation-ID`-t.",
                "Továbbengedem a rendelést, hátha lesz még a raktárban."
            ],
            key="sap_to_sel"
        )
        sap_hotfix = st.selectbox(
            "3. Kiderül, hogy egy árazási képlet hibás az éles (`PROD`) SAP rendszerben. Hogyan javítod?",
            [
                "Belépek az éles PROD adatbázisba és átírom az árakat egy SQL UPDATE paranccsal.",
                "Javítom a DEV környezetben, letesztelem a QAS-ban, majd jóváhagyott Transport Requesttel telepítem PROD-ba."
            ],
            key="sap_fix_sel"
        )

    if st.button("🏢 Enterprise Architektúra Tesztelése (+70 XP)", key="sap_sim_btn", type="primary"):
        s_ok1 = sap_order.startswith("Szinkron")
        s_ok2 = sap_timeout.startswith("Tranzakciós")
        s_ok3 = sap_hotfix.startswith("Javítom")

        if s_ok1 and s_ok2 and s_ok3:
            st.balloons()
            st.success("🏆 **ENTERPRISE SOLUTION ARCHITECT! (+70 XP)** Megvédted a vállalatot a készlethiányos eladástól, biztosítottad az ACID tranzakciót, és betartottad a `DEV ➔ QAS ➔ PROD` szabályokat!")
            add_xp(70, "enterprise_sap_architect_sim")
        else:
            st.error("💥 **AUDIT & ÜZLETI HIBA!** Egy nagyvállalatnál ez vagy eladhatatlan készlethiányhoz, vagy belső ellenőrzési (audit) bukáshoz vezetne!")
    st.divider()
    st.header("📈 US Tőzsdei SAP Financial Reporting (FI/CO, SOX & SEC)")
    st.write("Ha a vállalatod az amerikai tőzsdén (NYSE / NASDAQ) szerepel, az SAP pénzügyi modulja (**SAP S/4HANA Finance**) nemcsak belső kimutatásokat készít, hanem a tőzsdefelügyelet (**SEC**) és a befektetők felé jelent.")

    fin_c1, fin_c2 = st.columns(2)

    with fin_c1:
        with st.expander("🏦 1. SAP S/4HANA Universal Journal (`ACDOCA`)", expanded=True):
            st.markdown("""
            * **Egyetlen igazságforrás (Single Source of Truth):** A modern SAP HANA adatbázisban a pénzügyi könyvelés (`FI`) és a kontrolling (`CO`) egyetlen óriási táblában, az **`ACDOCA` (Universal Journal)** táblában él.
            * **Párhuzamos könyvelés (Parallel Ledgers):** Egy amerikai tőzsdei cég egyszerre vezeti a könyveit helyi számvitel (pl. magyar/EU IFRS) ÉS amerikai tőzsdei szabvány (**US GAAP**) szerint, valós időben!
            * **Valutaátváltás (FX Revaluation):** Mivel a leányvállalatok EUR-ban vagy HUF-ban számláznak, a negyedéves záráskor az SAP automatikusan **USD**-re konvertálja és konszolidálja a mérleget.
            """)

    with fin_c2:
        with st.expander("⚖️ 2. SOX Törvény (Sarbanes-Oxley) & SEC Riporting", expanded=True):
            st.markdown("""
            * **SOX Megfelelőség (Belső kontroll):** Az amerikai törvény büntetőjogi felelősséget ró a CEO-ra és CFO-ra a számok valódiságáért. Ezért **minden egyes főkönyvi tétel visszakövethető** a konkrét számláig és a jóváhagyó személyig.
            * **Szigorú Havi/Negyedéves Zárás (Period Close):** Amint lezárul a negyedév (**SEC Form 10-Q** vagy éves **10-K** jelentés), az SAP lezárja a könyvelési periódust (`OB52`) – utólag senki sem módosíthat vagy törölhet sort!
            * **SAP Analytics Cloud / Power BI:** A tőzsdei gyorsjelentés (EPS, EBITDA, Cash Flow) közvetlenül a lezárt SAP HANA nézetekből (CDS Views) töltődik be.
            """)

    st.code("""-- Így néz ki egy nagyvállalati SAP HANA SQL / CDS lekérdezés az ACDOCA főkönyvi táblából (US GAAP riport):
SELECT 
    RBUKRS AS vallalat_kod,          -- Pl. 'US01' (New York HQ)
    RACCT  AS fokonyvi_szamla,       -- Pl. '0040000000' (Árbevétel)
    RWCUR  AS tranzakcio_deviza,     -- Pl. 'EUR'
    SUM(HSL) AS osszeg_helyi,
    SUM(KSL) AS osszeg_usd_konszolidalt -- Azonnali USD érték az SEC 10-Q jelentéshez!
FROM ACDOCA
WHERE RLDNR = '0L'                   -- Leading Ledger (US GAAP főkönyv)
  AND GJAHR = '2026'                 -- Üzleti év
  AND POPER = '003'                  -- Q1 záró periódus (Március)
GROUP BY RBUKRS, RACCT, RWCUR;""", language="sql")

    st.subheader("💼 US Tőzsdei CFO & SAP Financial Reporting Szimulátor (+75 XP)")
    st.write("Holnap reggel 8:00-kor nyit a New York-i tőzsde (NYSE), és publikálni kell a negyedéves (**SEC 10-Q**) gyorsjelentést. Az európai leányvállalatnál találtak egy 2 millió dolláros le nem könyvelt számlát, miközben a Q1 periódus már le van zárva!")

    sec_q1 = st.selectbox(
        "1. Hogyan javítod ki a hibát az SAP-ban a SOX törvény megsértése nélkül?",
        [
            "Megkérek egy SQL adminisztrátort, hogy írja át a számot közvetlenül az ACDOCA táblában.",
            "Nem nyúlunk a lezárt Q1-hez: az aktuális nyitott periódusban könyvelünk egy auditált helyesbítő bizonylatot (Adjustment Entry) teljes indoklással."
        ],
        key="sec_sox_q1"
    )
    sec_q2 = st.selectbox(
        "2. Melyik főkönyvi nézetből (`Ledger`) kell lekérni a számokat az amerikai tőzsdefelügyelet (SEC) számára?",
        [
            "Az US GAAP szerinti konszolidált USD főkönyvből (Leading Ledger).",
            "A helyi magyar ÁFA-bevallás táblájából, kézi Excel árfolyammal átszámolva."
        ],
        key="sec_sox_q2"
    )

    if st.button("📊 SEC 10-Q Tőzsdei Riport Jóváhagyása (+75 XP)", key="sec_sim_btn", type="primary"):
        if sec_q1.startswith("Nem nyúlunk") and sec_q2.startswith("Az US GAAP"):
            st.balloons()
            st.success("🏆 **WALL STREET READY CFO & SAP ARCHITECT! (+75 XP)** Betartottad a SOX törvényt, megőrizted a könyvvizsgálói nyomvonalat (Audit Trail), és pontos US GAAP riportot adtál le az SEC-nek!")
            add_xp(75, "us_sec_sap_reporting")
        else:
            st.error("🚨 **SEC & SOX BUKÁS!** Az adatbázis utólagos átírása vagy a nem US GAAP szerinti riport azonnali tőzsdei felfüggesztést és büntetőeljárást vonna maga után!")

