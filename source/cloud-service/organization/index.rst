.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: View and rename your organization in Wazuh Console, switch between the organizations you belong to, and manage members and API keys.

Organization
============

An organization holds your members, environments, deployments, subscriptions, and API keys.

Wazuh Console creates one for you the first time you log in. You can join other organizations when someone invites you. See :doc:`Members and invitations </cloud-service/organization/members>`.

Organization settings
---------------------

#. In the sidebar, select **Organization**.

The **Organization settings** page shows the name of your organization.

The page has three tabs: **API Keys**, **Members**, and **Pending Invitations**.

.. thumbnail:: /images/cloud-service/organization-settings-page.jpg
   :title: Organization settings page
   :alt: Organization settings page with the organization name and the API Keys, Members, and Pending Invitations tabs.
   :align: center
   :width: 80%

Renaming your organization
--------------------------

You need the **Editor** role.

#. In the sidebar, select **Organization**.

#. Select **Edit Organization**.

#. Enter the new **Name**.

#. Select **Save Organization**.

Switching organizations
-----------------------

If you belong to more than one organization, you work in one at a time.

#. In the header, select the name of the current organization.

#. Find the organization. You can search by name.

#. Select the organization.

Your role can be different in each organization.

.. toctree::
   :maxdepth: 1

   members
   api-keys
