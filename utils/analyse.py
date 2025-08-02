import pandas as pd

def lade_excel(pfad):
    df_kunde = pd.read_excel(pfad, sheet_name="Fuzzy Zuordnung")
    df_gruppen = pd.read_excel(pfad, sheet_name="Beispielobjekte-Gruppen")
    return df_kunde, df_gruppen

def gruppen_je_gebaeude(df_kunde):
    return df_kunde.groupby("WirtEinh")["Neue Gruppe"].apply(set).to_dict()

def fehlende_gruppen(df_kunde, df_gruppen):
    sollgruppen = set(df_gruppen["Neue Gruppe"].dropna().unique())
    istgruppen = gruppen_je_gebaeude(df_kunde)
    return {
        gebaeude: list(sollgruppen - gruppen)
        for gebaeude, gruppen in istgruppen.items()
    }
def gruppen_inhalt_und_luecken(df_kunde, df_gruppen, gebaeude_id):
    # 1. Alle AKS-Bezeichnungen je Gruppe aus Referenz
    gruppen_soll = df_gruppen.groupby("Neue Gruppe")["AKS-Bezeichnung"].apply(set).to_dict()
    
    # 2. AKS-Bezeichnungen im gewählten Gebäude
    df_gebaeude = df_kunde[df_kunde["WirtEinh"] == gebaeude_id]
    enthaltene_aks = df_gebaeude["AKS-Bezeichnung"].dropna().tolist()
    enthaltene_gruppen = df_gebaeude.groupby("Neue Gruppe")["AKS-Bezeichnung"].apply(set).to_dict()

    # 3. Vergleich pro Gruppe
    ergebnis = []
    for gruppe, soll_aks in gruppen_soll.items():
        ist_aks = enthaltene_gruppen.get(gruppe, set())
        fehlend = list(soll_aks - ist_aks)
        enthalten = list(ist_aks)
        status = "✅ Vollständig" if not fehlend else ("🟡 Teilweise" if enthalten else "❌ Fehlend")
        ergebnis.append({
            "Gruppe": gruppe,
            "Status": status,
            "Enthaltene Komponenten": ", ".join(sorted([str(e) for e in enthalten])) if enthalten else "-",
            "Fehlende Komponenten": ", ".join(sorted([str(e) for e in fehlend])) if fehlend else "-"

        })

    return pd.DataFrame(ergebnis).sort_values("Gruppe")