param location string
param keyVaultName string
param tags object

resource kv 'Microsoft.KeyVault/vaults@2023-07-01' = {
  name: toLower(keyVaultName)
  location: location
  tags: tags
  properties: {
    tenantId: subscription().tenantId
    sku: {
      family: 'A'
      name: 'standard'
    }
    enableRbacAuthorization: true
    enabledForDeployment: false
    enabledForTemplateDeployment: true
    enabledForDiskEncryption: false
    publicNetworkAccess: 'Enabled'
  }
}

output keyVaultUri string = kv.properties.vaultUri
