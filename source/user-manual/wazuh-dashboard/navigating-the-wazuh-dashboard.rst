.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: Learn how to navigate the Wazuh dashboard, from endpoint security and ruleset management dashboards to agents, server, indexer, and dashboard management.

Navigating the Wazuh dashboard
==============================

The Wazuh dashboard is the web interface where you monitor, investigate, and respond to the security data that Wazuh collects. It provides dashboards for endpoint security, threat intelligence, security operations, ruleset management, and cloud security. It also provides management views for Wazuh agents and the central components.

.. thumbnail:: /images/wazuh-dashboard/navigating/dashboards.png
   :align: center
   :width: 80%
   :title: Wazuh dashboard Overview
   :alt: Wazuh dashboard Overview

Dashboards
----------

Each dashboard presents prebuilt visualizations of the security, operational, and compliance data that Wazuh collects and processes.

Click **☰** to open the menu. **Home** contains **Overview** and **AI Assistant**. **Explore** contains **Discover**, **Dashboards**, **Visualize**, **Reporting**, **Alerting**, **Maps**, **Notifications**, and **Active Responses**. The following sections describe the other menu groups.

Endpoint security
^^^^^^^^^^^^^^^^^

This section of the Wazuh dashboard provides dashboards for endpoint security capabilities, including configuration assessment, malware detection, and file integrity monitoring.

.. _wazuh_dashboard_navigating_the_wazuh_dashboard_configuration_assessment:

Configuration Assessment
~~~~~~~~~~~~~~~~~~~~~~~~

This dashboard shows configuration assessment results, compliance status, failed checks, and security policy violations detected across monitored endpoints.

.. thumbnail:: /images/wazuh-dashboard/navigating/endpoint-security.png
   :align: center
   :width: 80%
   :title: Configuration Assessment
   :alt: Configuration Assessment

Malware Detection
~~~~~~~~~~~~~~~~~

This dashboard shows malware detection events, threat intelligence matches, malicious file activity, and other indicators of compromise detected on monitored endpoints.

.. thumbnail:: /images/wazuh-dashboard/navigating/endpoint-security-malware.png
   :align: center
   :width: 80%
   :title: Malware detection
   :alt: Malware detection

File Integrity Monitoring
~~~~~~~~~~~~~~~~~~~~~~~~~

This dashboard shows file activity over time, monitored file inventory, and events related to changes in monitored files and directories.

.. thumbnail:: /images/wazuh-dashboard/navigating/endpoint-security-fim.png
   :align: center
   :width: 80%
   :title: File integrity monitoring
   :alt: File integrity monitoring

Threat intelligence
^^^^^^^^^^^^^^^^^^^

This section of the Wazuh dashboard provides dashboards for threat intelligence capabilities, including threat hunting, MITRE ATT\&CK analysis, and vulnerability detection. The **CTI Explorer** and **CTI Feed** pages show the content that Wazuh Cyber Threat Intelligence (CTI) delivers and its synchronization state.

.. _wazuh_dashboard_navigating_the_wazuh_dashboard_threat_hunting:

Threat Hunting
~~~~~~~~~~~~~~

This dashboard provides visibility into security events and suspicious activity to support proactive threat investigation and analysis.

.. thumbnail:: /images/wazuh-dashboard/navigating/threat-intelligence-hunting.png
   :align: center
   :width: 80%
   :title: Threat Hunting
   :alt: Threat Hunting

.. _wazuh_dashboard_navigating_the_wazuh_dashboard_vulnerability_detection:

Vulnerability Detection
~~~~~~~~~~~~~~~~~~~~~~~

This dashboard shows detected vulnerabilities, affected endpoints, severity levels, and remediation-related information across monitored systems.

.. thumbnail:: /images/wazuh-dashboard/navigating/threat-intelligence-vuln.png
   :align: center
   :width: 80%
   :title: Vulnerability detection
   :alt: Vulnerability detection

.. _wazuh_dashboard_navigating_the_wazuh_dashboard_mitre_att_ck:

MITRE ATT\&CK
~~~~~~~~~~~~~

This dashboard maps detected security events and techniques to the MITRE ATT\&CK framework to support threat analysis and adversary behavior tracking.

.. thumbnail:: /images/wazuh-dashboard/navigating/threat-intelligence-mitre.png
   :align: center
   :width: 80%
   :title: MITRE ATT&CK
   :alt: MITRE ATT&CK

CTI Feed
~~~~~~~~

This page shows your Wazuh CTI subscription, the synchronization state of the ruleset, indicators of compromise, and vulnerability feeds, and the content delivered. Click **Check for updates** to request a synchronization.

**CTI Feed** is always in the menu. The **Subscription** panel shows the registration state, such as **Not registered**, and a **Register** button.

.. thumbnail:: /images/wazuh-dashboard/navigating/threat-intelligence-cti-feed.png
   :align: center
   :width: 80%
   :title: CTI Feed
   :alt: Threat intelligence > CTI Feed page with the Subscription panel showing Not registered and a Register button, the Feed sync panel, and the Feed content counts

CTI Explorer
~~~~~~~~~~~~

This page shows the threat intelligence content that Wazuh CTI delivers to the Wazuh indexer. The **Overview** tab shows counts of indicator of compromise (IOC) records, providers, and CVE records. It also shows the number of rules, decoders, integrations, and key-value databases (KVDBs). The **IOCs** tab breaks down the IOC catalog by malware family, tag, provider, and type. The **Vulnerabilities** tab lists the CVE records.

.. thumbnail:: /images/wazuh-dashboard/navigating/threat-intelligence-cti-explorer.png
   :align: center
   :width: 80%
   :title: CTI Explorer
   :alt: Threat intelligence > CTI Explorer Overview tab with the Check input and the IOC, provider, and CVE counts

To check one value, type a domain, URL, IP address, ``host:port``, file hash, or CVE ID, and click **Check**. A match means that the value is in the feed. To find the events that match an IOC, click **Hunt in Threat Hunting** in the result. For a CVE, the result offers **Open the record** and **Full advisory on cti.wazuh.com**.

.. thumbnail:: /images/wazuh-dashboard/navigating/threat-intelligence-cti-explorer-check.png
   :align: center
   :width: 80%
   :title: CTI Explorer check result
   :alt: Threat intelligence > CTI Explorer with a CVE ID typed in the Check input and the matching record in the result

Security operations
^^^^^^^^^^^^^^^^^^^

This section shows the Case Management, IT Hygiene, Regulatory Compliance, and Incident Response dashboards.

.. _wazuh_dashboard_navigating_the_wazuh_dashboard_case_management:

Case Management
~~~~~~~~~~~~~~~

This dashboard shows investigation cases by status, severity, and priority on its **Cases** tab.

.. thumbnail:: /images/wazuh-dashboard/navigating/security-operations-case-management.png
   :align: center
   :width: 80%
   :title: Case Management
   :alt: Case Management dashboard, Cases tab, with the Cases by status, Cases by severity, and Cases by priority panels and the cases table

IT Hygiene
~~~~~~~~~~

This dashboard shows IT hygiene data, including system inventory information, installed packages, running processes, open ports, and detected vulnerabilities across monitored endpoints.

.. thumbnail:: /images/wazuh-dashboard/navigating/security-operations-it-hygiene.png
   :align: center
   :width: 80%
   :title: IT Hygiene
   :alt: IT Hygiene

.. _wazuh_dashboard_navigating_the_wazuh_dashboard_regulatory_compliance:

Regulatory Compliance
~~~~~~~~~~~~~~~~~~~~~

This dashboard shows compliance monitoring data mapped to regulatory frameworks: PCI DSS, CMMC, FedRAMP, GDPR, HIPAA, ISO 27001, NIS2, NIST 800-53, NIST 800-171, and TSC.

.. thumbnail:: /images/wazuh-dashboard/navigating/security-operations-compliance.png
   :align: center
   :width: 80%
   :title: Regulatory compliance
   :alt: Regulatory compliance

.. _wazuh_dashboard_navigating_the_wazuh_dashboard_incident_response:

Incident Response
~~~~~~~~~~~~~~~~~

This dashboard shows incident response activity, including the actions that active response scripts perform on monitored endpoints. The image below shows the **Responses** tab with the responses recorded after an active response script ran on a monitored endpoint.

.. thumbnail:: /images/wazuh-dashboard/navigating/security-operations-incident-response.png
   :align: center
   :width: 80%
   :title: Incident response
   :alt: Incident response

Cloud security
^^^^^^^^^^^^^^

This section shows dashboards for monitoring cloud workloads, cloud service activity, security events, and compliance data across supported cloud platforms and services, including Docker, Amazon Web Services (AWS), Google Cloud, GitHub, Office 365, and Microsoft Graph API.

.. thumbnail:: /images/wazuh-dashboard/navigating/cloud-security.png
   :align: center
   :width: 80%
   :title: Cloud security
   :alt: Cloud security

.. _wazuh_dashboard_navigating_the_wazuh_dashboard_ruleset_management:

Ruleset management
^^^^^^^^^^^^^^^^^^

The **Ruleset management** section provides a centralized interface for managing integrations, decoders, key-value databases (KVDBs), detectors, and detection rules. It also includes a log test tool for testing Wazuh rules and decoders directly from the Wazuh dashboard.

.. thumbnail:: /images/wazuh-dashboard/navigating/ruleset-management.png
   :align: center
   :width: 80%
   :title: Ruleset management
   :alt: Ruleset management

Overview
~~~~~~~~

The **Overview** page lists the integrations in the space you select in **Space** (Draft, Test, Custom, or Standard), with their status and associated metadata. An :ref:`integration <dashboard_configurations_integration>` is the top-level organizational unit in Ruleset management that groups related decoders, KVDBs, and rules for a specific log source or use case.

.. thumbnail:: /images/wazuh-dashboard/navigating/integrations.png
   :align: center
   :width: 80%
   :title: Overview
   :alt: Overview

Decoders
~~~~~~~~

The **Decoders** section allows users to query existing decoders and manage custom decoders.

.. thumbnail:: /images/wazuh-dashboard/navigating/decoders.png
   :align: center
   :width: 80%
   :title: Decoders
   :alt: Decoders page of Ruleset management

KVDBs
~~~~~

The **KVDBs** section allows users to query existing Key-Value Databases and manage custom KVDBs. A KVDB is a lookup table that can be referenced in the decoder or rule logic to enrich events with additional context. KVDB lists can act as either allow or deny lists.

.. thumbnail:: /images/wazuh-dashboard/navigating/kvdb.png
   :align: center
   :width: 80%
   :title: KVDBs
   :alt: KVDBs

Detectors
~~~~~~~~~

The **Detectors** section allows users to query existing detectors and manage custom detectors. A :ref:`Detector <dashboard_configurations_detectors>` connects detection rules to a specific data source (an index or alias) and runs continuously to identify security findings. This allows organizations to apply specific detection logic to selected log sources for continuous threat monitoring.

.. thumbnail:: /images/wazuh-dashboard/navigating/detectors.png
   :align: center
   :width: 80%
   :title: Detectors
   :alt: Detectors page of Ruleset management

Rules
~~~~~

The **Rules** section allows users to query existing rules and manage custom rules.

.. thumbnail:: /images/wazuh-dashboard/navigating/rules.png
   :align: center
   :width: 80%
   :title: Rules
   :alt: Rules page of Ruleset management

Log test
~~~~~~~~

The Wazuh **Log test** tool allows users to test Wazuh rules and decoders from the Wazuh dashboard.

.. thumbnail:: /images/wazuh-dashboard/navigating/log-test.png
   :align: center
   :width: 80%
   :title: Log test
   :alt: Log test

Agents management
^^^^^^^^^^^^^^^^^

The **Agents management** section provides the **Summary**, **Groups**, and **Enrollment tokens** views for managing Wazuh agents.

.. thumbnail:: /images/wazuh-dashboard/navigating/agents-management.png
   :align: center
   :width: 80%
   :title: Agents management
   :alt: Agents management

Summary
~~~~~~~

This section provides an overview of monitored endpoints and agent management options. It lists every enrolled Wazuh agent with its IP address, group membership, operating system, version, and connection status.

You can view endpoint details, deploy Wazuh agents, organize them into groups, remove agents, upgrade agents, and perform actions on individual agents.

.. thumbnail:: /images/wazuh-dashboard/navigating/endpoints-summary.png
   :align: center
   :width: 80%
   :title: Endpoints summary
   :alt: Endpoints summary

Groups
~~~~~~

This section describes how to manage agent groups from the Wazuh dashboard. An agent group organizes Wazuh agents that share a common purpose, such as a platform, location, or workload. Each group has a shared configuration that applies to every agent in the group.

You can create groups, assign agents to one or more groups, and edit each group's shared configuration. To learn how shared configuration works, see :doc:`Grouping agents </user-manual/agent/agent-management/grouping-agents>`.

.. thumbnail:: /images/wazuh-dashboard/navigating/endpoint-groups.png
   :align: center
   :width: 80%
   :title: Endpoint groups
   :alt: Endpoint groups

Enrollment tokens
~~~~~~~~~~~~~~~~~

This section describes how to manage enrollment tokens from the Wazuh dashboard. An enrollment token is a credential that a Wazuh 5.x agent uses to enroll with the Wazuh manager. By default, a token can enroll any number of agents. To limit it, set **Enrollments allowed** when you create the token.

You can create a token when deploying a new Wazuh agent, list active tokens, and revoke tokens that are no longer needed. To enroll a Wazuh agent with a token, see :doc:`Wazuh agent enrollment </user-manual/agent/agent-enrollment/index>`.

.. thumbnail:: /images/wazuh-dashboard/navigating/enrollment-tokens.png
   :align: center
   :width: 80%
   :title: Enrollment tokens
   :alt: Enrollment tokens

Server management
^^^^^^^^^^^^^^^^^

The **Server management** section provides options for managing the Wazuh manager and its security configuration. It includes **Status**, **Statistics**, **Logs**, **Settings**, **Dev Tools**, and **API access control**. Statistics shows Wazuh manager event-processing metrics, such as bytes and events received, events processed and dropped, events per second, and queue usage.

.. thumbnail:: /images/wazuh-dashboard/navigating/server-management.png
   :align: center
   :width: 80%
   :title: Server management
   :alt: Server management

Status
~~~~~~

Users can view the status of different Wazuh daemons, the overall Wazuh agent status, Wazuh manager information, and more.

.. thumbnail:: /images/wazuh-dashboard/navigating/status.png
   :align: center
   :width: 80%
   :title: Status
   :alt: Status page of Server management

Logs
~~~~

The **Logs** page shows the Wazuh manager log, ``/var/wazuh-manager/logs/wazuh-manager.log``. You can filter it by daemon, log level, and node, and turn on **Realtime** to follow new entries.

.. thumbnail:: /images/wazuh-dashboard/navigating/logs.png
   :align: center
   :width: 80%
   :title: Logs
   :alt: Logs page of Server management

Settings
~~~~~~~~

Users can modify the Wazuh manager configuration file located at ``/etc/wazuh-manager/wazuh-manager.conf`` from the Wazuh dashboard.

.. thumbnail:: /images/wazuh-dashboard/navigating/settings.png
   :align: center
   :width: 80%
   :title: Settings
   :alt: Settings page of Server management

Dev Tools
~~~~~~~~~

This section allows users to send queries using the Wazuh manager API. It can be used to retrieve information and perform operations related to agent management, security configuration, cluster management, file integrity monitoring, security events, inventory data, vulnerabilities, and other Wazuh platform features.

.. thumbnail:: /images/wazuh-dashboard/navigating/dev-tools.png
   :align: center
   :width: 80%
   :title: Dev Tools
   :alt: Dev Tools

API access control
~~~~~~~~~~~~~~~~~~

This section provides role-based access control (RBAC) configuration options for the Wazuh platform. It allows administrators to manage Wazuh manager API users, roles, role mappings, and policies used to control access to Wazuh resources and features.

.. thumbnail:: /images/wazuh-dashboard/navigating/users-security.png
   :align: center
   :width: 80%
   :title: API access control - Users
   :alt: API access control - Users

The **Roles** tab shows the existing roles alongside the policies assigned to those roles. It also includes the option for creating roles.

.. thumbnail:: /images/wazuh-dashboard/navigating/roles-security.png
   :align: center
   :width: 80%
   :title: API access control - Roles
   :alt: API access control - Roles

The **Policies** tab shows the policies that define the actions that can be performed by Wazuh manager API users. These policies are assigned to roles.

.. thumbnail:: /images/wazuh-dashboard/navigating/policies-security.png
   :align: center
   :width: 80%
   :title: API access control - Policies
   :alt: API access control - Policies

The **Roles mapping** tab gives Wazuh roles to the users who sign in to the Wazuh dashboard. Each role mapping gives its roles to the users who match its rules, such as a user name, backend role, or indexer role.

.. thumbnail:: /images/wazuh-dashboard/navigating/roles-mapping-security.png
   :align: center
   :width: 80%
   :title: API access control - Roles mapping
   :alt: API access control - Roles mapping

Indexer management
^^^^^^^^^^^^^^^^^^

The Wazuh indexer is a scalable search and analytics engine that stores and indexes events forwarded by the Wazuh manager, enabling near real-time data analysis. It manages threat intelligence updates, including decoders, detection rules, vulnerability feeds, and Indicators of Compromise (IoCs) from the Wazuh Cyber Threat Intelligence (CTI) platform.

.. thumbnail:: /images/wazuh-dashboard/navigating/indexer-management.png
   :align: center
   :width: 80%
   :title: Indexer management
   :alt: Indexer management

Index Management
~~~~~~~~~~~~~~~~

The **Index Management** section provides tools for managing the storage, organization, and lifecycle of data in the Wazuh indexer. It allows users to create and manage state management policies, indices, data streams, templates, aliases, rollup jobs, and transform jobs. Please see the :doc:`Wazuh indexer </user-manual/wazuh-indexer/index>` documentation to find out more.

.. thumbnail:: /images/wazuh-dashboard/navigating/index-snapshot-management.png
   :align: center
   :width: 80%
   :title: Index management
   :alt: Index management

Snapshot Management
~~~~~~~~~~~~~~~~~~~

The **Snapshot Management** section provides tools for creating, storing, and managing backups of data in the Wazuh indexer. It allows users to configure snapshot policies for automated backups, view and manage existing snapshots, and configure snapshot repositories where snapshots are stored.

.. thumbnail:: /images/wazuh-dashboard/navigating/snapshot-management.png
   :align: center
   :width: 80%
   :title: Snapshot management
   :alt: Snapshot management

Users and data access
~~~~~~~~~~~~~~~~~~~~~

This section includes the configuration for access to Wazuh resources based on the roles and permissions assigned to the users. Please see the :doc:`Wazuh RBAC </user-manual/user-administration/rbac>` documentation to find out more.

.. thumbnail:: /images/wazuh-dashboard/navigating/security-indexer.png
   :align: center
   :width: 80%
   :title: Users and data access
   :alt: Users and data access

Dev Tools
~~~~~~~~~

This section allows users to send queries using the Wazuh indexer API. It can be used for indexer operations such as cluster management, querying index data, troubleshooting issues, and debugging errors.

.. thumbnail:: /images/wazuh-dashboard/navigating/dev-tools2.png
   :align: center
   :width: 80%
   :title: Dev Tools - Indexer
   :alt: Dev Tools - Indexer

Settings
~~~~~~~~

This section allows you to enable or disable indexing of raw events into the ``wazuh-events-raw-v5`` indices. These indices store all events received from the Wazuh manager regardless of whether they trigger an alert. To hide this setting, add ``index-raw-events`` to ``wazuh.disabledSettings`` in ``/etc/wazuh-dashboard/opensearch_dashboards.yml`` on the Wazuh dashboard server. The default is an empty list, and ``index-raw-events`` is the only accepted value.

.. thumbnail:: /images/wazuh-dashboard/navigating/settings-indexer.png
   :align: center
   :width: 80%
   :title: Settings - Indexer
   :alt: Settings - Indexer

Dashboard management
^^^^^^^^^^^^^^^^^^^^

The **Dashboard management** section includes **Dashboards Management**, **Server API**, **About**, and **Health Check**. Dashboards Management includes the options for creating and managing index patterns, data sources, saved objects, and advanced settings. Server API shows the Wazuh manager API connection that the Wazuh dashboard uses and its status. About shows the Wazuh dashboard version. Health Check shows the results of the checks the Wazuh dashboard runs on its saved objects, index patterns, and Wazuh manager API connection.

In ``/etc/wazuh-dashboard/opensearch_dashboards.yml`` file of the Wazuh dashboard server, ``wazuh_core.healthCheckCertificateExpiryWarningDays`` sets how many days before a certificate expires **Health Check** shows a warning. The default is 30. ``wazuh_core.healthCheckCertificateExpiryCriticalDays`` sets how many days before expiry it shows an error. The default is 7, and the value must be lower than the warning value.

.. thumbnail:: /images/wazuh-dashboard/navigating/dashboards-management.png
   :align: center
   :width: 80%
   :title: Dashboard management
   :alt: Dashboard management

Data sources
~~~~~~~~~~~~

The Data sources section allows you to manage direct query data source connections.

.. thumbnail:: /images/wazuh-dashboard/navigating/data-sources.png
   :align: center
   :width: 80%
   :title: Data sources
   :alt: Data sources

Saved Objects
~~~~~~~~~~~~~

The Saved Objects section allows users to query, import, and export existing saved objects.

.. thumbnail:: /images/wazuh-dashboard/navigating/saved-objects.png
   :align: center
   :width: 80%
   :title: Saved objects
   :alt: Saved objects

Advanced settings
~~~~~~~~~~~~~~~~~

The **Advanced Settings** section provides options for customizing the behavior and appearance of the Wazuh dashboard. The settings are grouped into General, Appearance, Discover, Notifications, Reporting, Search, Timeline, VisBuilder, and Visualization. These settings help tailor the dashboard to specific monitoring, analysis, and operational requirements.

The **General** group includes **Check for updates** (``check_updates.enabled``), which replaces ``wazuh.updates.disabled`` of Wazuh 4.x. When it is on, the Wazuh dashboard checks for available updates and shows the update notifications. The default is off (``false``), so no check is done.

The ``timeout`` setting sets how long, in milliseconds, the Wazuh dashboard waits for a Wazuh manager API response. The default is ``20000``, and values under ``1500`` are ignored.

The ``reports.csv.maxRows`` setting caps the rows of a CSV report. The default is ``10000``. A higher value also needs a higher ``index.max_result_window`` on the Wazuh indexer.

The ``enrollment.dns``, ``enrollment.port``, and ``enrollment.path`` settings build the agent deployment command. All three are empty by default, so the agent defaults apply: port ``1517`` and path prefix ``/wazuh-manager/``.

.. thumbnail:: /images/wazuh-dashboard/navigating/advanced-settings.png
   :align: center
   :width: 80%
   :title: Advanced settings
   :alt: Advanced settings