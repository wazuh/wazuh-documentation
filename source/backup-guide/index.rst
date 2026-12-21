.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: Learn how to back up a Wazuh deployment and restore it on the same system or on a new one, keeping the identity, passwords, and registered agents of each component.

Wazuh backup guide
==================

Use this guide to back up a Wazuh |WAZUH_CURRENT| deployment and restore it on the same system or on a new one. For example, restore it when you move Wazuh to a new server or recover from a failed host.

A complete backup includes the following from each part of your deployment:

-  Wazuh indexer: configuration files, certificates, and the security configuration, which holds the users, roles, and role mappings.
-  Wazuh manager: configuration files, certificates, agent keys, the agent registry and groups, Wazuh manager API users, and detection content.
-  Wazuh dashboard: configuration files, certificates, keystore, and saved objects, such as dashboards and index patterns.
-  Wazuh agent: configuration files, certificates, the agent key, and the re-enrollment secret.
-  Indexed data: snapshots of the events, findings, and custom detection content stored in the Wazuh indexer.

With this backup, each restored component keeps its identity, passwords, and registered agents. Each file keeps its permissions, ownership, and folder structure. To restore, you install the same Wazuh version and copy the files back to their original locations.

The backup holds private keys, agent keys, and passwords. Store it and transfer it with the same care as the credentials themselves.

.. toctree::
   :maxdepth: 2

   creating/index
   restoring/index
