# Fabric notebook source

# METADATA ********************

# META {
# META   "kernel_info": {
# META     "name": "jupyter",
# META     "jupyter_kernel_name": "python3.11"
# META   },
# META   "dependencies": {}
# META }

# MARKDOWN ********************

# # Register sources
#
# Adds or updates source connections, source tables and load groups in `WH_PipelineControl`. You list tables by name; IDs are looked up for you.
#
# 1. Edit **Configuration** below.
# 2. Run all cells with `APPLY = False`. This checks the configuration and changes nothing.
# 3. Set `APPLY = True` and run again.
# 4. Set it back to `False` and commit the notebook, so Git keeps the history of your configuration.
#
# Rerunning is safe: existing rows are updated, not duplicated. Removing a table from the list does **not** stop it loading. Set `is_enabled` to `False` instead.
#
# A new `connection_key` must first be added to `ConnectionMap` in `VL_Ingestion_Platform`.

# CELL ********************

APPLY = False

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "jupyter_python"
# META }

# MARKDOWN ********************

# ## Configuration
#
# Example:
#
# ```python
# LOAD_GROUPS = {"Daily claims": "Claims tables, loaded daily"}
#
# SOURCES = {
#     "Claims": {
#         "source_type": "POSTGRESQL",
#         "database_name": "claims",
#         "connection_key": "CONN_OPENSHIFT_CLAIMS",
#     },
# }
#
# TABLES = [
#     {
#         "load_group": "Daily claims",
#         "source": "Claims",
#         "source_schema": "public",
#         "source_table": "claim",
#         "target_schema": "claims",
#         "target_table": "claim",
#     },
# ]
# ```
#
# Optional for a source: `description`. Optional for a table: `source_query`, `load_type` (default `FULL`), `watermark_column`, `is_enabled` (default `True`).

# CELL ********************

# Load group name -> description
LOAD_GROUPS = {}

# Source name -> connection details
SOURCES = {}

# One entry per source table and load group
TABLES = []

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "jupyter_python"
# META }

# MARKDOWN ********************

# ## Check the configuration

# CELL ********************

SUPPORTED_TYPES = {"ORACLE", "POSTGRESQL"}
SOURCE_REQUIRED = {"source_type", "database_name", "connection_key"}
SOURCE_OPTIONAL = {"description"}
TABLE_REQUIRED = {
    "load_group", "source", "source_schema", "source_table", "target_schema", "target_table",
}
TABLE_OPTIONAL = {"source_query", "load_type", "watermark_column", "is_enabled"}

# Lengths allowed by both the configuration tables and ctl.IngestionLogs
MAX_LENGTHS = {
    "source_schema": 128, "source_table": 128, "target_schema": 128, "target_table": 128,
    "load_type": 30, "watermark_column": 200, "source_query": 8000,
}


def check_keys(label, entry, required, optional):
    errors = [f"{label}: missing {key}" for key in sorted(required) if not entry.get(key)]
    errors += [f"{label}: unknown setting {key}" for key in sorted(set(entry) - required - optional)]
    return errors


def validate(load_groups, sources, tables, connection_map):
    """Return (errors, warnings) for the configuration."""
    errors, warnings = [], []

    for name in load_groups:
        if len(name) > 200:
            errors.append(f"Load group {name}: name is over 200 characters")

    for name, source in sources.items():
        label = f"Source {name}"
        errors += check_keys(label, source, SOURCE_REQUIRED, SOURCE_OPTIONAL)
        if len(name) > 100:
            errors.append(f"{label}: name is over 100 characters")
        if source.get("source_type") and source["source_type"].upper() not in SUPPORTED_TYPES:
            errors.append(f"{label}: unsupported source_type {source['source_type']}")
        if source.get("connection_key") and source["connection_key"] not in connection_map:
            errors.append(f"{label}: connection_key {source['connection_key']} is not in ConnectionMap")

    mappings, targets = set(), set()
    for number, table in enumerate(tables, start=1):
        label = f"Table {number} ({table.get('source_schema')}.{table.get('source_table')})"
        errors += check_keys(label, table, TABLE_REQUIRED, TABLE_OPTIONAL)
        if table.get("load_group") and table["load_group"] not in load_groups:
            errors.append(f"{label}: load_group {table['load_group']} is not in LOAD_GROUPS")
        if table.get("source") and table["source"] not in sources:
            errors.append(f"{label}: source {table['source']} is not in SOURCES")
        for key, limit in MAX_LENGTHS.items():
            if len(table.get(key) or "") > limit:
                errors.append(f"{label}: {key} is over {limit} characters")
        if not isinstance(table.get("is_enabled", True), bool):
            errors.append(f"{label}: is_enabled must be True or False")

        mapping = tuple(table.get(k) for k in ("load_group", "source", "source_schema", "source_table"))
        if mapping in mappings:
            errors.append(f"{label}: listed more than once in load group {table.get('load_group')}")
        mappings.add(mapping)

        if table.get("is_enabled", True):
            target = tuple((table.get(k) or "").upper() for k in ("target_schema", "target_table"))
            if target in targets:
                errors.append(f"{label}: another table already uses this target")
            targets.add(target)

        if (table.get("load_type") or "FULL").upper() != "FULL":
            warnings.append(f"{label}: load_type {table['load_type']} is recorded, but pipelines always do a full load")

    return errors, warnings


def procedure_parameters(table, load_groups, sources):
    """Build the parameters of ctl.RegisterSourceObject for one table."""
    source = sources[table["source"]]
    return {
        "LoadGroupName": table["load_group"],
        "LoadGroupDescription": load_groups[table["load_group"]] or None,
        "SourceName": table["source"],
        "SourceType": source["source_type"].upper(),
        "DatabaseName": source["database_name"],
        "SourceDescription": source.get("description"),
        "ConnectionKey": source["connection_key"],
        "SourceSchema": table["source_schema"],
        "SourceTable": table["source_table"],
        "SourceQuery": table.get("source_query"),
        "LoadType": (table.get("load_type") or "FULL").upper(),
        "WatermarkColumn": table.get("watermark_column"),
        "TargetSchema": table["target_schema"],
        "TargetTable": table["target_table"],
        "IsEnabled": table.get("is_enabled", True),
    }

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "jupyter_python"
# META }

# CELL ********************

import json

library = notebookutils.variableLibrary.getLibrary("VL_Ingestion_Platform")
environment = library.Environment
connection_map = json.loads(library.ConnectionMap)
server = library.ControlWarehouseSqlEndpoint

errors, warnings = validate(LOAD_GROUPS, SOURCES, TABLES, connection_map)

print(f"Environment: {environment}")
print(f"Tables listed: {len(TABLES)}")
for message in warnings:
    print("WARNING", message)
for message in errors:
    print("ERROR", message)
if errors:
    raise ValueError(f"{len(errors)} configuration error(s). Nothing was changed.")
print("Configuration is valid.")

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "jupyter_python"
# META }

# MARKDOWN ********************

# ## Apply and review
#
# With `APPLY = False` this only lists problems already in the warehouse.

# CELL ********************

import struct

import pyodbc

SQL_COPT_SS_ACCESS_TOKEN = 1256


def connect(server, database):
    token = notebookutils.credentials.getToken("https://database.windows.net/").encode("utf-16-le")
    return pyodbc.connect(
        f"Driver={{ODBC Driver 18 for SQL Server}};Server={server};Database={database};Encrypt=yes;",
        attrs_before={SQL_COPT_SS_ACCESS_TOKEN: struct.pack(f"<I{len(token)}s", len(token), token)},
        autocommit=True,
    )


def register(cursor, parameters):
    assignments = ", ".join(f"@{name} = ?" for name in parameters)
    cursor.execute(f"EXEC ctl.RegisterSourceObject {assignments};", list(parameters.values()))


connection = connect(server, "WH_PipelineControl")
try:
    cursor = connection.cursor()
    failures = []

    if APPLY:
        for table in TABLES:
            name = f"{table['source']}.{table['source_schema']}.{table['source_table']}"
            try:
                register(cursor, procedure_parameters(table, LOAD_GROUPS, SOURCES))
                print("Registered", name)
            except pyodbc.Error as error:
                failures.append(name)
                print("FAILED", name, error)
    else:
        print("APPLY is False. No rows were changed.")

    issues = cursor.execute(
        "SELECT LoadGroupId, IssueType, Detail FROM ctl.vw_ConfigurationIssues ORDER BY LoadGroupId, IssueType;"
    ).fetchall()
    print(f"Configuration issues in the warehouse: {len(issues)}")
    for issue in issues:
        print(f"  Load group {issue.LoadGroupId}: {issue.IssueType}. {issue.Detail}")
finally:
    connection.close()

if failures:
    raise RuntimeError(f"{len(failures)} table(s) could not be registered. The others were saved.")

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "jupyter_python"
# META }
