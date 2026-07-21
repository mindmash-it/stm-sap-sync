# Graph Report - STM_SAP_Sync  (2026-07-21)

## Corpus Check
- 67 files · ~12,666 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 346 nodes · 605 edges · 29 communities (20 shown, 9 thin omitted)
- Extraction: 100% EXTRACTED · 0% INFERRED · 0% AMBIGUOUS · INFERRED: 2 edges (avg confidence: 0.5)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `52f4790c`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- [[_COMMUNITY_Community 0|Community 0]]
- [[_COMMUNITY_Community 1|Community 1]]
- [[_COMMUNITY_Community 2|Community 2]]
- [[_COMMUNITY_Community 3|Community 3]]
- [[_COMMUNITY_Community 4|Community 4]]
- [[_COMMUNITY_Community 5|Community 5]]
- [[_COMMUNITY_Community 6|Community 6]]
- [[_COMMUNITY_Community 7|Community 7]]
- [[_COMMUNITY_Community 8|Community 8]]
- [[_COMMUNITY_Community 9|Community 9]]
- [[_COMMUNITY_Community 10|Community 10]]
- [[_COMMUNITY_Community 11|Community 11]]
- [[_COMMUNITY_Community 12|Community 12]]
- [[_COMMUNITY_Community 13|Community 13]]
- [[_COMMUNITY_Community 14|Community 14]]
- [[_COMMUNITY_Community 15|Community 15]]
- [[_COMMUNITY_Community 16|Community 16]]
- [[_COMMUNITY_Community 17|Community 17]]
- [[_COMMUNITY_Community 18|Community 18]]
- [[_COMMUNITY_Community 19|Community 19]]
- [[_COMMUNITY_Community 20|Community 20]]
- [[_COMMUNITY_Community 21|Community 21]]
- [[_COMMUNITY_Community 22|Community 22]]
- [[_COMMUNITY_Community 23|Community 23]]

## God Nodes (most connected - your core abstractions)
1. `DatabaseConfig` - 30 edges
2. `SyncEngine` - 19 edges
3. `TableMapping` - 15 edges
4. `safe_float()` - 13 edges
5. `SyncStrategy` - 12 edges
6. `safe_string()` - 11 edges
7. `STM SAP Sync` - 11 edges
8. `_build_mssql_url_from_fields()` - 10 edges
9. `pezzi_da_confezioni()` - 10 edges
10. `debug_log()` - 10 edges

## Surprising Connections (you probably didn't know these)
- `_get_sync_interval()` --calls--> `DatabaseConfig`  [EXTRACTED]
  main.py → src/config/database.py
- `_cleanup_orphan_order_headers()` --calls--> `DatabaseConfig`  [EXTRACTED]
  main.py → src/config/database.py
- `_cleanup_orphan_entrata_merci_lines()` --calls--> `DatabaseConfig`  [EXTRACTED]
  main.py → src/config/database.py
- `sync_single_table()` --calls--> `DatabaseConfig`  [EXTRACTED]
  main.py → src/config/database.py
- `sync_single_table()` --calls--> `SyncEngine`  [EXTRACTED]
  main.py → src/sync/engine.py

## Import Cycles
- None detected.

## Communities (29 total, 9 thin omitted)

### Community 0 - "Community 0"
Cohesion: 0.08
Nodes (35): Any, date, datetime, Enum, Gestisce il mapping tra tabelle SAP e modelli PostgreSQL, Restituisce le colonne della chiave primaria SAP, Restituisce le colonne della chiave primaria PostgreSQL mappate, Verifica se questa tabella richiede il truncate prima dell'inserimento (+27 more)

### Community 1 - "Community 1"
Cohesion: 0.07
Nodes (30): Ottieni dimensione batch da env o default, Ottieni numero massimo retry da env o default, Configurazioni generali dell'applicazione, Settings, Exception, Logger, get_mapping(), Ottieni un mapping per nome tabella con gestione errori (+22 more)

### Community 2 - "Community 2"
Cohesion: 0.09
Nodes (18): Base, Modello per anagrafica articoli SAP, SAP_AnagraficheArticoli, Modello per anagrafica business partner SAP, SAP_AnagraficheBusinessPartner, Modello per catalogo business partner SAP, SAP_CatalogoBusinessPartner, Righe entrata merci da ricevimento acquisto SAP (PDN1). (+10 more)

### Community 3 - "Community 3"
Cohesion: 0.07
Nodes (33): Assicura che la directory dei log esista, _cleanup_orphan_entrata_merci_lines(), _cleanup_orphan_order_headers(), _get_scheduler_base_url(), _get_sync_interval(), main(), STM SAP Sync — servizio persistente con scheduler automatico.  Avvia un'API Fl, Sincronizza una singola tabella — funzione per threading. (+25 more)

### Community 4 - "Community 4"
Cohesion: 0.11
Nodes (19): _build_connection_string(), health(), Mini Flask API for STM_SAP_Sync. Exposes endpoints to test the SAP MSSQL connec, Testa la connessione al database SAP MSSQL.     ---     tags:       - Conness, Health check del servizio SAP Sync.     ---     tags:       - Sistema     su, Execute a full sync in a background thread, loading fresh credentials from DB., Avvia una sincronizzazione completa SAP → PostgreSQL.     ---     tags:, Stato corrente della sincronizzazione e risultato dell'ultima esecuzione.     - (+11 more)

### Community 5 - "Community 5"
Cohesion: 0.16
Nodes (14): _build_mssql_url_from_fields(), _build_sap_url_from_fields(), _decrypt(), _encode_mssql_server(), _is_freetds_driver(), _load_mssql_url_from_env(), _load_sap_url_from_postgres(), Costruisce l'URL MSSQL da variabili d'ambiente con prefisso (es. DEPOSYTA, MODUL (+6 more)

### Community 6 - "Community 6"
Cohesion: 0.14
Nodes (11): DatabaseConfig, Gestione configurazione e connessioni database, Ottieni una nuova sessione PostgreSQL, Ottieni una nuova sessione SAP, Ottieni una nuova sessione DEPOSYTA (SQL Server DBDATA)., Ottieni una nuova sessione MODULA (SQL Server SYSTOREDB)., main(), Diagnostica art_equivalente: confronta SAP (U_SFT_SUBCAT) vs PostgreSQL. (+3 more)

### Community 7 - "Community 7"
Cohesion: 0.17
Nodes (14): _load_sap_item_codes(), _post_sync_articoli(), _post_transform_articoli(), _pre_sync_articoli(), Callback post-sync: associazioni macchina + bootstrap magazzino + stock DEPOSYTA, Per ogni articolo nei raw SAP rows, aggiorna sap.assoc_articoli_macchina     sp, Carica tutti gli ItemCode SAP validi (una query per sync)., art_equivalente ha FK verso sap.anagrafica_articoli.id.     Se U_SFT_SUBCAT non (+6 more)

### Community 8 - "Community 8"
Cohesion: 0.22
Nodes (10): Session, enrich_modula_stock(), _load_modula_by_description(), Arricchisce articoli MODULA con giacenze e scorta minima da MODULA (SYSTOREDB)., Aggiorna scorta_minima e magazzino per gli articoli con categoria MODULA     le, Mappa descrizione SAP (ItemName) -> lista id articolo MODULA., _update_modula_magazzino(), ModulaEnrichmentTestCase (+2 more)

### Community 9 - "Community 9"
Cohesion: 0.18
Nodes (4): _align_order_reference(), Evita FK violation: ordini non sincronizzati restano senza riferimento., EntrataMerciLinesMappingTestCase, EntrataMerciMappingTestCase

### Community 10 - "Community 10"
Cohesion: 0.15
Nodes (12): Aggiungere una nuova tabella, API Flask, Architettura, Avvio, Configurazione, Docker, Flusso di funzionamento, Installazione (+4 more)

### Community 11 - "Community 11"
Cohesion: 0.29
Nodes (5): normalizza_qta_confezione(), pezzi_da_confezioni(), Restituisce QtaConfezione DEPOSYTA; default 1 se assente o non valida., Converte quantità in confezioni in pezzi usando QtaConfezione., DeposytaEnrichmentTestCase

### Community 12 - "Community 12"
Cohesion: 0.28
Nodes (4): bootstrap_magazzino_from_sap(), Crea/aggiorna righe magazzino da sap.anagrafica_articoli nel ciclo SAP Sync.  Lo, Inserisce righe magazzino (quantita=0) per tutti gli articoli SAP.     Su confli, MagazzinoBootstrapTestCase

### Community 13 - "Community 13"
Cohesion: 0.33
Nodes (4): Esegue arricchimento DEPOSYTA e mostra statistiche., enrich_deposita_stock(), Arricchisce articoli DEPOSITA con giacenze e scorta minima da DEPOSYTA (DBDATA)., Aggiorna scorta_minima e magazzino per gli articoli con categoria DEPOSITA     l

### Community 14 - "Community 14"
Cohesion: 0.40
Nodes (4): Run migrations in 'offline' mode.      This configures the context with just a U, Run migrations in 'online' mode.      In this scenario we need to create an Engi, run_migrations_offline(), run_migrations_online()

## Knowledge Gaps
- **11 isolated node(s):** `run.sh script`, `Flusso di funzionamento`, `Struttura del progetto`, `Installazione`, `Configurazione` (+6 more)
  These have ≤1 connection - possible missing edges or undocumented components.
- **9 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `DatabaseConfig` connect `Community 6` to `Community 1`, `Community 3`, `Community 4`, `Community 5`, `Community 7`, `Community 8`, `Community 13`?**
  _High betweenness centrality (0.231) - this node is a cross-community bridge._
- **Why does `SyncEngine` connect `Community 1` to `Community 3`, `Community 4`?**
  _High betweenness centrality (0.076) - this node is a cross-community bridge._
- **Why does `_align_order_reference()` connect `Community 9` to `Community 0`?**
  _High betweenness centrality (0.059) - this node is a cross-community bridge._
- **Are the 2 inferred relationships involving `SyncEngine` (e.g. with `SyncStateService` and `TestOrdiniAcquistoSync`) actually correct?**
  _`SyncEngine` has 2 INFERRED edges - model-reasoned connections that need verification._
- **What connects `Run migrations in 'offline' mode.      This configures the context with just a U`, `Run migrations in 'online' mode.      In this scenario we need to create an Engi`, `STM SAP Sync — servizio persistente con scheduler automatico.  Avvia un'API Fl` to the rest of the system?**
  _122 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `Community 0` be split into smaller, more focused modules?**
  _Cohesion score 0.08470588235294117 - nodes in this community are weakly interconnected._
- **Should `Community 1` be split into smaller, more focused modules?**
  _Cohesion score 0.06823529411764706 - nodes in this community are weakly interconnected._