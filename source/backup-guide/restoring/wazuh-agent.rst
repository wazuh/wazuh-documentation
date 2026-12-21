.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: Learn how to restore a Wazuh agent from a backup on Linux, Windows, and macOS endpoints, keeping its agent ID and identity.

Wazuh agent
===========

Follow these steps on the endpoint of each Wazuh agent you restore. Run the Windows commands in PowerShell as an administrator.

First, install the same Wazuh agent version on the endpoint, without enrolling it. The restored files give the agent its old identity, and the Wazuh manager still has its key.

Restore the trust anchor ``certs/root-ca.pem`` and the ``certs/.anchor-committed`` marker together. An agent that finds the marker without the anchor refuses to start, with error ``(4125)``.

If the old endpoint still runs, stop and disable its Wazuh agent first. Two endpoints must never use the same agent key.

Linux
-----

Preparing the data restoration
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

#. Copy the ``wazuh_agent.tar.gz`` file to the ``/root`` directory of the endpoint.

#. Decompress the backup and set the backup folder. Replace ``<DATE_TIME>`` with the date and time in the name of the backup folder.

   .. code-block:: console
      :emphasize-lines: 2

      # tar -xzvpf /root/wazuh_agent.tar.gz -C /
      # bkp_folder=/root/wazuh_files_backup/<DATE_TIME>
      # ls $bkp_folder

Restoring Wazuh agent files
^^^^^^^^^^^^^^^^^^^^^^^^^^^

#. Stop the Wazuh agent.

   .. code-block:: console

      # systemctl stop wazuh-agent

#. Move the configuration directory of the fresh installation aside, and copy the backed-up one in its place.

   .. code-block:: console

      # mv /var/ossec/etc /var/ossec/etc.old.$(date +%F_%H%M%S)
      # cp -a $bkp_folder/var/ossec/etc /var/ossec/etc

#. Set the owner and mode of the agent key and the configuration file.

   .. code-block:: console

      # chown root:wazuh /var/ossec/etc/client.keys /var/ossec/etc/ossec.conf
      # chmod 640 /var/ossec/etc/client.keys /var/ossec/etc/ossec.conf

   Keep the other owners as the copy restores them. The ``wazuh`` user owns ``certs/root-ca.pem``, so the agent can update it when the Wazuh manager CA changes.

#. Optionally, restore the local databases.

   .. code-block:: bash

      for d in fim/db syscollector/db sca/db; do
          if [ -d "$bkp_folder/var/ossec/queue/$d" ]; then
            rm -f /var/ossec/queue/$d/*
            cp -a "$bkp_folder/var/ossec/queue/$d/." /var/ossec/queue/$d/
          fi
        done

#. Restore your custom active response scripts and wodles, if you backed up any. Adapt the command to your file names.

   .. code-block:: console

      # cp -a $bkp_folder/var/ossec/active-response/bin/<CUSTOM_ACTIVE_RESPONSE_SCRIPT> /var/ossec/active-response/bin/
      # cp -a $bkp_folder/var/ossec/wodles/<CUSTOM_WODLE_SCRIPT> /var/ossec/wodles/

#. Check the identity files. The output shows these owners and modes:

   .. code-block:: console

      # ls -la /var/ossec/etc/certs/ /var/ossec/etc/reenroll.secret

   -  ``/var/ossec/etc/certs/``: ``root:wazuh``, mode ``1770`` (``drwxrwx--T``)

      -  ``root-ca.pem``: ``wazuh:wazuh``, mode ``640``
      -  ``.anchor-committed``: ``root:wazuh``, mode ``600`` or ``640``
      -  ``reenroll.secret``: mode ``640``

#. Enable and start the Wazuh agent.

   .. code-block:: console

      # systemctl daemon-reload && systemctl enable --now wazuh-agent

Windows
-------

#. Copy the backup folder to the endpoint.

#. Stop the Wazuh agent.

   .. code-block:: ps1con

      > Stop-Service -Name WazuhSvc

#. Copy the configuration, the agent key, and the identity files to the installation folder. Replace ``<BACKUP_FOLDER>`` with the full path of the backup folder.

   .. code-block:: powershell
      :emphasize-lines: 1

      $bkp_folder = "<BACKUP_FOLDER>"
      $install_dir = "C:\Program Files (x86)\ossec-agent"
      foreach ($f in "ossec.conf", "client.keys", "local_internal_options.conf", "reenroll.secret") {
          if (Test-Path "$bkp_folder\$f") { Copy-Item "$bkp_folder\$f" "$install_dir\$f" -Force }
      }
      if (Test-Path "$bkp_folder\certs") {
          New-Item -Path "$install_dir\certs" -ItemType Directory -Force | Out-Null
          Copy-Item "$bkp_folder\certs\*" "$install_dir\certs\" -Force
      }

#. Start the Wazuh agent.

   .. code-block:: ps1con

      > Start-Service -Name WazuhSvc
      > Get-Service -Name WazuhSvc

macOS
-----

#. Copy the ``wazuh_agent.tar.gz`` file to the ``/var/root`` directory of the endpoint.

#. Decompress the backup and set the backup folder. Replace ``<DATE_TIME>`` with the date and time in the name of the backup folder. On macOS, ``/var`` is a link to ``/private/var``, so the archive extracts into ``/private``.

   .. code-block:: console
      :emphasize-lines: 2

      # tar -xzpf /var/root/wazuh_agent.tar.gz -C /private
      # bkp_folder=/var/root/wazuh_files_backup/<DATE_TIME>

#. Stop the Wazuh agent.

   .. code-block:: console

      # /Library/Ossec/bin/wazuh-control stop

#. Move the configuration directory of the fresh installation aside, and extract the backed-up one. As root, ``tar`` restores the recorded owners and modes.

   .. code-block:: console

      # mv /Library/Ossec/etc /Library/Ossec/etc.old.$(date +%F_%H%M%S)
      # tar -xzpf $bkp_folder/wazuh-agent-etc.tar.gz -C /Library/Ossec

#. Optionally, restore the local databases.

   .. code-block:: console

      # [ -f $bkp_folder/wazuh-agent-db.tar.gz ] && tar -xzpf $bkp_folder/wazuh-agent-db.tar.gz -C /Library/Ossec

#. Restore your custom active response scripts and wodles, if you backed up any.

   .. code-block:: console

      # tar -xzpf $bkp_folder/wazuh-agent-custom.tar.gz -C /Library/Ossec

#. Start the Wazuh agent and check its status.

   .. code-block:: console

      # /Library/Ossec/bin/wazuh-control start
      # /Library/Ossec/bin/wazuh-control status

Verifying the data restoration
------------------------------

#. On the endpoint, check the agent log for connection errors. The log is ``/var/ossec/logs/ossec.log`` on Linux, ``/Library/Ossec/logs/ossec.log`` on macOS, and ``C:\Program Files (x86)\ossec-agent\ossec.log`` on Windows. On Windows, run ``Get-Content "C:\Program Files (x86)\ossec-agent\ossec.log" -Tail 50``. On Linux, run the following command.

   .. code-block:: console

      # tail -n 50 /var/ossec/logs/ossec.log

#. Open the Wazuh dashboard and confirm that the agent is active, with its original ID and name and a recent last keep-alive time.

#. After you verify the restore, delete the backup folder and the archive from the endpoint, because they hold the agent key. On Linux, run ``rm -rf $bkp_folder /root/wazuh_agent.tar.gz``. On macOS, run ``rm -rf $bkp_folder /var/root/wazuh_agent.tar.gz``. On Windows, delete the backup folder you copied to the endpoint.
