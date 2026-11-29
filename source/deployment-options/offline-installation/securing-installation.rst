.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: Check the Wazuh accounts, remove the installation files, back up the root CA private key, and find where to change the Wazuh passwords after installing the Wazuh central components offline.

Securing your Wazuh installation
================================

You have now installed all the Wazuh central components. Check that the accounts work, store the passwords safely, and remove the installation files from every node.

#. Check that the accounts work. Replace ``<WAZUH_INDEXER_ADDRESS>`` with the ``network.host`` value in ``/etc/wazuh-indexer/opensearch.yml`` of that node, or with ``127.0.0.1`` if that value is ``0.0.0.0``. On an all-in-one host installed with the assistant, it is ``127.0.0.1``. On any all-in-one host, ``127.0.0.1`` works. When ``curl`` asks for a password, enter the value of the key given for each account. On the Wazuh indexer, the users are ``admin`` (``WAZUH_INDEXER_ADMIN_PASSWORD``), ``kibanaserver`` (``WAZUH_INDEXER_KIBANASERVER_PASSWORD``), and ``wazuh-manager`` (``WAZUH_INDEXER_MANAGER_PASSWORD``), in ``/etc/wazuh-indexer/export/credentials.env`` of a Wazuh indexer node:

   .. code-block:: console

      # curl --cacert /etc/wazuh-indexer/export/ca.pem -u admin https://<WAZUH_INDEXER_ADDRESS>:9200/_cluster/health?pretty
      # curl --cacert /etc/wazuh-indexer/export/ca.pem -u kibanaserver https://<WAZUH_INDEXER_ADDRESS>:9200/_plugins/_security/authinfo?pretty
      # curl --cacert /etc/wazuh-indexer/export/ca.pem -u wazuh-manager https://<WAZUH_INDEXER_ADDRESS>:9200/_plugins/_security/authinfo?pretty

   On the Wazuh manager API of the master node, the users are ``wazuh`` (``WAZUH_MANAGER_API_PASSWORD``) and ``wazuh-internal-client`` (``WAZUH_MANAGER_WUI_PASSWORD``), in ``/etc/wazuh-manager/export/credentials.env`` of the master node. Run the commands on the master node. On an all-in-one host installed with the assistant without ``-ap``, the Wazuh manager API listens only on ``127.0.0.1``, so replace ``<WAZUH_MASTER_ADDRESS>`` with ``127.0.0.1``. Each command prints a token:

   .. code-block:: console

      # curl --cacert /etc/wazuh-manager/export/ca.pem -u wazuh -X POST "https://<WAZUH_MASTER_ADDRESS>:55000/security/user/authenticate?raw=true"
      # curl --cacert /etc/wazuh-manager/export/ca.pem -u wazuh-internal-client -X POST "https://<WAZUH_MASTER_ADDRESS>:55000/security/user/authenticate?raw=true"

#. Store the five passwords securely, for example, in your password manager. The ``credentials.env`` file in ``wazuh-install-files.tar`` holds all of them. In an all-in-one installation, which creates no ``wazuh-install-files.tar``, they are in ``/etc/wazuh-indexer/export/credentials.env`` and ``/etc/wazuh-manager/export/credentials.env``.

#. Remove the installation files from every node. Run this command in the directory where you copied them:

   .. code-block:: console

      # rm -rf ./credentials.env ./wazuh-install-files ./wazuh-install-files.tar ./wazuh-offline ./wazuh-offline.tar.gz

   Keep the ``export/credentials.env`` files of the Wazuh indexer and Wazuh manager, and their ``local.env`` files if they exist, readable by root only. The Wazuh passwords tool updates both. The components check them at every start and refuse to start if one has the wrong owner or permissions. On each Wazuh dashboard node, remove the two passwords from ``/etc/wazuh-dashboard/local.env``, because the Wazuh dashboard keeps them in its keystore. Skip this on an all-in-one host, which has no such file:

   .. code-block:: console

      # sed -i -E '/^(WAZUH_INDEXER_KIBANASERVER_PASSWORD|WAZUH_MANAGER_WUI_PASSWORD)=/d' /etc/wazuh-dashboard/local.env

#. Back up the root CA private key, ``root-ca.key``. Where it is depends on the installation:

   -  **Distributed, assisted:** in the ``wazuh-ca`` directory on the system where you ran ``-g``. Back up that directory, and remove it from that system when you no longer need to add nodes or renew certificates there.
   -  **Distributed, step by step:** in the same ``wazuh-ca`` directory, and in ``/etc/wazuh-manager/ca`` on every Wazuh manager node. Back up each node's ``/etc/wazuh-manager/ca`` with the node, and keep it owned by ``root:root``.
   -  **All-in-one, either method:** in ``/etc/wazuh-indexer/ca``, ``/etc/wazuh-manager/ca``, and ``/etc/wazuh-dashboard/ca``. Each package created its own root CA. Back up these three directories.

   On distributed nodes, ``/etc/wazuh-indexer/ca`` must hold only ``root-ca.pem``, and so must ``/etc/wazuh-manager/ca`` after an assisted installation. Never copy a ``ca`` directory to a Wazuh dashboard node. Run the following command to list the files in the ``ca`` directories of the node:

   .. code-block:: console

      # ls -A /etc/wazuh-indexer/ca /etc/wazuh-manager/ca /etc/wazuh-dashboard/ca 2>/dev/null

Changing passwords with the Wazuh passwords tool
------------------------------------------------

To change a password after the installation, see :doc:`Password management </user-manual/user-administration/password-management>`. The Wazuh passwords tool is in the Wazuh indexer package, at ``/usr/share/wazuh-indexer/tools/wazuh-passwords-tool.sh``, so it works without Internet access. It updates only the node where you run it, and the page describes how to update the other nodes.
