.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: Learn how to run a periodic search for SUID and SGID files and detect a SUID shell copy with Wazuh. Try this use case in the Wazuh Proof of Concept guide.

Detecting SUID backdoors
========================

A threat actor with root access can copy a shell to a world-writable directory and set its set user ID (SUID) bit. Any local user who runs the copy then gets a root shell. With the ``command`` log format, Logcollector runs a command at a fixed interval, and Wazuh analyzes each output line like a log line.

In this use case, you configure the Wazuh agent on the Ubuntu endpoint to search user-writable directories for SUID and set group ID (SGID) files. A custom decoder and rule generate a finding for each file. Then you plant a SUID copy of ``bash`` in ``/tmp``.

How it works
------------

The detection runs in the following order.

#. The Wazuh agent runs a ``find`` command every 60 seconds and sends each output line to the Wazuh manager with the ``suid-sgid-scan`` alias.

#. A custom decoder parses the permissions, owner, and path of each file from the output line.

#. The ``suid_monitoring_detector`` detector runs a custom rule that generates a finding for each SUID or SGID file.

Endpoints
---------

This use case needs one monitored Ubuntu endpoint with the Wazuh agent installed.

+--------------+----------------------------------------------------------------------------------------------+
| Endpoint     | Role                                                                                         |
+==============+==============================================================================================+
| Ubuntu 24.04 | The Wazuh agent searches for SUID and SGID files. You plant the SUID shell on this endpoint. |
+--------------+----------------------------------------------------------------------------------------------+

Configuration
-------------

Configure the command on the Ubuntu endpoint. Then create the detection content in the Wazuh dashboard.

.. _poc_suid_backdoors_ubuntu_endpoint:

Ubuntu endpoint
^^^^^^^^^^^^^^^

The Wazuh agent runs the command from its local configuration file. Commands from a centralized ``agent.conf`` file need the ``logcollector.remote_commands`` internal option, but the local ``ossec.conf`` file doesn't.

#. Run the search command once to see its output format:

   .. code-block:: console

      $ sudo find /tmp /var/tmp /dev/shm /home -type f -perm /6000 -printf '%m %u %p\n'

   On a clean endpoint, the output is empty. Each line that it prints shows the octal permissions, the owner, and the path of a file.

#. Add the following configuration inside the ``<ossec_config>`` block of ``/var/ossec/etc/ossec.conf``:

   .. code-block:: xml

      <localfile>
        <log_format>command</log_format>
        <command>find /tmp /var/tmp /dev/shm /home -type f -perm /6000 -printf '%m %u %p\n'</command>
        <alias>suid-sgid-scan</alias>
        <frequency>60</frequency>
      </localfile>

   Where:

   -  ``<log_format>``: ``command`` sends each output line as a separate event.
   -  ``<command>``: The command to run. ``-perm /6000`` matches files with the SUID bit, the SGID bit, or both.
   -  ``<alias>``: The name that replaces the command in the ``wazuh: output: 'suid-sgid-scan':`` header of each event and in the event location.
   -  ``<frequency>``: The minimum time between two runs, in seconds. For production, use a longer interval such as ``3600`` (one hour).

#. Restart the Wazuh agent to apply the changes:

   .. code-block:: console

      $ sudo systemctl restart wazuh-agent

Wazuh dashboard
^^^^^^^^^^^^^^^

You create a custom integration, two decoders, and a rule in the Draft space and promote them to the Custom space. Then you create the detector that runs the rule. See :doc:`Spaces </user-manual/data-analysis/space>`.

Create the integration
~~~~~~~~~~~~~~~~~~~~~~

The custom integration groups your decoders and rule and gives the detector a name to select.

#. Go to **Ruleset management** > **Overview** and select the Draft space.

#. In the integrations table, click **Actions** and select **Create**.

#. Enter ``suid_monitoring`` as the **Title**, select **System Activity** as the **Category**, and enter your name as the **Author**.

#. Click **Create integration**.

.. _poc_suid_backdoors_create_the_decoders:

Create the decoders
~~~~~~~~~~~~~~~~~~~

The first decoder is a copy of the Wazuh message root decoder, ``decoder/core-wazuh-message/0``. Its check lets only events with the ``suid-sgid-scan`` location enter the ``suid_monitoring`` integration. The second decoder parses the output line.

.. note::

   If the Draft space already has a ``decoder/core-wazuh-message/0`` decoder from another use case, skip step 2. A second decoder with this name makes the promotion fail with ``Resource with name 'decoder/core-wazuh-message/0' and type 'decoder' already exists``. Instead, edit the existing decoder. If its check is a single ``regex_match``, add ``|^suid-sgid-scan$`` to the regular expression of its ``check``. For example, with this use case and the LLM enrichment use case, the check is ``regex_match($wazuh.protocol.location, 'llm-enrichment[.]log$|^suid-sgid-scan$')``. If the check already combines conditions with AND or OR, as in the :doc:`Detecting listening port changes <detect-listening-port-changes>` use case, put it in parentheses and add ``regex_match($wazuh.protocol.location, '^suid-sgid-scan$') OR`` in front of it.

#. Go to **Ruleset management** > **Decoders**, select the Draft space, and select **Actions** > **Create**.

#. Switch to the YAML editor, select the ``suid_monitoring`` integration, enter the following decoder, and click **Create decoder**:

   .. code-block:: yaml

      name: "decoder/core-wazuh-message/0"
      metadata:
        author: "Wazuh, Inc."
        date: "2026-06-10T19:32:11Z"
        description: "Base decoder to process Wazuh message format, parses location part\
          \ and enriches the events that comes from a Wazuh agent with the host information."
        documentation: ""
        modified: "2026-06-10T19:32:11Z"
        references:
        - "https://documentation.wazuh.com/"
        supports: []
        title: "Wazuh message decoder"
      check: "regex_match($wazuh.protocol.location, '^suid-sgid-scan$')"
      normalize:
      - map:
        - _tmp_json: "parse_json($event.original)"
      enabled: true

#. Select **Actions** > **Create** again, and create the following decoder the same way, in the ``suid_monitoring`` integration:

   .. code-block:: yaml

      name: "decoder/suid-sgid-scan/0"
      metadata:
        author: "Custom"
        date: "2026-12-02T00:00:00Z"
        description: "Decoder for the output of the SUID and SGID file search command."
        documentation: ""
        modified: "2026-12-02T00:00:00Z"
        references:
        - ""
        supports: []
        title: "SUID and SGID file search decoder"
      parents:
      - "decoder/core-wazuh-message/0"
      parse|event.original:
      - "wazuh: output: 'suid-sgid-scan': <file.mode> <file.owner> <file.path>"
      normalize:
      - map:
        - event.category: "array_append(file)"
        - event.type: "array_append(info)"
        - event.action: "suid-sgid-file-found"
        - event.dataset: "suid-sgid-scan"
        - event.kind: "event"
      enabled: true

Create the rule
~~~~~~~~~~~~~~~

The rule generates a finding for each SUID or SGID file that the command reports.

#. Go to **Ruleset management** > **Rules**, select the Draft space, and select **Actions** > **Create**.

#. Switch to the YAML editor, select the ``suid_monitoring`` integration, enter the following rule, and click **Create rule**:

   .. code-block:: yaml

      logsource:
        product: suid_monitoring
      tags:
        - attack.privilege-escalation
        - attack.t1548.001
      falsepositives:
        - Software that installs SUID programs in a home directory
      level: high
      status: experimental
      enabled: true
      detection:
        condition: selection
        selection:
          event.dataset:
            - suid-sgid-scan
      mitre:
        tactic:
          id:
            - TA0004
          name:
            - Privilege Escalation
        technique:
          id:
            - T1548
          name:
            - Abuse Elevation Control Mechanism
        subtechnique:
          id:
            - T1548.001
          name:
            - "Abuse Elevation Control Mechanism: Setuid and Setgid"
      metadata:
        title: SUID or SGID file in a user-writable directory - {{file.path}}
        author: Custom
        description: >-
          Detects a file with the SUID or SGID bit in /tmp, /var/tmp, /dev/shm, or
          /home. A threat actor can use such a file to get root privileges again.
        references:
          - https://attack.mitre.org/techniques/T1548/001/
        documentation: ''
        supports:
          - ''

.. _poc_suid_backdoors_set_the_root_decoder_and_promote_the_content:

Set the root decoder and promote the content
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Detectors run your rules only from the Custom space, so you promote the content twice.

#. Go to **Ruleset management** > **Overview**, select the Draft space, and select **Space actions** > **Edit**.

#. Check that **Status** is **Enabled**, select ``decoder/core-wazuh-message/0`` in the **Root decoder** field, and click **Save**.

#. Select **Space actions** > **Promote**, click **Promote**, type ``promote`` in the confirmation dialog box, and click **Promote** to move the content to the Test space.

#. Select the Test space, select **Space actions** > **Promote**, and confirm the promotion to move the content to the Custom space.

#. Wait a few minutes for the changes to apply to events.

.. _poc_suid_backdoors_create_the_detector:

Create the detector
~~~~~~~~~~~~~~~~~~~

The detector runs your rule on the command events and creates the findings.

#. Go to **Ruleset management** > **Detectors** and click **Create detector**.

#. Enter ``suid_monitoring_detector`` as the **Name** and select ``wazuh-events-v5-system-activity`` from the **Select indexes/aliases** drop-down list, in the **Data source** section.

#. In the **Rules** section, change the space to Custom and select ``suid_monitoring`` from the **Integration** drop-down list.

#. Click **Create detector**.

.. _poc_suid_backdoors_attack_emulation:

Attack emulation
----------------

Plant a SUID copy of ``bash`` in ``/tmp``, as a threat actor does to keep root access. Run these steps on the Ubuntu endpoint.

#. Copy ``bash`` to ``/tmp`` and set its SUID bit:

   .. code-block:: console

      $ sudo cp /bin/bash /tmp/.poc-bash
      $ sudo chmod u+s /tmp/.poc-bash

#. Check that the copy has the SUID bit:

   .. code-block:: console

      $ ls -l /tmp/.poc-bash

The permissions start with ``-rwsr-xr-x``, and the owner is ``root``.

The Wazuh agent reports the file at its next run of the command, about 60 seconds after the previous run.

View the findings
-----------------

You see the finding ``SUID or SGID file in a user-writable directory - /tmp/.poc-bash`` a few minutes after you plant the file. Wazuh generates the finding again at each run of the command, until you remove the file.

#. In the Wazuh dashboard, go to **Threat intelligence** > **Threat Hunting** and click the **Findings** tab.

#. Enter ``event.dataset: suid-sgid-scan`` in the search bar and click **Update**.

#. Expand the finding and check ``file.mode`` and ``file.owner``.

A mode of ``4755`` and the owner ``root`` mean that the file runs as root for any user.

.. thumbnail:: /images/poc/suid-backdoors-finding-details.png
   :title: Details of the SUID finding
   :alt: Document details of the SUID finding with the file.mode and file.owner fields highlighted
   :align: center
   :width: 80%

To respond to this finding on a real endpoint, check how the file got there and who ran it. Then remove the file and look for other persistence, such as new accounts, SSH keys, and cron jobs.

Troubleshooting
---------------

Run these checks when the expected finding doesn't appear.

+------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| What to check                      | How to check it                                                                                                                                                                                                                                      | If it fails                                                                                                                                                                                                                                                                                                                              |
+====================================+======================================================================================================================================================================================================================================================+==========================================================================================================================================================================================================================================================================================================================================+
| The command finds the file         | On the Ubuntu endpoint, run ``sudo find /tmp /var/tmp /dev/shm /home -type f -perm /6000 -printf '%m %u %p\n'``. The output includes ``4755 root /tmp/.poc-bash``.                                                                                   | Run the two commands of step 1 of :ref:`Attack emulation <poc_suid_backdoors_attack_emulation>` again. Then run ``ls -l /tmp/.poc-bash`` and check that the permissions start with ``-rwsr-xr-x``.                                                                                                                                       |
+------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| Events reach Wazuh                 | In the Wazuh dashboard, go to **Explore** > **Discover**, select the ``wazuh-events-v5*`` index pattern, and search for ``wazuh.protocol.location: suid-sgid-scan``. Events from the Ubuntu endpoint appear.                                         | Check that ``/var/ossec/etc/ossec.conf`` on the Ubuntu endpoint has the ``<localfile>`` block from step 2 of :ref:`Ubuntu endpoint <poc_suid_backdoors_ubuntu_endpoint>`, then run ``sudo systemctl restart wazuh-agent``. The command runs every 60 seconds.                                                                            |
+------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| The assets are in the Custom space | In the Wazuh dashboard, go to **Ruleset management** > **Decoders** and **Ruleset management** > **Rules** and select the **Custom** space. ``decoder/suid-sgid-scan/0`` and the ``SUID or SGID file in a user-writable directory`` rule are listed. | Redo :ref:`Set the root decoder and promote the content <poc_suid_backdoors_set_the_root_decoder_and_promote_the_content>`. If the promotion fails with ``Resource with name 'decoder/core-wazuh-message/0' and type 'decoder' already exists``, follow the note in :ref:`Create the decoders <poc_suid_backdoors_create_the_decoders>`. |
+------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| The detector is active             | In the Wazuh dashboard, go to **Ruleset management** > **Detectors**. ``suid_monitoring_detector`` shows as active.                                                                                                                                  | If it isn't active, select it, click **Actions**, and select **Start detector**. If it's missing, create it as in :ref:`Create the detector <poc_suid_backdoors_create_the_detector>`.                                                                                                                                                   |
+------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+

Clean up
--------

Restore your lab snapshot, or complete these steps.

#. On the Ubuntu endpoint, remove the SUID copy of ``bash``:

   .. code-block:: console

      $ sudo rm -f /tmp/.poc-bash

#. Remove the ``<localfile>`` block you added to ``/var/ossec/etc/ossec.conf`` and restart the Wazuh agent.

#. Go to **Ruleset management** > **Detectors** and delete ``suid_monitoring_detector``.

#. In the Draft space, delete the ``suid_monitoring`` rule from **Ruleset management** > **Rules** and ``decoder/suid-sgid-scan/0`` from **Ruleset management** > **Decoders**.

#. If no other use case uses ``decoder/core-wazuh-message/0``, clear the **Root decoder** field in **Space actions** > **Edit**, click **Save anyway** in the **Space still has normalization resources** dialog box, and then delete the decoder.

   The Draft space doesn't let you delete its root decoder. If another use case uses the decoder, edit its ``check`` and remove only the ``^suid-sgid-scan$`` alternative and its ``|`` separator. In a combined check, remove the ``regex_match`` condition for ``suid-sgid-scan`` and its OR operator.

#. Delete the ``suid_monitoring`` integration, unless it still holds the shared ``decoder/core-wazuh-message/0`` decoder.

   An integration that still has decoders, rules, or key-value databases (KVDBs) can't be deleted.

#. Promote the Draft space to the Test space, and the Test space to the Custom space.
