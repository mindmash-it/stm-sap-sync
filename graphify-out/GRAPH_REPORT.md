# Graph Report - STM_SAP_Sync  (2026-07-21)

## Corpus Check
- 68 files · ~12,996 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 353 nodes · 619 edges · 37 communities (22 shown, 15 thin omitted)
- Extraction: 100% EXTRACTED · 0% INFERRED · 0% AMBIGUOUS · INFERRED: 2 edges (avg confidence: 0.5)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `b3eacffe`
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
- [[_COMMUNITY_Community 29|Community 29]]
- [[_COMMUNITY_Community 30|Community 30]]
- [[_COMMUNITY_Community 31|Community 31]]
- [[_COMMUNITY_Community 32|Community 32]]
- [[_COMMUNITY_Community 33|Community 33]]
- [[_COMMUNITY_Community 34|Community 34]]
- [[_COMMUNITY_Community 35|Community 35]]
- [[_COMMUNITY_Community 36|Community 36]]

## God Nodes (most connected - your core abstractions)
1. `DatabaseConfig` - 30 edges
2. `SyncEngine` - 19 edges
3. `TableMapping` - 15 edges
4. `safe_float()` - 13 edges
5. `SyncStrategy` - 12 edges
6. `_post_sync_articoli()` - 11 edges
7. `safe_string()` - 11 edges
8. `STM SAP Sync` - 11 edges
9. `_build_mssql_url_from_fields()` - 10 edges
10. `pezzi_da_confezioni()` - 10 edges

## Surprising Connections (you probably didn't know these)
- `TestOrdiniAcquistoSync` --uses--> `SyncEngine`  [INFERRED]
  tests/test_ordini_acquisto.py → src/sync/engine.py
- `sync_single_table()` --calls--> `SyncEngine`  [EXTRACTED]
  main.py → src/sync/engine.py
- `sync_single_table()` --calls--> `log_performance()`  [EXTRACTED]
  main.py → src/utils/logger.py
- `main()` --calls--> `DatabaseConfig`  [EXTRACTED]
  scripts/debug_art_equivalente.py → src/config/database.py
- `main()` --calls--> `DatabaseConfig`  [EXTRACTED]
  scripts/test_external_db.py → src/config/database.py

## Import Cycles
- None detected.

## Communities (37 total, 15 thin omitted)

### Community 0 - "Community 0"
Cohesion: 0.08
Nodes (41): Any, date, datetime, Enum, _post_transform_articoli(), art_equivalente ha FK verso sap.anagrafica_articoli.id.     Se U_SFT_SUBCAT non, Deriva priorita da U_Aggiuntiva (campo critico): null -> ORDINARIO, PRIORITA% ->, _sanitize_art_equivalente() (+33 more)

### Community 1 - "Community 1"
Cohesion: 0.21
Nodes (10): Exception, get_mapping(), Ottieni un mapping per nome tabella con gestione errori, Svuota completamente una tabella PostgreSQL, Processa le righe dalla query SAP, Sincronizza una tabella specifica usando il mapping, log_database_error(), log_performance() (+2 more)

### Community 2 - "Community 2"
Cohesion: 0.10
Nodes (17): Base, Modello per anagrafica articoli SAP, SAP_AnagraficheArticoli, Modello per anagrafica business partner SAP, SAP_AnagraficheBusinessPartner, Modello per catalogo business partner SAP, SAP_CatalogoBusinessPartner, Righe entrata merci da ricevimento acquisto SAP (PDN1). (+9 more)

### Community 3 - "Community 3"
Cohesion: 0.14
Nodes (23): DatabaseConfig, Gestione configurazione e connessioni database, _cleanup_orphan_entrata_merci_lines(), _cleanup_orphan_order_headers(), _get_scheduler_base_url(), _get_sync_interval(), STM SAP Sync — servizio persistente con scheduler automatico.  Avvia un'API Fl, Sincronizza una singola tabella — funzione per threading. (+15 more)

### Community 4 - "Community 4"
Cohesion: 0.12
Nodes (17): _build_connection_string(), health(), Mini Flask API for STM_SAP_Sync. Exposes endpoints to test the SAP MSSQL connec, Testa la connessione al database SAP MSSQL.     ---     tags:       - Conness, Health check del servizio SAP Sync.     ---     tags:       - Sistema     su, Avvia una sincronizzazione completa SAP → PostgreSQL.     ---     tags:, Stato corrente della sincronizzazione e risultato dell'ultima esecuzione.     -, Richiede il ricaricamento della configurazione dal database PostgreSQL.     --- (+9 more)

### Community 5 - "Community 5"
Cohesion: 0.16
Nodes (14): _build_mssql_url_from_fields(), _build_sap_url_from_fields(), _decrypt(), _encode_mssql_server(), _is_freetds_driver(), _load_mssql_url_from_env(), _load_sap_url_from_postgres(), Costruisce l'URL MSSQL da variabili d'ambiente con prefisso (es. DEPOSYTA, MODUL (+6 more)

### Community 6 - "Community 6"
Cohesion: 0.12
Nodes (15): _cleanup_obsolete_articoli(), _load_sap_item_codes(), _post_sync_articoli(), _pre_sync_articoli(), Rimuove da PostgreSQL gli articoli non più validi in SAP (validFor != 'Y'), Callback post-sync: associazioni macchina + bootstrap magazzino + stock DEPOSYTA, Per ogni articolo nei raw SAP rows, aggiorna sap.assoc_articoli_macchina     sp, Carica tutti gli ItemCode SAP validi (una query per sync). (+7 more)

### Community 7 - "Community 7"
Cohesion: 0.14
Nodes (12): Session, enrich_modula_stock(), _load_modula_by_description(), Arricchisce articoli MODULA con giacenze e scorta minima da MODULA (SYSTOREDB)., Aggiorna scorta_minima e magazzino per gli articoli con categoria MODULA     le, Mappa descrizione SAP (ItemName) -> lista id articolo MODULA., _update_modula_magazzino(), Ottieni l'ultimo timestamp di sincronizzazione per una tabella (+4 more)

### Community 8 - "Community 8"
Cohesion: 0.20
Nodes (14): Logger, main(), ColoredFormatter, log_sync_stats(), Configura un logger con le impostazioni standard, Configura il logger principale dell'applicazione, Configura un logger specifico per gli errori, Configura un logger specifico per la sincronizzazione di una tabella (+6 more)

### Community 9 - "Community 9"
Cohesion: 0.18
Nodes (4): _align_order_reference(), Evita FK violation: ordini non sincronizzati restano senza riferimento., EntrataMerciLinesMappingTestCase, EntrataMerciMappingTestCase

### Community 10 - "Community 10"
Cohesion: 0.15
Nodes (12): Aggiungere una nuova tabella, API Flask, Architettura, Avvio, Configurazione, Docker, Flusso di funzionamento, Installazione (+4 more)

### Community 11 - "Community 11"
Cohesion: 0.18
Nodes (9): Esegue arricchimento DEPOSYTA e mostra statistiche., enrich_deposita_stock(), normalizza_qta_confezione(), pezzi_da_confezioni(), Arricchisce articoli DEPOSITA con giacenze e scorta minima da DEPOSYTA (DBDATA)., Restituisce QtaConfezione DEPOSYTA; default 1 se assente o non valida., Converte quantità in confezioni in pezzi usando QtaConfezione., Aggiorna scorta_minima e magazzino per gli articoli con categoria DEPOSITA     l (+1 more)

### Community 12 - "Community 12"
Cohesion: 0.18
Nodes (9): Execute a full sync in a background thread, loading fresh credentials from DB., _run_sync_background(), Engine principale per la sincronizzazione dati SAP, Costruisce la query di sincronizzazione, Identificativo leggibile di una riga per i log., Esegue un batch; se fallisce, riprova riga per riga skippando quelle in errore., Esegue insert semplice di un batch di record (per truncate_insert), Esegue upsert di un batch di record (per strategia normale) (+1 more)

### Community 13 - "Community 13"
Cohesion: 0.20
Nodes (6): Ottieni dimensione batch da env o default, Ottieni numero massimo retry da env o default, Assicura che la directory dei log esista, Configurazioni generali dell'applicazione, Settings, Path

### Community 14 - "Community 14"
Cohesion: 0.40
Nodes (4): Run migrations in 'offline' mode.      This configures the context with just a U, Run migrations in 'online' mode.      In this scenario we need to create an Engi, run_migrations_offline(), run_migrations_online()

### Community 29 - "Community 29"
Cohesion: 0.28
Nodes (4): bootstrap_magazzino_from_sap(), Crea/aggiorna righe magazzino da sap.anagrafica_articoli nel ciclo SAP Sync.  Lo, Inserisce righe magazzino (quantita=0) per tutti gli articoli SAP.     Su confli, MagazzinoBootstrapTestCase

### Community 30 - "Community 30"
Cohesion: 0.67
Nodes (3): main(), _probe(), Test rapido connessioni DEPOSYTA e MODULA.

## Knowledge Gaps
- **11 isolated node(s):** `run.sh script`, `Flusso di funzionamento`, `Struttura del progetto`, `Installazione`, `Configurazione` (+6 more)
  These have ≤1 connection - possible missing edges or undocumented components.
- **15 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `DatabaseConfig` connect `Community 3` to `Community 32`, `Community 33`, `Community 34`, `Community 35`, `Community 4`, `Community 5`, `Community 0`, `Community 6`, `Community 8`, `Community 7`, `Community 11`, `Community 12`, `Community 13`, `Community 30`?**
  _High betweenness centrality (0.234) - this node is a cross-community bridge._
- **Why does `SyncEngine` connect `Community 12` to `Community 1`, `Community 3`, `Community 4`, `Community 7`, `Community 8`, `Community 31`?**
  _High betweenness centrality (0.074) - this node is a cross-community bridge._
- **Why does `_align_order_reference()` connect `Community 9` to `Community 0`?**
  _High betweenness centrality (0.058) - this node is a cross-community bridge._
- **Are the 2 inferred relationships involving `SyncEngine` (e.g. with `SyncStateService` and `TestOrdiniAcquistoSync`) actually correct?**
  _`SyncEngine` has 2 INFERRED edges - model-reasoned connections that need verification._
- **What connects `Run migrations in 'offline' mode.      This configures the context with just a U`, `Run migrations in 'online' mode.      In this scenario we need to create an Engi`, `STM SAP Sync — servizio persistente con scheduler automatico.  Avvia un'API Fl` to the rest of the system?**
  _122 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `Community 0` be split into smaller, more focused modules?**
  _Cohesion score 0.08045977011494253 - nodes in this community are weakly interconnected._
- **Should `Community 2` be split into smaller, more focused modules?**
  _Cohesion score 0.0957983193277311 - nodes in this community are weakly interconnected._