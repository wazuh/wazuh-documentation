.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
    :description: Discover how to configure the Command module responsible for running and monitoring commands, executables, and scripts on endpoints.

Configuration
=============

You can configure the Command module locally on each endpoint, or centrally for an agent group from the Wazuh dashboard.

The Command module provides the following features:

-  **Checksum verification**: It compares the hash of a binary or script against the MD5, SHA1, or SHA256 values you configure before each execution. When a hash doesn't match, the Command module doesn't run the command.

-  **Scheduling execution**: You can configure the Command module to run commands on endpoints in the following schedules:

   -  Immediately after the Wazuh agent starts
   -  At specific time intervals (:ref:`interval <wodle_command_interval>`)
   -  On a particular day of the month (:ref:`day <wodle_command_day>`) represented by the day's number
   -  On a specific day of the week (:ref:`wday <wodle_command_wday>`) represented by the day's name
   -  At a particular time (:ref:`time <wodle_command_time>`) of the day represented in the format ``hh:mm``

A standard Command module configuration block looks like this:

.. code-block:: xml
   :emphasize-lines: 3,4,9

   <wodle name="command">
     <disabled>no</disabled>
     <tag><COMMAND_NAME></tag>
     <command><COMMAND_OR_PATH_TO_SCRIPT></command>
     <interval>1d</interval>
     <ignore_output>no</ignore_output>
     <run_on_start>yes</run_on_start>
     <timeout>0</timeout>
     <verify_sha256><SHA256_HASH></verify_sha256>
   </wodle>

Where:

-  ``disabled`` set to ``no`` enables the Command module.
-  ``tag`` is a descriptive name for the command. Replace ``<COMMAND_NAME>`` with your own name.
-  ``command`` is the command, or the path to the binary or script, to run. Replace ``<COMMAND_OR_PATH_TO_SCRIPT>`` with it.
-  ``interval`` sets how often the command runs. ``1d`` runs it once a day.
-  ``ignore_output`` set to ``no`` forwards the command output to the Wazuh manager.
-  ``run_on_start`` set to ``yes`` runs the command when the Wazuh agent starts.
-  ``timeout`` set to ``0`` waits for the command to finish, with no time limit.
-  ``verify_sha256`` is the SHA256 hash of the command or script. Replace ``<SHA256_HASH>`` with the hash. The Command module runs the command only when the hash matches.

See the :ref:`Command module reference <reference_ossec_wodle_command>` for all the options.

.. _command_monitoring_configuration_files:

Configuration files
---------------------

You can configure Wazuh agents to run and monitor the output of commands using one of the following ways:

-  :ref:`Local configuration file <command_monitoring_local_configuration>` on the Wazuh agent

-  :ref:`Centralized configuration file <command_monitoring_centralized_configuration>` on the Wazuh manager

.. _command_monitoring_local_configuration:

The local configuration file
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

You can configure the commands to run and monitor in the :doc:`local configuration </user-manual/reference/ossec-conf/index>` file of individual Wazuh agents on an endpoint. Use this file to manage the configuration of specific endpoints.

The table below shows the location of the Wazuh agent configuration file on each supported endpoint.

+----------+---------------------------------------------------+
| Endpoint | Location                                          |
+==========+===================================================+
| Windows  | ``C:\Program Files (x86)\ossec-agent\ossec.conf`` |
+----------+---------------------------------------------------+
| Linux    | ``/var/ossec/etc/ossec.conf``                     |
+----------+---------------------------------------------------+
| macOS    | ``/Library/Ossec/etc/ossec.conf``                 |
+----------+---------------------------------------------------+

.. _command_monitoring_centralized_configuration:

The centralized configuration file
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Use the centralized configuration file to manage a group of monitored endpoints remotely. You can enable this functionality by adding the commands to the :doc:`centralized configuration </user-manual/reference/centralized-configuration>` (``agent.conf``) file using the Wazuh dashboard. Go to **Agents management** > **Groups**, select the group, and open the **Files** tab. Click **Edit group configuration**, add the ``<wodle name="command">`` block inside ``<agent_config>``, and click **Save**.

.. warning:: Enable remote command execution with caution. After you enable it, anyone who can edit the centralized configuration can run commands with root or Local System privileges on the monitored endpoint.

The table below shows the location of the Wazuh agent ``local_internal_options.conf`` file on each supported endpoint.

+----------+--------------------------------------------------------------------+
| Endpoint | Location                                                           |
+==========+====================================================================+
| Windows  | ``C:\Program Files (x86)\ossec-agent\local_internal_options.conf`` |
+----------+--------------------------------------------------------------------+
| Linux    | ``/var/ossec/etc/local_internal_options.conf``                     |
+----------+--------------------------------------------------------------------+
| macOS    | ``/Library/Ossec/etc/local_internal_options.conf``                 |
+----------+--------------------------------------------------------------------+

The configurations below show how to enable and disable remote command execution on Linux endpoints. On Windows and macOS endpoints, make the same change in the file at the location in the table above.

-  To enable the Wazuh agent to accept remote commands from the Wazuh manager, add the configuration below to the ``/var/ossec/etc/local_internal_options.conf`` file on the Linux endpoint:

   .. code-block:: ini

      wazuh_command.remote_commands=1

-  To disable remote command execution after enabling it, remove the configuration from the ``/var/ossec/etc/local_internal_options.conf`` file or set its value to ``0``:

   .. code-block:: ini

      wazuh_command.remote_commands=0

.. note::

   After you change the setting, you must restart the Wazuh agent to apply the changes. Run ``systemctl restart wazuh-agent`` on Linux, ``Restart-Service -Name WazuhSvc`` in PowerShell as an administrator on Windows, or ``/Library/Ossec/bin/wazuh-control restart`` on macOS.

.. _command_monitoring_example_configuration:

Example configuration
-----------------------

To monitor the current user logged into a Linux endpoint, perform the steps below to configure the Command module.

Linux endpoint
^^^^^^^^^^^^^^^

#. Append the configuration below to the Wazuh agent ``/var/ossec/etc/ossec.conf`` file to configure the command execution and forward its output to the Wazuh manager:

   .. code-block:: xml

      <ossec_config>
        <wodle name="command">
          <disabled>no</disabled>
          <tag>who-user</tag>
          <command>whoami</command>
          <interval>2m</interval>
          <run_on_start>yes</run_on_start>
          <timeout>10</timeout>
        </wodle>
      </ossec_config>

   In this example,

   -  The ``who-user`` value in the ``<tag>`` option identifies the log. This tag helps you create a custom decoder that matches and processes the log correctly.
   -  The ``whoami`` value in the ``<command>`` option specifies the command that the Command module executes.
   -  The value ``2m`` in the ``<interval>`` option specifies that the Command module executes the configured command every 2 minutes.

   .. note:: You can use the :ref:`centralized configuration file <command_monitoring_centralized_configuration>` to distribute this setting across multiple monitored endpoints.

#. Restart the Wazuh agent to apply the changes:

   .. code-block:: console

      # systemctl restart wazuh-agent

.. _command_monitoring_configuration_example_wazuh_dashboard:

Wazuh dashboard
^^^^^^^^^^^^^^^^

Before you create the rule, check that the command output reaches Wazuh. Go to **Explore** > **Discover**, select the ``wazuh-events-v5*`` index pattern, and search for ``event.dataset: wazuh.command_monitoring`` in the last 15 minutes. You see an event from the Linux endpoint, with the ``whoami`` output in ``process.io.text``.

Wazuh must analyze the command output to generate findings on the Wazuh dashboard. Perform the steps below to create a detection rule to analyze the event received from the monitored Linux endpoint.

#. Navigate to **Ruleset management** > **Overview** and perform the following to create an integration:

   -  Select the :ref:`space <data_analysis_space>` **Draft**

   -  Under **Integrations**, click **Actions** > **Create** and fill in the required fields and click **Create integration**:

      -  **Title**: command-integration
      -  **Category**: System Activity
      -  **Author**: Security team

   .. thumbnail:: /images/manual/command-monitoring/creating-integration-actions.png
      :title: Creating an integration from the Actions menu
      :alt: Creating an integration from the Actions menu
      :align: center
      :width: 80%

   .. thumbnail:: /images/manual/command-monitoring/creating-integration.png
      :title: Creating an integration
      :alt: Creating an integration
      :align: center
      :width: 80%

#. Navigate to **Ruleset management** > **Detection** > **Rules** and perform the following to create a detection rule.

   -  Select the space **Draft**
   -  Click **Actions** > **Create**, select the **YAML Editor**, choose the integration ``command-integration``, paste the detection rule shown below, and click **Create rule**:

      .. code-block:: yaml

         id: 047c0a8a-806e-4ce4-991d-9ba9bea5c730
         logsource:
           product: command-integration
         tags: []
         falsepositives: []
         level: informational
         status: experimental
         enabled: true
         detection:
           condition: Selection_1
           Selection_1:
             process.name|re:
               - whoami
         metadata:
           title: Wazuh CM - The currently logged in user is {{process.io.text}}
           author: Security team
           description: Detects the system user currently logged in
           references:
             - ''
           documentation: ''
           supports:
             - ''
           modified: '2026-07-16T10:33:14Z'
         mitre:
           technique:
             id:
               - T1033
             name:
               - System Owner/User Discovery

   .. thumbnail:: /images/manual/command-monitoring/create-rule.png
      :title: Creating a detection rule
      :alt: Creating a detection rule
      :align: center
      :width: 80%

#. Navigate to **Ruleset management** > **Overview**, select the space **Draft**, and click **Space actions** > **Promote** to promote the detection rule to the ``Test`` space.

   .. thumbnail:: /images/manual/command-monitoring/promote-rule-draft.png
      :title: Promoting the detection rule to Test
      :alt: Promoting the detection rule to Test
      :align: center
      :width: 80%

#. On the **Promote** page, click **Promote**. In the confirmation dialog, type ``promote`` and click **Promote**.

   .. thumbnail:: /images/manual/command-monitoring/promote-rule-confirm.png
      :title: Confirming the promotion
      :alt: Confirming the promotion
      :align: center
      :width: 80%

#. Navigate to **Ruleset management** > **Overview**, select the space **Test**, and click **Space actions** > **Promote** to promote the detection rule to the ``Custom`` space. On the **Promote** page, click **Promote**. In the confirmation dialog, type ``promote`` and click **Promote**.

   .. thumbnail:: /images/manual/command-monitoring/promote-rule-test.png
      :title: Promoting the detection rule to Custom
      :alt: Promoting the detection rule to Custom
      :align: center
      :width: 80%

#. Navigate to **Ruleset management** > **Detection** > **Detectors** to create a detector that applies the detection rule and generates findings.

   -  Click **Create detector**, fill the required fields, and click **Create detector**:

      -  **Name**: wazuh-command-detector
      -  **Select indexes/aliases**: wazuh-events-v5-system-activity (this must match the integration category you configured earlier, ``System Activity``)
      -  **Space**: Custom
      -  **Integration**: command-integration
      -  **Run every**: 2 minutes

   .. thumbnail:: /images/manual/command-monitoring/create-detector.png
      :title: Creating a detector
      :alt: Creating a detector
      :align: center
      :width: 80%

#. Navigate to **Threat intelligence** > **Threat Hunting**, then select the **Findings** tab to view the generated finding. Its title is ``Wazuh CM - The currently logged in user is root``. Allow up to 4 minutes: the 2-minute command interval plus the 2-minute detector schedule.

   .. thumbnail:: /images/manual/command-monitoring/wazuh-dashboard.png
      :title: Generated finding
      :alt: Generated finding
      :align: center
      :width: 80%

Click the **Inspect document details** button at the far left of the finding to view the details. You can see details including the executed command, its output, and more.

.. thumbnail:: /images/manual/command-monitoring/wazuh-dashboard-details.png
   :title: Finding details
   :alt: Finding details
   :align: center
   :width: 80%

In the finding details, ``process.command_line`` shows the command, ``process.io.text`` shows its output, and ``tags`` shows the configured tag.
