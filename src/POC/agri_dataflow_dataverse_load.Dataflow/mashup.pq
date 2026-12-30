[DefaultOutputDestinationSettings = [DestinationDefinition = [Kind = "Reference", QueryName = "DefaultDestination", IsNewTarget = true], UpdateMethod = [Kind = "Replace"], DestinationTypeSettings = [Kind = "Table"]], StagingDefinition = [Kind = "FastCopy"]]
section Section1;
shared DefaultDestination = Lakehouse.Contents([EnableFolding = false]){[workspaceId = "97f483fa-8898-4370-ad30-5c7e21bffc33"]}[Data]{[lakehouseId = "0a8a1e79-b49c-47c2-85c9-8fbb67001119"]}[Data];
[BindToDefaultDestination = true]
shared account = let
  Source = PowerPlatform.Dataflows([]),
  #"Navigation 1" = Source{[Id = "Workspaces"]}[Data],
  #"Navigation 2" = #"Navigation 1"{[workspaceId = "97f483fa-8898-4370-ad30-5c7e21bffc33"]}[Data],
  #"Navigation 3" = #"Navigation 2"{[dataflowId = "cf10fee4-8e0a-4040-9a80-8aff29160938"]}[Data],
  #"Navigation 4" = #"Navigation 3"{[entity = "account", version = ""]}[Data]
in
  #"Navigation 4";
[BindToDefaultDestination = true]
shared contact = let
  Source = PowerPlatform.Dataflows([]),
  #"Navigation 1" = Source{[Id = "Workspaces"]}[Data],
  #"Navigation 2" = #"Navigation 1"{[workspaceId = "97f483fa-8898-4370-ad30-5c7e21bffc33"]}[Data],
  #"Navigation 3" = #"Navigation 2"{[dataflowId = "cf10fee4-8e0a-4040-9a80-8aff29160938"]}[Data],
  #"Navigation 4" = #"Navigation 3"{[entity = "contact", version = ""]}[Data]
in
  #"Navigation 4";
[BindToDefaultDestination = true]
shared product = let
  Source = PowerPlatform.Dataflows([]),
  #"Navigation 1" = Source{[Id = "Workspaces"]}[Data],
  #"Navigation 2" = #"Navigation 1"{[workspaceId = "97f483fa-8898-4370-ad30-5c7e21bffc33"]}[Data],
  #"Navigation 3" = #"Navigation 2"{[dataflowId = "cf10fee4-8e0a-4040-9a80-8aff29160938"]}[Data],
  #"Navigation 4" = #"Navigation 3"{[entity = "product", version = ""]}[Data]
in
  #"Navigation 4";
