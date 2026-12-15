.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: View the system inventory data of your monitored endpoints in the IT Hygiene section of the Wazuh dashboard, and query it through the Wazuh indexer API.

Viewing system inventory data
=============================

To see the inventory, go to **Security operations** > **IT Hygiene** on the Wazuh dashboard. The page has the following tabs:

-  **Dashboard**: Displays an overview of key metrics and a summary of your entire IT environment.
-  **System**: Displays operating system and hardware information.
-  **Software**: Displays installed packages and software vendors.
-  **Processes**: Displays running processes.
-  **Network**: Displays network configurations, interfaces, and traffic.
-  **Identity**: Displays users and groups.
-  **Services**: Displays services-related information.
-  **Findings**: Lists the findings that IT Hygiene rules generate from inventory changes, such as a new browser extension or a removed hotfix. Findings start with the second scan of each endpoint.

Dashboard
---------

Displays a consolidated view of the system inventory data across multiple or selected monitored endpoints. It visualizes key metrics such as operating system families, package types, endpoints by total memory, installed packages, running processes, operating systems, host CPUs, destination ports, source ports, and process start times.

.. thumbnail:: /images/manual/system-inventory/system-inventory-dashboard.png
   :title: System inventory dashboard
   :alt: System inventory dashboard
   :align: center
   :width: 80%

System
------

Provides a detailed breakdown of the operating systems and hardware in your environment.

-  The **OS** tab provides an operating system and hardware information breakdown across all monitored endpoints.

   .. thumbnail:: /images/manual/system-inventory/system-inventory-system-os-tab.png
      :title: System inventory - System OS
      :alt: System inventory - System OS
      :align: center
      :width: 80%

-  The **Hardware** tab displays top CPU models, CPU cores, the most used memory, and a summary data table.

   .. thumbnail:: /images/manual/system-inventory/system-inventory-system-hardware-tab.png
      :title: System inventory - System Hardware
      :alt: System inventory - System Hardware
      :align: center
      :width: 80%

Software
--------

Contains an overview of software packages, Windows KBs, and browser extensions on monitored endpoints.

-  The **Packages** tab displays package data, including top software vendors, the number of unique packages, the types of packages, and a summary data table.

   .. thumbnail:: /images/manual/system-inventory/system-inventory-software-packages-tab.png
      :title: System inventory - Software Packages
      :alt: System inventory - Software Packages
      :align: center
      :width: 80%

-  The **Windows KBs** tab displays the Windows Knowledge Base data, including the most and least common Knowledge Bases.

   .. thumbnail:: /images/manual/system-inventory/system-inventory-software-windows-kbs-tab.png
      :title: System inventory - Software Windows KBs
      :alt: System inventory - Software Windows KBs
      :align: center
      :width: 80%

-  The **Browser extensions** tab displays top browsers and packages, and a summary data table containing the browser and extension details. Local users can add PyPI packages in their home directories and browser extensions in their own browser profiles. Treat the names and descriptions of these entries as user-supplied.

   .. thumbnail:: /images/manual/system-inventory/system-inventory-browser-extension.png
      :title: System inventory - Browser extensions
      :alt: System inventory - Browser extensions
      :align: center
      :width: 80%

Processes
---------

Displays running processes, process start times, and a summary data table containing process details for the monitored endpoints. On Linux and Windows, process command lines include their arguments, which can hold passwords. Restrict read access to the ``wazuh-states-inventory-processes`` index to the users who need it.

.. thumbnail:: /images/manual/system-inventory/system-inventory-processes.png
   :title: System inventory - Processes
   :alt: System inventory - Processes
   :align: center
   :width: 80%

Network
-------

Contains the **Addresses**, **Interfaces**, **Protocols**, **Listeners,** and **Traffic** tabs.

-  The **Addresses** tab provides a detailed view of network types, top IP addresses, top interface names, and a summary data table containing detailed network address information.

   .. thumbnail:: /images/manual/system-inventory/system-inventory-network-addresses-tab.png
      :title: System inventory - Network Addresses
      :alt: System inventory - Network Addresses
      :align: center
      :width: 80%

-  The **Interfaces** tab lists the network interfaces of each endpoint, with their state, type, MTU, and MAC address.

   .. thumbnail:: /images/manual/system-inventory/system-inventory-network-interfaces-tab.png
      :title: System inventory - Network Interfaces
      :alt: System inventory - Network Interfaces
      :align: center
      :width: 80%

-  The **Protocols** tab shows the protocol settings of each interface, including the gateway and DHCP status.

   .. thumbnail:: /images/manual/system-inventory/system-inventory-network-protocols-tab.png
      :title: System inventory - Network Protocols
      :alt: System inventory - Network Protocols
      :align: center
      :width: 80%

-  The **Listeners** tab lists the open ports on each endpoint and the process listening on each one.

   .. thumbnail:: /images/manual/system-inventory/system-inventory-network-listeners-tab.png
      :title: System inventory - Network Listeners
      :alt: System inventory - Network Listeners
      :align: center
      :width: 80%

-  The **Traffic** tab lists the active network connections on each endpoint and the process that owns each one.

   .. thumbnail:: /images/manual/system-inventory/system-inventory-network-traffic-tab.png
      :title: System inventory - Network Traffic
      :alt: System inventory - Network Traffic
      :align: center
      :width: 80%

Identity
--------

Provides a detailed breakdown of the users and groups in your environment.

-  The **Users** tab displays user account information, including top users, user groups, user shells, and a summary data table.

   .. thumbnail:: /images/manual/system-inventory/system-inventory-identity-users-tab.png
      :title: System inventory - Identity Users
      :alt: System inventory - Identity Users
      :align: center
      :width: 80%

-  The **Groups** tab displays information about the user account groups, including top groups, the number of unique groups, and a summary data table.

   .. thumbnail:: /images/manual/system-inventory/system-inventory-identity-groups-tab.png
      :title: System inventory - Identity Groups
      :alt: System inventory - Identity Groups
      :align: center
      :width: 80%

Services
--------

Displays top running services, total unique services, and a summary data table containing service details for the monitored endpoints. On macOS, the services are launchd property lists, including the ones in ``~/Library/LaunchAgents`` of each user, which local users can create. macOS reports no running state, so the list includes services that aren't running, and the started and stopped findings don't occur. Treat their names and program arguments as user-supplied.

.. thumbnail:: /images/manual/system-inventory/system-inventory-services.png
   :title: System inventory - Services
   :alt: System inventory - Services
   :align: center
   :width: 80%

Findings
--------

Lists the findings generated when the system inventory of a monitored endpoint changes. The data table shows the time, agent name, rule title, rule level, and event action of each finding. To see the rules and the fields you can search, go to :doc:`IT Hygiene findings </user-manual/capabilities/system-inventory/syscollector-information-findings>`.

.. thumbnail:: /images/manual/system-inventory/system-inventory-findings-tab.png
   :title: System inventory - Findings
   :alt: System inventory - Findings
   :align: center
   :width: 80%

Querying the inventory data
---------------------------

Each data type has its own index in the Wazuh indexer, such as ``wazuh-states-inventory-packages``. You can query these indices through the Wazuh indexer API, from the Wazuh dashboard, or with cURL. The following examples find the endpoints that have the ``openssl`` package installed.

.. tabs::

   .. group-tab:: Wazuh dashboard

      Click the menu icon in the upper-left corner, then navigate to **Indexer management** > **Dev Tools**.

      .. thumbnail:: /images/manual/system-inventory/dev-tools.png
         :title: Indexer management > Dev Tools
         :alt: Indexer management > Dev Tools
         :align: center
         :width: 80%

      Type the following query in the console, then click the play icon to send it:

      .. code-block:: none

         GET /wazuh-states-inventory-packages-*/_search?q=package.name:openssl&_source=wazuh.agent.name,package.name,package.version

      .. thumbnail:: /images/manual/system-inventory/query-openssl-package.png
         :title: Query result for the openssl package
         :alt: Query result for the openssl package
         :align: center
         :width: 80%

      The output has one document for each endpoint with the package. The ``wazuh.agent.name`` field holds the endpoint name, and ``package.version`` holds the installed version.

   .. group-tab:: cURL

      Run the following command on a Wazuh indexer node. Enter the admin password when prompted:

      .. code-block:: console

         $ curl -k -u admin "https://localhost:9200/wazuh-states-inventory-packages-*/_search?q=package.name:openssl&_source=wazuh.agent.name,package.name,package.version&pretty"

      The output has the same documents as the Wazuh dashboard query.
