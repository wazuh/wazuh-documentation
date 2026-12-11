.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: Collect Microsoft Intune audit logs, managed device records, and detected apps with the Wazuh module for Microsoft Graph, and track changes and devices that fall out of compliance.

Microsoft Intune integration
============================

Wazuh collects Microsoft Intune audit logs, managed device records, and detected apps, and generates findings from them. Use it to track changes in Intune and devices that fall out of compliance.

The Wazuh module for Microsoft Graph on the Wazuh agent collects this data from the ``deviceManagement`` resource, through these relationships:

-  ``auditEvents``: Audit logs include a record of activities that generate a change in Microsoft Intune.
-  ``managedDevices``: List of devices managed by Microsoft Intune.
-  ``detectedApps``: List of applications managed by Microsoft Intune. The results include a list of devices where each app is installed.

Each run sends the full ``managedDevices`` and ``detectedApps`` lists, not only the changes. Refer to the :doc:`ms-graph configuration reference </user-manual/reference/ossec-conf/ms-graph-module>` documentation for more information.

Configuration
-------------

Perform the following steps to integrate Microsoft Intune with Wazuh:

-  Enable the **azure** integration, which holds the Microsoft Intune decoders and rules. Follow the steps in :ref:`Enable the Azure integration <ms_graph_enable_azure_integration>`. While the integration is disabled, the Wazuh manager discards the Microsoft Intune events without generating findings.
-  Configure the Microsoft Graph API permissions.
-  Configure the Wazuh agent.

.. _ms_intune_graph_api_permissions:

Configure the Microsoft Graph API permissions
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Use an application registered in Microsoft Entra ID, with its ``tenant_id``, ``client_id``, and ``secret_value``. To register one and create its secret, follow :ref:`Configure the Microsoft Graph API permissions <configure_ms_graph_api_permissions>`. Grant the permissions below in place of the security ones.

Grant these application permissions:

-  ``DeviceManagementApps.Read.All``: Read ``auditEvents`` and ``detectedApps`` relationship data from your tenant.
-  ``DeviceManagementManagedDevices.Read.All``: Read ``managedDevices`` relationship data from your tenant.

.. thumbnail:: /images/cloud-security/azure/ms-intune/configuring-api-permissions.png
   :alt: API permissions page of an app registration in the Azure portal, with the DeviceManagementApps.Read.All and DeviceManagementManagedDevices.Read.All application permissions granted
   :align: center
   :width: 80%

For further information, refer to the :ref:`Microsoft Graph API setup <configure_ms_graph_api_permissions>` guide.

Configure the Wazuh agent
^^^^^^^^^^^^^^^^^^^^^^^^^

In the example below, we search for ``auditEvents``, ``managedDevices``, and ``detectedApps`` type events within the ``deviceManagement`` resource at an interval of ``20m``. The module collects only audit events created after it starts, and the full device and app lists on every run. If you already configured the Wazuh module for Microsoft Graph, for example for the ``security`` resource, add this ``<resource>`` block to that existing ``<ms-graph>`` block instead of adding a second one. When the configuration has more than one ``<ms-graph>`` block, the Wazuh agent uses only the last one.

#. Edit the Wazuh agent configuration file ``/var/ossec/etc/ossec.conf`` and add the following to enable the Wazuh module for Microsoft Graph with the desired relationships:

   .. code-block:: xml
      :emphasize-lines: 10, 11, 12

      <ossec_config>
        <ms-graph>
          <enabled>yes</enabled>
          <only_future_events>yes</only_future_events>
          <curl_max_size>10M</curl_max_size>
          <run_on_start>yes</run_on_start>
          <interval>20m</interval>
          <version>v1.0</version>
          <api_auth>
            <tenant_id><YOUR_TENANT_ID></tenant_id>
            <client_id><YOUR_CLIENT_ID></client_id>
            <secret_value><YOUR_SECRET_VALUE></secret_value>
            <api_type>global</api_type>
          </api_auth>
          <resource>
            <name>deviceManagement</name>
            <relationship>auditEvents</relationship>
            <relationship>managedDevices</relationship>
            <relationship>detectedApps</relationship>
          </resource>
        </ms-graph>
      </ossec_config>

   Replace:

   -  ``<YOUR_TENANT_ID>`` with the tenant ID of the application registered in Azure.
   -  ``<YOUR_CLIENT_ID>`` with the client ID of the application registered in Azure.
   -  ``<YOUR_SECRET_VALUE>`` with the secret associated with the application registered in Azure.

#. Restart the Wazuh agent to apply the changes:

   .. code-block:: console

      # systemctl restart wazuh-agent

For more configuration details, refer to the :doc:`ms-graph configuration reference </user-manual/reference/ossec-conf/ms-graph-module>` documentation.

Use case
--------

Monitor managed device compliance
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Microsoft Intune managed-device records describe the enrollment, compliance, and configuration state of each device. The Wazuh module for Microsoft Graph collects them through the ``managedDevices`` relationship of the ``deviceManagement`` resource.

This use case shows a Microsoft Intune-managed device that Wazuh reports as out of compliance, with disk encryption disabled. To produce it, use a test device whose Intune compliance policy requires disk encryption, and turn encryption off. The finding appears after the device syncs and the module runs again.

The event matches a built-in rule and generates a finding whose ``wazuh.rule.title`` is ``Intune non-compliant managed device``.

You can view the finding on the Wazuh dashboard by navigating to **Cloud security > Microsoft Graph API:**

.. thumbnail:: /images/cloud-security/azure/ms-intune/ms-intune-managed-device-finding.png
   :alt: Microsoft Graph API dashboard in the Wazuh dashboard, showing Microsoft Intune event charts
   :align: center
   :width: 80%
