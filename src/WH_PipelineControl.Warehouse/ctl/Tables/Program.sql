CREATE TABLE [ctl].[Program] (
    [ProgramId]   BIGINT         IDENTITY NOT NULL,
    [ProgramName] VARCHAR (200)  NOT NULL,
    [Description] VARCHAR (1000) NULL,
    [IsEnabled]   BIT            NOT NULL
);


GO