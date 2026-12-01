.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: A Wazuh indexer cluster spreads your Wazuh data over several Wazuh indexer nodes, so it stays available when a node fails. Learn how to configure, scale, and check the health of the cluster.

Wazuh indexer cluster
=====================

A Wazuh indexer cluster spreads your Wazuh data over several Wazuh indexer nodes. Your events, findings, and endpoint state stay available when a node fails, and you add nodes as your data grows. Use at least three nodes for high availability.

This page shows how to configure a cluster, connect the other Wazuh components to it, add and remove nodes, and check its health.

.. toctree::
   :titlesonly:

   cluster-architecture-and-node-types
   required-ports
   cluster-configuration
   add-wazuh-indexer-nodes/index
   cluster-management
   removing-a-wazuh-indexer-node
   troubleshooting
