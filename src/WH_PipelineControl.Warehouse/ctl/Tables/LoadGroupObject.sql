CREATE TABLE [ctl].[LoadGroupObject] (
    [LoadGroupObjectId] BIGINT        IDENTITY NOT NULL,
    [LoadGroupId]       BIGINT        NOT NULL,
    [SourceObjectId]    BIGINT        NOT NULL,
    [TargetSchema]      VARCHAR (200) NOT NULL,
    [TargetTable]       VARCHAR (200) NOT NULL,
    [IsEnabled]         BIT           NOT NULL
);


GO
