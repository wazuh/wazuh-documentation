.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: System inventory gives you an up-to-date list of the hardware and software on each monitored endpoint. Learn how Wazuh collects, shows, and reports it.

System inventory
================

System inventory gives you an up-to-date list of the hardware and software on each monitored endpoint. Use it to find unwanted applications, unexpected processes and accounts, open ports, and malicious artifacts, and to keep good IT hygiene across your environment.

The Syscollector module on the Wazuh agent collects this data. By default, it scans when the agent starts and then every hour. It collects hardware, operating system, packages, network interfaces, network addresses, network protocols, ports, processes, services, browser extensions, users, and groups. On Windows endpoints, it also collects installed Windows updates. You can choose which of these the module collects.

The Wazuh agent sends the data to the Wazuh manager, which forwards it to the Wazuh indexer as each endpoint's current state. You can view and query it in **Security operations** > **IT Hygiene** on the Wazuh dashboard, and generate reports for threat hunting and IT hygiene reviews. Vulnerability detection also uses the package and Windows update data to find vulnerable software.

.. topic:: Contents

   .. toctree::
      :maxdepth: 2

      how-it-works
      configuration
      viewing-system-inventory-data
      generating-system-inventory-reports
      available-inventory-fields
      syscollector-information-findings
      use-cases
      compatibility-matrix
