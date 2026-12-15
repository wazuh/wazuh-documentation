.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: Learn how to configure a Wazuh indexer cluster, deploy certificates, tune the cluster, initialize its security configuration, and connect the Wazuh manager and Wazuh dashboard to it.

Cluster configuration
=====================

A default Wazuh indexer installation includes the ``/etc/wazuh-indexer/opensearch.yml`` configuration file. Edit this file on every node in the Wazuh indexer cluster and configure the following settings. The distinguished names in ``plugins.security.nodes_dn`` must match the node certificates exactly. The address of each node must be in the subject alternative names of its certificate. For certificates created with the certificates tool or the installation assistant, use the node names and IP addresses defined in ``config.yml``. For a certificate the Wazuh indexer package created, the CN is the host name of the node.

+-------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| Setting                                   | Description                                                                                                                                                                                            |
+===========================================+========================================================================================================================================================================================================+
| ``network.host``                          | Sets the address of this node for both HTTP and transport traffic. Accepts an IP address or a hostname.                                                                                                |
+-------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| ``node.name``                             | Name of the Wazuh indexer node as defined in the ``config.yml`` file. For example, ``indexer-1``.                                                                                                      |
+-------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| ``cluster.initial_cluster_manager_nodes`` | List of the names of the cluster manager eligible nodes. Used only the first time the cluster starts, to bootstrap the election.                                                                       |
+-------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| ``discovery.seed_hosts``                  | List of the addresses of the cluster manager eligible nodes. Each element can be either an IP address or a hostname.                                                                                   |
+-------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| ``plugins.security.nodes_dn``             | List of the distinguished names of the certificates of every Wazuh indexer cluster node. The package writes only the distinguished name of its own node's certificate, so add the other nodes by hand. |
+-------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+

The following example shows the configuration of the first node of a three-node cluster:

.. code-block:: yaml

   network.host: "10.0.0.10"
   node.name: "indexer-1"
   cluster.name: "wazuh-cluster"

   cluster.initial_cluster_manager_nodes:
     - "indexer-1"
     - "indexer-2"
     - "indexer-3"

   discovery.seed_hosts:
     - "10.0.0.10"
     - "10.0.0.11"
     - "10.0.0.12"

   plugins.security.nodes_dn:
     - "C=US,L=California,O=Wazuh,OU=Wazuh,CN=indexer-1"
     - "C=US,L=California,O=Wazuh,OU=Wazuh,CN=indexer-2"
     - "C=US,L=California,O=Wazuh,OU=Wazuh,CN=indexer-3"

.. _wazuh_indexer_cluster_certificates_deployment:

Certificates deployment
-----------------------

In a step-by-step installation, the Wazuh indexer package of the first node creates the root CA of the deployment in ``/etc/wazuh-indexer/ca``. With the installation assistant, the root CA key is in the ``wazuh-ca`` directory beside the installation assistant. Issue every certificate of the cluster from this root CA.

Create and deploy the certificates as the :doc:`Wazuh indexer step-by-step installation </installation-guide/wazuh-indexer/step-by-step>` describes. Run the certificates tool, ``/usr/share/wazuh-indexer/tools/wazuh-certs-tool.sh``, on the first Wazuh indexer node with ``WAZUH_CA_DIR=/etc/wazuh-indexer/ca``. On every other node, place the passwords, the root CA certificate and its private key, and the certificates of the node before you install the Wazuh indexer package. Otherwise, the package creates its own root CA, certificates, and passwords.

Copy ``root-ca.key`` from ``/etc/wazuh-indexer/ca`` on the first node to the same directory on every other Wazuh indexer node before you install the package there. Copy it over a secure channel, and to Wazuh indexer nodes only. The package uses it to issue the node certificate, ``indexer.pem``, and the admin certificate, ``admin.pem``. Back up that directory. You need it to add nodes or renew certificates.

.. _wazuh_indexer_cluster_tuning:

Wazuh indexer cluster tuning
----------------------------

A Wazuh indexer installed from the package reserves 1 GB of JVM heap regardless of how much memory the node has. The installation assistant sets the heap to about a quarter of the node's memory on an all-in-one deployment. On a distributed deployment, it sets about half of the memory of each Wazuh indexer node. The 1 GB package default can be insufficient for a multi-node cluster. Shard recovery after a node restart can then fail repeatedly and leave the cluster red. Check the current value before changing it.

Set the JVM heap size on every Wazuh indexer node, including nodes added to the cluster later, before starting the Wazuh indexer service for the first time.

#. Edit ``/etc/wazuh-indexer/jvm.options`` on every node and set the initial and maximum heap size to half of the node's RAM. Use a quarter of it when the Wazuh manager or the Wazuh dashboard runs on the same host. Do not set it above about 32 GB. Use the same value for both:

   .. code-block:: none

      -Xms4g
      -Xmx4g

#. Confirm the values were applied:

   .. code-block:: console

      # grep -E '^-Xm[sx]' /etc/wazuh-indexer/jvm.options

   The command output looks similar to this:

   .. code-block:: none
      :class: output

      -Xms4g
      -Xmx4g

#. Confirm that memory locking is enabled in ``/etc/wazuh-indexer/opensearch.yml`` on every node. The Wazuh indexer ships the setting already enabled, so do not add a second copy.

   .. code-block:: console

      # grep 'bootstrap.memory_lock' /etc/wazuh-indexer/opensearch.yml

   The command output looks similar to this:

   .. code-block:: none
      :class: output

      bootstrap.memory_lock: true

#. Confirm that the service is allowed to lock unlimited memory:

   .. code-block:: console

      # systemctl show wazuh-indexer -p LimitMEMLOCK

   The command output looks similar to this:

   .. code-block:: none
      :class: output

      LimitMEMLOCK=infinity

   If it is not configured, create the systemd drop-in below:

   .. code-block:: console

      # mkdir -p /etc/systemd/system/wazuh-indexer.service.d
      # printf '[Service]\nLimitMEMLOCK=infinity\n' | tee /etc/systemd/system/wazuh-indexer.service.d/wazuh-indexer.conf
      # systemctl daemon-reload

Confirm that ``vm.max_map_count`` is at least ``262144`` with ``sysctl vm.max_map_count``. The Wazuh indexer package sets it to ``262144`` in ``/usr/lib/sysctl.d/wazuh-indexer.conf``.

.. note::

   Apply these settings before starting the Wazuh indexer service. If the service is already running, restart the nodes one at a time and wait for the cluster to return to a green state between restarts.

Initializing the cluster security
---------------------------------

Apply the :ref:`Wazuh indexer cluster tuning <wazuh_indexer_cluster_tuning>` settings on every node, then start the Wazuh indexer service on every node, and initialize the security configuration once for the whole cluster.

#. Enable and start the Wazuh indexer service on each node:

   .. code-block:: console

      # systemctl daemon-reload
      # systemctl enable wazuh-indexer
      # systemctl start wazuh-indexer

#. Run the ``indexer-security-init.sh`` script on any Wazuh indexer node to load the new certificate information and initialize the multi-node cluster:

   .. code-block:: console

      # /usr/share/wazuh-indexer/bin/indexer-security-init.sh

   .. note::

      Initialize the security configuration once, on one node. Nodes that join later need no initialization.

The installation generates a password for each Wazuh indexer user, ``admin``, ``kibanaserver``, and ``wazuh-manager``, and stores them in ``/etc/wazuh-indexer/export/credentials.env``. The users themselves are in ``/etc/wazuh-indexer/wazuh-indexer-security/internal_users.yml``. Change a password with the Wazuh password tool on any Wazuh indexer node. The password must have between 12 and 64 characters, use only A-Z, a-z, 0-9, and ``. , _ + : @ % ^ = ~ -``, and contain at least one uppercase letter, one lowercase letter, one digit, and one symbol.

.. code-block:: console

   # printf '%s\n' '<NEW_PASSWORD>' | /usr/share/wazuh-indexer/tools/wazuh-passwords-tool.sh -u admin -p

.. note::

   Changing the ``admin`` password needs no update on the other Wazuh components. The Wazuh manager and the Wazuh dashboard connect to the Wazuh indexer with their own users, ``wazuh-manager`` and ``kibanaserver``.

Connecting the Wazuh manager and Wazuh dashboard to the cluster
---------------------------------------------------------------

Point the Wazuh manager and the Wazuh dashboard at every Wazuh indexer node, so they keep working when one node fails.

Wazuh manager
^^^^^^^^^^^^^

#. The Wazuh manager connects to the cluster as the ``wazuh-manager`` user. If you change its password, update every Wazuh manager node as described in :doc:`Password management </user-manual/user-administration/password-management>`.

#. Add one ``<host>`` entry for each Wazuh indexer node in the ``<indexer>`` block of the Wazuh manager ``/etc/wazuh-manager/wazuh-manager.conf`` file:

   .. code-block:: xml

      <hosts>
        <host>https://10.0.0.10:9200</host>
        <host>https://10.0.0.11:9200</host>
        <host>https://10.0.0.12:9200</host>
      </hosts>

The Wazuh manager sends documents to the first Wazuh indexer node in the list and switches to the next node when that node is unavailable. If the cluster health is red, the Wazuh manager stops sending documents until the cluster recovers.

Wazuh dashboard
^^^^^^^^^^^^^^^

Configure the Wazuh dashboard to query all nodes in the cluster by editing ``opensearch.hosts`` in ``/etc/wazuh-dashboard/opensearch_dashboards.yml``, separating the addresses with commas. Restart the Wazuh manager and the Wazuh dashboard after you edit their files.

**Example**

.. code-block:: json

   ["https://10.0.0.10:9200", "https://10.0.0.11:9200", "https://10.0.0.12:9200"]
