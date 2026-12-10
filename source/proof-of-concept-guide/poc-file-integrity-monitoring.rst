.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: The Wazuh File Integrity Monitoring module detects the creation, modification, and deletion of files in monitored directories and shows the user and process behind each change. Learn more about it in this PoC.

File integrity monitoring
=========================

File integrity monitoring (FIM) detects when files are created, changed, or deleted. It helps you audit sensitive files and meet regulatory compliance requirements. In this use case, you configure the :doc:`Wazuh FIM module </user-manual/capabilities/file-integrity/index>` to monitor a directory on the Ubuntu and Windows Server endpoints. With who-data enabled, each finding also shows the user and the process that made the change.

Endpoints
---------

+---------------------+-------------------------------------------------------------------------------+
| Endpoint            | Role                                                                          |
+=====================+===============================================================================+
| Ubuntu 24.04        | The Wazuh FIM module monitors the ``/root`` directory.                        |
+---------------------+-------------------------------------------------------------------------------+
| Windows Server 2022 | The Wazuh FIM module monitors the ``C:\Users\<USER_NAME>\Desktop`` directory. |
+---------------------+-------------------------------------------------------------------------------+

.. _poc_file_integrity_monitoring_configuration:

Configuration
-------------

.. _poc_file_integrity_monitoring_ubuntu_endpoint:

Ubuntu endpoint
^^^^^^^^^^^^^^^

#. Edit the Wazuh agent configuration file ``/var/ossec/etc/ossec.conf``. Add the following lines inside the ``<syscheck>`` block. They monitor ``/root`` with who-data and set ``ebpf`` as the who-data provider:

   .. code-block:: xml

      <directories check_all="yes" report_changes="yes" whodata="yes">/root</directories>

      <whodata>
        <provider>ebpf</provider>
      </whodata>

   .. note::

      The ``ebpf`` provider needs a Linux kernel with BPF ring buffer and BPF Type Format (BTF) support (5.8 or later, which Ubuntu 24.04 meets). If its health check fails, the agent logs ``(6959)`` and switches to the ``audit`` provider, which needs the ``auditd`` package. See :ref:`Who-data monitoring <who-data-monitoring>` for both providers.

   .. note::

      You can monitor any other path by changing the ``<directories>`` value.

#. Restart the Wazuh agent to apply the changes:

   .. code-block:: console

      $ sudo systemctl restart wazuh-agent

Windows Server endpoint
^^^^^^^^^^^^^^^^^^^^^^^

#. Edit ``C:\Program Files (x86)\ossec-agent\ossec.conf``. Add the following line inside the ``<syscheck>`` block and replace ``<USER_NAME>`` with the name of the user:

   .. code-block:: xml

      <directories check_all="yes" report_changes="yes" whodata="yes">C:\Users\<USER_NAME>\Desktop</directories>

#. Restart the Wazuh agent in PowerShell with administrator privileges:

   .. code-block:: ps1con

      > Restart-Service -Name WazuhSvc

To configure multiple agents at once, you can use :doc:`centralized configuration </user-manual/reference/centralized-configuration>` for groups of agents instead of editing each agent.

.. _poc_fim_test_configuration:

Test the configuration
----------------------

Before you start, wait for the Wazuh agent to finish its first FIM scan. Changes made before that aren't reported. Check the agent log for the messages in the following table.

+----------+--------------------------------------------------+-------------------------------------------------------------------------------------------------------------------------------+
| Endpoint | Log file                                         | Messages to wait for                                                                                                          |
+==========+==================================================+===============================================================================================================================+
| Ubuntu   | ``/var/ossec/logs/ossec.log``                    | ``(6009): File integrity monitoring scan ended.`` and ``(6048): Healthcheck for eBPF FIM whodata module success.``            |
+----------+--------------------------------------------------+-------------------------------------------------------------------------------------------------------------------------------+
| Windows  | ``C:\Program Files (x86)\ossec-agent\ossec.log`` | ``(6009): File integrity monitoring scan ended.`` and ``(6019): File integrity monitoring real-time Whodata engine started.`` |
+----------+--------------------------------------------------+-------------------------------------------------------------------------------------------------------------------------------+

Ubuntu endpoint
^^^^^^^^^^^^^^^

Run these commands as root, because the monitored directory is ``/root``.

#. Create a text file in the monitored directory, then wait 5 seconds:

   .. code-block:: console

      # echo "Hello from Wazuh FIM" > /root/fim-test.txt
      # sleep 5

#. Add content to the file, then wait 5 seconds:

   .. code-block:: console

      # echo "Modified content" >> /root/fim-test.txt
      # sleep 5

#. Delete the file:

   .. code-block:: console

      # rm /root/fim-test.txt

Windows Server endpoint
^^^^^^^^^^^^^^^^^^^^^^^

#. Create a text file in the monitored directory, then wait 5 seconds:

   .. code-block:: ps1con

      > Set-Content -Path C:\Users\<USER_NAME>\Desktop\fim-test.txt -Value "Hello from Wazuh FIM"
      > Start-Sleep 5

#. Add content to the file, then wait 5 seconds:

   .. code-block:: ps1con

      > Add-Content -Path C:\Users\<USER_NAME>\Desktop\fim-test.txt -Value "Modified content"
      > Start-Sleep 5

#. Delete the file:

   .. code-block:: ps1con

      > Remove-Item -Path C:\Users\<USER_NAME>\Desktop\fim-test.txt

View the findings
-----------------

You see one finding for each change, for example ``Wazuh FIM - File created - <FILE_PATH>``, ``Wazuh FIM - File modified - <FILE_PATH>``, and ``Wazuh FIM - File deleted - <FILE_PATH>``. Here, ``<FILE_PATH>`` is the full path of the test file.

#. In the Wazuh dashboard, go to **Endpoint security** > **File Integrity Monitoring**.

#. Select the **Findings** tab.

   .. note::

      Findings appear a few minutes after each change. The Wazuh agents report real-time and who-data changes right away. The ``wazuh-fim`` detector creates the findings on its next run, every minute in the default content.

You see findings for the file creation, modification, and deletion on both endpoints.

.. thumbnail:: /images/poc/fim-findings.png
   :title: Windows and Ubuntu findings for the simulated events
   :alt: Wazuh dashboard File Integrity Monitoring Findings tab listing the file created, modified, and deleted findings for the Ubuntu and Windows endpoints
   :align: center
   :width: 80%

Expand a finding to see the who-data information, such as the user and process that made the change.

-  On the Ubuntu endpoint

   .. thumbnail:: /images/poc/fim-findings-ubuntu.png
      :title: Finding showing who-data information on Ubuntu
      :alt: Document details of a Wazuh FIM finding on the Ubuntu endpoint, with the user and process that modified the file
      :align: center
      :width: 80%

-  On the Windows Server endpoint

   .. thumbnail:: /images/poc/fim-findings-windows.png
      :title: Finding showing who-data information on Windows
      :alt: Document details of a Wazuh FIM finding on the Windows endpoint, with the user and process that modified the file
      :align: center
      :width: 80%

Troubleshooting
---------------

+------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| What to check                            | How to check it                                                                                                                                                                                                                                                                                                                                                                    | If it fails                                                                                                                                                                                                                                                                                                                                                                |
+==========================================+====================================================================================================================================================================================================================================================================================================================================================================================+============================================================================================================================================================================================================================================================================================================================================================================+
| The path is monitored                    | On the Ubuntu endpoint, run ``sudo grep "<directories" /var/ossec/etc/ossec.conf``. The output shows the ``<directories>`` line for ``/root`` with ``whodata="yes"``. On the Windows Server endpoint, open ``C:\Program Files (x86)\ossec-agent\ossec.conf``. The ``<syscheck>`` block has the ``<directories>`` line for ``C:\Users\<USER_NAME>\Desktop`` with ``whodata="yes"``. | Add the lines from step 1 of :ref:`Ubuntu endpoint <poc_file_integrity_monitoring_ubuntu_endpoint>` or Windows Server endpoint in :ref:`Configuration <poc_file_integrity_monitoring_configuration>` inside the ``<syscheck>`` block. Then restart the Wazuh agent with ``sudo systemctl restart wazuh-agent`` on Ubuntu or ``Restart-Service -Name WazuhSvc`` on Windows. |
+------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| The first FIM scan ended                 | On the Ubuntu endpoint, run ``sudo grep "(6009)" /var/ossec/logs/ossec.log``.                                                                                                                                                                                                                                                                                                      | Wait for the message, then run the steps in :ref:`Test the configuration <poc_fim_test_configuration>` again. Changes made before the first scan ends aren't reported.                                                                                                                                                                                                     |
|                                          |                                                                                                                                                                                                                                                                                                                                                                                    |                                                                                                                                                                                                                                                                                                                                                                            |
|                                          | On the Windows Server endpoint, run ``Select-String -Path "C:\Program Files (x86)\ossec-agent\ossec.log" -Pattern "(6009)" -SimpleMatch`` in PowerShell. The output shows ``(6009): File integrity monitoring scan ended.``                                                                                                                                                        |                                                                                                                                                                                                                                                                                                                                                                            |
+------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| Who-data started                         | On the Ubuntu endpoint, run ``sudo grep "(6048)" /var/ossec/logs/ossec.log``. The output shows ``(6048): Healthcheck for eBPF FIM whodata module success.``                                                                                                                                                                                                                        | On the Ubuntu endpoint, check that ``/sys/kernel/btf/vmlinux`` exists. If the log shows ``(6959)``, the Wazuh agent switched to the ``audit`` provider, which needs the ``auditd`` package.                                                                                                                                                                                |
|                                          |                                                                                                                                                                                                                                                                                                                                                                                    |                                                                                                                                                                                                                                                                                                                                                                            |
|                                          | On the Windows Server endpoint, run ``Select-String -Path "C:\Program Files (x86)\ossec-agent\ossec.log" -Pattern "(6019)" -SimpleMatch`` in PowerShell. The output shows ``(6019): File integrity monitoring real-time Whodata engine started.``                                                                                                                                  | On the Windows Server endpoint, check that the ``<directories>`` line has ``whodata="yes"``, then restart the Wazuh agent.                                                                                                                                                                                                                                                 |
+------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| The ``wazuh-fim`` integration is enabled | In the Wazuh dashboard, go to **Ruleset management** > **Overview** and select the **Standard** space. ``wazuh-fim`` shows as enabled.                                                                                                                                                                                                                                             | Select it, click **Actions**, and select **Enable**. Then run the test again. While it's off, Wazuh drops the events without any message.                                                                                                                                                                                                                                  |
+------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| The filter matches the findings          | In the Wazuh dashboard, go to **Endpoint security** > **File Integrity Monitoring**, select the **Findings** tab, and filter on ``file.name`` with the value ``fim-test.txt``. Findings for the creation, modification, and deletion of the file appear for both endpoints.                                                                                                        | Windows paths are lowercase in the finding, so filter on ``file.name`` instead of the full path. Findings appear a few minutes after each change, because the ``wazuh-fim`` detector runs every minute, so wait and refresh.                                                                                                                                               |
+------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+

Text editors such as Vim create swap and backup files in the monitored directory, which generate extra findings, so use the commands in :ref:`Test the configuration <poc_fim_test_configuration>` to change the test file.

Clean up
--------

The test commands already delete the test file. To stop monitoring the directories, remove the lines you added to the ``<syscheck>`` block and restart the Wazuh agent, or restore your lab snapshot.
