CREATE PROCEDURE ctl.PL_Ingest_Run_Start
    @PipelineRunId  VARCHAR(36),
    @DatasetId      BIGINT,
    @AttemptNumber  INT,

    @SourceType     VARCHAR(30),
    @SourceSystem   VARCHAR(100),

    @SourceSchema   VARCHAR(128),
    @SourceTable    VARCHAR(128),

    @TargetSchema   VARCHAR(128),
    @TargetTable    VARCHAR(128),

    @LoadType       VARCHAR(30)
AS
BEGIN

    DECLARE @RunId VARCHAR(36);

    SET @RunId = CONVERT(VARCHAR(36), NEWID());

    INSERT INTO ctl.PL_Ingest_Run
    (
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
        Status
    )
    VALUES
    (
        @RunId,
        @PipelineRunId,
        @DatasetId,
        @AttemptNumber,

        @SourceType,
        @SourceSystem,

        @SourceSchema,
        @SourceTable,

        @TargetSchema,
        @TargetTable,

        @LoadType,

        SYSUTCDATETIME(),
        'RUNNING'
    );

    SELECT @RunId AS RunId;

END;

GO