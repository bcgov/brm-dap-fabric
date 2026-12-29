CREATE TABLE [ctl].[LoadGroup] (
    [LoadGroupId]   BIGINT         IDENTITY NOT NULL,
    [LoadGroupName] VARCHAR (200)  NOT NULL,
    [Description]   VARCHAR (1000) NULL,
    [IsEnabled]     BIT            NOT NULL
);


GO
