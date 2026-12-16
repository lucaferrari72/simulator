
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




# Equipment – Apparecchiature della cucina navale

## 1. Introduzione

Il simulatore gestisce diverse tipologie di apparecchiature elettriche installate all'interno di una cucina navale.

Ogni apparecchiatura rappresenta un carico elettrico indipendente, caratterizzato da specifiche proprietà, parametri nominali e comportamenti operativi.

L'obiettivo è simulare il funzionamento dei singoli carichi nel tempo, determinando il loro assorbimento elettrico e il contributo al consumo energetico complessivo della cucina.

Le apparecchiature sono organizzate in moduli indipendenti e registrate attraverso il componente `EquipmentManager`.

## 2. Elenco delle apparecchiature

Il progetto prevede 11 categorie di apparecchiature, per un totale di 28 unità configurate nei cataloghi.

| # | Apparecchiatura | Classe Python | Quantità |
|---|---|---|---:|
| 1 | Friggitrici | `Fryer` | 3 |
| 2 | Piastre a induzione | `InductionCooktop` | 5 |
| 3 | Forni combinati | `CombiOven` | 3 |
| 4 | Griglie a infrarossi | `InfraredGrill` | 1 |
| 5 | Fry-top | `FryTop` | 2 |
| 6 | Solid Top | `SolidTop` | 1 |
| 7 | Brasiere | `BrattPan` | 1 |
| 8 | Bollitori industriali | `BoilingKettle` | 1 |
| 9 | Lavastoviglie | `Dishwasher` | 2 |
| 10 | Frigoriferi | `Refrigerator` | 5 |
| 11 | Cappe aspiranti | `Hood` | 4 |
| | **Totale** | | **28** |

---

## 3. Friggitrici – Fryer

**Classe:** `Fryer`

**Catalogo:** `equipment/fryer_catalog.py`

**Quantità:** 3 unità.

Le friggitrici sono apparecchiature elettriche utilizzate per la cottura degli alimenti mediante immersione in olio caldo.

Il loro comportamento energetico è caratterizzato da una fase iniziale di riscaldamento e da successivi cicli di mantenimento della temperatura.

### Apparecchiature configurate

| ID | Modello | Potenza nominale | Capacità olio | Cestelli |
|---|---|---:|---:|---:|
| 44422 | A-9EF1/60-24-MA | 24 kW | 32 L | 2 |
| 44515 | A-8EF1/60-24-MA | 24 kW | 32 L | 2 |
| 44516 | A-8EF1/40-10-MA | 10 kW | 16 L | 1 |

### Caratteristiche energetiche

Il consumo elettrico dipende principalmente dalle resistenze utilizzate per riscaldare e mantenere l'olio alla temperatura desiderata.

Le principali condizioni operative da considerare sono:

- Apparecchiatura spenta.
- Riscaldamento iniziale.
- Raggiungimento della temperatura impostata.
- Mantenimento della temperatura.
- Riattivazione delle resistenze in seguito a una diminuzione della temperatura.

### Parametri energetici

- Potenza nominale delle resistenze (kW).
- Temperatura di esercizio.
- Stato operativo.
- Durata del riscaldamento.
- Consumo energetico cumulativo (kWh).

---

## 4. Piastre a induzione – Induction Cooktop

**Classe:** `InductionCooktop`

**Catalogo:** `equipment/induction_catalog.py`

**Quantità:** 5 unità.

Le piastre a induzione sono apparecchiature elettriche utilizzate per la cottura mediante generazione di un campo elettromagnetico.

L'assorbimento elettrico varia in funzione del livello di potenza selezionato e delle zone di cottura attive.

### Apparecchiature configurate

| ID |
|---|
| 44458 |
| 44557 |
| 44558 |
| 44710 |
| 44810 |

### Caratteristiche energetiche

Il comportamento elettrico può essere associato a diversi livelli di utilizzo:

- Spenta.
- Potenza minima.
- Potenza intermedia.
- Potenza elevata.
- Potenza massima.

### Parametri energetici

- Potenza nominale.
- Livello di potenza impostato.
- Numero di zone attive.
- Potenza istantanea assorbita.
- Durata di utilizzo.
- Energia consumata.

**Nota:** i codici identificativi sono presenti nel catalogo, ma le potenze nominali non sono riportate nel riepilogo dei dati disponibili.

---

## 5. Forni combinati – Combi Oven

**Classe:** `CombiOven`

**Catalogo:** `equipment/oven_catalog.py`

**Quantità:** 3 unità.

I forni combinati sono apparecchiature professionali utilizzate per differenti modalità di cottura.

Il loro funzionamento può prevedere cicli di preriscaldamento, cottura e mantenimento della temperatura.

### Apparecchiature configurate

| ID |
|---|
| 44503 |
| 44529 |
| 44531 |

### Caratteristiche energetiche

Le principali condizioni operative da considerare sono:

- Forno spento.
- Preriscaldamento.
- Cottura.
- Mantenimento della temperatura.
- Fine ciclo.

L'assorbimento dipende dall'utilizzo degli elementi riscaldanti e dalle condizioni operative.

### Parametri energetici

- Potenza nominale.
- Temperatura impostata.
- Temperatura effettiva.
- Modalità di funzionamento.
- Durata del ciclo.
- Energia consumata.

---

## 6. Griglia a infrarossi – Infrared Grill

**Classe:** `InfraredGrill`

**Catalogo:** `equipment/infrared_grill_catalog.py`

**Quantità:** 1 unità.

La griglia a infrarossi utilizza elementi radianti per il riscaldamento e la cottura degli alimenti.

### Apparecchiatura configurata

| ID |
|---|
| 044519A |

### Caratteristiche energetiche

Il consumo elettrico è legato all'attivazione degli elementi radianti.

Le condizioni operative considerate possono comprendere:

- Spenta.
- Accensione degli elementi radianti.
- Riscaldamento.
- Funzionamento a regime.
- Spegnimento.

### Parametri energetici

- Potenza nominale.
- Stato degli elementi radianti.
- Durata del funzionamento.
- Potenza istantanea.
- Energia consumata.

---

## 7. Fry-top

**Classe:** `FryTop`

**Catalogo:** `equipment/frytop_catalog.py`

**Quantità:** 2 unità.

Il fry-top è una piastra professionale utilizzata per la cottura diretta degli alimenti su una superficie metallica riscaldata elettricamente.

### Apparecchiature configurate

| ID |
|---|
| 444210 |
| 4442 |

### Caratteristiche energetiche

Il funzionamento è caratterizzato da una fase di preriscaldamento e da successivi cicli di mantenimento della temperatura.

Le condizioni operative possono comprendere:

- Spento.
- Preriscaldamento.
- Cottura.
- Mantenimento termico.
- Spegnimento.

### Parametri energetici

- Potenza nominale.
- Temperatura impostata.
- Temperatura della superficie.
- Stato delle resistenze.
- Durata del funzionamento.
- Energia consumata.

---

## 8. Solid Top

**Classe:** `SolidTop`

**Catalogo:** `equipment/solid_top_catalog.py`

**Quantità:** 1 unità.

Il Solid Top è un piano di cottura professionale caratterizzato da una superficie massiccia riscaldata elettricamente.

Grazie alla propria massa termica, può accumulare calore e rilasciarlo progressivamente durante le operazioni di cottura.

### Apparecchiatura configurata

| ID |
|---|
| 44424 |

### Caratteristiche energetiche

Il comportamento energetico è caratterizzato da:

- Riscaldamento iniziale.
- Accumulo termico.
- Raggiungimento della temperatura di esercizio.
- Mantenimento della temperatura.
- Raffreddamento.

### Parametri energetici

- Potenza nominale.
- Temperatura di esercizio.
- Temperatura della superficie.
- Stato operativo.
- Durata del funzionamento.
- Energia consumata.

---

## 9. Brasiera – Bratt Pan

**Classe:** `BrattPan`

**Catalogo:** `equipment/bratt_pan_catalog.py`

**Quantità:** 1 unità.

La brasiera è un'apparecchiatura professionale utilizzata per la preparazione di grandi quantità di alimenti.

Può essere utilizzata per rosolare, cuocere e mantenere gli alimenti in temperatura.

### Apparecchiatura configurata

| ID |
|---|
| 44504 |

### Caratteristiche energetiche

Il consumo elettrico dipende principalmente dal riscaldamento della vasca e dalla temperatura di esercizio.

Le condizioni operative possono comprendere:

- Spenta.
- Riscaldamento.
- Cottura.
- Mantenimento della temperatura.
- Fine utilizzo.

### Parametri energetici

- Potenza nominale.
- Temperatura impostata.
- Temperatura effettiva.
- Stato delle resistenze.
- Durata del ciclo.
- Energia consumata.

---

## 10. Bollitore industriale – Boiling Kettle

**Classe:** `BoilingKettle`

**Catalogo:** `equipment/boiling_kettle_catalog.py`

**Quantità:** 1 unità.

Il bollitore industriale è utilizzato per la preparazione di grandi quantità di liquidi e alimenti mediante riscaldamento.

### Apparecchiatura configurata

| ID |
|---|
| 44511 |

### Caratteristiche energetiche

Il funzionamento è caratterizzato da una fase di riscaldamento iniziale e da una successiva fase di mantenimento della temperatura.

Le condizioni operative possono comprendere:

- Spento.
- Riscaldamento.
- Raggiungimento della temperatura desiderata.
- Mantenimento.
- Fine ciclo.

### Parametri energetici

- Potenza nominale.
- Temperatura impostata.
- Temperatura effettiva.
- Stato operativo.
- Durata del ciclo.
- Energia consumata.

---

## 11. Lavastoviglie – Dishwasher

**Classe:** `Dishwasher`

**Catalogo:** `equipment/dishwasher_catalog.py`

**Quantità:** 2 unità.

Le lavastoviglie rappresentano carichi elettrici caratterizzati da cicli di funzionamento articolati.

Il consumo energetico dipende dalle fasi di riscaldamento dell'acqua, lavaggio e risciacquo.

### Apparecchiature configurate

| ID |
|---|
| 44909 |
| 44919 |

### Caratteristiche energetiche

Un ciclo di lavaggio può comprendere:

- Standby.
- Riscaldamento dell'acqua.
- Lavaggio.
- Risciacquo.
- Fine ciclo.

### Parametri energetici

- Potenza nominale.
- Potenza delle resistenze.
- Potenza delle pompe.
- Temperatura dell'acqua.
- Durata del ciclo.
- Numero di cicli.
- Energia consumata.

---

## 12. Frigoriferi – Refrigerator

**Classe:** `Refrigerator`

**Catalogo:** `equipment/refrigerator_catalog.py`

**Quantità:** 5 unità.

I frigoriferi sono carichi elettrici destinati alla conservazione degli alimenti e caratterizzati da un funzionamento ciclico del compressore.

A differenza delle apparecchiature di cottura, il loro assorbimento non è necessariamente continuo.

Il compressore si attiva quando la temperatura interna supera una determinata soglia e si disattiva quando viene raggiunta la temperatura desiderata.

### Apparecchiature configurate

| ID | Modello | Potenza nominale | Capacità | Porte | Tensione |
|---|---|---:|---:|---:|---:|
| 44716 | Custom Marine - 1 porta | 0,90 kW | 650 L | 1 | 220 V |
| 44812 | Custom Marine - 1 porta | 0,90 kW | 650 L | 1 | 220 V |
| 44801 | Custom Marine - Tavolo 3 porte | 0,70 kW | 475 L | 3 | 220 V |
| 44807 | Custom Marine - 2 porte | 1,20 kW | 1350 L | 2 | 220 V |
| 44808 | Custom Marine - 2 porte | 1,20 kW | 1350 L | 2 | 220 V |

### Caratteristiche energetiche

Il comportamento energetico può prevedere:

- Compressore spento.
- Avvio del compressore.
- Raffreddamento.
- Temperatura di setpoint raggiunta.
- Arresto del compressore.
- Eventuale ciclo di sbrinamento.

### Parametri energetici

- Potenza nominale.
- Potenza del compressore.
- Potenza in standby.
- Potenza durante lo sbrinamento.
- Temperatura interna.
- Temperatura di setpoint.
- Stato del compressore.
- Energia consumata.

### Parametri ancora da completare

Nel catalogo risultano non valorizzati i seguenti parametri:

| Parametro | Descrizione |
|---|---|
| `compressor_power_kw` | Potenza del compressore |
| `standby_power_kw` | Potenza in standby |
| `defrost_power_kw` | Potenza durante lo sbrinamento |

La definizione di questi parametri consentirà di migliorare la rappresentazione del profilo energetico dei frigoriferi.

---

## 13. Cappe aspiranti – Hood

**Classe:** `Hood`

**Catalogo:** `equipment/hood_catalog.py`

**Quantità:** 4 unità.

Le cappe aspiranti sono apparecchiature utilizzate per l'estrazione di vapori, fumi e calore prodotti durante le operazioni di cottura.

Il loro funzionamento è generalmente associato all'utilizzo delle apparecchiature di cucina.

### Apparecchiature configurate

| ID | Modello | Tipologia | Potenza nominale |
|---|---|---|---:|
| 44567 | Water Wash Hood | Lavaggio ad acqua | 0,100 kW |
| 44569 | Dry Grease Hood | Filtrazione a secco | 0,078 kW |
| 44954 | KFM Teppanyaki Hood | Teppanyaki | 0,100 kW |
| 44958 | KFM Teppanyaki Hood | Teppanyaki | 0,100 kW |

### Caratteristiche energetiche

Il consumo elettrico è legato principalmente al funzionamento dei ventilatori e degli eventuali componenti ausiliari.

Le condizioni operative possono comprendere:

- Spenta.
- Aspirazione attiva.
- Funzionamento continuativo.
- Spegnimento.

### Parametri energetici

- Potenza nominale.
- Stato operativo.
- Potenza istantanea.
- Durata del funzionamento.
- Energia consumata.

---

## 14. Riepilogo dei carichi elettrici

La tabella seguente riassume la distribuzione delle apparecchiature presenti nella cucina navale.

| Apparecchiatura | Quantità | Categoria di carico |
|---|---:|---|
| Friggitrici | 3 | Riscaldamento |
| Piastre a induzione | 5 | Cottura elettrica |
| Forni combinati | 3 | Riscaldamento |
| Griglia a infrarossi | 1 | Riscaldamento radiante |
| Fry-top | 2 | Riscaldamento |
| Solid Top | 1 | Riscaldamento |
| Brasiere | 1 | Riscaldamento |
| Bollitore industriale | 1 | Riscaldamento |
| Lavastoviglie | 2 | Riscaldamento e motori |
| Frigoriferi | 5 | Refrigerazione |
| Cappe aspiranti | 4 | Ventilazione |
| **Totale** | **28** | |

## 15. Gestione centralizzata degli equipment

Le apparecchiature sono gestite attraverso un sistema centralizzato di registrazione e gestione.

Il file `equipment/equipment_loader.py` si occupa di importare i cataloghi e registrare le apparecchiature all'interno di `EquipmentManager`.

Il registro elettrico viene costruito attraverso il metodo:

```python
build_electrical_registry()
```

Questo meccanismo permette di centralizzare le informazioni relative ai carichi elettrici e di renderle disponibili agli altri componenti del simulatore.

## 16. Modello energetico

Ogni apparecchiatura contribuisce al profilo di carico elettrico complessivo della cucina.

La potenza totale istantanea è determinata dalla somma delle potenze assorbite dai singoli carichi:

\[
P_{tot}(t) = \sum_{i=1}^{N} P_i(t)
\]

Dove:

- `P_tot(t)` è la potenza totale della cucina al tempo `t`.
- `P_i(t)` è la potenza assorbita dall'apparecchiatura `i`.
- `N` è il numero totale delle apparecchiature.

L'energia consumata durante un intervallo temporale è calcolata integrando la potenza nel tempo:

\[
E = \int_{t_0}^{t_1} P_{tot}(t)\,dt
\]

Nel caso di campionamento discreto:

\[
E = \sum_{k=1}^{n} P_{tot}(k)\cdot\Delta t
\]

Con potenza espressa in kW e intervallo temporale espresso in ore, l'energia risultante è espressa in kWh.

Il modello permette di analizzare:

- Potenza istantanea complessiva.
- Consumo energetico per singola apparecchiatura.
- Consumo energetico totale.
- Picchi di potenza.
- Contemporaneità dei carichi.
- Profili di consumo giornalieri.

**Nota:** le formule descrivono il modello energetico di riferimento; le modalità effettive di calcolo dipendono dall'implementazione delle singole classi Python.

## 17. Possibili sviluppi

Possibili evoluzioni del modello degli equipment:

- Maggiore dettaglio dei modelli termici.
- Introduzione di curve di assorbimento specifiche.
- Simulazione dei cicli di funzionamento.
- Gestione delle temperature e dei setpoint.
- Configurazione dei profili di utilizzo.
- Introduzione di scenari operativi per colazione, pranzo e cena.
- Simulazione della contemporaneità delle apparecchiature.
- Analisi dei picchi di potenza.
- Calcolo dei consumi energetici giornalieri.
- Esportazione dei risultati in CSV ed Excel.
- Confronto tra differenti scenari di utilizzo.

---

## 18. Riferimenti al progetto

**Repository:** https://github.com/lucaferrari72/simulator

**Linguaggio:** Python

**Dominio applicativo:** Simulazione energetica di cucine navali

**Numero di categorie di equipment:** 11

**Numero di apparecchiature configurate:** 28

**Obiettivo:** Simulare il comportamento elettrico delle apparecchiature di cucina e ricostruire il profilo di carico energetico complessivo della cucina navale.

