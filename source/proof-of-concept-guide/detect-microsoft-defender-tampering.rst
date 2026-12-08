.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: Learn how to detect Microsoft Defender real-time protection turned off, a new exclusion, and a cleared Security log with Wazuh in the Proof of Concept guide.

Detecting tampering with Microsoft Defender
===========================================

Before they deploy malware, threat actors often turn off antivirus protection, exclude a folder from scanning, and clear the event logs. The standard ``windows`` integration decodes the `Microsoft Defender <https://learn.microsoft.com/en-us/defender-endpoint/troubleshoot-microsoft-defender-antivirus>`__ and Windows Security events, and the ``windows-defender`` and ``windows-security`` rules generate the findings.

In this use case, you collect the Microsoft Defender operational log with the Wazuh agent. Then you weaken Microsoft Defender and clear the Security event log on the Windows Server endpoint.

Endpoints
---------

This use case needs one monitored Windows Server endpoint with the Wazuh agent installed.

+---------------------+----------------------------------------------------------------------------------+
| Endpoint            | Role                                                                             |
+=====================+==================================================================================+
| Windows Server 2022 | You weaken Microsoft Defender and clear the Security event log on this endpoint. |
+---------------------+----------------------------------------------------------------------------------+

.. warning::

   This use case turns off Microsoft Defender real-time protection and deletes every event in the Security log of the endpoint. Use a lab endpoint, and turn protection back on in Clean up.

Configuration
-------------

The Wazuh agent reads the Security event channel by default, but not the Microsoft Defender channel. Run these steps in PowerShell with administrator privileges on the Windows Server endpoint.

#. Add the following configuration inside the ``<ossec_config>`` block of ``C:\Program Files (x86)\ossec-agent\ossec.conf`` to collect the Microsoft Defender events:

   .. code-block:: xml

      <localfile>
        <location>Microsoft-Windows-Windows Defender/Operational</location>
        <log_format>eventchannel</log_format>
      </localfile>

#. Restart the Wazuh agent to apply the changes:

   .. code-block:: ps1con

      > Restart-Service -Name WazuhSvc

Verify data ingestion
---------------------

On the Windows Server endpoint, check that the Wazuh agent reads the Microsoft Defender channel before you weaken Microsoft Defender.

On the Windows Server endpoint, run the following command:

.. code-block:: ps1con

   > Select-String -Path 'C:\Program Files (x86)\ossec-agent\ossec.log' -Pattern 'Defender'

The output includes ``Analyzing event log: 'Microsoft-Windows-Windows Defender/Operational'``.

Attack emulation
----------------

Run these steps in PowerShell with administrator privileges on the Windows Server endpoint.

#. Turn off Microsoft Defender real-time protection:

   .. code-block:: ps1con

      > Set-MpPreference -DisableRealtimeMonitoring $true

#. Check that real-time protection is off:

   .. code-block:: ps1con

      > (Get-MpComputerStatus).RealTimeProtectionEnabled

   The output is ``False``. The value might take a few seconds to change. If it stays ``True``, turn off Tamper Protection on the lab endpoint and run the previous step again.

#. Exclude a folder from Microsoft Defender scanning:

   .. code-block:: ps1con

      > Add-MpPreference -ExclusionPath 'C:\Users\Public\poc-excluded'

#. Clear the Security event log:

   .. code-block:: ps1con

      > wevtutil cl Security

View the findings
-----------------

You see findings for the real-time protection change, the new exclusion, and the cleared Security log a few minutes after the commands.

#. In the Wazuh dashboard, go to **Threat intelligence** > **Threat Hunting** and click the **Findings** tab.

#. Enter ``event.dataset: defender or event.code: 1102`` in the search bar and click **Update**.

   .. thumbnail:: /images/poc/defender-tampering-findings.png
      :title: Findings for the Microsoft Defender tampering
      :alt: Findings tab listing the Microsoft Defender exclusion, event log cleared, and real-time protection disabled findings for the Windows Server endpoint
      :align: center
      :width: 80%

On the exclusion finding, ``registry.path`` holds the excluded folder. Escalate an exclusion of a user, temporary, or ProgramData folder. The Security log clear is visible in Wazuh even though the log on the endpoint is now empty. The Wazuh agent forwarded the event as soon as Windows wrote it.

Troubleshooting
---------------

Run these checks when the expected findings don't appear.

+------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| Check                                          | How                                                                                                                                                                          |
+================================================+==============================================================================================================================================================================+
| Microsoft Defender logged the changes          | In **Event Viewer** > **Applications and Services Logs** > **Microsoft** > **Windows** > **Windows Defender** > **Operational**, the configuration change events are listed. |
+------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| The agent reads the Microsoft Defender channel | The message from Verify data ingestion is in the Wazuh agent log.                                                                                                            |
+------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| Events reach Wazuh                             | In **Explore** > **Discover**, select the ``wazuh-events-v5*`` index pattern and search for ``event.dataset: defender``.                                                     |
+------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| The integrations are enabled                   | **Ruleset management** > **Overview** shows ``windows``, ``windows-defender``, and ``windows-security`` enabled.                                                             |
+------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+

Clean up
--------

Restore your lab snapshot, or complete these steps in PowerShell with administrator privileges on the Windows Server endpoint. The events you cleared from the Security log can't be restored.

#. Turn real-time protection back on and remove the exclusion:

   .. code-block:: ps1con

      > Set-MpPreference -DisableRealtimeMonitoring $false
      > Remove-MpPreference -ExclusionPath 'C:\Users\Public\poc-excluded'

#. Check that real-time protection is on:

   .. code-block:: ps1con

      > (Get-MpComputerStatus).RealTimeProtectionEnabled

   The output is ``True``. The value might take a few seconds to change.

#. Remove the ``<localfile>`` block you added to ``C:\Program Files (x86)\ossec-agent\ossec.conf`` and restart the Wazuh agent.
