
# Simulator – Simulatore dei consumi energetici di una cucina navale

## 1. Descrizione del progetto

**Simulator** è un'applicazione sviluppata in Python per la simulazione e il monitoraggio dei consumi energetici di una cucina installata a bordo di una nave.

Il software consente di riprodurre il comportamento elettrico delle principali apparecchiature presenti in una cucina navale, simulando l'assorbimento energetico dei diversi carichi durante il loro normale funzionamento.

Tra le apparecchiature simulabili rientrano:

- Frigoriferi e celle frigorifere.
- Congelatori.
- Friggitrici elettriche.
- Piastre di cottura.
- Forni elettrici.
- Lavastoviglie.
- Cappe aspiranti.
- Altre apparecchiature elettriche tipiche di una cucina professionale.

L'obiettivo è ottenere una rappresentazione dinamica del profilo di carico elettrico della cucina, analizzando come le diverse apparecchiature contribuiscono al consumo complessivo nel tempo.

Il simulatore è progettato con un'architettura modulare, che permette di aggiungere nuove tipologie di carichi, configurare differenti comportamenti operativi e sviluppare scenari di simulazione personalizzati.

## 2. Obiettivi

Il progetto nasce con i seguenti obiettivi:

- Simulare il funzionamento delle apparecchiature elettriche di una cucina navale.
- Calcolare i consumi energetici dei singoli carichi.
- Determinare la potenza elettrica complessivamente assorbita dalla cucina.
- Analizzare la contemporaneità di funzionamento delle apparecchiature.
- Riprodurre differenti condizioni operative della cucina.
- Monitorare l'evoluzione dei consumi durante la simulazione.
- Fornire uno strumento di supporto per l'analisi dei carichi elettrici di bordo.

## 3. Tipologie di carichi simulati

Il simulatore prevede la gestione di differenti categorie di apparecchiature, ciascuna caratterizzata da specifici comportamenti energetici.

### 3.1 Carichi frigoriferi

Comprendono frigoriferi, congelatori e celle frigorifere.

Il loro comportamento energetico può essere rappresentato attraverso cicli di funzionamento del compressore, con alternanza di fasi di attivazione e disattivazione.

Le principali grandezze di interesse sono:

- Potenza nominale.
- Stato operativo del compressore.
- Tempo di funzionamento.
- Consumo energetico.
- Cicli di attivazione e disattivazione.

### 3.2 Friggitrici

Le friggitrici elettriche sono carichi caratterizzati da assorbimenti significativi durante le fasi di riscaldamento.

Il modello di simulazione può considerare:

- Potenza delle resistenze elettriche.
- Stato di accensione e spegnimento.
- Fasi di riscaldamento.
- Cicli di mantenimento della temperatura.
- Consumo energetico durante il funzionamento.

### 3.3 Piastre di cottura

Le piastre elettriche rappresentano carichi con assorbimento variabile in funzione delle modalità di utilizzo.

Il modello può prevedere differenti livelli di potenza e condizioni operative, in modo da rappresentare le diverse fasi di preparazione dei pasti.

### 3.4 Altri carichi

L'architettura modulare consente di integrare ulteriori apparecchiature, ad esempio:

- Forni elettrici.
- Lavastoviglie.
- Cappe aspiranti.
- Scaldavivande.
- Bollitori.
- Altre utenze elettriche ausiliarie.

## 4. Funzionalità principali

### 4.1 Motore di simulazione

Il cuore dell'applicazione è rappresentato dal motore di simulazione (`SimulationEngine`), che gestisce l'avanzamento del tempo simulato e coordina l'aggiornamento dei diversi componenti.

Le funzionalità principali comprendono:

- Avvio della simulazione.
- Arresto e ripresa.
- Reset dello scenario.
- Avanzamento temporale.
- Gestione della velocità di simulazione.
- Aggiornamento periodico dello stato dei carichi.

### 4.2 Gestione dei carichi elettrici

Ogni apparecchiatura viene gestita come un componente indipendente, con caratteristiche e logiche operative specifiche.

Questo approccio permette di simulare contemporaneamente apparecchiature differenti e di calcolare il contributo di ciascuna al carico elettrico complessivo.

### 4.3 Monitoraggio energetico

Il sistema consente di raccogliere e monitorare i principali parametri energetici:

- Potenza istantanea assorbita dai singoli carichi (kW).
- Potenza totale della cucina (kW).
- Energia consumata nel tempo (kWh).
- Stato operativo delle apparecchiature.
- Andamento temporale dei consumi.

### 4.4 Gestione degli scenari

La struttura del progetto permette di organizzare differenti profili operativi, utili per rappresentare diverse condizioni di utilizzo della cucina durante una giornata di navigazione.

## 5. Architettura software

Il progetto è sviluppato in Python secondo un'architettura modulare, con separazione delle responsabilità tra i diversi componenti applicativi.

La struttura principale del repository è organizzata come segue:

```text
simulator/
│
├── communication/       # Gestione delle comunicazioni
│
├── core/                # Componenti fondamentali
│
├── database/            # Gestione e persistenza dei dati
│
├── equipment/           # Modelli delle apparecchiature
│
├── gui/                 # Interfaccia grafica
│
├── monitoring/          # Monitoraggio dei parametri
│
├── profiles/            # Profili e configurazioni
│
├── scheduling/          # Gestione delle schedulazioni
│
├── tests/               # Test del software
│
├── main.py              # Punto di ingresso applicazione
│
├── simulation_engine.py # Motore di simulazione
│
└── README.md
```

### Principali componenti

| Modulo | Responsabilità |
|---|---|
| `core` | Logiche fondamentali del sistema |
| `equipment` | Modelli e gestione delle apparecchiature |
| `simulation_engine.py` | Gestione del tempo e dell'esecuzione della simulazione |
| `scheduling` | Pianificazione degli eventi e delle attività |
| `monitoring` | Raccolta e monitoraggio dei parametri |
| `profiles` | Gestione dei profili operativi |
| `database` | Archiviazione dei dati |
| `communication` | Gestione delle comunicazioni |
| `gui` | Interfaccia grafica utente |

## 6. Tecnologie utilizzate

- **Python** – Linguaggio di programmazione principale.
- **PySide6** – Framework per lo sviluppo dell'interfaccia grafica.
- **Database** – Per la gestione e l'eventuale persistenza dei dati di simulazione.

## 7. Installazione

Clonare il repository:

```bash
git clone https://github.com/lucaferrari72/simulator.git
```

Accedere alla cartella del progetto:

```bash
cd simulator
```

Creare un ambiente virtuale:

```bash
python -m venv .venv
```

Attivare l'ambiente virtuale.

**Windows:**

```bash
.venv\Scripts\activate
```

**Linux / macOS:**

```bash
source .venv/bin/activate
```

Installare le dipendenze:

```bash
pip install PySide6
```

## 8. Avvio dell'applicazione

Per avviare il simulatore:

```bash
python main.py
```

L'applicazione avvia l'ambiente di simulazione attraverso la propria interfaccia grafica.

## 9. Applicazioni e possibili sviluppi

Il simulatore costituisce una base per lo studio del comportamento energetico di una cucina navale.

Tra i possibili sviluppi futuri:

- Introduzione di modelli energetici più dettagliati per ciascuna apparecchiatura.
- Simulazione dei profili di utilizzo giornalieri.
- Definizione di scenari operativi relativi ai diversi pasti.
- Analisi dei picchi di potenza.
- Calcolo dei fattori di contemporaneità dei carichi.
- Analisi dei consumi energetici giornalieri e settimanali.
- Esportazione dei risultati in formato CSV o Excel.
- Visualizzazione dei profili di carico mediante grafici.
- Simulazione di differenti configurazioni della cucina.
- Valutazione dell'impatto dei carichi sul sistema elettrico di bordo.

## 10. Test

Il progetto dispone di una cartella dedicata ai test:

```bash
python -m pytest tests/
```

L'esecuzione dei test consente di verificare il corretto funzionamento dei componenti software.

## 11. Licenza

Al momento non è specificata una licenza per il progetto.

Per informazioni sull'utilizzo e sulla distribuzione del software, fare riferimento al proprietario del repository.

---

## Informazioni sul progetto

| Proprietà | Valore |
|---|---|
| Nome | Simulator |
| Dominio applicativo | Cucine navali |
| Linguaggio | Python |
| Interfaccia grafica | PySide6 |
| Tipologia | Simulatore energetico |
| Repository | [GitHub - simulator](https://github.com/lucaferrari72/simulator) |

**Simulator – Simulazione, analisi e monitoraggio dei consumi energetici di una cucina navale.**
