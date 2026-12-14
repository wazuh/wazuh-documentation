.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: Learn how to group enrolled Wazuh agents using the Wazuh dashboard, agent_groups tool, or Wazuh manager API.

Group agents
============

An agent group is a set of Wazuh agents that share one configuration. The Wazuh manager pushes the group configuration to every Wazuh agent in the group.

.. note::

   Refer to the `agent groups and centralized configuration <https://wazuh.com/blog/agent-groups-and-centralized-configuration/>`__ blog post for more information.

A new Wazuh agent joins the ``default`` group unless you assign another one. The installation creates the group, with its files in ``/etc/wazuh-manager/shared/default/``. The Wazuh manager sends those files to every Wazuh agent in the group.

Each group has a configuration file ``/etc/wazuh-manager/shared/<GROUP_NAME>/agent.conf`` located on the Wazuh manager, where ``<GROUP_NAME>`` is the name of the agent group. This file contains a commented configuration template by default (a copy of ``/etc/wazuh-manager/shared/agent-template.conf``), and here, you can define centralized agent configurations. After creating a group, you can modify the group's configuration file to apply configurations to all agents in that group.

.. _create-agent-groups:

Create agent groups
-------------------

There are three methods for creating agent groups which include:

-  :ref:`The Wazuh dashboard <the-wazuh-dashboard>`
-  :ref:`The agent_groups tool <the-agent_groups-tool>`
-  :ref:`The Wazuh manager API <the-wazuh-manager-api>`

.. _the-wazuh-dashboard:

The Wazuh dashboard
^^^^^^^^^^^^^^^^^^^

To create agent groups from the Wazuh dashboard:

#. Navigate to **Agents management** > **Groups** and click the **Add new group** button.
#. Enter a name for the agent group and click on the **Save new group** button.

.. thumbnail:: /images/manual/agent/new-group-agent-dashboard.png
   :title: Enter name for the agent group
   :alt: Enter name for the agent group
   :align: center
   :width: 80%

.. _the-agent_groups-tool:

The agent_groups tool
^^^^^^^^^^^^^^^^^^^^^

Run the ``agent_groups`` tool on the Wazuh manager to create a group:

.. code-block:: console

   # /var/wazuh-manager/bin/agent_groups -a -g <GROUP_NAME> -q

Where:

-  The ``-a`` and ``-g`` flags add a group.
-  The ``<GROUP_NAME>`` indicates a unique group name. Replace ``<GROUP_NAME>`` with the name of the group you want to create.
-  The flag ``-q`` triggers the silent or no confirmation mode.

Run the following commands on the Wazuh manager to create the agent groups ``Windows``, ``macOS``, and ``Linux``:

.. code-block:: console

   # /var/wazuh-manager/bin/agent_groups -a -g Windows -q
   # /var/wazuh-manager/bin/agent_groups -a -g macOS -q
   # /var/wazuh-manager/bin/agent_groups -a -g Linux -q

An example output is as follows:

.. code-block:: none
   :class: output

   Group 'Windows' created.

To ensure the groups are created correctly, run the following command to list all existing groups:

.. code-block:: console

   # /var/wazuh-manager/bin/agent_groups -l

An example output is as follows:

.. code-block:: none
   :class: output

   Groups (5):
     Linux (0)
     Test (0)
     Windows (0)
     default (4)
     macOS (0)
   Unassigned agents: 0.

.. _the-wazuh-manager-api:

The Wazuh manager API
^^^^^^^^^^^^^^^^^^^^^

Using the Wazuh manager API to create and manage groups programmatically is effective for automating group management tasks. Perform the steps below to create agent groups using the Wazuh manager API:

#. On the Wazuh dashboard, navigate to **Server management** and select **Dev Tools**.
#. Run the queries below to create the agent groups ``Windows``, ``macOS``, and ``Linux``:

   .. code-block:: none

      POST /groups {"group_id": "Windows"}
      POST /groups {"group_id": "macOS"}
      POST /groups {"group_id": "Linux"}

   .. thumbnail:: /images/manual/agent/new-group-agent-api.png
      :title: Create agent groups using Dev Tools
      :alt: Create agent groups using Dev Tools
      :align: center
      :width: 80%

#. To create the ``Linux`` group through the Wazuh manager API from the command line, run the following commands. The first command stores a Wazuh manager API token in ``TOKEN``, which the rest of this page uses. It expires after 900 seconds (15 minutes) by default:

   .. code-block:: console

      # TOKEN=$(curl -u <WAZUH_MANAGER_API_USER>:<WAZUH_MANAGER_API_PASSWORD> -k -X POST "https://<WAZUH_MANAGER_ADDRESS>:55000/security/user/authenticate?raw=true")
      # curl -k -X POST "https://<WAZUH_MANAGER_ADDRESS>:55000/groups?pretty=true" -H "Content-Type: application/json" -d '{"group_id": "Linux"}' -H  "Authorization: Bearer $TOKEN"

   Replace:

   -  The ``<WAZUH_MANAGER_ADDRESS>`` variable with the IP address or FQDN of your Wazuh manager. In case you have a distributed deployment, use the address of the master node.
   -  The ``<WAZUH_MANAGER_API_USER>`` variable with your Wazuh manager API username.
   -  The ``<WAZUH_MANAGER_API_PASSWORD>`` variable with the password of your Wazuh manager API user.

   The output of the command is as follows:

   .. code-block:: json
      :class: output

      {
         "message": "Group 'Linux' created.",
         "error": 0
      }

.. _assigning_agents_to_a_group:

Assign agents to a group
------------------------

Below are the steps to assign agents to a group with a specific configuration:

#. After a Wazuh agent connects to the Wazuh manager, assign it to a group using the ``/var/wazuh-manager/bin/agent_groups`` tool or the Wazuh manager API. Below are examples of how to assign a Wazuh agent with ID ``016`` to the group ``dbms`` using these methods:

   #. Using the ``/var/wazuh-manager/bin/agent_groups`` tool on the Wazuh manager:

      .. code-block:: console

         # /var/wazuh-manager/bin/agent_groups -a -g dbms -q
         # /var/wazuh-manager/bin/agent_groups -a -i 016 -g dbms

      .. note::

         The group must be created and configured before assigning agents. You can create agent groups using the :doc:`/var/wazuh-manager/bin/agent_groups </user-manual/reference/tools/agent-groups>` tool. The group name can only contain upper/lower case letters, numbers, dots, underscores, and hyphens. The names ``all``, a single dot, and two dots are reserved. The ``default`` group already exists, so you can't create it.

   #. Using the Wazuh manager API endpoint :api-ref:`PUT /agents/{agent_id}/group/{group_id} <operation/api.controllers.agent_controller.put_agent_single_group>`:

      .. code-block:: console

         # curl -k -X PUT "https://<WAZUH_MANAGER_ADDRESS>:55000/agents/016/group/dbms?pretty=true" -H "Authorization: Bearer $TOKEN"

      Output

      .. code-block:: json
         :class: output

         {
            "data": {
               "affected_items": [
                  "016"
               ],
               "total_affected_items": 1,
               "total_failed_items": 0,
               "failed_items": []
            },
            "message": "All selected agents were assigned to dbms",
            "error": 0
         }

   Agents assigned to a group can be checked using one of the following commands:

   Using ``/var/wazuh-manager/bin/agent_groups``:

   .. code-block:: console

      # /var/wazuh-manager/bin/agent_groups -l -g dbms

   Output

   .. code-block:: none
      :class: output

      1 agent(s) in group 'dbms':
        ID: 016  Name: CentOS.

   Using the **Wazuh manager API** endpoint :api-ref:`GET /groups/{group_id}/agents <operation/api.controllers.agent_controller.get_agents_in_group>`:

   .. code-block:: console

      # curl -k -X GET "https://<WAZUH_MANAGER_ADDRESS>:55000/groups/dbms/agents?pretty=true&select=id,name" -H "Authorization: Bearer $TOKEN"

   Output

   .. code-block:: json
      :class: output

      {
         "data": {
            "affected_items": [
               {
                  "name": "CentOS",
                  "id": "016"
               }
            ],
            "total_affected_items": 1,
            "total_failed_items": 0,
            "failed_items": []
         },
         "message": "All selected agents information was returned",
         "error": 0
      }

#. Add the group configuration to its ``agent.conf`` file. For a group named ``dbms``, edit ``/etc/wazuh-manager/shared/dbms/agent.conf`` on the Wazuh manager.

#. Each Wazuh agent in the group receives the files in the ``/etc/wazuh-manager/shared/dbms/`` folder, including the ``agent.conf`` file. Delivery can take several minutes, depending on the size of the files and the number of Wazuh agents in the group.

#. Once a Wazuh agent belongs to a group, it isn't reassigned to that group if it is re-enrolled under another name or ID. After re-enrollment, it belongs to the ``default`` group. Assign it to its groups again, or set them during enrollment with ``<enrollment><groups>`` or ``WAZUH_AGENT_GROUP``.

The Wazuh manager sends the group configuration to each Wazuh agent in the ``merged.mg`` file. On the Wazuh agent, it is located at ``/var/ossec/etc/shared/merged.mg`` for Linux and ``C:\Program Files (x86)\ossec-agent\shared\merged.mg`` on Windows.

Manage multiple groups
----------------------

Agents can be members of multiple groups. When a Wazuh agent is associated with multiple groups, it will receive configuration files from each group. However, the configuration received from the most recently assigned group takes precedence over those from other groups.

The following activities can be carried out when managing multiple Wazuh agent groups.

-  :ref:`Assign multiple groups to a Wazuh agent <assign-multiple-groups-to-a-wazuh-agent>`
-  :ref:`List groups and configuration <list-groups-and-configuration>`
-  :ref:`Make changes to group assignment <make-changes-to-group-assignment>`
-  :ref:`Shared files behavior <shared-files-behavior>`

.. _assign-multiple-groups-to-a-wazuh-agent:

Assign multiple groups to a Wazuh agent
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

There are two methods to assign a Wazuh agent to one or more groups:

-  :ref:`Using the Wazuh manager API <using-the-wazuh-manager-api-1>`
-  :ref:`Using the CLI (agent_groups tool) <using-the-cli-agent_groups-tool>`

.. _using-the-wazuh-manager-api-1:

Using the Wazuh manager API
~~~~~~~~~~~~~~~~~~~~~~~~~~~

In this example, agent *012* has been added to the *webserver* and *apache* groups using the **Wazuh manager API** endpoint :api-ref:`PUT /agents/{agent_id}/group/{group_id} <operation/api.controllers.agent_controller.put_agent_single_group>`. Set ``TOKEN`` first, as shown in :ref:`Create agent groups <create-agent-groups>`:

.. code-block:: console

   # curl -k -X PUT "https://<WAZUH_MANAGER_ADDRESS>:55000/agents/012/group/webserver?pretty=true" -H  "Authorization: Bearer $TOKEN"

Output

.. code-block:: json
   :class: output

   {
      "data": {
         "affected_items": [
            "012"
         ],
         "total_affected_items": 1,
         "total_failed_items": 0,
         "failed_items": []
      },
      "message": "All selected agents were assigned to webserver",
      "error": 0
   }

.. code-block:: console

   # curl -k -X PUT "https://<WAZUH_MANAGER_ADDRESS>:55000/agents/012/group/apache?pretty=true" -H  "Authorization: Bearer $TOKEN"

Output

.. code-block:: json
   :class: output

   {
      "data": {
         "affected_items": [
            "012"
         ],
         "total_affected_items": 1,
         "total_failed_items": 0,
         "failed_items": []
      },
      "message": "All selected agents were assigned to apache",
      "error": 0
   }

Following this, we can query for groups to which a Wazuh agent belongs using the **Wazuh manager API** endpoint :api-ref:`GET /agents <operation/api.controllers.agent_controller.get_agents>`:

.. code-block:: console

   # curl -k -X GET "https://<WAZUH_MANAGER_ADDRESS>:55000/agents?pretty=true&agents_list=012&select=group" -H  "Authorization: Bearer $TOKEN"

Output

.. code-block:: json
   :class: output

   {
      "data": {
         "affected_items": [
            {
               "id": "012",
               "group": [
                  "default",
                  "webserver",
                  "apache"
               ]
            }
         ],
         "total_affected_items": 1,
         "total_failed_items": 0,
         "failed_items": []
      },
      "message": "All selected agents information was returned",
      "error": 0
   }

In this case, the remote configuration for the group *apache* takes precedence over the three groups when a conflict exists on any configuration parameter.

.. _using-the-cli-agent_groups-tool:

Using the CLI (agent_groups tool)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

With the CLI ``/var/wazuh-manager/bin/agent_groups`` tool, Wazuh agents can be assigned to groups in the same way. In this example, the agent *016* is added to the ``webserver`` group:

.. code-block:: console

   # /var/wazuh-manager/bin/agent_groups -a -i 016 -g webserver

Output

.. code-block:: none
   :class: output

   Do you want to add the group 'webserver' to the agent '016'? [y/N]: y
   Group 'webserver' added to agent '016'.

.. code-block:: console

   # /var/wazuh-manager/bin/agent_groups -a -i 016 -g apache

Output

.. code-block:: none
   :class: output

   Do you want to add the group 'apache' to the agent '016'? [y/N]: y
   Group 'apache' added to agent '016'.

.. _list-groups-and-configuration:

List groups and configuration
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

To list the Wazuh agents in the *webserver* group, run the ``/var/wazuh-manager/bin/agent_groups`` tool:

.. code-block:: console

   # /var/wazuh-manager/bin/agent_groups -l -g webserver

Output

.. code-block:: none
   :class: output

   2 agent(s) in group 'webserver':
     ID: 012  Name: Ubuntu.
     ID: 016  Name: CentOS.

We can also query which groups the Wazuh agent *012* is a member of:

.. code-block:: console

   # /var/wazuh-manager/bin/agent_groups -s -i 012

Output

.. code-block:: none
   :class: output

   The agent 'Ubuntu' with ID '012' belongs to groups: default, webserver, apache.

The priority of the groups increases from the left to the right, meaning the last group has the highest priority. In the example above, *apache* is the group that has the highest priority.

.. _make-changes-to-group-assignment:

Make changes to group assignment
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Just as agents can be assigned to multiple groups, it is also possible to revert assignments and switch between available groups. The command below removes the Wazuh agent *012* from the *apache* group:

.. code-block:: console

   # /var/wazuh-manager/bin/agent_groups -r -i 012 -g apache -q

Output

.. code-block:: none
   :class: output

   Agent '012' removed from apache.

To verify the successful removal from the group, run this command on the Wazuh manager to check which groups Wazuh agent *012* belongs to.

.. code-block:: console

   # /var/wazuh-manager/bin/agent_groups -s -i 012

Output

.. code-block:: none
   :class: output

   The agent 'Ubuntu' with ID '012' belongs to groups: default, webserver.

It is also possible to switch between groups and overwrite the existing assignment:

From the output above, the Wazuh agent has the existing group assignment: ``default``, ``webserver``.

.. code-block:: console

   # /var/wazuh-manager/bin/agent_groups -a -f -i 012 -g apache

Output

.. code-block:: none
   :class: output

   Do you want to add the group 'apache' to the agent '012'? [y/N]: y
   Group 'apache' added to agent '012'.

The previous group assignment has been overwritten and changed to ``apache``.

.. code-block:: console

   # /var/wazuh-manager/bin/agent_groups -s -i 012

Output

.. code-block:: none
   :class: output

   The agent 'Ubuntu' with ID '012' belongs to groups: apache.

The ``-f`` parameter resets the groups assigned to the Wazuh agent and forces it to belong only to the new group.

.. _shared-files-behavior:

Shared files behavior
^^^^^^^^^^^^^^^^^^^^^

A Wazuh agent in several groups gets the files of every group, merged as follows:

-  Shared files: when two groups have a file with the same name, the file from the last group assigned wins.
-  The new ``agent.conf`` file added is appended to the existing one. When two groups have conflicting configurations, the last group assigned to the Wazuh agent will take precedence. Learn more about the configuration precedence in the :doc:`centralized configuration </user-manual/reference/centralized-configuration>` manual.

.. thumbnail:: /images/manual/agent/shared-files-behavior.png
   :title: Shared files behavior
   :alt: Shared files behavior
   :align: center
   :width: 80%
