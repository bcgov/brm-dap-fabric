CREATE TABLE [ctl].[ConnectionEnvironment] (
    [ConnectionKey]      VARCHAR (150) NOT NULL,
    [Environment]        VARCHAR (20)  NOT NULL,
    [FabricConnectionId] VARCHAR (100) NOT NULL,
    [IsEnabled]          BIT           NOT NULL
);


GO