.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: Learn how to back up the Wazuh indexer, Wazuh manager, and Wazuh dashboard files, the deployment root CA, and the indexed data of your Wazuh central components.

Wazuh central components
========================

Follow these steps on every node you want to back up. On each node, follow only the sections for the components it runs. Copying files alone doesn't back up the data in the Wazuh indexer. Take a snapshot once per Wazuh indexer cluster, as described in :ref:`backup_guide_indexed_data`.

Preparing the backup
--------------------

#. Create the destination folder for the files. Add the date and time of the backup to the folder name to keep backups apart.

   .. code-block:: console

      # bkp_folder=/root/wazuh_files_backup/$(date +%F_%H-%M-%S)
      # mkdir -p -m 700 $bkp_folder && echo $bkp_folder

#. Save the hostname and IP addresses of the node. The new server must use the same ones, because the restored certificates and settings name them.

   .. code-block:: console

      # cat /etc/*release* > $bkp_folder/host-info.txt
      # echo -e "\n$(hostname): $(hostname -I)" >> $bkp_folder/host-info.txt

Backing up the Wazuh indexer
----------------------------

Follow these steps on every Wazuh indexer node.

#. With the Wazuh indexer running, save the security configuration of the cluster to the ``/etc/wazuh-indexer/wazuh-indexer-security/`` directory. The saved files then include the users, roles, and role mappings you created in the Wazuh dashboard or through the API.

   .. code-block:: console

      # /usr/share/wazuh-indexer/bin/indexer-security-init.sh --options "-backup /etc/wazuh-indexer/wazuh-indexer-security -icl -nhnv"

#. Back up the certificates and configuration files of the Wazuh indexer.

   .. code-block:: console

      # rsync -aREz \
      /etc/wazuh-indexer/certs/ \
      /etc/wazuh-indexer/export/ \
      /etc/wazuh-indexer/jvm.options \
      /etc/wazuh-indexer/jvm.options.d \
      /etc/wazuh-indexer/log4j2.properties \
      /etc/wazuh-indexer/opensearch.yml \
      /etc/wazuh-indexer/opensearch.keystore \
      /etc/wazuh-indexer/wazuh-indexer-security/ \
      /etc/wazuh-indexer/wazuh-indexer-setup/ \
      /usr/lib/sysctl.d/wazuh-indexer.conf $bkp_folder

#. Back up the files that exist only on some installations: the certificate authority in ``ca/``, the ``local.env`` file, and the plugin configuration directories.

   .. code-block:: bash

      for p in /etc/wazuh-indexer/ca/ \
          /etc/wazuh-indexer/local.env \
          /etc/wazuh-indexer/wazuh-indexer-reports-scheduler/ \
          /etc/wazuh-indexer/wazuh-indexer-notifications/ \
          /etc/wazuh-indexer/wazuh-indexer-notifications-core/ \
          /etc/wazuh-indexer/wazuh-indexer-security-analytics/; do
          [ -e "$p" ] && rsync -aREz "$p" $bkp_folder
        done

   The ``ca/`` directory holds the certificate authority that signed the node certificates. It includes the private key ``ca/root-ca.key`` when the package created the CA.

Backing up the Wazuh manager
----------------------------

Follow these steps on every Wazuh manager node. The backup keeps the configuration in ``/etc/wazuh-manager/`` and the state in ``/var/wazuh-manager/``.

#. Stop the Wazuh manager so the databases are copied in a consistent state.

   .. code-block:: console

      # systemctl stop wazuh-manager

#. Back up the configuration, credentials, databases, and detection content.

   .. code-block:: console

      # rsync -aREz \
      /etc/wazuh-manager/ \
      /var/wazuh-manager/api/configuration/ \
      /var/wazuh-manager/queue/db/ \
      /var/wazuh-manager/queue/tasks/ \
      /var/wazuh-manager/queue/keystore/ \
      /var/wazuh-manager/queue/authd/ \
      /var/wazuh-manager/data/ $bkp_folder

   The command copies the following files and directories:

   -  **Configuration**: ``/etc/wazuh-manager/``, including ``wazuh-manager.conf``, ``wazuh-manager-internal-options.conf``, the agent groups in ``shared/``, and the agent keys in ``client.keys``.
   -  **Certificates and credentials**: ``/etc/wazuh-manager/certs/``, ``/etc/wazuh-manager/ca/``, ``/etc/wazuh-manager/export/``, and ``/etc/wazuh-manager/local.env`` when it exists. The ``ca/root-ca.key`` file is the private key of the manager CA.
   -  **Wazuh manager API**: ``/var/wazuh-manager/api/configuration/``, with ``api.yaml`` and the users, roles, and policies in ``security/rbac.db``.
   -  **Agent registry**: ``/var/wazuh-manager/queue/db/global.db``, with the agents, their groups, and their metadata.
   -  **Task history**: ``/var/wazuh-manager/queue/tasks/``, with the agent upgrade and manager task history in ``tasks.db``.
   -  **Indexer credential store**: ``/var/wazuh-manager/queue/keystore/``. The Wazuh manager uses it to authenticate to the Wazuh indexer.
   -  **Pending agent deletions**: ``/var/wazuh-manager/queue/authd/``, with the agent deletions and credentials that the Wazuh indexer and the agent registry have not received yet.
   -  **Detection content**: ``/var/wazuh-manager/data/``, with the ruleset and other engine content, the indicators of compromise, and the GeoIP and timezone databases. Custom decoders, rules, and integrations are stored in the Wazuh indexer. The snapshot in :ref:`backup_guide_indexed_data` keeps them.

#. Optionally, back up the logs of the Wazuh manager. They can be large.

   .. code-block:: console

      # rsync -aREz /var/wazuh-manager/logs/ $bkp_folder

#. Start the Wazuh manager.

   .. code-block:: console

      # systemctl start wazuh-manager

In a cluster, back up the worker nodes too. Each worker keeps its own certificates, CA, and indexer credential store.

Backing up the Wazuh dashboard
------------------------------

Follow these steps on every Wazuh dashboard node.

#. Back up the configuration, keystore, and certificates of the Wazuh dashboard. Keep the keystore and ``opensearch_dashboards.yml`` together. Between them, they hold the ``wazuh_ai_assistant.encryptionKey`` value that the AI Assistant uses to encrypt the API keys of its providers.

   .. code-block:: console

      # rsync -aREz \
      /etc/wazuh-dashboard/opensearch_dashboards.yml \
      /etc/wazuh-dashboard/node.options \
      /etc/wazuh-dashboard/opensearch_dashboards.keystore \
      /etc/wazuh-dashboard/certs/ $bkp_folder

#. Back up the certificate authority, the published files, and the ``local.env`` file when they exist.

   .. code-block:: bash

      for p in /etc/wazuh-dashboard/ca/ \
          /etc/wazuh-dashboard/export/ \
          /etc/wazuh-dashboard/local.env; do
          [ -e "$p" ] && rsync -aREz "$p" $bkp_folder
        done

#. If the Wazuh dashboard serves custom assets, such as images for custom branding, back up each file. Replace ``<PATH_TO_ASSET>`` with the full path of the file.

   .. code-block:: console

      # rsync -aREz <PATH_TO_ASSET> $bkp_folder

#. Export the saved objects, such as dashboards, visualizations, and index patterns.

   #. Open the Wazuh dashboard and go to **Dashboard management** > **Dashboards Management** > **Saved objects**.

   #. Click **Export all objects**, or select the objects you want and click **Export**.

   #. Keep the downloaded file with the backup.

If you use multitenancy, repeat the export in each tenant and keep one file per tenant.

Backing up the deployment root CA
---------------------------------

To add nodes or renew certificates later, you need the root CA of the deployment. If you generated the configuration files with ``wazuh-install-|WAZUH_CURRENT|.sh -g``, back up the ``wazuh-ca`` directory of the host where you ran it. It holds the root CA, its private key, and the generated passwords in ``credentials.env``.

The directory is ``wazuh-ca`` next to ``wazuh-install-|WAZUH_CURRENT|.sh``, or the absolute path set in the ``WAZUH_CA_DIR`` environment variable. Replace ``<WAZUH_CA_DIRECTORY>`` with that full path.

.. code-block:: console

   # rsync -aREz <WAZUH_CA_DIRECTORY> $bkp_folder

If you keep the ``wazuh-install-files.tar`` file to add nodes later, back it up too. Replace ``<PATH_TO_WAZUH_INSTALL_FILES_TAR>`` with its full path.

.. code-block:: console

   # rsync -aREz <PATH_TO_WAZUH_INSTALL_FILES_TAR> $bkp_folder

.. _backup_guide_indexed_data:

Backing up the indexed data
---------------------------

The steps above keep configuration and credentials. To back up the events, findings, and other data in the Wazuh indexer, take snapshots. Snapshots go to a repository. A filesystem repository must be inside a directory listed in the ``path.repo`` setting. Choose where to keep the snapshots first, as described at the end of this section. Set ``path.repo`` on every node before you back up the Wazuh indexer, so the backup keeps your value.

The packaged ``/etc/wazuh-indexer/opensearch.yml`` file already lists one:

.. code-block:: yaml

   path.repo: ["/var/lib/wazuh-indexer/backup"]

#. Register the repository once, from any node of the cluster. Replace ``<INDEXER_USERNAME>`` and ``<INDEXER_PASSWORD>`` with an administrator user and its password. The ``admin`` password is the ``WAZUH_INDEXER_ADMIN_PASSWORD`` value in ``/etc/wazuh-indexer/export/credentials.env``. Replace ``<INDEXER_IP_ADDRESS>`` with the ``network.host`` value in ``/etc/wazuh-indexer/opensearch.yml``. On an all-in-one deployment, it is ``127.0.0.1``. Replace ``<REPOSITORY_PATH>`` with the directory listed in ``path.repo``, which is ``/var/lib/wazuh-indexer/backup`` by default. In a cluster, it is the mount path of the shared filesystem.

   .. code-block:: console
      :emphasize-lines: 1,3

      # curl -k -u <INDEXER_USERNAME>:<INDEXER_PASSWORD> -XPUT "https://<INDEXER_IP_ADDRESS>:9200/_snapshot/<REPOSITORY_NAME>" \
        -H 'Content-Type: application/json' \
        -d '{"type": "fs", "settings": {"location": "<REPOSITORY_PATH>"}}'

#. Take a snapshot. Then archive the default repository, ``/var/lib/wazuh-indexer/backup``, and copy the archive off the server with the backup folder. If the repository is on a shared filesystem, archive that directory instead. For example, for ``/mnt/wazuh-snapshots``, run ``tar -C /mnt -cpzf /root/wazuh_snapshots.tar.gz wazuh-snapshots``.

   .. code-block:: console
      :emphasize-lines: 1

      # curl -k -u <INDEXER_USERNAME>:<INDEXER_PASSWORD> -XPUT "https://<INDEXER_IP_ADDRESS>:9200/_snapshot/<REPOSITORY_NAME>/<SNAPSHOT_NAME>?wait_for_completion=true"
      # tar -C /var/lib/wazuh-indexer -cpzf /root/wazuh_snapshots.tar.gz backup
      # chmod 600 /root/wazuh_snapshots.tar.gz

The response shows ``"state":"SUCCESS"``, and ``"failed":0`` in the shards object. Write down the snapshot name, because you need it to restore the data. For the snapshot options, see the `OpenSearch snapshot documentation <https://docs.opensearch.org/3.6/tuning-your-cluster/availability-and-recovery/snapshots/snapshot-restore/>`__.

Choose where to keep the snapshots:

-  The default location, ``/var/lib/wazuh-indexer/backup``, is on the data disk and fills the same disk. Snapshots there protect you from a deleted index or a failed upgrade. A disk failure or an uninstall of the Wazuh indexer deletes them, so keep ``wazuh_snapshots.tar.gz`` off the server.
-  To keep snapshots on another volume, mount it outside ``/etc/wazuh-indexer``, ``/usr/share/wazuh-indexer``, ``/var/lib/wazuh-indexer``, and ``/var/log/wazuh-indexer``. Then replace the ``path.repo`` value with its path and restart the Wazuh indexer.
-  In a cluster, the repository must be a shared filesystem, mounted at the same path on every node. Give it the same user and group IDs on every node, and list it in ``path.repo`` on every node. Add the mount to ``/etc/fstab`` so it persists after a reboot. For example, for an NFS share, install the NFS client, ``nfs-common`` on Ubuntu and Debian. Add a line such as ``<NFS_SERVER_IP>:<EXPORT_PATH> /mnt/wazuh-snapshots nfs defaults,_netdev 0 0`` to ``/etc/fstab``. Then run ``mkdir -p /mnt/wazuh-snapshots``, ``mount /mnt/wazuh-snapshots``, and ``chown wazuh-indexer:wazuh-indexer /mnt/wazuh-snapshots``.

Checking the backup
-------------------

#. On a Wazuh manager node, verify that the Wazuh manager is active again. The output shows ``active (running)``.

   .. code-block:: console

      # systemctl status wazuh-manager

#. List the backed-up files. On a Wazuh manager node, confirm that the agent registry is in the backup.

   .. code-block:: console

      # find $bkp_folder -type f | sed "s|$bkp_folder/||" | less
      # ls -l $bkp_folder/var/wazuh-manager/queue/db/global.db

#. Compress the backup folder, close it to other users, and copy it off the server. After the copy is safe, delete the backup folder and the archive with ``rm -rf $bkp_folder /root/wazuh_central_components.tar.gz``. Both hold private keys. On the node where you archived the snapshots, delete ``/root/wazuh_snapshots.tar.gz`` the same way.

   .. code-block:: console

      # tar -czvf /root/wazuh_central_components.tar.gz $bkp_folder
      # chmod 600 /root/wazuh_central_components.tar.gz
