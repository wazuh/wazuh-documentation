.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: This section highlights different methods to verify the connection status between a Wazuh agent and the Wazuh manager.

Wazuh agent connection
======================

Check whether a Wazuh agent is connected from the Wazuh dashboard, the Wazuh manager API, or the state file on the endpoint.

.. contents::
   :local:
   :depth: 1
   :backlinks: none

Checking connection with the Wazuh manager
------------------------------------------

There are different ways to check the connection status between a Wazuh agent and the Wazuh manager. They include navigating the Wazuh dashboard, querying the Wazuh manager API, and reading the Wazuh agent state file.

Using the Wazuh dashboard
^^^^^^^^^^^^^^^^^^^^^^^^^

You can check the connection status of a Wazuh agent by selecting **Summary** under **Agents management** on the Wazuh dashboard.

.. thumbnail:: /images/manual/managing-agents/endpoints-summary-menu.png
   :title: Wazuh dashboard – Agents management summary menu option
   :alt: Wazuh dashboard – Agents management summary menu option
   :align: center
   :width: 80%

.. thumbnail:: /images/manual/managing-agents/endpoints-summary-dashboard.png
   :title: Agents management summary dashboard
   :alt: Agents management summary dashboard
   :align: center
   :width: 80%

This option displays the **Summary** dashboard with a list of all enrolled Wazuh agents. The list includes the connection status of each Wazuh agent. The Wazuh dashboard also displays a summary with the number of Wazuh agents found for each possible agent connection :ref:`status <agent-connection-states>`: *Active*, *Disconnected*, *Pending*, or *Never connected*.

Using the Wazuh manager API
^^^^^^^^^^^^^^^^^^^^^^^^^^^

You can check the :ref:`status <agent-connection-states>` of a Wazuh agent by sending a request to the Wazuh manager API. In the Wazuh dashboard, go to **Server management** > **Dev Tools** and run the following request:

.. code-block:: none

   GET /agents?agents_list=<WAZUH_AGENT_ID>

The output looks like this:

.. code-block:: none
   :class: output

   {
     "data": {
       "affected_items": [
         {
           ...
           "status": "active",
           ...
           "id": "001",
           "name": "agent5",
           ...
         }
       ],
     ...
   }

.. _reading_wazuh_agentd_state_file:

Reading the local wazuh-agentd.state file
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

You can read the ``/var/ossec/var/run/wazuh-agentd.state`` file (``C:\Program Files (x86)\ossec-agent\wazuh-agent.state`` on Windows) found in the endpoint to check the status of the connection. The Wazuh agent keeps reporting its connection status in this file as follows:

-  ``pending``: Waiting for acknowledgement from the Wazuh manager about the connection established.
-  ``disconnected``: The Wazuh agent can't reach the Wazuh manager. It reports this state after ``agent.https_producer_pause_threshold`` consecutive failed rounds of contact, 2 by default, and logs ``Manager unreachable. Pausing module event production.`` The Wazuh manager marks it as disconnected only after ``agents_disconnection_time``, 15 minutes by default. See :ref:`Agent connection states <agent-connection-states>`.
-  ``connected``: The Wazuh agent connected to the Wazuh manager in the last ``notify_time`` seconds, 10 by default.

To check the current status and verify the connection of the Wazuh agent to the Wazuh manager, run the following command on the endpoint:

.. tabs::

   .. group-tab:: Linux/Unix

      .. code-block:: console

         $ sudo grep ^status /var/ossec/var/run/wazuh-agentd.state

      The output looks like this:

      .. code-block:: none
         :class: output

         status='connected'

   .. group-tab:: Windows

      .. code-block:: pwsh-session

         > Select-String -Path 'C:\Program Files (x86)\ossec-agent\wazuh-agent.state' -Pattern "^status"

      The output looks like this:

      .. code-block:: none
         :class: output

         C:\Program Files (x86)\ossec-agent\wazuh-agent.state:7:status='connected'

   .. group-tab:: macOS

      .. code-block:: console

         # grep ^status /Library/Ossec/var/run/wazuh-agentd.state

      The output looks like this:

      .. code-block:: none
         :class: output

         status='connected'

Checking network communication
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Wazuh agent communication with the Wazuh manager requires outbound connectivity from the Wazuh agent to the Wazuh manager on port ``1517/TCP`` (HTTPS) by default.

Run the following command on the Wazuh agent to verify that it reaches the Wazuh manager.

.. tabs::

   .. group-tab:: Linux/Unix

      .. code-block:: console

         # nc -zv <WAZUH_MANAGER_ADDRESS> 1517

      The command output looks similar to this:

      .. code-block:: none
         :class: output

         Connection to 192.168.71.15 1517 port [tcp/*] succeeded!

   .. group-tab:: Windows

      .. code-block:: pwsh-session

         > Test-NetConnection <WAZUH_MANAGER_ADDRESS> -Port 1517

      The command output looks similar to this:

      .. code-block:: none
         :class: output

         ComputerName     : 192.168.71.15
         RemotePort       : 1517
         TcpTestSucceeded : True

   .. group-tab:: macOS

      .. code-block:: console

         # nc -zv <WAZUH_MANAGER_ADDRESS> 1517

      The command output looks similar to this:

      .. code-block:: none
         :class: output

         Connection to 192.168.71.15 port 1517 [tcp/vpac] succeeded!

To confirm that the Wazuh agent is connected, check its status as described in :ref:`Reading the local wazuh-agentd.state file <reading_wazuh_agentd_state_file>`.

Search for errors or warnings in the corresponding agent log files for troubleshooting purposes.

-  Linux/Unix: ``/var/ossec/logs/ossec.log``
-  Windows: ``C:\Program Files (x86)\ossec-agent\ossec.log``
-  macOS: ``/Library/Ossec/logs/ossec.log``

To learn more, see the :ref:`Troubleshooting Wazuh agent enrollment <troubleshooting_wazuh_agent_enrollment>` section.
