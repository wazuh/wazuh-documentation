.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: The Wazuh indexer is the central data store of the Wazuh platform. It indexes and stores security events, findings, vulnerability data, and system inventory.

Wazuh indexer
=============

The Wazuh indexer is the central data store of the Wazuh platform. It indexes and stores security events, findings, vulnerability data, and system inventory, and makes them searchable in near real time. Security teams use this data on the :doc:`Wazuh dashboard <wazuh-dashboard>` to investigate threats, monitor compliance, and gain visibility into their infrastructure.

The Wazuh indexer also runs threat detection. Its :doc:`detectors </user-manual/data-analysis/detectors>` apply :doc:`Sigma-based rules </user-manual/wazuh-indexer/wazuh-sigma-rules>` to identify threats, anomalies, and suspicious activity in the monitored environment. It keeps the detection content, indicators of compromise (IoCs), and vulnerability data up to date from :doc:`Wazuh Cyber Threat Intelligence (CTI) </wazuh-cti/index>`. You manage the ruleset and detectors from **Ruleset management** in the Wazuh dashboard.

You can deploy the Wazuh indexer as a single node for development and small environments. For production workloads that need high availability and horizontal scalability, deploy a multi-node cluster.

The following diagram shows a :doc:`Wazuh indexer cluster </user-manual/wazuh-indexer-cluster/index>`.

.. thumbnail:: /images/getting-started/indexer-cluster.png
   :title: Wazuh indexer
   :alt: Wazuh indexer cluster with three nodes, primary and replica shards, and an extract of a finding document
   :align: center
   :width: 80%

In a cluster, the Wazuh indexer spreads data across nodes, which protects against hardware failures and increases search capacity as you add nodes. Wazuh stores different event types in separate indices and :ref:`data streams <wazuh_indexer_indices_data_streams>`.

The Wazuh indexer also includes :doc:`alerting </user-manual/wazuh-indexer/modules/alerting>`, :doc:`notifications </user-manual/wazuh-indexer/modules/notifications>`, and :ref:`tools to manage how long it keeps data <wazuh_indexer_indices_data_stream_lifecycle>`.

Visit the :doc:`Wazuh indexer installation guide </installation-guide/wazuh-indexer/index>` to learn how to install the Wazuh indexer.
