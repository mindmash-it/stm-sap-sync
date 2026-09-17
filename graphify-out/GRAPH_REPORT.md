# Graph Report - STM_SAP_Sync  (2026-08-20)

## Corpus Check
- 72 files · ~13,345 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 379 nodes · 662 edges · 28 communities (19 shown, 9 thin omitted)
- Extraction: 100% EXTRACTED · 0% INFERRED · 0% AMBIGUOUS · INFERRED: 3 edges (avg confidence: 0.5)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `afe07c96`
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
9. `_post_sync_articoli()` - 10 edges
10. `pezzi_da_confezioni()` - 10 edges

## Surprising Connections (you probably didn't know these)
- `ScortaMinimaOnConflictTestCase` --uses--> `SAP_AnagraficheArticoli`  [INFERRED]
  tests/test_scorta_minima_on_conflict.py → src/models/anagrafica_articoli.py
- `TestOrdiniAcquistoSync` --uses--> `SyncEngine`  [INFERRED]
  tests/test_ordini_acquisto.py → src/sync/engine.py
- `sync_single_table()` --calls--> `SyncEngine`  [EXTRACTED]
  main.py → src/sync/engine.py
- `sync_single_table()` --calls--> `log_performance()`  [EXTRACTED]
  main.py → src/utils/logger.py
- `_trigger_scheduled_notifications()` --calls--> `local_now()`  [EXTRACTED]
  main.py → src/utils/timezone_utils.py

## Import Cycles
- None detected.

## Communities (28 total, 9 thin omitted)

### Community 0 - "Community 0"
Cohesion: 0.08
Nodes (37): Any, date, Enum, Gestisce il mapping tra tabelle SAP e modelli PostgreSQL, Restituisce le colonne della chiave primaria SAP, Restituisce le colonne della chiave primaria PostgreSQL mappate, Strategie di sincronizzazione disponibili, Verifica se questa tabella richiede il truncate prima dell'inserimento (+29 more)

### Community 1 - "Community 1"
Cohesion: 0.08
Nodes (28): Ottieni dimensione batch da env o default, Ottieni numero massimo retry da env o default, Configurazioni generali dell'applicazione, Settings, Exception, Logger, get_mapping(), Ottieni un mapping per nome tabella con gestione errori (+20 more)

### Community 2 - "Community 2"
Cohesion: 0.10
Nodes (17): Base, Modello per anagrafica articoli SAP, SAP_AnagraficheArticoli, Modello per anagrafica business partner SAP, SAP_AnagraficheBusinessPartner, Modello per catalogo business partner SAP, SAP_CatalogoBusinessPartner, Righe entrata merci da ricevimento acquisto SAP (PDN1). (+9 more)

### Community 3 - "Community 3"
Cohesion: 0.06
Nodes (42): DatabaseConfig, Gestione configurazione e connessioni database, Ottieni una nuova sessione PostgreSQL, Ottieni una nuova sessione SAP, Ottieni una nuova sessione DEPOSYTA (SQL Server DBDATA)., Ottieni una nuova sessione MODULA (SQL Server SYSTOREDB)., Assicura che la directory dei log esista, _cleanup_orphan_entrata_merci_lines() (+34 more)

### Community 4 - "Community 4"
Cohesion: 0.11
Nodes (19): _build_connection_string(), health(), Mini Flask API for STM_SAP_Sync. Exposes endpoints to test the SAP MSSQL connec, Testa la connessione al database SAP MSSQL.     ---     tags:       - Conness, Health check del servizio SAP Sync.     ---     tags:       - Sistema     su, Execute a full sync in a background thread, loading fresh credentials from DB., Avvia una sincronizzazione completa SAP → PostgreSQL.     ---     tags:, Stato corrente della sincronizzazione e risultato dell'ultima esecuzione.     - (+11 more)

### Community 5 - "Community 5"
Cohesion: 0.14
Nodes (15): _build_mssql_url_from_fields(), _build_sap_url_from_fields(), _decrypt(), _encode_mssql_server(), _is_freetds_driver(), _load_mssql_url_from_env(), _load_sap_url_from_postgres(), Costruisce l'URL MSSQL da variabili d'ambiente con prefisso (es. DEPOSYTA, MODUL (+7 more)

### Community 6 - "Community 6"
Cohesion: 0.08
Nodes (25): _cleanup_obsolete_articoli(), _load_sap_item_codes(), _post_sync_articoli(), _post_transform_articoli(), _pre_sync_articoli(), Deriva priorita da U_Aggiuntiva (campo critico): null -> ORDINARIO, PRIORITA% ->, Rimuove da PostgreSQL gli articoli non più validi in SAP (validFor != 'Y'), Callback post-sync: associazioni macchina + bootstrap magazzino + stock DEPOSYTA (+17 more)

### Community 7 - "Community 7"
Cohesion: 0.10
Nodes (15): datetime, Session, enrich_modula_stock(), _load_modula_by_description(), Arricchisce articoli MODULA con giacenze e scorta minima da MODULA (SYSTOREDB)., Aggiorna scorta_minima e magazzino per gli articoli con categoria MODULA     le, Mappa descrizione SAP (ItemName) -> lista id articolo MODULA., _update_modula_magazzino() (+7 more)

### Community 8 - "Community 8"
Cohesion: 0.27
Nodes (5): Keep existing scorta_minima for incoming Gescor rows; take SAP MinLevel otherwis, scorta_minima_on_conflict(), build_conflict_update_set(), Build ON CONFLICT SET, honoring mapping.conflict_set_overrides., ScortaMinimaOnConflictTestCase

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
Cohesion: 0.36
Nodes (3): True when SAP MinLevel must not overwrite enrichment-owned scorta_minima., should_preserve_scorta_minima(), PreserveScortaMinimaRuleTestCase

### Community 14 - "Community 14"
Cohesion: 0.40
Nodes (4): Run migrations in 'offline' mode.      This configures the context with just a U, Run migrations in 'online' mode.      In this scenario we need to create an Engi, run_migrations_offline(), run_migrations_online()

## Knowledge Gaps
- **11 isolated node(s):** `run.sh script`, `Flusso di funzionamento`, `Struttura del progetto`, `Installazione`, `Configurazione` (+6 more)
  These have ≤1 connection - possible missing edges or undocumented components.
- **9 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `DatabaseConfig` connect `Community 3` to `Community 0`, `Community 1`, `Community 4`, `Community 5`, `Community 6`, `Community 7`?**
  _High betweenness centrality (0.232) - this node is a cross-community bridge._
- **Why does `SyncEngine` connect `Community 1` to `Community 3`, `Community 4`, `Community 7`?**
  _High betweenness centrality (0.067) - this node is a cross-community bridge._
- **Why does `_align_order_reference()` connect `Community 9` to `Community 0`?**
  _High betweenness centrality (0.054) - this node is a cross-community bridge._
- **Are the 2 inferred relationships involving `SyncEngine` (e.g. with `SyncStateService` and `TestOrdiniAcquistoSync`) actually correct?**
  _`SyncEngine` has 2 INFERRED edges - model-reasoned connections that need verification._
- **What connects `Run migrations in 'offline' mode.      This configures the context with just a U`, `Run migrations in 'online' mode.      In this scenario we need to create an Engi`, `STM SAP Sync — servizio persistente con scheduler automatico.  Avvia un'API Fl` to the rest of the system?**
  _127 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `Community 0` be split into smaller, more focused modules?**
  _Cohesion score 0.07966457023060797 - nodes in this community are weakly interconnected._
- **Should `Community 1` be split into smaller, more focused modules?**
  _Cohesion score 0.08080808080808081 - nodes in this community are weakly interconnected._