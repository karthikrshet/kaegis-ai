terraform {
  required_version = ">= 1.5.0"
  required_providers {
    azurerm = {
      source  = "hashicorp/azurerm"
      version = "~> 3.90.0"
    }
  }
}

provider "azurerm" {
  features {}
}

resource "azurerm_resource_group" "aegis_rg" {
  name     = "aegis-ai-platform-rg"
  location = "East US"
}

# Azure Kubernetes Service (AKS)
resource "azurerm_kubernetes_cluster" "aegis_aks" {
  name                = "aegis-aks-cluster"
  location            = azurerm_resource_group.aegis_rg.location
  resource_group_name = azurerm_resource_group.aegis_rg.name
  dns_prefix          = "aegisaks"

  default_node_pool {
    name       = "default"
    node_count = 3
    vm_size    = "Standard_D4s_v5"
  }

  identity {
    type = "SystemAssigned"
  }
}

# Azure Key Vault for Enterprise Secrets
resource "azurerm_key_vault" "aegis_kv" {
  name                        = "aegis-secrets-kv"
  location                    = azurerm_resource_group.aegis_rg.location
  resource_group_name        = azurerm_resource_group.aegis_rg.name
  enabled_for_disk_encryption = true
  tenant_id                   = "00000000-0000-0000-0000-000000000000"
  sku_name                    = "standard"
}

# Azure Cognitive Services (Azure OpenAI)
resource "azurerm_cognitive_account" "aegis_openai" {
  name                = "aegis-openai-account"
  location            = azurerm_resource_group.aegis_rg.location
  resource_group_name = azurerm_resource_group.aegis_rg.name
  kind                = "OpenAI"
  sku_name            = "S0"
}
