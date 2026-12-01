CREATE TABLE [ctl].[ProgramSourceObject] (
    [ProgramSourceObjectId] BIGINT        IDENTITY NOT NULL,
    [ProgramId]             BIGINT        NOT NULL,
    [SourceObjectId]        BIGINT        NOT NULL,
    [TargetSchema]          VARCHAR (200) NOT NULL,
    [TargetTable]           VARCHAR (200) NOT NULL,
    [IsEnabled]             BIT           NOT NULL
);


GO