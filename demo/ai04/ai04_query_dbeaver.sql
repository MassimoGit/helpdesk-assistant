-- Query SQL della lezione AI 4 (da eseguire in DBeaver)
SET search_path = helpdesk_ai, public;

-- 1. Catalogo indici della tabella ticket
SELECT indexname, indexdef
FROM pg_indexes
WHERE schemaname = 'helpdesk_ai' AND tablename = 'ticket'
ORDER BY indexname;

-- 2. Creazione indice B-Tree e confronto dimensioni
CREATE INDEX IF NOT EXISTS idx_ticket_priorita ON ticket (priorita);

SELECT pg_size_pretty(pg_relation_size('ticket')) AS tabella,
       pg_size_pretty(pg_relation_size('idx_ticket_stato')) AS indice_stato;

-- 3. Piani EXPLAIN a confronto (Seq Scan vs Index Scan)
EXPLAIN SELECT * FROM ticket WHERE priorita = 'critica';
EXPLAIN SELECT * FROM ticket WHERE id_ticket = 164;

-- 4. Verifica estensione pgvector e schema public
SELECT e.extname, e.extversion, n.nspname AS schema
FROM pg_extension e
JOIN pg_namespace n ON n.oid = e.extnamespace
WHERE e.extname = 'vector';

-- 5. Test in sola lettura del search_path
BEGIN READ ONLY;
SET LOCAL search_path = helpdesk_ai, public;
SELECT CAST('[1,2,3]' AS vector) <=> CAST('[1,2,4]' AS vector) AS distanza;
ROLLBACK;

-- 6. Colonna embedding su kb_articoli e controllo in information_schema
ALTER TABLE kb_articoli ADD COLUMN IF NOT EXISTS embedding vector(1024);

SELECT column_name, udt_name
FROM information_schema.columns
WHERE table_schema = 'helpdesk_ai' AND table_name = 'kb_articoli'
ORDER BY ordinal_position;

-- 7. Ricerca esatta con <=> usando una subquery su un articolo esistente
SELECT codice, titolo,
       embedding <=> (SELECT embedding FROM kb_articoli WHERE codice = 'KB-PWD-003') AS distanza
FROM kb_articoli
ORDER BY distanza
LIMIT 3;

-- 8. Indice HNSW su coseno, spazio occupato e piano EXPLAIN
CREATE INDEX IF NOT EXISTS idx_kb_articoli_embedding
    ON kb_articoli USING hnsw (embedding vector_cosine_ops);

SELECT pg_size_pretty(pg_relation_size('idx_kb_articoli_embedding')) AS indice_hnsw;

EXPLAIN SELECT codice FROM kb_articoli
ORDER BY embedding <=> (SELECT embedding FROM kb_articoli WHERE codice = 'KB-PWD-003')
LIMIT 3;

-- 9. Su tabelle grandi con WHERE molto selettivo (pgvector 0.8+):
-- SET hnsw.iterative_scan = relaxed_order;
