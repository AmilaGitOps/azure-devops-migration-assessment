targetScope = 'resourceGroup'

@description('Environment name such as dev, test, prod')
param environment string = 'dev'

@description('Azure region')
param location string = resourceGroup().location

@description('Application short name')
param appName string = 'devops-assessment'

@description('Tags applied to all supported resources')
param tags object = {
  workload: 'devops-migration-assessment'
  owner: 'candidate'
  environment: environment
}

module acr 'modules/acr.bicep' = {
  name: 'acr-${environment}'
  params: {
    location: location
    acrName: 'acr${replace(appName, '-', '')}${environment}'
    tags: tags
  }
}

module keyVault 'modules/keyvault.bicep' = {
  name: 'kv-${environment}'
  params: {
    location: location
    keyVaultName: 'kv-${appName}-${environment}'
    tags: tags
  }
}

module app 'modules/appservice-container.bicep' = {
  name: 'app-${environment}'
  params: {
    location: location
    appServicePlanName: 'asp-${appName}-${environment}'
    webAppName: 'app-${appName}-${environment}'
    containerImage: '${acr.outputs.loginServer}/spring-petclinic:latest'
    tags: tags
  }
}

module monitoring 'modules/monitoring.bicep' = {
  name: 'monitoring-${environment}'
  params: {
    location: location
    logAnalyticsName: 'log-${appName}-${environment}'
    appInsightsName: 'appi-${appName}-${environment}'
    tags: tags
  }
}

output acrLoginServer string = acr.outputs.loginServer
output webAppDefaultHostName string = app.outputs.defaultHostName
