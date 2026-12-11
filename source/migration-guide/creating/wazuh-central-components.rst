.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: Learn how to back up your Wazuh central components, including key files, the Wazuh indexer security configuration, and a Wazuh indexer snapshot.

Wazuh central components
========================

A complete backup of the Wazuh central components has two parts: files on each node, and a snapshot of the Wazuh indexer indices. The files are the configuration files, certificates, keystores, agent databases, and the alert and archive logs. The snapshot holds the indexed alerts and archives, monitoring and statistics data, dashboard saved objects, and index management policies. It keeps the original timestamps of every document.

Copying files alone doesn't back up the indexed data. Follow every section on this page to back up both parts. Run the file backup sections on every node you want to back up, and take the snapshot once per Wazuh indexer cluster.

.. note::

   You need root user privileges to execute the commands below.

Preparing the backup
--------------------

#. Create the destination folder to store the files. For version control, add the date and time of the backup to the name of the folder.

   .. code-block:: console

      # bkp_folder=~/wazuh_files_backup/$(date +%F_%H-%M-%S)
      # mkdir -p $bkp_folder && echo $bkp_folder

#. Save the host information.

   .. code-block:: console

      # cat /etc/*release* > $bkp_folder/host-info.txt
      # echo -e "\n$(hostname): $(hostname -I)" >> $bkp_folder/host-info.txt

Backing up the Wazuh server
---------------------------

#. On every Wazuh server node, back up the Wazuh server configuration files, rules, decoders, CDB lists, and keystores.

   .. code-block:: console

      # rsync -aREz \
      /etc/filebeat/ \
      /var/lib/filebeat/filebeat.keystore \
      /var/ossec/api/configuration/ \
      /var/ossec/etc/client.keys \
      /var/ossec/etc/sslmanager* \
      /var/ossec/etc/ossec.conf \
      /var/ossec/etc/internal_options.conf \
      /var/ossec/etc/local_internal_options.conf \
      /var/ossec/etc/rules/ \
      /var/ossec/etc/decoders/ \
      /var/ossec/etc/lists/ \
      /var/ossec/etc/shared/ \
      /var/ossec/queue/agentless/ \
      /var/ossec/queue/agents-timestamp \
      /var/ossec/queue/fts/ \
      /var/ossec/queue/keystore/ \
      /var/ossec/queue/rids/ \
      /var/ossec/stats/ \
      /var/ossec/var/multigroups/ $bkp_folder

#. If present, back up certificates and additional configuration files. The ``/etc/postfix/`` directory exists only if you configured email alerts through Postfix. For a file that doesn't exist, ``rsync`` reports ``No such file or directory and exit code 23``. You can ignore these messages.

   .. code-block:: console

      # rsync -aREz \
      /etc/postfix/ \
      /var/ossec/etc/*.pem \
      /var/ossec/etc/authd.pass $bkp_folder

#. Back up your custom files. If you have custom active responses, integrations, or wodles, adapt the following command accordingly.

   .. code-block:: console
      :emphasize-lines: 2,3,4

      # rsync -aREz \
      /var/ossec/active-response/bin/<CUSTOM_ACTIVE_RESPONSE_SCRIPT> \
      /var/ossec/integrations/<CUSTOM_INTEGRATION_SCRIPT> \
      /var/ossec/wodles/<CUSTOM_WODLE_SCRIPT> $bkp_folder

   Replace:

   -  ``<CUSTOM_ACTIVE_RESPONSE_SCRIPT>`` with your custom active response scripts
   -  ``<CUSTOM_INTEGRATION_SCRIPT>`` with your custom integration scripts
   -  ``<CUSTOM_WODLE_SCRIPT>`` with your custom wodle scripts

   The Wazuh databases and logs are backed up in the Backing up the Wazuh indexer data section, while the Wazuh manager is stopped.

Backing up the Wazuh indexer and dashboard
------------------------------------------

#. On every Wazuh indexer node, back up the Wazuh indexer certificates and configuration files.

   .. code-block:: console

      # rsync -aREz \
      /etc/wazuh-indexer/certs/ \
      /etc/wazuh-indexer/jvm.options \
      /etc/wazuh-indexer/jvm.options.d \
      /etc/wazuh-indexer/log4j2.properties \
      /etc/wazuh-indexer/opensearch.yml \
      /etc/wazuh-indexer/opensearch.keystore \
      /etc/wazuh-indexer/opensearch-observability/ \
      /etc/wazuh-indexer/opensearch-reports-scheduler/ \
      /etc/wazuh-indexer/opensearch-security/ \
      /usr/lib/sysctl.d/wazuh-indexer.conf $bkp_folder

#. Back up the Wazuh indexer security configuration: internal users and their password hashes, roles, role mappings, tenants, and authentication settings. The files in ``/etc/wazuh-indexer/opensearch-security/`` don't include changes made later through the Wazuh dashboard or the API. Export the active configuration from one Wazuh indexer node instead, and note which node it is. You restore it on the matching new node.

   .. code-block:: console
      :emphasize-lines: 2

      # mkdir -p $bkp_folder/indexer-security
      # export JAVA_HOME=/usr/share/wazuh-indexer/jdk/ && bash /usr/share/wazuh-indexer/plugins/opensearch-security/tools/securityadmin.sh -backup $bkp_folder/indexer-security -icl -nhnv -cacert /etc/wazuh-indexer/certs/root-ca.pem -cert /etc/wazuh-indexer/certs/admin.pem -key /etc/wazuh-indexer/certs/admin-key.pem -h <WAZUH_INDEXER_IP_ADDRESS>

   Replace ``<WAZUH_INDEXER_IP_ADDRESS>`` with the ``network.host`` value in ``/etc/wazuh-indexer/opensearch.yml``. On an all-in-one deployment, this is ``127.0.0.1``.

#. On the Wazuh dashboard node, back up the Wazuh dashboard certificates and configuration files.

   .. code-block:: console

      # rsync -aREz \
      /etc/wazuh-dashboard/certs/ \
      /etc/wazuh-dashboard/opensearch_dashboards.yml \
      /etc/wazuh-dashboard/opensearch_dashboards.keystore \
      /usr/share/wazuh-dashboard/data/wazuh/config/wazuh.yml $bkp_folder

#. On the Wazuh dashboard node, back up your downloads and custom images, if present.

   .. code-block:: console

      # rsync -aREz \
      /usr/share/wazuh-dashboard/data/wazuh/downloads/ \
      /usr/share/wazuh-dashboard/plugins/wazuh/public/assets/custom/images/ $bkp_folder

Backing up the Wazuh indexer data
---------------------------------

A snapshot copies the indices to a snapshot repository, a directory that every Wazuh indexer node can write to. Register the repository once. Later snapshots to the same repository only copy data that changed.

Registering a snapshot repository
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

#. Create the repository directory and give the ``wazuh-indexer`` user ownership of it.

   .. code-block:: console

      # mkdir -p /mnt/snapshots
      # chown wazuh-indexer:wazuh-indexer /mnt/snapshots

   On a multi-node Wazuh indexer cluster, ``/mnt/snapshots`` must be a shared file system mounted on every Wazuh indexer node. Set it up as described in :ref:`Migrating Wazuh indices <migrating_indices_setup_shared_file_system>`, but skip its ``opensearch.yml`` change and restart. Steps 2 and 3 on this page do both. Add the mount to ``/etc/fstab`` so it persists after a reboot.

#. Add the following line to ``/etc/wazuh-indexer/opensearch.yml`` on every Wazuh indexer node. Add it only once. A second ``path.repo`` line stops the Wazuh indexer from starting.

   .. code-block:: yaml

      path.repo: /mnt/snapshots

#. Restart the Wazuh indexer on every Wazuh indexer node.

   .. code-block:: console

      # systemctl restart wazuh-indexer

#. Register the repository. Run this on one Wazuh indexer node.

   .. code-block:: console

      # curl -k --cert /etc/wazuh-indexer/certs/admin.pem --key /etc/wazuh-indexer/certs/admin-key.pem -X PUT "https://<WAZUH_INDEXER_IP_ADDRESS>:9200/_snapshot/wazuh-backup" -H 'Content-Type: application/json' -d '{"type": "fs", "settings": {"location": "/mnt/snapshots"}}'

   The response is ``{"acknowledged":true}``.

Taking the snapshot
^^^^^^^^^^^^^^^^^^^

Stop the Wazuh manager while you take the snapshot and copy the databases and logs. The snapshot then holds every alert that the logs hold.

#. Stop the Wazuh manager service. On a Wazuh server cluster, stop it on every node.

   .. code-block:: console

      # systemctl stop wazuh-manager

   On SysV init systems, run ``service wazuh-manager stop`` instead.

#. Wait one minute so Filebeat sends the last alerts to the Wazuh indexer.

#. Take the snapshot. Run this on one Wazuh indexer node. It covers every index except the security configuration, which you exported earlier.

   .. code-block:: console
      :emphasize-lines: 2

      # snapshot_name=wazuh-$(date +%Y.%m.%d-%H.%M) && echo $snapshot_name
      # curl -k --cert /etc/wazuh-indexer/certs/admin.pem --key /etc/wazuh-indexer/certs/admin-key.pem -X PUT "https://<WAZUH_INDEXER_IP_ADDRESS>:9200/_snapshot/wazuh-backup/$snapshot_name?wait_for_completion=true" -H 'Content-Type: application/json' -d '{"indices": "*,-.opendistro_security", "include_global_state": true}'

   The response ends with ``"state":"SUCCESS"`` and ``"failed":0`` in the shards object. Write down the snapshot name. You need it to restore the data.

#. On every Wazuh server node, back up the Wazuh databases, which hold the data collected from the agents, and the logs, which include the alert and archive files.

   .. code-block:: console

      # rsync -aREz \
      /var/ossec/queue/db/ \
      /var/ossec/logs/ $bkp_folder

#. Start the Wazuh manager service. On a Wazuh server cluster, start it on every node.

   .. code-block:: console

      # systemctl start wazuh-manager

   On SysV init systems, run ``service wazuh-manager start`` instead.

#. On an all-in-one deployment, or a single Wazuh indexer node with a local repository, copy the snapshot repository into the backup folder.

   .. code-block:: console

      # rsync -aREz /mnt/snapshots/ $bkp_folder

   On a shared file system, keep the repository where it is. The new Wazuh indexer cluster mounts it to restore the data.

Checking the backup
-------------------

#. Verify that the Wazuh manager is active:

   .. tabs::

      .. group-tab:: Systemd

         .. code-block:: console

            # systemctl status wazuh-manager

      .. group-tab:: SysV init

         .. code-block:: console

            # service wazuh-manager status

#. Verify that the snapshot completed and lists the indices you expect, such as ``wazuh-alerts-4.x-*``, ``wazuh-archives-4.x-*``, and ``.kibana_1``. Replace ``<SNAPSHOT_NAME>`` with the snapshot name you wrote down:

   .. code-block:: console

      # curl -k --cert /etc/wazuh-indexer/certs/admin.pem --key /etc/wazuh-indexer/certs/admin-key.pem "https://<WAZUH_INDEXER_IP_ADDRESS>:9200/_snapshot/wazuh-backup/<SNAPSHOT_NAME>?pretty"

#. List all the backed-up files:

   .. code-block:: console

      # find $bkp_folder -type f | sed "s|$bkp_folder/||" | less
