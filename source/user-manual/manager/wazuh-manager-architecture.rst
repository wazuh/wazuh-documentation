.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: The Wazuh manager architecture comprises core operations and data sources. Learn more about it in this section of the documentation.

Wazuh manager architecture
==========================

The Wazuh manager receives security data, turns it into structured events, and sends them to the Wazuh indexer. Two components do this work:

-  :doc:`Wazuh normalization engine </user-manual/manager/wazuh-normalization-engine>`: Decodes each event and enriches it with context and threat intelligence.
-  :doc:`Wazuh indexer connector </user-manual/manager/wazuh-indexer-connector>`: Sends events, inventory data, and vulnerability results to the Wazuh indexer.

Other :ref:`daemons <wazuh_manager_daemons>` enroll Wazuh agents, keep the cluster in sync, and serve the Wazuh manager API. These daemons communicate and work together to provide a scalable and efficient event processing platform.

Core operations
---------------

The diagram below shows the primary services and data flows within the Wazuh manager. The workflows that follow describe how security data moves through the Wazuh manager and its associated services.

.. thumbnail:: /images/manual/wazuh-server/wazuh-manager-architecture.png
   :title: Wazuh manager architecture
   :alt: Wazuh manager architecture
   :align: center
   :width: 80%

Security operations
^^^^^^^^^^^^^^^^^^^

-  **Wazuh agent registration**: Wazuh agents enroll with the Wazuh manager over HTTPS with an :ref:`enrollment token <manager_services_enrollment_tokens>`. The :ref:`enrollment service <agent_enrollment_service>` validates the request, generates a unique key for the Wazuh agent, and saves the agent record. The Wazuh manager returns the key to the Wazuh agent, which uses it to authenticate all subsequent requests.
-  **Event processing**: The Wazuh agent sends security events, such as logs and :doc:`Security Configuration Assessment (SCA) </user-manual/capabilities/sec-config-assessment/index>` scan results, to the Wazuh manager over HTTPS. The Wazuh normalization engine processes the events according to the configured :ref:`security policies <event_processing_pipeline>` and stores the results in the Wazuh indexer through the indexer connector.
-  **Inventory and vulnerability scanning**: The Wazuh agent sends :doc:`system inventory data </user-manual/capabilities/system-inventory/index>`, such as installed packages and operating system details, to the Wazuh manager, which updates the inventory in the Wazuh indexer. The Wazuh manager matches the installed software packages against CVE data from the Wazuh indexer. It stores the vulnerability state in the Wazuh indexer and sends vulnerability events to the Wazuh normalization engine.
-  **Active Response**: When an :doc:`Active Response </user-manual/capabilities/active-response/index>` monitor in the Wazuh indexer matches an event, it writes a response request to the ``wazuh-active-responses`` data stream. The Wazuh manager reads the request, and the targeted Wazuh agent runs the response on its next request. Responses include blocking an IP address or stopping a malicious process.

Management operations
^^^^^^^^^^^^^^^^^^^^^

-  **Wazuh agent upgrade**: A user sends an :doc:`upgrade request </user-manual/agent/agent-management/upgrade-agents-remotely>` through the :doc:`Wazuh manager API </user-manual/api/index>`. The Wazuh manager downloads and verifies the upgrade package, then records an upgrade task for each Wazuh agent. The Wazuh agent receives the task on its next request and downloads the package itself. To confirm the upgrade, check the Wazuh agent version.
-  **API queries**: Users or applications send an ``HTTPS`` request to the Wazuh manager API. The manager API retrieves information or performs actions by communicating with the appropriate Wazuh manager component. In a :ref:`cluster <cluster_service>`, requests are automatically routed to the correct Wazuh manager node. 
-  **Wazuh manager restart and reload**: A user sends a restart or reload request through the Wazuh manager API, which signals the appropriate daemons to restart or reload the required services.
-  **Wazuh agent deletion**: A user sends a delete request through the Wazuh manager API. The agent enrollment service removes the Wazuh agent from the :doc:`Wazuh DB </user-manual/reference/daemons/wazuh-manager-db>` and records a task to delete its documents from the Wazuh indexer. The Wazuh manager retries the deletion task until the Wazuh indexer no longer contains documents for the agent.

Cluster and state management
^^^^^^^^^^^^^^^^^^^^^^^^^^^^

-  **Cluster synchronization**: In a cluster deployment, the Wazuh manager securely synchronizes Wazuh agent registration and shared configuration data between Wazuh manager master and worker nodes.
-  **Wazuh agent monitoring**: The Wazuh manager tracks the connection status of Wazuh agents in the Wazuh DB. Wazuh agents report their status through periodic keep-alive messages. A recurring task marks a Wazuh agent as disconnected when it stops reporting for the period that the :ref:`<agents_disconnection_time> <reference_manager_agents_disconnection_time>` option of the ``<global>`` block sets (15 minutes by default).

.. _wazuh_manager_data_sources:

Data sources
------------

Wazuh collects security data from operating system logs, syslog devices, and cloud provider services. Syslog devices send their messages to a syslog relay, such as rsyslog, on an endpoint where a Wazuh agent reads them. For the supported sources and how to configure them, see :doc:`Log data collection </user-manual/capabilities/log-data-collection/index>`.
