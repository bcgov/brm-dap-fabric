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
# Adds or updates source connections, source tables and load groups in `WH_PipelineControl`. You list tables by name; IDs are looked up for you.
# 
# 1. Add the connection ID to `ConnectionMap` in `VL_Ingestion_Platform`, if its key is not there yet.
# 2. Add the load group, the source and its tables under **Configuration**. Put a small table first in each list.
# 3. Run all cells with `APPLY = False`. This checks the configuration and changes nothing.
# 4. Set `APPLY = True`, keep `FIRST_TABLE_ONLY = True`, and run again. Then run `PL_Ingest_LoadGroup` with the load group ID printed at the end.
# 5. If that table loads, set `FIRST_TABLE_ONLY = False` and run again to register the rest.
# 6. Set both switches back and commit the notebook, so Git keeps the history of your configuration.
# 
# Rerunning is safe: existing rows are updated, not duplicated. Removing a table from the list does **not** stop it loading. List it in `disabled_tables` instead.

# CELL ********************

# True saves the configuration to the warehouse
APPLY = False

# True registers only the first table of each entry in TABLE_SETS, to test a connection
FIRST_TABLE_ONLY = True

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "jupyter_python"
# META }

# MARKDOWN ********************

# ## Configuration
# `TABLE_SETS` has one entry per source schema. Each table is copied in full to a Bronze table of the same name.
# 
# Use `TABLES` only for a table that needs its own settings. Required: `load_group`, `source`, `source_schema`, `source_table`, `target_schema`, `target_table`. Optional: `source_query`, `load_type` (default `FULL`), `watermark_column`, `is_enabled` (default `True`).

# CELL ********************

# Load group name -> description
LOAD_GROUPS = {
    "CCS": "Claims Calculator tables",
    "CUWS": "Underwriting tables",
}

# Source name -> connection details
SOURCES = {
    "CCS": {
        "source_type": "POSTGRESQL",
        "database_name": "pitccdlvr",
        "connection_key": "CONN_OPENSHIFT_CLAIMS",
    },
    "CUWS": {
        "source_type": "POSTGRESQL",
        "database_name": "pituwdlvr",
        "connection_key": "CONN_OPENSHIFT_UNDERWRITING",
    },
}

# One entry per source schema. Optional: disabled_tables, a list of tables to register but not load
TABLE_SETS = [
    {
        "load_group": "CCS",
        "source": "CCS",
        "source_schema": "ccs",
        "target_schema": "ccs",
        "tables": [
            "claim_status_code",
            "audit_transaction_type_code",
            "calculation_status_code",
            "claim",
            "claim_calculation",
            "claim_calculation_audit",
            "claim_calculation_berries",
            "claim_calculation_berries_audit",
            "claim_calculation_berries_ob",
            "claim_calculation_grain_basket",
            "claim_calculation_grain_basket_audit",
            "claim_calculation_grain_basket_product",
            "claim_calculation_grain_basket_product_audit",
            "claim_calculation_grain_quantity",
            "claim_calculation_grain_quantity_audit",
            "claim_calculation_grain_quantity_detail",
            "claim_calculation_grain_quantity_detail_audit",
            "claim_calculation_grain_spot_loss",
            "claim_calculation_grain_spot_loss_audit",
            "claim_calculation_grain_unseeded",
            "claim_calculation_grain_unseeded_audit",
            "claim_calculation_grapes",
            "claim_calculation_grapes_audit",
            "claim_calculation_plant_acres",
            "claim_calculation_plant_acres_audit",
            "claim_calculation_plant_units",
            "claim_calculation_plant_units_audit",
            "claim_calculation_user",
            "claim_calculation_variety",
            "claim_calculation_variety_audit",
            "commodity_coverage_code",
            "coverage_peril",
            "crop_commodity",
            "crop_commodity_pedigree_xref",
            "crop_variety",
            "databasechangelog",
            "databasechangeloglock",
            "declared_yield_contract_commodity_berries_sync",
            "insurance_plan",
            "peril_code",
            "process_failovr_ownership",
        ],
    },
    {
        "load_group": "CUWS",
        "source": "CUWS",
        "source_schema": "cuws",
        "target_schema": "cuws",
        "tables": [
            "policy_status_code",
            "annual_field_crop",
            "annual_field_crop_audit",
            "annual_field_detail",
            "annual_field_detail_audit",
            "application_release",
            "audit_transaction_type_code",
            "berries_delete_annual_data_staging",
            "claim_calculation_berries_sync",
            "commodity_maturity_scale",
            "commodity_type_code",
            "commodity_type_variety_xref",
            "contact",
            "contact_email",
            "contact_phone",
            "contracted_field_detail",
            "contracted_field_detail_audit",
            "crop_commodity",
            "crop_commodity_pedigree_xref",
            "crop_variety",
            "crop_variety_ins_plant_ins_xref",
            "crop_variety_insurability",
            "databasechangelog",
            "databasechangeloglock",
            "declared_yield_contract",
            "declared_yield_contract_audit",
            "declared_yield_contract_cmdty_forage",
            "declared_yield_contract_cmdty_forage_audit",
            "declared_yield_contract_commodity",
            "declared_yield_contract_commodity_audit",
            "declared_yield_contract_commodity_berries",
            "declared_yield_contract_commodity_berries_audit",
            "declared_yield_contract_commodity_berries_ob",
            "declared_yield_field",
            "declared_yield_field_audit",
            "declared_yield_field_commodity_berries",
            "declared_yield_field_commodity_berries_audit",
            "declared_yield_field_forage",
            "declared_yield_field_forage_audit",
            "declared_yield_field_rollup",
            "declared_yield_field_rollup_audit",
            "declared_yield_field_rollup_forage",
            "declared_yield_field_rollup_forage_audit",
            "declared_yield_field_variety_berries",
            "declared_yield_field_variety_berries_audit",
            "field",
            "field_audit",
            "grade_modifier",
            "grade_modifier_type_code",
            "grower",
            "grower_contact",
            "grower_contract_year",
            "insurance_plan",
            "inventory_berries",
            "inventory_berries_audit",
            "inventory_contract",
            "inventory_contract_audit",
            "inventory_contract_commodity",
            "inventory_contract_commodity_audit",
            "inventory_contract_commodity_berries",
            "inventory_contract_commodity_berries_audit",
            "inventory_coverage_total_forage",
            "inventory_coverage_total_forage_audit",
            "inventory_field",
            "inventory_field_audit",
            "inventory_seeded_forage",
            "inventory_seeded_forage_audit",
            "inventory_seeded_grain",
            "inventory_seeded_grain_audit",
            "inventory_unseeded",
            "inventory_unseeded_audit",
            "land_identifier_type_code",
            "legal_land",
            "legal_land_audit",
            "legal_land_field_xref",
            "legal_land_field_xref_audit",
            "legal_land_risk_area_xref",
            "legal_land_risk_area_xref_audit",
            "office",
            "plant_insurability_type_code",
            "policy",
            "primary_reference_type_code",
            "process_failovr_ownership",
            "product",
            "risk_area",
            "seeding_deadline",
            "underwriting_comment",
            "underwriting_comment_audit",
            "underwriting_comment_type_code",
            "underwriting_commodity",
            "underwriting_year",
            "user_setting",
            "verified_yield_amendment",
            "verified_yield_amendment_audit",
            "verified_yield_amendment_code",
            "verified_yield_contract",
            "verified_yield_contract_audit",
            "verified_yield_contract_commodity",
            "verified_yield_contract_commodity_audit",
            "verified_yield_grain_basket",
            "verified_yield_grain_basket_audit",
            "verified_yield_summary",
            "verified_yield_summary_audit",
            "yield_meas_unit_conversion",
            "yield_meas_unit_plan_xref",
            "yield_meas_unit_type_code",
        ],
    },
]

# Tables that need their own settings
TABLES = [
    {
        "load_group": "CUWS",
        "source": "CUWS",
        "source_schema": "cuws",
        "source_table": "berries_2026_staging",
        "target_schema": "cuws",
        "target_table": "berries_2026_staging",
        # contract_number is numeric with no precision, which the copy cannot write.
        # Load it as text, the same type as cuws.policy.contract_number.
        "source_query": (
            "SELECT input_line_number, contract_number::text AS contract_number, crop_year, "
            "grower_contract_year_id, contract_id, property_identifier, primary_property_identifier, "
            "primary_land_identifier_type_code, secondary_property_identifiers, legal_land_id, bog_id, "
            "field_bog_name, field_id, crop_name, crop_commodity_id, field_location, field_order, "
            "planting_number, year_planted, acres, ownership, variety_name, crop_variety_id, row_spacing, "
            "plant_spacing, bogs_mowed, bogs_renovated, harvested_ind, is_quantity_insurable_ind, "
            "is_plant_insurable_ind, plant_insurability_type_code, do_insert_legal_land_ind "
            "FROM cuws.berries_2026_staging"
        ),
    },
]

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


def expand_table_sets(table_sets, first_table_only=False):
    """Turn each table name in TABLE_SETS into one TABLES entry."""
    required = {"load_group", "source", "source_schema", "target_schema", "tables"}
    tables, errors = [], []
    for number, table_set in enumerate(table_sets, start=1):
        label = f"Table set {number} ({table_set.get('source_schema')})"
        errors += check_keys(label, table_set, required, {"disabled_tables"})
        names = table_set.get("tables") or []
        disabled = table_set.get("disabled_tables") or []
        if isinstance(names, str) or isinstance(disabled, str):
            errors.append(f"{label}: tables and disabled_tables must be lists")
            continue
        entries = [(name, True) for name in names] + [(name, False) for name in disabled]
        for name, enabled in entries[:1] if first_table_only else entries:
            tables.append({
                "load_group": table_set.get("load_group"),
                "source": table_set.get("source"),
                "source_schema": table_set.get("source_schema"),
                "source_table": name,
                "target_schema": table_set.get("target_schema"),
                "target_table": name,
                "is_enabled": enabled,
            })
    return tables, errors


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

# Check every table, even when only the first of each set will be registered
all_tables, set_errors = expand_table_sets(TABLE_SETS)
errors, warnings = validate(LOAD_GROUPS, SOURCES, all_tables + TABLES, connection_map)
errors = set_errors + errors

tables_to_register = expand_table_sets(TABLE_SETS, FIRST_TABLE_ONLY)[0]
if not FIRST_TABLE_ONLY:
    tables_to_register += TABLES

print(f"Environment: {environment}")
print(f"Tables listed: {len(all_tables) + len(TABLES)}. To register in this run: {len(tables_to_register)}")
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
        for table in tables_to_register:
            name = f"{table['source']}.{table['source_schema']}.{table['source_table']}"
            try:
                register(cursor, procedure_parameters(table, LOAD_GROUPS, SOURCES))
                print("Registered", name)
            except pyodbc.Error as error:
                failures.append(name)
                print("FAILED", name, error)
    else:
        print("APPLY is False. No rows were changed.")

    print("Load group IDs, for the pLoadGroupId parameter of PL_Ingest_LoadGroup:")
    for group in cursor.execute("SELECT LoadGroupId, LoadGroupName FROM ctl.LoadGroup ORDER BY LoadGroupName;").fetchall():
        print(f"  {group.LoadGroupName}: {group.LoadGroupId}")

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
