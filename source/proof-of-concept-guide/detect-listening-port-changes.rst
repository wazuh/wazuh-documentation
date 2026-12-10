.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: Learn how to detect unapproved listening ports with Wazuh, using a KVDB of approved ports, and how to track closed ports in the Wazuh PoC guide.

Detecting listening port changes
================================

The Wazuh agent keeps an :doc:`inventory </user-manual/capabilities/system-inventory/index>` of the software, processes, ports, users, and services on each endpoint. Wazuh compares each inventory scan with the previous one and records an event when a port opens or closes. A threat actor who opens a bind shell or starts a backdoor service opens a new listening port. You decide which ports are expected on your endpoints and list them in a key-value database (KVDB).

In this use case, you open a listening TCP port on the Ubuntu endpoint. Wazuh generates a finding because the port isn't in the KVDB of approved ports. Then you close the port, and Wazuh generates a second finding.

How it works
------------

#. The inventory scan of the Wazuh agent reports each port that opens or closes on the endpoint.

#. A custom decoder reads the events of listening TCP ports and looks up each port number in the ``approved_ports`` KVDB. For an approved port, it sets ``service.name`` to the service that the KVDB names.

#. The ``port_monitoring_detector`` detector runs two custom rules. The first generates a high-severity finding when a port without a ``service.name`` opens. The second generates a low-severity finding when a listening port closes.

Endpoints
---------

This use case needs one monitored Ubuntu endpoint with the Wazuh agent installed.

+--------------+-------------------------------------------------------+
| Endpoint     | Role                                                  |
+==============+=======================================================+
| Ubuntu 24.04 | You open and close a listening port on this endpoint. |
+--------------+-------------------------------------------------------+

Configuration
-------------

.. _poc_listening_port_changes_ubuntu_endpoint:

Ubuntu endpoint
^^^^^^^^^^^^^^^

The Wazuh agent scans the inventory every hour by default. For this use case, scan every minute. Run these steps on the Ubuntu endpoint.

#. In ``/var/ossec/etc/ossec.conf``, set the ``<interval>`` option of the ``syscollector`` block to ``1m``:

   .. code-block:: xml
      :emphasize-lines: 3

      <wodle name="syscollector">
        <disabled>no</disabled>
        <interval>1m</interval>
        <scan_on_start>yes</scan_on_start>

#. Restart the Wazuh agent to apply the changes:

   .. code-block:: console

      $ sudo systemctl restart wazuh-agent

Wazuh dashboard
^^^^^^^^^^^^^^^

You create a custom integration, two decoders, a KVDB, and two rules in the Draft space and promote them to the Custom space. Then you create the detector that runs the rules. See :doc:`Spaces </user-manual/data-analysis/space>`.

Create the integration
~~~~~~~~~~~~~~~~~~~~~~

The custom integration groups your decoders, KVDB, and rules and gives the detector a name to select.

#. Go to **Ruleset management** > **Overview** and select the **Draft** space.

#. In the integrations table, click **Actions** and select **Create**.

#. Enter ``port_monitoring`` as the **Title**, select **System Activity** as the **Category**, and enter your name as the **Author**.

#. Click **Create integration**.

.. _poc_listening_port_changes_create_the_decoders:

Create the decoders
~~~~~~~~~~~~~~~~~~~

The first decoder is a copy of the Wazuh message root decoder, ``decoder/core-wazuh-message/0``. Its check lets only inventory events of listening ports enter the ``port_monitoring`` integration. Without this check, the Custom space indexes every other inventory event a second time. The second decoder maps the port, process, and action of each event and looks up the port number in the ``approved_ports`` KVDB.

.. note::

   If the Draft space already has a ``decoder/core-wazuh-message/0`` decoder from another use case, skip step 2. A second decoder with this name makes the promotion fail with ``Resource with name 'decoder/core-wazuh-message/0' and type 'decoder' already exists``. Instead, edit the existing decoder, and add ``OR`` and the check of step 2 in parentheses after its check. For example, with this use case and the SUID backdoor use case, the check is ``regex_match($wazuh.protocol.location, '^suid-sgid-scan$') OR (regex_match($wazuh.protocol.location, '^syscollector$') AND regex_match($event.original, 'dbsync_ports') AND regex_match($event.original, 'listening'))``.

#. Go to **Ruleset management** > **Decoders**, select the **Draft** space, and select **Actions** > **Create**.

#. Switch to the YAML editor, select the ``port_monitoring`` integration, enter the following decoder, and click **Create decoder**:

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
      check: "regex_match($wazuh.protocol.location, '^syscollector$') AND regex_match($event.original,\
        \ 'dbsync_ports') AND regex_match($event.original, 'listening')"
      normalize:
      - map:
        - _tmp_json: "parse_json($event.original)"
      enabled: true

#. Create the following decoder the same way, in the ``port_monitoring`` integration. Its ``service.name`` mapping looks up the port number in the ``approved_ports`` KVDB:

   .. code-block:: yaml

      name: "decoder/listening-port-change/0"
      metadata:
        author: "Custom"
        date: "2026-12-02T00:00:00Z"
        description: "Decoder for IT hygiene events of listening TCP ports that open or close. It looks up each port in the approved_ports KVDB."
        documentation: ""
        modified: "2026-12-02T00:00:00Z"
        references:
        - ""
        supports: []
        title: "Listening port change decoder"
      parents:
      - "decoder/core-wazuh-message/0"
      check:
      - _tmp_json.collector: "dbsync_ports"
      - _tmp_json.data.network.transport: "tcp"
      - _tmp_json.data.interface.state: "listening"
      normalize:
      - map:
        - event.kind: "event"
        - event.category: "array_append(network)"
        - event.dataset: "listening-port-change"
        - network.transport: "tcp"
        - source.port: "$_tmp_json.data.source.port"
        - process.name: "$_tmp_json.data.process.name"
        - process.pid: "$_tmp_json.data.process.pid"
        - _port: "to_string($_tmp_json.data.source.port)"
      - map:
        - service.name: "kvdb_lookup(approved_ports, $_port)"
      - check:
        - _tmp_json.data.event.type: "created"
        map:
        - event.action: "port-opened"
        - event.type: "array_append(start)"
      - check:
        - _tmp_json.data.event.type: "deleted"
        map:
        - event.action: "port-closed"
        - event.type: "array_append(end)"
      - map:
        - _tmp_json: "delete()"
        - _port: "delete()"
      enabled: true

Create the KVDB
~~~~~~~~~~~~~~~

#. Go to **Ruleset management** > **KVDBs**. In the **Draft** space, click **Actions** and select **Create**.

#. Fill in the following fields.

   +-------------+-----------------------------------------------------+
   | Field       | Value                                               |
   +=============+=====================================================+
   | Integration | ``port_monitoring``                                 |
   +-------------+-----------------------------------------------------+
   | Title       | ``approved_ports``                                  |
   +-------------+-----------------------------------------------------+
   | Author      | Custom                                              |
   +-------------+-----------------------------------------------------+
   | Description | Listening TCP ports approved on monitored endpoints |
   +-------------+-----------------------------------------------------+

#. Under **Content**, click **Add** and enter the following keys and values. Each key is a port number, and each value is the service that uses it. Add the other ports that your endpoints use.

   +---------+-----------+
   | Key     | Value     |
   +=========+===========+
   | ``22``  | ``ssh``   |
   +---------+-----------+
   | ``53``  | ``dns``   |
   +---------+-----------+
   | ``80``  | ``http``  |
   +---------+-----------+
   | ``443`` | ``https`` |
   +---------+-----------+

#. Click **Create KVDB**.

Create the rules
~~~~~~~~~~~~~~~~

#. Go to **Ruleset management** > **Rules**. Select the **Draft** space, then select **Actions** > **Create**.

#. Switch to the YAML editor, select the ``port_monitoring`` integration, enter the following rule, and click **Create rule**. It detects a listening port that opens without a ``service.name``, which means that the port isn't in the KVDB:

   .. code-block:: yaml

      logsource:
        product: port_monitoring
      tags:
        - attack.command-and-control
        - attack.t1571
      falsepositives:
        - A new service missing from the approved_ports KVDB
      level: high
      status: experimental
      enabled: true
      detection:
        condition: selection and not filter_approved
        selection:
          event.dataset: listening-port-change
          event.action: port-opened
        filter_approved:
          service.name: '*'
      mitre:
        tactic:
          id:
            - TA0011
          name:
            - Command and Control
        technique:
          id:
            - T1571
          name:
            - Non-Standard Port
      metadata:
        title: Unapproved listening port opened - {{source.port}} ({{process.name}})
        author: Custom
        description: >-
          Detects a new listening TCP port missing from the approved_ports KVDB.
        references:
          - https://attack.mitre.org/techniques/T1571/
        documentation: ''
        supports:
          - ''

#. Create the following rule the same way, in the ``port_monitoring`` integration. It detects a listening port that closes:

   .. code-block:: yaml

      logsource:
        product: port_monitoring
      tags: []
      falsepositives:
        - A service stopped for maintenance
      level: low
      status: experimental
      enabled: true
      detection:
        condition: selection
        selection:
          event.dataset: listening-port-change
          event.action: port-closed
      metadata:
        title: Listening port closed - {{source.port}} ({{process.name}})
        author: Custom
        description: >-
          Detects a listening TCP port that closes, for example when a service stops.
        references:
          - ''
        documentation: ''
        supports:
          - ''

.. _poc_listening_port_changes_set_the_root_decoder_and_promote_the_content:

Set the root decoder and promote the content
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

#. Go to **Ruleset management** > **Overview**, select the **Draft** space, and select **Space actions** > **Edit**. Check that **Status** is **Enabled**, select ``decoder/core-wazuh-message/0`` in the **Root decoder** field, and click **Save**.

#. Select **Space actions** > **Promote**. The **Promote** page lists the changes to promote. Click **Promote**, type ``promote`` in the confirmation dialog box, and click **Promote**. The promotion moves the assets from the Draft space to the Test space.

#. Select the **Test** space, select **Space actions** > **Promote**, and confirm the promotion to move the assets to the Custom space. Wait a few minutes for the changes to apply.

.. _poc_listening_port_changes_create_the_detector:

Create the detector
~~~~~~~~~~~~~~~~~~~

#. Go to **Ruleset management** > **Detectors** and click **Create detector**.

#. Enter ``port_monitoring_detector`` as the **Name** and select ``wazuh-events-v5-system-activity`` from the **Select indexes/aliases** drop-down list, in the **Data source** section.

#. In the **Rules** section, change the space to **Custom** and select ``port_monitoring`` from the **Integration** drop-down list.

#. Click **Create detector**.

Verify data ingestion
---------------------

On the Ubuntu endpoint, check that the inventory scans run every minute:

.. code-block:: console

   $ sudo grep syscollector /var/ossec/logs/ossec.log | tail -4

The output shows ``Starting evaluation.`` and ``Evaluation finished.`` lines one minute apart.

Attack emulation
----------------

Run these steps on the Ubuntu endpoint.

#. Open listening TCP port ``4444`` with netcat, the way a threat actor starts a bind shell:

   .. code-block:: console

      $ nohup nc -lk 4444 >/dev/null 2>&1 &

#. Check that netcat listens on the port:

   .. code-block:: console

      $ ss -ltnp | grep 4444

   The output shows ``0.0.0.0:4444`` and the ``nc`` process.

#. Wait up to six minutes for the inventory scan and the next synchronization to report the port. In the Wazuh dashboard, go to **Security operations** > **IT Hygiene** > **Network** > **Listeners**. Turn on **Advanced filters**, enter ``source.port: 4444`` in the search bar, and press **Enter**. You see the ``nc`` process listening on port ``4444`` of the Ubuntu endpoint.

   .. thumbnail:: /images/poc/listening-ports-inventory.png
      :title: Listening port in the IT Hygiene inventory
      :alt: IT Hygiene Network tab with the Listeners view showing the nc process listening on port 4444 of the Ubuntu endpoint
      :align: center
      :width: 80%

#. Stop netcat to close the port:

   .. code-block:: console

      $ pkill -f "nc -lk 4444"

View the findings
-----------------

You see the finding ``Unapproved listening port opened - 4444 (nc)``. About a minute after you stop netcat, you also see ``Listening port closed - 4444 (nc)``.

#. In the Wazuh dashboard, go to **Threat intelligence** > **Threat Hunting** and click the **Findings** tab.

#. Enter ``event.dataset: listening-port-change`` in the search bar and click **Update**.

   .. thumbnail:: /images/poc/listening-ports-findings.png
      :title: Findings for the opened and closed ports
      :alt: Findings tab listing the unapproved listening port opened and the listening port closed findings for the Ubuntu endpoint
      :align: center
      :width: 80%

The findings include ``source.port``, ``process.name``, and ``wazuh.agent.name``, which show the port, the process that opened it, and the endpoint. Ports in the ``approved_ports`` KVDB, such as ``443``, also generate the closed finding, and their events carry the ``service.name`` from the KVDB.

Troubleshooting
---------------

Run these checks when the expected findings don't appear.

+-------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| What to check                       | How to check it                                                                                                                                                                                                                                                                     | If it fails                                                                                                                                                                                                                                                                                                                                                                                                                    |
+=====================================+=====================================================================================================================================================================================================================================================================================+================================================================================================================================================================================================================================================================================================================================================================================================================================+
| Netcat listens on the port          | On the Ubuntu endpoint, run ``ss -ltnp | grep 4444``. The output shows ``0.0.0.0:4444`` and the ``nc`` process.                                                                                                                                                                     | Run ``nohup nc -lk 4444 >/dev/null 2>&1 &`` again.                                                                                                                                                                                                                                                                                                                                                                             |
+-------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| The inventory scans run             | On the Ubuntu endpoint, run ``sudo grep syscollector /var/ossec/logs/ossec.log | tail -4``. The output shows ``Starting evaluation.`` and ``Evaluation finished.`` lines one minute apart.                                                                                          | Set the ``<interval>`` option of the ``syscollector`` block to ``1m`` as shown in step 1 of :ref:`Ubuntu endpoint <poc_listening_port_changes_ubuntu_endpoint>`, then run ``sudo systemctl restart wazuh-agent``.                                                                                                                                                                                                              |
+-------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| The port reached the inventory      | In the Wazuh dashboard, go to **Security operations** > **IT Hygiene** > **Network** > **Listeners**, turn on **Advanced filters**, and search for ``source.port: 4444`` before you stop netcat. The ``nc`` process on the Ubuntu endpoint appears.                                 | Wait up to six minutes: the scan runs every minute, and the Wazuh agent synchronizes the inventory every five minutes. If you already stopped netcat, start it again with ``nohup nc -lk 4444 >/dev/null 2>&1 &``.                                                                                                                                                                                                             |
+-------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| The assets are in the Custom space  | In the Wazuh dashboard, go to **Ruleset management** > **Decoders**, **Ruleset management** > **KVDBs**, and **Ruleset management** > **Rules**, and select the **Custom** space. The two decoders, the ``approved_ports`` KVDB, and the two ``port_monitoring`` rules appear.      | Redo the steps in :ref:`Set the root decoder and promote the content <poc_listening_port_changes_set_the_root_decoder_and_promote_the_content>`, then wait a few minutes. If the promotion fails with ``Resource with name 'decoder/core-wazuh-message/0' and type 'decoder' already exists``, edit the existing decoder as the note in :ref:`Create the decoders <poc_listening_port_changes_create_the_decoders>` describes. |
+-------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| The root decoder lets the events in | In the Wazuh dashboard, go to **Ruleset management** > **Decoders**, select the **Custom** space, and select **View** in the actions menu of ``decoder/core-wazuh-message/0``. In the **YAML** tab, its check includes ``regex_match($wazuh.protocol.location, '^syscollector$')``. | In the **Draft** space, add the check from step 2 of :ref:`Create the decoders <poc_listening_port_changes_create_the_decoders>` to the decoder, select it as **Root decoder** in **Space actions** > **Edit**, and promote the content again.                                                                                                                                                                                 |
+-------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| The port isn't approved             | In the Wazuh dashboard, go to **Ruleset management** > **KVDBs** and open ``approved_ports``. It has no ``4444`` key.                                                                                                                                                               | In the **Draft** space, edit ``approved_ports``, click the trash icon next to the ``4444`` entry, and save. Then promote the content again.                                                                                                                                                                                                                                                                                    |
+-------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| The detector is active              | In the Wazuh dashboard, go to **Ruleset management** > **Detectors**. ``port_monitoring_detector`` shows as active.                                                                                                                                                                 | If it isn't active, select it, click **Actions**, and select **Start detector**. If it's missing, redo the steps in :ref:`Create the detector <poc_listening_port_changes_create_the_detector>`, with ``wazuh-events-v5-system-activity`` as the data source and the ``port_monitoring`` integration of the **Custom** space as the rules.                                                                                     |
+-------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+

Clean up
--------

Restore your lab snapshot, or complete these steps.

#. On the Ubuntu endpoint, in ``/var/ossec/etc/ossec.conf``, set the ``<interval>`` option of the ``syscollector`` block back to ``1h`` and restart the Wazuh agent.

#. Go to **Ruleset management** > **Detectors** and delete ``port_monitoring_detector``.

#. Go to **Ruleset management**, select the **Draft** space, and delete the two ``port_monitoring`` rules, the ``approved_ports`` KVDB, and the ``decoder/listening-port-change/0`` decoder.

#. If no other use case uses ``decoder/core-wazuh-message/0``, clear the **Root decoder** field in **Space actions** > **Edit**, click **Save anyway** in the **Space still has normalization resources** dialog box, and then delete the decoder.

   The Draft space doesn't let you delete its root decoder. If another use case uses the decoder, edit its check and remove only the ``OR`` and the port condition in parentheses.

#. Delete the ``port_monitoring`` integration, unless it still holds the shared ``decoder/core-wazuh-message/0`` decoder.

   An integration that still has decoders, rules, or KVDBs can't be deleted.

#. Promote the Draft space to the Test space, and the Test space to the Custom space.
