.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: Learn how to monitor the Office 365 audit log for your organization with Wazuh, including the Office 365 Management Activity API, the required setup, use cases, and troubleshooting.

Monitoring Office 365 audit logs
================================

Office 365 audit logs allow organization administrators to review the actions performed by members of their organization. They include details such as the user who performed an action, the type of action, and the time it occurred.

You can use the Wazuh agent to collect these audit logs. The content types cover Microsoft Entra ID (formerly Azure Active Directory), Exchange Online, SharePoint Online, data loss prevention, and general workloads such as Microsoft Teams.

Office 365 Management Activity API
----------------------------------

Wazuh collects Office 365 audit logs through the Office 365 Management Activity API. The API endpoint depends on the subscription plan of your organization:

-  Enterprise plan
-  Government Community Cloud (GCC) government plan
-  Government Community Cloud (GCC) High government plan

The Wazuh module for Office 365 supports these three plans, set with the ``<api_type>`` option as ``commercial``, ``gcc``, or ``gcc-high``.

.. note::

   The API returns content only for a content type that has an active subscription in the tenant. The Wazuh module for Office 365 starts the subscription for each content type you configure in ``<subscriptions>`` when it runs.

For more information about the available endpoints and response formats, see the `Office 365 Management Activity API reference <https://learn.microsoft.com/en-us/office/office-365-management-api/office-365-management-activity-api-reference>`__.

Office 365 API requirements
---------------------------

Wazuh must authenticate to the Office 365 Management API to connect and pull audit logs for analysis. Register an application on the Azure portal to obtain the required credentials.

You need the following to access the audit logs of Office 365 with Wazuh:

-  **The application (client) ID:** The unique ID of the application created in the Azure portal to pull logs from Office 365.
-  **The directory (tenant) ID:** The tenant ID, which is the same as the organization ID, identifies which Microsoft Entra ID instance the application belongs to.
-  **The client secret:** A shared secret known to both the application and the authorization server.

Setting up Office 365 for monitoring
------------------------------------

The Office 365 API provides an endpoint to access audit logs. You need an application with the required permissions to access the Microsoft API. The following list summarizes the steps you must perform on Microsoft Azure to integrate with Wazuh:

-  **Registering an app via the Azure portal:** This step involves creating an application with unique credentials (client ID, tenant ID, and client secret) in your organization.
-  **Creating a client secret:** The application authenticates to the Office 365 Management API with a client secret. This step shows how to create it.
-  **Enabling API permissions:** The created application needs specific API permissions to request the Office 365 activity events. This step shows how to assign the permissions required to pull logs from the Office 365 Management API.

Registering an app via the Azure portal
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

To authenticate with the Microsoft identity platform endpoint, you must register an app in your Azure portal.

#. Sign in to your `Azure portal <https://portal.azure.com>`__.

#. Click or search for **App registrations**.

   .. thumbnail:: /images/cloud-security/office365/azure-app-registrations.png
      :title: Azure app registrations
      :alt: Azure app registrations
      :align: center
      :width: 80%

#. Click **New registration** in the `Azure portal app registrations <https://portal.azure.com/#blade/Microsoft_AAD_RegisteredApps/ApplicationsListBlade>`__ section.

   .. thumbnail:: /images/cloud-security/office365/azure-new-app-registration.png
      :title: Azure new app registration
      :alt: Azure new app registration
      :align: center
      :width: 80%

#. Enter the name of your application, choose the desired account type, and click the **Register** button.

   .. thumbnail:: /images/cloud-security/office365/azure-register-app.png
      :title: Azure – Register app
      :alt: Azure – Register app
      :align: center
      :width: 80%

   At this point, the application is registered.

#. Click the **Overview** tab on the menu to view and copy the application's client and tenant IDs.

   .. thumbnail:: /images/cloud-security/office365/azure-client-tenant-id-in-overview.png
      :title: Azure client and tenant ID in overview
      :alt: Azure client and tenant ID in overview
      :align: center
      :width: 80%

Creating a client secret
^^^^^^^^^^^^^^^^^^^^^^^^

The application requires a client secret to authenticate.

#. Navigate to **Manage** > **Certificates & secrets** and click the **New client secret** button. Then, fill in the **Description** and **Expires** fields of the new secret under the **Add a client secret** section.

   .. thumbnail:: /images/cloud-security/office365/azure-certificates-and-secrets.png
      :title: Azure certificates and secrets
      :alt: Azure certificates and secrets
      :align: center
      :width: 80%

#. Copy and save the value of the secret under the **Client secrets** > **Value** section.

   .. thumbnail:: /images/cloud-security/office365/azure-client-secrets-value.png
      :title: Azure client secrets value
      :alt: Azure client secrets value
      :align: center
      :width: 80%

   .. note::

      Copy the secret value immediately because the Azure portal doesn't display it again.

Enabling API permissions
^^^^^^^^^^^^^^^^^^^^^^^^

The application needs permission to read the Office 365 activity feed.

Perform the following steps to configure the application permissions:

#. Navigate to the **API permissions** menu and choose **Add a permission**.

   -  Select the **Office 365 Management APIs** and click **Application permissions**.
   -  Add the following permissions under the **ActivityFeed** group:

      -  ``ActivityFeed.Read``: Reads the activity feed of your organization.
      -  ``ActivityFeed.ReadDlp``: Reads DLP policy events. Add it only if you collect the ``DLP.All`` content type.

   -  Click the **Add permissions** button.

   .. thumbnail:: /images/cloud-security/office365/azure-request-api-permissions.png
      :title: Azure request API permissions
      :alt: Azure request API permissions
      :align: center
      :width: 80%

   .. note::

      An administrator must grant admin consent for these permissions before Wazuh can read the audit logs.

   .. thumbnail:: /images/cloud-security/office365/azure-admin-consent.png
      :title: Azure admin consent
      :alt: Azure admin consent
      :align: center
      :width: 80%

Setting up Wazuh for Office 365 monitoring
------------------------------------------

Enable the o365 integration on the Wazuh dashboard, then configure the Wazuh module for Office 365 on a Wazuh agent. The findings appear under **Cloud security** > **Office 365**.

Enabling the Office 365 integration
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

The o365 integration is disabled by default. Enable it before you configure the Wazuh module for Office 365. While the integration is disabled, the Wazuh manager receives the Office 365 events but discards them without generating findings, and enabling the integration later doesn't recover them.

#. On the Wazuh dashboard, navigate to **Ruleset management** > **Overview** and make sure you are in the **Standard** space.

#. Search for ``o365`` and click **o365** to open the integration.

#. Click **Actions** > **Enable**. The Wazuh manager applies the change at its next content synchronization, without a restart.

.. _office365_configuring_wazuh:

Configuring Wazuh with Office 365 APIs
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

The Wazuh module for Office 365 pulls audit logs from the Office 365 Management Activity API. Starting from Wazuh 5.0, it runs on the Wazuh agent, on any Linux, macOS, or Windows host that can reach the API.

Perform the following steps to configure the Wazuh agent to pull audit logs from an Office 365 environment.

#. Append the following configuration to the Wazuh agent ``/var/ossec/etc/ossec.conf`` file. The configuration pulls only ``Audit.SharePoint`` events at an interval of 1 minute.

   .. code-block:: xml

      <ossec_config>
        <office365>
          <enabled>yes</enabled>
          <interval>1m</interval>
          <curl_max_size>1M</curl_max_size>
          <only_future_events>yes</only_future_events>
          <api_auth>
            <tenant_id><YOUR_TENANT_ID></tenant_id>
            <client_id><YOUR_CLIENT_ID></client_id>
            <client_secret><YOUR_CLIENT_SECRET></client_secret>
            <api_type>commercial</api_type>
          </api_auth>
          <subscriptions>
            <subscription>Audit.SharePoint</subscription>
          </subscriptions>
        </office365>
      </ossec_config>

   Where:

   -  ``<enabled>`` enables the Wazuh module for Office 365. The allowed values for this option are ``yes`` and ``no``.
   -  ``<interval>`` defines the time interval between each execution of the Wazuh module for Office 365. The allowed value is 0 or a positive number with an optional unit suffix: ``s`` (seconds), ``m`` (minutes), ``h`` (hours), or ``d`` (days). Without a suffix, the value is in seconds. The default is ``1m``, and the maximum is ``1d``.
   -  ``<curl_max_size>`` specifies the maximum size allowed for the Microsoft API response. The default is ``1M``, and the minimum is ``1K``.
   -  ``<only_future_events>`` set to ``yes`` skips the events generated while the Wazuh agent was stopped. Set it to ``no`` to collect those events when the Wazuh agent starts again. The default is ``yes``.
   -  The ``<api_auth>`` block configures the credentials for authentication with the Office 365 REST API.

      -  ``<tenant_id>``: Replace ``<YOUR_TENANT_ID>`` with the tenant ID of the application you registered in Azure.
      -  ``<client_id>``: Replace ``<YOUR_CLIENT_ID>`` with the client ID of the application you registered in Azure.
      -  ``<client_secret>``: Replace ``<YOUR_CLIENT_SECRET>`` with the client secret value of the application you registered in Azure.
      -  ``<client_secret_path>`` specifies the path to a file that contains the client secret. Use it instead of ``<client_secret>`` so the secret isn't stored in the ``ossec.conf`` file. You can't set both options in the same ``<api_auth>`` block, and the file must exist when the Wazuh agent starts.
      -  ``<api_type>`` specifies the type of Office 365 subscription plan used by the tenant. The allowed values are ``commercial``, ``gcc``, and ``gcc-high``, and the default is ``commercial``.

   -  The ``<subscriptions>`` block lists the content types to collect.

      -  ``<subscription>`` specifies the content types from which Wazuh collects audit logs. The :doc:`subscription types </user-manual/reference/ossec-conf/office365-module>` that can be configured include ``Audit.AzureActiveDirectory``, ``Audit.Exchange``, ``Audit.SharePoint``, ``Audit.General``, and ``DLP.All``.

   For more information about the configuration options, see the :doc:`Wazuh module for Office 365 </user-manual/reference/ossec-conf/office365-module>` reference guide.

#. Restart the Wazuh agent service to apply the changes:

   .. code-block:: console

      # systemctl restart wazuh-agent

On its first run, the module records the current time. It queries Office 365 for newer events one interval later, and Office 365 can take minutes to hours to publish an audit record.

Configuring multiple tenants
~~~~~~~~~~~~~~~~~~~~~~~~~~~~

You can configure Wazuh to monitor multiple tenants in an organization by specifying the organization's credentials (``<tenant_id>``, ``<client_id>``, ``<client_secret>``, and ``<api_type>``) in individual ``<api_auth>`` blocks.

For example, the following configuration monitors two tenants in an organization:

.. code-block:: xml

   <ossec_config>
     <office365>
       <enabled>yes</enabled>
       <interval>1m</interval>
       <curl_max_size>1M</curl_max_size>
       <only_future_events>yes</only_future_events>

       <api_auth>
         <tenant_id><YOUR_TENANT_ID_1></tenant_id>
         <client_id><YOUR_CLIENT_ID_1></client_id>
         <client_secret><YOUR_CLIENT_SECRET_1></client_secret>
         <api_type>commercial</api_type>
       </api_auth>

       <api_auth>
         <tenant_id><YOUR_TENANT_ID_2></tenant_id>
         <client_id><YOUR_CLIENT_ID_2></client_id>
         <client_secret><YOUR_CLIENT_SECRET_2></client_secret>
         <api_type>commercial</api_type>
       </api_auth>

       <subscriptions>
         <subscription>Audit.AzureActiveDirectory</subscription>
         <subscription>Audit.General</subscription>
       </subscriptions>
     </office365>
   </ossec_config>

Replace:

-  ``<YOUR_TENANT_ID_1>``, ``<YOUR_CLIENT_ID_1>``, and ``<YOUR_CLIENT_SECRET_1>`` with the organization's credentials for tenant 1.
-  ``<YOUR_TENANT_ID_2>``, ``<YOUR_CLIENT_ID_2>``, and ``<YOUR_CLIENT_SECRET_2>`` with the organization's credentials for tenant 2.

Configuring multiple subscriptions
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Wazuh pulls audit logs from the following subscription types in Office 365:

-  ``Audit.AzureActiveDirectory``: User identity management.
-  ``Audit.Exchange``: Mail and calendaring server.
-  ``Audit.SharePoint``: Web-based collaborative platform.
-  ``Audit.General``: Includes all other workloads not included in the previous content types.
-  ``DLP.All``: Data loss prevention workloads.

You can configure Wazuh to monitor multiple subscriptions in an organization's tenants by specifying the subscription type in individual ``<subscription>`` tags within the same ``<subscriptions>`` block.

Visualizing Office 365 events on the Wazuh dashboard
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Navigate to **Cloud security** > **Office 365** on the Wazuh dashboard to view your Office 365 activity. The page has three tabs: **Dashboard**, **Panel**, and **Findings**.

Dashboard
~~~~~~~~~

The **Dashboard** tab summarizes activity in your Office 365 environment, including the top actions by user, the event types, and the source IP addresses.

.. thumbnail:: /images/cloud-security/office365/dashboard-visualization-option.png
   :title: Dashboard visualization option
   :alt: Dashboard visualization option
   :align: center
   :width: 80%

Panel
~~~~~

The **Panel** tab shows the top users, client IP addresses, actions, and events in your Office 365 environment.

.. thumbnail:: /images/cloud-security/office365/office365-module-panel.png
   :title: Office 365 module panel
   :alt: Office 365 module panel
   :align: center
   :width: 80%

Findings
~~~~~~~~

The **Findings** tab lists the findings from your Office 365 environment, with the event type, user ID, event provider, and client IP address of each.

.. thumbnail:: /images/cloud-security/office365/events-visualization-option.png
   :title: Findings visualization option
   :alt: Findings visualization option
   :align: center
   :width: 80%

Use cases
---------

Detecting user sign-ins to the Azure portal
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Wazuh detects sign-ins to the Azure portal through the Microsoft Entra ID audit logs. Each sign-in appears as a finding on the Wazuh dashboard.

This use case uses a Wazuh agent installed on an Ubuntu 25.10 endpoint and enrolled in a Wazuh manager.

Ubuntu endpoint
~~~~~~~~~~~~~~~

#. Configure the Wazuh module for Office 365 on the Wazuh agent as described in :ref:`Configuring Wazuh with Office 365 APIs <office365_configuring_wazuh>`. Include ``Audit.AzureActiveDirectory`` in ``<subscriptions>``, then restart the Wazuh agent.

Microsoft Azure portal
~~~~~~~~~~~~~~~~~~~~~~

Perform the following actions to create a Microsoft Entra ID sign-in event.

#. Sign in to the `Azure portal <https://portal.azure.com>`__. A user sign-in is the activity Wazuh detects in this use case.

Wazuh dashboard
~~~~~~~~~~~~~~~

#. Navigate to **Cloud security** > **Office 365** on your Wazuh dashboard, then click the **Findings** tab to view the generated findings. Each sign-in generates a finding titled **Successful user authentication -** ``<USER_NAME>``.

   .. thumbnail:: /images/cloud-security/office365/office-365-log-in-generated-alerts.png
      :title: Office 365 log in generated findings
      :alt: Office 365 log in generated findings
      :align: center
      :width: 80%

Detecting creation and deletion of user accounts in Microsoft Entra ID
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Wazuh detects administrator activity in Microsoft Entra ID, such as creating and deleting user accounts. Each action appears as a finding on the Wazuh dashboard.

This use case uses a Wazuh agent installed on an Ubuntu 25.10 endpoint and enrolled in a Wazuh manager.

Ubuntu endpoint
~~~~~~~~~~~~~~~

#. Use the same Wazuh agent configuration as in the previous use case, with ``Audit.AzureActiveDirectory`` in ``<subscriptions>``.

Microsoft Azure portal
~~~~~~~~~~~~~~~~~~~~~~

Perform the following actions to create and delete a test user account.

#. Type **Microsoft Entra ID** in the search bar of the Azure portal, and click it to access your directory.

#. Navigate to **Users** from the side menu and click **New user** > **Create new user**.

   .. thumbnail:: /images/cloud-security/office365/azure-create-new-user.png
      :title: Azure create new user
      :alt: Azure create new user
      :align: center
      :width: 80%

#. Fill in the user's information and click the **Review + create** button to create the user.

   .. thumbnail:: /images/cloud-security/office365/azure-review-create-new-user.png
      :title: Azure review and create new user
      :alt: Azure review and create new user
      :align: center
      :width: 80%

#. Delete the user by selecting the **Display name** and clicking the **Delete** button.

   .. thumbnail:: /images/cloud-security/office365/azure-delete-user.png
      :title: Azure delete user
      :alt: Azure delete user
      :align: center
      :width: 80%

Wazuh dashboard
~~~~~~~~~~~~~~~

#. Navigate to **Cloud security** > **Office 365** on your Wazuh dashboard, then click the **Findings** tab to view the generated findings. Creating the user generates the **New user account created** finding, and deleting it generates the **User account** ``<USER_NAME>`` **deleted** finding.

   .. thumbnail:: /images/cloud-security/office365/azure-create-delete-account-alerts.png
      :title: Azure create and delete account findings
      :alt: Azure create and delete account findings
      :align: center
      :width: 80%

   .. thumbnail:: /images/cloud-security/office365/azure-create-delete-account-alerts-details.png
      :title: Azure create and delete account finding details
      :alt: Azure create and delete account finding details
      :align: center
      :width: 80%

Troubleshooting
---------------

If Office 365 findings don't appear on the Wazuh dashboard, check the following:

-  Open **Ruleset management** > **Overview**, select the **Standard** space, and search for ``o365``. The integration must be enabled. Until then, the Wazuh manager discards Office 365 events without generating findings.
-  **Module logs:** Run the following command on the Wazuh agent. The output includes ``Module Office365 started.`` when the module runs. After three consecutive failures of a tenant or subscription, the log shows a ``Sending Office365 internal message`` line with the API response.

   .. code-block:: console

      # grep "wazuh-modulesd:office365" /var/ossec/logs/ossec.log

-  **Debug output:** Add ``wazuh_modules.debug=2`` to ``/var/ossec/etc/local_internal_options.conf`` on the Wazuh agent, and restart the Wazuh agent. Remove the line when you finish.
