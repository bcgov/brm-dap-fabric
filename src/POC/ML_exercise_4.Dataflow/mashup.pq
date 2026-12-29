[StagingDefinition = [Kind = "FastCopy"]]
section Section1;
[DataDestinations = {[Definition = [Kind = "Reference", QueryName = "my_cars_DataDestination", IsNewTarget = true], Settings = [Kind = "Automatic", TypeSettings = [Kind = "Table"]]]}]
shared my_cars = let
  Source = Csv.Document(Web.Contents("https://bcgov-my.sharepoint.com/personal/robert_jourdan_gov_bc_ca/Documents/Apps/Microsoft Power Query/Uploaded Files/my_cars.csv"), [Delimiter = ",", Columns = 12, QuoteStyle = QuoteStyle.None]),
  #"Promoted headers" = Table.PromoteHeaders(Source, [PromoteAllScalars = true]),
  #"Changed column type" = Table.TransformColumnTypes(#"Promoted headers", {{"", type text}, {"mpg", type number}, {"cyl", Int64.Type}, {"disp", type number}, {"hp", Int64.Type}, {"drat", type number}, {"wt", type number}, {"qsec", type number}, {"vs", Int64.Type}, {"am", Int64.Type}, {"gear", Int64.Type}, {"carb", Int64.Type}})
in
  #"Changed column type";
shared my_cars_DataDestination = let
  Pattern = Lakehouse.Contents([HierarchicalNavigation = true, EnableVorder = true, OutputMetadataRefresh = true, CreateNavigationProperties = false, EnableFolding = false]),
  Navigation_1 = Pattern{[workspaceId = "97f483fa-8898-4370-ad30-5c7e21bffc33"]}[Data],
  Navigation_2 = Navigation_1{[lakehouseId = "0a8a1e79-b49c-47c2-85c9-8fbb67001119"]}[Data],
  Navigation_3 = Navigation_2{[Id = "dbo", ItemKind = "Schema"]}[Data],
  TableNavigation = Navigation_3{[Id = "my_cars", ItemKind = "Table"]}?[Data]?
in
  TableNavigation;
