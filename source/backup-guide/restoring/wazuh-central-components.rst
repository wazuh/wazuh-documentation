.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: Learn how to restore the Wazuh indexer, Wazuh manager, Wazuh dashboard, deployment root CA, and indexed data of your Wazuh central components from a backup.

Wazuh central components
========================

Follow these steps on every node you restore. For a multi-node deployment, you need the backup of each node.

Before you restore
------------------

-  Install the same Wazuh version on the new server, with the same installation method and the same node layout.
-  Give the new server the hostname and IP addresses of the old one. They are in ``host-info.txt`` in the backup folder. The restored certificates name them, and the restored ``opensearch.yml`` makes the Wazuh indexer listen on the old address.
-  Restore every central component from backups taken at the same time. The Wazuh indexer, the Wazuh manager, and the Wazuh dashboard share passwords, so backups from different times do not match.
-  Restore the components in order: every Wazuh indexer node, then the Wazuh manager master node, then the worker nodes, then the Wazuh dashboard.
-  Stop the Wazuh agent on every endpoint before you reinstall the Wazuh manager, and start it after the restore. An agent that connects to the fresh Wazuh manager deletes its ``reenroll.secret`` file and does not reconnect on its own. If an agent was still running, restart it after the restore, and restore ``reenroll.secret`` from its backup.

Preparing the data restoration
------------------------------

#. Copy the ``wazuh_central_components.tar.gz`` file of the node to the ``/root`` directory of the new server.

#. Decompress the backup and set the backup folder. Replace ``<DATE_TIME>`` with the date and time in the name of the backup folder. Every restore step uses ``$bkp_folder``. If you open a new shell, set it again.

   .. code-block:: console
      :emphasize-lines: 2

      # tar -xzvpf /root/wazuh_central_components.tar.gz -C /
      # bkp_folder=/root/wazuh_files_backup/<DATE_TIME>
      # ls $bkp_folder

Restoring the Wazuh indexer
---------------------------

Follow these steps on every Wazuh indexer node.

#. Stop the Wazuh indexer.

   .. code-block:: console

      # systemctl stop wazuh-indexer

#. Copy the configuration files from the backup over the files of the fresh installation.

   .. code-block:: console

      # cp -a $bkp_folder/etc/wazuh-indexer/. /etc/wazuh-indexer/
      # cp -a $bkp_folder/usr/lib/sysctl.d/wazuh-indexer.conf /usr/lib/sysctl.d/wazuh-indexer.conf

#. Set the ownership and permissions the package sets. The Wazuh indexer refuses to start when ``local.env`` is readable by other users, or when a certificate is not owned by root.

   .. code-block:: bash

      chown -R root:wazuh-indexer /etc/wazuh-indexer
      find /etc/wazuh-indexer -type d -exec chmod 750 {} +
      find /etc/wazuh-indexer -type f -exec chmod 640 {} +
      chown root:root /etc/wazuh-indexer/certs/admin.pem /etc/wazuh-indexer/certs/admin-key.pem /etc/wazuh-indexer/export/credentials.env
      chmod 600 /etc/wazuh-indexer/certs/admin.pem /etc/wazuh-indexer/certs/admin-key.pem /etc/wazuh-indexer/export/credentials.env
      for f in ca/.wazuh-indexer-bootstrap-ca local.env .wazuh-indexer-keystore; do
          [ -f /etc/wazuh-indexer/$f ] && chown root:root /etc/wazuh-indexer/$f && chmod 600 /etc/wazuh-indexer/$f
        done
      [ -f /etc/wazuh-indexer/ca/root-ca.key ] && chown root:root /etc/wazuh-indexer/ca/root-ca.key && chmod 400 /etc/wazuh-indexer/ca/root-ca.key
      chown root:root /usr/lib/sysctl.d/wazuh-indexer.conf && chmod 644 /usr/lib/sysctl.d/wazuh-indexer.conf

#. Start the Wazuh indexer.

   .. code-block:: console

      # systemctl start wazuh-indexer

#. Load the restored security configuration into the cluster. Until you load it, the cluster keeps the users, passwords, roles, and role mappings of the fresh installation. In a multi-node cluster, run the command once, on any node, after you restore and start every Wazuh indexer node.

   .. code-block:: console

      # /usr/share/wazuh-indexer/bin/indexer-security-init.sh

From this point, the internal users have the passwords of the old deployment, as listed in the restored ``/etc/wazuh-indexer/export/credentials.env`` file.

Restoring the Wazuh manager
---------------------------

Follow the steps for the type of node you restore. A single-node deployment follows the master node steps.

Master node or single node
^^^^^^^^^^^^^^^^^^^^^^^^^^

#. Stop the Wazuh manager.

   .. code-block:: console

      # systemctl stop wazuh-manager

#. Move the files of the fresh installation aside, and copy the backed-up files in their place.

   .. code-block:: bash

      suffix=$(date +%F_%H%M%S) && echo $suffix
      if [ -d $bkp_folder/etc/wazuh-manager ]; then
          mv /etc/wazuh-manager /etc/wazuh-manager.old.$suffix
          cp -a $bkp_folder/etc/wazuh-manager /etc/wazuh-manager
        else
          echo "MISSING from the backup: /etc/wazuh-manager"
        fi
      for d in api/configuration queue/db queue/tasks queue/keystore queue/authd data; do
          if [ -d "$bkp_folder/var/wazuh-manager/$d" ]; then
            mv /var/wazuh-manager/$d /var/wazuh-manager/$d.old.$suffix
            cp -a "$bkp_folder/var/wazuh-manager/$d" /var/wazuh-manager/$d
          else
            echo "MISSING from the backup: /var/wazuh-manager/$d"
          fi
        done

#. Optionally, restore the logs.

   .. code-block:: console

      # [ -d $bkp_folder/var/wazuh-manager/logs ] && cp -a $bkp_folder/var/wazuh-manager/logs/. /var/wazuh-manager/logs/

#. Set the ownership and permissions the package sets.

   .. code-block:: bash

      chown -R root:wazuh-manager /etc/wazuh-manager
      chmod 770 /etc/wazuh-manager /etc/wazuh-manager/shared
      chown -R wazuh-manager:wazuh-manager /etc/wazuh-manager/shared/* /etc/wazuh-manager/outputs
      for f in client.keys enrollment_tokens.json authd.pass; do
          [ -f /etc/wazuh-manager/$f ] && chown wazuh-manager:wazuh-manager /etc/wazuh-manager/$f
        done
      chmod 660 /etc/wazuh-manager/client.keys /etc/wazuh-manager/wazuh-manager.conf

#. Set the ownership of the certificates and credentials.

   .. code-block:: bash

      chown -R root:wazuh-manager /etc/wazuh-manager/certs && chmod 750 /etc/wazuh-manager/certs && chmod 640 /etc/wazuh-manager/certs/*
      for d in ca export; do
          [ -d /etc/wazuh-manager/$d ] && chown -R root:root /etc/wazuh-manager/$d && chmod 700 /etc/wazuh-manager/$d
        done
      [ -f /etc/wazuh-manager/local.env ] && chown root:root /etc/wazuh-manager/local.env && chmod 600 /etc/wazuh-manager/local.env

#. Set the ownership of the state directories.

   .. code-block:: console

      # chown -R wazuh-manager:wazuh-manager /var/wazuh-manager/queue/db /var/wazuh-manager/queue/tasks /var/wazuh-manager/queue/keystore /var/wazuh-manager/queue/authd /var/wazuh-manager/data
      # chown root:wazuh-manager /var/wazuh-manager/data/mmdb /var/wazuh-manager/data/store/geo/mmdb
      # chmod 640 /var/wazuh-manager/queue/db/global.db
      # [ -f /var/wazuh-manager/queue/tasks/tasks.db ] && chmod 640 /var/wazuh-manager/queue/tasks/tasks.db
      # chown root:wazuh-manager /var/wazuh-manager/api/configuration /var/wazuh-manager/api/configuration/security
      # chmod 770 /var/wazuh-manager/api/configuration /var/wazuh-manager/api/configuration/security
      # [ -f /var/wazuh-manager/api/configuration/security/rbac.db ] && chown wazuh-manager:wazuh-manager /var/wazuh-manager/api/configuration/security/rbac.db && chmod 640 /var/wazuh-manager/api/configuration/security/rbac.db

#. Check the credentials and the configuration, then start the Wazuh manager.

   .. code-block:: console

      # /var/wazuh-manager/bin/wazuh-manager-resolve-credentials --check
      # /var/wazuh-manager/bin/wazuh-manager-conf validate
      # systemctl start wazuh-manager

#. In a cluster, check that the cluster configuration was restored and that the nodes are connected.

   .. code-block:: console

      # grep -A10 "<cluster>" /etc/wazuh-manager/wazuh-manager.conf | grep -v "<key>"
      # /var/wazuh-manager/bin/cluster_control -l

#. After you verify the restore, delete the files of the fresh installation. They hold a private key. Use the ``suffix`` value that step 2 printed.

   .. code-block:: console

      # rm -rf /etc/wazuh-manager.old.$suffix /var/wazuh-manager/api/configuration.old.$suffix /var/wazuh-manager/queue/{db,tasks,keystore,authd}.old.$suffix /var/wazuh-manager/data.old.$suffix

From this point, the Wazuh manager API users have the passwords of the old deployment, as listed in the restored ``/etc/wazuh-manager/export/credentials.env`` file.

Worker node
^^^^^^^^^^^

A worker node receives the agent registry and the shared files from the master node. You restore only its configuration, certificates, CA, and indexer credential store.

#. Stop the Wazuh manager.

   .. code-block:: console

      # systemctl stop wazuh-manager

#. Move the CA, certificates, published files, and indexer credential store of the fresh installation aside.

   .. code-block:: bash

      aside=/root/wazuh_manager_replaced_$(date +%F_%H%M%S) && echo $aside
      install -d -m 700 $aside
      for e in ca export certs; do
          [ -e /etc/wazuh-manager/$e ] && mv /etc/wazuh-manager/$e $aside/
        done
      mv /var/wazuh-manager/queue/keystore $aside/

#. Copy the backed-up files in their place.

   .. code-block:: bash

      for e in wazuh-manager.conf wazuh-manager-internal-options.conf local.env ca export certs; do
          [ -e "$bkp_folder/etc/wazuh-manager/$e" ] && cp -a "$bkp_folder/etc/wazuh-manager/$e" /etc/wazuh-manager/
        done
      cp -a $bkp_folder/var/wazuh-manager/queue/keystore /var/wazuh-manager/queue/keystore

#. Set the ownership and permissions.

   .. code-block:: bash

      chown -R wazuh-manager:wazuh-manager /var/wazuh-manager/queue/keystore
      chown root:wazuh-manager /etc/wazuh-manager/wazuh-manager.conf /etc/wazuh-manager/wazuh-manager-internal-options.conf
      chown -R root:wazuh-manager /etc/wazuh-manager/certs && chmod 750 /etc/wazuh-manager/certs && chmod 640 /etc/wazuh-manager/certs/*
      for d in ca export; do
          [ -d /etc/wazuh-manager/$d ] && chown -R root:root /etc/wazuh-manager/$d && chmod 700 /etc/wazuh-manager/$d
        done
      [ -f /etc/wazuh-manager/local.env ] && chown root:root /etc/wazuh-manager/local.env && chmod 600 /etc/wazuh-manager/local.env

#. Check the credentials and the configuration, then start the Wazuh manager.

   .. code-block:: console

      # /var/wazuh-manager/bin/wazuh-manager-resolve-credentials --check
      # /var/wazuh-manager/bin/wazuh-manager-conf validate
      # systemctl start wazuh-manager

#. Confirm that the node joined the cluster. The worker gets the agent registry from the master node at the next cluster synchronization.

   .. code-block:: console

      # /var/wazuh-manager/bin/cluster_control -l
      # tail -n 50 /var/wazuh-manager/logs/cluster.log

#. After you verify the restore, delete the folder of moved files. It holds a private key. Use the ``aside`` value that step 2 printed.

   .. code-block:: console

      # rm -rf $aside

Restoring the Wazuh dashboard
-----------------------------

Follow these steps on every Wazuh dashboard node.

#. Stop the Wazuh dashboard.

   .. code-block:: console

      # systemctl stop wazuh-dashboard

#. Copy the configuration, keystore, and certificates from the backup.

   .. code-block:: console

      # cp -a $bkp_folder/etc/wazuh-dashboard/opensearch_dashboards.yml \
        $bkp_folder/etc/wazuh-dashboard/node.options \
        $bkp_folder/etc/wazuh-dashboard/opensearch_dashboards.keystore /etc/wazuh-dashboard/
      # cp -a $bkp_folder/etc/wazuh-dashboard/certs/. /etc/wazuh-dashboard/certs/

#. Copy the CA, the published files, and ``local.env`` when the backup holds them.

   .. code-block:: bash

      for d in ca export; do
          if [ -d $bkp_folder/etc/wazuh-dashboard/$d ]; then
            mkdir -p /etc/wazuh-dashboard/$d
            cp -a $bkp_folder/etc/wazuh-dashboard/$d/. /etc/wazuh-dashboard/$d/
          fi
        done
      [ -f $bkp_folder/etc/wazuh-dashboard/local.env ] && cp -a $bkp_folder/etc/wazuh-dashboard/local.env /etc/wazuh-dashboard/local.env

#. Set the ownership and permissions.

   .. code-block:: bash

      chown root:wazuh-dashboard /etc/wazuh-dashboard/opensearch_dashboards.yml /etc/wazuh-dashboard/node.options /etc/wazuh-dashboard/opensearch_dashboards.keystore
      chmod 640 /etc/wazuh-dashboard/opensearch_dashboards.yml /etc/wazuh-dashboard/node.options /etc/wazuh-dashboard/opensearch_dashboards.keystore
      chown -R root:wazuh-dashboard /etc/wazuh-dashboard/certs && chmod 750 /etc/wazuh-dashboard/certs
      find /etc/wazuh-dashboard/certs -type f -exec chmod 640 {} +
      for d in ca export; do
          [ -d /etc/wazuh-dashboard/$d ] && chown -R root:root /etc/wazuh-dashboard/$d && chmod 700 /etc/wazuh-dashboard/$d
        done
      [ -f /etc/wazuh-dashboard/local.env ] && chown root:root /etc/wazuh-dashboard/local.env && chmod 600 /etc/wazuh-dashboard/local.env

#. Restore your custom assets, if you backed up any. Replace ``<PATH_TO_ASSET>`` with the full path of each file. The ``cp -a`` command keeps the owner and mode the file had on the old server.

   .. code-block:: console

      # cp -a $bkp_folder<PATH_TO_ASSET> <PATH_TO_ASSET>

#. Restart the Wazuh dashboard.

   .. code-block:: console

      # systemctl restart wazuh-dashboard

#. Import the saved objects:

   #. Open the Wazuh dashboard and go to **Dashboard management** > **Dashboards Management** > **Saved objects**.

   #. Click **Import** and select the file you exported.

   #. If you use multitenancy, import each file into its own tenant.

If you installed a distributed deployment with the Wazuh installation assistant, use the ``wazuh-install-files.tar`` file of the old deployment from now on. If the fresh installation created one, delete it, because its passwords no longer match and it holds private keys.

Restoring the deployment root CA
--------------------------------

If the backup holds the ``wazuh-ca`` directory, copy it back to its original location. Replace ``<WAZUH_CA_DIRECTORY>`` with the full path it had on the old server. If the backup also holds the ``wazuh-install-files.tar`` file, copy it back with the last command. Replace ``<PATH_TO_WAZUH_INSTALL_FILES_TAR>`` with the full path it had.

.. code-block:: console

   # mkdir -p -m 700 <WAZUH_CA_DIRECTORY>
   # cp -a $bkp_folder<WAZUH_CA_DIRECTORY>/. <WAZUH_CA_DIRECTORY>/
   # cp -a $bkp_folder<PATH_TO_WAZUH_INSTALL_FILES_TAR> <PATH_TO_WAZUH_INSTALL_FILES_TAR>

Restoring the indexed data
--------------------------

To restore the events, findings, and custom detection content, copy the ``wazuh_snapshots.tar.gz`` file to the ``/root`` directory of a Wazuh indexer node. Extract it with ``tar -C /var/lib/wazuh-indexer -xpzf /root/wazuh_snapshots.tar.gz``, then register the same repository, as described in :ref:`backup_guide_indexed_data`. The restored ``opensearch.yml`` file sets ``path.repo``, so check that it lists the repository on every node. If the repository is on a shared filesystem, extract the archive in its parent directory instead, for example with ``tar -C /mnt``. Skip the extraction if the share still holds the snapshots. Stop the Wazuh manager on every Wazuh manager node with ``systemctl stop wazuh-manager``. Then run the commands below on the same Wazuh indexer node. They delete the data streams the fresh installation created, with the events and findings it collected, and its detection content indices. Then they restore the snapshot. On a distributed deployment, replace ``127.0.0.1`` with the ``network.host`` value in ``/etc/wazuh-indexer/opensearch.yml`` of the node.

.. code-block:: console
   :emphasize-lines: 3

   # curl --cacert /etc/wazuh-indexer/certs/root-ca.pem --cert /etc/wazuh-indexer/certs/admin.pem --key /etc/wazuh-indexer/certs/admin-key.pem -XDELETE "https://127.0.0.1:9200/_data_stream/wazuh-events-v5-*,wazuh-findings-v5-*"
   # curl --cacert /etc/wazuh-indexer/certs/root-ca.pem --cert /etc/wazuh-indexer/certs/admin.pem --key /etc/wazuh-indexer/certs/admin-key.pem -XDELETE "https://127.0.0.1:9200/wazuh-threatintel-decoders-a,wazuh-threatintel-integrations-a,wazuh-threatintel-policies-a,wazuh-threatintel-rules-a,wazuh-threatintel-kvdbs-a,wazuh-threatintel-filters-a,.opensearch-sap-custom-rules-config"
   # curl --cacert /etc/wazuh-indexer/certs/root-ca.pem --cert /etc/wazuh-indexer/certs/admin.pem --key /etc/wazuh-indexer/certs/admin-key.pem -XPOST "https://127.0.0.1:9200/_snapshot/<REPOSITORY_NAME>/<SNAPSHOT_NAME>/_restore?wait_for_completion=true" -H 'Content-Type: application/json' -d '{"indices": "wazuh-events-v5-*,wazuh-findings-v5-*,wazuh-threatintel-decoders-a,wazuh-threatintel-integrations-a,wazuh-threatintel-policies-a,wazuh-threatintel-rules-a,wazuh-threatintel-kvdbs-a,wazuh-threatintel-filters-a,.opensearch-sap-custom-rules-config", "include_global_state": false}'

Each delete returns ``{"acknowledged":true}``. The restore lists the restored ``.ds-wazuh-events-v5-*`` and ``.ds-wazuh-findings-v5-*`` indices with the detection content indices, and shows ``"failed":0`` in the shards object. After the restore, start the Wazuh manager on every Wazuh manager node, the master node first, with ``systemctl start wazuh-manager``. For the restore options, see the `OpenSearch snapshot documentation <https://docs.opensearch.org/3.6/tuning-your-cluster/availability-and-recovery/snapshots/snapshot-restore/>`__. If you created custom log types or detectors in Security Analytics, create them again after the restore.

Verifying the data restoration
------------------------------

#. On each node, check that the services of the components it runs are active. Leave the other components out of the command. Each one shows ``active (running)``.

   .. code-block:: console

      # systemctl status wazuh-indexer wazuh-manager wazuh-dashboard

#. On the Wazuh manager master node, check the restored agent registry. The output shows ``ok``, then one line per agent with its ID and name, such as ``1 Ubuntu24``.

   .. code-block:: console

      # /var/wazuh-manager/framework/python/bin/python3 -I -c 'import sqlite3, sys; c = sqlite3.connect("file:%s?mode=ro" % sys.argv[1], uri=True); print(c.execute("PRAGMA integrity_check").fetchone()[0]); [print(*r) for r in c.execute("SELECT id, name FROM agent")]' /var/wazuh-manager/queue/db/global.db

#. Check the Wazuh manager log for errors. If the log shows a warning that the CA bundle ``/etc/wazuh-manager/certs/root-ca.pem`` changed outside the tool, the warning is harmless.

   .. code-block:: console

      # tail -n 100 /var/wazuh-manager/logs/wazuh-manager.log

#. Log in to the Wazuh dashboard with the password of the old deployment. Confirm that your agents, saved objects, and restored data appear. The agent status comes from the restored registry, so check it again after you restore the agents.

#. After you verify the restore, delete the backup folder and the archive on each node with ``rm -rf $bkp_folder /root/wazuh_central_components.tar.gz``, because they hold private keys. Also delete ``/root/wazuh_snapshots.tar.gz`` from the Wazuh indexer node where you restored the snapshots.
