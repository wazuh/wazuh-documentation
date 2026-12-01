.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: Learn how to add new Wazuh indexer nodes to an existing all-in-one or distributed Wazuh indexer cluster.

Adding new Wazuh indexer nodes to a cluster
===========================================

The steps on your existing deployment depend on where the root CA key is:

-  :doc:`All-in-one deployment <all-in-one-deployment>`: the Wazuh indexer, Wazuh manager, and Wazuh dashboard run on one endpoint.

-  :doc:`Distributed deployment <distributed-deployment>`: the components run on separate endpoints.

-  :doc:`New Wazuh indexer node <new-wazuh-indexer-node>`: then complete these steps on the new node.

.. note::

   For high availability, a Wazuh indexer cluster needs at least three cluster-manager-eligible nodes. Electing a cluster manager requires a majority (quorum) of the voting nodes. In a two-node cluster, only one node takes part in the vote, so if that node fails, the cluster can't elect a cluster manager and stops accepting changes. A second node adds data redundancy (replica shards) but not cluster-manager fault tolerance. Use an odd number of cluster-manager-eligible nodes, and add a third node for production deployments.

.. toctree::
   :titlesonly:
   :hidden:

   all-in-one-deployment
   distributed-deployment
   new-wazuh-indexer-node
