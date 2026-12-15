.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: Learn how to keep a backup of key files of your Wazuh installation.

Backup guide
============

In this section, you can find instructions on how to create and restore a backup of your Wazuh installation.

The backup copies the key files to a designated folder and keeps their permissions, ownership, and directory structure. You can then restore your Wazuh data, certificates, and configurations by copying the files back to their original locations.

The backup and restore cover the following:

-  Wazuh server configuration, rules, decoders, and CDB lists
-  Agent keys, agent groups, and agent databases
-  Alert and archive logs
-  Certificates and keystores
-  Wazuh server API configuration, users, and RBAC database
-  Wazuh indexer settings and security configuration, including users, roles, and role mappings
-  Indexed alerts, archives, and dashboard saved objects, from a Wazuh indexer snapshot
-  Wazuh dashboard settings, reports, and custom images
-  Wazuh agent configuration, keys, certificates, and logs
-  Custom active response scripts, integrations, modules, and SCA policies

.. toctree::
   :maxdepth: 2

   creating/index
   restoring/index
