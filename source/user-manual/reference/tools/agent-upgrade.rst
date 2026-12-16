.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
  :description: The agent_upgrade tool remotely upgrades Wazuh agents. Learn more about it in this section of the documentation.

.. _agent_upgrade:

agent_upgrade
=============

The ``agent_upgrade`` tool remotely upgrades Wazuh agents.

Use this tool to upgrade one or more Wazuh agents to a newer version, list outdated agents, or install a custom Wazuh signed package (WPK).

Options
-------

+----------------------------------------------------------------------+--------------------------------------------------------------------------------------------+
| Option                                                               | Description                                                                                |
+======================================================================+============================================================================================+
| -a <agent_id> [<agent_id> ...], --agents <agent_id> [<agent_id> ...] | Specifies one or more agent IDs to upgrade.                                                |
+----------------------------------------------------------------------+--------------------------------------------------------------------------------------------+
| -d, --debug                                                          | Runs the tool in debug mode.                                                               |
+----------------------------------------------------------------------+--------------------------------------------------------------------------------------------+
| -f <file>, --file <file>                                             | Specifies a custom WPK package file. The file must already be in the                       |
|                                                                      | ``/var/wazuh-manager/var/upgrade`` directory. Pass a bare filename or a path inside that   |
|                                                                      | directory. Any other path, or a file that is not in that directory, aborts the command     |
|                                                                      | with an error. The ``-r``, ``-v``, ``-F``, ``--http``, and ``--package_type`` options do   |
|                                                                      | not apply to custom WPK upgrades.                                                          |
+----------------------------------------------------------------------+--------------------------------------------------------------------------------------------+
| -F, --force                                                          | Forces the upgrade, ignoring version validation checks. The upgrade installs the version   |
|                                                                      | that the WPK file carries. A forced upgrade to the installed version reinstalls it, and a  |
|                                                                      | forced upgrade to an older version downgrades the Wazuh agent.                             |
+----------------------------------------------------------------------+--------------------------------------------------------------------------------------------+
| -h, --help                                                           | Displays the help message and exits.                                                       |
+----------------------------------------------------------------------+--------------------------------------------------------------------------------------------+
| --http                                                               | Accepted only when ``task-manager.wpk_repository`` starts with ``http://`` or              |
|                                                                      | ``https://``. The scheme in that value sets the download protocol. Otherwise, the upgrade  |
|                                                                      | fails for every Wazuh agent in the request.                                                |
+----------------------------------------------------------------------+--------------------------------------------------------------------------------------------+
| -l, --list_outdated                                                  | Lists all outdated agents.                                                                 |
+----------------------------------------------------------------------+--------------------------------------------------------------------------------------------+
| --package_type <type>                                                | Specifies the Linux package type to use (rpm or deb). An RPM WPK file installs only over a |
|                                                                      | Wazuh agent installed from the ``wazuh-agent`` RPM package. On any other agent, it         |
|                                                                      | installs nothing and the upgrade fails.                                                    |
+----------------------------------------------------------------------+--------------------------------------------------------------------------------------------+
| -r <repository>, --repository <repository>                           | Specifies the repository URL used to download upgrade packages. The default is the value   |
|                                                                      | of ``task-manager.wpk_repository`` when set, otherwise                                     |
|                                                                      | ``packages.wazuh.com/production/<major>.x/wpk/`` (``packages.wazuh.com/4.x/wpk/`` for a    |
|                                                                      | 4.x target). Any other value fails the upgrade. To use another repository, set             |
|                                                                      | ``task-manager.wpk_repository`` instead.                                                   |
+----------------------------------------------------------------------+--------------------------------------------------------------------------------------------+
| -s, --silent                                                         | Suppresses command output.                                                                 |
+----------------------------------------------------------------------+--------------------------------------------------------------------------------------------+
| -v <version>, --version <version>                                    | Specifies the Wazuh version to install. The default is the Wazuh manager version.          |
+----------------------------------------------------------------------+--------------------------------------------------------------------------------------------+
| -x <file>, --execute <file>                                          | Specifies the executable contained in a custom WPK package. The default is ``upgrade.bat`` |
|                                                                      | for Windows agents and ``upgrade.sh`` for other agents. When ``-f`` or ``-x`` is used, the |
|                                                                      | tool runs a custom WPK upgrade and ignores the ``-r``, ``-v``, ``-F``, ``--http``, and     |
|                                                                      | ``--package_type`` options.                                                                |
+----------------------------------------------------------------------+--------------------------------------------------------------------------------------------+

Examples
--------

List outdated agents:

.. code-block:: console

   # /var/wazuh-manager/bin/agent_upgrade -l

The command output looks similar to this:

.. code-block:: none
   :class: output

   ID    Name                                Version
   005   MacOS                               v4.14.5
   011   ubuntu2004                          v4.14.7
   Total outdated agents: 2

Upgrade agent:

.. code-block:: console

   # /var/wazuh-manager/bin/agent_upgrade -a 011

The command output looks similar to this:

.. code-block:: none
   :class: output

   Upgrade tasks created for 1 agent(s).
   Note: Agents will execute upgrades autonomously. Use agent logs to track progress.
