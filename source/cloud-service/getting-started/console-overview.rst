.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: Learn about the Wazuh Console Overview page, the guided tour, and what the Editor and Viewer roles can do.

Wazuh Console overview
======================

This section shows the Overview page, the guided tour, and what each role can do.

.. _cloud_console_overview_overview_page:

Overview page
-------------

The **Overview** page opens after you log in. It shows your environments, your deployments, and the next steps to take. If you have no environment yet, select **Start free 14-day trial** or **Create environment**.

.. thumbnail:: /images/cloud-service/overview-page.jpg
   :title: Overview page
   :alt: Wazuh Console Overview page with the Welcome message, the sidebar menu, and the options to run Wazuh in the cloud or connect your own Wazuh.
   :align: center
   :width: 80%

Guided tour
-----------

The first time you log in, a short tour shows you the menus.

Use **Next** and **Previous** to move through it. Select **Don't show again** to turn it off.

To see it again, go to **User Settings** > **Personal Details** and select **Restart guide**.

.. thumbnail:: /images/cloud-service/guided-tour.png
   :title: Guided tour
   :alt: First step of the Wazuh Console guided tour, with the Next, Previous, and Don't show again options.
   :align: center
   :width: 80%

.. _cloud_console_overview_roles:

Roles
-----

Each member is an **Editor** or a **Viewer**. Editors can do everything. Viewers can see the organization but can't change it or open the billing pages.

+---------------------------------------------------------------------+------------+------------+
| **Action**                                                          | **Editor** | **Viewer** |
+=====================================================================+============+============+
| View environments, their settings, usage, logs, and AI reports      | Yes        | Yes        |
+---------------------------------------------------------------------+------------+------------+
| See the default credentials and open the Wazuh dashboard of an      | Yes        | Yes        |
| environment                                                         |            |            |
+---------------------------------------------------------------------+------------+------------+
| Create, buy, edit, cancel, or delete environments, and start trials | Yes        | No         |
+---------------------------------------------------------------------+------------+------------+
| Enable or disable AI reports and manage custom DNS                  | Yes        | No         |
+---------------------------------------------------------------------+------------+------------+
| Register, edit, or delete deployments, and assign subscriptions to  | Yes        | No         |
| them                                                                |            |            |
+---------------------------------------------------------------------+------------+------------+
| View subscriptions and invoices, add or delete payment methods, and | Yes        | No         |
| pay or cancel subscriptions                                         |            |            |
+---------------------------------------------------------------------+------------+------------+
| Edit the organization, invite members, and manage API keys          | Yes        | No         |
+---------------------------------------------------------------------+------------+------------+
| Use the **Support** and **Documentation** pages                     | Yes        | Yes        |
+---------------------------------------------------------------------+------------+------------+

To invite members and choose their role, see :doc:`Members and invitations </cloud-service/organization/members>`.
