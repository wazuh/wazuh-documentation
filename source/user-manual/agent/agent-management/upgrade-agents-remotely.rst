.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: You can upgrade a Wazuh agent remotely using the Wazuh dashboard, the command line, the Wazuh manager API, or a Wazuh signed package (WPK) file you download.

.. _upgrade_agents_remotely:

Upgrade agents
==============

You can upgrade a Wazuh agent remotely using the Wazuh dashboard, the command line, the Wazuh manager API, or a Wazuh signed package (WPK) file you download. To upgrade a Wazuh agent by hand on the endpoint, see :ref:`Upgrading a Wazuh agent manually <migration_guide_upgrading_a_wazuh_agent_manually>` in the Migration guide.

.. contents::
   :local:
   :depth: 1
   :backlinks: none

.. note::

   Direct upgrades to Wazuh agent |WAZUH_CURRENT| are supported from Wazuh agent 4.14.0 or later. Upgrade earlier Wazuh agents to a 4.14.x release first, and then to |WAZUH_CURRENT|.

.. note::

   A Wazuh agent 5.0 or later picks up its upgrade task the next time it contacts the Wazuh manager.

.. warning::

   Each upgrade request creates a new upgrade task. Don't repeat the request for a Wazuh agent while it waits, or the Wazuh agent runs the upgrade more than once.

.. note::

   The Wazuh manager serves the WPK file only to the Wazuh agent whose upgrade task names that file, and only for a limited time after the Wazuh agent receives the task, one hour by default. The :ref:`task_ttl <reference_wazuh_manager_conf_task_manager_task_ttl>` option sets this time. In a Wazuh manager cluster, the Wazuh agent can download the file from any node that has the upgrade task. A node has no copy of the task if it was disconnected when you requested the upgrade, if it hadn't yet received a status message from the Wazuh agent, or if it doesn't have the WPK file.

   -  If the download fails with a ``404`` error, the task is no longer open or the node that answered doesn't have it.
   -  If it fails with a ``503`` error, the task manager of that node couldn't authorize the download. The Wazuh agent waits 20 to 40 seconds and tries again, two attempts in total.

   When the Wazuh agent abandons the upgrade, it logs the reason in its ``ossec.log`` file:

   .. code-block:: none

      https_client: task <TASK_ID> (remote_upgrade) failed before dispatch: <REASON>

   Wazuh agents earlier than 5.0 receive the WPK file from the Wazuh manager over their existing connection and aren't affected.

The Wazuh manager isn't told when an upgrade fails, and doesn't deliver the same task again. To relaunch the upgrade for the Wazuh agents still on the old version, wait until the Wazuh agents that upgraded have restarted, then select the others by version with the ``q`` parameter:

.. code-block:: none

   PUT /agents/upgrade?agents_list=all&upgrade_version=<TARGET_VERSION>&q=version~<OLD_VERSION>

Wazuh agents already on the target version are rejected with error ``1820``.

Before you upgrade
------------------

-  **RPM-based endpoints:** if ``rpm`` on the endpoint enforces signatures, as on Fedora 45 by default, the upgrade needs the Wazuh GPG key in its RPM keyring. Wazuh agents installed from the Wazuh repository already have it. For a Wazuh agent installed from a downloaded package file, run ``rpm --import https://packages.wazuh.com/key/GPG-KEY-WAZUH`` on the endpoint first. Without the key, the upgrade fails and the Wazuh agent restarts on its previous version.
-  **Wazuh 4.x agents:** a Wazuh 4.x agent is upgraded remotely only when it connects over TCP. Over UDP, its upgrade task stays pending until it expires, after one hour by default. This applies only when the legacy protocol of the Wazuh manager includes ``udp``: run ``/var/wazuh-manager/bin/wazuh-manager-conf get remote`` and look at ``protocol`` under ``legacy``. A Wazuh agent on UDP has ``<protocol>udp</protocol>`` in the ``<client><server>`` section of its ``ossec.conf``. To switch it to TCP, check that ``protocol`` also lists ``tcp`` and that port 1514/tcp is reachable from the endpoint. Then set ``<protocol>tcp</protocol>`` in that section, restart the Wazuh agent, and run the upgrade again if the task expired. You can also upgrade these Wazuh agents locally with the Wazuh 5.0 package.

Using the Wazuh dashboard
-------------------------

#. Click the upper-left menu icon and navigate to **Agents management** > **Summary**. In the Wazuh agents table, the **Version** column marks Wazuh agents that run an older version than the Wazuh manager as **Outdated**.

#. Upgrade one or more Wazuh agents:

   -  To upgrade a single Wazuh agent, select **Upgrade** in the **Actions** column of that Wazuh agent, then confirm with **Upgrade**. If the Wazuh manager can't detect the package type, choose it in **Package type**. This action is only available for active Wazuh agents that are outdated.
   -  To upgrade several Wazuh agents, select them in the table, then click **More** > **Upgrade agents** and confirm with **Upgrade**.

#. Review the **Upgrade status**. **Agents queued for upgrade** lists the Wazuh agents for which an upgrade task was created. **Agents not queued for upgrade** lists the Wazuh agents that failed, with the error code and message. For example, error 1822 means that the WPK repository isn't reachable. When you upgrade a single Wazuh agent, the Wazuh dashboard shows a notification instead: "Upgrade request sent successfully", or "Could not upgrade agent" with the error.

#. While the upgrade runs, the **Version** column shows **Upgrading**. The list refreshes once each Wazuh agent reports its new version.

.. note::

   The Wazuh manager API user must have the ``agent:upgrade`` permission. Otherwise, the Wazuh dashboard reports that there are no permissions to upgrade one or more of the selected Wazuh agents.

Using the command line
----------------------

To upgrade agents using the command line, use the :doc:`/var/wazuh-manager/bin/agent_upgrade </user-manual/reference/tools/agent-upgrade>` tool as follows:

#. List all outdated Wazuh agents using the ``-l`` parameter:

   .. code-block:: console

      # /var/wazuh-manager/bin/agent_upgrade -l

   The command output looks similar to this:

   .. code-block:: none
      :class: output

      ID    Name                                Version
      008   windows11                           v4.14.3

      Total outdated agents: 1

#. Upgrade the Wazuh agent using the ``-a`` parameter followed by the agent ID (here, the agent ID is *008*):

   .. code-block:: console

      # /var/wazuh-manager/bin/agent_upgrade -a 008

   The command output looks similar to this:

   .. code-block:: none
      :class: output

      Upgrade tasks created for 1 agent(s).
      Note: Agents will execute upgrades autonomously. Use agent logs to track progress.

   It is possible to specify multiple agent IDs using this method:

   .. code-block:: console

      # /var/wazuh-manager/bin/agent_upgrade -a 001 002

   The command output looks similar to this:

   .. code-block:: none
      :class: output

      Upgrade tasks created for 2 agent(s).
      Note: Agents will execute upgrades autonomously. Use agent logs to track progress.

#. Following the upgrade, the Wazuh agent restarts automatically. To confirm the upgrade, check that the Wazuh agent is no longer listed as outdated:

   .. code-block:: console

      # /var/wazuh-manager/bin/agent_upgrade -l

   The command output looks similar to this:

   .. code-block:: none
      :class: output

      All agents are updated.

   If the Wazuh agent is still listed after a few minutes, check the Wazuh agent log for errors.

.. _upgrade_agents_using_manager_api:

Using the Wazuh manager API
---------------------------

#. List all outdated Wazuh agents using endpoint :api-ref:`GET /agents/outdated <operation/api.controllers.agent_controller.get_agent_outdated>`. Replace ``<WAZUH_MANAGER_ADDRESS>`` with the IP address or FQDN of the Wazuh manager. After an all-in-one installation with the installation assistant, the Wazuh manager API accepts connections only from the Wazuh manager itself, so run these commands on the Wazuh manager and use ``localhost``. The first command stores a Wazuh manager API token in ``TOKEN``. Replace ``<WAZUH_MANAGER_API_USER>`` and ``<WAZUH_MANAGER_API_PASSWORD>`` with your Wazuh manager API credentials. The administrator user is ``wazuh``, and its password is ``WAZUH_MANAGER_API_PASSWORD`` in ``/etc/wazuh-manager/export/credentials.env`` on the Wazuh manager master node. The token expires after 900 seconds (15 minutes) by default, so get a new one if a request returns 401:

   .. code-block:: console

      # TOKEN=$(curl -u <WAZUH_MANAGER_API_USER>:<WAZUH_MANAGER_API_PASSWORD> -k -X POST "https://<WAZUH_MANAGER_ADDRESS>:55000/security/user/authenticate?raw=true")
      # curl -k -X GET "https://<WAZUH_MANAGER_ADDRESS>:55000/agents/outdated?pretty=true" -H  "Authorization: Bearer $TOKEN"

   The command output looks similar to this:

   .. code-block:: none
      :class: output

      {
         "data": {
            "affected_items": [
               {
                  ...
                  "name": "windows11",
                  "id": "008",
                  ...
                  "version": "v4.14.3",
                  "status": "active"
               }
            ],
         ...
      }

#. Upgrade the Wazuh agent using endpoint :api-ref:`PUT /agents/upgrade <operation/api.controllers.agent_controller.put_upgrade_agents>` (here, the Wazuh agent with ID *008*). Use the same ``<WAZUH_MANAGER_ADDRESS>`` as in step 1:

   .. code-block:: console

      # curl -k -X PUT "https://<WAZUH_MANAGER_ADDRESS>:55000/agents/upgrade?agents_list=008&pretty=true" -H  "Authorization: Bearer $TOKEN"

   The command output looks similar to this:

   .. code-block:: none
      :class: output

      {
         "data": {
            "affected_items": [
               "008"
            ],
            "total_affected_items": 1,
            "total_failed_items": 0,
            "failed_items": [],
            ...
         },
         "message": "All upgrade tasks were created",
         "error": 0
      }

   The ``agents_list`` parameter in the :api-ref:`PUT /agents/upgrade <operation/api.controllers.agent_controller.put_upgrade_agents>` and :api-ref:`PUT /agents/upgrade_custom <operation/api.controllers.agent_controller.put_upgrade_custom_agents>` endpoints allows the value ``all``. When this value is set, an upgrade request will be sent to all Wazuh agents.

   To upgrade with a WPK file you downloaded, use PUT /agents/upgrade_custom and set ``file_path`` to the full path of the file in ``/var/wazuh-manager/var/upgrade/``:

   .. code-block:: console

      # curl -k -X PUT "https://<WAZUH_MANAGER_ADDRESS>:55000/agents/upgrade_custom?agents_list=<AGENT_ID>&file_path=/var/wazuh-manager/var/upgrade/<WPK_FILE>&pretty=true" -H "Authorization: Bearer $TOKEN"

   You can also set ``file_path`` to the file name only. The Wazuh manager then reads the file from ``/var/wazuh-manager/var/upgrade/``.

   The ``PUT /agents/upgrade`` and ``PUT /agents/upgrade_custom`` requests list each Wazuh agent that the Wazuh manager refuses in ``failed_items``, with its error code. The other Wazuh agents in the request still upgrade.

   When you upgrade more than 3000 Wazuh agents at once, set ``wait_for_complete`` to true to avoid an API timeout.

#. Following the upgrade, the Wazuh agent restarts automatically. Wazuh 5.0 doesn't record the result of an upgrade task, so check the version of the Wazuh agent to confirm the upgrade using endpoint :api-ref:`GET /agents <operation/api.controllers.agent_controller.get_agents>`:

   .. code-block:: console

      # curl -k -X GET "https://<WAZUH_MANAGER_ADDRESS>:55000/agents?agents_list=008&pretty=true&select=version" -H  "Authorization: Bearer $TOKEN"

   The command output looks similar to this:

   .. code-block:: none
      :class: output

      {
        "data": {
          "affected_items": [
            {
              "id": "008",
              "version": "v5.0.0"
            }
          ],
          ...
        }
      }

   If the version doesn't change after a few minutes, check the Wazuh agent log for errors.

Using a Wazuh signed package (WPK) file
---------------------------------------

You can upgrade Wazuh agents remotely from the Wazuh manager with a Wazuh signed package (WPK). The Wazuh manager creates an upgrade task, and each Wazuh 5.x agent downloads the WPK file when it next contacts the Wazuh manager.

To upgrade with the WPK file from the Wazuh repository, use the Wazuh dashboard, the command line, or the Wazuh manager API, as described in the sections above. The Wazuh dashboard upgrades only with the WPK file from the Wazuh repository. To use a WPK file that you downloaded, run ``agent_upgrade`` with ``-f``, as shown below, or use the ``PUT /agents/upgrade_custom`` endpoint.

Download a WPK file yourself only if the Wazuh agent must use a specific file, for example, on a network without internet access.

The following tables list the available WPK files.

WPK files
^^^^^^^^^

.. |WAZUH_CUR_VER| replace:: |WAZUH_CURRENT|
.. |WAZUH_CUR_WIN| replace:: |WAZUH_CURRENT_WINDOWS|
.. |WAZUH_CUR_OSX| replace:: |WAZUH_CURRENT_OSX|
.. |WPK_Linux_DEB_AMD64| replace:: `wazuh_agent_v|WAZUH_CURRENT|_linux_amd64.deb.wpk <https://packages.wazuh.com/production/|WAZUH_CURRENT_MAJOR|/wpk/linux/deb/amd64/wazuh_agent_v|WAZUH_CURRENT|_linux_amd64.deb.wpk>`__ (`sha512 <https://packages.wazuh.com/production/|WAZUH_CURRENT_MAJOR|/checksums/wazuh/|WAZUH_CURRENT|/wazuh_agent_v|WAZUH_CURRENT|_linux_amd64.deb.wpk.sha512>`__)
.. |WPK_Linux_DEB_ARM64| replace:: `wazuh_agent_v|WAZUH_CURRENT|_linux_arm64.deb.wpk <https://packages.wazuh.com/production/|WAZUH_CURRENT_MAJOR|/wpk/linux/deb/arm64/wazuh_agent_v|WAZUH_CURRENT|_linux_arm64.deb.wpk>`__ (`sha512 <https://packages.wazuh.com/production/|WAZUH_CURRENT_MAJOR|/checksums/wazuh/|WAZUH_CURRENT|/wazuh_agent_v|WAZUH_CURRENT|_linux_arm64.deb.wpk.sha512>`__)
.. |WPK_Linux_RPM_X86_64| replace:: `wazuh_agent_v|WAZUH_CURRENT|_linux_x86_64.rpm.wpk <https://packages.wazuh.com/production/|WAZUH_CURRENT_MAJOR|/wpk/linux/rpm/x86_64/wazuh_agent_v|WAZUH_CURRENT|_linux_x86_64.rpm.wpk>`__ (`sha512 <https://packages.wazuh.com/production/|WAZUH_CURRENT_MAJOR|/checksums/wazuh/|WAZUH_CURRENT|/wazuh_agent_v|WAZUH_CURRENT|_linux_x86_64.rpm.wpk.sha512>`__)
.. |WPK_Linux_RPM_AARCH64| replace:: `wazuh_agent_v|WAZUH_CURRENT|_linux_aarch64.rpm.wpk <https://packages.wazuh.com/production/|WAZUH_CURRENT_MAJOR|/wpk/linux/rpm/aarch64/wazuh_agent_v|WAZUH_CURRENT|_linux_aarch64.rpm.wpk>`__ (`sha512 <https://packages.wazuh.com/production/|WAZUH_CURRENT_MAJOR|/checksums/wazuh/|WAZUH_CURRENT|/wazuh_agent_v|WAZUH_CURRENT|_linux_aarch64.rpm.wpk.sha512>`__)
.. |WPK_Windows| replace:: `wazuh_agent_v|WAZUH_CURRENT_WINDOWS|_windows.wpk <https://packages.wazuh.com/production/|WAZUH_CURRENT_MAJOR_WINDOWS|/wpk/windows/wazuh_agent_v|WAZUH_CURRENT_WINDOWS|_windows.wpk>`__ (`sha512 <https://packages.wazuh.com/production/|WAZUH_CURRENT_MAJOR_WINDOWS|/checksums/wazuh/|WAZUH_CURRENT_WINDOWS|/wazuh_agent_v|WAZUH_CURRENT_WINDOWS|_windows.wpk.sha512>`__)
.. |WPK_macOS_Intel| replace:: `wazuh_agent_v|WAZUH_CURRENT_OSX|_macos_intel64.pkg.wpk <https://packages.wazuh.com/production/|WAZUH_CURRENT_MAJOR_OSX|/wpk/macos/pkg/intel64/wazuh_agent_v|WAZUH_CURRENT_OSX|_macos_intel64.pkg.wpk>`__ (`sha512 <https://packages.wazuh.com/production/|WAZUH_CURRENT_MAJOR_OSX|/checksums/wazuh/|WAZUH_CURRENT_OSX|/wazuh_agent_v|WAZUH_CURRENT_OSX|_macos_intel64.pkg.wpk.sha512>`__)
.. |WPK_macOS_ARM64| replace:: `wazuh_agent_v|WAZUH_CURRENT_OSX|_macos_arm64.pkg.wpk <https://packages.wazuh.com/production/|WAZUH_CURRENT_MAJOR_OSX|/wpk/macos/pkg/arm64/wazuh_agent_v|WAZUH_CURRENT_OSX|_macos_arm64.pkg.wpk>`__ (`sha512 <https://packages.wazuh.com/production/|WAZUH_CURRENT_MAJOR_OSX|/checksums/wazuh/|WAZUH_CURRENT_OSX|/wazuh_agent_v|WAZUH_CURRENT_OSX|_macos_arm64.pkg.wpk.sha512>`__)

Linux
~~~~~

+--------------+-----------------+--------------+------------------------+
| Distribution | Version         | Architecture | WPK Package            |
+==============+=================+==============+========================+
| Linux (deb)  | |WAZUH_CUR_VER| | x86_64/AMD64 | |WPK_Linux_DEB_AMD64|  |
+--------------+-----------------+--------------+------------------------+
| Linux (deb)  | |WAZUH_CUR_VER| | ARM64        | |WPK_Linux_DEB_ARM64|  |
+--------------+-----------------+--------------+------------------------+
| Linux (rpm)  | |WAZUH_CUR_VER| | x86_64/AMD64 | |WPK_Linux_RPM_X86_64| |
+--------------+-----------------+--------------+------------------------+
| Linux (rpm)  | |WAZUH_CUR_VER| | ARM64        | |WPK_Linux_RPM_AARCH64||
+--------------+-----------------+--------------+------------------------+

Windows
~~~~~~~

+--------------+-----------------+--------------+-----------------+
| Distribution | Version         | Architecture | WPK Package     |
+==============+=================+==============+=================+
| Windows      | |WAZUH_CUR_WIN| | 64bit        | |WPK_Windows|   |
+--------------+-----------------+--------------+-----------------+

macOS
~~~~~

+--------------+-----------------+--------------+--------------------+
| Distribution | Version         | Architecture | WPK Package        |
+==============+=================+==============+====================+
| macOS        | |WAZUH_CUR_OSX| | Intel 64     | |WPK_macOS_Intel|  |
+--------------+-----------------+--------------+--------------------+
| macOS        | |WAZUH_CUR_OSX| | ARM64        | |WPK_macOS_ARM64|  |
+--------------+-----------------+--------------+--------------------+

Upgrade the Wazuh agent using a WPK file
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Follow these steps to upgrade a Wazuh agent using a WPK file:

#. Download the WPK package that matches the operating system and architecture of the Wazuh agent to the ``/var/wazuh-manager/var/upgrade/`` directory on the Wazuh manager. This example uses the Linux AMD64 WPK package:

   .. code-block:: console

      # wget -P /var/wazuh-manager/var/upgrade/ https://packages.wazuh.com/production/|WAZUH_CURRENT_MAJOR|/wpk/linux/deb/amd64/wazuh_agent_v|WAZUH_CURRENT|_linux_amd64.deb.wpk

   .. note::

      In a multi-node Wazuh manager cluster, the WPK file must exist in ``/var/wazuh-manager/var/upgrade/`` on every Wazuh manager node. A node without the file creates no upgrade task, and answers a download from the Wazuh agent with a ``404`` error.

   .. warning::

      Don't replace the WPK file after you create the upgrade tasks. The Wazuh agent would download the new file and reject it, because its checksum no longer matches the task.

#. Run the ``agent_upgrade`` tool and specify the agent ID of the Wazuh agent you want to upgrade. Pass the WPK file name with the ``-f`` option. This example upgrades agent ``002``, which has Wazuh agent 4.14.5 installed.

   .. code-block:: console

      # /var/wazuh-manager/bin/agent_upgrade -a 002 -f wazuh_agent_v|WAZUH_CURRENT|_linux_amd64.deb.wpk

   The command output looks similar to this:

   .. code-block:: none
      :class: output

      Upgrade tasks created for 1 agent(s).
      Note: Agents will execute upgrades autonomously. Use agent logs to track progress.

   It is possible to specify multiple agent IDs using this method:

   .. code-block:: console

      # /var/wazuh-manager/bin/agent_upgrade -a 002 003 -f wazuh_agent_v|WAZUH_CURRENT|_linux_amd64.deb.wpk

   The command output looks similar to this:

   .. code-block:: none
      :class: output

      Upgrade tasks created for 2 agent(s).
      Note: Agents will execute upgrades autonomously. Use agent logs to track progress.

   The Wazuh manager does not wait for the result. To follow the upgrade, check the ``/var/ossec/logs/upgrade.log`` file on the Wazuh agent. To use the Wazuh manager API instead, see ``PUT /agents/upgrade_custom`` in :ref:`Using the Wazuh manager API <upgrade_agents_using_manager_api>`.

   If the Wazuh manager reports ``Upgrade procedure exited with error code`` and ``/var/ossec/logs/upgrade.log`` shows ``NOKEY``, the endpoint doesn't have the Wazuh GPG key. Run ``rpm --import https://packages.wazuh.com/key/GPG-KEY-WAZUH`` on the endpoint, then run the upgrade again.

#. Verify the Wazuh agent version from the Wazuh dashboard. Navigate to **Agents management** > **Summary** and check the **Version** column of the Wazuh agent.

   .. thumbnail:: /images/manual/agent/agent-version-dashboard.png
      :title: Verify Wazuh agent version from the Wazuh dashboard
      :alt: Wazuh dashboard showing the Wazuh agent version
      :align: center
      :width: 80%

#. Verify the version from the Wazuh agent endpoint:

   .. code-block:: console

      # /var/ossec/bin/wazuh-control info

   The command output looks similar to this:

   .. code-block:: none
      :class: output
      :emphasize-lines: 1

      WAZUH_VERSION="v5.0.0"
      WAZUH_REVISION="1"
      WAZUH_TYPE="agent"

After the upgrade: install the Wazuh manager CA
-----------------------------------------------

A remote upgrade installs the Wazuh manager CA only on a Wazuh 4.x agent. A Wazuh 5.x agent without the CA, for example one upgraded locally without an enrollment token, doesn't get it from a remote upgrade. It keeps its key and connects, but doesn't verify the Wazuh manager certificate, and the upgrade reports the missing trust anchor. To install the CA, stop the Wazuh agent, run ``wazuh-agent-auth --token-file <TOKEN_FILE> --certs-only`` from the Wazuh agent installation directory, for example ``/var/ossec/bin/wazuh-agent-auth`` on Linux, and start the Wazuh agent again. To check the CA on Linux, run ``ls /var/ossec/etc/certs/root-ca.pem``. For the macOS and Windows commands, see :ref:`Upgrading a Wazuh agent manually <migration_guide_upgrading_a_wazuh_agent_manually>`. On Linux, a local package upgrade with ``WAZUH_ENROLLMENT_TOKEN`` set also installs the CA. The macOS and Windows packages ignore the token on an upgrade.
