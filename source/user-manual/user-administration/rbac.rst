.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
  :description: This section of the Wazuh documentation explains what a role-based access control system is and how you can use it with Wazuh.

Wazuh RBAC - How to create and map internal users
=================================================

Use role-based access control (RBAC) to decide what each Wazuh dashboard user can see and do. Each procedure on this page gives the user two mappings:

-  A Wazuh indexer role, set in **Indexer management** > **Users and data access**, decides the data the user can read.
-  A Wazuh manager API role, set in **Server management** > **API access control**, decides what the user can do with agents and the Wazuh manager. Internal users live in the Wazuh indexer.

You can use them alone or alongside single sign-on and Active Directory or LDAP.

Some Wazuh dashboard settings, such as the session inactivity timeout, also need a Wazuh indexer role listed in ``plugins.security.restapi.roles_enabled`` in ``/etc/wazuh-indexer/opensearch.yml``. By default, only the ``admin`` user has one. See :ref:`Session inactivity timeout <dashboard_configurations_session_timeout>`.

This page covers the following procedures:

- `Creating and setting a Wazuh admin user`_
- `Creating and setting a Wazuh read-only user`_
- `Creating an internal user and mapping it to Wazuh`_
- `Limiting a user to one agent group`_


Creating and setting a Wazuh admin user
---------------------------------------

Follow these steps to create an internal user with full access to the Wazuh dashboard and the Wazuh manager API.

#. Log in to the Wazuh dashboard as an administrator.

#. Click **☰** to open the menu, and go to **Indexer management** > **Users and data access** > **Internal users**.

   .. thumbnail:: /images/manual/user-administration/rbac/internal-user.png
      :title: Internal users page
      :alt: Indexer management Internal users page listing the wazuh-manager, admin, and kibanaserver users, with the Create internal user button.
      :align: center
      :width: 80%

#. Click **Create internal user**, provide a username and password, type ``admin`` as the Backend role, and click **Create** to complete the action. A backend role is a role name that the Wazuh indexer maps to its own roles in ``roles_mapping.yml``. The default mapping gives the ``admin`` backend role the ``all_access`` role.

#. To map the user with Wazuh, follow these steps:

   #. Click **☰** to open the menu, and go to **Server management** > **API access control** > **Roles mapping**.

      .. thumbnail:: /images/manual/user-administration/rbac/role-mapping.png
         :title: Wazuh role mapping
         :alt: Server management API access control, Roles mapping tab listing the reserved role mappings, with the Create Role mapping button.
         :align: center
         :width: 80%

   #. Click **Create Role mapping** and complete the empty fields with the following parameters:

      - **Role mapping name**: Assign a name to the role mapping.
      - **Roles**: Select ``administrator``.
      - **Internal users**: Select the internal user created previously.

   #. Click **Save role mapping** to save and map the user with Wazuh as *administrator*.

   #. Check that ``wazuh_core.hosts.default.run_as`` is ``true`` in ``/etc/wazuh-dashboard/opensearch_dashboards.yml``. It is ``true`` by default. Without it, the Wazuh manager API ignores the role mapping.

   #. If you changed ``run_as`` in the previous step, restart the Wazuh dashboard. A role mapping applies at once, without a restart:

      .. include:: /_templates/common/restart_dashboard.rst

   To check the result, log in to the Wazuh dashboard as the new user. **Indexer management** > **Users and data access** > **Internal users** lists the users. **Server management** > **API access control** > **Roles mapping** shows **Create Role mapping**.

Creating and setting a Wazuh read-only user
-------------------------------------------

Follow these steps to create an internal user with read access to agents, findings, and events.

#. Log in to the Wazuh dashboard as an administrator.

#. Click **☰** to open the menu, and go to **Indexer management** > **Users and data access** > **Internal users**.

   .. thumbnail:: /images/manual/user-administration/rbac/internal-user.png
      :title: Internal users page
      :alt: Indexer management Internal users page listing the wazuh-manager, admin, and kibanaserver users, with the Create internal user button.
      :align: center
      :width: 80%

#. Click **Create internal user**, provide a username and password, and click **Create** to complete the action.

#. To map the user to the appropriate role, follow these steps:

   #. Click **☰** to open the menu, and go to **Indexer management** > **Users and data access** > **Roles**.

   #. Click **Create role**, complete the empty fields with the following parameters, and then click **Create** to complete the task.

      - **Name**: Assign a name to the role.
      - **Cluster permissions**: ``cluster_composite_ops_ro``
      - **Index**: ``*``
      - **Index permissions**: ``read``

   #. Select the **Mapped users** tab and click **Manage mapping**.

   #. Add the user you created in the previous steps and click **Map** to confirm the action.

#. To map the user with Wazuh, follow these steps:

   #. Click **☰** to open the menu, and go to **Server management** > **API access control** > **Roles mapping**.

      .. thumbnail:: /images/manual/user-administration/rbac/role-mapping.png
         :title: Wazuh role mapping
         :alt: Server management API access control, Roles mapping tab listing the reserved role mappings, with the Create Role mapping button.
         :align: center
         :width: 80%

   #. Click **Create Role mapping** and complete the empty fields with the following parameters:

      - **Role mapping name**: Assign a name to the role mapping.
      - **Roles**: Select ``readonly``.
      - **Internal users**: Select the internal user created previously.

   #. Click **Save role mapping** to save and map the user with Wazuh as *read-only*.

   #. Check that ``wazuh_core.hosts.default.run_as`` is ``true`` in ``/etc/wazuh-dashboard/opensearch_dashboards.yml``. It is ``true`` by default. Without it, the Wazuh manager API ignores the role mapping.

   #. If you changed ``run_as`` in the previous step, restart the Wazuh dashboard. A role mapping applies at once, without a restart:

      .. include:: /_templates/common/restart_dashboard.rst

   To check the result, log in to the Wazuh dashboard as the new user. **Agents management** > **Summary** lists the agents, and **Deploy new agent** is unavailable. Pointing to it shows "Require the permission: ``agent:create (*:*:*)``".

   .. note::

      The read-only user gets errors or empty lists on **Index Management**, **Snapshot Management**, **Notifications**, **Reporting**, **API access control**, **AI Assistant**, **Detectors**, and **Log test**. To add read access, map the user to more roles in **Indexer management** > **Users and data access** > **Roles**. Use ``reports_read_access``, ``notifications_read_access``, and ``snapshot_management_read_access`` for **Reporting**, **Notifications**, and **Snapshot Management**. Use ``security_analytics_read_access`` for **Ruleset management** > **Detectors**. For **Log test**, create a role with the ``plugin:content_manager/logtest`` and ``plugin:content_manager/logtest/*`` cluster permissions. Give the role the ``read`` index permission on ``wazuh-threatintel-*`` too. Don't map the user to ``kibana_user``, which gives write access to the Wazuh dashboard configuration. Ruleset management permissions apply per action and cover every resource of that type. For example, ``plugin:content_manager/rule/update`` lets a user update any custom rule. To build a role that edits rules, see the `Wazuh indexer permissions list <https://wazuh.github.io/wazuh-indexer-plugins/ref/security/permissions.html>`__.

      To let the read-only user chat with the **AI Assistant**, create a role with the ``plugin:wazuh/ai_assistant/settings/read`` and ``cluster:admin/opendistro/ism/policy/get`` cluster permissions and map the user to it. See the :ref:`AI Assistant <dashboard_configurations_ai_assistant>` section of the Wazuh dashboard configurations.

Creating an internal user and mapping it to Wazuh
-------------------------------------------------

Follow these steps to create an internal user and map it to the Wazuh indexer and Wazuh manager API roles you choose.

#. Log in to the Wazuh dashboard as an administrator.

#. Click **☰** to open the menu, and go to **Indexer management** > **Users and data access** > **Internal users**.

   .. thumbnail:: /images/manual/user-administration/rbac/internal-user.png
      :title: Internal users page
      :alt: Indexer management Internal users page listing the wazuh-manager, admin, and kibanaserver users, with the Create internal user button.
      :align: center
      :width: 80%

#. Click **Create internal user**, provide a username and password, and click **Create** to complete the action.

#. To map the user to a given role, follow these steps:

   #. Click **☰** to open the menu, and go to **Indexer management** > **Users and data access** > **Roles**. Then select the role you want to map the user to.

   #. Select the **Mapped users** tab and click **Manage mapping**.

   #. Add the user you created in the previous steps and click **Map** to confirm the action.

#. To map the user with Wazuh, follow these steps:

   #. Click **☰** to open the menu, and go to **Server management** > **API access control** > **Roles mapping**.

      .. thumbnail:: /images/manual/user-administration/rbac/role-mapping.png
         :title: Wazuh role mapping
         :alt: Server management API access control, Roles mapping tab listing the reserved role mappings, with the Create Role mapping button.
         :align: center
         :width: 80%

   #. Click **Create Role mapping** and complete the empty fields with the following parameters:

      - **Role mapping name**: Assign a name to the role mapping.
      - **Roles**: Select the Wazuh roles that you want to map the user to.
      - **Internal users**: Select the internal user created previously.

      The Wazuh manager API includes default roles, such as ``administrator``, ``readonly``, ``agents_admin``, and ``cluster_readonly``. You can also create your own policies and roles in **Server management** > **API access control**.

   #. Click **Save role mapping** to save and map the user with Wazuh.

   #. Check that ``wazuh_core.hosts.default.run_as`` is ``true`` in ``/etc/wazuh-dashboard/opensearch_dashboards.yml``. It is ``true`` by default. Without it, the Wazuh manager API ignores the role mapping.

   #. If you changed ``run_as`` in the previous step, restart the Wazuh dashboard. A role mapping applies at once, without a restart:

      .. include:: /_templates/common/restart_dashboard.rst

Limiting a user to one agent group
----------------------------------

Follow these steps to let an internal user see only the Wazuh agents of one group, and their findings and events. Replace ``<GROUP>`` with the group name.

#. Click **☰** to open the menu, go to **Server management** > **API access control**, and then **Policies**. Click **Create policy** and set these parameters in **New policy**:

   -  **Policy name**: a name for the policy.
   -  **Action**: select ``agent:read`` and click **Add**.
   -  **Resource**: select ``agent:group``, type ``<GROUP>`` in **Resource identifier**, and click **Add**.
   -  **Select an effect**: select the ``allow`` effect.

   Click **Create policy**.

   .. thumbnail:: /images/manual/user-administration/rbac/new-policy-agent-group.png
      :title: New policy form
      :alt: API access control Policies tab with the New policy panel open, showing the Policy name, Action, Resource, Resource identifier, and effect fields.
      :align: center
      :width: 80%

#. Go to **Roles**, click **Create role**, enter a **Role name**, and select the policy from step 1 in **Policies**. Click **Create role**.

#. Go to **Roles mapping** and click **Create Role mapping**. Enter a **Role mapping name**, select the role from step 2 in **Roles**, select the user in **Internal users**, and click **Save role mapping**.

#. Go to **Indexer management** > **Users and data access** > **Roles** and click **Create role**. Enter a **Name** and add ``cluster_composite_ops_ro`` in **Cluster permissions**. Add two index permissions:

   -  **Index** ``*wazuh-findings-v5*`` and ``*wazuh-events-v5*``, **Index permissions** ``read``, and the document-level security query ``{"term": {"wazuh.agent.groups": "<GROUP>"}}``.
   -  **Index** ``wazuh-states-*``, ``*wazuh-metrics-*``, ``*wazuh-active-responses*``, and ``.kibana*``, **Index permissions** ``read``.

   Click **Create**. On the **Mapped users** tab, click **Manage mapping**, add the user, and click **Map**.

   To check the result, log in as the user. **Agents management** > **Summary** lists only the agents of ``<GROUP>``. **Threat Hunting** and the other modules show only the findings and events of those agents.

   .. thumbnail:: /images/manual/user-administration/rbac/agents-management-summary-restricted.png
      :title: Agents management summary restricted to one agent group
      :alt: Agents management Summary page for the limited user, listing one agent, Ubuntu24, in the default and grp1 groups.
      :align: center
      :width: 80%

Each finding keeps the groups its agent had when the finding was created. Findings created before the agent joined ``<GROUP>`` stay hidden from the user. Map the user only to roles that use this query on these indices. A role that reads them without the query gives access to every document.
