.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: Create Wazuh dashboard users with custom roles, admin access, or read-only access in your Wazuh Cloud environment.

Authentication and authorization
================================

Each environment has its own Wazuh dashboard users.

.. note::

   Wazuh Console accounts and Wazuh dashboard users are separate. You can't log in to the Wazuh dashboard with your Wazuh Console credentials. To log in to the Wazuh dashboard for the first time, use the default credentials shown by **See credentials** in Wazuh Console. See :doc:`Accessing the Wazuh dashboard </cloud-service/getting-started/access-wazuh-wui>`.

Every Wazuh dashboard user needs two kinds of permission. An indexer role decides which data the user can see. A Wazuh role mapping decides which Wazuh features the user can use, such as managing agents. You set the first in **Indexer management** > **Users and data access**, and the second in **Server management** > **API access control**. To give full access, see :ref:`Creating an admin user <cloud_manage_auth_creating_an_admin_user>`. To give read-only access, see :ref:`Creating a read-only user <cloud_manage_auth_creating_a_read_only_user>`. To choose the roles yourself, see :ref:`Creating a user with custom roles <cloud_manage_auth_creating_a_user_with_custom_roles>`.

.. _cloud_manage_auth_creating_a_user_with_custom_roles:

Creating a user with custom roles
---------------------------------

#. Log in to the Wazuh dashboard as an administrator.

#. Select the upper-left menu icon **☰**, go to **Indexer management** > **Users and data access**, and then select **Internal users**.

#. Select **Create internal user**.

#. Enter a username and a password.

#. Select **Create**.

To give the user permissions, map the user to an indexer role and create a Wazuh role mapping for the user:

#. Select **☰**, go to **Indexer management** > **Users and data access**, and then select **Roles**.

#. Select the role you want to give the user.

#. Select the **Mapped users** tab and select **Manage mapping**.

#. Add the user and select **Map**.

#. Select **☰**, go to **Server management** > **API access control**, and then select **Roles mapping**.

#. Select **Create Role mapping** and complete the fields. Name the role mapping in **Role mapping name**. In **Roles**, add the Wazuh roles to give the user, and in **Internal users**, add the user you created. Wazuh includes default roles such as ``administrator``, ``readonly``, ``agents_admin``, and ``cluster_readonly``.

#. Select **Save role mapping**.

.. _cloud_manage_auth_creating_an_admin_user:

Creating an admin user
----------------------

#. Log in to the Wazuh dashboard as an administrator.

#. Select **☰**, go to **Indexer management** > **Users and data access**, and then select **Internal users**.

#. Select **Create internal user**, enter a username and a password, and type ``admin`` as the **Backend role**. This backend role gives the user full access to the indexed data.

#. Select **Create**.

#. Select **☰**, go to **Server management** > **API access control**, and then select **Roles mapping**.

#. Select **Create Role mapping** and complete the fields. Fill in **Role mapping name** with a name for the role mapping, **Roles** with ``administrator``, and **Internal users** with the user you created.

#. Select **Save role mapping**.

.. _cloud_manage_auth_creating_a_read_only_user:

Creating a read-only user
-------------------------

#. Log in to the Wazuh dashboard as an administrator.

#. Select **☰**, go to **Indexer management** > **Users and data access**, and then select **Internal users**.

#. Select **Create internal user**, enter a username and a password, and select **Create**.

#. Select **☰**, go to **Indexer management** > **Users and data access**, and then select **Roles**.

#. Select **Create role** and complete the fields. Fill in **Name** with a name for the role, **Cluster permissions** with ``cluster_composite_ops_ro``, **Index** with ``*``, and **Index permissions** with ``read``.

#. Select **Create**.

#. Select the **Mapped users** tab and select **Manage mapping**.

#. Add the user and select **Map**.

#. Select **☰**, go to **Server management** > **API access control**, and then select **Roles mapping**.

#. Select **Create Role mapping** and complete the fields. Fill in **Role mapping name** with a name for the role mapping, **Roles** with ``readonly``, and **Internal users** with the user you created.

#. Select **Save role mapping**.

To add more read-only users, create the users and map them to the read-only indexer role and role mapping you already created.

The read-only user can't change anything, and some pages show a permission error or an empty list. Don't map the user to the ``kibana_user`` role, because it gives write access to the Wazuh dashboard configuration.

External identity providers
---------------------------

To authenticate Wazuh dashboard users with an external identity provider, such as LDAP or a SAML provider, contact Wazuh support. In Wazuh Console, in the sidebar, under **Help**, select **Support**.
