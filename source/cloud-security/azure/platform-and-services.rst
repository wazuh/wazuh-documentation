.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: The Wazuh module for Azure and the Wazuh module for Microsoft Graph collect Microsoft Azure logs and Microsoft Graph data on a Wazuh agent. Learn the prerequisites, dependencies, and credentials they need.

Monitoring Microsoft Azure platform and services
==================================================

`Microsoft Azure Monitor Logs <https://docs.microsoft.com/en-us/azure/azure-monitor/logs/data-platform-logs>`__ collects and organizes logs and performance data from monitored resources, including Azure services, virtual machines, and applications. The Wazuh module for Azure retrieves this data through the Azure Log Analytics REST API or directly from a Microsoft Azure Storage account.

The Wazuh module for Azure and the Wazuh module for Microsoft Graph run on the Wazuh agent. Configure them on a Wazuh agent that can reach Microsoft Azure. The Wazuh module for Azure runs on Linux and other Unix-like agents. The Wazuh module for Microsoft Graph also runs on Windows agents.

This section focuses on:

-  :doc:`Microsoft Azure Log Analytics <platform-and-services/log-analytics>`
-  :doc:`Microsoft Azure Storage <platform-and-services/storage>`
-  :doc:`Microsoft Graph <platform-and-services/graph>`

The Wazuh module for Azure requires dependencies and credentials to access your Microsoft Azure logs. Review the `Prerequisites`_ section before proceeding.

.. _azure_platform_and_services_prerequisites:

Prerequisites
-------------

Microsoft Azure
^^^^^^^^^^^^^^^

Make sure the following resources exist in your Microsoft Azure environment:

-  For Microsoft Azure Log Analytics and Microsoft Azure Storage, an active Microsoft Azure subscription.
-  A Microsoft Entra ID (formerly Azure Active Directory) tenant and an account with sufficient administrator rights to grant admin consent when registering applications. Every integration below requires this.
-  For Microsoft Azure Log Analytics, a Log Analytics workspace.
-  For Microsoft Azure Storage, a storage account.
-  For the Microsoft 365 Defender for Office 365 use case, a Microsoft 365 license that includes Defender for Office 365.
-  For the Microsoft Intune integration, a Microsoft Intune license, with devices enrolled and managed.

Without these resources, application registration and permission grants can succeed while the underlying Microsoft service still returns no data.

Wazuh
^^^^^

.. _azure_enable_integration:

.. _azure_platform_and_services_enable_the_microsoft_azure_integration:

Enable the Microsoft Azure integration
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

The **azure** integration is disabled by default. Enable it before you configure the Wazuh module for Azure or the Wazuh module for Microsoft Graph. While the integration is disabled, the Wazuh manager receives the Azure events but discards them without generating findings.

#. On the Wazuh dashboard, navigate to **Ruleset management** > **Overview** and make sure you are in the **Standard** space.

#. Search for ``azure`` and select the integration named **azure**.

   .. thumbnail:: /images/cloud-security/azure/ruleset-management-search-azure.png
      :alt: Ruleset Management Overview in the Wazuh dashboard, with azure entered in the integrations search field
      :align: center
      :width: 80%

#. On the integration page, click **Actions** > **Enable**. The change can take a few minutes to apply.

   .. thumbnail:: /images/cloud-security/azure/enable-azure-integration.png
      :alt: Actions menu with Enable highlighted on the azure integration page of Ruleset Management in the Wazuh dashboard
      :align: center
      :width: 80%

Python
~~~~~~

The Wazuh module for Azure supports Python 3.8 to 3.15.

On Amazon Linux 2, the ``python3`` package installs Python 3.7. To install Python 3.8 there, run ``amazon-linux-extras enable python3.8``, ``yum clean metadata``, and ``yum install python38``. Create a virtual environment with ``python3.8 -m venv <PATH_TO_YOUR_VIRTUAL_ENVIRONMENT>``, and install the libraries below with its ``pip3``. Then set the shebang of ``/var/ossec/wodles/azure/azure-logs`` on the Wazuh agent to ``#!<PATH_TO_YOUR_VIRTUAL_ENVIRONMENT>/bin/python3``.

If you don't have Python 3 installed, run the following command on your monitored endpoint.

.. tabs::

   .. group-tab:: APT

      .. code-block:: console

         # apt-get update && apt-get install python3

   .. group-tab:: Yum

      .. code-block:: console

         # yum update && yum install python3

You can install the required modules with ``pip``, the Python package manager. Run the following command on your endpoint if pip is not installed:

.. tabs::

   .. group-tab:: APT

      .. code-block:: console

         # apt-get update && apt-get install python3-pip

   .. group-tab:: Yum

      .. code-block:: console

         # yum update && yum install python3-pip

We recommend using pip 19.3 or later to simplify dependency installation. Run this command to check your pip version.

.. code-block:: console

   # pip3 --version

An example output is as follows.

.. code-block:: none
   :class: output

   pip 22.0.2 from /usr/lib/python3/dist-packages/pip (python 3.10)

If your pip version is less than 19.3, run the following command to upgrade the version.

.. tabs::

   .. group-tab:: Python 3.8-3.10

      .. code-block:: console

         # pip3 install --upgrade pip

   .. group-tab:: Python 3.11 - 3.15

      .. code-block:: console

         # pip3 install --upgrade pip --break-system-packages

      .. note::

         This command modifies the default externally managed Python environment. See the `PEP 668 <https://peps.python.org/pep-0668/>`__ description for more information.

         To prevent this modification, run ``pip3 install --upgrade pip`` within a virtual environment. You must update the shebang of the ``/var/ossec/wodles/azure/azure-logs`` Python script to point to the interpreter in your virtual environment. For example, ``#!/<PATH_TO_YOUR_VIRTUAL_ENVIRONMENT>/bin/python3``.

Azure Blob Storage client library for Python
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

You need the libraries below to set up your Wazuh agent endpoint and monitor your Microsoft Azure platform and services. We recommend creating a `virtual Python environment <https://docs.python.org/3/library/venv.html>`__ for these installations.

.. tabs::

   .. group-tab:: Python 3.8-3.10

      .. code-block:: console

         # pip3 install --ignore-installed azure-storage-blob==12.20.0 azure-storage-common==2.1.0 azure-common==1.1.25 cryptography==3.3.2 cffi==1.14.4 pycparser==2.20 six==1.14.0 python-dateutil==2.8.1 requests==2.25.1 certifi==2022.12.07 chardet==3.0.4 idna==2.9 urllib3==1.26.18 SQLAlchemy==2.0.23 pytz==2020.1

   .. group-tab:: Python 3.11

      .. code-block:: console

         # pip3 install --break-system-packages --ignore-installed azure-core==1.38.0 azure-storage-blob==12.20.0 python-dateutil==2.8.1 requests==2.33.1 SQLAlchemy==2.0.23 pytz==2020.1

      If you use a virtual environment, remove the ``--break-system-packages`` parameter from the above command.

   .. group-tab:: Python 3.12 to 3.15

      #. Install the system-level package ``libffi``.

         .. tabs::

            .. group-tab:: APT

               .. code-block:: console

                  # apt-get update && apt-get install -y libffi-dev build-essential python3-dev

            .. group-tab:: Yum

               .. code-block:: console

                  # yum update && yum install -y libffi-devel

      #. Install the Python packages.

         .. code-block:: console

            # pip3 install --break-system-packages --ignore-installed azure-core==1.38.0 azure-storage-blob==12.20.0 requests==2.33.1 SQLAlchemy==2.0.23 python-dateutil==2.8.1 pytz==2020.1

      If you use a virtual environment, remove the ``--break-system-packages`` parameter from the above command.

.. note::

   Install the required dependencies before configuring the Wazuh module for Azure.

.. _configure_azure_credentials:

Authentication
~~~~~~~~~~~~~~

The :doc:`Wazuh module for Azure </user-manual/reference/ossec-conf/wodle-azure-logs>` needs credentials for each service it reads:

-  Access credentials for Microsoft Graph and Azure Log Analytics
-  Access credentials for Microsoft Azure Storage

The following sections explain how to create these credentials.

.. _graph_and_log_analytics_credentials:

Get access credentials for Microsoft Graph and Azure Log Analytics
""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""

You need valid ``application_id`` and ``application_key`` values to authenticate the connection from the Wazuh module for Azure.

Follow the steps below to obtain an ``application_id`` and ``application_key``:

#. Register the application first, as :ref:`Create the application <azure_log_analytics_create_application>` describes for Microsoft Azure Log Analytics or for Microsoft Graph. Then go to **Microsoft Entra ID > App registrations** and select it.

   .. thumbnail:: /images/cloud-security/azure/navigate-to-registered-application.png
      :alt: Registered application selected on the Microsoft Entra ID App registrations page in the Azure portal
      :align: center
      :width: 80%

#. Go to the **Certificates & secrets** section of the chosen application, then generate a secret key by selecting **New client secret**.

   .. thumbnail:: /images/cloud-security/azure/new-client-secret.png
      :alt: New client secret button on the registered app Certificates & secrets page in the Azure portal
      :align: center
      :width: 80%

#. Give the key a descriptive name and specify the duration for which the key remains active, then select **Add**.

   .. thumbnail:: /images/cloud-security/azure/add-client-secret.png
      :alt: Add a client secret panel in the Azure portal, with description and expiry fields and the Add button
      :align: center
      :width: 80%

#. Copy the ``Value`` and the ``Secret ID``. Store these values securely, as you can view them only once. The ``Value`` is the ``application_key``.

   .. thumbnail:: /images/cloud-security/azure/copy-client-secret.png
      :alt: New client secret Value and Secret ID listed on the Certificates & secrets page in the Azure portal
      :align: center
      :width: 80%

#. Copy the ``application_id`` value for your registered application from the **Overview** section.

   .. thumbnail:: /images/cloud-security/azure/copy-client-secret2.png
      :alt: Application (client) ID in the Essentials section of the registered app Overview page in the Azure portal
      :align: center
      :width: 80%

.. _getting_access_credentials:

Get access credentials for Microsoft Azure Storage
""""""""""""""""""""""""""""""""""""""""""""""""""

Microsoft Azure Storage requires valid ``account_name`` and ``account_key`` values. You can obtain them in the **Access keys** section of **Storage accounts** in your Azure environment. Follow the Microsoft guide to `create a storage account <https://learn.microsoft.com/en-us/azure/storage/common/storage-account-create?tabs=azure-portal>`__.

The section below shows the steps to retrieve the Microsoft Azure Storage account key.

#. Go to the **Storage accounts** section of your Microsoft Azure environment and select the account of interest.

   .. thumbnail:: /images/cloud-security/azure/select-storage-account.png
      :alt: Storage account selected in the Storage accounts list in the Azure portal
      :align: center
      :width: 80%

#. Navigate to **Access keys** located on the left pane to access the ``account_name`` and ``account_key`` values.

   .. thumbnail:: /images/cloud-security/azure/navigate-to-access-keys.png
      :alt: Storage account Access keys page in the Azure portal, with the storage account name and key highlighted
      :align: center
      :width: 80%

.. _wazuh_azure_authentication_file:

Configure the Wazuh agent for Microsoft Azure
"""""""""""""""""""""""""""""""""""""""""""""

To authenticate your Microsoft Azure environment to Wazuh, store your credentials in a file in the format ``field = value``.

#. Create the credentials directory if it doesn't already exist:

   .. code-block:: console

      # mkdir -p /var/ossec/wodles/credentials

#. Create the credentials file for your service inside that directory, using the ``field = value`` format. Use one file per service, for example log_analytics, graph, or storage, and use the same file name in the <auth_path> option of the service configuration:

   The fields expected in the credentials file depend on the type of service or activity you are monitoring.

   -  **Microsoft Azure Log Analytics and Graph**

      The file must contain only two lines, one for the ``application_id`` and another for the ``application_key`` obtained previously:

      .. code-block:: ini

         application_id = <YOUR_APPLICATION_ID>
         application_key = <YOUR_APPLICATION_KEY>

   -  **Microsoft Azure Storage**

      The file must contain only two lines, one for the ``account_name`` and the other one for the ``account_key`` obtained previously:

      .. code-block:: ini

         account_name = <YOUR_ACCOUNT_NAME>
         account_key = <YOUR_ACCOUNT_KEY>

#. Restrict the file so that only the root user can write it and the wazuh group can read it. Replace ``<CREDENTIALS_FILE>`` with the file name you used in the previous step, for example ``log_analytics``:

   .. code-block:: console

      # chown root:wazuh /var/ossec/wodles/credentials/<CREDENTIALS_FILE>
      # chmod 640 /var/ossec/wodles/credentials/<CREDENTIALS_FILE>

#. Add the configuration of your service to the ``/var/ossec/etc/ossec.conf`` file of the Wazuh agent, as its section shows: Microsoft Azure Log Analytics, Microsoft Azure Storage, or Microsoft Graph. Set the ``<auth_path>`` option to the file from step 2.

   .. code-block:: xml
      :emphasize-lines: 6, 17, 21, 27

      <wodle name="azure-logs">
        <disabled>no</disabled>
        <run_on_start>yes</run_on_start>

        <log_analytics>
            <auth_path>/var/ossec/wodles/credentials/<LOG_ANALYTICS_CREDENTIALS></auth_path>
            <tenantdomain><YOUR_TENANT_DOMAIN></tenantdomain>
            <request>
                <tag>azure-auditlogs</tag>
                <query>AuditLogs</query>
                <workspace><WORKSPACE_ID></workspace>
                <time_offset>1d</time_offset>
            </request>
        </log_analytics>

        <graph>
          <auth_path>/var/ossec/wodles/credentials/<GRAPH_CREDENTIALS></auth_path>
          <tenantdomain><YOUR_TENANT_DOMAIN></tenantdomain>
          <request>
              <tag>microsoft-entra_id</tag>
              <query>auditLogs/directoryAudits</query>
              <time_offset>1d</time_offset>
          </request>
        </graph>

        <storage>
            <auth_path>/var/ossec/wodles/credentials/<STORAGE_CREDENTIALS></auth_path>
            <container name="insights-logs-auditlogs">
                <blobs>.json</blobs>
                <content_type>json_inline</content_type>
                <time_offset>24h</time_offset>
            </container>
        </storage>
      </wodle>

   You can add more than one ``request`` block simultaneously in the same configuration. The Wazuh module for Azure processes each request sequentially. The above configuration is an example. It includes Microsoft Azure Log Analytics, Graph, and Storage configuration blocks.

#. Restart the Wazuh agent to apply the configuration changes:

   .. code-block:: console

      # systemctl restart wazuh-agent

#. Check the Wazuh agent log for the Wazuh module for Azure. Each configured service logs a line when its collection starts and another when it finishes, such as ``Finished Log Analytics collection for the domain '<YOUR_TENANT_DOMAIN>'.`` A failed request logs a warning instead:

   .. code-block:: console

      # grep azure-logs /var/ossec/logs/ossec.log

For more information on ``<auth_path>``, look at the :doc:`Wazuh module for Azure </user-manual/reference/ossec-conf/wodle-azure-logs>` reference page.

The Wazuh module for Azure keeps track of the logs it has already collected and doesn't collect them again. The first run of each request or container collects the logs from the period set in ``<time_offset>``, or from 00:00 UTC of the current day if ``<time_offset>`` isn't set. Later runs collect only the logs that are newer than the last log collected. If you increase ``<time_offset>``, the next run also collects the older logs in the new period that it hasn't collected yet.

To collect logs again, including logs already collected, run the ``/var/ossec/wodles/azure/azure-logs`` script manually with the ``--reparse`` option. For Log Analytics and Graph requests, it collects every log from the period set with the time offset option. For Storage containers, it collects every blob in the container. Reparsing generates duplicate findings. For example, the following command collects the Log Analytics audit logs of the last 7 days again:

.. code-block:: console

   # /var/ossec/wodles/azure/azure-logs --log_analytics --la_auth_path /var/ossec/wodles/credentials/<LOG_ANALYTICS_CREDENTIALS> --la_tenant_domain <YOUR_TENANT_DOMAIN> --la_tag azure-auditlogs --la_query "AuditLogs" --workspace <WORKSPACE_ID> --la_time_offset 7d --reparse

If the Wazuh agent reaches the internet through a proxy, set the ``HTTPS_PROXY`` environment variable for the Wazuh agent service. The Wazuh module for Azure sends its Log Analytics, Graph, and Storage requests through that proxy. Create the ``/etc/systemd/system/wazuh-agent.service.d/proxy.conf`` file with the following content. Replace ``<PROXY_ADDRESS>`` and ``<PROXY_PORT>`` with your proxy values. Then run ``systemctl daemon-reload`` and restart the Wazuh agent. The variable applies to every module of the Wazuh agent.

.. code-block:: ini

   [Service]
   Environment="HTTPS_PROXY=http://<PROXY_ADDRESS>:<PROXY_PORT>"

.. toctree::
   :hidden:

   platform-and-services/log-analytics
   platform-and-services/storage
   platform-and-services/graph
