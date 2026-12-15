.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: Find the cause of a Wazuh migration problem with the Wazuh migration tool exit codes, reports, logs, and a list of common issues.

Troubleshooting
===============

Use the following information to find the cause of a migration problem and fix it.

Exit codes
----------

When the migration tool stops, the output describes the cause and the next step. In most cases, you can run the same command again to resume.

+----------+----------------------------------------------------------------------------------------------------------------------------------------------+
| **Code** | **Description**                                                                                                                              |
+==========+==============================================================================================================================================+
| ``0``    | Success.                                                                                                                                     |
+----------+----------------------------------------------------------------------------------------------------------------------------------------------+
| ``1``    | A step failed. Check the output and the log it names. The Wazuh agent upgrade also returns 1 when no Wazuh agent was upgraded or one failed. |
+----------+----------------------------------------------------------------------------------------------------------------------------------------------+
| ``2``    | The migration tool stopped before making changes, for example because of an unsupported version or a wrong passphrase.                       |
+----------+----------------------------------------------------------------------------------------------------------------------------------------------+
| ``3``    | The migration tool needs an answer to a question, or it stopped at a question: a recommended stop, a pause you chose, or **Ctrl+C**.         |
+----------+----------------------------------------------------------------------------------------------------------------------------------------------+
| ``4``    | The import stopped partway. The Wazuh agent upgrade also returns 4 when some Wazuh agents remain on Wazuh 4.14.                              |
+----------+----------------------------------------------------------------------------------------------------------------------------------------------+
| ``130``  | The command was interrupted with **Ctrl+C** outside a question.                                                                              |
+----------+----------------------------------------------------------------------------------------------------------------------------------------------+

Reports and logs
----------------

The migration tool writes the following reports and logs. If you set ``WAZUH_MIGRATE_HOME`` for the export, the export report and logs are in that folder instead of ``/root/wazuh-migrate``. Check them to review what the migration did or to find the cause of a failure:

+---------------------------------------------------------+-----------------------------------------------------------+
| **File**                                                | **Description**                                           |
+=========================================================+===========================================================+
| ``/root/wazuh-migrate/export-<TIME>/report.md``         | Export report.                                            |
+---------------------------------------------------------+-----------------------------------------------------------+
| ``/root/wazuh-migrate/import/report.md``                | Import report, including the Wazuh agent upgrade results. |
+---------------------------------------------------------+-----------------------------------------------------------+
| ``/root/wazuh-migrate/import/reports/``                 | Configuration and ruleset conversion reports.             |
+---------------------------------------------------------+-----------------------------------------------------------+
| ``/root/wazuh-migrate/export-<TIME>/logs/run-<NN>.log`` | Log of each export run.                                   |
+---------------------------------------------------------+-----------------------------------------------------------+
| ``/root/wazuh-migrate/import/logs/run-<NN>.log``        | Log of each import and Wazuh agent upgrade run.           |
+---------------------------------------------------------+-----------------------------------------------------------+

.. _migration_guide_common_issues:

Common issues
-------------

The following issues can occur during or after the migration:

-  **Wazuh agents log "Invalid password" before the import:** The message is expected. Wazuh 5.0 accepts the Wazuh agents after the import registers them.
-  **"Wazuh 5.0 already has an agent with ID under another name":** A Wazuh agent enrolled in Wazuh 5.0 before the import and took an ID that the import needs. Remove that Wazuh agent in **Agents management** > **Summary**, and run the import again. Then enroll that Wazuh agent again with a new enrollment token and the ``--force-enroll`` option. It gets a new agent ID.
-  **Wazuh agents log "Agent is reloading due to shared configuration changes":** The message is expected. Each Wazuh 4.14 agent reloads its configuration once when it connects to Wazuh 5.0.
-  **The export rejects the Wazuh version:** Upgrade Wazuh to 4.14 and run the export again.
-  **The export can't find** ``wazuh-install-files.tar``: Run the export from the folder that contains the file, or set its location with ``V4_INSTALL_FILES_TAR``, as described in :ref:`Environment variables <migration_guide_environment_variables>`. Without the file, the export prompts for the Wazuh 4.14 passwords it can't read.
-  **The export reports that the Wazuh indexer admin password changed:** The password in ``wazuh-install-files.tar`` is from the installation. Run the export with the current password, for example ``V4_INDEXER_ADMIN_PASSWORD='<PASSWORD>' ./wazuh-migrate.sh export``.
-  ``wazuh-install-files.tar`` **is lost and you don't know the passwords:** Set new passwords with the `Wazuh 4.14 passwords tool <https://documentation.wazuh.com/4.14/user-manual/user-administration/password-management.html>`__, ``wazuh-passwords-tool.sh``, before the export. Then enter them when the export prompts for them.
-  **Wazuh agents show as disconnected after the import:** Point the Wazuh agents to Wazuh 5.0. See :ref:`Pointing the Wazuh agents to Wazuh 5.0 <migration_guide_pointing_the_wazuh_agents_to_wazuh_5_0>`.
-  **"No rootcheck_files file" in Wazuh 4.14 agent logs:** Copy the ``*.txt`` files from ``/var/ossec/etc/shared/default/`` on Wazuh 4.14 to ``/etc/wazuh-manager/shared/default/`` on Wazuh 5.0, with owner ``wazuh-manager:wazuh-manager`` and mode ``0660``.
-  **"Your rules done (N, not switched on)"**: The import loaded your rules switched off. It does so when some of them don't give the same alerts as on Wazuh 4.14, or when the Wazuh indexer refuses a converted rule. For example, the Wazuh indexer refuses a rule whose condition has more than 128 logical operators (``and``, ``or``, ``not``). Find a refused rule in the import log, ``/root/wazuh-migrate/import/logs/run-<NN>.log``. To switch the rules on, review ``/root/wazuh-migrate/import/reports/ruleset-report.md``. Then set ``"action"`` to ``"activate"`` in the ``"ruleset-activate"`` section of ``/root/wazuh-migrate/import/decisions.json``. Run ``./wazuh-migrate.sh import <EXPORT_FILE> --only ruleset``. The output then shows that your rules are switched on, and Wazuh 5.0 stores the events that only your decoders recognize.
