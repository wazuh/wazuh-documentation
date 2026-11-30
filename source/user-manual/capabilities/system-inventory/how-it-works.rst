.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: The Syscollector module on the Wazuh agent collects the system inventory. Learn how Wazuh scans, stores, and shows it.

How it works
============

The Syscollector module on the Wazuh agent collects the system inventory. By default, it scans the endpoint when the Wazuh agent starts and then every hour.

The Wazuh agent keeps the scan results in a local database and sends the changes to the Wazuh manager every 5 minutes.

The Wazuh manager normalizes the data to the Wazuh Common Schema (WCS) and sends it to the Wazuh indexer. The Wazuh indexer keeps the current inventory of each endpoint, with one index per data type, such as ``wazuh-states-inventory-packages``.

You can view the inventory in **Security operations** > **IT Hygiene** on the Wazuh dashboard, or query it through the Wazuh indexer API. Vulnerability detection uses the package and Windows update inventory to find vulnerable software on each endpoint.
