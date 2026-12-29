-- Registers one source table for one load group, looking up every ID by name.
-- Missing parents are created. Existing rows are updated, so it is safe to rerun.
--
-- Identified by:
--   load group        LoadGroupName
--   source connection SourceName
--   source table      source connection + SourceSchema + SourceTable
--   mapping           load group + source table
--
-- @IsEnabled applies to the mapping. Parents are created enabled, and the
-- IsEnabled value of an existing parent is never changed.
CREATE PROCEDURE ctl.RegisterSourceObject
    @LoadGroupName          VARCHAR(200),
    @LoadGroupDescription   VARCHAR(1000),

    @SourceName             VARCHAR(200),
    @SourceType             VARCHAR(50),
    @DatabaseName           VARCHAR(200),
    @SourceDescription      VARCHAR(1000),
    @ConnectionKey          VARCHAR(150),

    @SourceSchema           VARCHAR(200),
    @SourceTable            VARCHAR(200),
    @SourceQuery            VARCHAR(8000),
    @LoadType               VARCHAR(30),
    @WatermarkColumn        VARCHAR(200),

    @TargetSchema           VARCHAR(200),
    @TargetTable            VARCHAR(200),
    @IsEnabled              BIT
AS
BEGIN

    SET NOCOUNT ON;

    DECLARE @LoadGroupId       BIGINT;
    DECLARE @SourceId          BIGINT;
    DECLARE @SourceObjectId    BIGINT;
    DECLARE @LoadGroupObjectId BIGINT;

    -- The tables have no unique constraints, so stop if a name is ambiguous.
    IF (SELECT COUNT(*) FROM ctl.LoadGroup WHERE LoadGroupName = @LoadGroupName) > 1
        THROW 50001, 'More than one load group has this LoadGroupName.', 1;

    IF (SELECT COUNT(*) FROM ctl.SourceConnection WHERE SourceName = @SourceName) > 1
        THROW 50002, 'More than one source connection has this SourceName.', 1;

    SELECT @LoadGroupId = LoadGroupId FROM ctl.LoadGroup WHERE LoadGroupName = @LoadGroupName;
    SELECT @SourceId = SourceId FROM ctl.SourceConnection WHERE SourceName = @SourceName;

    IF (SELECT COUNT(*) FROM ctl.SourceObject
        WHERE SourceId = @SourceId AND SourceSchema = @SourceSchema AND SourceTable = @SourceTable) > 1
        THROW 50003, 'This source table is registered more than once.', 1;

    SELECT @SourceObjectId = SourceObjectId
    FROM ctl.SourceObject
    WHERE SourceId = @SourceId AND SourceSchema = @SourceSchema AND SourceTable = @SourceTable;

    IF (SELECT COUNT(*) FROM ctl.LoadGroupObject
        WHERE LoadGroupId = @LoadGroupId AND SourceObjectId = @SourceObjectId) > 1
        THROW 50004, 'This source table is mapped to the load group more than once.', 1;

    SELECT @LoadGroupObjectId = LoadGroupObjectId
    FROM ctl.LoadGroupObject
    WHERE LoadGroupId = @LoadGroupId AND SourceObjectId = @SourceObjectId;

    IF @IsEnabled = 1 AND EXISTS
    (
        SELECT 1
        FROM ctl.LoadGroupObject
        WHERE IsEnabled = 1
          AND UPPER(TargetSchema) = UPPER(@TargetSchema)
          AND UPPER(TargetTable) = UPPER(@TargetTable)
          AND LoadGroupObjectId <> COALESCE(@LoadGroupObjectId, -1)
    )
        THROW 50005, 'Another enabled table already writes to this target.', 1;

    BEGIN TRY

        BEGIN TRANSACTION;

        IF @LoadGroupId IS NULL
        BEGIN
            INSERT INTO ctl.LoadGroup (LoadGroupName, Description, IsEnabled)
            VALUES (@LoadGroupName, @LoadGroupDescription, 1);

            SELECT @LoadGroupId = LoadGroupId FROM ctl.LoadGroup WHERE LoadGroupName = @LoadGroupName;
        END
        ELSE
            UPDATE ctl.LoadGroup
            SET Description = COALESCE(@LoadGroupDescription, Description)
            WHERE LoadGroupId = @LoadGroupId;

        IF @SourceId IS NULL
        BEGIN
            INSERT INTO ctl.SourceConnection (SourceName, SourceType, DatabaseName, Description, IsEnabled, ConnectionKey)
            VALUES (@SourceName, @SourceType, @DatabaseName, @SourceDescription, 1, @ConnectionKey);

            SELECT @SourceId = SourceId FROM ctl.SourceConnection WHERE SourceName = @SourceName;
        END
        ELSE
            UPDATE ctl.SourceConnection
            SET SourceType    = @SourceType,
                DatabaseName  = @DatabaseName,
                Description   = COALESCE(@SourceDescription, Description),
                ConnectionKey = @ConnectionKey
            WHERE SourceId = @SourceId;

        IF @SourceObjectId IS NULL
        BEGIN
            INSERT INTO ctl.SourceObject (SourceId, SourceSchema, SourceTable, SourceQuery, LoadType, WatermarkColumn, IsEnabled)
            VALUES (@SourceId, @SourceSchema, @SourceTable, @SourceQuery, @LoadType, @WatermarkColumn, 1);

            SELECT @SourceObjectId = SourceObjectId
            FROM ctl.SourceObject
            WHERE SourceId = @SourceId AND SourceSchema = @SourceSchema AND SourceTable = @SourceTable;
        END
        ELSE
            UPDATE ctl.SourceObject
            SET SourceQuery     = @SourceQuery,
                LoadType        = @LoadType,
                WatermarkColumn = @WatermarkColumn
            WHERE SourceObjectId = @SourceObjectId;

        IF @LoadGroupObjectId IS NULL
            INSERT INTO ctl.LoadGroupObject (LoadGroupId, SourceObjectId, TargetSchema, TargetTable, IsEnabled)
            VALUES (@LoadGroupId, @SourceObjectId, @TargetSchema, @TargetTable, @IsEnabled);
        ELSE
            UPDATE ctl.LoadGroupObject
            SET TargetSchema = @TargetSchema,
                TargetTable  = @TargetTable,
                IsEnabled    = @IsEnabled
            WHERE LoadGroupObjectId = @LoadGroupObjectId;

        COMMIT TRANSACTION;

    END TRY
    BEGIN CATCH

        IF @@TRANCOUNT > 0
            ROLLBACK TRANSACTION;

        THROW;

    END CATCH;

END;

GO
