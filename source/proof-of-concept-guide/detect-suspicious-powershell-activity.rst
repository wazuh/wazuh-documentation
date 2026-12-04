.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: Learn how to detect a PowerShell download cradle, a firewall change, and history wiping in script block logs with Wazuh in the Proof of Concept guide.

Detecting suspicious PowerShell activity
========================================

Threat actors use PowerShell to download and run code in memory, change security settings, and erase their traces. `PowerShell script block logging <https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_logging_windows>`__ records the text of every script block that runs, including commands typed in a terminal. The standard ``windows`` integration decodes these events, and the ``windows-powershell`` rules generate the findings.

In this use case, you turn on script block logging and collect the PowerShell operational log with the Wazuh agent. Then you emulate four attack techniques with harmless content.

Endpoints
---------

This use case needs one monitored Windows Server endpoint with the Wazuh agent installed.

+---------------------+------------------------------------------------------------------------------------+
| Endpoint            | Role                                                                               |
+=====================+====================================================================================+
| Windows Server 2022 | You turn on script block logging and run the PowerShell commands on this endpoint. |
+---------------------+------------------------------------------------------------------------------------+

Configuration
-------------

Run these steps in PowerShell with administrator privileges on the Windows Server endpoint.

#. Turn on PowerShell script block logging:

   .. code-block:: ps1con

      > New-Item -Path 'HKLM:\SOFTWARE\Policies\Microsoft\Windows\PowerShell\ScriptBlockLogging' -Force
      > Set-ItemProperty -Path 'HKLM:\SOFTWARE\Policies\Microsoft\Windows\PowerShell\ScriptBlockLogging' -Name EnableScriptBlockLogging -Value 1

#. Add the following configuration inside the ``<ossec_config>`` block of ``C:\Program Files (x86)\ossec-agent\ossec.conf`` to collect the PowerShell operational events:

   .. code-block:: xml

      <localfile>
        <location>Microsoft-Windows-PowerShell/Operational</location>
        <log_format>eventchannel</log_format>
      </localfile>

#. Restart the Wazuh agent to apply the changes:

   .. code-block:: ps1con

      > Restart-Service -Name WazuhSvc

#. Close the PowerShell terminal, and open a new one with administrator privileges for the next steps. Script block logging applies only to sessions you start after the change.

Verify data ingestion
---------------------

On the Windows Server endpoint, check that the Wazuh agent reads the PowerShell operational channel before you run the attack emulation.

On the Windows Server endpoint, run the following command:

.. code-block:: ps1con

   > Select-String -Path 'C:\Program Files (x86)\ossec-agent\ossec.log' -Pattern 'PowerShell/Operational'

The output includes ``Analyzing event log: 'Microsoft-Windows-PowerShell/Operational'``.

Attack emulation
----------------

Run each command separately in the PowerShell terminal that you opened at the end of the configuration.

#. Create a harmless script that stands in for a downloaded payload:

   .. code-block:: ps1con

      > Set-Content -Path C:\Users\Public\hello.ps1 -Value 'Write-Output "Hello from the Wazuh PoC"'

#. Download the script as text and run it in memory, the way a download cradle runs a payload from a web server:

   .. code-block:: ps1con

      > IEX (New-Object Net.WebClient).DownloadString('file:///C:/Users/Public/hello.ps1')

   The output is ``Hello from the Wazuh PoC``.

#. Turn off Windows Defender Firewall for every profile, then turn it back on:

   .. code-block:: ps1con

      > Set-NetFirewallProfile -Profile Domain,Public,Private -Enabled False
      > Set-NetFirewallProfile -Profile Domain,Public,Private -Enabled True

#. Clear the history of the PowerShell session:

   .. code-block:: ps1con

      > Clear-History

#. Stop PowerShell from saving the command history of the session:

   .. code-block:: ps1con

      > Set-PSReadLineOption -HistorySaveStyle SaveNothing

View the findings
-----------------

You see a finding for each technique a few minutes after the commands.

#. In the Wazuh dashboard, go to **Threat intelligence** > **Threat Hunting** and click the **Findings** tab.

#. Enter ``event.dataset: powershell-operational`` in the search bar and click **Update**.

   .. thumbnail:: /images/poc/powershell-findings.png
      :title: Suspicious PowerShell findings
      :alt: Findings tab listing PowerShell findings, such as command history turned off and session history cleared, for the Windows Server endpoint
      :align: center
      :width: 80%

Expand a finding and check the ``message`` field. It holds the script block that matched the rule, so you see the exact command that ran. Other activity on the endpoint can also generate PowerShell findings. For example, the Wazuh Security Configuration Assessment (SCA) scan generates ``Files searched for passwords (PowerShell)`` after each Wazuh agent restart.

Troubleshooting
---------------

Run these checks when the expected findings don't appear.

+----------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| Check                                  | How                                                                                                                                                                                                                                           |
+========================================+===============================================================================================================================================================================================================================================+
| PowerShell logged the script blocks    | In **Event Viewer** > **Applications and Services Logs** > **Microsoft** > **Windows** > **PowerShell** > **Operational**, script block events are listed for the commands. If none are listed, open a new PowerShell terminal and try again. |
+----------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| The agent reads the PowerShell channel | The message from Verify data ingestion is in the Wazuh agent log.                                                                                                                                                                             |
+----------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| Events reach Wazuh                     | In **Explore** > **Discover**, select the ``wazuh-events-v5*`` index pattern and search for ``event.dataset: powershell-operational``.                                                                                                        |
+----------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| The integrations are enabled           | **Ruleset management** > **Overview** shows ``windows`` and ``windows-powershell`` enabled.                                                                                                                                                   |
+----------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+

Clean up
--------

Restore your lab snapshot, or complete these steps in PowerShell with administrator privileges on the Windows Server endpoint.

#. Delete the test script and turn off script block logging:

   .. code-block:: ps1con

      > Remove-Item -Path C:\Users\Public\hello.ps1
      > Remove-Item -Path 'HKLM:\SOFTWARE\Policies\Microsoft\Windows\PowerShell\ScriptBlockLogging' -Recurse

#. Remove the ``<localfile>`` block you added to ``C:\Program Files (x86)\ossec-agent\ossec.conf`` and restart the Wazuh agent.

#. Close the PowerShell terminal. The ``Set-PSReadLineOption`` change applies only to the session where you ran it.
