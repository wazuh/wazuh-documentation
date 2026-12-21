.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: Learn how to back up the configuration, agent key, and identity files of a Wazuh agent on Linux, Windows, and macOS endpoints.

Wazuh agent
===========

Follow these steps on the endpoint of each Wazuh agent you want to back up. Run the Windows commands in PowerShell as an administrator.

Every backup keeps the agent identity: the agent key in ``client.keys``, the trust anchor ``certs/root-ca.pem`` with its ``certs/.anchor-committed`` marker, and ``reenroll.secret``. With them, the restored agent keeps its ID and trusts the same Wazuh manager.

Linux
-----

#. Create the destination folder for the files.

   .. code-block:: console

      # bkp_folder=/root/wazuh_files_backup/$(date +%F_%H-%M-%S)
      # mkdir -p -m 700 $bkp_folder && echo $bkp_folder

#. Back up the configuration directory of the agent.

   .. code-block:: console

      # rsync -aREz /var/ossec/etc/ $bkp_folder

#. Optionally, back up the local databases of the agent: File integrity monitoring, System inventory, and Security Configuration Assessment. The agent rebuilds them after a restore, but the backup keeps their history. Stop the agent while you copy them.

   .. code-block:: console

      # systemctl stop wazuh-agent
      # rsync -aREz \
      /var/ossec/queue/fim/db/ \
      /var/ossec/queue/syscollector/db/ \
      /var/ossec/queue/sca/db/ $bkp_folder
      # systemctl start wazuh-agent

#. Optionally, back up the logs of the agent.

   .. code-block:: console

      # rsync -aREz /var/ossec/logs/ $bkp_folder

#. Back up your custom active response scripts and wodles, if you have any. Adapt the command to your file names.

   .. code-block:: console
      :emphasize-lines: 2,3

      # rsync -aREz \
      /var/ossec/active-response/bin/<CUSTOM_ACTIVE_RESPONSE_SCRIPT> \
      /var/ossec/wodles/<CUSTOM_WODLE_SCRIPT> $bkp_folder

#. Check the backup, then compress it and copy it off the endpoint. After the copy is safe, delete the backup folder and the archive with ``rm -rf $bkp_folder /root/wazuh_agent.tar.gz``. Both hold the agent key.

   .. code-block:: console

      # find $bkp_folder -type f | sed "s|$bkp_folder/||" | less
      # tar -czvf /root/wazuh_agent.tar.gz $bkp_folder
      # chmod 600 /root/wazuh_agent.tar.gz

Windows
-------

#. Create the destination folder in your user profile.

   .. code-block:: ps1con

      > $bkp_folder = Join-Path $env:USERPROFILE "wazuh_files_backup\$(Get-Date -Format 'yyyy-MM-dd_HH-mm-ss')"
      > New-Item -Path $bkp_folder -ItemType Directory -Force | Out-Null
      > Write-Output $bkp_folder

#. Back up the configuration, the agent key, and the identity files of the agent.

   .. code-block:: powershell

      $install_dir = "C:\Program Files (x86)\ossec-agent"
      foreach ($f in "ossec.conf", "client.keys", "local_internal_options.conf", "reenroll.secret") {
          if (Test-Path "$install_dir\$f") { Copy-Item "$install_dir\$f" "$bkp_folder\$f" -Force }
      }
      if (Test-Path "$install_dir\certs") {
          New-Item -Path "$bkp_folder\certs" -ItemType Directory -Force | Out-Null
          Copy-Item "$install_dir\certs\*" "$bkp_folder\certs\" -Force
      }

#. Check the backup, then copy the folder off the endpoint. After the copy is safe, delete the backup folder with ``Remove-Item -Recurse -Force $bkp_folder``. It holds the agent key.

   .. code-block:: ps1con

      > Get-ChildItem $bkp_folder -Recurse -Force | Select-Object FullName

macOS
-----

#. Create the destination folder for the files.

   .. code-block:: console

      # bkp_folder=/var/root/wazuh_files_backup/$(date +%F_%H-%M-%S)
      # mkdir -p -m 700 $bkp_folder && echo $bkp_folder

#. Back up the configuration directory of the agent. As root, ``tar`` records the owners and modes of the files.

   .. code-block:: console

      # tar -czf $bkp_folder/wazuh-agent-etc.tar.gz -C /Library/Ossec etc

#. Optionally, back up the local databases of the agent. Stop the agent while you copy them.

   .. code-block:: console

      # /Library/Ossec/bin/wazuh-control stop
      # tar -czf $bkp_folder/wazuh-agent-db.tar.gz -C /Library/Ossec queue/fim/db queue/syscollector/db queue/sca/db
      # /Library/Ossec/bin/wazuh-control start

#. Optionally, back up the logs of the agent.

   .. code-block:: console

      # tar -czf $bkp_folder/wazuh-agent-logs.tar.gz -C /Library/Ossec logs

#. Back up your custom active response scripts and wodles, if you have any. Adapt the command to your file names.

   .. code-block:: console

      # tar -czf $bkp_folder/wazuh-agent-custom.tar.gz -C /Library/Ossec active-response/bin/<CUSTOM_ACTIVE_RESPONSE_SCRIPT> wodles/<CUSTOM_WODLE_SCRIPT>

#. Check the backup, then compress it and copy it off the endpoint. After the copy is safe, delete the backup folder and the archive with ``rm -rf $bkp_folder /var/root/wazuh_agent.tar.gz``. Both hold the agent key.

   .. code-block:: console

      # tar -tzf $bkp_folder/wazuh-agent-etc.tar.gz | less
      # tar -czf /var/root/wazuh_agent.tar.gz -C / ${bkp_folder#/}
      # chmod 600 /var/root/wazuh_agent.tar.gz
