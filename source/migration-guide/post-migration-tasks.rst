.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: Complete the post-migration tasks after you migrate to Wazuh 5.0: monitor the Wazuh manager host, review rule behavior, and view the migrated Wazuh 4.14 alerts and archives.

Post-migration tasks
====================

Complete the following tasks after the migration:

-  **Complete the** ``To do later`` **list:** The import report, ``/root/wazuh-migrate/import/report.md``, details each item. The items about pointing and upgrading the Wazuh agents, and about Windows event logs, stay in the list after the upgrade. Check the Wazuh agent versions in **Agents management** > **Summary** instead. On the Wazuh 5.0 OVA, keep the local Wazuh agent that the list counts among the agents the export file doesn't carry.
-  **Monitor the Wazuh manager host:** Wazuh 4.14 monitored the Wazuh manager host as agent ``000``. To keep monitoring it on Wazuh 5.0, install a Wazuh agent on it, as described in :ref:`Monitoring the Wazuh manager host <migration_guide_monitoring_the_wazuh_manager_host>`. On the existing hosts, install it only after you no longer need to roll back, because the Wazuh 4.14 reinstall fails while it's installed. Skip this task on the Wazuh 5.0 OVA, which already monitors its own host.
-  **Delete the copies of the export file:** After you verify the migration, delete the export file on the Wazuh 4.14 and Wazuh 5.0 hosts. It contains your Wazuh agent keys.
-  **Delete the copy of the Wazuh 4.14 group files:** After you upgrade the Wazuh agents, delete the ``/root/wazuh-migrate/import/groups4/`` folder. The group files can contain secrets, and the migration tool doesn't delete them.
-  **Close the legacy ports:** Once all Wazuh agents run Wazuh 5.0, set ``<enabled>`` to ``no`` in the ``<remote><legacy>`` section of ``/etc/wazuh-manager/wazuh-manager.conf`` on every Wazuh manager node. Then restart the Wazuh manager. Ports ``1514`` and ``1515`` close, and the Wazuh 5.0 agents keep reporting on port ``1517``. Also close ports ``1514`` and ``1515`` in your firewall rules and security groups. See :ref:`Wazuh 4.x agents <manager_services_wazuh_4_x_agents>`.
-  **Enroll new Wazuh agents with a token:** Wazuh 5.0 agents enroll with an enrollment token. See the :doc:`Wazuh agent installation guide </installation-guide/wazuh-agent/index>`.
-  **Update Wazuh manager API scripts that use** ``node_name``: Wazuh 5.0 agents aren't tied to a Wazuh manager node, so ``GET /agents`` drops the ``node_name`` field. A request that selects, filters, or queries by ``node_name`` returns HTTP 400.

.. _migration_guide_monitoring_the_wazuh_manager_host:

Monitoring the Wazuh manager host
---------------------------------

Perform the following steps on the Wazuh manager host. On a worker node of a cluster, run the first two commands of step 2 on the master node. Use the master node address as ``<MANAGER_IP>``. Then copy ``/root/own.token`` to the worker node and run the other commands there. After the Wazuh agent starts, also delete ``/root/own.token`` on the master node:

#. Download the Wazuh 5.0 agent package for the host from the :doc:`Wazuh agent packages list </installation-guide/packages-list>`, and install it:

   -  Linux (RPM-based)

      .. code-block:: console

         # curl -sO |WAZUH_PACKAGES_URL|/|WAZUH_CURRENT_MAJOR|/yum/wazuh-agent-|WAZUH_AGENT_FILE_VERSION|.x86_64.rpm && dnf install -y ./wazuh-agent-|WAZUH_AGENT_FILE_VERSION|.x86_64.rpm

   -  Linux (DEB-based)

      .. code-block:: console

         # curl -sO |WAZUH_PACKAGES_URL|/|WAZUH_CURRENT_MAJOR|/apt/pool/main/w/wazuh-agent/wazuh-agent_|WAZUH_AGENT_FILE_VERSION|_amd64.deb && apt-get install -y ./wazuh-agent_|WAZUH_AGENT_FILE_VERSION|_amd64.deb

#. Enroll the Wazuh agent with an enrollment token and start it. Replace ``<MANAGER_IP>`` with the Wazuh 5.0 manager IP address:

   .. code-block:: console

      # umask 077
      # /var/wazuh-manager/bin/wazuh-manager-authd --create-enrollment-token --address <MANAGER_IP> --embed-ca --max-uses 1 > /root/own.token
      # /var/ossec/bin/wazuh-agent-auth --token-file /root/own.token
      # rm -f /root/own.token
      # systemctl enable --now wazuh-agent

#. Copy the agent 000 settings that you changed to the ``<ossec_config>`` section of ``/var/ossec/etc/ossec.conf`` on the Wazuh agent. The import report lists these settings, such as an extra file or log to monitor. The report doesn't show ``<command>`` values, because they can contain passwords. Where the report shows ``COPY FROM`` and a file path, copy the value from that file on the Wazuh 4.14 manager. Then restart the Wazuh agent:

   .. code-block:: console

      # systemctl restart wazuh-agent

The Wazuh agent appears on the Wazuh dashboard with a new agent ID. The Wazuh 4.14 alerts of agent 000 stay with the migrated Wazuh 4.14 alerts.

.. _migration_guide_differences_in_rule_behavior:

Differences in rule behavior
----------------------------

The migration tool converts your rules to keep their Wazuh 4.14 results: one finding per event, and none below the Wazuh 4.14 alert level. A few differences remain on Wazuh 5.0. If the import output shows your rules as not switched on, review the ruleset report and run ``./wazuh-migrate.sh import --rules-on`` first. The ruleset report, ``/root/wazuh-migrate/import/reports/ruleset-report.md``, lists the affected rules and fields:

-  **Rules to set up by hand:** The import doesn't migrate some rules by itself and lists them under **To do later**. For each one, it writes the steps in ``/root/wazuh-migrate/import/reports/recipes/rule-<RULE_ID>.md``. A frequency rule raises nothing until you create its Alerting monitor. In **Dev Tools** on the Wazuh dashboard, run ``POST _plugins/_alerting/monitors`` with the monitor definition that the rule's recipe names. To see your migrated rules, go to **Ruleset management** > **Detection** > **Rules**, in the **Custom** :ref:`space <data_analysis_space>`.
-  **Rules that generate a finding together:** Your migrated rules keep the Wazuh 4.14 behavior, where an event generates one finding from the deepest matching rule. An event also generates a finding from another matching rule when that rule is a Wazuh 5.0 rule, or when its conditions can't be excluded. Search these events in the ``wazuh-findings-v5-other*`` index pattern with ``wazuh.rule.tags:"wazuh4.rule.<RULE_ID>"``. Replace ``<RULE_ID>`` with the ID of the rule that alerted on Wazuh 4.14.
-  **Decoder fields without a Wazuh 5.0 field:** Your rules still check these fields, but Wazuh 5.0 doesn't store their values. To keep a field, set ``"action"`` to ``"map"`` and ``"wcs"`` to a Wazuh 5.0 field in the ``"ruleset"`` > ``"fields"`` section of ``/root/wazuh-migrate/import/decisions.json``. The following note describes how to apply the change.
-  **Rules below the Wazuh 4.14 alert level:** Wazuh 4.14 didn't generate alerts for rules with a level below ``<log_alert_level>``, 3 by default. Your migrated rules don't generate findings for them either. Wazuh 5.0 stores the matching events, and the ruleset report counts these rules under "Events, no finding".

.. note::

   After you edit ``/root/wazuh-migrate/import/decisions.json``, apply the change by running the import again for the ruleset only, with ``./wazuh-migrate.sh import <EXPORT_FILE> --only ruleset``. The ``/root/wazuh-migrate/import/reports/wazuh-|WAZUH_CURRENT|-fields.csv`` file lists the Wazuh 5.0 fields.

.. _migration_guide_viewing_the_wazuh_4_14_alerts_and_archives:

Viewing the Wazuh 4.14 alerts and archives
------------------------------------------

The migrated Wazuh 4.14 alerts and archives are available on the Wazuh 5.0 dashboard. The migrated alerts are in monthly ``wazuh-legacy-4x-alerts-<YYYY.MM>`` indices, with their fields under ``legacy.alert``. To view them, use the ``wazuh-findings-v5*-legacy-4x`` index pattern in **Discover**. To view the archives, use the ``wazuh-legacy-4x-archives-*`` index pattern in **Discover**.

The import keeps the Wazuh 4.14 retention period and doesn't load older alerts. If Wazuh 4.14 didn't delete old data, the import loads and keeps all of it. To load older alerts, run the import again with a longer ``--alerts-retention`` value. Use ``--archives-retention`` for the archives.

.. code-block:: console

   # ./wazuh-migrate.sh import <EXPORT_FILE> --alerts-retention 400d

The retention period is a whole number of days followed by ``d``, with a minimum of ``1d``. It applies to all migrated alerts or archives. To change the retention period later, run the import again with the new ``--alerts-retention`` value. The import updates the ``wazuh-legacy-4x-retention`` policy and applies it to the indices that are already loaded.

Top-N tables, such as attackers by source IP, can show different rows or counts after the migration. These tables are estimates on both versions, and Wazuh 5.0 stores the migrated alerts in one index per month instead of one per day. A filter on a single value returns the same count on both versions.
