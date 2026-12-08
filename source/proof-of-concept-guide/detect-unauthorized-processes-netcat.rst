.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: This PoC shows how Wazuh detects if Netcat is running on a monitored host. Learn more about this in this section of the documentation.

Detecting unauthorized processes
================================

The command monitoring capability of the Wazuh agent runs a command on the endpoint at a set interval and forwards its output to the Wazuh manager. You can use it to check which processes run on an endpoint.

In this use case, you configure the Wazuh agent on the Ubuntu endpoint to list the running processes every 30 seconds. A standard rule of the wazuh-command-monitoring integration generates a finding when the list shows netcat listening for incoming connections. Threat actors use netcat listeners to receive data or to open a backdoor on an endpoint. You need no custom rules, decoders, or lists.

How it works
------------

The following steps describe the flow.

-  The command module of the Wazuh agent runs ``ps -e -o pid,uname,command`` every 30 seconds and forwards the output with the ``process-list`` tag.
-  The ``decoder/wazuh-command-monitoring/0`` decoder of the standard wazuh-command-monitoring integration normalizes the event. It sets ``tags`` to the tag of the command and ``process.io.text`` to the output lines.
-  The standard rule ``Netcat listener in a scheduled command output`` generates a finding when an output line shows ``nc``, ``ncat``, or ``netcat`` with a listen option, such as ``-l``, ``-lp``, ``-nlvp``, or ``--listen``.

Endpoints
---------

This use case needs one monitored Ubuntu endpoint with the Wazuh agent installed.

+--------------+----------------------------------------------------------------------------------------------+
| Endpoint     | Role                                                                                         |
+==============+==============================================================================================+
| Ubuntu 24.04 | The Wazuh agent lists the running processes. You start the netcat listener on this endpoint. |
+--------------+----------------------------------------------------------------------------------------------+

Configuration
-------------

Configure the command module on the Ubuntu endpoint.

#. Add the following configuration inside the ``<ossec_config>`` block of ``/var/ossec/etc/ossec.conf``. The command module lists the running processes every 30 seconds:

   .. code-block:: xml

      <wodle name="command">
        <disabled>no</disabled>
        <tag>process-list</tag>
        <command>ps -e -o pid,uname,command</command>
        <interval>30s</interval>
        <ignore_output>no</ignore_output>
        <run_on_start>yes</run_on_start>
        <timeout>10</timeout>
      </wodle>

#. Restart the Wazuh agent to apply the changes:

   .. code-block:: console

      $ sudo systemctl restart wazuh-agent

#. Check that the command module started:

   .. code-block:: console

      $ sudo grep "process-list" /var/ossec/logs/ossec.log

   The output includes ``Module command:process-list started``.

Verify data ingestion
---------------------

In the Wazuh dashboard, go to **Explore** > **Discover**, select the ``wazuh-events-v5*`` index pattern, and search for ``tags: "process-list"`` in the last 15 minutes. You see an event every 30 seconds, with the process list in ``process.io.text``.

Attack emulation
----------------

On the Ubuntu endpoint, install netcat:

.. code-block:: console

   $ sudo apt install netcat-openbsd -y

Then start a netcat listener on port 8000 that stops after 60 seconds:

.. code-block:: console

   $ timeout 60 nc -l 8000

The command module lists the listener at its next run, within 30 seconds.

View the findings
-----------------

You see the finding ``Netcat listener in a scheduled command output``, with level medium.

#. In the Wazuh dashboard, go to **Threat intelligence** > **Threat Hunting** and click the **Findings** tab.

#. Enter ``tags: "process-list"`` in the search bar and click **Update**.

   .. thumbnail:: /images/poc/unauthorized-processes-findings.png
      :title: Findings for the netcat listener
      :alt: Findings tab listing two Netcat listener in a scheduled command output findings for the Ubuntu endpoint
      :align: center
      :width: 80%

#. Expand the finding. ``process.io.text`` holds the process list, which includes the ``nc -l 8000`` line.

   .. thumbnail:: /images/poc/unauthorized-processes-finding-details.png
      :title: Details of the netcat listener finding
      :alt: Document details of the finding with the process.io.text field and the process-list tag highlighted
      :align: center
      :width: 80%

The finding repeats for each process list that contains the listener, so a listener that runs for 60 seconds generates two findings. To investigate a finding, find the listening process and its port with ``sudo ss -ltnp``, then check its parent process and user.

Troubleshooting
---------------

Run these checks when the expected finding doesn't appear.

+-----------------------------------------------------+-------------------------------------------------------------------------------+
| Check                                               | How                                                                           |
+=====================================================+===============================================================================+
| The command module runs                             | The Wazuh agent log has ``Module command:process-list started``.              |
+-----------------------------------------------------+-------------------------------------------------------------------------------+
| The listener runs                                   | ``ps -e -o pid,uname,command`` lists the ``nc -l 8000`` process.              |
+-----------------------------------------------------+-------------------------------------------------------------------------------+
| Events reach Wazuh                                  | In **Explore** > **Discover**, search for ``tags: "process-list"``.           |
+-----------------------------------------------------+-------------------------------------------------------------------------------+
| The wazuh-command-monitoring integration is enabled | **Ruleset management** > **Overview** shows it enabled in the Standard space. |
+-----------------------------------------------------+-------------------------------------------------------------------------------+

Clean up
--------

Restore your lab snapshot, or remove the ``<wodle name="command">`` block you added to ``/var/ossec/etc/ossec.conf`` on the Ubuntu endpoint and restart the Wazuh agent.
