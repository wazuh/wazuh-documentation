.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: Reference information for the Wazuh manager daemons and CLI tools. Learn more in this section of the documentation.

Reference
=========

The reference tables describe the Wazuh manager daemons and CLI tools for quick lookup.

.. _wazuh_manager_daemons:

Daemons
-------

+----------------------+-----------------------------+------------------------------------------------------------------------+
| **Daemon**           | **Binary**                  | **Purpose**                                                            |
+======================+=============================+========================================================================+
| Normalization engine | ``wazuh-manager-analysisd`` | Event processing and event generation.                                 |
+----------------------+-----------------------------+------------------------------------------------------------------------+
| Remoted              | ``wazuh-manager-remoted``   | The Wazuh agent communication gateway serves the HTTPS agent           |
|                      |                             | API on port ``1517`` and forwards agent events to the Wazuh            |
|                      |                             | normalization engine. The legacy AES-encrypted TCP/UDP                 |
|                      |                             | channel on port ``1514`` serves Wazuh 4.x agents.                      |
+----------------------+-----------------------------+------------------------------------------------------------------------+
| Wazuh DB             | ``wazuh-manager-db``        | SQLite database daemon that holds the Wazuh agent registry             |
|                      |                             | and group assignments in ``global.db`` and answers MITRE               |
|                      |                             | ATT&CK lookups from ``mitre.db``.                                      |
+----------------------+-----------------------------+------------------------------------------------------------------------+
| Auth                 | ``wazuh-manager-authd``     | The Wazuh agent enrollment service owns all enrollment                 |
|                      |                             | logic. It receives enrollment requests through the HTTPS               |
|                      |                             | ``POST /enroll`` endpoint and, for legacy Wazuh 4.x agents,            |
|                      |                             | through TLS port ``1515``.                                             |
+----------------------+-----------------------------+------------------------------------------------------------------------+
| Wazuh manager API    | ``wazuh-manager-apid``      | REST API with JSON Web Token (JWT) authentication and                  |
|                      |                             | :doc:`role-based access control (RBAC) </user-manual/api/rbac/index>`. |
|                      |                             | Runs only on the master node.                                          |
+----------------------+-----------------------------+------------------------------------------------------------------------+
| Modulesd             | ``wazuh-manager-modulesd``  | Hosts manager-side modules, including:                                 |
|                      |                             |                                                                        |
|                      |                             | -  **Vulnerability Scanner**: Matches Wazuh agent inventory            |
|                      |                             |    against CVE data.                                                   |
|                      |                             | -  **Inventory Sync Server**: Receives and indexes Wazuh               |
|                      |                             |    agent inventory.                                                    |
|                      |                             | -  **Keystore server**: Provides Wazuh indexer credentials             |
|                      |                             |    to the Wazuh manager API.                                           |
|                      |                             | -  **Vulnerability feed content manager**: Downloads CVE               |
|                      |                             |    feeds from the Wazuh indexer for the Vulnerability                  |
|                      |                             |    Scanner.                                                            |
|                      |                             | -  **Task Manager**: Manages Wazuh agent tasks and serves              |
|                      |                             |    agent upgrades.                                                     |
|                      |                             | -  **Database sync**: Keeps ``global.db`` synchronized with            |
|                      |                             |    ``client.keys`` and ``/etc/wazuh-manager/shared/``.                 |
|                      |                             | -  **Control**: Handles restart and reload requests through            |
|                      |                             |    ``wazuh-manager-service-control``.                                  |
+----------------------+-----------------------------+------------------------------------------------------------------------+
| Clusterd             | ``wazuh-manager-clusterd``  | Multi-node Wazuh manager master-worker synchronization.                |
+----------------------+-----------------------------+------------------------------------------------------------------------+

CLI tools
---------

The Wazuh manager provides a set of command-line interface (CLI) tools for managing, monitoring, and troubleshooting its components. The table below lists the available CLI tools and their purposes within the Wazuh manager. The CLI tools are in ``/var/wazuh-manager/bin``. Run them as root using their full paths. For example: ``/var/wazuh-manager/bin/wazuh-manager-control check``.

+---------------------------------------+----------------------------------------------------------------------------------------------+
| **Binary**                            | **Purpose**                                                                                  |
+=======================================+==============================================================================================+
| ``wazuh-manager-control``             | Starts, stops, restarts, and reloads all Wazuh manager                                       |
|                                       | daemons, checks their status, and shows version information.                                 |
+---------------------------------------+----------------------------------------------------------------------------------------------+
| ``wazuh-manager-keystore``            | Manage secrets in the encrypted keystore (AES-256, RocksDB).                                 |
+---------------------------------------+----------------------------------------------------------------------------------------------+
| ``verify-agent-conf``                 | Validate ``agent.conf`` syntax for shared group                                              |
|                                       | configurations.                                                                              |
+---------------------------------------+----------------------------------------------------------------------------------------------+
| ``agent_groups``                      | Manage Wazuh agent group assignments.                                                        |
+---------------------------------------+----------------------------------------------------------------------------------------------+
| ``agent_upgrade``                     | Orchestrate agent upgrades with WPK (Wazuh Package Kit)                                      |
|                                       | files.                                                                                       |
+---------------------------------------+----------------------------------------------------------------------------------------------+
| ``cluster_control``                   | Query cluster status and node health.                                                        |
+---------------------------------------+----------------------------------------------------------------------------------------------+
| ``rbac_control``                      | Seed the RBAC database, change the passwords of the default                                  |
|                                       | Wazuh manager API users, or reset the RBAC database.                                         |
+---------------------------------------+----------------------------------------------------------------------------------------------+
| ``wazuh-manager-conf``                | Validates and retrieves the Wazuh manager configuration. Run                                 |
|                                       | ``/var/wazuh-manager/bin/wazuh-manager-conf validate`` to                                    |
|                                       | check ``/etc/wazuh-manager/wazuh-manager.conf`` before                                       |
|                                       | restarting the Wazuh manager. When the file is valid, it                                     |
|                                       | prints                                                                                       |
|                                       | ``/etc/wazuh-manager/wazuh-manager.conf: configuration is valid.``                           |
|                                       | and exits with status 0. Otherwise, it prints every invalid                                  |
|                                       | option it finds, one line each, and exits with status 1. Run                                 |
|                                       | ``/var/wazuh-manager/bin/wazuh-manager-conf get <OPTION>``                                   |
|                                       | to print a specific option, such as ``cluster.key``, or                                      |
|                                       | ``/var/wazuh-manager/bin/wazuh-manager-conf dump`` to print                                  |
|                                       | the entire configuration.                                                                    |
+---------------------------------------+----------------------------------------------------------------------------------------------+
| ``wazuh-manager-resolve-credentials`` | Resolves, issues, and validates Wazuh manager credentials                                    |
|                                       | and certificates. The package runs this command during                                       |
|                                       | installation, upgrades, and every startup. Use the                                           |
|                                       | ``--check`` option to perform a read-only check.                                             |
+---------------------------------------+----------------------------------------------------------------------------------------------+
| ``wazuh-manager-certs``               | Manages the CA bundle that Wazuh agents trust, stored in                                     |
|                                       | ``/etc/wazuh-manager/certs/root-ca.pem``. On a worker node,                                  |
|                                       | use the ``--from-master`` option to download the bundle from                                 |
|                                       | the master node.                                                                             |
+---------------------------------------+----------------------------------------------------------------------------------------------+
| ``wazuh-manager-authd``               | Creates and manages enrollment tokens on the master node.                                    |
|                                       | Run                                                                                          |
|                                       | ``/var/wazuh-manager/bin/wazuh-manager-authd --create-enrollment-token --address <ADDRESS>`` |
|                                       | to create a token. Use the ``--list-enrollment-tokens``,                                     |
|                                       | ``--show-token``, ``--revoke-enrollment-token``, and                                         |
|                                       | ``--purge-enrollment-tokens`` options to list, show, revoke,                                 |
|                                       | and delete tokens. The same binary also runs as the agent                                    |
|                                       | enrollment service daemon.                                                                   |
+---------------------------------------+----------------------------------------------------------------------------------------------+
| ``wazuh-manager-service-control``     | Restarts or reloads the Wazuh manager service. Run                                           |
|                                       | ``/var/wazuh-manager/bin/wazuh-manager-service-control restart``                             |
|                                       | or                                                                                           |
|                                       | ``/var/wazuh-manager/bin/wazuh-manager-service-control reload``.                             |
|                                       | A reload keeps Wazuh agent connections active.                                               |
+---------------------------------------+----------------------------------------------------------------------------------------------+
