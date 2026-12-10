CREATE TABLE [ctl].[SourceConnection] (
    [SourceId]      BIGINT         IDENTITY NOT NULL,
    [SourceName]    VARCHAR (200)  NOT NULL,
    [SourceType]    VARCHAR (50)   NOT NULL,
    [ConnectionKey] VARCHAR (200)  NOT NULL,
    [DatabaseName]  VARCHAR (200)  NOT NULL,
    [Description]   VARCHAR (1000) NULL,
    [IsEnabled]     BIT            NOT NULL
);


GO