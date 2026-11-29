.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: Learn how the wazuh-manager-clusterd daemon connects the master and worker nodes of a Wazuh manager cluster and which tasks it runs.

How the Wazuh manager cluster works
===================================

Each worker node keeps one connection open to the master node, and the nodes stay in sync over it. This section explains why the master node refuses a worker node and where each node logs cluster activity.

Cluster connections
-------------------

Each worker node opens its own connection to the master node using the address specified in ``<nodes><node>`` and the port specified in ``<port>``. The master node accepts these connections and pushes data to workers over them. A problem with one worker node does not affect the connections or synchronization of other workers.

When a worker node connects, the master node checks its name, cluster name, and Wazuh version, and refuses a worker node that breaks a rule. For the rules and their error codes, see :ref:`Requirements for a new node <wazuh_manager_cluster_requirements_for_a_new_node>`.

The master node doesn't register a refused worker node, so ``cluster_control -l`` never lists it. If a worker node uses a different key, the master node cannot decrypt its messages. It logs error ``3025`` and closes the connection. If the master node closes the connection before the handshake completes three times in a row, the worker node logs a warning. A worker node that loses its connection retries every 10 seconds.


.. thumbnail:: /images/manual/wazuh-server/server-cluster-diagram.png
   :title: Wazuh manager cluster diagram
   :alt: Wazuh manager cluster diagram
   :align: center
   :width: 80%

Periodic tasks
--------------

The daemon runs independent tasks on each node. These tasks use fixed intervals that you cannot change through the configuration. The Task column gives the name that each task logs in ``/var/wazuh-manager/logs/cluster.log``.

+---------------------------------------+-------------+--------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------+
| **Task**                              | **Runs on** | **Interval**                   | **Purpose**                                                                                                                                         |
+=======================================+=============+================================+=====================================================================================================================================================+
| Keep Alive                            | Worker node | 60 s                           | Sends a keep-alive message to the master node. After two failed attempts in a row, the worker node disconnects.                                     |
+---------------------------------------+-------------+--------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------+
| Keep alive                            | Master node | 60 s                           | Closes the connection of a worker node that sent no keep-alive message for 120 s.                                                                   |
+---------------------------------------+-------------+--------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------+
| Integrity check, Integrity sync       | Worker node | 9 s                            | Sends the metadata of the synchronized files to the master node. The master node returns the files that are missing, different, or extra.           |
+---------------------------------------+-------------+--------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------+
| Local integrity                       | Master node | 8 s                            | Recalculates the BLAKE2b hash and modification time of the synchronized files once for all worker nodes.                                            |
+---------------------------------------+-------------+--------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------+
| Agent-info sync                       | Worker node | 10 s                           | Sends the status, last keep-alive, and metadata of its agents to the master node database.                                                          |
+---------------------------------------+-------------+--------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------+
| Local agent-groups, Agent-groups send | Master node | 10 s, after a 30 s start delay | Reads new agent group assignments from the master node database and sends them to every connected worker node.                                      |
+---------------------------------------+-------------+--------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------+
| Agent-groups recv                     | Worker node | On each message                | Applies the group assignments and compares checksums with the master node. After five mismatches in a row, the worker node requests the full table. |
+---------------------------------------+-------------+--------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------+

For the files and data these tasks move, see :ref:`Data synchronization <wazuh_manager_cluster_data_synchronization>`.

Cluster logs
------------

The ``wazuh-manager-clusterd`` daemon writes all its messages to ``/var/wazuh-manager/logs/cluster.log`` on each node. Each message carries the name of the task that produced it, such as ``Integrity check`` or ``Agent-info sync``.

