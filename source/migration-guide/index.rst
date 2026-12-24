.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: Learn how to migrate a Wazuh 4.14 deployment to Wazuh 5.0 with the Wazuh migration tool: what it migrates, its limitations, and how to choose a migration path.

Migration guide
===============

Use this guide to migrate a Wazuh 4.14 deployment to Wazuh 5.0. Wazuh 5.0 uses new installation paths, a new configuration format, and a new Wazuh agent protocol. The Wazuh manager also writes to the Wazuh indexer directly, without Filebeat. Because of these changes, you install Wazuh 5.0 as a new deployment, and a migration tool moves your Wazuh 4.14 data to it.

The Wazuh migration tool, ``wazuh-migrate.sh``, supports all-in-one and distributed deployments installed from ``.deb`` or ``.rpm`` packages. This includes deployments from the Wazuh installation assistant, the Wazuh AMI or OVA, and Ansible. For Docker or Kubernetes, see :doc:`Migrating Docker and Kubernetes deployments </migration-guide/docker-kubernetes-deployments>`.

The Wazuh migration tool supports Wazuh 4.14 only and targets Wazuh 5.0. Upgrade earlier versions to Wazuh 4.14 first before migrating to Wazuh 5.0.

The migration consists of the following stages:

#. **Export:** The migration tool stops the Wazuh 4.14 manager and Filebeat, and writes your Wazuh 4.14 data to an encrypted export file.
#. **Import:** You install Wazuh 5.0, and the migration tool loads the export file into it. The Wazuh 4.14 agents connect to Wazuh 5.0 with their existing IDs and keys. The migrated alerts and archives are available in **Discover** on the Wazuh 5.0 dashboard.
#. **Wazuh agent upgrade:** The migration tool upgrades the Wazuh 4.14 agents to Wazuh 5.0.

.. toctree::
   :maxdepth: 1

   preparing-for-the-migration
   migrating-wazuh
   connecting-and-upgrading-the-wazuh-agents
   post-migration-tasks
   troubleshooting
   migration-tool-reference
   docker-kubernetes-deployments

Migrated data
-------------

The ``wazuh-migrate.sh`` tool migrates the following data by default. To migrate only part of it, use the ``--only`` option with the part names separated by commas, for example, ``--only agents,alerts``.

+----------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| **Data**       | **Detail**                                                                                                                                                                                                                      |
+================+=================================================================================================================================================================================================================================+
| ``agents``     | Wazuh agent IDs, names, keys, groups, and group configuration.                                                                                                                                                                  |
+----------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| ``alerts``     | Wazuh 4.14 alerts, with their retention period, loaded into monthly ``wazuh-legacy-4x-alerts-<YYYY.MM>`` indices.                                                                                                               |
+----------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| ``archives``   | Wazuh 4.14 archives within their retention period, if archiving is enabled on Wazuh 4.14. The import loads them into ``wazuh-legacy-4x-archives-*`` indices.                                                                    |
+----------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| ``users``      | Wazuh server API users and roles, and Wazuh indexer users, roles, and role mappings.                                                                                                                                            |
+----------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| ``settings``   | Wazuh manager configuration, converted to the Wazuh 5.0 format.                                                                                                                                                                 |
+----------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| ``ruleset``    | Custom rules, decoders, and CDB lists, converted to the Wazuh 5.0 format. The import migrates a custom rule that uses ``if_sid`` on a default rule that Wazuh 5.0 also has. The ruleset report says where its findings can      |
|                | differ. Rules that Wazuh 5.0 can't express go under **To do later**. Examples are a frequency rule and a rule with no ``decoded_as`` and no parent rule. Set up these rules again in Wazuh 5.0 with the steps in                |
|                | ``/root/wazuh-migrate/import/reports/recipes``. See :ref:`Differences in rule behavior <migration_guide_differences_in_rule_behavior>`.                                                                                         |
+----------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| ``dashboards`` | Custom dashboards, visualizations, and saved searches. Dashboard advanced settings, such as ``dateFormat`` and ``theme:darkMode``, aren't migrated. The export lists them under **To do**. Update checks are off after the      |
|                | migration. If you had them on in Wazuh 4.14, turn on **Check for updates** in **Advanced settings**.                                                                                                                            |
+----------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+

Limitation
^^^^^^^^^^

The ``wazuh-migrate.sh`` tool doesn't migrate system inventory, File Integrity Monitoring (FIM) baselines, Security Configuration Assessment (SCA) results, or vulnerability detection data. Wazuh 4.14 agents connected to Wazuh 5.0 send only log events and findings. After you upgrade the Wazuh agents to Wazuh 5.0, they send this data again, and Wazuh 5.0 also analyzes Windows event logs. See :ref:`Upgrading the Wazuh 4.14 agents to 5.0 <migration_guide_upgrading_the_wazuh_4_14_agents_to_5_0>`.

The migration tool leaves out the following Wazuh 4.14 features and settings, which Wazuh 5.0 handles differently. If you use any of them, set them up again in Wazuh 5.0. The import output lists them under ``To do later``:

-  Email alerts and reports.
-  Integrations, such as Slack, PagerDuty, or a custom webhook.
-  Active response configurations and scripts.
-  Syslog output and database output.
-  Receiving syslog messages on the Wazuh manager. To keep collecting them, send them to a syslog server, such as ``rsyslog``, that writes them to a file. Then monitor that file with a Wazuh agent.
-  Modules that ran on the Wazuh 4.14 manager, such as ``aws-s3``, ``docker-listener``, ``osquery``, or ``command``. Wazuh 5.0 runs these modules only on Wazuh agents.
-  Monitoring of the Wazuh manager host as agent 000. To keep monitoring it, install a Wazuh agent on the host, as described in :ref:`Monitoring the Wazuh manager host <migration_guide_monitoring_the_wazuh_manager_host>`.
-  Archiving of all events (``logall``). Wazuh 5.0 keeps raw events instead. Raw events are off by default and stay off after the import. The To do later list gives the command that switches them on.
-  A setting that appears twice in the same section of ``ossec.conf``. Wazuh 5.0 keeps its own value.

.. note::

   To view the migrated Wazuh 4.14 alerts and archives, see :ref:`Viewing the Wazuh 4.14 alerts and archives <migration_guide_viewing_the_wazuh_4_14_alerts_and_archives>`.

.. _migration_guide_choosing_a_migration_path:

Choosing a migration path
-------------------------

You can migrate in one of two ways: install Wazuh 5.0 on new hosts, or on the existing hosts. New hosts are the recommended path, because Wazuh 4.14 stays in place and you can roll back to it. The two paths differ in the following ways:

-  **Migrate Wazuh 4.14:** With new hosts, Wazuh 4.14 stays on its hosts, stopped, with its data in place. With the existing hosts, you remove Wazuh 4.14 before you install Wazuh 5.0. The export file and the backup that you create in :ref:`Preparing the hosts <migration_guide_preparing_the_hosts>` are then the only copies of its data.

   -  **Downtime:** The Wazuh agents can't send events from the start of the export until they connect to Wazuh 5.0. They lose the events of that period. With new hosts, you install Wazuh 5.0 before the export, so the downtime is short. With the existing hosts, it also includes removing Wazuh 4.14 and installing Wazuh 5.0. For example, with about 400,000 alerts and 2 million archives, the export takes 3 to 6 minutes. The import takes about 9 minutes on an all-in-one deployment and 21 minutes on a cluster.
   -  **Wazuh agent configuration:** With the existing hosts, the Wazuh agents need no change. With new hosts, move the Wazuh 4.14 IP address or DNS name to the new hosts to avoid changing Wazuh agents configuration. Otherwise, change the Wazuh manager address on each Wazuh agent.

-  **Rollback to Wazuh 4.14:** If the migration fails, you can return to Wazuh 4.14. With new hosts, start Wazuh 4.14 again and point the Wazuh agents back to it. With the existing hosts, reinstall Wazuh 4.14 and restore that backup, which takes longer. Rollback works only for Wazuh agents that still run Wazuh 4.14.

.. warning::

   A Wazuh 4.14 agent upgraded to Wazuh 5.0 can't connect to the Wazuh 4.14 manager again. Upgrade the Wazuh agents only after you verify the migration and no longer need to roll back. Wazuh 5.0 analyzes Windows event logs only after you upgrade the Windows Wazuh agents. Keep this period short.
