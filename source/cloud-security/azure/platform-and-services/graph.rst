.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: Use the Wazuh module for Azure to collect Microsoft Entra ID audit, sign-in, and provisioning logs through the Microsoft Graph REST API.

Microsoft Graph activity logs with the Wazuh module for Azure
=============================================================

Use the Wazuh module for Azure to collect Microsoft Entra ID activity logs through the Microsoft Graph REST API.

.. note::

   Use this section to collect Microsoft Entra ID audit, sign-in, and provisioning logs with the ``<graph>`` block of the Wazuh module for Azure. To collect security alerts, incidents, Microsoft Intune data, or other Microsoft Graph resources, use the Wazuh module for Microsoft Graph instead. See :doc:`/cloud-security/azure/monitoring-ms-graph`.

This section contains:

-  :ref:`Azure configuration <azure_graph_block_configuration>`
-  :ref:`Wazuh agent configuration <wazuh_graph_block_agent>`
-  :ref:`Microsoft Entra ID use case <microsoft_entra_ID_graph_block_use_case>`

The following Microsoft Graph REST API endpoints support auditing and monitoring activities in Microsoft Entra ID.

+---------------------------------------------------------------------------------------------------------------------------+-------------------------------+
| **Report type**                                                                                                           | **Query**                     |
+===========================================================================================================================+===============================+
| `Directory audits <https://docs.microsoft.com/en-us/graph/api/directoryaudit-list?view=graph-rest-1.0&tabs=http>`_        | ``auditLogs/directoryAudits`` |
+---------------------------------------------------------------------------------------------------------------------------+-------------------------------+
| `Sign-ins <https://docs.microsoft.com/en-us/graph/api/signin-list?view=graph-rest-1.0&tabs=http>`_                        | ``auditLogs/signIns``         |
+---------------------------------------------------------------------------------------------------------------------------+-------------------------------+
| `Provisioning <https://docs.microsoft.com/en-us/graph/api/provisioningobjectsummary-list?view=graph-rest-1.0&tabs=http>`_ | ``auditLogs/provisioning``    |
+---------------------------------------------------------------------------------------------------------------------------+-------------------------------+

Wazuh can process Microsoft Entra ID activity reports using the above endpoints. Each requires a different query. Place these queries in the ``<query>`` field of the ``<request>`` block in your :ref:`Wazuh module for Azure configuration <wazuh_graph_block_agent>`.

.. _azure_graph_block_configuration:

Configuration
-------------

Create the application
^^^^^^^^^^^^^^^^^^^^^^

If you already have an application, skip this step.

#. In the **Microsoft Entra ID** panel, select **App registrations**. Then, select **New registration**.

   .. thumbnail:: /images/cloud-security/azure/new-app-registration.png
      :alt: New registration button highlighted on the Microsoft Entra ID App registrations page in the Azure portal
      :align: center
      :width: 80%

#. Give the app a descriptive name, select the appropriate **account type**, and click **Register**.

   .. thumbnail:: /images/cloud-security/azure/register-application.png
      :alt: Register an application form in the Azure portal, with app name, supported account types, and Register button
      :align: center
      :width: 80%

   The app is now registered.

   .. thumbnail:: /images/cloud-security/azure/app-registrations.png
      :alt: App registrations list in the Azure portal, showing the newly registered application
      :align: center
      :width: 80%

Grant permissions to the application
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

#. Click on the application, go to the **Overview** section, and save the **Application (client) ID** for later authentication.

   .. thumbnail:: /images/cloud-security/azure/save-application-ID2.png
      :alt: Application Overview page in the Azure portal, with the Application (client) ID highlighted
      :align: center
      :width: 80%

#. Select the **Add a permission** option in the **API permissions** section.

   .. thumbnail:: /images/cloud-security/azure/add-api-permission2.png
      :alt: Add a permission option highlighted on the application API permissions page in the Azure portal
      :align: center
      :width: 80%

#. Search for "**Microsoft Graph**" and select the API.

   .. thumbnail:: /images/cloud-security/azure/select-microsoft-graph-api.png
      :alt: Request API permissions panel in the Azure portal, with Microsoft Graph selected under Microsoft APIs
      :align: center
      :width: 80%

#. Select the permissions in **Application permissions** that align with your infrastructure. In this case, the ``AuditLog.Read.All`` permissions are granted. Then, click **Add permissions**.

   .. thumbnail:: /images/cloud-security/azure/add-api-permissions.png
      :alt: Microsoft Graph application permissions in the Azure portal, with AuditLog.Read.All selected
      :align: center
      :width: 80%

#. Use an admin user to **Grant admin consent** for the tenant.

   .. thumbnail:: /images/cloud-security/azure/grant-admin-consent2.png
      :alt: Grant admin consent highlighted on the API permissions page in the Azure portal, with permissions granted
      :align: center
      :width: 80%

Obtain the application key for authentication
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Create a client secret. The Wazuh module for Azure uses its value as the ``application_key``.

#. Select **Certificates & secrets,** then select **New client secret** to generate a key.

   .. thumbnail:: /images/cloud-security/azure/new-client-secret2.png
      :alt: New client secret option highlighted on the Certificates & secrets page in the Azure portal
      :align: center
      :width: 80%

#. Give an appropriate description, set a preferred duration for the key, and then click **Add**.

   .. thumbnail:: /images/cloud-security/azure/add-client-secret2.png
      :alt: Add a client secret panel in the Azure portal, with description, expiry duration, and the Add button
      :align: center
      :width: 80%

#. Copy the key **value**. Use this for authentication in a later section.

   .. note::

      Copy the key before exiting this page, as it is displayed once. If you do not copy it before exiting the page, you must generate a new key.

   .. thumbnail:: /images/cloud-security/azure/copy-client-secret3.png
      :alt: Client secrets list in the Azure portal, with the new secret value highlighted for copying
      :align: center
      :width: 80%

.. _wazuh_graph_block_agent:

Configure the Wazuh agent for Microsoft Graph activity logs
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

First, store the application (client) ID and the secret value in a credentials file on the Wazuh agent, as ``application_id`` and ``application_key``. Check the :ref:`authentication <configure_azure_credentials>` section for more information about configuring Azure credentials.

#. Apply the following configuration to the local configuration file ``/var/ossec/etc/ossec.conf`` of the Wazuh agent, inside an ``<ossec_config>`` block:

   .. code-block:: xml
      :emphasize-lines: 8, 9, 12

      <wodle name="azure-logs">
        <disabled>no</disabled>
        <wday>Monday</wday>
        <time>2:00</time>
        <run_on_start>yes</run_on_start>

        <graph>
          <auth_path>/var/ossec/wodles/credentials/<GRAPH_CREDENTIALS></auth_path>
          <tenantdomain><YOUR_TENANT_DOMAIN></tenantdomain>
          <request>
              <tag>microsoft-entra_id</tag>
              <query>auditLogs/directoryAudits</query>
              <time_offset>1d</time_offset>
          </request>
        </graph>

      </wodle>

   Where:

   -  ``<auth_path>`` is the full path of the file holding the application ID and application key. Replace ``<GRAPH_CREDENTIALS>`` with your authentication credentials file name.
   -  ``<tenantdomain>`` is the tenant domain name. You can obtain this from the **Overview** section in Microsoft Entra ID. Replace the ``<YOUR_TENANT_DOMAIN>`` value with your tenant domain.
   -  ``<wday>`` is the day of the week scheduled for the scan.
   -  ``<tag>`` is a label added to the collected events to identify the request that produced them. In this example, it's ``microsoft-entra_id``.
   -  ``<query>`` is the Microsoft Graph endpoint to request.
   -  ``<time>`` is the time scheduled for the scan. With this schedule, the module scans when the Wazuh agent starts, because ``<run_on_start>`` is ``yes``, and then every Monday at 2:00. To collect the events of the use case below sooner, restart the Wazuh agent after you create the user.
   -  ``<time_offset>`` set to ``1d`` means that only the log data from the last day is parsed.

#. Restart the Wazuh agent to apply the configuration changes:

   .. code-block:: console

      # systemctl restart wazuh-agent

Check the :doc:`Wazuh module for Azure </user-manual/reference/ossec-conf/wodle-azure-logs>` reference for more information about using the different available parameters.

.. note::

   The field ``tenantdomain`` is mandatory. You can obtain it from the **Overview** section in **Microsoft Entra ID**.

.. _microsoft_entra_ID_graph_block_use_case:

Use case
--------

Monitor Microsoft Entra ID
^^^^^^^^^^^^^^^^^^^^^^^^^^

Wazuh can monitor the Microsoft Entra ID service using the activity reports provided by the `Microsoft Graph REST API <https://docs.microsoft.com/en-us/graph/overview>`__.

.. thumbnail:: /images/cloud-security/azure/microsoft-entra-ID.png
   :alt: Diagram of the Wazuh agent monitoring Microsoft Entra ID, synced with Active Directory through Azure AD Connect
   :align: center
   :width: 80%

Monitor a new user creation with Microsoft Graph activity logs
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Create a new user in Azure. A successful user creation activity produces a log entry. You can retrieve this log using the ``auditLogs/directoryAudits`` query.

#. Navigate to **Users** > **All users**, select **New user** > **Create new user.**

   .. thumbnail:: /images/cloud-security/azure/click-new-user.png
      :alt: New user menu highlighted on the Microsoft Entra ID All users page in the Azure portal
      :align: center
      :width: 80%

#. Fill in the required details and click **Review + create**. The user is now created.

   You can check the result of the successful user creation in the **Audit logs** section of **Microsoft Entra ID**.

   .. thumbnail:: /images/cloud-security/azure/user-creation-result.png
      :alt: Microsoft Entra ID Audit logs in the Azure portal, showing successful Add user activity entries
      :align: center
      :width: 80%

The results are available on the Wazuh dashboard, in the **Findings** tab of **Threat Hunting**.

.. thumbnail:: /images/cloud-security/azure/ms-graph-results-in-wazuh-dashboard1.png
   :alt: Threat Hunting Findings tab in the Wazuh dashboard, listing Azure user account creation findings
   :align: center
   :width: 80%

.. thumbnail:: /images/cloud-security/azure/ms-graph-results-in-wazuh-dashboard2.png
   :alt: Document Details flyout in the Wazuh dashboard, showing the fields of the Azure user creation finding
   :align: center
   :width: 80%
