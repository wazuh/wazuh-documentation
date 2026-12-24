.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: Node types, configuration, synchronization, protocols, and troubleshooting of the Wazuh manager cluster.

Wazuh manager cluster
=====================

Every Wazuh manager is a cluster node, even a single one, so the ``<cluster>`` section of ``/etc/wazuh-manager/wazuh-manager.conf`` is mandatory. A cluster has one master node and any number of worker nodes. A manager installed on its own is a master with no workers.

``wazuh-manager-clusterd`` runs on every node. Each worker opens a connection to the master on the cluster port, 1516 by default. The master answers and pushes data over that connection.

Types of nodes
--------------

The master node:

-  Creates agent identities. Workers forward enrollments to it.
-  Mints enrollment tokens.
-  Runs the Wazuh manager API. ``wazuh-manager-control`` starts ``wazuh-manager-apid`` only on the master.
-  Accepts the worker connections on the cluster port.

A worker node:

-  Forwards enrollment requests to the master.
-  Pulls the synchronized files from the master.
-  Receives and processes agent events.
-  Sends agent status information to the master.

A change to a synchronized file on a worker is replaced by the master's version in the next synchronization cycle.

Configuration
-------------

Master node:

.. code-block:: xml
   :emphasize-lines: 5, 7, 9

   <cluster>
     <name>wazuh</name>
     <node_name>master-node</node_name>
     <node_type>master</node_type>
     <key><CLUSTER_KEY></key>
     <port>1516</port>
     <bind_addr><MASTER_NODE_IP></bind_addr>
     <nodes>
       <node><MASTER_NODE_IP></node>
     </nodes>
   </cluster>

Worker node:

.. code-block:: xml
   :emphasize-lines: 5, 8

   <cluster>
     <name>wazuh</name>
     <node_name>worker-node-01</node_name>
     <node_type>worker</node_type>
     <key><CLUSTER_KEY></key>
     <port>1516</port>
     <nodes>
       <node><MASTER_NODE_IP></node>
     </nodes>
   </cluster>

+---------------+----------------+------------------------------------------------+
| Option        | Default        | Rule                                           |
+===============+================+================================================+
| ``name``      | ``wazuh``      | Same on every node. Use letters, digits,       |
|               |                | ``_``, and ``-`` only, because the handshake   |
|               |                | separates fields with spaces.                  |
+---------------+----------------+------------------------------------------------+
| ``node_name`` | ``node01``     | Unique. Letters, digits, ``_``, and ``-``.     |
+---------------+----------------+------------------------------------------------+
| ``node_type`` | ``master``     | ``master`` or ``worker``                       |
+---------------+----------------+------------------------------------------------+
| ``key``       | None, required | Exactly 32 characters matching                 |
|               |                | ``^[A-Za-z0-9]{32}$``, the same on every node. |
|               |                | The installer writes a random 32-character hex |
|               |                | key.                                           |
+---------------+----------------+------------------------------------------------+
| ``port``      | ``1516``       | From 1025 to 65534, the same on every node     |
+---------------+----------------+------------------------------------------------+
| ``bind_addr`` | ``127.0.0.1``  | Master only. The address the master listens    |
|               |                | on.                                            |
+---------------+----------------+------------------------------------------------+
| ``nodes``     | ``127.0.0.1``  | The master address that workers connect to.    |
|               |                | ``localhost``, ``0.0.0.0``, and ``127.0.1.1``  |
|               |                | are refused.                                   |
+---------------+----------------+------------------------------------------------+
| ``hidden``    | ``no``         | Accepted, but no component reads it, so it has |
|               |                | no effect.                                     |
+---------------+----------------+------------------------------------------------+

Validate a configuration with both commands:

.. code-block:: console

   # /var/wazuh-manager/bin/wazuh-manager-conf validate
   # /var/wazuh-manager/bin/wazuh-manager-clusterd -t

Only ``wazuh-manager-clusterd -t`` refuses ``localhost``, ``0.0.0.0``, and ``127.0.1.1`` as a node address. An invalid node name shows up only when the worker connects, as error 3060.

Each node keeps its own ``/etc/wazuh-manager/wazuh-manager.conf``. Apply a change on every node by hand, or through the Wazuh manager API on the master with ``PUT /cluster/{node_id}/configuration``, then restart that node.

What is synchronized
--------------------

The synchronized set is fixed in ``<WAZUH_REPO>/framework/wazuh/core/cluster/cluster.json``. Every entry flows from the master to the workers.

+-----------------------------------------+------------------------------------------+--------------------+
| Path                                    | Files                                    | Mode on the worker |
+=========================================+==========================================+====================+
| ``/etc/wazuh-manager/``                 | ``client.keys``, ``authd.pass``,         | ``0660``           |
|                                         | ``enrollment_tokens.json``               |                    |
+-----------------------------------------+------------------------------------------+--------------------+
| ``/etc/wazuh-manager/shared/``          | Everything, recursively: the agent group | ``0660``           |
|                                         | configuration                            |                    |
+-----------------------------------------+------------------------------------------+--------------------+
| ``/var/wazuh-manager/var/multigroups/`` | ``merged.mg``, recursively               | ``0660``           |
+-----------------------------------------+------------------------------------------+--------------------+

The cluster excludes ``wazuh-manager.conf`` and files ending in ``~``, ``.tmp``, ``.lock``, or ``.swp``. Each node keeps its own certificates, RBAC database, and task database. A worker pulls the agent CA bundle with ``wazuh-manager-certs --from-master``.

One setting follows the master: ``vulnerability-detection.enabled``. After connecting, a worker asks the master for its value, stores it in ``/var/wazuh-manager/queue/vd/master_enabled``, and applies it over its own.

Workflow
--------

When a worker connects, the master refuses it in these cases. The worker logs each refusal as ``Could not connect to master: <ERROR>``.

+----------+----------------------------------------------------------+
| Error    | Cause                                                    |
+==========+==========================================================+
| ``3060`` | The node name has characters other than letters, digits, |
|          | ``_``, and ``-``                                         |
+----------+----------------------------------------------------------+
| ``3028`` | A node with that name is already connected               |
+----------+----------------------------------------------------------+
| ``3029`` | The node name equals the master's                        |
+----------+----------------------------------------------------------+
| ``3030`` | The cluster name differs                                 |
+----------+----------------------------------------------------------+
| ``3031`` | The Wazuh version differs                                |
+----------+----------------------------------------------------------+

A worker with a different key cannot complete the handshake. The master logs ``3025`` (Could not decrypt message) and closes the connection. The worker logs The master closed the connection on every attempt. After 3 attempts in a row, and every 30 after that, it logs a warning that suggests a cluster key mismatch. A disconnected worker retries every 10 seconds.

Threads
-------

The periodic tasks run at fixed intervals.

+--------------------------+---------+--------------------------+------------------------------------+
| Task                     | Runs on | Interval                 | Effect                             |
+==========================+=========+==========================+====================================+
| Keep alive               | Worker  | 60 s                     | Sends a keep-alive. After 2        |
|                          |         |                          | failures in a row, the worker      |
|                          |         |                          | disconnects.                       |
+--------------------------+---------+--------------------------+------------------------------------+
| Keep alive check         | Master  | 60 s                     | Closes the connection of a worker  |
|                          |         |                          | silent for 120 s                   |
+--------------------------+---------+--------------------------+------------------------------------+
| Integrity check and sync | Worker  | 9 s                      | Sends the metadata of its          |
|                          |         |                          | synchronized files. The master     |
|                          |         |                          | sends back missing and changed     |
|                          |         |                          | files, and the list of extra files |
|                          |         |                          | to delete.                         |
+--------------------------+---------+--------------------------+------------------------------------+
| Local integrity          | Master  | 8 s                      | Recalculates the BLAKE2b hash and  |
|                          |         |                          | modification time of its           |
|                          |         |                          | synchronized files                 |
+--------------------------+---------+--------------------------+------------------------------------+
| Agent info sync          | Worker  | 10 s                     | Sends the agent information of its |
|                          |         |                          | local ``wazuh-manager-db`` to the  |
|                          |         |                          | master                             |
+--------------------------+---------+--------------------------+------------------------------------+
| Local agent groups       | Master  | 10 s, after a 30 s delay | Broadcasts agent group assignments |
|                          |         |                          | not yet synchronized               |
+--------------------------+---------+--------------------------+------------------------------------+
| Agent groups receive     | Worker  | On each broadcast        | Applies the assignments. After 5   |
|                          |         |                          | checksum mismatches in a row,      |
|                          |         |                          | requests the whole table.          |
+--------------------------+---------+--------------------------+------------------------------------+

``wazuh-manager-clusterd`` also runs tasks that need the Wazuh indexer, while the indexer is reachable. Every node runs the active response fetch task. The master also synchronizes the group and cluster name of disconnected agents' documents, and takes metrics snapshots. The daemon checks the indexer every 300 seconds while it is reachable. It backs off from 300 to 3600 seconds while the indexer is unreachable.

Code structure
--------------

The cluster is Python code in ``<WAZUH_REPO>/framework/wazuh/core/cluster/``:

+---------------------------------------------+---------------------------------------------------------+
| File                                        | Contents                                                |
+=============================================+=========================================================+
| ``cluster.json``                            | The synchronized files and the task intervals           |
+---------------------------------------------+---------------------------------------------------------+
| ``common.py``                               | The transport protocol, framing, encryption, and shared |
|                                             | handlers                                                |
+---------------------------------------------+---------------------------------------------------------+
| ``server.py`` and ``master.py``             | The master listener and its per-worker handlers         |
+---------------------------------------------+---------------------------------------------------------+
| ``client.py`` and ``worker.py``             | The worker connection and its tasks                     |
+---------------------------------------------+---------------------------------------------------------+
| ``local_server.py`` and ``local_client.py`` | The local socket that other processes use               |
+---------------------------------------------+---------------------------------------------------------+
| ``dapi/``                                   | The distributed API                                     |
+---------------------------------------------+---------------------------------------------------------+
| ``utils.py`` and ``cluster.py``             | Configuration reading and integrity helpers             |
+---------------------------------------------+---------------------------------------------------------+

The daemon entry point is ``<WAZUH_REPO>/framework/scripts/wazuh_manager_clusterd.py``.

Protocols
---------

Cluster protocol
^^^^^^^^^^^^^^^^

Nodes talk over TCP on the cluster port. The protocol is an internal control plane between managers. The distributed API (DAPI), which runs Wazuh manager API operations on other nodes, runs over it. DAPI runs only functions of the ``wazuh`` and ``api`` packages that are marked as exposed.

Each connection derives its own keys from ``<cluster><key>``:

#. Each side sends a 37-byte preamble: the magic ``WZCP``, version ``1``, and a 32-byte random nonce.
#. Both sides derive two keys with HKDF-SHA256 over the two nonces, one per direction (``wazuh-cluster/1 c2s`` and ``wazuh-cluster/1 s2c``).
#. Each frame keeps a 20-byte clear header (``!2I12s``: counter, length, command) and carries a Fernet token.
#. The token encrypts an inner header (``!QI11s``: sequence, counter, command) followed by the payload.

The receiver accepts a message only when the sequence, counter, and command all match. A token that does not decrypt raises ``3025``. A mismatch raises ``3064``. A wrong magic or version raises ``3063``. In each case the connection closes.

The limits are constants in the code:

+--------------------------------------------+----------------------------+
| Limit                                      | Value                      |
+============================================+============================+
| Connections from one IP address            | 10                         |
+--------------------------------------------+----------------------------+
| Connections in total                       | 1024                       |
+--------------------------------------------+----------------------------+
| Time to complete the handshake             | 30 s                       |
+--------------------------------------------+----------------------------+
| Time to receive a payload after its header | 30 s                       |
+--------------------------------------------+----------------------------+
| Size of one message                        | 256 MiB (error ``3050``)   |
+--------------------------------------------+----------------------------+
| Divided messages received at once          | 10 (error ``3051``)        |
+--------------------------------------------+----------------------------+
| Size of one frame                          | 10 MiB. Senders use 5 MiB. |
+--------------------------------------------+----------------------------+

Local protocol
^^^^^^^^^^^^^^

Local processes reach the cluster through ``/var/wazuh-manager/queue/sockets/cluster-internal.sock``, which ``wazuh-manager-clusterd`` binds on every node with mode ``0660``. The socket is plaintext and relies on its file permissions. ``cluster_control`` and the Wazuh manager API use it. On a worker, ``wazuh-manager-authd`` and ``wazuh-manager-remoted`` use it to forward requests that only the master runs, such as enrollment.

Behind a load balancer
----------------------

Requests on the HTTPS agent channel are independent, so a load balancer can spread an agent's traffic across nodes without session affinity. Keep these points in mind:

-  Port 1517 is open on every node. The Wazuh manager API, port 55000, runs on the master only.
-  Forward the request path untouched. The token does not cover the path, and a rewritten path gets ``404``.
-  Never split or partially retry a ``POST /stateful`` request. It is one inventory session.
-  A worker learns about a new agent through the integrity synchronization. Right after enrollment, an agent can get ``401`` from a worker until the next sync.

The full deployment guide is ``<WAZUH_REPO>/docs/ref/modules/cluster/lb.md``.

Troubleshooting
---------------

Inspect the cluster from any node with ``cluster_control``:

.. code-block:: console

   # /var/wazuh-manager/bin/cluster_control -l
   # /var/wazuh-manager/bin/cluster_control -i more
   # /var/wazuh-manager/bin/cluster_control -a -fs active

-  ``-l`` lists the connected nodes: name, type, version, and address.
-  ``-i more`` shows the detailed health of every node.
-  ``-a`` lists the agents, and ``-fs`` filters them by status.

A node that is not connected gives Error 1730: Node does not exist. The Wazuh manager API offers the same views on the master: ``GET /cluster/nodes``, ``GET /cluster/healthcheck``, and ``GET /cluster/{node_id}/status``.

The cluster log is ``/var/wazuh-manager/logs/cluster.log``, in the form ``<DATE> <LEVEL>: [<TAG>] [<SUBTAG>] <MESSAGE>``. The daemon rotates it at midnight into ``/var/wazuh-manager/logs/cluster/<YYYY>/<MON>/cluster.log-<DD>.gz``.

To raise the log level, add ``wazuh_clusterd.debug=<LEVEL>`` to ``/etc/wazuh-manager/wazuh-manager-internal-options.conf``, with a level from ``0`` to ``2``. A non-zero value takes precedence over the ``-d`` flag.
