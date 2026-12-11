.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: Learn how to keep a backup of key files of your Wazuh agent installation.

Wazuh agent
===========

Follow these steps to create a backup of your Wazuh agent installation.

.. note::

   You need elevated privileges to execute the commands below.

Preparing the backup
--------------------

#. On the agent endpoint, run the following commands to create the destination folder for the files. The folder name includes the date and time, which keeps each backup separate from older ones.

   .. tabs::

      .. group-tab:: Linux

         .. code-block:: console

            # bkp_folder=~/wazuh_files_backup/$(date +%F_%H-%M-%S)
            # mkdir -p $bkp_folder && echo $bkp_folder

      .. group-tab:: Windows

         .. note::

            Run the Windows commands in PowerShell as an administrator.

         .. code-block:: ps1con

            > $timestamp = Get-Date -Format "yyyy-MM-dd_HH-mm-ss"
            > $bkp_folder = Join-Path -Path $env:USERPROFILE -ChildPath "wazuh_files_backup\$timestamp"
            > New-Item -Path $bkp_folder -ItemType Directory -Force | Out-Null ; Write-Output $bkp_folder

      .. group-tab:: macOS

         .. code-block:: console

            # bkp_folder=~/wazuh_files_backup/$(date +%F_%H-%M-%S)
            # mkdir -p $bkp_folder && echo $bkp_folder

Backing up a Wazuh agent
------------------------

#. Back up Wazuh agent data, certificates, and configuration files.

   .. tabs::

      .. group-tab:: Linux

         .. code-block:: console

            # rsync -aREz \
            /var/ossec/etc/client.keys \
            /var/ossec/etc/ossec.conf \
            /var/ossec/etc/internal_options.conf \
            /var/ossec/etc/local_internal_options.conf \
            /var/ossec/etc/*.pem \
            /var/ossec/logs/ \
            /var/ossec/queue/rids/ $bkp_folder

      .. group-tab:: Windows

         .. code-block:: ps1con

            > Copy-Item "C:\Program Files (x86)\ossec-agent\client.keys" $bkp_folder -Recurse -Force
            > Copy-Item "C:\Program Files (x86)\ossec-agent\ossec.conf" $bkp_folder -Recurse -Force
            > Copy-Item "C:\Program Files (x86)\ossec-agent\internal_options.conf" $bkp_folder -Recurse -Force
            > Copy-Item "C:\Program Files (x86)\ossec-agent\local_internal_options.conf" $bkp_folder -Recurse -Force
            > Copy-Item "C:\Program Files (x86)\ossec-agent\*.pem" $bkp_folder -Recurse -Force
            > Copy-Item "C:\Program Files (x86)\ossec-agent\ossec.log" $bkp_folder -Recurse -Force
            > Copy-Item "C:\Program Files (x86)\ossec-agent\logs" "$bkp_folder\logs" -Recurse -Force
            > Copy-Item "C:\Program Files (x86)\ossec-agent\rids" "$bkp_folder\rids" -Recurse -Force

      .. group-tab:: macOS

         .. code-block:: console

            # rsync -aREz \
            /Library/Ossec/etc/client.keys \
            /Library/Ossec/etc/ossec.conf \
            /Library/Ossec/etc/internal_options.conf \
            /Library/Ossec/etc/local_internal_options.conf \
            /Library/Ossec/etc/*.pem \
            /Library/Ossec/logs/ \
            /Library/Ossec/queue/rids/ $bkp_folder

#. Back up your custom files, such as local SCA policies, active response scripts, and wodles. Replace:

   -  ``<SCA_DIRECTORY>`` with the folder that holds your local SCA policy and ``<CUSTOM_SCA_FILE>`` with its file name.
   -  ``<CUSTOM_ACTIVE_RESPONSE_SCRIPT>`` and ``<CUSTOM_WODLE_SCRIPT>`` with your script names.

   .. tabs::

      .. group-tab:: Linux

         .. code-block:: console

            # rsync -aREz /var/ossec/etc/<SCA_DIRECTORY>/<CUSTOM_SCA_FILE> $bkp_folder
            # rsync -aREz /var/ossec/active-response/bin/<CUSTOM_ACTIVE_RESPONSE_SCRIPT> $bkp_folder
            # rsync -aREz /var/ossec/wodles/<CUSTOM_WODLE_SCRIPT> $bkp_folder

      .. group-tab:: Windows

         .. code-block:: ps1con

            > New-Item -Path "$bkp_folder\<SCA_DIRECTORY>", "$bkp_folder\active-response\bin", "$bkp_folder\wodles" -ItemType Directory -Force | Out-Null
            > Copy-Item "C:\Program Files (x86)\ossec-agent\<SCA_DIRECTORY>\<CUSTOM_SCA_FILE>" "$bkp_folder\<SCA_DIRECTORY>" -Force
            > Copy-Item "C:\Program Files (x86)\ossec-agent\active-response\bin\<CUSTOM_ACTIVE_RESPONSE_SCRIPT>" "$bkp_folder\active-response\bin" -Force
            > Copy-Item "C:\Program Files (x86)\ossec-agent\wodles\<CUSTOM_WODLE_SCRIPT>" "$bkp_folder\wodles" -Force

      .. group-tab:: macOS

         .. code-block:: console

            # rsync -aREz /Library/Ossec/etc/<SCA_DIRECTORY>/<CUSTOM_SCA_FILE> $bkp_folder
            # rsync -aREz /Library/Ossec/active-response/bin/<CUSTOM_ACTIVE_RESPONSE_SCRIPT> $bkp_folder
            # rsync -aREz /Library/Ossec/wodles/<CUSTOM_WODLE_SCRIPT> $bkp_folder

Checking the backup
-------------------

#. Check that the list includes every file you backed up, including your custom files.

   .. tabs::

      .. group-tab:: Linux

         .. code-block:: console

            # find $bkp_folder -type f | sed "s|$bkp_folder/||" | less

      .. group-tab:: Windows

         .. code-block:: ps1con

            > tree (Get-ChildItem "$env:USERPROFILE\wazuh_files_backup" -Directory | Sort-Object LastWriteTime -Descending | Select-Object -First 1 -ExpandProperty FullName) /f

      .. group-tab:: macOS

         .. code-block:: console

            # find $bkp_folder -type f | sed "s|$bkp_folder/||" | less
