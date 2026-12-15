.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: Review the logs of your Wazuh Cloud environment in Wazuh Console.

Logs
====

The environment logs record what happens to an environment, such as status, settings, and custom DNS changes.

The Logs card
-------------

The **Logs** card on the details page shows the five latest events, with their time, **Severity**, and description.

Select an event to see its details, or **See more** to see all events.

.. thumbnail:: /images/cloud-service/environment-logs-card.png
   :title: Logs card
   :alt: Logs card of the environment details page with the latest events and the See more button.
   :align: center
   :width: 80%

The Cloud Environment Logs page
-------------------------------

The **Cloud Environment Logs** page lists all events, newest first.

#. Open the details page of the environment.

#. On the **Logs** card, select **See more**.

   .. thumbnail:: /images/cloud-service/cloud-environment-logs-page.png
      :title: Cloud Environment Logs page
      :alt: Cloud Environment Logs page with the Severity and Date range filters and the list of events.
      :align: center
      :width: 80%

Filter by **Severity** or **Date range**. Times are in UTC.

Select a column header to sort, or an event to see its details. Most events explain themselves. **Environment resources scaled** means the resources were resized, and **Environment restored** means a terminated environment was brought back.

Event details
^^^^^^^^^^^^^

The **Event details** dialog shows the full event data in JSON under **Payload**. Support might ask you for it.
