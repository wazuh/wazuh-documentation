.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: Discover Wazuh use cases for Linux system call monitoring, including detecting Audit daemon stop/start events, abnormal process termination, promiscuous mode activation, and shell history file reads.

Use cases
=========

The use cases below run on an Ubuntu 24.04 endpoint with an enrolled Wazuh agent. Complete the :ref:`Monitored endpoint <audit-configuration-monitored-endpoint>` steps on it first, because Ubuntu 24.04 ships without the audit package. The first four use cases need no custom audit rules or detection rules. The Linux kernel and the audit daemon write the records these use cases detect without any audit rule. The last use case adds a system call rule.

.. toctree::
   :maxdepth: 1

   detect-when-the-audit-daemon-stops
   detect-when-the-audit-daemon-starts
   detect-abnormal-process-termination
   detect-a-network-interface-entering-promiscuous-mode
   detect-shell-history-file-reads
