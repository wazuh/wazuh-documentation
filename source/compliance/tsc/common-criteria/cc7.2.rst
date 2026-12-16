.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: Wazuh helps meet the TSC common criteria CC7.2 requirement by detecting anomalies on monitored systems through log data analysis and file integrity monitoring.

Common criteria 7.2
=====================

The TSC **Common Criteria CC7.2** specifies the monitoring of system components for anomalies. It states, "*The entity monitors system components and the operation of those components for anomalies that are indicative of malicious acts, natural disasters, and errors affecting the entity's ability to meet its objectives; anomalies are analyzed to determine whether they represent security events.*"

Wazuh helps meet the CC7.2 requirement by providing capabilities that detect anomalies on monitored systems. An example is log data analysis. The Wazuh Logcollector module retrieves and centralizes log data from different sources, such as operating systems, applications, network devices, and security appliances.

Use case: Collecting and analyzing logs across multiple endpoints
--------------------------------------------------------------------

The use case below shows how log data analysis can detect specific events on monitored endpoints.

Viewing the sudo command findings
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

#. Open the menu (**☰**) and go to **Threat intelligence** > **Threat Hunting**:

   .. thumbnail:: /images/compliance/tsc/common-criteria/overview-threat-hunting-card.png
      :title: Wazuh Overview dashboard - Threat Hunting
      :alt: Wazuh dashboard navigation menu open over the Overview page, with Threat Hunting selected under Threat intelligence
      :align: center
      :width: 80%

   The images below show the Wazuh **Threat Hunting** dashboard.

   .. thumbnail:: /images/compliance/tsc/common-criteria/threat-hunting-dashboard.png
      :title: Threat Hunting dashboard
      :alt: Threat Hunting dashboard showing findings by level and the finding level and agent findings evolution for the Ubuntu and Windows agents
      :align: center
      :width: 80%

   Each finding shows the title of the Wazuh rule that detected the event. For example, the image below shows details for the triggered finding: ``Failed authentication attempt``.

#. Switch to the **Findings** tab and click a finding to view details.

   .. thumbnail:: /images/compliance/tsc/common-criteria/failed-authentication-finding-details.png
      :title: Failed authentication attempt finding details
      :alt: Finding details for Failed authentication attempt, showing the TSC mapping CC6.1 and CC7.2 and the MITRE ATT&CK techniques T1110 and T1078
      :align: center
      :width: 80%

Use case: Detecting file changes using the Wazuh file integrity monitoring capability
------------------------------------------------------------------------------------------

This use case shows how you can configure the Wazuh agent on an Ubuntu 24.04 endpoint to detect changes in the ``critical_folder`` directory. The finding supports the CC7.2 requirement as evidence that Wazuh detects unexpected file changes.

Ubuntu endpoint
^^^^^^^^^^^^^^^^

#. Switch to the ``root`` user:

   .. code-block:: console

      $ sudo su

#. Create the directory ``critical_folder`` in the ``/root`` directory:

   .. code-block:: console

      # mkdir /root/critical_folder

#. Create the file ``special_data.txt`` in the ``/root/critical_folder`` directory and add some content:

   .. code-block:: console

      # touch /root/critical_folder/special_data.txt
      # echo "The content in this file must maintain integrity" >> /root/critical_folder/special_data.txt

#. Add the configuration highlighted to the ``<syscheck>`` block of the Wazuh agent configuration file ``/var/ossec/etc/ossec.conf``:

   .. code-block:: xml
      :emphasize-lines: 2

      <syscheck>
        <directories realtime="yes" check_all="yes" report_changes="yes">/root/critical_folder</directories>
      </syscheck>

#. Restart the Wazuh agent to apply the changes:

   .. code-block:: console

      # systemctl restart wazuh-agent

#. Modify the file by changing the content of ``special_data.txt`` from ``The content in this file must maintain integrity`` to ``A change has occurred``:

   .. code-block:: console

      # echo "A change has occurred" > /root/critical_folder/special_data.txt
      # cat /root/critical_folder/special_data.txt

   The command output looks similar to this:

   .. code-block:: none
      :class: output

      A change has occurred

Viewing the file change findings
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

#. Open the menu (**☰**) and go to **Security operations** > **Regulatory Compliance**, then click **TSC**.

   .. thumbnail:: /images/compliance/tsc/additional-criteria/overview-regulatory-compliance-tsc-card.png
      :title: Wazuh Overview dashboard - Regulatory Compliance
      :alt: Regulatory Compliance TSC Dashboard tab showing the TSC requirements, the top agents by events, and the top requirements over time
      :align: center
      :width: 80%

#. Select the **Findings** subsection and apply the following filter: ``wazuh.integration.name: wazuh-fim``

   .. thumbnail:: /images/compliance/tsc/additional-criteria/tsc-findings-wazuh-fim-filter.png
      :title: TSC Findings filtered by wazuh-fim
      :alt: TSC Findings tab filtered to the wazuh-fim integration, listing the file integrity monitoring findings and their TSC controls
      :align: center
      :width: 80%

   .. thumbnail:: /images/compliance/tsc/additional-criteria/fim-file-modified-details.png
      :title: FIM file modified finding details
      :alt: File integrity monitoring finding details for a modified file in /root/critical_folder, showing the event action, file path, and hashes
      :align: center
      :width: 80%
