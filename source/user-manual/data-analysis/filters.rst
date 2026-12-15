.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: A filter is an optional asset that checks conditions on an event and discards the events that don't pass. Learn how filters work and where to manage them in this section.

.. _data_analysis_filters:

Filters
=======

A filter is an optional asset that checks conditions on an event without changing it and discards the events that don't pass. It applies to the whole space, not to a single integration. To manage filters, go to **Ruleset management > Overview** and click the **Filters** tab.

There are two types of filters:

#. Pre-filter: Events in this phase are evaluated before decoding and are discarded immediately if they do not meet the filter conditions, avoiding unnecessary decoding. If the pre-filter is not configured, all events proceed to the decoding stage unconditionally.

#. Post-filter: Events in this phase are evaluated after enrichment, or after decoding if enrichment is disabled, and can be discarded if they do not satisfy the post-filter conditions. If post-filter is not configured, all events are forwarded unconditionally.

To create a filter, select the **Draft** or **Standard** space in **Ruleset management > Overview**, click the **Filters** tab, and click **Actions > Create**. Enter a **Name** with the ``filter/<name>/<version>`` pattern, select **Pre-filter** or **Post-filter** in **Type**, write the **Check** expression, and click **Create filter**.
