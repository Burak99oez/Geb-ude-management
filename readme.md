# 🧱 AIS Case – Vollständigkeitsprüfung technischer Anlagen

Diese Streamlit-App dient zur intelligenten Analyse technischer Anlagenlisten aus einem Kundenprojekt. Ziel ist es, die erfassten Kundendaten mit einer vollständigen Referenzanlagenliste (Beispielobjekte) abzugleichen und auf Vollständigkeit zu prüfen.

---

## 🚀 Features

✅ Gebäudeweise Vollständigkeitsprüfung  
✅ Übersicht aller fehlenden Funktionsgruppen  
✅ Detaillierte Komponentenanalyse pro Gruppe  
✅ Interaktive Navigation mit drei Bereichen:  
&nbsp;&nbsp;&nbsp;&nbsp;・🏢 Einzelgebäude prüfen  
&nbsp;&nbsp;&nbsp;&nbsp;・📋 Gesamtübersicht  
&nbsp;&nbsp;&nbsp;&nbsp;・📚 Gruppeninformationen

---

## 🗂️ Projektstruktur

```bash
aiworks-analyse/
├── app.py                             # Haupt-App (Streamlit)
├── requirements.txt                   # Python-Abhängigkeiten
├── 📁 data/
│   └── [ai]works_Zuordnung_Fuzzy_Final.xlsx   # Analysebasis (Kunden- & Beispielobjekte)
├── 📁 utils/
│   └── analyse.py                     # Hilfsfunktionen zur Datenverarbeitung
```

## 📦 Installation

### 1. Repository klonen
```bash
git clone https://github.com/dein-user/aiworks-analyse.git
cd aiworks-analyse
```

### 2. Virtuelle Umgebung erstellen (optional, empfohlen)
```bash
python -m venv venv
source venv/bin/activate     # Mac/Linux
venv\Scripts\activate        # Windows
```

### 3. Abhängigkeiten installieren
```bash
pip install -r requirements.txt
```

### ▶️ App starten
```bash
streamlit run app.py
```

## 📥 Datenbasis

Die Anwendung verwendet folgende Excel-Datei:

`data/[ai]works_Zuordnung_Fuzzy_Final.xlsx`

Sie enthält:

- Sheet „Fuzzy Zuordnung": Kundendaten mit zugeordneten Gruppen
- Sheet „Beispielobjekte-Gruppen": AKS-Bezeichnungen mit typischer Gruppenzuordnung

## 🧠 Funktionsweise

### 💡 Vergleichslogik

Jede technische Anlage wird einer Funktionsgruppe zugeordnet.

Für jedes Gebäude (WirtEinh) wird geprüft:

- Welche Gruppen sind vorhanden
- Welche Gruppen sind fehlend
- Welche Komponenten fehlen innerhalb vorhandener Gruppen

### 📊 Appbereiche

| Bereich | Beschreibung |
|---------|-------------|
| 🏢 Einzelgebäude prüfen | Zeigt alle vorhandenen und fehlenden Gruppen eines Gebäudes sowie Details zu enthaltenen/fehlenden Komponenten |
| 📋 Gesamtübersicht | Übersicht über alle Gebäude mit Anzahl & Namen fehlender Gruppen |
| 📚 Gruppeninformationen | Listet alle Funktionsgruppen mit ihren typischen AKS-Bezeichnungen aus den Beispielobjekten |

### ✅ Beispielanzeige (Einzelgebäude)

| Gruppe | Status | Enthaltene Komponenten | Fehlende Komponenten |
|--------|--------|----------------------|---------------------|
| Lüftung | 🟡 Teilweise | Zuluftanlage | Küchenabluftanlage |
| Heiztechnik | ❌ Fehlend | – | Heizkörper, Begleitheizung |
| Klimatechnik | ✅ Vollständig | Klimaanlage, Rückkühlwerk | – |

## 🛠️ Erweiterungsideen

- PDF-Export für Prüfberichte
- Visualisierung von Gruppenverteilung
- Filteroptionen (z. B. nur Gebäude mit >3 fehlenden Gruppen)
- Upload neuer Excel-Dateien (optional)

## 🧾 Lizenz

Dieses Projekt dient ausschließlich zur Lösung der AIS Case-Aufgabe. Keine kommerzielle Nutzung ohne Rücksprache.
