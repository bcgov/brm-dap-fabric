CREATE TABLE [ctl].[IngestionLogs] (
    [EventId]        VARCHAR (36)   NOT NULL,
    [RunId]          VARCHAR (36)   NOT NULL,
    [PipelineRunId]  VARCHAR (36)   NOT NULL,
    [DatasetId]      BIGINT         NOT NULL,
    [AttemptNumber]  INT            NOT NULL,
    [EventType]      VARCHAR (30)   NOT NULL,
    [EventTimeUtc]   DATETIME2 (6)  NOT NULL,
    [SourceType]     VARCHAR (30)   NULL,
    [SourceSystem]   VARCHAR (100)  NULL,
    [SourceSchema]   VARCHAR (128)  NULL,
    [SourceTable]    VARCHAR (128)  NULL,
    [TargetSchema]   VARCHAR (128)  NULL,
    [TargetTable]    VARCHAR (128)  NULL,
    [LoadType]       VARCHAR (30)   NULL,
    [LowerWatermark] DATETIME2 (6)  NULL,
    [UpperWatermark] DATETIME2 (6)  NULL,
    [RowsRead]       BIGINT         NULL,
    [RowsWritten]    BIGINT         NULL,
    [ErrorCode]      VARCHAR (200)  NULL,
    [ErrorMessage]   VARCHAR (4000) NULL,
    [BatchId]        VARCHAR (36)   NULL
);


GO