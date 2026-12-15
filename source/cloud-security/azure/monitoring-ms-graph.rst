.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: Use the Wazuh module for Microsoft Graph to collect security alerts, incidents, device data, and other Microsoft Graph resources, and view the findings on the Wazuh dashboard.

Monitoring Microsoft Graph services
===================================

The Wazuh module for Microsoft Graph reads data from Microsoft 365 and Azure services through the Microsoft Graph API, and Wazuh generates findings from it.

Use this module for security alerts, incidents, device data, and the other Microsoft Graph resources below. For Microsoft Entra ID audit and sign-in logs, use the ``<graph>`` block of the Wazuh module for Azure instead. You configure this module in the ``<ms-graph>`` block. It collects resources such as:

-  Microsoft Entra ID Protection
-  Microsoft 365 Defender
-  Microsoft Defender for Cloud Apps
-  Microsoft Defender for Endpoint
-  Microsoft Defender for Identity
-  Microsoft Defender for Office 365
-  Microsoft Purview eDiscovery
-  Microsoft Purview Data Loss Prevention (DLP)
-  Microsoft Intune

You can also monitor other Microsoft Graph resources. See the `Overview of Microsoft Graph <https://learn.microsoft.com/en-us/graph/overview?view=graph-rest-1.0>`__ documentation to learn more.

The **Cloud security > Microsoft Graph API** dashboard shows the data from these services.

.. thumbnail:: /images/cloud-security/ms-graph/ms-graph-dashboard.png
   :alt: Microsoft Graph API dashboard in the Wazuh dashboard, with event charts by category, operation, and source IP
   :align: center
   :width: 80%

Configuration
-------------

Perform the following steps to integrate your Microsoft Graph API with your Wazuh deployment:

-  Configure the Microsoft Graph API permissions
-  Enable the Azure integration
-  Configure the Wazuh agent

.. _configure_ms_graph_api_permissions:

Configure the Microsoft Graph API permissions
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

The Wazuh module for Microsoft Graph authenticates with the ``tenant_id``, ``client_id``, and ``secret_value`` of an application registered in Microsoft Entra ID.

If you don't have an application, follow the steps below; otherwise, skip to `Certificates & secrets`_.

Register your app
~~~~~~~~~~~~~~~~~

#. In the Azure portal, go to **Microsoft Entra ID > App registrations** and click **New registration.**

   .. thumbnail:: /images/cloud-security/ms-graph/new-app-registration.png
      :alt: New registration option on the Microsoft Entra ID App registrations page in the Azure portal
      :align: center
      :width: 80%

#. Fill in the name of your app, choose the desired **account type**, and click on the **Register** button:

   .. thumbnail:: /images/cloud-security/ms-graph/register-application.png
      :alt: Register an application form in the Azure portal, with app name, supported account types, and Register button
      :align: center
      :width: 80%

The app is now registered; you can view its information in the **Overview** section. Make sure to note down the ``client_id`` and ``tenant_id`` information:

.. thumbnail:: /images/cloud-security/ms-graph/note-down-information.png
   :alt: App Overview page in the Azure portal, with the Application (client) ID and Directory (tenant) ID highlighted
   :align: center
   :width: 80%

Certificates & secrets
~~~~~~~~~~~~~~~~~~~~~~

#. Generate a secret for the authentication process.

   -  Go to **Certificates & secrets** and click on **New client secret**.
   -  Add a client secret to generate the secret value and secret ID.

   .. thumbnail:: /images/cloud-security/ms-graph/add-new-client-secret.png
      :alt: Add a client secret panel on the app Certificates & secrets page in the Azure portal
      :align: center
      :width: 80%

#. Copy and save the ``secret_value`` information:

   .. thumbnail:: /images/cloud-security/ms-graph/save-secret.png
      :alt: Client secret Value column highlighted on the Certificates & secrets page in the Azure portal
      :align: center
      :width: 80%

   .. note::

      Write down the secret value, because the portal shows it only once.

API permissions
~~~~~~~~~~~~~~~

Your application needs specific API permissions to retrieve logs and events from the Microsoft Graph API. The required API permission depends on the resource you need to access. The comprehensive list of permissions is documented in the `Microsoft Graph permissions reference <https://learn.microsoft.com/en-us/graph/permissions-reference>`__.

To configure the application permissions, go to the **API permissions** page and choose **Add a permission**.

#. Select **the Microsoft Graph API,** then click **Application permissions**.

   .. thumbnail:: /images/cloud-security/ms-graph/select-api-permissions.png
      :alt: Request API permissions panel in the Azure portal, with Microsoft Graph Application permissions selected
      :align: center
      :width: 80%

#. Add the following relationship permissions under the **SecurityAlert** and **SecurityIncident** sections:

   -  ``SecurityAlert.Read.All``: This permission is required to read security alerts from the ``/security/alerts_v2`` API on your tenant.
   -  ``SecurityIncident.Read.All``: This permission is required to read security incident data, including associated events/alerts from the ``/security/incidents`` API on your tenant.

   .. thumbnail:: /images/cloud-security/ms-graph/add-api-permissions.png
      :alt: SecurityAlert.Read.All and SecurityIncident.Read.All selected in the Request API permissions panel in the Azure portal
      :align: center
      :width: 80%

#. Use an admin user to **Grant admin consent** for the tenant.

   .. thumbnail:: /images/cloud-security/ms-graph/grant-admin-consent.png
      :alt: Grant admin consent for Default Directory button on the app API permissions page in the Azure portal
      :align: center
      :width: 80%

   .. note::

      An Admin account is required to **Grant admin consent for Default Directory**.

Test to retrieve content
~~~~~~~~~~~~~~~~~~~~~~~~

To retrieve a set of logs from Microsoft Graph, make a ``GET`` request using the URL below:

.. code-block:: none

   GET https://graph.microsoft.com/{<VERSION>}/{<RESOURCE>}/{<RELATIONSHIP>}?{<QUERY_PARAMETERS>}

A description of the current production version of the Microsoft Graph API is in the `Overview of Microsoft Graph <https://learn.microsoft.com/en-us/graph/overview?view=graph-rest-1.0>`__.

Alternatively, you can test the API directly in `Microsoft Graph Explorer <https://developer.microsoft.com/graph/graph-explorer>`__.


.. _ms_graph_enable_azure_integration:

Enable the Azure integration
^^^^^^^^^^^^^^^^^^^^^^^^^^^^

The Microsoft Graph decoders belong to the azure integration, which also processes the events of the Wazuh module for Azure. This integration is disabled by default. Enable it before you configure the Wazuh module for Microsoft Graph. While the integration is disabled, the Wazuh manager receives the Microsoft Graph events but discards them without generating findings. Events discarded before you enable it are lost.

#. On the Wazuh dashboard, navigate to **Ruleset management** > **Overview** and make sure you are in the **Standard** space.

#. Search for ``azure`` and click **azure** to open the integration.

#. On the integration page, click **Actions** > **Enable**. The change can take a few minutes to apply.

If you already enabled the azure integration for the Wazuh module for Azure, skip this step.

.. _ms_graph_wazuh_agent:

Configure the Wazuh agent
^^^^^^^^^^^^^^^^^^^^^^^^^

Next, set the necessary configurations to allow the Wazuh module for Microsoft Graph to pull logs from the Microsoft Graph API successfully.

#. Apply the following configuration to the local configuration file ``/var/ossec/etc/ossec.conf``:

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
            <client_id><YOUR_CLIENT_ID></client_id>
            <tenant_id><YOUR_TENANT_ID></tenant_id>
            <secret_value><YOUR_SECRET_VALUE></secret_value>
            <api_type>global</api_type>
          </api_auth>
          <resource>
            <name>security</name>
            <relationship>alerts_v2</relationship>
            <relationship>incidents</relationship>
          </resource>
        </ms-graph>
      </ossec_config>

   In this case, we search for ``alerts_v2`` and ``incidents`` within the ``security`` resource at an interval of ``20m``. With ``<only_future_events>`` set to ``yes``, the module collects only records created after it starts.

   Where:

   -  ``<client_id>`` (also known as an Application ID) is the unique identifier of your registered application. Replace the value ``<YOUR_CLIENT_ID>`` with your client ID.
   -  ``<tenant_id>`` (also known as Directory ID) is the unique identifier for your Azure tenant. Replace the value ``<YOUR_TENANT_ID>`` with your tenant ID.
   -  ``<secret_value>`` is the client secret value. It authenticates the registered app in the Azure tenant. Replace the value ``<YOUR_SECRET_VALUE>`` with your secret key.
   -  ``<api_type>`` specifies the type of Microsoft 365 subscription plan the tenant uses. The allowed values are ``global`` (a commercial or GCC tenant), ``gcc-high``, and ``dod``. The option is required.
   -  ``<name>`` specifies the resource's name (that is, specific API endpoint) to query for logs.
   -  ``<relationship>`` specifies the types of content (relationships) to obtain logs for.

#. Restart the Wazuh agent to apply the configuration changes:

   .. code-block:: console

      # systemctl restart wazuh-agent

To confirm the module runs, search ``/var/ossec/logs/ossec.log`` for ``ms-graph``. Each run logs ``Scanning tenant '<YOUR_TENANT_ID>'``.

.. note::

   To collect from several tenants, add one ``api_auth`` block per tenant inside the same ``<ms-graph>`` block. The ``<resource>`` blocks apply to every tenant. To learn more about the Wazuh module for Microsoft Graph options, including <page_size> and <time_delay>, see the :doc:`ms-graph reference </user-manual/reference/ossec-conf/ms-graph-module>`.

Use case
--------

Monitor security resources
^^^^^^^^^^^^^^^^^^^^^^^^^^

This use case shows how Wazuh reports a malicious email that Microsoft Defender for Office 365 detects.

Detect a malicious email
~~~~~~~~~~~~~~~~~~~~~~~~

Enable Microsoft Defender for Office 365, then send a malicious email to an address in the monitored domain. A malicious email detection activity produces a log you can access using the ``alerts_v2`` relationship within the Microsoft 365 tenant.

#. Log in to the `Microsoft 365 Defender portal <https://security.microsoft.com/>`__ using an admin account.

#. Navigate to **Email & collaboration >** **Policies & rules** > **Threat policies** > **Preset Security Policies.**

#. Toggle the **Standard protection is off** button under **Standard protection** from **off** to **on**.

#. Click on **Manage protection settings** and follow the prompt to set up the policies.

The Wazuh module for Microsoft Graph collects the alert through the ``alerts_v2`` relationship, and Wazuh generates a finding. To see it, go to **Cloud security > Microsoft Graph API** and click the **Findings** tab. The finding also appears in **Threat intelligence > Threat Hunting**, as the images below show:

.. thumbnail:: /images/cloud-security/ms-graph/ms-graph-finding-malicious-email.png
   :alt: Threat Hunting Findings tab in the Wazuh dashboard, showing the Microsoft Graph malicious email detection findings
   :align: center
   :width: 80%

.. thumbnail:: /images/cloud-security/ms-graph/ms-graph-finding-malicious-email-details.png
   :alt: Document Details flyout in the Wazuh dashboard for the Microsoft Graph malicious email finding
   :align: center
   :width: 80%
