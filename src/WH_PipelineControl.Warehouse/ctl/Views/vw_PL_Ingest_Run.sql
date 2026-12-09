CREATE VIEW ctl.vw_PL_Ingest_Run
AS

WITH AggregatedEvents AS
(
    SELECT
        RunId,
        PipelineRunId,
        DatasetId,
        AttemptNumber,

        MIN
        (
            CASE
                WHEN EventType = 'STARTED'
                THEN EventTimeUtc
            END
        ) AS StartTimeUtc,

        MAX
        (
            CASE
                WHEN EventType IN ('SUCCEEDED', 'FAILED')
                THEN EventTimeUtc
            END
        ) AS EndTimeUtc,

        MAX
        (
            CASE
                WHEN EventType = 'STARTED'
                THEN SourceType
            END
        ) AS SourceType,

        MAX
        (
            CASE
                WHEN EventType = 'STARTED'
                THEN SourceSystem
            END
        ) AS SourceSystem,

        MAX
        (
            CASE
                WHEN EventType = 'STARTED'
                THEN SourceSchema
            END
        ) AS SourceSchema,

        MAX
        (
            CASE
                WHEN EventType = 'STARTED'
                THEN SourceTable
            END
        ) AS SourceTable,

        MAX
        (
            CASE
                WHEN EventType = 'STARTED'
                THEN TargetSchema
            END
        ) AS TargetSchema,

        MAX
        (
            CASE
                WHEN EventType = 'STARTED'
                THEN TargetTable
            END
        ) AS TargetTable,

        MAX
        (
            CASE
                WHEN EventType = 'STARTED'
                THEN LoadType
            END
        ) AS LoadType,

        MAX
        (
            CASE
                WHEN EventType = 'SUCCEEDED'
                THEN RowsRead
            END
        ) AS RowsRead,

        MAX
        (
            CASE
                WHEN EventType = 'SUCCEEDED'
                THEN RowsWritten
            END
        ) AS RowsWritten,

        MAX
        (
            CASE
                WHEN EventType = 'FAILED'
                THEN ErrorCode
            END
        ) AS ErrorCode,

        MAX
        (
            CASE
                WHEN EventType = 'FAILED'
                THEN ErrorMessage
            END
        ) AS ErrorMessage,

        MAX
        (
            CASE
                WHEN EventType = 'SUCCEEDED'
                THEN 1
                ELSE 0
            END
        ) AS HasSucceeded,

        MAX
        (
            CASE
                WHEN EventType = 'FAILED'
                THEN 1
                ELSE 0
            END
        ) AS HasFailed

    FROM ctl.PL_Ingest_Logs

    GROUP BY
        RunId,
        PipelineRunId,
        DatasetId,
        AttemptNumber
)

SELECT
    RunId,
    PipelineRunId,
    DatasetId,
    AttemptNumber,

    SourceType,
    SourceSystem,
    SourceSchema,
    SourceTable,

    TargetSchema,
    TargetTable,

    LoadType,

    StartTimeUtc,
    EndTimeUtc,

    DATEDIFF(SECOND, StartTimeUtc, EndTimeUtc)
        AS DurationSeconds,

    CASE
        WHEN HasSucceeded = 1 THEN 'SUCCEEDED'
        WHEN HasFailed = 1 THEN 'FAILED'
        ELSE 'RUNNING'
    END AS Status,

    RowsRead,
    RowsWritten,

    ErrorCode,
    ErrorMessage

FROM AggregatedEvents;

GO