.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: The Proof of Concept guide explains how to set up the Wazuh environment to test the different product capabilities. Learn more about it in our documentation.

Proof of Concept guide
======================

Wazuh 5.0 detects, investigates, and responds to common security threats on monitored endpoints. Each use case provides a short, hands-on exercise. You configure Wazuh on a lab endpoint, generate a real event, and examine the results in the Wazuh dashboard. The use cases are independent, so you can complete them in any order.

Before you start
----------------

Before running a use case, review its structure and prepare the required lab environment. The following sections explain what to expect from each exercise.

How each use case is organized
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Every use case follows the same structure, making it easy to find the information you need. *Verify data ingestion* and *Clean up* appear only in the use cases that need them. Each use case includes the following sections:

-  **Endpoints**: Lists the lab endpoints required for the use case and describes the role of each one.
-  **Configuration**: Describes the changes to make on the endpoints and in the Wazuh dashboard.
-  **Verify data ingestion**: Provides a quick check to confirm that Wazuh receives data from the endpoint before you run the test.
-  **Test the configuration** or **Attack emulation**: Describes the actions that generate the events Wazuh detects.
-  **View the findings**: Explains where to find the results in the Wazuh dashboard and which findings to expect.
-  **Troubleshooting**: Lists checks to perform when an expected finding does not appear.
-  **Clean up**: Explains how to undo the changes when restoring the lab snapshot is not sufficient.

Command conventions
^^^^^^^^^^^^^^^^^^^

The first character of each command indicates where and how to run it. Do not type this character.

+--------+---------------------------------------------------------------------------------------------------------+
| Prompt | Meaning                                                                                                 |
+========+=========================================================================================================+
| ``$``  | Run the command on a Linux endpoint as a regular user. Commands that need root privileges use ``sudo``. |
+--------+---------------------------------------------------------------------------------------------------------+
| ``#``  | Run the command on a Linux endpoint as the root user.                                                   |
+--------+---------------------------------------------------------------------------------------------------------+
| ``>``  | Run the command in a PowerShell terminal with administrator privileges on the Windows Server endpoint.  |
+--------+---------------------------------------------------------------------------------------------------------+

Placeholders
^^^^^^^^^^^^

Replace these placeholders with the values from your lab. Placeholders used in only one use case are explained where they appear.

+-------------------------+-------------------------------------------------------------+
| Placeholder             | Value                                                       |
+=========================+=============================================================+
| ``<UBUNTU_IP>``         | IP address of the Ubuntu endpoint.                          |
+-------------------------+-------------------------------------------------------------+
| ``<WINDOWS_SERVER_IP>`` | IP address of the Windows Server endpoint.                  |
+-------------------------+-------------------------------------------------------------+
| ``<RHEL_IP>``           | IP address of the Red Hat Enterprise Linux (RHEL) endpoint. |
+-------------------------+-------------------------------------------------------------+
| ``<WEBSERVER_IP>``      | IP address of the Ubuntu or Windows web server.             |
+-------------------------+-------------------------------------------------------------+
| ``<USER_NAME>``         | Name of the user on the Windows Server endpoint.            |
+-------------------------+-------------------------------------------------------------+

Preparing your lab environment
------------------------------

A Wazuh lab has two main parts: the Wazuh agent and the Wazuh central components. It also includes the endpoints that the use cases monitor or use as attack sources. Each part has a specific role:

-  **Wazuh agent**: Lightweight software installed on the endpoints you want to monitor.
-  **Wazuh central components**: The Wazuh manager, Wazuh indexer, and Wazuh dashboard. Together, they receive, analyze, and display data from the agents.

The following diagram shows the recommended lab architecture.

.. thumbnail:: /images/poc/poc-lab-env-arch.png
   :title: Wazuh lab environment architecture
   :alt: Diagram of the lab architecture: Linux and Windows endpoints with Wazuh agents connected to the Wazuh manager, API, dashboard, and indexer
   :align: center
   :width: 80%

.. note::

   Use virtual machines for your lab, and take a snapshot right after the initial setup. Restore the snapshot before each use case, so that earlier tests don't interfere with new ones.

Wazuh central components
^^^^^^^^^^^^^^^^^^^^^^^^

Install all the Wazuh central components on a single system. A single-node deployment is enough for a lab. Use one of these options:

-  :doc:`Quickstart guide </quickstart>`: Installs all the components on the same system in about 5 to 10 minutes.
-  :doc:`Preconfigured virtual machine </deployment-options/virtual-machine/virtual-machine>`: A pre-built Open Virtual Appliance (OVA) image that you can import into VirtualBox or another OVA-compatible virtualization system.

Endpoints
^^^^^^^^^

The use cases use three endpoints. The Wazuh agent monitors the Ubuntu and Windows Server endpoints, which act as the victims of the simulated attacks. The RHEL endpoint acts as the attacker and doesn't need a Wazuh agent.

+----------+------------------------------+--------+------+-------+--------------------+
| Endpoint | Operating system (64-bit)    | CPU    | RAM  | Disk  | Role               |
+==========+==============================+========+======+=======+====================+
| Ubuntu   | Ubuntu 24.04 LTS             | 1 vCPU | 2 GB | 10 GB | Monitored endpoint |
+----------+------------------------------+--------+------+-------+--------------------+
| Windows  | Windows Server 2022          | 2 vCPU | 4 GB | 25 GB | Monitored endpoint |
+----------+------------------------------+--------+------+-------+--------------------+
| RHEL     | Red Hat Enterprise Linux 9.0 | 1 vCPU | 2 GB | 10 GB | Attacker           |
+----------+------------------------------+--------+------+-------+--------------------+

Prerequisites
^^^^^^^^^^^^^

Complete the following before you start the use cases:

#. Install the Wazuh agent on the Ubuntu and Windows Server endpoints. Follow the :doc:`installation guide </installation-guide/index>`.

#. In the Wazuh dashboard, go to **Agents management** > **Summary** and check that both agents are **Active**.

   .. thumbnail:: /images/poc/poc-agents-summary-active.png
      :title: Active Wazuh agents
      :alt: Wazuh dashboard Agents management Summary page showing the Ubuntu and Windows agents with the Active status
      :align: center
      :width: 80%

#. Make sure all the endpoints have internet access. Multiple use cases download software or connect to external services.

#. Make sure the RHEL endpoint can reach the Ubuntu and Windows Server endpoints. The web attack use cases send HTTP requests from it.

#. In **Ruleset management** > **Overview**, select the **Standard** space and check that these integrations are enabled: ``apache-http``, ``auditd``, ``linux``, ``normalized-host``, ``normalized-identity``, ``system-auth``, ``wazuh-command-monitoring``, ``wazuh-fim``, ``wazuh-ioc``, ``wazuh-it-hygiene``, ``wazuh-rootcheck``, ``wazuh-sca``, ``wazuh-vd``, ``windows``, ``windows-defender``, ``windows-powershell``, and ``windows-security``. Wazuh enables them by default. The Docker, AWS, and network intrusion detection system (IDS) use cases enable the integration they need in their own steps. If an integration is off, Wazuh drops its events without any message.

Wazuh dashboard concepts
^^^^^^^^^^^^^^^^^^^^^^^^

The use cases rely on Wazuh dashboard terms for detection content and its results. You see the following terms throughout the guide:

-  **Findings**: Security events detected by Wazuh. Most use cases display findings under **Threat intelligence** > **Threat Hunting** > **Findings**, or in the **Findings** tab of a module dashboard.
-  **Integrations and detectors**: In **Ruleset management**, an :doc:`integration </user-manual/data-analysis/integration>` groups the decoders, rules, and :doc:`key-value databases (KVDBs) </user-manual/data-analysis/key-value-databases>` associated with a data source. A :doc:`detector </user-manual/data-analysis/detectors>` executes those rules to generate findings. Several use cases require you to enable an integration or start a detector.
-  **Spaces**: Ruleset content moves through different spaces as you develop and deploy it. You create and edit assets in the **Draft** space, promote them to **Test**, and then promote them to **Custom**. Custom content runs alongside the **Standard** content. See :doc:`Spaces </user-manual/data-analysis/space>`.

Use cases
---------

Each use case is independent. Restore your lab snapshot before you start a new one.

+-----------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------+-----------------------+
| Use case                                      | What you do                                                                                                                                        | Endpoints             |
+===============================================+====================================================================================================================================================+=======================+
| |poc_file_integrity_monitoring|               | Detect file creation, modification, and deletion, with the user and process that made them.                                                        | Ubuntu, Windows       |
+-----------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------+-----------------------+
| |poc_vulnerability_detection|                 | Detect vulnerable OpenSSH packages, then see the vulnerabilities resolved after an upgrade.                                                        | Ubuntu                |
+-----------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------+-----------------------+
| |poc_security_configuration_assessment|       | Review Center for Internet Security (CIS) benchmark results and add a custom web server hardening policy.                                          | Ubuntu                |
+-----------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------+-----------------------+
| |poc_detect_listening_port_changes|           | Detect unapproved listening ports with a KVDB of approved ports and track closed ports.                                                            | Ubuntu                |
+-----------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------+-----------------------+
| |poc_monitoring_docker|                       | Monitor container activity on a Docker host.                                                                                                       | Ubuntu                |
+-----------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------+-----------------------+
| |poc_detect_web_attack_sql_injection|         | Detect an SQL injection attempt in Apache access logs.                                                                                             | Ubuntu, RHEL          |
+-----------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------+-----------------------+
| |poc_detect_web_attack_xss|                   | Detect XSS and Shellshock attempts in Apache access logs.                                                                                          | Ubuntu, RHEL          |
+-----------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------+-----------------------+
| |poc_aws_infrastructure_monitoring|           | Collect and analyze AWS CloudTrail logs.                                                                                                           | Ubuntu, AWS account   |
+-----------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------+-----------------------+
| |poc_network_ids_integration|                 | Analyze Suricata alerts about network traffic.                                                                                                     | Ubuntu                |
+-----------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------+-----------------------+
| |poc_detect_hidden_process|                   | Detect processes hidden by a kernel-mode rootkit.                                                                                                  | Ubuntu                |
+-----------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------+-----------------------+
| |poc_audit_commands_run_by_user|              | Record the commands that users run with auditd and detect suspicious network tools.                                                                | Ubuntu                |
+-----------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------+-----------------------+
| |poc_detect_unauthorized_processes_netcat|    | Detect a netcat listener in the process list that the Wazuh agent collects.                                                                        | Ubuntu                |
+-----------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------+-----------------------+
| |poc_detect_linux_persistence_reverse_shells| | Detect SSH key and cron persistence and a reverse shell with Sysmon for Linux.                                                                     | Ubuntu                |
+-----------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------+-----------------------+
| |poc_detect_suid_backdoors|                   | Run a periodic search for SUID and SGID files and detect a SUID shell copy.                                                                        | Ubuntu                |
+-----------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------+-----------------------+
| |poc_detect_local_account_manipulation|       | Detect a new local account and its addition to an administrator group.                                                                             | Ubuntu, Windows       |
+-----------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------+-----------------------+
| |poc_detect_brute_force_attack|               | Detect SSH and RDP password guessing, then count the failures with an Alerting monitor.                                                            | Ubuntu, Windows, RHEL |
+-----------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------+-----------------------+
| |poc_detect_known_malicious_file|             | Detect a known malicious file hash with the Wazuh Cyber Threat Intelligence (CTI) threat-indicator feed, and remove the file with Active Response. | Ubuntu, Windows       |
+-----------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------+-----------------------+
| |poc_detect_malware_yara_integration|         | Scan new files with a YARA rule and remove a matching sample web shell with Active Response.                                                       | Ubuntu                |
+-----------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------+-----------------------+
| |poc_leveraging_llms_for_alert_enrichment|    | Remove a known malicious file with Active Response and add a large language model (LLM) explanation as a finding.                                  | Ubuntu                |
+-----------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------+-----------------------+
| |poc_investigating_ai_assistant|              | Connect the AI Assistant to Google Gemini, ask about agents, failed SSH logins, indicators, and                                                    | Ubuntu, RHEL          |
|                                               | vulnerabilities in plain language, and open the results in Discover.                                                                               |                       |
+-----------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------+-----------------------+
| |poc_block_malicious_actor_ip_reputation|     | Flag an IP address as malicious and block it automatically with Active Response.                                                                   | Ubuntu, Windows, RHEL |
+-----------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------+-----------------------+
| |poc_detect_vulnerable_driver_loading|        | Detect a known vulnerable driver load with Sysmon and a custom rule of driver hashes.                                                              | Windows               |
+-----------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------+-----------------------+
| |poc_detect_microsoft_defender_tampering|     | Detect real-time protection turned off, a new exclusion, and a cleared Security log.                                                               | Windows               |
+-----------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------+-----------------------+
| |poc_detect_suspicious_powershell_activity|   | Detect a download cradle, a firewall change, and history wiping in PowerShell script block logs.                                                   | Windows               |
+-----------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------+-----------------------+

.. |poc_file_integrity_monitoring| replace:: :doc:`File integrity monitoring <poc-file-integrity-monitoring>`
.. |poc_vulnerability_detection| replace:: :doc:`Vulnerability detection <poc-vulnerability-detection>`
.. |poc_security_configuration_assessment| replace:: :doc:`Security Configuration Assessment <poc-security-configuration-assessment>`
.. |poc_detect_listening_port_changes| replace:: :doc:`Detecting listening port changes <detect-listening-port-changes>`
.. |poc_monitoring_docker| replace:: :doc:`Monitoring Docker events <monitoring-docker>`
.. |poc_detect_web_attack_sql_injection| replace:: :doc:`Detecting an SQL injection attack <detect-web-attack-sql-injection>`
.. |poc_detect_web_attack_xss| replace:: :doc:`Detecting cross-site scripting (XSS) and Shellshock attacks <detect-web-attack-xss>`
.. |poc_aws_infrastructure_monitoring| replace:: :doc:`Monitoring AWS infrastructure <aws-infrastructure-monitoring>`
.. |poc_network_ids_integration| replace:: :doc:`Network IDS integration <network-ids-integration>`
.. |poc_detect_hidden_process| replace:: :doc:`Detecting hidden processes <poc-detect-hidden-process>`
.. |poc_audit_commands_run_by_user| replace:: :doc:`Monitoring execution of malicious commands <audit-commands-run-by-user>`
.. |poc_detect_unauthorized_processes_netcat| replace:: :doc:`Detecting unauthorized processes <detect-unauthorized-processes-netcat>`
.. |poc_detect_linux_persistence_reverse_shells| replace:: :doc:`Detecting Linux persistence and reverse shells <detect-linux-persistence-reverse-shells>`
.. |poc_detect_suid_backdoors| replace:: :doc:`Detecting SUID backdoors <detect-suid-backdoors>`
.. |poc_detect_local_account_manipulation| replace:: :doc:`Detecting local account manipulation <detect-local-account-manipulation>`
.. |poc_detect_brute_force_attack| replace:: :doc:`Detecting a brute-force attack <detect-brute-force-attack>`
.. |poc_detect_known_malicious_file| replace:: :doc:`Detecting and removing a known malicious file <detect-known-malicious-file>`
.. |poc_detect_malware_yara_integration| replace:: :doc:`Detecting malware with YARA <detect-malware-yara-integration>`
.. |poc_leveraging_llms_for_alert_enrichment| replace:: :doc:`Enriching Wazuh findings with an LLM <leveraging-llms-for-alert-enrichment>`
.. |poc_investigating_ai_assistant| replace:: :doc:`Investigating security data with the AI Assistant <investigating-security-data-ai-assistant>`
.. |poc_block_malicious_actor_ip_reputation| replace:: :doc:`Blocking a known malicious actor <block-malicious-actor-ip-reputation>`
.. |poc_detect_vulnerable_driver_loading| replace:: :doc:`Detecting vulnerable driver loading <detect-vulnerable-driver-loading>`
.. |poc_detect_microsoft_defender_tampering| replace:: :doc:`Detecting tampering with Microsoft Defender <detect-microsoft-defender-tampering>`
.. |poc_detect_suspicious_powershell_activity| replace:: :doc:`Detecting suspicious PowerShell activity <detect-suspicious-powershell-activity>`

.. toctree::
   :hidden:
   :maxdepth: 1

   poc-file-integrity-monitoring
   poc-vulnerability-detection
   poc-security-configuration-assessment
   detect-listening-port-changes
   monitoring-docker
   Detecting an SQL injection <detect-web-attack-sql-injection>
   Detecting XSS and Shellshock attacks <detect-web-attack-xss>
   aws-infrastructure-monitoring
   network-ids-integration
   poc-detect-hidden-process
   Monitoring malicious commands <audit-commands-run-by-user>
   detect-unauthorized-processes-netcat
   Linux persistence and reverse shells <detect-linux-persistence-reverse-shells>
   detect-suid-backdoors
   detect-local-account-manipulation
   detect-brute-force-attack
   Detecting and removing a malicious file <detect-known-malicious-file>
   detect-malware-yara-integration
   Enriching findings with an LLM <leveraging-llms-for-alert-enrichment>
   Investigating security data with the AI Assistant <investigating-security-data-ai-assistant>
   block-malicious-actor-ip-reputation
   Detecting vulnerable drivers <detect-vulnerable-driver-loading>
   Detecting Defender tampering <detect-microsoft-defender-tampering>
   Suspicious PowerShell activity <detect-suspicious-powershell-activity>
