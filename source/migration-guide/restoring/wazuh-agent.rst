.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: Learn how to restore a backup of key files of your Wazuh agent installation.

Wazuh agent
===========

Restore your Wazuh agent installation by following these steps. If the old endpoint is still running, stop and disable its Wazuh agent first. Two endpoints must never use the same agent key.

.. note::

   You need root user privileges to execute the commands below.

Linux
-----

You need to have a new installation of the Wazuh agent on a Linux endpoint. Follow the :doc:`deploying Wazuh agents on Linux endpoints </installation-guide/wazuh-agent/wazuh-agent-package-linux>` guide to perform a fresh Wazuh agent installation. Install it without the ``WAZUH_MANAGER`` variable, and don't start it before the restore. Otherwise, the new installation enrolls as a second agent. If that happened, remove the extra agent on the Wazuh server with ``/var/ossec/bin/manage_agents`` ``-r`` ``<NEW_AGENT_ID>`` after the restore.

Preparing the data restoration
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

#. Compress the files generated after performing the steps in the :doc:`../creating/index` section and transfer them to the new endpoint. Run the next steps on the new endpoint.

   .. code-block:: console

      # (umask 077 && tar -cvzf wazuh_agent.tar.gz ~/wazuh_files_backup/)

#. Move the compressed file to the root ``/`` directory of your node:

   .. code-block:: console

      # mv wazuh_agent.tar.gz /
      # cd /

#. Decompress the backup files and change to the backup directory. Replace ``<DATE_TIME>`` with its name, which is the date and time of the backup.

   .. code-block:: console
      :emphasize-lines: 2

      # tar -xzvf wazuh_agent.tar.gz
      # cd ~/wazuh_files_backup/<DATE_TIME>

Restoring Wazuh agent files on Linux endpoints
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Perform the steps below to restore Wazuh agent files on a Linux endpoint.

#. Stop the Wazuh agent to prevent any modification to the Wazuh agent files during the restore process:

   .. code-block:: console

      # systemctl stop wazuh-agent

#. Restore Wazuh agent data, certificates, and configuration files, and change the file permissions and ownerships accordingly:

   .. code-block:: console

      # cp var/ossec/etc/client.keys /var/ossec/etc/
      # chown wazuh:wazuh /var/ossec/etc/client.keys
      # cp var/ossec/etc/ossec.conf /var/ossec/etc/
      # chown root:wazuh /var/ossec/etc/ossec.conf
      # cp var/ossec/etc/internal_options.conf /var/ossec/etc/
      # chown root:wazuh /var/ossec/etc/internal_options.conf
      # cp var/ossec/etc/local_internal_options.conf /var/ossec/etc/
      # chown root:wazuh /var/ossec/etc/local_internal_options.conf
      # cp -r var/ossec/etc/*.pem /var/ossec/etc/
      # chown -R root:wazuh /var/ossec/etc/*.pem
      # cp -r var/ossec/logs/* /var/ossec/logs/
      # chown -R wazuh:wazuh /var/ossec/logs/
      # cp -r var/ossec/queue/rids/* /var/ossec/queue/rids/
      # chown -R wazuh:wazuh /var/ossec/queue/rids/

#. Restore your custom files, such as local SCA policies, active response scripts, and wodle commands if there are any, and change the file permissions:

   .. code-block:: console

      # mkdir -p /var/ossec/etc/<SCA_DIRECTORY>
      # chown root:wazuh /var/ossec/etc/<SCA_DIRECTORY>
      # chmod 750 /var/ossec/etc/<SCA_DIRECTORY>
      # cp var/ossec/etc/<SCA_DIRECTORY>/<CUSTOM_SCA_FILE> /var/ossec/etc/<SCA_DIRECTORY>/
      # chown root:wazuh /var/ossec/etc/<SCA_DIRECTORY>/<CUSTOM_SCA_FILE>
      # cp var/ossec/active-response/bin/<CUSTOM_ACTIVE_RESPONSE_SCRIPT> /var/ossec/active-response/bin/
      # chown root:wazuh /var/ossec/active-response/bin/<CUSTOM_ACTIVE_RESPONSE_SCRIPT>
      # cp var/ossec/wodles/<CUSTOM_WODLE_SCRIPT> /var/ossec/wodles/
      # chown root:wazuh /var/ossec/wodles/<CUSTOM_WODLE_SCRIPT>

#. Start the Wazuh agent service:

   .. code-block:: console

      # systemctl start wazuh-agent

Windows
-------

You need to have a new installation of the Wazuh agent on a Windows endpoint. Follow the :doc:`Installing Wazuh agents on Windows endpoints </installation-guide/wazuh-agent/wazuh-agent-package-windows>` guide to perform a fresh Wazuh agent installation. Install it without the ``WAZUH_MANAGER`` variable, and don't start it before the restore. Otherwise, the new installation enrolls as a second agent. If that happened, remove the extra agent on the Wazuh server with ``/var/ossec/bin/manage_agents`` ``-r`` ``<NEW_AGENT_ID>`` after the restore.

Preparing the data restoration
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

#. Compress the files generated after performing the steps in the :doc:`../creating/index` section and transfer them to the ``Downloads`` directory of the respective agent endpoints.

#. Decompress the file using `7-Zip <https://www.7-zip.org/>`__ or any of your preferred tools.

Restoring Wazuh agent files on Windows endpoints
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Perform the steps below to restore Wazuh agent files on a Windows endpoint.

#. Stop the Wazuh agent to prevent changes to its files during the restore. Run the following command in PowerShell as an administrator:

   .. code-block:: ps1con

      > NET STOP WazuhSvc

#. Launch PowerShell as an administrator and go to the ``wazuh_files_backup\<DATE_TIME>`` folder that contains the backup files. ``<DATE_TIME>`` is the date and time of the backup.

#. Run the following commands to copy the Wazuh agent data, certificates, and configurations. Replace ``<BACKUP_FOLDER_PATH>`` with the full path of that folder:

   .. code-block:: ps1con
      :emphasize-lines: 1

      > $bkp_folder = "<BACKUP_FOLDER_PATH>"
      > Copy-Item "$bkp_folder\client.keys" "C:\Program Files (x86)\ossec-agent" -Recurse -Force
      > Copy-Item "$bkp_folder\ossec.conf" "C:\Program Files (x86)\ossec-agent" -Recurse -Force
      > Copy-Item "$bkp_folder\internal_options.conf" "C:\Program Files (x86)\ossec-agent" -Recurse -Force
      > Copy-Item "$bkp_folder\local_internal_options.conf" "C:\Program Files (x86)\ossec-agent" -Recurse -Force
      > Copy-Item "$bkp_folder\*.pem" "C:\Program Files (x86)\ossec-agent" -Recurse -Force
      > Copy-Item "$bkp_folder\ossec.log" "C:\Program Files (x86)\ossec-agent" -Recurse -Force
      > Copy-Item "$bkp_folder\logs\*" "C:\Program Files (x86)\ossec-agent\logs" -Recurse -Force
      > Copy-Item "$bkp_folder\rids\*" "C:\Program Files (x86)\ossec-agent\rids" -Recurse -Force

   You can also copy these files using the *drag and drop* method.

#. Restore your custom files, such as local SCA policies, active response scripts, and wodle commands, if there are any.

   .. code-block:: ps1con

      > New-Item -Path "C:\Program Files (x86)\ossec-agent\<SCA_DIRECTORY>" -ItemType Directory -Force | Out-Null
      > Copy-Item "$bkp_folder\<SCA_DIRECTORY>\<CUSTOM_SCA_FILE>" "C:\Program Files (x86)\ossec-agent\<SCA_DIRECTORY>" -Force
      > Copy-Item "$bkp_folder\active-response\bin\<CUSTOM_ACTIVE_RESPONSE_SCRIPT>" "C:\Program Files (x86)\ossec-agent\active-response\bin" -Force
      > Copy-Item "$bkp_folder\wodles\<CUSTOM_WODLE_SCRIPT>" "C:\Program Files (x86)\ossec-agent\wodles" -Force

#. Start the Wazuh agent service by running the following command in PowerShell as an administrator:

   .. code-block:: ps1con

      > NET START WazuhSvc

macOS
-----

You need to have a new installation of the Wazuh agent on a macOS endpoint. Follow the :doc:`Installing Wazuh agents on macOS endpoints </installation-guide/wazuh-agent/wazuh-agent-package-macos>` guide to perform a fresh Wazuh agent installation. Install it without the ``WAZUH_MANAGER`` variable, and don't start it before the restore. Otherwise, the new installation enrolls as a second agent. If that happened, remove the extra agent on the Wazuh server with ``/var/ossec/bin/manage_agents`` ``-r`` ``<NEW_AGENT_ID>`` after the restore.

Preparing the data restoration
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

#. Compress the files generated after performing the steps in the :doc:`../creating/index` section and transfer them to the endpoint with the Wazuh agent installed.

   .. code-block:: console

      # (umask 077 && tar -cvzf wazuh_agent.tar.gz ~/wazuh_files_backup/)

#. Move the compressed file to the root ``/`` directory of your node:

   .. code-block:: console

      # mv wazuh_agent.tar.gz /
      # cd /

#. Decompress the backup files and change to the backup directory. Replace ``<DATE_TIME>`` with its name, which is the date and time of the backup.

   .. code-block:: console
      :emphasize-lines: 2

      # tar -xzvf wazuh_agent.tar.gz
      # cd ~/wazuh_files_backup/<DATE_TIME>

Restoring Wazuh agent files on macOS endpoints
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Perform the steps below to restore Wazuh agent files on a macOS endpoint.

#. Stop the Wazuh agent to prevent any modification to the Wazuh agent files during the restore process:

   .. code-block:: console

      # /Library/Ossec/bin/wazuh-control stop

#. Restore Wazuh agent data, certificates, and configuration files:

   .. code-block:: console

      # cp Library/Ossec/etc/client.keys /Library/Ossec/etc/
      # cp Library/Ossec/etc/ossec.conf /Library/Ossec/etc/
      # cp Library/Ossec/etc/internal_options.conf /Library/Ossec/etc/
      # cp Library/Ossec/etc/local_internal_options.conf /Library/Ossec/etc/
      # cp -R Library/Ossec/etc/*.pem /Library/Ossec/etc/
      # cp -R Library/Ossec/logs/* /Library/Ossec/logs/
      # cp -R Library/Ossec/queue/rids/* /Library/Ossec/queue/rids/

#. Restore custom files, such as local SCA policies, active response, and wodle scripts, if there are any.

   .. code-block:: console

      # mkdir -p /Library/Ossec/etc/<SCA_DIRECTORY>
      # cp Library/Ossec/etc/<SCA_DIRECTORY>/<CUSTOM_SCA_FILE> /Library/Ossec/etc/<SCA_DIRECTORY>/
      # cp Library/Ossec/active-response/bin/<CUSTOM_ACTIVE_RESPONSE_SCRIPT> /Library/Ossec/active-response/bin/
      # cp Library/Ossec/wodles/<CUSTOM_WODLE_SCRIPT> /Library/Ossec/wodles/

#. Start the Wazuh agent service:

   .. code-block:: console

      # /Library/Ossec/bin/wazuh-control start

Verifying data restoration
--------------------------

#. Run the command below on your Wazuh server to check that the Wazuh agent is connected and active. It keeps its original ID and name:

   .. code-block:: console

      # /var/ossec/bin/agent_control -l

#. Using the Wazuh dashboard, navigate to **Active agents**. Select your Wazuh agent to see the data from the backup, such as **Security events**, **Vulnerabilities**, **Security configuration assessment**, and others.
