CREATE TABLE [ctl].[PL_Ingest_Config_Oracle_TEST] (
    [DatasetId]       BIGINT         IDENTITY NOT NULL,
    [SourceSystem]    VARCHAR (100)  NOT NULL,
    [SourceSchema]    VARCHAR (128)  NOT NULL,
    [SourceTable]     VARCHAR (128)  NOT NULL,
    [SourceQuery]     VARCHAR (8000) NULL,
    [TargetSchema]    VARCHAR (128)  NOT NULL,
    [TargetTable]     VARCHAR (128)  NOT NULL,
    [LoadType]        VARCHAR (30)   NOT NULL,
    [WatermarkColumn] VARCHAR (128)  NULL,
    [IsEnabled]       BIT            NOT NULL,
    [LoadOrder]       INT            NOT NULL
);


GO