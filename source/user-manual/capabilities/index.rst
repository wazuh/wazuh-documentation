.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: Learn more about Wazuh capabilities, how they work, their configuration, FAQs, and practical examples on how to use our solution.

Capabilities
============

Wazuh capabilities are the security functions that the Wazuh agent, the Wazuh manager, and the Wazuh indexer deliver together. Each capability meets a specific security need, such as detecting file changes, finding vulnerable software, or responding to threats.

Each section explains how the capability works and how to configure it. You can view the events and findings each capability produces in the Wazuh dashboard.

Wazuh provides the following capabilities:

-  :doc:`File integrity monitoring </user-manual/capabilities/file-integrity/index>`: detects when monitored files and directories are created, modified, or deleted
-  :doc:`Malware detection </user-manual/capabilities/malware-detection/index>`: detects malicious files and abnormal behavior using the Wazuh ruleset, threat intelligence, and file integrity monitoring
-  :doc:`Security Configuration Assessment </user-manual/capabilities/sec-config-assessment/index>`: scans endpoints for misconfigurations against policy files and recommends remediation
-  :doc:`Active response </user-manual/capabilities/active-response/index>`: runs predefined or custom scripts on endpoints in response to incidents
-  :doc:`Log data collection </user-manual/capabilities/log-data-collection/index>`: collects logs from files, Windows event channels, macOS unified logs, command output, and network devices
-  :doc:`Vulnerability detection </user-manual/capabilities/vulnerability-detection/index>`: matches endpoint inventory against Wazuh Cyber Threat Intelligence (CTI) data to find known vulnerabilities
-  :doc:`Command monitoring </user-manual/capabilities/command-monitoring/index>`: runs commands on endpoints at set intervals and forwards their output for analysis
-  :doc:`Container security </user-manual/capabilities/container-security/index>`: monitors Docker hosts for container and image activity, and reads container logs
-  :doc:`System inventory </user-manual/capabilities/system-inventory/index>`: collects hardware, operating system, package, network, process, and user information from each endpoint
-  :doc:`Monitoring Linux system calls </user-manual/capabilities/system-calls-monitoring/index>`: collects Linux Audit events to detect process execution, file access, and privilege escalation

.. toctree::
   :hidden:
   :maxdepth: 2

   file-integrity/index
   malware-detection/index
   sec-config-assessment/index
   active-response/index
   log-data-collection/index
   vulnerability-detection/index
   command-monitoring/index
   container-security/index
   system-inventory/index
   system-calls-monitoring/index

..
   agentless-monitoring/index
