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

.. _poc_unauthorized_processes_netcat_configuration:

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

Perform the following steps on the Ubuntu endpoint:

#. Install netcat:

   .. code-block:: console

      $ sudo apt install netcat-openbsd -y

#. Start a netcat listener on port 8000 that stops after 60 seconds:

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

+---------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| What to check                                           | How to check it                                                                                                                                                                                                                    | If it fails                                                                                                                                                                                                                                                                    |
+=========================================================+====================================================================================================================================================================================================================================+================================================================================================================================================================================================================================================================================+
| The listener runs                                       | On the Ubuntu endpoint, while the listener runs, run ``ps -e -o pid,uname,command``. The output lists the ``nc -l 8000`` process.                                                                                                  | The listener stops after 60 seconds, so run ``timeout 60 nc -l 8000`` again. If the ``nc`` command isn't found, install netcat with ``sudo apt install netcat-openbsd -y``.                                                                                                    |
+---------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| The command module runs                                 | On the Ubuntu endpoint, run ``sudo grep "process-list" /var/ossec/logs/ossec.log | tail -n 3``. The output shows ``Starting command 'process-list'`` with a time from the last 30 seconds.                                         | Add the ``<wodle name="command">`` block from step 1 of :ref:`Configuration <poc_unauthorized_processes_netcat_configuration>` inside the ``<ossec_config>`` block of ``/var/ossec/etc/ossec.conf``, then restart the Wazuh agent with ``sudo systemctl restart wazuh-agent``. |
+---------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| Events reach Wazuh                                      | In the Wazuh dashboard, go to **Explore** > **Discover**, select the ``wazuh-events-v5*`` index pattern, and search for ``tags: "process-list"``. An event appears every 30 seconds, with the process list in ``process.io.text``. | Check that ``<ignore_output>`` is ``no`` in the ``<wodle name="command">`` block and restart the Wazuh agent. If the module runs but no events appear, check the integration in the next row.                                                                                  |
+---------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| The ``wazuh-command-monitoring`` integration is enabled | In the Wazuh dashboard, go to **Ruleset management** > **Overview** and select the **Standard** space. ``wazuh-command-monitoring`` shows as enabled.                                                                              | Select it, click **Actions**, and select **Enable**. Then start the listener again. While it's off, Wazuh drops the events without any message.                                                                                                                                |
+---------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+

Clean up
--------

Restore your lab snapshot, or remove the ``<wodle name="command">`` block you added to ``/var/ossec/etc/ossec.conf`` on the Ubuntu endpoint and restart the Wazuh agent.
