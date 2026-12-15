.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: Enroll Wazuh agents in your Wazuh Cloud environment, verify the enrollment, and group your agents.

Enrolling agents
================

Enroll a Wazuh agent on each endpoint you want to monitor, such as a server, workstation, or cloud instance.

.. note::

   On a trial, an agent must connect to the environment within 4 days of the start of the trial. Otherwise, the trial is canceled and the environment is terminated. See :doc:`Starting a trial </cloud-service/getting-started/start-trial>`.

Requirements
------------

-  An active Wazuh Cloud environment. See :doc:`Accessing the Wazuh dashboard </cloud-service/getting-started/access-wazuh-wui>`.

-  An endpoint with a supported operating system. See the list of supported operating systems in :doc:`Agent enrollment requirements </user-manual/agent/agent-enrollment/requirements>`.

-  Outbound access from the endpoint to your environment on port 443/TCP. To use ports 1514/TCP and 1515/TCP instead, contact Wazuh support.

Deploying an agent
------------------

The **Deploy new agent** wizard in the Wazuh dashboard gives you the commands to run.

#. Open the Wazuh dashboard of your environment and log in.

#. Select the upper-left menu icon **☰** and go to **Agents management** > **Summary**.

#. Select **Deploy new agent**.

#. Select the package for the operating system and architecture of your endpoint.

#. Check the server address. The wizard fills in the host name of your environment, for example ``<CLOUD_ID>.cloud.wazuh.com``. If you configured a :doc:`custom DNS </cloud-service/your-environment/custom-dns>` for the environment, you can use your custom domain name instead. Under the advanced options, the port is 443.

#. Select **Generate token**. The token is valid for 1 day and is shown only once, so copy the commands before you leave the page.

#. Copy the installation and start commands and run them on the endpoint, with administrator or root privileges.

The agent starts sending data to your environment. For other install methods, see :doc:`Deploying Wazuh agents </installation-guide/wazuh-agent/index>`.

Verifying the enrollment
------------------------

#. In the Wazuh dashboard, select the upper-left menu icon **☰** and go to **Agents management** > **Summary**.

#. Check that the agent is listed with the **Active** status.

If the agent doesn't appear after a few minutes, check that the agent service is running. Also check that the endpoint can reach your environment on port 443/TCP, or on 1514/TCP and 1515/TCP if Wazuh support enabled them.

Grouping agents
---------------

Groups let you give several agents the same configuration. New agents join the ``default`` group.

To create a group:

#. In the Wazuh dashboard, select the upper-left menu icon **☰** and go to **Agents management** > **Groups**.

#. Select **Add new group**.

#. Enter a name for the group and select **Save new group**.

To assign agents to groups and define the configuration of each group, see :doc:`Group agents </user-manual/agent/agent-management/grouping-agents>`.
