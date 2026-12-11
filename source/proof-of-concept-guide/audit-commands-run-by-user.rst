.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: Learn how to record the commands that users run with auditd and detect suspicious network tools with custom Wazuh rules in the Proof of Concept guide.

Monitoring execution of malicious commands
==========================================

The Linux Audit system (auditd) records system calls on an endpoint, including every program that a user starts. Each record keeps the user who logged in, also when that user runs a command with ``sudo`` or after switching to the root user. Threat actors run network tools such as netcat and tcpdump to scan networks, move data, or capture traffic. This use case detects when a user runs one of these tools, so you can investigate the command as possibly malicious.

In this use case, you configure auditd on the Ubuntu endpoint to record every command that users run. The standard auditd integration decodes the audit records. Then you create a custom rule that generates a finding when a user runs a program from a list of suspicious programs.

How it works
------------

Detection runs on the events that the standard auditd integration already decodes. You add a custom integration, a rule, and a detector, but no decoders. The following steps describe the flow.

-  An audit rule with the ``audit-wazuh-c`` key records every program that a logged-in user starts.
-  The Wazuh agent reads ``/var/log/audit/audit.log`` and forwards the records to the Wazuh manager.
-  The ``decoder/auditd-syscall/0`` decoder of the standard auditd integration normalizes the records. It sets ``rule.name`` to the audit key, ``process.name`` and ``process.command_line`` to the program and its command line, and ``user.name`` to the user who logged in. With ``sudo``, ``user.effective.name`` is ``root``.
-  The ``audit_commands_detector`` detector runs your custom rule. The rule generates a finding when the program is in its list.

Endpoints
---------

This use case needs one monitored Ubuntu endpoint with the Wazuh agent installed.

+--------------+-----------------------------------------------------------------------------------------------+
| Endpoint     | Role                                                                                          |
+==============+===============================================================================================+
| Ubuntu 24.04 | auditd records the commands that users run. You run the suspicious programs on this endpoint. |
+--------------+-----------------------------------------------------------------------------------------------+

Configuration
-------------

Configure auditd and the Wazuh agent on the Ubuntu endpoint, then create the detection content in the Wazuh dashboard.

.. _poc_audit_commands_run_by_user_ubuntu_endpoint:

Ubuntu endpoint
^^^^^^^^^^^^^^^

#. Install auditd:

   .. code-block:: console

      $ sudo apt update
      $ sudo apt install -y auditd

#. Create the ``/etc/audit/rules.d/wazuh-commands.rules`` file with the following content. The rules record every program that a logged-in user starts, on 64-bit and 32-bit system calls. The ``auid>=1000`` and ``auid!=unset`` filters skip system services:

   .. code-block:: none

      -a always,exit -F arch=b64 -S execve -F auid>=1000 -F auid!=unset -k audit-wazuh-c
      -a always,exit -F arch=b32 -S execve -F auid>=1000 -F auid!=unset -k audit-wazuh-c

#. Load the rules and check that auditd uses them:

   .. code-block:: console

      $ sudo augenrules --load
      $ sudo auditctl -l | grep audit-wazuh-c

   The output shows the two rules.

#. Add the following configuration inside the ``<ossec_config>`` block of ``/var/ossec/etc/ossec.conf`` to collect the audit log:

   .. code-block:: xml

      <localfile>
        <log_format>audit</log_format>
        <location>/var/log/audit/audit.log</location>
      </localfile>

#. Restart the Wazuh agent to apply the changes:

   .. code-block:: console

      $ sudo systemctl restart wazuh-agent

Wazuh dashboard
^^^^^^^^^^^^^^^

You create a custom integration and a rule in the Draft space, and promote them to the Custom space. Then you create the detector that runs the rule. The integration has no decoders, because the standard auditd integration decodes the audit records. See :doc:`Spaces </user-manual/data-analysis/space>`.

Create the integration
~~~~~~~~~~~~~~~~~~~~~~

The custom integration groups your rule and gives its detector a name to select.

#. Go to **Ruleset management** > **Overview** and select the **Draft** space.

#. In the integrations table, click **Actions** and select **Create**.

   .. thumbnail:: /images/poc/audit-commands-create-integration-menu.png
      :title: Create option in the integrations table
      :alt: Ruleset management Overview with the Actions menu open and the Create option highlighted
      :align: center
      :width: 80%

#. Enter ``audit_commands`` as the **Title**, select **System Activity** as the **Category**, and enter your name as the **Author**.

   .. thumbnail:: /images/poc/audit-commands-create-integration-form.png
      :title: Create the audit_commands integration
      :alt: Create integration form with the audit_commands title, the System Activity category and the author filled in
      :align: center
      :width: 80%

#. Click **Create integration**.

Create the rule
~~~~~~~~~~~~~~~

The rule matches the commands that the ``audit-wazuh-c`` audit rule records when the program is in your list of suspicious programs.

#. Go to **Ruleset management** > **Rules**, select the **Draft** space, and select **Actions** > **Create**.

#. Switch to the YAML Editor, select the ``audit_commands`` integration, enter the following rule, and click **Create rule**:

   .. code-block:: yaml

      logsource:
        product: audit_commands
      tags: []
      falsepositives:
        - Administrators who use these programs to troubleshoot the network
      level: high
      status: experimental
      enabled: true
      detection:
        condition: selection
        selection:
          wazuh.integration.name: auditd
          rule.name: audit-wazuh-c
          event.action: started
          process.name:
            - nc
            - ncat
            - tcpdump
      metadata:
        title: Suspicious program run by {{user.name}} - {{process.command_line}}
        author: Custom
        description: >-
          Detects a program from a list of suspicious programs that a user runs.
          The audit-wazuh-c audit rule records the commands, and user.name holds
          the user who logged in, also when the command runs with sudo.
        references:
          - ''
        documentation: ''
        supports:
          - ''

   .. thumbnail:: /images/poc/audit-commands-create-rule.png
      :title: Create the audit_commands rule
      :alt: Create rule page in the YAML editor with the audit_commands integration selected and the rule entered
      :align: center
      :width: 80%

The ``logsource.product`` value must equal the integration title, ``audit_commands``. To watch more programs, add their names as more items of the ``process.name`` list.

.. _poc_audit_commands_run_by_user_promote_the_content:

Promote the content
~~~~~~~~~~~~~~~~~~~

Detectors run your rules only from the Custom space, so you promote the content twice.

#. Go to **Ruleset management** > **Overview**, select the **Draft** space, and select **Space actions** > **Promote**.

   .. thumbnail:: /images/poc/audit-commands-promote-draft.png
      :title: Promote option in the Draft space
      :alt: Overview of the Draft space with the Space actions menu open and the Promote option highlighted
      :align: center
      :width: 80%

#. Click **Promote**, type ``promote`` in the confirmation dialog box, and click **Promote** to move the content to the Test space.

   .. thumbnail:: /images/poc/audit-commands-promote-draft-page.png
      :title: Promote page of the Draft space
      :alt: Promote page listing the audit_commands integration and the rule to promote from the Draft space to the Test space
      :align: center
      :width: 80%

   .. thumbnail:: /images/poc/audit-commands-promote-draft-dialog.png
      :title: Promote to the Test space
      :alt: Promote to test space dialog box with promote typed in the confirmation field
      :align: center
      :width: 80%

#. Select the **Test** space, select **Space actions** > **Promote**, and confirm the promotion to move the content to the Custom space.

   .. thumbnail:: /images/poc/audit-commands-promote-test.png
      :title: Promote option in the Test space
      :alt: Overview of the Test space with the Space actions menu open and the Promote option highlighted
      :align: center
      :width: 80%

   .. thumbnail:: /images/poc/audit-commands-promote-test-page.png
      :title: Promote page of the Test space
      :alt: Promote page listing the audit_commands integration and the rule to promote from the Test space to the Custom space
      :align: center
      :width: 80%

   .. thumbnail:: /images/poc/audit-commands-promote-test-dialog.png
      :title: Promote to the Custom space
      :alt: Promote to custom space dialog box with promote typed in the confirmation field
      :align: center
      :width: 80%

Wait about 2 minutes for the changes to apply to events.

.. _poc_audit_commands_run_by_user_create_the_detector:

Create the detector
~~~~~~~~~~~~~~~~~~~

The detector runs your rule on the audit events and creates the findings.

#. Go to **Ruleset management** > **Detectors** and click **Create detector**.

#. Enter ``audit_commands_detector`` as the **Name** and select ``wazuh-events-v5-system-activity`` from the **Select indexes/aliases** drop-down list, in the **Data source** section.

#. In the **Rules** section, change the space to **Custom** and select ``audit_commands`` from the **Integration** drop-down list.

   .. thumbnail:: /images/poc/audit-commands-create-detector.png
      :title: Create the audit_commands_detector detector
      :alt: Create detector form with the audit_commands_detector name, the wazuh-events-v5-system-activity index, the Custom space and the audit_commands integration
      :align: center
      :width: 80%

#. Click **Create detector**.

Verify data ingestion
---------------------

Check that the audit records reach Wazuh before you run the test.

#. On the Ubuntu endpoint, run any command as a regular user, for example ``ls``.

#. In the Wazuh dashboard, go to **Explore** > **Discover**, select the ``wazuh-events-v5*`` index pattern, and search for ``rule.name: "audit-wazuh-c"`` in the last 15 minutes. You see the events for the commands you ran, with ``wazuh.integration.name`` set to ``auditd``.

.. _poc_audit_commands_run_by_user_attack_emulation:

Attack emulation
----------------

Run these commands on the Ubuntu endpoint as a regular user. The first command scans the local SSH port with netcat. The second captures five packets with tcpdump, with root privileges through ``sudo``:

.. code-block:: console

   $ nc -zv 127.0.0.1 22
   $ sudo tcpdump -c 5 -i any

View the findings
-----------------

You see the findings ``Suspicious program run by <USER_NAME> - nc -zv 127.0.0.1 22`` and ``Suspicious program run by <USER_NAME> - tcpdump -c 5 -i any``, where ``<USER_NAME>`` is the user you logged in as.

#. In the Wazuh dashboard, go to **Threat intelligence** > **Threat Hunting** and click the **Findings** tab.

#. Enter ``rule.name: "audit-wazuh-c" and wazuh.rule.level: high`` in the search bar and click **Update**.

   .. thumbnail:: /images/poc/audit-commands-findings.png
      :title: Findings of suspicious programs
      :alt: Findings tab listing the findings for the tcpdump and nc commands run on the Ubuntu endpoint
      :align: center
      :width: 80%

#. Expand the tcpdump finding. ``user.name`` holds the user who logged in, and ``user.effective.name`` is ``root``, because the command ran with ``sudo``.

   .. thumbnail:: /images/poc/audit-commands-finding-details.png
      :title: Details of the tcpdump finding
      :alt: Document details of the tcpdump finding with the user.name and user.effective.name fields highlighted
      :align: center
      :width: 80%

The same commands also generate standard findings from the auditd integration, such as ``Netcat executed - nc`` and ``Sudo command executed``.

Troubleshooting
---------------

Run these checks when the expected findings don't appear.

+---------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| What to check                         | How to check it                                                                                                                                                                                                                            | If it fails                                                                                                                                                                                                                                                                                                                              |
+=======================================+============================================================================================================================================================================================================================================+==========================================================================================================================================================================================================================================================================================================================================+
| The audit rules are loaded            | On the Ubuntu endpoint, run ``sudo auditctl -l | grep audit-wazuh-c``. The output shows the two ``audit-wazuh-c`` rules.                                                                                                                   | Check the content of ``/etc/audit/rules.d/wazuh-commands.rules`` from step 2 of :ref:`Ubuntu endpoint <poc_audit_commands_run_by_user_ubuntu_endpoint>`, then run ``sudo augenrules --load``.                                                                                                                                            |
+---------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| auditd records the commands           | On the Ubuntu endpoint, run ``sudo ausearch -k audit-wazuh-c -i``. The output lists the ``nc`` and ``tcpdump`` commands.                                                                                                                   | Run the :ref:`Attack emulation <poc_audit_commands_run_by_user_attack_emulation>` commands again as a regular user. The ``auid>=1000`` filter skips commands from system services.                                                                                                                                                       |
+---------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| Events reach Wazuh                    | In the Wazuh dashboard, go to **Explore** > **Discover**, select the ``wazuh-events-v5*`` index pattern, and search for ``rule.name: "audit-wazuh-c"``. Events for the commands appear, with ``wazuh.integration.name`` set to ``auditd``. | Add the ``<localfile>`` block for ``/var/log/audit/audit.log`` from step 4 of :ref:`Ubuntu endpoint <poc_audit_commands_run_by_user_ubuntu_endpoint>`, then restart the Wazuh agent with ``sudo systemctl restart wazuh-agent``.                                                                                                         |
+---------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| The ``auditd`` integration is enabled | In the Wazuh dashboard, go to **Ruleset management** > **Overview** and select the **Standard** space. ``auditd`` shows as enabled.                                                                                                        | Select it, click **Actions**, and select **Enable**. Then run the attack again. While it's off, Wazuh drops the events without any message.                                                                                                                                                                                              |
+---------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| The rule is in the Custom space       | In the Wazuh dashboard, go to **Ruleset management** > **Rules** and select the **Custom** space. The ``Suspicious program run by`` rule of the ``audit_commands`` integration is listed.                                                  | Redo :ref:`Promote the content <poc_audit_commands_run_by_user_promote_the_content>` to move the content from Draft to Test and then to Custom, and wait about 2 minutes. Check that ``logsource.product`` in the rule is ``audit_commands``.                                                                                            |
+---------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| The detector is active                | In the Wazuh dashboard, go to **Ruleset management** > **Detectors**. ``audit_commands_detector`` shows as active.                                                                                                                         | If it isn't active, select it, click **Actions**, and select **Start detector**. If it's missing, redo :ref:`Create the detector <poc_audit_commands_run_by_user_create_the_detector>` with the ``wazuh-events-v5-system-activity`` data source and the ``audit_commands`` integration from the Custom space, then run the attack again. |
+---------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+

Clean up
--------

Restore your lab snapshot, or complete these steps.

#. On the Ubuntu endpoint, delete the audit rules and load the remaining rules:

   .. code-block:: console

      $ sudo rm /etc/audit/rules.d/wazuh-commands.rules
      $ sudo augenrules --load

#. Remove the ``<localfile>`` block you added to ``/var/ossec/etc/ossec.conf`` and restart the Wazuh agent.

#. To stop the detection, delete ``audit_commands_detector`` in **Ruleset management** > **Detectors**.

#. In **Ruleset management**, select the **Draft** space, delete the rule and the ``audit_commands`` integration you created, and promote the **Draft** space to the **Test** space and the **Test** space to the **Custom** space.
