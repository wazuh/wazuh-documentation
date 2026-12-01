.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: Learn how Wazuh collects security data from Microsoft Azure through Wazuh agents, the Wazuh module for Azure, and the Wazuh module for Microsoft Graph, and shows the findings on the Wazuh dashboard.

Monitoring Microsoft Azure
==========================

Wazuh collects security data from your Microsoft Azure environment, and you review the resulting findings on the Wazuh dashboard.

Wazuh monitors Microsoft Azure in three ways. Install the Wazuh agent on Azure virtual machines to monitor them like any other endpoint. Use the Wazuh module for Azure to collect Azure Log Analytics, Azure Storage, and Microsoft Entra ID audit logs. Use the Wazuh module for Microsoft Graph to collect Microsoft Defender alerts and incidents, Microsoft Intune device data, and other Microsoft Graph resources.

.. toctree::
   :maxdepth: 1

   monitoring-instances
   platform-and-services
   monitoring-ms-graph
   ms-intune-integration
   troubleshooting
