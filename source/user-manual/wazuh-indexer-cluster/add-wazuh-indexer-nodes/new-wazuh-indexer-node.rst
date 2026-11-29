.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: Learn how to install and join a new Wazuh indexer node to an existing Wazuh indexer cluster, and how to test that it joined successfully.

New Wazuh indexer node
======================

Perform the steps in this section on the new Wazuh indexer node to join it to the existing Wazuh indexer cluster. Do this only after completing either the :doc:`All-in-one deployment <all-in-one-deployment>` or the :doc:`Distributed deployment <distributed-deployment>` method.

Installing the Wazuh indexer
----------------------------

Once the certificates have been created and copied to the new Wazuh indexer node, proceed with installing the Wazuh indexer on the new node.

#. Install the package dependencies:

   .. tabs::

      .. group-tab:: YUM

         .. code-block:: console

            # yum install -y coreutils

      .. group-tab:: APT

         .. code-block:: console

            # apt-get update && apt-get install -y debconf adduser procps curl

#. Place the passwords, the root CA certificate and its private key, and the certificates of this node before you install the package. Run the following commands in the directory that holds the archive you copied to this node. Replace ``<NEW_WAZUH_INDEXER_NODE_NAME>`` with the name of the new node in ``config.yml``. The package then uses these files and generates nothing:

   .. code-block:: console
      :emphasize-lines: 1

      # NODE_NAME=<NEW_WAZUH_INDEXER_NODE_NAME>
      # mkdir wazuh-certificates
      # tar -xf ./wazuh-certificates-$NODE_NAME.tar -C wazuh-certificates
      # install -d -m 0750 /etc/wazuh-indexer /etc/wazuh-indexer/ca /etc/wazuh-indexer/certs
      # install -m 0644 wazuh-certificates/root-ca.pem /etc/wazuh-indexer/ca/root-ca.pem
      # install -m 0400 wazuh-certificates/root-ca.key /etc/wazuh-indexer/ca/root-ca.key
      # install -m 0600 /dev/null /etc/wazuh-indexer/local.env
      # grep '^WAZUH_INDEXER_' wazuh-certificates/credentials.env > /etc/wazuh-indexer/local.env
      # install -m 0400 wazuh-certificates/$NODE_NAME.pem /etc/wazuh-indexer/certs/indexer.pem
      # install -m 0400 wazuh-certificates/$NODE_NAME-key.pem /etc/wazuh-indexer/certs/indexer-key.pem
      # install -m 0400 wazuh-certificates/admin.pem /etc/wazuh-indexer/certs/admin.pem
      # install -m 0400 wazuh-certificates/admin-key.pem /etc/wazuh-indexer/certs/admin-key.pem
      # rm -rf wazuh-certificates

#. Add the Wazuh repository to the new Wazuh indexer node:

   .. tabs::

      .. group-tab:: YUM

         -  For RHEL-compatible systems version 7 and earlier, use the following command:

            .. code-block:: console

               # rpm --import https://packages-staging.xdrsiem.wazuh.info/key/GPG-KEY-WAZUH
               # echo -e '[wazuh]\ngpgcheck=1\ngpgkey=https://packages-staging.xdrsiem.wazuh.info/key/GPG-KEY-WAZUH\nenabled=1\nname=EL-$releasever - Wazuh\nbaseurl=https://packages-staging.xdrsiem.wazuh.info/pre-release/|WAZUH_CURRENT_MAJOR|/yum/\nprotect=1' | tee /etc/yum.repos.d/wazuh.repo

         -  For RHEL-compatible systems version 8 and later, use the following command:

            .. code-block:: console

               # rpm --import https://packages-staging.xdrsiem.wazuh.info/key/GPG-KEY-WAZUH
               # echo -e '[wazuh]\ngpgcheck=1\ngpgkey=https://packages-staging.xdrsiem.wazuh.info/key/GPG-KEY-WAZUH\nenabled=1\nname=EL-$releasever - Wazuh\nbaseurl=https://packages-staging.xdrsiem.wazuh.info/pre-release/|WAZUH_CURRENT_MAJOR|/yum/\npriority=1' | tee /etc/yum.repos.d/wazuh.repo

      .. group-tab:: APT

         .. code-block:: console

            # apt-get update && apt-get install -y gnupg apt-transport-https curl
            # curl -s https://packages-staging.xdrsiem.wazuh.info/key/GPG-KEY-WAZUH | gpg --no-default-keyring --keyring gnupg-ring:/usr/share/keyrings/wazuh.gpg --import && chmod 644 /usr/share/keyrings/wazuh.gpg
            # echo "deb [signed-by=/usr/share/keyrings/wazuh.gpg] https://packages-staging.xdrsiem.wazuh.info/pre-release/|WAZUH_CURRENT_MAJOR|/apt/ unstable main" | tee -a /etc/apt/sources.list.d/wazuh.list
            # apt-get update

#. Install the Wazuh indexer package. It uses the passwords and certificates you placed. If no other Wazuh components will be installed on this node, remove the archive afterwards with ``rm -f ./wazuh-certificates-*.tar``:

   .. tabs::

      .. group-tab:: YUM

         .. code-block:: console

            # yum -y install wazuh-indexer

      .. group-tab:: APT

         .. code-block:: console

            # apt-get -y install wazuh-indexer

Configuring the new Wazuh indexer node
--------------------------------------

Edit ``/etc/wazuh-indexer/opensearch.yml`` on the new node. Use the same ``cluster.name``, ``discovery.seed_hosts``, and ``plugins.security.nodes_dn`` values that are configured on the existing nodes, and set ``network.host`` and ``node.name`` to the values of the new node.

.. code-block:: yaml
   :emphasize-lines: 1,2,5,7,8,10,11

   network.host: "<NEW_WAZUH_INDEXER_IP>"
   node.name: "<NEW_WAZUH_INDEXER_NODE_NAME>"
   cluster.name: "wazuh-cluster"
   cluster.initial_cluster_manager_nodes:
     - "<EXISTING_WAZUH_INDEXER_NODE_NAME>"
   discovery.seed_hosts:
     - "<EXISTING_WAZUH_INDEXER_IP>"
     - "<NEW_WAZUH_INDEXER_IP>"
   plugins.security.nodes_dn:
     - "<EXISTING_WAZUH_INDEXER_DN>"
     - "C=US,L=California,O=Wazuh,OU=Wazuh,CN=<NEW_WAZUH_INDEXER_NODE_NAME>"

Replace the following values:

-  ``<NEW_WAZUH_INDEXER_NODE_NAME>`` and ``<NEW_WAZUH_INDEXER_IP>`` with the name and IP address of the new node, as defined in ``config.yml``.

-  ``<EXISTING_WAZUH_INDEXER_NODE_NAME>`` and ``<EXISTING_WAZUH_INDEXER_IP>`` with the name and IP address of an existing node.

-  ``<EXISTING_WAZUH_INDEXER_DN>`` with the distinguished name of the existing node, exactly as it appears in ``plugins.security.nodes_dn`` on that node.

In a distributed deployment with several existing nodes, list every existing node under ``discovery.seed_hosts`` and ``plugins.security.nodes_dn``, exactly as they appear on the existing nodes.

.. note::

   The ``plugins.security.nodes_dn`` list must be identical on every node in the cluster, including the new one. A node whose certificate distinguished name is missing from another node's list is rejected during the TLS handshake.

Starting the service
--------------------

Apply the :ref:`Wazuh indexer cluster tuning <wazuh_indexer_cluster_tuning>` settings on the new node, then run the following commands to start the Wazuh indexer service. A node that joins the cluster with the default 1 GB heap can fail to recover shards and leave the cluster in a red state. The new node joins the cluster through ``discovery.seed_hosts`` and ``plugins.security.nodes_dn`` alone, so you don't initialize the security configuration again.

.. code-block:: console

   # systemctl daemon-reload
   # systemctl enable wazuh-indexer
   # systemctl start wazuh-indexer

Checking the Wazuh manager connection
-------------------------------------

Confirm that the Wazuh manager communicates with the new Wazuh indexer node by reviewing the indexer connector messages in the Wazuh manager log file:

.. code-block:: console

   # grep "Indexer node 'https://<NEW_WAZUH_INDEXER_IP>:9200'" /var/wazuh-manager/logs/wazuh-manager.log | tail -n 4

The command output looks similar to this:

.. code-block:: none
   :class: output

   2026/11/13 23:57:11 wazuh-manager-analysisd(monitoring): INFO: Indexer node 'https://<NEW_WAZUH_INDEXER_IP>:9200' is available again.
   2026/11/13 23:57:11 wazuh-manager-modulesd:vulnerability-scanner(monitoring): INFO: Indexer node 'https://<NEW_WAZUH_INDEXER_IP>:9200' is available again.
   2026/11/13 23:57:11 wazuh-manager-modulesd:content-updater(monitoring): INFO: Indexer node 'https://<NEW_WAZUH_INDEXER_IP>:9200' is available again.
   2026/11/13 23:57:11 wazuh-manager-modulesd:inventory-sync-server:indexer(monitoring): INFO: Indexer node 'https://<NEW_WAZUH_INDEXER_IP>:9200' is available again.

If the command prints nothing, the Wazuh manager has reached the new node on every health check since it started. If the last line for the node reports ``is no longer available``, the text after ``Reason:`` gives the cause, for example ``Unauthorized - Check indexer credentials``.

Testing the cluster
-------------------

After completing the steps above, test your cluster to ensure the indexer node was added successfully.

Using the Wazuh dashboard console and the Wazuh indexer API
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Run the following checks from the Wazuh dashboard console, at **Indexer management** > **Dev Tools**, or with the Wazuh indexer API. If the node joined, it appears in the node list and the cluster status is green. Yellow means replica shards are still allocating, so check again after a few minutes.

Replace ``<INDEXER_USERNAME>``, ``<INDEXER_PASSWORD>``, and ``<INDEXER_IP_ADDRESS>`` with the Wazuh indexer username, password, and IP address values:

+----------------------------------------------------+--------------------------------+---------------------------------------------------------------------------------------------------------------+
| Action                                             | Wazuh dashboard console        | Wazuh indexer API                                                                                             |
+====================================================+================================+===============================================================================================================+
| Confirm the new node joined the cluster            | ``GET _cat/nodes?v``           | ``curl -k -u <INDEXER_USERNAME>:<INDEXER_PASSWORD> https://<INDEXER_IP_ADDRESS>:9200/_cat/nodes?v``           |
+----------------------------------------------------+--------------------------------+---------------------------------------------------------------------------------------------------------------+
| Check the cluster health                           | ``GET _cluster/health?pretty`` | ``curl -k -u <INDEXER_USERNAME>:<INDEXER_PASSWORD> https://<INDEXER_IP_ADDRESS>:9200/_cluster/health?pretty`` |
+----------------------------------------------------+--------------------------------+---------------------------------------------------------------------------------------------------------------+
| Confirm shards are being allocated to the new node | ``GET _cat/shards/wazuh-*?v``  | ``curl -k -u <INDEXER_USERNAME>:<INDEXER_PASSWORD> https://<INDEXER_IP_ADDRESS>:9200/_cat/shards/wazuh-*?v``  |
+----------------------------------------------------+--------------------------------+---------------------------------------------------------------------------------------------------------------+
