.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: Learn how the Wazuh Syscollector module supports NIST 800-53 compliance by collecting system inventory data on monitored endpoints.

System inventory
================

The Wazuh :doc:`Syscollector </user-manual/capabilities/system-inventory/index>` module maintains an inventory of each endpoint's hardware, operating system, network settings, packages, and processes. The **IT Hygiene** page of the Wazuh dashboard shows it. The Wazuh Syscollector module helps to meet the following NIST 800-53 controls:

-  **CM-7 Least functionality:** Configure systems to provide only essential capabilities, and restrict unneeded functions, ports, protocols, and services.

-  **CM-8 System component inventory:** Develop and maintain an accurate inventory of your system components, including hardware and software.

Wazuh helps meet CM-7 and CM-8 by listing the running processes, installed packages, and open ports of each endpoint. Review the list for software and services that you don't need.

Use case
--------

Inventory applications on a Windows endpoint
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Wazuh helps meet CM-8 System component inventory by keeping an inventory of the software on each endpoint.

Using the Wazuh Syscollector module for this use case, you can see all packages installed on a monitored Windows endpoint. The Wazuh Syscollector module runs all available scans once every hour by default on all compatible operating systems. Restarting the Wazuh agent triggers a new scan right away.

#. Run the following command in PowerShell as an administrator to restart the Wazuh agent and trigger a new system inventory scan:

   .. code-block:: powershell

      > Restart-Service -Name WazuhSvc

#. Click the upper-left menu icon (**☰**) and go to **Security operations > IT Hygiene**, select a Windows endpoint, and click the **Software** tab to see the installed packages. Then click the **Processes** tab to see the running processes.

   .. thumbnail:: /images/compliance/nist/it-hygiene-dashboard.png
      :title: IT Hygiene dashboard
      :alt: IT Hygiene dashboard
      :align: center
      :width: 80%

   .. thumbnail:: /images/compliance/nist/it-hygiene-software.png
      :title: IT Hygiene Software tab
      :alt: IT Hygiene Software tab
      :align: center
      :width: 80%

   .. thumbnail:: /images/compliance/nist/it-hygiene-processes.png
      :title: IT Hygiene Processes tab
      :alt: IT Hygiene Processes tab
      :align: center
      :width: 80%
