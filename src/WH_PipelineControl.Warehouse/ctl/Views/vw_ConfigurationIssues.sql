-- One row per problem that would make a load group copy the wrong tables or
-- skip tables silently. An empty result means the configuration is usable.
-- Read by PL_Ingest_LoadGroup (blocks the load group) and NB_Register_Sources.
CREATE VIEW ctl.vw_ConfigurationIssues
AS

WITH EnabledMapping AS
(
    SELECT
        lg.LoadGroupId,
        lg.LoadGroupName,
        lgo.LoadGroupObjectId,
        lgo.SourceObjectId,
        lgo.TargetSchema,
        lgo.TargetTable
    FROM ctl.LoadGroup lg
    INNER JOIN ctl.LoadGroupObject lgo ON lgo.LoadGroupId = lg.LoadGroupId
    WHERE lg.IsEnabled = 1
      AND lgo.IsEnabled = 1
),

-- Mappings that will be copied: the source table and connection are enabled too.
ActiveMapping AS
(
    SELECT
        em.LoadGroupId,
        em.LoadGroupName,
        em.LoadGroupObjectId,
        em.TargetSchema,
        em.TargetTable,
        so.SourceSchema,
        so.SourceTable,
        sc.SourceName,
        sc.SourceType,
        sc.ConnectionKey
    FROM EnabledMapping em
    INNER JOIN ctl.SourceObject so ON so.SourceObjectId = em.SourceObjectId
    INNER JOIN ctl.SourceConnection sc ON sc.SourceId = so.SourceId
    WHERE so.IsEnabled = 1
      AND sc.IsEnabled = 1
),

DuplicateTarget AS
(
    SELECT
        UPPER(TargetSchema) AS TargetSchemaKey,
        UPPER(TargetTable) AS TargetTableKey
    FROM ActiveMapping
    GROUP BY
        UPPER(TargetSchema),
        UPPER(TargetTable)
    HAVING COUNT(*) > 1
)

SELECT
    lg.LoadGroupId,
    'EMPTY_LOAD_GROUP' AS IssueType,
    CONCAT('Load group ', lg.LoadGroupName, ' is enabled but has no enabled tables') AS Detail
FROM ctl.LoadGroup lg
LEFT JOIN EnabledMapping em ON em.LoadGroupId = lg.LoadGroupId
WHERE lg.IsEnabled = 1
  AND em.LoadGroupObjectId IS NULL

UNION ALL

SELECT
    em.LoadGroupId,
    'MISSING_REFERENCE' AS IssueType,
    CONCAT('LoadGroupObjectId ', em.LoadGroupObjectId, ' points to a source table or connection that does not exist') AS Detail
FROM EnabledMapping em
LEFT JOIN ctl.SourceObject so ON so.SourceObjectId = em.SourceObjectId
LEFT JOIN ctl.SourceConnection sc ON sc.SourceId = so.SourceId
WHERE sc.SourceId IS NULL

UNION ALL

SELECT
    am.LoadGroupId,
    'MISSING_CONNECTION_KEY' AS IssueType,
    CONCAT('Source ', am.SourceName, ' has no ConnectionKey, needed by ', am.SourceSchema, '.', am.SourceTable) AS Detail
FROM ActiveMapping am
WHERE am.ConnectionKey IS NULL
   OR am.ConnectionKey = ''

UNION ALL

SELECT
    am.LoadGroupId,
    'UNSUPPORTED_SOURCE_TYPE' AS IssueType,
    CONCAT('Source ', am.SourceName, ' has unsupported SourceType ', am.SourceType) AS Detail
FROM ActiveMapping am
WHERE UPPER(am.SourceType) NOT IN ('ORACLE', 'POSTGRESQL')

UNION ALL

SELECT
    am.LoadGroupId,
    'DUPLICATE_TARGET' AS IssueType,
    CONCAT('More than one enabled table writes to ', am.TargetSchema, '.', am.TargetTable) AS Detail
FROM ActiveMapping am
INNER JOIN DuplicateTarget dt
    ON dt.TargetSchemaKey = UPPER(am.TargetSchema)
   AND dt.TargetTableKey = UPPER(am.TargetTable)

UNION ALL

-- ctl.IngestionLogs columns are shorter than the configuration columns, so
-- longer values would make the start-of-copy log insert fail.
SELECT
    am.LoadGroupId,
    'NAME_TOO_LONG' AS IssueType,
    CONCAT('LoadGroupObjectId ', am.LoadGroupObjectId, ' has a source name over 100 characters, or a schema or table name over 128') AS Detail
FROM ActiveMapping am
WHERE LEN(am.SourceName) > 100
   OR LEN(am.SourceSchema) > 128
   OR LEN(am.SourceTable) > 128
   OR LEN(am.TargetSchema) > 128
   OR LEN(am.TargetTable) > 128;

GO
