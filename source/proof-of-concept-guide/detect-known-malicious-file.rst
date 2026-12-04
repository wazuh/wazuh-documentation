.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: Wazuh enriches events with the Wazuh CTI indicator of compromise feed, creates a finding when a file hash matches a known malicious indicator, and removes the file with Active Response. Learn more in this use case.

Detecting and removing a known malicious file
=============================================

Wazuh enriches events with the :doc:`Wazuh CTI indicator of compromise (IoC) feed </user-manual/capabilities/malware-detection/threat-intelligence>`. When a file hash, IP address, or domain in an event matches a known indicator, Wazuh generates a threat intelligence finding. In this use case, you create the EICAR test file in a directory that Wazuh FIM monitors and check that Wazuh flags its hash. Then you add an Active Response that removes the file from the endpoint. You need no custom rules, decoders, or lists.

.. note::

   The EICAR test file is a harmless standard string made for testing anti-malware tools. See the `EICAR test file <https://www.eicar.org/download-anti-malware-testfile/>`__ page for details.

Endpoints
---------

+---------------------+-----------------------------------------------------------------------------------------------------------------+
| Endpoint            | Role                                                                                                            |
+=====================+=================================================================================================================+
| Ubuntu 24.04        | FIM monitors ``/root``, where you create the EICAR file. The Active Response removes it.                        |
+---------------------+-----------------------------------------------------------------------------------------------------------------+
| Windows Server 2022 | FIM monitors ``C:\Users\<USER_NAME>\Desktop``, where you create the EICAR file. The Active Response removes it. |
+---------------------+-----------------------------------------------------------------------------------------------------------------+

Configuration
-------------

A restored lab snapshot no longer has the FIM configuration from earlier use cases. Complete the Configuration steps of the :doc:`File integrity monitoring <poc-file-integrity-monitoring>` use case on both endpoints, so FIM monitors the directories in the table above. Then wait for the ``(6009)`` message, ``File integrity monitoring scan ended``, in the Wazuh agent log.

You also install the remove-threat Active Response script on both endpoints. The script reads the finding, checks that the file still has the matching hash, and removes it.

Ubuntu endpoint
^^^^^^^^^^^^^^^

.. note::

   This script is an example for a lab environment. Review, test, and adapt it to your environment before you use it in production.

#. Create the ``/var/ossec/active-response/bin/remove-threat`` script with the following content:

   .. code-block:: python

      #!/usr/bin/python3
      # Wazuh Active Response: remove a file whose hash matches a known indicator of compromise.
      import datetime
      import hashlib
      import json
      import os
      import sys

      LOG = "/var/ossec/logs/remove-threat.log"


      def file_sha256(path):
          digest = hashlib.sha256()
          with open(path, "rb") as handle:
              for block in iter(lambda: handle.read(65536), b""):
                  digest.update(block)
          return digest.hexdigest()


      def log(message):
          stamp = datetime.datetime.now().strftime("%Y/%m/%d %H:%M:%S")
          with open(LOG, "a") as handle:
              handle.write(f"{stamp} remove-threat: {message}\n")


      def main():
          # Read one line only. wazuh-execd keeps standard input open after it.
          message = json.loads(sys.stdin.readline())
          if message.get("command") != "enable":
              return
          file = message.get("file", {})
          path = file.get("path")
          expected = (file.get("hash", {}).get("sha256") or "").lower()
          if not path or not expected or not os.path.isfile(path):
              return
          # Remove the file only if it still has the hash that matched the indicator.
          if file_sha256(path) != expected:
              log(f"Skipped {path}: the hash changed")
              return
          os.remove(path)
          log(f"Removed {path} ({expected})")


      if __name__ == "__main__":
          main()

#. Set the owner and permissions of the script, and create its log file:

   .. code-block:: console

      $ sudo chown root:wazuh /var/ossec/active-response/bin/remove-threat
      $ sudo chmod 750 /var/ossec/active-response/bin/remove-threat
      $ sudo touch /var/ossec/logs/remove-threat.log

Windows Server endpoint
^^^^^^^^^^^^^^^^^^^^^^^

.. note::

   This script is an example for a lab environment. Review, test, and adapt it to your environment before you use it in production.

#. Create the ``C:\Program Files (x86)\ossec-agent\active-response\bin\remove-threat.ps1`` script with the following content:

   .. code-block:: powershell

      # Wazuh Active Response: remove a file whose hash matches a known indicator of compromise.
      $Log = 'C:\Program Files (x86)\ossec-agent\active-response\remove-threat.log'

      function Write-ArLog($Text) {
          Add-Content -Path $Log -Value ("{0} remove-threat: {1}" -f (Get-Date -Format 'yyyy/MM/dd HH:mm:ss'), $Text)
      }

      # Read one line only. The Wazuh agent keeps standard input open after it.
      $message = [Console]::In.ReadLine() | ConvertFrom-Json
      if ($message.command -ne 'enable') { exit 0 }
      $path = $message.file.path
      $expected = "$($message.file.hash.sha256)".ToUpper()
      if (-not $path -or -not $expected -or -not (Test-Path -LiteralPath $path -PathType Leaf)) { exit 0 }
      # Remove the file only if it still has the hash that matched the indicator.
      if ((Get-FileHash -LiteralPath $path -Algorithm SHA256).Hash -ne $expected) {
          Write-ArLog "Skipped ${path}: the hash changed"
          exit 0
      }
      Remove-Item -LiteralPath $path -Force
      Write-ArLog "Removed $path ($expected)"

#. Create the ``C:\Program Files (x86)\ossec-agent\active-response\bin\remove-threat.cmd`` file with the following content. The Wazuh agent runs the file, and the file passes the finding to the PowerShell script:

   .. code-block:: batch

      @echo off
      powershell.exe -NoProfile -NonInteractive -ExecutionPolicy Bypass -File "%~dp0remove-threat.ps1"

Wazuh dashboard
^^^^^^^^^^^^^^^

You create one Active Response for each operating system and a monitor that runs them for the ``Malicious hash detected`` findings.

Create the Active Responses
~~~~~~~~~~~~~~~~~~~~~~~~~~~

The Active Responses tell the Wazuh agent which script to run. On Windows, the executable name must include the file extension, so you create a separate Active Response for the Windows Server endpoint.

#. Go to **Explore** > **Active Responses** and click **Create active response**.

#. Fill in the following fields.

   +-------------+--------------------------------------------------------------------------------------+
   | Field       | Value                                                                                |
   +=============+======================================================================================+
   | Name        | ``remove_threat_linux``                                                              |
   +-------------+--------------------------------------------------------------------------------------+
   | Description | Removes a file whose hash matches a known indicator of compromise on Linux endpoints |
   +-------------+--------------------------------------------------------------------------------------+
   | Executable  | ``remove-threat``                                                                    |
   +-------------+--------------------------------------------------------------------------------------+
   | Type        | Stateless                                                                            |
   +-------------+--------------------------------------------------------------------------------------+
   | Location    | Local                                                                                |
   +-------------+--------------------------------------------------------------------------------------+

   .. thumbnail:: /images/poc/known-malicious-file-active-response-linux.png
      :title: Active Response for Linux
      :alt: Create active response form with the remove_threat_linux name and the remove-threat executable
      :align: center
      :width: 80%

#. Click **Create**.

#. Click **Create active response** again and create the Active Response for Windows with the following fields.

   +-------------+----------------------------------------------------------------------------------------+
   | Field       | Value                                                                                  |
   +=============+========================================================================================+
   | Name        | ``remove_threat_windows``                                                              |
   +-------------+----------------------------------------------------------------------------------------+
   | Description | Removes a file whose hash matches a known indicator of compromise on Windows endpoints |
   +-------------+----------------------------------------------------------------------------------------+
   | Executable  | ``remove-threat.cmd``                                                                  |
   +-------------+----------------------------------------------------------------------------------------+
   | Type        | Stateless                                                                              |
   +-------------+----------------------------------------------------------------------------------------+
   | Location    | Local                                                                                  |
   +-------------+----------------------------------------------------------------------------------------+

   .. thumbnail:: /images/poc/known-malicious-file-active-response-windows.png
      :title: Active Response for Windows
      :alt: Create active response form with the remove_threat_windows name and the remove-threat.cmd executable
      :align: center
      :width: 80%

#. Click **Create**.

Create the Active Response monitor
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

The monitor matches the ``Malicious hash detected`` findings by their rule ID, ``f6a6bb24-5c6b-5b42-a39a-1d75907f9d9d``, and by the operating system of the endpoint. Each trigger runs the Active Response for one operating system.

#. Go to **Explore** > **Alerting**, select the **Monitors** tab, and click **Create monitor**.

#. Fill in the following fields.

   +-------------------------+---------------------------------------+
   | Field                   | Value                                 |
   +=========================+=======================================+
   | Monitor name            | ``remove_threat_monitor``             |
   +-------------------------+---------------------------------------+
   | Monitor type            | Active Response monitor               |
   +-------------------------+---------------------------------------+
   | Monitor defining method | Visual editor                         |
   +-------------------------+---------------------------------------+
   | Frequency               | By interval                           |
   +-------------------------+---------------------------------------+
   | Run every               | 1 Minute(s)                           |
   +-------------------------+---------------------------------------+
   | Index                   | ``wazuh-findings-v5-system-activity`` |
   +-------------------------+---------------------------------------+

   .. thumbnail:: /images/poc/known-malicious-file-monitor-details.png
      :title: Active Response monitor details
      :alt: Create monitor page with the remove_threat_monitor name and the Active Response monitor type
      :align: center
      :width: 80%

#. In the **Query** section, create the following three queries. Click **Add another query** to add the second and third queries.

   +--------------------+------------------------------+----------+------------------------------------------+
   | Query name         | Field                        | Operator | Value                                    |
   +====================+==============================+==========+==========================================+
   | ``malicious_hash`` | ``wazuh.rule.id``            | is       | ``f6a6bb24-5c6b-5b42-a39a-1d75907f9d9d`` |
   +--------------------+------------------------------+----------+------------------------------------------+
   | ``linux``          | ``wazuh.agent.host.os.type`` | is       | ``linux``                                |
   +--------------------+------------------------------+----------+------------------------------------------+
   | ``windows``        | ``wazuh.agent.host.os.type`` | is       | ``windows``                              |
   +--------------------+------------------------------+----------+------------------------------------------+

   .. thumbnail:: /images/poc/known-malicious-file-monitor-queries.png
      :title: Queries of the monitor
      :alt: Query section with the malicious_hash, linux, and windows queries
      :align: center
      :width: 80%

#. In the **Triggers** section, click **Add trigger** and fill in the following fields. Click **+ Add condition** to add the second condition.

   +--------------------+----------------------------------+
   | Field              | Value                            |
   +====================+==================================+
   | Trigger name       | ``malicious_file_linux``         |
   +--------------------+----------------------------------+
   | Severity level     | 1 (Highest)                      |
   +--------------------+----------------------------------+
   | Trigger conditions | ``malicious_hash`` AND ``linux`` |
   +--------------------+----------------------------------+

#. In the **Actions** subsection, click **Add active response**, enter ``run_remove_threat_linux`` as the **Action name**, and select ``remove_threat_linux`` as the **Active response**.

   .. thumbnail:: /images/poc/known-malicious-file-trigger-linux.png
      :title: Trigger for Linux
      :alt: Trigger malicious_file_linux with the malicious_hash and linux conditions and the run_remove_threat_linux action
      :align: center
      :width: 80%

#. Click **Add another trigger**, expand **New trigger**, and create the trigger for Windows the same way, with the following values.

   +--------------------+------------------------------------+
   | Field              | Value                              |
   +====================+====================================+
   | Trigger name       | ``malicious_file_windows``         |
   +--------------------+------------------------------------+
   | Severity level     | 1 (Highest)                        |
   +--------------------+------------------------------------+
   | Trigger conditions | ``malicious_hash`` AND ``windows`` |
   +--------------------+------------------------------------+
   | Action name        | ``run_remove_threat_windows``      |
   +--------------------+------------------------------------+
   | Active response    | ``remove_threat_windows``          |
   +--------------------+------------------------------------+

   .. thumbnail:: /images/poc/known-malicious-file-trigger-windows.png
      :title: Trigger for Windows
      :alt: Trigger malicious_file_windows with the malicious_hash and windows conditions and the run_remove_threat_windows action
      :align: center
      :width: 80%

#. Click **Create**.

Test the configuration
----------------------

Ubuntu endpoint
^^^^^^^^^^^^^^^

#. Write the EICAR test file to ``/root`` and print its hash:

   .. code-block:: console

      $ sudo su
      # echo 'WDVPIVAlQEFQWzRcUFpYNTQoUF4pN0NDKTd9JEVJQ0FSLVNUQU5EQVJELUFOVElWSVJVUy1URVNULUZJTEUhJEgrSCo=' | base64 -d > /root/eicar.com
      # sha256sum /root/eicar.com
      # exit

   The hash is ``275a021bbfb6489e54d471899f7db9d1663fc695ec2fe2a2c4538aabf651fd0f``.

Windows Server endpoint
^^^^^^^^^^^^^^^^^^^^^^^

Microsoft Defender removes the EICAR file within seconds. Add a Defender exclusion for the monitored folder first.

.. warning::

   The exclusion stops Microsoft Defender from scanning the Desktop folder. Add it only on a lab endpoint, and remove it in :ref:`Clean up <poc_known_malicious_file_clean_up>`.

#. In PowerShell with administrator privileges, add the exclusion and wait for Defender to apply it:

   .. code-block:: ps1con

      > Add-MpPreference -ExclusionPath 'C:\Users\<USER_NAME>\Desktop'
      > Start-Sleep 20

#. Write the EICAR test file and print its hash:

   .. code-block:: ps1con

      > $b = 'WDVPIVAlQEFQWzRcUFpYNTQoUF4pN0NDKTd9JEVJQ0FSLVNUQU5EQVJELUFOVElWSVJVUy1URVNULUZJTEUhJEgrSCo='
      > $s = [Text.Encoding]::ASCII.GetString([Convert]::FromBase64String($b))
      > Set-Content -Path C:\Users\<USER_NAME>\Desktop\eicar.com -Value $s -NoNewline -Encoding ascii
      > (Get-FileHash C:\Users\<USER_NAME>\Desktop\eicar.com -Algorithm SHA256).Hash

   The hash is the same, in uppercase. Defender might still log a detection for the file.

Check the removal
^^^^^^^^^^^^^^^^^

The Active Response removes the file a few minutes after you create it. The detector writes the finding within one or two minutes, the monitor runs every minute, and the Wazuh agent receives the response at its next keep-alive.

#. On the Ubuntu endpoint, check that the file is gone and print the line that the script wrote:

   .. code-block:: console

      $ sudo ls /root/eicar.com
      $ sudo tail -n 1 /var/ossec/logs/remove-threat.log

   The ``ls`` command reports ``No such file or directory``, and the log line is ``remove-threat: Removed /root/eicar.com (275a021bbfb6489e54d471899f7db9d1663fc695ec2fe2a2c4538aabf651fd0f)``.

#. On the Windows Server endpoint, check that the file is gone and print the line that the script wrote:

   .. code-block:: ps1con

      > Test-Path C:\Users\<USER_NAME>\Desktop\eicar.com
      > Get-Content 'C:\Program Files (x86)\ossec-agent\active-response\remove-threat.log' -Tail 1

The ``Test-Path`` command prints ``False``, and the log line starts with ``remove-threat: Removed c:\users\<USER_NAME>\desktop\eicar.com``.

View the findings
-----------------

You see these findings for each endpoint in the Wazuh dashboard:

-  ``Malicious hash detected - <SHA256> <MD5>``, where ``<SHA256>`` and ``<MD5>`` are the file's SHA-256 and MD5 hashes, respectively.
-  ``Wazuh FIM - File created - <FILE_PATH>``, where ``<FILE_PATH>`` is the full path to ``eicar.com``.
-  ``Wazuh FIM - File deleted - <FILE_PATH>``, after the remove-threat script removes the file.
-  A second ``Malicious hash detected`` finding, for the deletion. The monitor runs the Active Response again, and the script exits because the file no longer exists.

In the Wazuh dashboard, go to **Threat intelligence** > **Threat Hunting**, select the **Findings** tab, and add the filter ``file.hash.sha256: "275a021bbfb6489e54d471899f7db9d1663fc695ec2fe2a2c4538aabf651fd0f"``.

.. thumbnail:: /images/poc/known-malicious-file-findings.png
   :title: Findings for the known malicious file
   :alt: Findings tab listing the malicious hash detected and file deleted findings for the Ubuntu and Windows Server endpoints
   :align: center
   :width: 80%

Troubleshooting
---------------

+------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| Check                                    | How                                                                                                                                                                                                                                        |
+==========================================+============================================================================================================================================================================================================================================+
| The file exists with the EICAR hash      | The ``sha256sum`` or ``Get-FileHash`` command prints the hash above. On Windows, a missing file means Defender removed it. Check the exclusion with ``Get-MpPreference``.                                                                  |
+------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| FIM reported the file                    | The ``Wazuh FIM - File created`` finding for ``eicar.com`` is in the list.                                                                                                                                                                 |
+------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| The IoC feed finished loading            | The Wazuh manager log, ``/var/wazuh-manager/logs/wazuh-manager.log``, has ``Synchronized IOC type 'hash_sha256'``. If it shows ``IOC synchronization skipped``, the feed is still loading. Wait, then delete the file and create it again. |
+------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| The ``wazuh-ioc`` integration is enabled | **Ruleset management** > **Overview** shows it enabled. With it off, Wazuh generates no ``Malicious hash detected`` findings.                                                                                                              |
+------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| The monitor sent the response            | In **Explore** > **Discover**, select the ``wazuh-active-responses*`` index pattern. A document with ``wazuh.active_response.name: remove_threat_linux`` or ``remove_threat_windows`` is listed.                                           |
+------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| The Wazuh agent ran the script           | The Wazuh agent log has no ``(1311): Invalid command name`` error. That error means that the script is missing or has the wrong permissions, or that the Windows Active Response doesn't use ``remove-threat.cmd`` as its executable.      |
+------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| The script removed the file              | The ``remove-threat.log`` file has a ``Removed`` line for the file. A ``Skipped`` line means that the file changed after Wazuh generated the finding.                                                                                      |
+------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+

.. _poc_known_malicious_file_clean_up:

Clean up
--------

#. Go to **Explore** > **Alerting** > **Monitors** and delete the ``remove_threat_monitor`` monitor.

#. Go to **Explore** > **Active Responses** and delete ``remove_threat_linux`` and ``remove_threat_windows``.

#. On the Ubuntu endpoint:

   .. code-block:: console

      $ sudo rm -f /root/eicar.com /var/ossec/active-response/bin/remove-threat /var/ossec/logs/remove-threat.log

#. On the Windows Server endpoint, in PowerShell with administrator privileges:

   .. code-block:: ps1con

      > Remove-Item C:\Users\<USER_NAME>\Desktop\eicar.com -Force -ErrorAction SilentlyContinue
      > Remove-Item -Path 'C:\Program Files (x86)\ossec-agent\active-response\bin\remove-threat.*' -Force
      > Remove-Item -Path 'C:\Program Files (x86)\ossec-agent\active-response\remove-threat.log' -Force
      > Remove-MpPreference -ExclusionPath 'C:\Users\<USER_NAME>\Desktop'
