.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: Archive Microsoft Entra ID audit logs in a Microsoft Azure Storage account and configure the Wazuh module for Azure to read them from the blob containers.

Microsoft Azure Storage
=======================

Use `Microsoft Azure Storage <https://docs.microsoft.com/en-us/azure/storage/common/storage-introduction>`__ when you archive Azure logs in a storage account instead of a Log Analytics workspace. The Wazuh module for Azure reads the archived logs from the blob containers of that account.

.. thumbnail:: /images/cloud-security/azure/microsoft-azure-storage-diagram.png
   :alt: Diagram of Azure Activity Log exported to OMS Log Analytics, Event Hubs, Power BI, and Azure Storage (highlighted)
   :align: center
   :width: 80%

This section explains how to use the Azure portal to archive your Microsoft Entra ID audit logs in a storage account.

Configuration
-------------

Configure the audit log export on Microsoft Azure
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

#. Select the **Audit Logs** option from the **Monitoring** section within **Microsoft Entra ID** and click on **Export Data Settings**.

   .. thumbnail:: /images/cloud-security/azure/export-data-settings.png
      :alt: Export Data Settings option on the Microsoft Entra ID Audit logs page in the Azure portal
      :align: center
      :width: 80%

#. Click **Add diagnostic setting**.

   .. thumbnail:: /images/cloud-security/azure/add-diagnostic-setting2.png
      :alt: Add diagnostic setting link on the Microsoft Entra ID Diagnostic settings page in the Azure portal
      :align: center
      :width: 80%

#. Select the **AuditLogs** and **Archive to the storage account** checkboxes, then select the subscription and storage account to which you want to export the logs from the drop-down menu.

   .. thumbnail:: /images/cloud-security/azure/archive-to-the-storage-account.png
      :alt: Diagnostic setting in the Azure portal, with AuditLogs and Archive to a storage account selected
      :align: center
      :width: 80%

   .. note::

      To control how long the storage account keeps these logs, set a lifecycle management rule on it. Follow the official guide to `migrate from diagnostic settings storage retention to Azure Storage lifecycle management <https://learn.microsoft.com/en-us/azure/azure-monitor/platform/migrate-to-azure-storage-lifecycle-policy?tabs=cli>`__.

Configure the Wazuh agent for Azure Storage
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

#. Apply the following configuration to the local configuration file ``/var/ossec/etc/ossec.conf`` of the Wazuh agent, inside an ``<ossec_config>`` block:

   .. code-block:: xml
      :emphasize-lines: 9

      <wodle name="azure-logs">

          <disabled>no</disabled>
          <interval>1d</interval>
          <run_on_start>yes</run_on_start>

          <storage>

                  <auth_path>/var/ossec/wodles/credentials/<STORAGE_CREDENTIALS></auth_path>
                  <tag>azure-activity</tag>

                  <container name="insights-logs-auditlogs">
                      <blobs>.json</blobs>
                      <content_type>json_inline</content_type>
                      <time_offset>24h</time_offset>
                  </container>

          </storage>
      </wodle>

   Where:

   -  ``<auth_path>`` is the full path of the file holding the storage ``account_name`` and ``account_key``. Check the :ref:`credentials <configure_azure_credentials>` section for guidance on configuring Microsoft Azure Storage credentials. Replace ``<STORAGE_CREDENTIALS>`` with the name of the credentials file you configure.
   -  ``<container>`` contains useful parameters while fetching blob storage contents.
   -  ``<container name="insights-logs-auditlogs">`` is the log container that is streamed.
   -  ``<blobs>.json</blobs>`` is the blob format that is downloaded.
   -  ``<time_offset>`` is the timeframe dated backward, as a number followed by ``m`` (minutes), ``h`` (hours), or ``d`` (days). In this case, it downloads all logs within a 24-hour timeframe.
   -  ``<content_type>`` is the format of the blob content. ``json_inline`` means one JSON object per line. The other values are ``json_file`` and ``text``.
   -  ``<path>`` is an optional folder prefix in the container, such as ``resourceId=/y=%Y/m=%m/d=%d``. It can include the UTC date fields ``%Y``, ``%y``, ``%m``, ``%d``, ``%j``, and ``%H``. The module then lists only the date folders of the time window. With date fields, also set ``<time_offset>``, or the Wazuh agent logs a warning. ``<path_lookback>`` sets how late a blob can arrive in its date folder and still be read. It takes a number followed by ``m``, ``h``, or ``d``, up to ``3650d``. The default is ``1d``. ``<path_max_folders>`` sets the most date folders listed on each run, from ``1`` to ``100000``. The default is ``1000``.

   Check the :doc:`Wazuh module for Azure </user-manual/reference/ossec-conf/wodle-azure-logs>` reference page to learn more about the parameters available and how to use them.

   To collect Application Gateway access logs and Web Application Firewall (WAF) logs, create a diagnostic setting on the application gateway. Select the ``ApplicationGatewayAccessLog`` and ``ApplicationGatewayFirewallLog`` categories, and select Archive to a storage account. Azure Monitor writes these logs to the ``insights-logs-applicationgatewayaccesslog`` and ``insights-logs-applicationgatewayfirewalllog`` containers. Add a ``<container>`` block for each container inside the ``<storage>`` block:

   .. code-block:: xml

      <container name="insights-logs-applicationgatewayaccesslog">

          <blobs>.json</blobs>

          <content_type>json_inline</content_type>

          <time_offset>24h</time_offset>

      </container>

      <container name="insights-logs-applicationgatewayfirewalllog">

          <blobs>.json</blobs>

          <content_type>json_inline</content_type>

          <time_offset>24h</time_offset>

      </container>

   The ``azure`` integration decodes these logs, and a WAF log with the ``Blocked`` action generates the Cloud firewall or WAF connection denied or blocked finding. Collect these logs through Azure Storage, not Azure Log Analytics.

#. Restart the Wazuh agent to apply the configuration changes:

   .. code-block:: console

      # systemctl restart wazuh-agent

Use case
--------

This use case shows how Wazuh reports a new Microsoft Entra ID user from the archived audit logs.

Monitor a new user creation with Azure Storage
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Create a new user in your Microsoft Azure environment using Microsoft Entra ID. A few minutes after creating the user, a new log is made available in a container named ``insights-logs-auditlogs`` inside the Storage account that you selected in the diagnostic setting.

Refer to the :ref:`creating a user <log_analytics_use_case_creating_user>` section under the Azure Log Analytics use case and follow the steps.

.. thumbnail:: /images/cloud-security/azure/new-container-available.png
   :alt: insights-logs-auditlogs container listed on the storage account Containers page in the Azure portal
   :align: center
   :width: 80%

When the log is in the container, restart the Wazuh agent to collect it now, because this configuration runs once a day. You can check the results in the Wazuh dashboard, in the **Findings** tab of **Threat Hunting**.

.. thumbnail:: /images/cloud-security/azure/results-in-wazuh-dashboard2.png
   :alt: Threat Hunting Findings tab in the Wazuh dashboard, showing Azure user account created and modified events
   :align: center
   :width: 80%

.. thumbnail:: /images/cloud-security/azure/results-in-wazuh-dashboard2-details.png
   :alt: Document Details flyout in the Wazuh dashboard for an Azure audit log finding
   :align: center
   :width: 80%
