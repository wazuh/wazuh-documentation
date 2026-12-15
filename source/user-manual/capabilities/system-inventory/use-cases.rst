.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: The following use cases show practical applications of visualizing system inventory data for security operations on the Wazuh dashboard.

Use cases
=========

The following use cases show practical applications of visualizing system inventory data for security operations on the Wazuh dashboard. They need Wazuh agents enrolled with the Syscollector module enabled, which is the default. The inventory fills after the first scan, which runs when the Wazuh agent starts. Package and operating system data appear once the Wazuh manager has loaded the vulnerability feed. On a new deployment, the first feed load takes from a few minutes to about 2 hours.

Use case 1: Resource monitoring
--------------------------------

Monitor memory usage across all endpoints to assess system performance and find devices with low available memory.

#. Click the menu (☰), then navigate to **Security operations** > **IT Hygiene**.
#. Select the **System** tab and then **Hardware**.
#. Click **+ Add filter** and configure it as follows:

   -  **Field**: ``host.memory.free``
   -  **Operator**: is between
   -  Start of the range: ``0``, end of the range: ``7516192768`` (7 GiB). Use your own threshold for low memory.
   -  The filtered view lists the endpoints with less than 7 GiB of free memory.

   .. thumbnail:: /images/manual/system-inventory/use-case-resource-monitoring.png
      :title: Use case 1: Resource monitoring
      :alt: Use case 1: Resource monitoring
      :align: center
      :width: 80%

Use case 2: Vulnerability management
--------------------------------------

Identify endpoints with critical vulnerabilities in your environment and use the system inventory to locate every endpoint running the affected software.

#. Click the menu (☰), then navigate to **Threat intelligence** > **Vulnerability Detection**.
#. Switch to the **Inventory** tab.
#. Click **+ Add filter** and configure it as follows:

   -  **Field**: ``vulnerability.severity``
   -  **Operator**: ``is``
   -  **Value**: ``Critical``

   The filtered view lists the vulnerable packages and the endpoints where they are installed. For vulnerabilities of the operating system itself, such as macOS or Windows, name the operating system as the package. **Packages** doesn't list it. Find those endpoints in the **System** tab, under **OS**.

   .. thumbnail:: /images/manual/system-inventory/use-case-2-vulnerability-management.png
      :title: Use case 2: Vulnerability management
      :alt: Use case 2: Vulnerability management
      :align: center
      :width: 80%

#. Note the name of an affected package. Click the menu (☰), then navigate to **Security operations** > **IT Hygiene**.
#. Select the **Software** tab and then **Packages**.
#. Click **+ Add filter** and configure it as follows:

   -  **Field**: ``package.name``
   -  **Operator**: ``is``
   -  **Value**: the name of a package with a Critical vulnerability on your endpoint, for example, ``libbrotli1``.

   .. thumbnail:: /images/manual/system-inventory/it-hygiene-vulnerable-package.png
      :title: IT Hygiene - Vulnerable package
      :alt: IT Hygiene - Vulnerable package
      :align: center
      :width: 80%

#. Update or uninstall the vulnerable software packages.

Use case 3: Detecting removed security software
-----------------------------------------------

Find endpoints where a security tool, such as an antivirus or an audit agent, was removed. Removing a security tool can be a step in an attack.

#. Click the menu (☰), then navigate to **Security operations** > **IT Hygiene**.
#. Switch to the **Findings** tab.
#. Click **+ Add filter** and configure it as follows:

   -  **Field**: ``event.action``
   -  **Operator**: ``is``
   -  Value: ``package-uninstalled``

   The filtered view lists the **Security software removed** findings, with the endpoint, the removed package, and the time of the scan that detected the removal.

#. The rule matches common security tools, such as ``wazuh-agent``, ``auditd``, ``osquery``, Sysmon, CrowdStrike, Microsoft Defender, and ClamAV. Wazuh detects the removal at the next Syscollector scan, one hour after the previous scan by default.

   .. thumbnail:: /images/manual/system-inventory/use-case-3-detecting-removed-security-software.png
      :title: Detecting removed security software
      :alt: Detecting removed security software
      :align: center
      :width: 80%

Use case 4: Auditing privileged account hygiene
-----------------------------------------------

Review user accounts for unexpected privileged group membership.

#. Click the menu (☰), then navigate to **Security operations** > **IT Hygiene**.
#. Select the **Identity** tab and then **Groups**.
#. Click **+ Add filter** and configure it as follows:

   -  **Field**: ``group.name``
   -  **Operator**: ``is``
   -  **Value**: a group with administrative access in your environment, for example, ``Administrators``

   The filtered view shows every account that is a member of the ``Administrators`` group.

   .. thumbnail:: /images/manual/system-inventory/use-case-4-privileged-group-membership.png
      :title: Privileged group membership
      :alt: Privileged group membership
      :align: center
      :width: 80%

Use case 5: Reviewing open ports and attack surface
---------------------------------------------------

Find endpoints with unexpected listening services to reduce your attack surface.

#. Click the menu (☰), then navigate to **Security operations** > **IT Hygiene**.
#. Select the **Network** tab and then **Listeners**.
#. Click **+ Add filter** and configure it as follows:

   -  **Field**: ``source.ip``
   -  **Operator**: ``is``
   -  **Value**: ``0.0.0.0``

   The filtered view shows every listening socket bound to all network interfaces, rather than only localhost, across your fleet. Sockets bound this way are reachable from other machines on the network and deserve closer review.

   .. thumbnail:: /images/manual/system-inventory/use-case-5-listening-services.png
      :title: Listening services bound to all interfaces
      :alt: Listening services bound to all interfaces
      :align: center
      :width: 80%
