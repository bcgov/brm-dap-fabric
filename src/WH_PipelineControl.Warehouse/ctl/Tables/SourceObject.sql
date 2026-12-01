CREATE TABLE [ctl].[SourceObject] (
    [SourceObjectId]  BIGINT         IDENTITY NOT NULL,
    [SourceId]        BIGINT         NOT NULL,
    [SourceSchema]    VARCHAR (200)  NOT NULL,
    [SourceTable]     VARCHAR (200)  NOT NULL,
    [SourceQuery]     VARCHAR (8000) NULL,
    [LoadType]        VARCHAR (30)   NOT NULL,
    [WatermarkColumn] VARCHAR (200)  NULL,
    [IsEnabled]       BIT            NOT NULL
);


GO