.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: The Wazuh agent runs on Linux, Windows, and macOS endpoints. It collects system and application data, sends it to the Wazuh manager, and provides threat prevention, detection, and response capabilities.

Wazuh agent
===========

The Wazuh agent is the endpoint component that collects security data and responds to threats. It runs on Linux, Windows, and macOS, on laptops, desktops, servers, cloud instances, containers, and virtual machines.

The Wazuh agent collects system and application data and sends it to the :doc:`Wazuh manager <wazuh-manager>`.

Wazuh agent architecture
------------------------

The Wazuh agent has a modular architecture. Each module handles its own tasks, such as monitoring the file system, reading log files, collecting inventory data, checking the configuration, or looking for malware. You can enable and configure each module to fit your security needs.

The diagram below shows the Wazuh agent architecture and modules.

.. thumbnail:: /images/getting-started/agent-architecture.png
   :title: Agent architecture
   :alt: Agent architecture
   :align: center
   :width: 80%

.. _agents_modules:

Wazuh agent modules
-------------------

The Wazuh agent includes the following modules:

-  :doc:`Log data collection </user-manual/capabilities/log-data-collection/index>`: Reads operating system and application logs, including Windows event logs.
-  :doc:`Command monitoring </user-manual/capabilities/command-monitoring/index>`: Runs commands that you authorize at regular intervals and reports their output, for example, to monitor available disk space.
-  :doc:`File integrity monitoring (FIM) </user-manual/capabilities/file-integrity/index>`: Reports when files are created, modified, or deleted, with details of what changed.
-  :doc:`Security Configuration Assessment (SCA) </user-manual/capabilities/sec-config-assessment/index>`: Checks endpoint configurations against CIS benchmarks and your own custom policies.
-  :doc:`System inventory </user-manual/capabilities/system-inventory/index>`: Collects inventory data, such as the operating system, installed applications, running processes, and open ports.
-  :doc:`Malware detection (Rootcheck) </user-manual/capabilities/malware-detection/rootkit-detection>`: Detects rootkit behavior, such as hidden processes, hidden network ports, unusual file system objects, and network interfaces in promiscuous mode.
-  :doc:`Active Response </user-manual/capabilities/active-response/index>`: Runs the response actions that the Wazuh manager sends, such as blocking a network connection or deleting a malicious file.
-  :doc:`Container security </user-manual/capabilities/container-security/index>`: Collects Docker events, such as changes to containers, images, networks, and volumes. Not available on Windows.
-  :doc:`Cloud security monitoring </cloud-security/monitoring>`: Collects logs from cloud providers, such as Amazon Web Services, Microsoft Azure, and Google Cloud. Not available on Windows.

Communication with the Wazuh manager
------------------------------------

The Wazuh agent sends collected data and its status to the Wazuh manager. Through the same channel, it retrieves pending tasks, such as :doc:`upgrades </user-manual/agent/agent-management/upgrade-agents-remotely>`, configuration changes, and Active Response commands.

The connection is encrypted and authenticated. If the Wazuh manager is unreachable, the Wazuh agent queues events locally and sends them when the connection returns.

The Wazuh agent :doc:`enrolls </user-manual/agent/agent-enrollment/index>` with the Wazuh manager before it can send data. Enrollment provides the Wazuh agent with a unique client key. The Wazuh agent uses this key to authenticate its requests.

Next step
---------

To install the Wazuh agent, see the :doc:`Wazuh agent installation guide </installation-guide/wazuh-agent/index>`.
