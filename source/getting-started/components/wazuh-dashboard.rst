.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: The Wazuh dashboard is the web interface for viewing and managing Wazuh security data, ruleset content, Wazuh agents, and the Wazuh manager and Wazuh indexer.

Wazuh dashboard
===============

The Wazuh dashboard is the web interface for viewing and managing Wazuh security data. It queries the :doc:`Wazuh indexer <wazuh-indexer>` to show events, findings, and security analytics, and it calls the :doc:`Wazuh manager API </user-manual/api/index>` to manage your deployment.

You can use the Wazuh dashboard to perform the following tasks:

-  Investigate findings and events across Wazuh capabilities
-  Manage decoders, rules, and key-value databases (KVDBs), and test logs against them
-  Manage Wazuh indexer users and roles, and Wazuh manager API role-based access control (RBAC)
-  Manage Wazuh agents, agent groups, and enrollment tokens
-  Monitor and configure the Wazuh manager and the Wazuh indexer
-  Configure notifications and alerting integrations
-  Generate reports
-  Check the health status of the Wazuh components

Data visualization and analysis
-------------------------------

The Wazuh dashboard organizes security data into pages that you open from the side navigation menu. Each page combines dashboards, event tables, and filters for one area of your environment.

The **Home** > **Overview** page is the default landing page. It summarizes :doc:`Wazuh agent <wazuh-agent>` status and findings, and provides links to other pages.

.. thumbnail:: /images/getting-started/dashboard-home-overview.png
   :title: Home overview page
   :alt: Home overview page
   :align: center
   :width: 80%

.. thumbnail:: /images/getting-started/dashboard-quick-access.png
   :title: Quick access menu
   :alt: Quick access menu
   :align: center
   :width: 80%

The Wazuh pages are grouped into these menus:

-  **Endpoint security**: **Configuration Assessment**, **Malware Detection**, and **File Integrity Monitoring**
-  **Threat intelligence**: **Threat Hunting**, **MITRE ATT&CK**, **Vulnerability Detection**, **CTI Explorer**, and **CTI Feed**
-  **Security operations**: **IT Hygiene**, **Regulatory Compliance**, **Incident Response**, and **Case Management**
-  **Cloud security**: **Docker**, **Amazon Web Services**, **Google Cloud**, **GitHub**, **Office 365**, and **Microsoft Graph API**

.. thumbnail:: /images/getting-started/dashboard-menus-security-threat.png
   :title: Endpoint security and threat intelligence pages
   :alt: Endpoint security and threat intelligence pages
   :align: center
   :width: 80%

.. thumbnail:: /images/getting-started/dashboard-menus-operations-cloud.png
   :title: Security operations and cloud security pages
   :alt: Security operations and cloud security pages
   :align: center
   :width: 80%

**CTI Explorer** lets you search the indicators of compromise (IoCs) and vulnerability data that :doc:`Wazuh Cyber Threat Intelligence (CTI) </wazuh-cti/index>` delivers. **CTI Feed** shows whether this content is up to date and lets you request a sync.

.. thumbnail:: /images/getting-started/dashboard-cti-explorer.png
   :title: CTI Explorer
   :alt: CTI Explorer
   :align: center
   :width: 80%

The **Explore** menu includes **Discover**, **Dashboards**, and **Visualize**. You can use them to search raw data and build custom dashboards and charts.

.. thumbnail:: /images/getting-started/dashboard-explore-menu.png
   :title: Explore menu
   :alt: Explore menu
   :align: center
   :width: 80%

Wazuh manager and Wazuh indexer management
------------------------------------------

The Wazuh dashboard provides a user interface to manage a Wazuh deployment.

The **Server management** menu shows the status, statistics, and logs of the Wazuh manager. You can also edit its configuration, send requests to the Wazuh manager API, and manage API users and roles.

.. thumbnail:: /images/getting-started/dashboard-server-management.png
   :title: Server management menu
   :alt: Server management menu
   :align: center
   :width: 80%

The **Indexer management** menu lets you send requests to the :doc:`Wazuh indexer API </user-manual/indexer-api/index>`, manage indices, and change Wazuh indexer settings.

.. thumbnail:: /images/getting-started/dashboard-indexer-management.png
   :title: Indexer management menu
   :alt: Indexer management menu
   :align: center
   :width: 80%

The **Dashboard management** menu lets you manage the Wazuh dashboard settings and its connection to the Wazuh manager API.

.. thumbnail:: /images/getting-started/dashboard-health-check.png
   :title: Dashboard management menu and Health Check
   :alt: Dashboard management menu and Health Check
   :align: center
   :width: 80%

Ruleset management
------------------

The Wazuh dashboard provides a user interface for the ruleset content that normalizes events and detects threats. You create and edit decoders, rules, and KVDBs in the dashboard, and the Wazuh indexer stores them.

The **Ruleset management** menu has pages for integrations, decoders, KVDBs, detection rules, and the detectors that run those rules.

.. thumbnail:: /images/getting-started/dashboard-ruleset-management.png
   :title: Ruleset management menu
   :alt: Ruleset management menu
   :align: center
   :width: 80%

.. thumbnail:: /images/getting-started/dashboard-ruleset-detectors.png
   :title: Detectors
   :alt: Detectors
   :align: center
   :width: 80%

The Log test page processes a sample log and shows the result, so you can check :ref:`custom decoders <data_analysis_custom_decoders>` and rules before you rely on them.

.. thumbnail:: /images/getting-started/dashboard-log-test.png
   :title: Log test
   :alt: Log test
   :align: center
   :width: 80%

Wazuh agents management
-----------------------

The Wazuh dashboard gives you a central place to deploy, organize, and maintain Wazuh agents. You can manage Wazuh agents from enrollment to upgrade.

The Agents management menu lists your Wazuh agents and their status, and lets you manage agent groups and enrollment tokens.

.. thumbnail:: /images/getting-started/dashboard-agents-management.png
   :title: Agents management menu
   :alt: Agents management menu
   :align: center
   :width: 80%

.. thumbnail:: /images/getting-started/dashboard-enrollment-tokens.png
   :title: Enrollment tokens
   :alt: Enrollment tokens
   :align: center
   :width: 80%

For each agent group, you can edit a shared configuration that sets which Wazuh agent modules run and what they monitor.

Health checks, notifications, and alerting integrations
-------------------------------------------------------

Health Check verifies the Wazuh dashboard setup, such as its connection to the Wazuh manager API.

**Server management > Status** shows the state of the Wazuh manager daemons and the Wazuh manager node information.

.. thumbnail:: /images/getting-started/dashboard-manager-status.png
   :title: Wazuh manager status
   :alt: Wazuh manager status
   :align: center
   :width: 80%

You can also send notifications to external services, such as Slack, Jira, PagerDuty, and Shuffle. You configure the notification channels under **Explore** > **Notifications** > **Channels**.

.. thumbnail:: /images/getting-started/dashboard-notification-channels.png
   :title: Notification channels
   :alt: Notification channels
   :align: center
   :width: 80%

AI Assistant
------------

The Wazuh dashboard includes an AI Assistant that you open from the **Home** menu. It provides a chat interface where you ask security questions in plain language and get answers from your Wazuh data.

.. thumbnail:: /images/getting-started/dashboard-ai-assistant.png
   :title: AI Assistant
   :alt: AI Assistant
   :align: center
   :width: 80%

Next steps
----------

To install the Wazuh dashboard, see the :doc:`Wazuh dashboard installation guide </installation-guide/wazuh-dashboard/index>`.

To learn how to navigate and configure the Wazuh dashboard, see the :doc:`Wazuh dashboard </user-manual/wazuh-dashboard/index>` section of the user manual.
