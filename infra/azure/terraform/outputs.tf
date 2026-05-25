output "resource_group_name" {
  value       = azurerm_resource_group.rg.name
  description = "Azure resource group name"
}

output "storage_account_name" {
  value       = azurerm_storage_account.lake.name
  description = "ADLS-compatible storage account name"
}
