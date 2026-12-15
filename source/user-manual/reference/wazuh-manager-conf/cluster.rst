.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
  :description: Learn about the cluster configuration section of wazuh-manager.conf, which configures communication and synchronization between Wazuh manager nodes.

.. _reference_wazuh_manager_conf_cluster:

cluster
=======

.. topic:: XML section name

   .. code-block:: xml

      <cluster>
      </cluster>

The ``<cluster>`` section configures communication and synchronization between Wazuh manager nodes.

A Wazuh manager cluster consists of one master node and one or more worker nodes. The master coordinates cluster membership and synchronization, while workers process agent connections and workloads.

Options
-------

- `name`_
- `node_name`_
- `node_type`_
- `key`_
- `port`_
- `bind_addr`_
- `nodes`_
- `hidden`_

.. _reference_wazuh_manager_conf_cluster_name:

name
^^^^

Specifies the name of the cluster this node belongs to. All nodes in the same cluster must use the same value.

+----------------------+--------------------------------------------------------------------------+
| **Default value**    | wazuh                                                                    |
+----------------------+--------------------------------------------------------------------------+
| **Allowed values**   | Letters, digits, ``_`` and ``-``. Validation accepts a name with a       |
|                      | space, but then no worker node can join the cluster.                     |
+----------------------+--------------------------------------------------------------------------+

.. _reference_wazuh_manager_conf_cluster_node_name:

node_name
^^^^^^^^^^

Specifies the name of the current node of the cluster. Each node of the cluster must have a unique name. If two nodes share the same name, one of them will be rejected.

+----------------------+--------------------------------------------------------------------------+
| **Default value**    | node01                                                                   |
+----------------------+--------------------------------------------------------------------------+
| **Allowed values**   | Letters, digits, ``_`` and ``-``. Validation accepts other characters,   |
|                      | but the master node refuses a worker node whose name has them (error     |
|                      | 3060).                                                                   |
+----------------------+--------------------------------------------------------------------------+

.. _reference_wazuh_manager_conf_cluster_node_type:

node_type
^^^^^^^^^^

Specifies the role of the current node. A Wazuh manager cluster supports one master node. All remaining nodes must be configured as workers.

+----------------------+------------------+
| **Default value**    | master           |
+----------------------+------------------+
| **Allowed values**   | master, worker   |
+----------------------+------------------+

.. _reference_wazuh_manager_conf_cluster_key:

key
^^^

Specifies the shared key used to authenticate cluster nodes and protect cluster communication. All nodes in the cluster must use the same key. This option is required: the ``<cluster>`` section and its ``key`` option must be present in the Wazuh manager configuration.

+--------------------+---------------------------------------------------------------------------------+
| **Default value**  | None (required option). The installer sets a randomly generated key during node |
|                    | installation.                                                                   |
+--------------------+---------------------------------------------------------------------------------+
| **Allowed values** | 32 alphanumeric characters (letters and digits only)                            |
+--------------------+---------------------------------------------------------------------------------+

**Generate a suitable key with:**

.. code-block:: console

   $ openssl rand -hex 16

To share the key across the cluster, read it on the master node:

.. code-block:: console

   # sed -n '/<cluster>/,/<\/cluster>/s|.*<key>\(.*\)</key>.*|\1|p' /etc/wazuh-manager/wazuh-manager.conf

Then set that value on each worker node and restart the manager. Both ``sed`` commands read and change only the ``<key>`` inside ``<cluster>``. The file has two other ``<key>`` elements, in ``<remote><https>`` and ``<indexer><ssl>``. The ``read`` command asks for the key without echoing it, so the key doesn't appear in the command history:

.. code-block:: console

   # read -rs CLUSTER_KEY
   # sed -i "/<cluster>/,/<\/cluster>/s|<key>.*</key>|<key>${CLUSTER_KEY}</key>|" /etc/wazuh-manager/wazuh-manager.conf
   # unset CLUSTER_KEY
   # systemctl restart wazuh-manager

Treat the cluster key as a credential. Do not include it in scripts, source control, documentation examples, or command history.

.. _reference_wazuh_manager_conf_cluster_port:

port
^^^^

Specifies the port to use for the cluster node communications. The master node listens on this port. A worker node connects to the master node on its own ``port`` value, so set the same value on every node.

+----------------------+---------------------------------------------------------+
| **Default value**    | 1516                                                    |
+----------------------+---------------------------------------------------------+
| **Allowed values**   | Any port number higher than 1024 and lower than 65535   |
+----------------------+---------------------------------------------------------+

.. _reference_wazuh_manager_conf_cluster_bind_addr:

bind_addr
^^^^^^^^^^

Specifies the IP address on which the master node listens for connections from worker nodes. Worker nodes ignore this option. In a multi-node cluster, set it on the master node to an address that the worker nodes can reach.

+----------------------+-----------------------------------------------------------+
| **Default value**    | 127.0.0.1                                                 |
+----------------------+-----------------------------------------------------------+
| **Allowed values**   | Any valid IP address or host name, up to 253 characters   |
+----------------------+-----------------------------------------------------------+

.. _reference_wazuh_manager_conf_cluster_nodes:

nodes
^^^^^

Address of the master node, set in a ``<node>`` element.

+----------------------+-----------------------------------------------------------------------------------------------+
| **Default value**    | 127.0.0.1                                                                                     |
+----------------------+-----------------------------------------------------------------------------------------------+
| **Allowed values**   | Any valid address (IP or DNS) of a cluster node, other than ``localhost``, ``0.0.0.0``, and   |
|                      | ``127.0.1.1``. With one of these, ``wazuh-manager-conf validate`` passes, but the Wazuh       |
|                      | manager doesn't start and logs error 3004.                                                    |
+----------------------+-----------------------------------------------------------------------------------------------+

Set one ``<node>`` element, the address of the master node. If you list more, the Wazuh manager uses the first one and ignores the rest.

.. _reference_wazuh_manager_conf_cluster_hidden:

hidden
^^^^^^

This option has no effect. No component reads it. The installer adds ``<hidden>no</hidden>`` to the generated configuration file. You can leave it or remove it.

+----------------------+-----------+
| **Default value**    | no        |
+----------------------+-----------+
| **Allowed values**   | yes, no   |
+----------------------+-----------+

.. note::
   Note for users migrating from Wazuh 4.x: The ``<disabled>`` option present in 4.x cluster configuration is not supported in 5.0. Every Wazuh manager is a cluster node, so the ``<cluster>`` section is mandatory. If ``<disabled>`` is present in the configuration file, the Wazuh manager refuses to start.

Sample configuration
---------------------

Master node
^^^^^^^^^^^^

.. code-block:: xml

   <cluster>
     <name>wazuh</name>
     <node_name>master-node</node_name>
     <node_type>master</node_type>
     <key><CLUSTER_KEY></key>
     <port>1516</port>
     <bind_addr>0.0.0.0</bind_addr>
     <nodes>
       <node><WAZUH_MASTER_ADDRESS></node>
     </nodes>
   </cluster>

Replace ``<CLUSTER_KEY>`` with the cluster key and ``<WAZUH_MASTER_ADDRESS>`` with the actual IP address of the master node.

Worker node
^^^^^^^^^^^^

.. code-block:: xml

   <cluster>
     <name>wazuh</name>
     <node_name>worker-node-01</node_name>
     <node_type>worker</node_type>
     <key><CLUSTER_KEY></key>
     <port>1516</port>
     <nodes>
       <node><WAZUH_MASTER_ADDRESS></node>
     </nodes>
   </cluster>

Replace ``<CLUSTER_KEY>`` with the key of the master node and ``<WAZUH_MASTER_ADDRESS>`` with the actual IP address of the master node, and use a unique ``node_name`` for each worker. Worker nodes ignore ``bind_addr``, so the sample leaves it out.

Applying configuration changes
--------------------------------

After you edit ``/etc/wazuh-manager/wazuh-manager.conf`` on a node, validate it with ``/var/wazuh-manager/bin/wazuh-manager-conf validate``. A valid file prints ``/etc/wazuh-manager/wazuh-manager.conf: configuration is valid.`` Then restart the Wazuh manager:

.. code-block:: console

   # systemctl restart wazuh-manager

Verify cluster status:

.. code-block:: console

   # /var/wazuh-manager/bin/cluster_control -l

The command output looks similar to this:

.. code-block:: none
   :class: output

   NAME              TYPE    VERSION  ADDRESS
   master-node       master  5.x.x    10.0.1.10
   worker-node-01    worker  5.x.x    10.0.1.11
