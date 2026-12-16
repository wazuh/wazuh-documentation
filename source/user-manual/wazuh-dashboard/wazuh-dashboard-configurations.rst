.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: Wazuh dashboard configurations for ruleset management, active response, notifications, the AI Assistant, multi-tenancy, custom dashboards, global state data, and WQL.

Wazuh dashboard configurations
==============================

The Wazuh dashboard provides a centralized interface for configuring and managing Wazuh platform components and capabilities. It covers managing log normalization and event-based detection, configuring automated response actions, and integrating Wazuh with third-party notification and orchestration platforms. It also describes multi-tenancy configuration, dashboard customization, data visualization, and the creation of custom dashboards to support security monitoring and analysis.

The following sections cover these configuration and management capabilities:

-  :ref:`Ruleset management <dashboard_configurations_ruleset_management>`: Manage the integrations, decoders, key-value databases (KVDBs), rules, and detectors that normalize logs and detect events.
-  :ref:`Active response <dashboard_configurations_active_response>`: Configure automated response actions that run when security events match a monitor.
-  :ref:`Notifications and alerts <dashboard_configurations_notifications>`: Send alerts to Slack, PagerDuty, Jira, Shuffle, and email through notification channels and alerting monitors.
-  :ref:`AI Assistant <dashboard_configurations_ai_assistant>`: Explore security data with natural language questions in a conversational interface.
-  :ref:`Multi-tenancy <dashboard_configurations_multitenancy>`: Create tenants to save and share index patterns, visualizations, and dashboards with other users.
-  :ref:`Creating custom dashboards <creating_custom_dashboards>`: Build visualizations from Wazuh indices and combine them into custom dashboards.

.. _dashboard_configurations_ruleset_management:

Ruleset management
------------------

**Ruleset management** is a core section of the Wazuh dashboard that provides tools for managing the full lifecycle of log normalization and event-based detection. It centralizes the configuration of integrations, decoders, key-value databases (KVDBs), detection rules, and detectors through a unified interface.

Integrations, decoders, KVDBs, rules, and detectors are organized into :ref:`Spaces <dashboard_configurations_space>`. The Draft, Test, and Custom spaces are user-managed and represent different stages of the content lifecycle, while the Standard space contains the built-in content shipped with Wazuh. Its decoders, KVDBs, and rules are read-only, but you can enable or disable its integrations, change the enrichment and indexing settings, and manage filters.

The **Ruleset management** section on the Wazuh dashboard is organized into the following sections:

-  :ref:`dashboard_configurations_normalization`: Provides visibility and management over the components that are used to parse, enrich, and structure raw log data before detection and analysis. Users can configure and manage integrations, decoders, and the Key-Value database (KVDB) used during log normalization.
-  :ref:`dashboard_configurations_detection`: Provides visibility and management over the rules responsible for generating findings from normalized events processed by the Wazuh normalization engine. Users can configure and manage detection rules and detectors for continuous threat monitoring.
-  :ref:`dashboard_configurations_logtest`: Provides an interactive interface to validate that a specific log event is correctly parsed by active decoders and test detection logic directly from the Wazuh dashboard.

To view the **Ruleset management** dashboard, click **☰** to open the menu and navigate to **Ruleset management** > **Overview**.

.. thumbnail:: /images/wazuh-dashboard/configurations/ruleset-management-overview.png
   :align: center
   :width: 80%
   :title: Ruleset management overview
   :alt: Ruleset management overview

.. _dashboard_configurations_space:

Space
^^^^^

Ruleset management organizes content across four :doc:`spaces </user-manual/data-analysis/space>`. Rules and detectors run on the Wazuh indexer.

Wazuh uses four spaces: **Draft**, **Test**, **Custom**, and **Standard**. The Draft, Test, and Custom spaces are user-managed and represent different stages of the content lifecycle. The Standard space contains default integrations, decoders, and rules maintained by Wazuh Cyber Threat Intelligence (CTI).

+-------------+-----------+-------------------------------------------------------------------+
| Space       | Managed by| Purpose                                                           |
+=============+===========+===================================================================+
| Draft       | User      | An environment where integrations, decoders, rules, and KVDBs are |
|             |           | created and modified. Content in this space is not active in the  |
|             |           | Wazuh normalization engine.                                       |
+-------------+-----------+-------------------------------------------------------------------+
| Test        | User      | Validation environment used to test integrations, decoders, rules,|
|             |           | and KVDBs with sample or live events before deployment. Content   |
|             |           | in this space is loaded into the Wazuh normalization engine for   |
|             |           | testing.                                                          |
+-------------+-----------+-------------------------------------------------------------------+
| Custom      | User      | Production environment containing user-defined content that is    |
|             |           | active and applied to incoming events processed by the Wazuh      |
|             |           | normalization engine.                                             |
+-------------+-----------+-------------------------------------------------------------------+
| Standard    | Wazuh     | Space containing the default integrations, decoders, and rules    |
|             |           | maintained by the Wazuh CTI and distributed through the Wazuh     |
|             |           | indexer. Its decoders and rules are read-only, but you can        |
|             |           | disable integrations and manage filters.                          |
+-------------+-----------+-------------------------------------------------------------------+

User-managed content moves from Draft to Test, and from Test to Custom, through promotion. Each promotion targets the next space in that order.

.. _dashboard_configurations_normalization:

Normalization
^^^^^^^^^^^^^

The **Normalization** section of **Ruleset management** in the Wazuh dashboard provides visibility and management over the components responsible for parsing, enriching, and structuring raw log data before it is used for detection and analysis.

The Normalization section manages the following components:

.. contents::
   :local:
   :depth: 1
   :backlinks: none

.. _dashboard_configurations_integration:

Integration
~~~~~~~~~~~

An integration is the top-level organizational unit in the **Ruleset management** section of the Wazuh dashboard. It groups related decoders and rules that provide support for a specific log source or use case. Each space has a :doc:`policy </user-manual/data-analysis/key-concepts>`, the settings that apply to all the content of that space. The policy sets the root decoder, the first decoder that the Wazuh normalization engine runs on each event in the Test and Custom spaces. Its **Status** setting is on by default and turns event processing for the space on or off.

In the **Ruleset management** section of the Wazuh dashboard, click **Overview** to display the integrations in the space you select in **Space** (Draft, Test, Custom, or Standard), along with their status and associated metadata.

.. thumbnail:: /images/wazuh-dashboard/configurations/integrations-overview.png
   :align: center
   :width: 80%
   :title: Integrations overview
   :alt: Integrations overview

Perform the following steps to create an integration and make it active:

#. In the **Ruleset management** section of the Wazuh dashboard, click **Overview** and select **Draft** in **Space**. Click **Actions** above the integrations table and select **Create**. Enter a **Title**, select a **Category**, enter an **Author**, and click **Create integration**. The Title accepts 2 to 50 lowercase letters, digits, hyphens, and underscores.

   .. thumbnail:: /images/wazuh-dashboard/configurations/create-integration1.png
      :align: center
      :width: 80%
      :title: Create integration
      :alt: Create integration

   .. thumbnail:: /images/wazuh-dashboard/configurations/create-integration.png
      :align: center
      :width: 80%
      :title: Create integration
      :alt: Create integration

#. Create the decoders of the integration. In the **Ruleset management** section of the Wazuh dashboard, navigate to **Decoders** > **Draft** > **Actions** > **Create**. Select the **Integration**, then define the decoder in the **Visual Editor** or the **YAML Editor**. Enter a **Name** in the pattern ``decoder/<NAME>/<VERSION>``, and a **Title**, **Author**, and **Description**. Leave **Parents** empty for the root decoder, and click **Create decoder**.

#. A promotion requires a root decoder in the space. Set it in the policy. On the **Overview** page, select **Draft** in **Space**, click **Space actions** at the top-right corner, and select **Edit**. In the **Edit Draft** flyout, under **Settings**, select the decoder in **Root decoder**, keep **Status** on, and click **Save**.

#. To promote the space, click **Space actions** > **Promote**, review the changes on the **Promote** page, and click **Promote**. Type ``promote`` to confirm, then click **Promote**. User-managed content is promoted sequentially from Draft to Test and from Test to Custom after validation.

   .. thumbnail:: /images/wazuh-dashboard/configurations/edit-draft-root-decoder.png
      :align: center
      :width: 80%
      :title: Edit Draft flyout with a root decoder selected
      :alt: Ruleset management > Overview, Edit Draft flyout for the Draft space with a root decoder selected in Root decoder and Status on

   .. thumbnail:: /images/wazuh-dashboard/configurations/create-integration-actions.png
      :align: center
      :width: 80%
      :title: Create integration
      :alt: Create integration

#. In the **Ruleset management** section of the Wazuh dashboard, click **Log test**. Select **Test** in **Space**, select your integration under **Integration**, paste a sample event in **Log event**, and click **Test**. Content promoted to the Test space can take a few minutes to apply.

.. note::

   A promotion from Draft to Test, or from Test to Custom, includes every pending change in the space: integrations, decoders, KVDBs, rules, and space settings.

.. _dashboard_configurations_decoder:

Decoder
~~~~~~~

A decoder defines how a raw log event is parsed and mapped to normalized fields. Decoders are written in YAML and are validated against the Wazuh normalization engine schema. Each decoder belongs to an integration.

In the **Ruleset management** section of the Wazuh dashboard, navigate to **Decoders** to display the decoders in the space you select in **Space** (Draft, Test, Custom, or Standard).

.. thumbnail:: /images/wazuh-dashboard/configurations/decoders-list.png
   :align: center
   :width: 80%
   :title: Decoders list
   :alt: Decoders list

In the **Ruleset management** section of the Wazuh dashboard, navigate to **Decoders** > **Draft** > **Actions** > **Create** to create custom decoders. In the creation form, select the **Integration**, then define the decoder in the **Visual Editor** or the **YAML Editor**. The **Name** follows the pattern ``decoder/<NAME>/<VERSION>``, and **Title**, **Author**, and **Description** are required. The decoder you use as the root decoder of the space has no parents; other decoders list their parent decoder under **Parents**. Click **Create decoder**.

.. thumbnail:: /images/wazuh-dashboard/configurations/create-decoder.png
   :align: center
   :width: 80%
   :title: Create decoder
   :alt: Create decoder

After creating the custom decoder, go to the **Overview** page, select **Draft** in **Space**, click **Space actions** at the top-right corner, and select **Promote**. User-managed content is promoted sequentially from Draft to Test and from Test to Custom after validation.

KVDB
~~~~

A KVDB (Key-Value Database) is a lookup table that can be referenced in decoder or rule logic to enrich events with additional context (for example, mapping IP addresses to threat categories).

A KVDB holds key-value entries. Each key is a string, and each value is text or JSON. Decoders and rules use the value of an event field, such as an IP address, file hash, user name, or process name, as the key. They use the stored value to enrich the event or to check whether the key exists.

In the **Ruleset management** section of the Wazuh dashboard, navigate to **KVDBs** to display the KVDBs in the space you select in **Space** (Draft, Test, Custom, or Standard).

.. thumbnail:: /images/wazuh-dashboard/configurations/kvdb-list.png
   :align: center
   :width: 80%
   :title: KVDB list
   :alt: KVDB list

To create custom KVDBs, navigate to **Ruleset management** > **KVDBs** in the Wazuh dashboard, select **Draft** in **Space**, and click **Actions** > **Create**. Perform the following steps:

#. Select the **Integration**.
#. Set the KVDB's **Title** and **Author** name.
#. Under **Content**, click **Add**, then enter the key in **Key** and its value in **Value**. The value can be text or JSON.
#. Click **Create KVDB**.

   .. thumbnail:: /images/wazuh-dashboard/configurations/create-kvdb.png
      :align: center
      :width: 80%
      :title: Create KVDB
      :alt: Create KVDB

After creating the custom KVDB, go to the **Overview** page, select **Draft** in **Space**, click **Space actions** at the top-right corner, and select **Promote**. User-managed content is promoted sequentially from Draft to Test and from Test to Custom after validation.

.. _dashboard_configurations_detection:

Detection
^^^^^^^^^

The **Detection** section of **Ruleset management** on the Wazuh dashboard provides visibility and management over the rules responsible for generating findings from normalized events.

This **Detection** section provides the following components:

.. contents::
   :local:
   :depth: 1
   :backlinks: none

.. _dashboard_configurations_detectors:

Detectors
~~~~~~~~~

A detector connects detection rules to a specific data source (an index or alias) and runs continuously to identify security findings. Detectors operate on top of rules that are already active in the Custom or Standard space.

A detector uses the selected data source to determine which events are analyzed by the associated rules. When incoming events match the configured rule conditions, the detector generates findings for further analysis and monitoring. This allows organizations to apply specific detection logic to selected log sources for continuous threat monitoring.

In the **Ruleset management** section of the Wazuh dashboard, navigate to **Detectors** to view all available detectors.

.. thumbnail:: /images/wazuh-dashboard/configurations/detectors-list.png
   :align: center
   :width: 80%
   :title: Detectors list
   :alt: Detectors list

To create a Detector, navigate to **Detectors > Create detector** under the **Ruleset management** section of the Wazuh dashboard and perform the following actions:

#. Under **Detector details**, enter a **Name**.
#. Under **Data source**, select an index or alias in **Select indexes/aliases**.
#. Under **Rules**, click **Custom** in **Space** for your own integrations, or **Standard** for the integrations shipped with Wazuh. Then select an **Integration**.
#. Expand **Selected rules** and turn on the rules that this detector runs. **Manage** opens the **Rules** page in a new tab.
#. Click **Create detector**.

   .. thumbnail:: /images/wazuh-dashboard/configurations/create-detector.png
      :align: center
      :width: 80%
      :title: Create detector
      :alt: Create detector

Once the detector is created, it will start running against the configured data source using the selected rules.

Rules
~~~~~

A detection rule defines the conditions under which the detection engine generates a security finding. Rules operate on fields normalized by decoders and support references to compliance frameworks and the MITRE ATT\&CK framework.

Rules are written in YAML and follow the same promotion lifecycle as integrations and decoders. The Draft, Test, and Custom spaces are user-managed, while the rules of the Standard space are read-only.

In the **Ruleset management** section of the Wazuh dashboard, navigate to **Rules** to display the rules in the space you select in **Space** (Draft, Test, Custom, or Standard).

.. thumbnail:: /images/wazuh-dashboard/configurations/rules-list.png
   :align: center
   :width: 80%
   :title: Rules list
   :alt: Rules list

In the **Ruleset management** section of the Wazuh dashboard, navigate to **Rules** > **Draft** > **Actions** > **Create** to create custom rules. In the creation form, enter the **Rule name** and **Author**, then select the **Integration** and the **Rule level**. Define the match conditions under **Detection**, or switch to the **YAML Editor**. Click **Create rule**.

.. thumbnail:: /images/wazuh-dashboard/configurations/create-rule.png
   :align: center
   :width: 80%
   :title: Create rule
   :alt: Create rule

After creating the custom rules, go to the **Overview** page, select **Draft** in **Space**, click **Space actions** at the top-right corner, and select **Promote**. User-managed content is promoted sequentially from Draft to Test and from Test to Custom after validation.

.. _dashboard_configurations_logtest:

Log test
^^^^^^^^

The Wazuh **Log test** tool provides an interactive interface to validate that a specific log event is correctly parsed by active decoders and test detection logic directly from the Wazuh dashboard.

In the **Ruleset management** section of the Wazuh dashboard, click **Log test**. Select **Test** in **Space**, select your integration under **Integration**, paste a sample event in **Log event**, and click **Test**. **Test Result** shows the normalized event on the **Normalization** tab and the matched rules on the **Detection** tab. Content promoted to the Test space can take a few minutes to apply.

.. thumbnail:: /images/wazuh-dashboard/configurations/log-test.png
   :align: center
   :width: 80%
   :title: Log test tool
   :alt: Log test tool

.. _dashboard_configurations_active_response:

Active Response
---------------

The **Active Response** section on the Wazuh dashboard allows users to configure automated incident response actions triggered by security events that Wazuh indexer detectors match. When an Active Response monitor matches a finding, the Wazuh manager runs a script on the monitored endpoint through the Wazuh agent. The script can block an IP address, disable an account, or take another response action.

Perform the following actions to create an active response.

#. Click **☰** to open the menu and navigate to **Explore** > **Active Responses**. Then click **Create active response**.

   .. thumbnail:: /images/wazuh-dashboard/configurations/create-active-response.png
      :align: center
      :width: 80%
      :title: Create active response
      :alt: Create active response

#. Fill in the configuration form with the following details:

   -  **Name**: A name for this active response, used later when attaching it to a trigger action.
   -  **Description**: An optional field that describes the purpose of the active response.
   -  **Executable**: The active response script or executable that runs when the response fires. The script must already exist on the target Wazuh agent, in ``/var/ossec/active-response/bin`` on Linux endpoints. You don't need to specify the file name extension unless you have multiple scripts sharing the same name.
   -  **Extra arguments**: An optional field where you can specify extra arguments required by the active response script.
   -  **Location**: Specifies where the active response command executes. The available options are:

      -  **All agents**: The active response executes on every agent. Use this option with caution, since an incorrect configuration can affect your whole environment.
      -  **Local**: The active response executes on the agent that generated the alert.
      -  **Defined agent**: It runs the script on a predefined agent, regardless of where the event occurred. Use the **Agent ID** field to specify the Wazuh agent ID of the Wazuh agent that must run the script.

   -  **Type**: Specifies the type of active response that is being created. The available options are:

      -  **Stateful**: A stateful active response reverts or stops its action after a specified period of time.
      -  **Stateless**: This type of active response executes once on the specified endpoint(s) and does not revert to the previous state.

   -  **Stateful timeout**: For stateful active responses, it specifies how long, in seconds, the action lasts before the Wazuh agent reverts it. The default is ``180``. The executable must support reverting its action.

   .. thumbnail:: /images/wazuh-dashboard/configurations/create-active-response2.png
      :align: center
      :width: 80%
      :title: Create active response
      :alt: Create active response

#. Click **Create** to save the configuration.

The active response runs as the action of an **Active Response monitor**. To attach it, navigate to **Explore** > **Alerting** > **Monitors** and click **Create monitor**. Type a **Monitor name** and select **Active Response monitor** in **Monitor type**. Under **Index**, select the findings index to watch, for example ``wazuh-findings-v5-system-activity``. Active Response monitors need a concrete index name, not an index pattern. Define the query, selecting each field from its list, and click **Add trigger**. Type a name in **Trigger name**. Click **Add active response**, type a name in **Action name**, select your active response in **Active response**, and click **Create**.

.. _dashboard_configurations_notifications:

Notifications and alerts
------------------------

External API integrations such as Slack, PagerDuty, Jira, and Shuffle are centrally managed through the Wazuh dashboard using the **Notifications** and **Alerting** plugins. The **Notifications** plugin allows you to define output channels such as Slack, PagerDuty, Jira, or Shuffle, where Wazuh can send messages triggered by system events. The **Alerting** plugin enables the creation of monitors that query Wazuh data and execute actions when specific conditions are met, including sending alerts to the configured notification channels.

These capabilities are built into the Wazuh dashboard, and their availability depends on how the platform is installed and configured. To ensure proper functionality, Wazuh includes a health check mechanism that verifies the presence of the **Notifications** and **Alerting** plugins and confirms that a minimal, working configuration is in place. When both plugins are detected, the system automatically:

-  Checks for the default notification channels of the supported integrations. The Wazuh indexer creates these channels, muted, when it starts.
-  Logs the result of the check in the Wazuh dashboard server logs.

This automation simplifies the setup process and ensures that notifications can be easily configured after installation.

Default notification channels
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

The Wazuh indexer creates the following four channels when it starts, if they do not already exist. The health check only reports whether they exist, and a default channel that you delete comes back when the Wazuh indexer restarts. Each channel is muted and holds placeholder values until you edit it. **Send test message** works only on an unmuted channel. On a muted channel, it is disabled on the channel page, and in the **Edit** form it fails with ``[status_exception] For input string: "LOCKED"``. To send notifications by email, create an email channel as described in **Email**.

.. |slack_channel| replace:: `incoming webhook <https://api.slack.com/messaging/webhooks>`__
.. |pagerduty_channel| replace:: `Events v2 API <https://developer.pagerduty.com/docs/events-api-v2-overview#getting-started>`__
.. |jira_channel| replace:: `REST API <https://support.atlassian.com/atlassian-account/docs/manage-api-tokens-for-your-atlassian-account/>`__
.. |shuffle_channel| replace:: `webhook <https://shuffler.io/docs/triggers#webhook-example>`__

+-----------+-----------------------------------------------------------------------------+
| Channel   | Description                                                                 |
+===========+=============================================================================+
| Slack     | Sends notifications via Slack |slack_channel|.                              |
+-----------+-----------------------------------------------------------------------------+
| PagerDuty | Sends alerts via the |pagerduty_channel|.                                   |
+-----------+-----------------------------------------------------------------------------+
| Jira      | Creates issues via the Jira |jira_channel|.                                 |
+-----------+-----------------------------------------------------------------------------+
| Shuffle   | Triggers Shuffle workflows via |shuffle_channel|.                           |
+-----------+-----------------------------------------------------------------------------+

The channels are named **Slack Channel**, **PagerDuty Channel**, **Jira Channel**, and **Shuffle Channel**.

.. note::

   Security recommendations:

   Treat these URLs and credentials as secrets. Before you unmute a channel, review who can view and edit it.

Default monitors
^^^^^^^^^^^^^^^^

The Monitors list is empty after installation. You create the monitors that send findings to your channels.

You can create monitors under **Explore** > **Alerting** > **Monitors**. For more information about monitor configuration, see `OpenSearch Alerting Monitors Documentation <https://docs.opensearch.org/latest/observing-your-data/alerting/monitors/>`__.

.. _notifications_and_alerting_configuration:

Configuring notifications and alerts
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Notifications and alerts support Slack, PagerDuty, Jira, Shuffle, and Email. Slack, PagerDuty, Jira, and Shuffle have default channels, and you create the Email channel. Follow these steps to configure notifications and alerting for supported channels.

.. contents::
   :local:
   :depth: 1
   :backlinks: none

Slack
~~~~~

Prerequisites
"""""""""""""

This notification channel sends alerts to Slack via an incoming webhook. Create a `Slack webhook <https://api.slack.com/messaging/webhooks>`__ and obtain the webhook URL.

Configure and enable the notification channel and monitor
"""""""""""""""""""""""""""""""""""""""""""""""""""""""""

#. Go to **Explore** > **Notifications** > **Channels** and open **Slack Channel**.

   .. thumbnail:: /images/wazuh-dashboard/configurations/slack-channel.png
      :align: center
      :width: 80%
      :title: Slack Channel
      :alt: Slack Channel

#. Click **Actions** > **Edit**, then enter the `incoming webhook URL <https://api.slack.com/messaging/webhooks>`__ obtained from your Slack workspace in the **Slack webhook URL** field.

#. Save the Slack channel configuration and unmute the channel.

#. Click **Actions** > **Send test message** to validate the channel.

   .. thumbnail:: /images/wazuh-dashboard/configurations/slack-test.png
      :align: center
      :width: 80%
      :title: Slack test message
      :alt: Slack test message

#. Go to **Explore** > **Alerting** > **Monitors** and click **Create monitor** to create a monitor for the findings you want to send to Slack. For an example, see :ref:`Create the alerting monitor <dashboard_notifications_create_monitor>` in the Email section. To start from a ready-made monitor instead, open the unmuted channel and click **Send findings to this channel**. The monitor watches new high and critical findings in all eight ``wazuh-findings-v5-*`` categories. To watch fewer categories, remove indices from **Index**.

   .. thumbnail:: /images/wazuh-dashboard/configurations/slack-monitor.png
      :align: center
      :width: 80%
      :title: Monitors
      :alt: Monitors

#. In the monitor trigger, type a name in **Trigger name**. Click **Add notification**, type a name in **Action name**, and select the Slack channel in **Channel**. Adjust the message subject and message if necessary, then click **Create**. The monitor is enabled when you create it.

   .. thumbnail:: /images/wazuh-dashboard/configurations/slack-add-action.png
      :align: center
      :width: 80%
      :title: Add notification action
      :alt: Add notification action

   .. thumbnail:: /images/wazuh-dashboard/configurations/slack-add-action2.png
      :align: center
      :width: 80%
      :title: Add notification action
      :alt: Add notification action

#. Open **Dashboard management** > **Health Check**. The ``integrations:default-notifications-channels`` check is **green** when all the default notification channels exist.

PagerDuty
~~~~~~~~~

Prerequisites
"""""""""""""

This notification channel sends alerts to PagerDuty via the Events v2 API. Create a `PagerDuty Events v2 integration <https://developer.pagerduty.com/docs/events-api-v2-overview>`__ and obtain your Integration Key.

Configure and enable the notification channel and monitor
"""""""""""""""""""""""""""""""""""""""""""""""""""""""""

#. Go to **Explore** > **Notifications** > **Channels** and open **PagerDuty Channel**.

   .. thumbnail:: /images/wazuh-dashboard/configurations/pagerduty-channel.png
      :align: center
      :width: 80%
      :title: PagerDuty Channel
      :alt: PagerDuty Channel

#. Click **Actions** > **Edit**, leave the default URL, and enter your Integration Key as the ``X-Routing-Key`` value.

   .. thumbnail:: /images/wazuh-dashboard/configurations/pagerduty-edit.png
      :align: center
      :width: 80%
      :title: Edit PagerDuty channel
      :alt: Edit PagerDuty channel

#. Save the PagerDuty channel configuration and unmute the channel.

#. Go to **Explore** > **Alerting** > **Monitors** and click **Create monitor** to create a monitor for the findings you want to send to PagerDuty. For an example, see :ref:`Create the alerting monitor <dashboard_notifications_create_monitor>` in the Email section. To start from a ready-made monitor instead, open the unmuted channel and click **Send findings to this channel**. The monitor watches new high and critical findings in all eight ``wazuh-findings-v5-*`` categories. To watch fewer categories, remove indices from **Index**.

   .. thumbnail:: /images/wazuh-dashboard/configurations/pagerduty-monitor.png
      :align: center
      :width: 80%
      :title: Monitors
      :alt: Monitors

#. In the monitor trigger, type a name in **Trigger name**. Click **Add notification**, type a name in **Action name**, and select the PagerDuty channel in **Channel**. Adjust the message if necessary, then click **Create**. The monitor is enabled when you create it.

   .. thumbnail:: /images/wazuh-dashboard/configurations/pagerduty-add-action.png
      :align: center
      :width: 80%
      :title: Add notification action
      :alt: Add notification action

   .. thumbnail:: /images/wazuh-dashboard/configurations/pagerduty-add-action2.png
      :align: center
      :width: 80%
      :title: Add notification action
      :alt: Add notification action

#. Open **Dashboard management** > **Health Check**. The ``integrations:default-notifications-channels`` check is **green** when all the default notification channels exist.

Jira
~~~~

Prerequisites
"""""""""""""

This notification channel sends alerts to Jira using a Jira API token. To configure it, obtain your Jira instance URL and generate a `Jira API token <https://support.atlassian.com/atlassian-account/docs/manage-api-tokens-for-your-atlassian-account/>`__. Use a Base64-encoded ``email:api_token`` string in the Authorization header.

Configure and enable the notification channel
"""""""""""""""""""""""""""""""""""""""""""""

#. Go to **Explore** > **Notifications** > **Channels** and open **Jira Channel**.

   .. thumbnail:: /images/wazuh-dashboard/configurations/jira-channel.png
      :align: center
      :width: 80%
      :title: Jira Channel
      :alt: Jira Channel

#. Click **Actions** > **Edit**. Enter your Jira instance URL in **Webhook URL**, and enter ``Basic <BASE64_EMAIL_API_TOKEN>`` as the ``Authorization`` header value. Replace <BASE64_EMAIL_API_TOKEN> with the Base64 encoding of ``<JIRA_EMAIL>:<JIRA_API_TOKEN>``.

   .. thumbnail:: /images/wazuh-dashboard/configurations/jira-edit.png
      :align: center
      :width: 80%
      :title: Edit Jira channel
      :alt: Edit Jira channel

#. Save the Jira channel configuration and unmute the channel.

#. Go to **Explore** > **Alerting** > **Monitors** and click **Create monitor** to create a monitor for the findings you want to send to Jira. For an example, see :ref:`Create the alerting monitor <dashboard_notifications_create_monitor>` in the Email section. To start from a ready-made monitor instead, open the unmuted channel and click **Send findings to this channel**. The monitor watches new high and critical findings in all eight ``wazuh-findings-v5-*`` categories. To watch fewer categories, remove indices from **Index**.

   .. thumbnail:: /images/wazuh-dashboard/configurations/jira-monitor.png
      :align: center
      :width: 80%
      :title: Monitors
      :alt: Monitors

#. In the monitor trigger, type a name in **Trigger name**. Click **Add notification**, type a name in **Action name**, and select the Jira channel in **Channel**. Adjust the message to match your Jira instance, then click **Create**. The monitor is enabled when you create it.

   .. thumbnail:: /images/wazuh-dashboard/configurations/jira-add-action.png
      :align: center
      :width: 80%
      :title: Add notification action
      :alt: Add notification action

   .. thumbnail:: /images/wazuh-dashboard/configurations/jira-add-action2.png
      :align: center
      :width: 80%
      :title: Add notification action
      :alt: Add notification action

#. Open **Dashboard management** > **Health Check**. The ``integrations:default-notifications-channels`` check is **green** when all the default notification channels exist.

Shuffle
~~~~~~~

Prerequisites
"""""""""""""

This notification channel sends alerts to Shuffle via the Shuffle webhook URL. Create a `Shuffle workflow webhook URL <https://shuffler.io/docs/triggers#webhook-example>`__ and obtain the Webhook URL.

Configure and enable the notification channel
"""""""""""""""""""""""""""""""""""""""""""""

#. Go to **Explore** > **Notifications** > **Channels** and open **Shuffle Channel**.

   .. thumbnail:: /images/wazuh-dashboard/configurations/shuffle-channel.png
      :align: center
      :width: 80%
      :title: Shuffle Channel
      :alt: Shuffle Channel

#. Click **Actions** > **Edit** and enter the webhook URL of your Shuffle workflow in **Webhook URL**.

   .. thumbnail:: /images/wazuh-dashboard/configurations/shuffle-edit.png
      :align: center
      :width: 80%
      :title: Edit Shuffle channel
      :alt: Edit Shuffle channel

#. Save the Shuffle channel configuration and unmute the channel. Then click **Actions** > **Send test message** to validate the channel.

#. Go to **Explore** > **Alerting** > **Monitors** and click **Create monitor** to create a monitor for the findings you want to send to Shuffle. For an example, see :ref:`Create the alerting monitor <dashboard_notifications_create_monitor>` in the Email section. To start from a ready-made monitor instead, open the unmuted channel and click **Send findings to this channel**. The monitor watches new high and critical findings in all eight ``wazuh-findings-v5-*`` categories. To watch fewer categories, remove indices from **Index**.

   .. thumbnail:: /images/wazuh-dashboard/configurations/shuffle-monitor.png
      :align: center
      :width: 80%
      :title: Monitors
      :alt: Monitors

#. In the monitor trigger, type a name in **Trigger name**. Click **Add notification**, type a name in **Action name**, and select the Shuffle channel in **Channel**. Adjust the message if necessary, then click **Create**. The monitor is enabled when you create it.

   .. thumbnail:: /images/wazuh-dashboard/configurations/shuffle-add-action.png
      :align: center
      :width: 80%
      :title: Add notification action
      :alt: Add notification action

   .. thumbnail:: /images/wazuh-dashboard/configurations/shuffle-add-action2.png
      :align: center
      :width: 80%
      :title: Add notification action
      :alt: Add notification action

#. Open **Dashboard management** > **Health Check**. The ``integrations:default-notifications-channels`` check is **green** when all the default notification channels exist.

Email
~~~~~

Prerequisites
"""""""""""""

This notification channel sends alerts via a configured SMTP sender to the recipient email address based on the configured alert monitor. To configure email alerting, follow the steps below.

Configure the SMTP sender
"""""""""""""""""""""""""

The SMTP sender defines the mail server that sends the notifications.

#. Click the menu icon, then navigate to **Explore** > **Notifications**.
#. Click **Email senders** > **Create SMTP sender**.
#. Type a unique name in **Sender name**.
#. Type the address that sends the notifications in **Email address**.
#. Type the hostname or IP address of your SMTP server in **Host**.
#. Type the port of your SMTP server in **Port**. For example, type ``465`` for SSL/TLS or ``587`` for STARTTLS.
#. Select an **Encryption method**.
#. Click **Create**.

   .. thumbnail:: /images/wazuh-dashboard/configurations/email-smtp-sender.png
      :align: center
      :width: 80%
      :title: Configure the SMTP sender
      :alt: Configure the SMTP sender

.. note::

   SSL/TLS and STARTTLS require you to add the sender account credentials to the Wazuh indexer keystore.

To add the credentials, run these commands as root on every Wazuh indexer node. Replace ``<SENDER_NAME>`` with the name of the SMTP sender, ``<SMTP_USERNAME>`` and ``<SMTP_PASSWORD>`` with the sender account credentials, ``<WAZUH_INDEXER_IP>`` with the Wazuh indexer IP address, and ``<ADMIN_PASSWORD>`` with the ``WAZUH_INDEXER_ADMIN_PASSWORD`` value in ``/etc/wazuh-indexer/export/credentials.env``.

.. code-block:: console
   :emphasize-lines: 1,2,5

   # echo -n '<SMTP_USERNAME>' | /usr/share/wazuh-indexer/bin/opensearch-keystore add --stdin --force opensearch.notifications.core.email.<SENDER_NAME>.username
   # echo -n '<SMTP_PASSWORD>' | /usr/share/wazuh-indexer/bin/opensearch-keystore add --stdin --force opensearch.notifications.core.email.<SENDER_NAME>.password
   # chown root:wazuh-indexer /etc/wazuh-indexer/opensearch.keystore
   # chmod 0640 /etc/wazuh-indexer/opensearch.keystore
   # curl -k -u admin:<ADMIN_PASSWORD> -X POST "https://<WAZUH_INDEXER_IP>:9200/_nodes/reload_secure_settings"

The ``opensearch-keystore`` tool saves the keystore with the owner ``root:root``. The ``chown`` and ``chmod`` commands give the Wazuh indexer read access to it again. Otherwise, the reload fails with ``access_denied_exception``, and the Wazuh indexer does not start on its next restart. The last command loads the credentials without a restart.

The **Encryption method** field offers three options:

+----------------+-----------------------------------------------------------------------------+
| Option         | Description                                                                 |
+================+=============================================================================+
| **SSL/TLS**    | Encrypts the connection to the SMTP server. Use this option when your       |
|                | server supports implicit TLS, usually on port ``465``.                      |
+----------------+-----------------------------------------------------------------------------+
| **STARTTLS**   | Upgrades a plain connection to an encrypted one. Use this option when your  |
|                | server supports STARTTLS, usually on port ``587``.                          |
+----------------+-----------------------------------------------------------------------------+
| **None**       | Sends mail without encryption. Use this option only in a test environment,  |
|                | because it does not protect the credentials or the message content.         |
+----------------+-----------------------------------------------------------------------------+


Configure the recipient group
"""""""""""""""""""""""""""""

The recipient group defines who receives the email notifications.

#. Click the menu icon, then navigate to **Explore** > **Notifications**.
#. Click **Email recipient groups** > **Create recipient group**.
#. Type a name for the group in **Name**.
#. Describe the purpose of the group in **Description**. This field is optional.
#. Type one or more email addresses in **Emails**. For example, add the address of your data protection officer.
#. Click **Create**.

   .. thumbnail:: /images/wazuh-dashboard/configurations/email-recipient-group.png
      :align: center
      :width: 80%
      :title: Configure the recipient group
      :alt: Configure the recipient group

.. note::

   You can also add recipient addresses directly to the channel. A recipient group is useful when you send notifications to the same addresses from more than one channel.

Configure the email channel
"""""""""""""""""""""""""""

The email channel binds the sender and the recipients. The alerting monitor sends its notifications to this channel.

#. Click the menu icon, then navigate to **Explore** > **Notifications**.
#. Click **Channels** > **Create channel**.
#. Type a name for the channel in **Name**.
#. Describe the purpose of the channel in **Description**. This field is optional.
#. Select **Email** in **Channel type**. You cannot change the channel type after you create the channel.
#. Select **SMTP sender** in **Sender type**.
#. Select the sender you created in **SMTP sender**.
#. Select the recipient group you created in **Default recipients**. You can also type an email address directly.
#. Click **Send test message** to confirm the configuration. A success message confirms that the channel works.
#. Click **Create**.

   .. thumbnail:: /images/wazuh-dashboard/configurations/email-channel.png
      :align: center
      :width: 80%
      :title: Configure the email channel
      :alt: Configure the email channel

The **Sender type** field offers two options:

+------------------+-----------------------------------------------------------------------------+
| Option           | Description                                                                 |
+==================+=============================================================================+
| **SMTP sender**  | Uses your own SMTP server. Use this option in most environments.            |
+------------------+-----------------------------------------------------------------------------+
| **SES sender**   | Uses Amazon Simple Email Service (SES). Use this option when you run Wazuh  |
|                  | on Amazon Web Services (AWS) and send mail through SES. An SES sender needs |
|                  | an AWS region and a role Amazon Resource Name (ARN) instead of a host and   |
|                  | port.                                                                       |
+------------------+-----------------------------------------------------------------------------+


.. _dashboard_notifications_create_monitor:

Create the alerting monitor
"""""""""""""""""""""""""""

An alerting monitor queries Wazuh data and runs actions when specific conditions are met, including sending notifications to the configured channels. For the configuration below, we create an alerting monitor that watches your findings for failed authentication attempts. When the monitor detects a match, it triggers the action that sends the email.

#. Click the menu icon, then navigate to **Explore** > **Alerting**.
#. Switch to the **Monitors** tab and click **Create monitor**.
#. Type a name for the monitor in **Monitor name**.
#. Select **Per document monitor** in **Monitor type**.
#. Select **Visual editor** in **Monitor defining method**.
#. Set **Frequency** to **By interval** and set **Run every** to ``1`` minute under **Schedule**.
#. Under **Select data**, select ``wazuh-findings-v5-system-activity`` in **Index**.
#. Under **Query**, in **Query name**, type a name.
#. Set the query condition. In **Field**, select ``event.action``. In the operator list, select **is**. In the value field, type ``authentication-failure``.
#. Click **Add trigger** under **Triggers**.
#. Type a name in **Trigger name**.
#. Select a level in **Severity level**. Level ``1`` is the highest.
#. Under **Trigger conditions**, in **Specify queries or tags**, select the name of the query.
#. Click **Add notification** under **Actions**.
#. Type a name in **Action name**.
#. Select the email channel you created in **Channel**.
#. Type a subject such as ``Wazuh alert - failed authentication`` in **Message subject**.
#. In **Message**, type the notification body. You can embed variables with Mustache templates.

   .. code-block:: none

      A failed authentication attempt was detected on a monitored endpoint.

      Trigger: {{ctx.trigger.name}}
      Severity: {{ctx.trigger.severity}}
      Monitor: {{ctx.monitor.name}}
      Detected between {{ctx.periodStart}} and {{ctx.periodEnd}} UTC.

      Review the finding in the Wazuh dashboard for the source IP, user, and host details.

#. Select **Per alert** in **Perform action**.
#. Click **Send test message** to confirm the action. A test email arrives at the recipient address.
#. Click **Create**.

   .. thumbnail:: /images/wazuh-dashboard/configurations/email-alerting-monitor.png
      :align: center
      :width: 80%
      :title: Create the alerting monitor
      :alt: Create the alerting monitor

   .. thumbnail:: /images/wazuh-dashboard/configurations/email-alerting-monitor-select-data.png
      :align: center
      :width: 80%
      :title: Select data and Query
      :alt: Select data and Query sections of the alerting monitor, with wazuh-findings-v5-system-activity as the index and the event.action is authentication-failure query condition

   .. thumbnail:: /images/wazuh-dashboard/configurations/email-alerting-monitor-trigger.png
      :align: center
      :width: 80%
      :title: Trigger
      :alt: Triggers section of the alerting monitor with the Failed authentication trigger, its severity level, and its trigger condition

   .. thumbnail:: /images/wazuh-dashboard/configurations/email-alerting-monitor-action.png
      :align: center
      :width: 80%
      :title: Action
      :alt: Actions section of the alerting monitor with the email channel, the message subject, the message body, and Per alert selected in Perform action

   .. thumbnail:: /images/wazuh-dashboard/configurations/email-alerting-monitor-created.png
      :align: center
      :width: 80%
      :title: Alerting monitor created
      :alt: Overview page of the created alerting monitor, showing its monitor details, the trigger, and the history

The **Monitor type** field offers these options:

+----------------------------+----------------------------------------------------------------------+
| Option                     | Description                                                          |
+============================+======================================================================+
| **Per document monitor**   | Generates an alert for each document that matches the query. Use     |
|                            | this option to alert on each failed authentication finding.          |
+----------------------------+----------------------------------------------------------------------+
| **Per query monitor**      | Runs a query and generates an alert when the results match the       |
|                            | trigger criteria. Use this option to alert when failed               |
|                            | authentications exceed a threshold in a time window, such as a brute |
|                            | force attempt.                                                       |
+----------------------------+----------------------------------------------------------------------+


The **Perform action** field controls how often Wazuh sends the notification:

+---------------------+-----------------------------------------------------------------------------+
| Option              | Description                                                                 |
+=====================+=============================================================================+
| **Per alert**       | Sends one email for each matching finding. Use this option to notify on     |
|                     | every failed authentication.                                                |
+---------------------+-----------------------------------------------------------------------------+
| **Per execution**   | Sends one email for each monitor run, regardless of how many findings       |
|                     | match. Use this option to receive a single summary notification for each    |
|                     | interval.                                                                   |
+---------------------+-----------------------------------------------------------------------------+


.. note::

   On a busy endpoint, the **Per alert** option can generate frequent emails. To reduce the volume, use a **Per query monitor** with a threshold instead. See :ref:`dashboard_notifications_threshold_monitor`.

.. note::

   The **Monitor defining method** offers two options. The **Visual editor** lets you build the query with fields and values. The **Extraction query editor** lets you write the query in raw query syntax. Use the extraction query editor for conditions that the visual editor cannot express.

.. thumbnail:: /images/wazuh-dashboard/configurations/email-sample-alert.png
   :align: center
   :width: 80%
   :title: Sample email alert notification
   :alt: Sample email alert notification

The email identifies the trigger, the severity, the monitor, and the detection window. To view more details, such as the source IP address, the recipient opens the finding on the Wazuh dashboard.

.. thumbnail:: /images/wazuh-dashboard/configurations/email-alert-finding.png
   :align: center
   :width: 80%
   :title: Email notification dashboard findings
   :alt: Email notification dashboard findings

.. _dashboard_notifications_threshold_monitor:

Send a notification when failures exceed a threshold
""""""""""""""""""""""""""""""""""""""""""""""""""""

A per query monitor counts the findings that match a filter in a time window, and notifies when the count passes a threshold. The following monitor sends a notification when more than five failed authentications occur in 10 minutes. With throttling on, it sends at most one notification every 10 minutes while the count stays above five.

#. Click the menu icon, then navigate to **Explore** > **Alerting**. On the **Monitors** tab, click **Create monitor**.
#. Type a name in **Monitor name**, select **Per query monitor** in **Monitor type**, and select **Visual editor** in **Monitor defining method**.
#. Under **Select data**, type ``wazuh-findings-v5-system-activity`` in **Indexes** and press Enter. In **Time field**, type ``@timestamp`` and select it.
#. Under **Query**, set **Time range for the last** to ``10`` minute(s). In **Data filter**, click **Add filter**, select ``event.action``, **is**, and type ``authentication-failure``.
#. Click **Add trigger**. Type a name in **Trigger name**. In **Trigger condition**, select **IS ABOVE** and type ``5``.
#. Click **Add notification**. Type a name in **Action name** and select your channel in **Channel**. Under **Throttling**, select **Enable action throttling** and set **Throttle actions to only trigger every** to ``10`` minutes. Click **Create**.

.. _dashboard_configurations_ai_assistant:

AI Assistant
------------

The Wazuh AI Assistant provides a conversational interface for exploring security data using natural language from the Wazuh dashboard. Analysts can ask questions about vulnerabilities, security findings, and agent activity. The AI Assistant provides written responses and structured results that link to Discover for further investigation. Conversations are saved, allowing analysts to revisit previous queries and continue their investigations.

The AI Assistant supports multiple model providers. You can configure an OpenAI-compatible service or Anthropic. You can also configure field policies to anonymize or exclude specific finding fields before data is sent to the configured provider. Privacy mode can be enforced by default across the cluster or controlled by individual users for each conversation.

Perform the following actions to configure the AI Assistant.

#. Click **☰** to open the menu and navigate to **Home** > **AI Assistant**. Under the **Settings** tab, click **Add provider** to set up an AI Assistant provider.

   .. thumbnail:: /images/wazuh-dashboard/configurations/ai-assistant-add-provider.png
      :align: center
      :width: 80%
      :title: Add an AI Assistant provider
      :alt: Add an AI Assistant provider

#. Fill in the configuration form with the following details:

   -  **Provider type**: Select a provider type. The available options are:

      -  OpenAI-compatible (OpenAI, Gemini, Ollama, and LM Studio)
      -  Anthropic (Claude)

   -  **Name**: A name for the provider.
   -  **API key**: The API key for the provider. It is required for Anthropic and optional for a local OpenAI-compatible endpoint without authentication.
   -  **Endpoint URL**: The endpoint URL of the provider. This field is required.
   -  **Model**: The model the AI Assistant uses. This field is required. It must support tool calling, also called function calling, because the AI Assistant reads Wazuh data through tool calls. A model without tool calling answers with invented data.

   .. thumbnail:: /images/wazuh-dashboard/configurations/ai-assistant-provider-form.png
      :align: center
      :width: 80%
      :title: Configure the AI Assistant provider
      :alt: Configure the AI Assistant provider

#. Click **Save & test** to add the AI Assistant provider. The **Status** column of the provider list shows the result of a connection test. The Wazuh dashboard runs this test each time you open the list, and again when you click **Test** or **Test all**. **OK** and **Slow** give the time to the first response, and **Slow** starts at 5 seconds. **Failed** and **Could not verify** mark a test that failed. To read the cause, expand the provider row and read **Reason**. A passing test shows only that the endpoint answers. To confirm that the provider works, ask a question in the **Chat** tab.

   .. note::

      The Wazuh dashboard encrypts provider API keys with ``wazuh_ai_assistant.encryptionKey`` from its keystore. It generates this key at installation, and again at startup if the key is missing. Without the key, the provider form refuses to save an API key. To check that the key exists, run ``/usr/share/wazuh-dashboard/bin/opensearch-dashboards-keystore list --allow-root`` as root. If you change the key, the Wazuh dashboard can no longer decrypt the saved API keys, and you must enter them again.

      Each Wazuh dashboard node generates its own key. With several Wazuh dashboard nodes on the same Wazuh indexer, a node can't decrypt the API keys saved from another node. Give every node the same key. Generate one key with ``openssl rand -base64 32``. On every node, run ``echo '<KEY>' | OSD_PATH_CONF=/etc/wazuh-dashboard /usr/share/wazuh-dashboard/bin/opensearch-dashboards-keystore --allow-root add wazuh_ai_assistant.encryptionKey --stdin --force`` as root. Then run ``chown root:wazuh-dashboard /etc/wazuh-dashboard/opensearch_dashboards.keystore`` and ``chmod 640 /etc/wazuh-dashboard/opensearch_dashboards.keystore``, and restart the Wazuh dashboard. Enter the API keys again after the change.

   .. thumbnail:: /images/wazuh-dashboard/configurations/ai-assistant-save-provider.png
      :align: center
      :width: 80%
      :title: Save the AI Assistant provider
      :alt: Save the AI Assistant provider

   In ``/etc/wazuh-dashboard/opensearch_dashboards.yml``, ``wazuh_ai_assistant.enabled`` turns the AI Assistant on or off. The default is ``true``. When ``wazuh_ai_assistant.settingsReadOnly`` is ``true``, providers and settings are locked, and every change returns a ``403`` error. The default is ``false``.

   The ``wazuh_ai_assistant.outOfCreditsMessage`` setting replaces the chat error shown when a provider reports that it is out of credits. It accepts a Markdown link. It is unset by default, which keeps the message of the provider.

#. Configure the privacy settings to control how security data is handled before it is sent to the configured AI provider:

   -  **Enable privacy mode by default**: Enables privacy mode by default for AI Assistant conversations. When enabled, configured fields containing sensitive information are anonymized or excluded before data is sent to the AI provider. This option is off by default. With privacy mode off, the AI Assistant sends hostnames, IP addresses, user names, and finding text as they are, and drops only the fields set to **Never send**.
   -  **Allow users to override privacy mode from the chat page**: Allows users to enable or disable privacy mode for individual conversations from the AI Assistant chat page. Disable this option to enforce the default privacy mode setting for all users. This option is on by default.
   -  **Field policy**: Sets what the AI provider receives for each field. **Allow** sends the value, and privacy mode still pseudonymizes known identifiers in it. **Anonymize** sends a pseudonym while privacy mode is on, and the real value while it is off. **Never send** drops the field in both modes.
   -  **Per-provider override**: Sets privacy mode for each provider to **On**, **Off**, or **Use global default**. For example, anonymize the data sent to hosted providers and send raw data to a local model. Providers set to **Use global default** follow **Enable privacy mode by default**.

   .. thumbnail:: /images/wazuh-dashboard/configurations/ai-assistant-privacy-settings.png
      :align: center
      :width: 80%
      :title: Configure the AI Assistant privacy settings
      :alt: Configure the AI Assistant privacy settings

#. Click **Save changes** to save the privacy configuration.

#. Configure the conversation history settings to control how long saved AI Assistant conversations are retained. The value is in days, and the default is 7. Set the value to ``0`` to retain saved conversations indefinitely. Click **Save conversation history settings** to apply the configuration.

   The Wazuh indexer writes the default ``ai-assistant-sessions-policy`` ISM policy again at every start. A changed value returns to 7 days after a Wazuh indexer restart. To keep your value, set ``min_index_age`` of the delete transition in ``/etc/wazuh-indexer/wazuh-indexer-setup/ai-assistant-sessions-policy.json`` on the Wazuh indexer, such as ``30d``. Then replace the default policy, as :ref:`Customizing index templates and ISM policies <wazuh_indexer_setup_customizing_templates>` in the Wazuh indexer documentation describes.

   .. thumbnail:: /images/wazuh-dashboard/configurations/ai-assistant-conversation-history.png
      :align: center
      :width: 80%
      :title: Configure the AI Assistant conversation history
      :alt: Configure the AI Assistant conversation history

In the **Chat** tab, analysts can ask questions about vulnerabilities, security findings, and agent activity using natural language. In the example below, we queried the AI Assistant to identify disconnected Wazuh agents. The AI Assistant summarizes the response and displays the matching agent information in a structured results table for further investigation.

.. thumbnail:: /images/wazuh-dashboard/configurations/ai-assistant-chat.png
   :align: center
   :width: 80%
   :title: AI Assistant chat
   :alt: AI Assistant chat

.. _dashboard_configurations_ai_assistant_permissions:

AI Assistant permissions
^^^^^^^^^^^^^^^^^^^^^^^^

The AI Assistant runs every request with the permissions of the logged-in user. Every user has the ``wazuh_ai_assistant`` role, which gives access to their own conversations. To use the AI Assistant, a user also needs the permissions in the following table. The ``admin`` user has all of them. To grant them to another user, create a role with these permissions in **Indexer management** > **Users and data access** > **Roles** and map the user to it.

+-----------------------------+---------------------------------------------------------+-------------------------------------------------+
| **Task**                    | **Cluster permissions**                                 | **Index permissions**                           |
+=============================+=========================================================+=================================================+
| Chat                        | ``plugin:wazuh/ai_assistant/settings/read``,            | None                                            |
|                             | ``cluster:admin/opendistro/ism/policy/get``             |                                                 |
+-----------------------------+---------------------------------------------------------+-------------------------------------------------+
| Manage providers and        | ``plugin:wazuh/ai_assistant/settings/read``,            | None                                            |
| privacy settings            | ``plugin:wazuh/ai_assistant/settings/write``,           |                                                 |
|                             | ``cluster:admin/opendistro/ism/policy/get``             |                                                 |
+-----------------------------+---------------------------------------------------------+-------------------------------------------------+
| Change the conversation     | The permissions to manage providers, plus               | ``indices:admin/opensearch/ism/managedindex``   |
| history retention           | ``cluster:admin/opendistro/ism/policy/write`` and       | on ``wazuh-ai-assistant-sessions*`` and         |
|                             | ``cluster:admin/opendistro/ism/managedindex/change``    | ``.ds-wazuh-ai-assistant-sessions-*``           |
+-----------------------------+---------------------------------------------------------+-------------------------------------------------+

Error messages in the Wazuh dashboard name the ``cluster:admin/ai_assistant/settings/read`` action. The ``plugin:wazuh/ai_assistant/settings/read`` action group contains it, so you can use either one in a role.

.. _dashboard_configurations_multitenancy:

Multi-tenancy
-------------

Tenants in the Wazuh dashboard are containers for saving index patterns, visualizations, dashboards, and other objects. Tenants are useful for safely sharing your work with other users. You can control which roles have access to a tenant and whether those roles have read or write access. By default, all Wazuh dashboard users have access to two independent tenants, Global and Private. Administrators can also create custom tenants. The tenant types are the following:

-  Global: This tenant is shared between every Wazuh dashboard user.
-  Private: This tenant belongs to one user, and only that user can see it. It has its own index patterns, visualizations, and dashboards, separate from the ones in the Global tenant.
-  Custom: Administrators can create custom tenants and assign them to specific roles. Once created, these tenants can then provide spaces for specific groups of users.

Configuring multi-tenancy
^^^^^^^^^^^^^^^^^^^^^^^^^

Follow the instructions below on the Wazuh dashboard to enable multi-tenancy.

#. Edit ``/etc/wazuh-dashboard/opensearch_dashboards.yml``, set ``opensearch_security.multitenancy.enabled: true``, and restart the Wazuh dashboard with ``systemctl restart wazuh-dashboard``.

#. Navigate to **Indexer management** > **Users and data access** > **Tenants** and click **Configure tenancy**.

   .. thumbnail:: /images/wazuh-dashboard/configurations/configure-tenancy.png
      :align: center
      :width: 80%
      :title: Configure tenancy
      :alt: Configure tenancy

#. Under **Tenancy**, select the **Enabled** checkbox. Click **Save Changes**.

   .. thumbnail:: /images/wazuh-dashboard/configurations/enable-tenancy.png
      :align: center
      :width: 80%
      :title: Enable tenancy
      :alt: Enable tenancy

#. In the **Make changes to tenancy?** dialog, select the **Enable Tenancy** checkbox, then click **Apply changes**.

   .. thumbnail:: /images/wazuh-dashboard/configurations/apply-tenancy.png
      :align: center
      :width: 80%
      :title: Apply tenancy changes
      :alt: Apply tenancy changes

The configuration above adds the options to switch tenants on the Wazuh dashboard.

.. thumbnail:: /images/wazuh-dashboard/navigating/select-tenant-1.png
   :title: Tenant selection dropdown
   :alt: Tenant selection dropdown
   :align: center
   :width: 80%

.. thumbnail:: /images/wazuh-dashboard/navigating/select-tenant-2.png
   :title: Tenant selection options
   :alt: Tenant selection options
   :align: center
   :width: 80%

Click the user avatar, then click **Switch tenants**. Select a tenant in **Select your tenant** and click **Confirm**. To select a custom tenant, select **Choose from custom** and select the tenant in **Select a custom tenant**.

Creating a custom tenant
^^^^^^^^^^^^^^^^^^^^^^^^

Create a tenant for a team, then give a role access to it. Enable multi-tenancy first, as described in the previous steps.

#. Navigate to **Indexer management** > **Users and data access** > **Tenants**. On the **Manage** tab, click **Create tenant**.

   .. thumbnail:: /images/wazuh-dashboard/configurations/custom-tenant-tenants-list.png
      :align: center
      :width: 80%
      :title: Tenants page
      :alt: Indexer management > Users and data access > Tenants, Manage tab, listing the Global, Private, and admin_tenant tenants with the Create tenant button

#. Type the tenant name in **Name** and an optional description in **Description**, then click **Create**.

   .. thumbnail:: /images/wazuh-dashboard/configurations/custom-tenant-create-tenant.png
      :align: center
      :width: 80%
      :title: Create tenant
      :alt: Create tenant dialog with team-a in Name and Tenant for team A in Description

#. Navigate to **Indexer management** > **Users and data access** > **Roles**. Click **Create role**, or select one of your roles and click **Actions** > **Edit**.

#. Under **Tenant permissions**, select the tenant in **Tenant**, then select **Read and Write** or **Read only**. Click **Create**, or **Update** for an existing role.

   .. thumbnail:: /images/wazuh-dashboard/configurations/custom-tenant-role-tenant-permissions.png
      :align: center
      :width: 80%
      :title: Tenant permissions of a role
      :alt: Edit role page with the team-a tenant selected under Tenant permissions and Read and Write permissions

On the **Mapped users** tab of the role, click **Manage mapping** to add users. These users can then select the tenant in **Switch tenants**.

.. thumbnail:: /images/wazuh-dashboard/configurations/custom-tenant-select-custom-tenant.png
   :align: center
   :width: 80%
   :title: Select your tenant
   :alt: Select your tenant dialog with Choose from custom selected and team-a listed in Select a custom tenant

.. _dashboard_configurations_blocking_cross_site_loads:

Blocking cross-site loads
-------------------------

The ``wazuh.blockCrossSiteLoads`` setting in ``/etc/wazuh-dashboard/opensearch_dashboards.yml`` stops pages of other origins, sibling hosts on the same site included, from loading the Wazuh dashboard in the background. It's true by default. Every response then carries the ``Cross-Origin-Resource-Policy: same-origin`` header, and requests that a page of another origin sends, such as images, scripts, and frames, get a 403 response. Links, bookmarks, redirects, and single sign-on logins still work. So do clients that send no ``Sec-Fetch-*`` headers, such as ``curl``, API scripts, and load balancer health checks. Content that the Wazuh dashboard loads from other servers, such as map tiles or a custom logo, isn't affected. The ``server.customResponseHeaders`` setting can't override the ``Cross-Origin-Resource-Policy`` header, so this setting is the only way to turn it off. Set ``wazuh.blockCrossSiteLoads: false`` and restart the Wazuh dashboard when another site must load Wazuh dashboard images or call it through ``server.cors``. Do the same when another site embeds the Wazuh dashboard in an iframe through a reverse proxy that removes the ``X-Frame-Options`` header.

.. _dashboard_configurations_session_timeout:

Session inactivity timeout
--------------------------

The session inactivity timeout is how long a Wazuh dashboard session stays open without user activity. When it runs out, the next request takes the user to the login page. The default is 15 minutes. Administrators can change it from the Wazuh dashboard without a restart.

Setting the session inactivity timeout
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

#. Navigate to **Indexer management** > **Users and data access** > **Authentication**.

#. In the **Session** panel, type the timeout in **Inactivity timeout (minutes)**. Use a whole number of minutes from 1 to 1440 (24 hours).

   .. thumbnail:: /images/wazuh-dashboard/configurations/session-timeout-set.png
      :align: center
      :width: 80%
      :title: Session panel
      :alt: Authentication page, Session panel, with 30 typed in Inactivity timeout (minutes) and the Save button highlighted

#. Click **Save**.

To go back to the timeout in the configuration file, click **Use the default**. This button appears only when a timeout is set from the Wazuh dashboard. The help text under the field says which of the two is in use.

.. thumbnail:: /images/wazuh-dashboard/configurations/session-timeout-use-default.png
   :align: center
   :width: 80%
   :title: Use the default button
   :alt: Authentication page, Session panel, with a timeout set from the Wazuh dashboard and the Use the default button highlighted

The new timeout applies at once on the Wazuh dashboard node where you saved it, and within 30 seconds on the other nodes. With ``opensearch_security.session.keepalive: true``, the default, open sessions get it on the user's next action. The value is stored in the Wazuh indexer, so it persists across restarts. It's the same for every tenant, whether multi-tenancy is enabled or not.

Which timeout applies
^^^^^^^^^^^^^^^^^^^^^

The Wazuh dashboard uses the first of these values that is set:

#. The timeout set from the Wazuh dashboard.

#. ``opensearch_security.session.ttl`` in ``/etc/wazuh-dashboard/opensearch_dashboards.yml``, in milliseconds.

#. The default, 15 minutes (``900000``).

With ``opensearch_security.session.keepalive: true``, the default, each user action renews the session, so the timeout counts from the user's last action. Requests that the Wazuh dashboard sends on its own, such as periodic refreshes, don't count as activity. With ``opensearch_security.session.keepalive: false``, the session ends when the timeout runs out, whatever the user is doing, and open sessions keep the expiry they already had. The **Session** panel shows a note in this case.

The timeout applies to basic authentication, OpenID Connect, and proxy authentication. SAML and JWT sessions work differently:

-  **SAML**: User activity never extends the session. If the token has an expiry (``exp``), the session ends then, and the timeout isn't used. Otherwise, the session ends when the timeout runs out after sign-in.

-  **JWT**: The session ends at the timeout or at the token's expiry, whichever comes first.

Who can change the timeout
^^^^^^^^^^^^^^^^^^^^^^^^^^

To change the timeout, a user needs a role listed in ``plugins.security.restapi.roles_enabled`` in ``/etc/wazuh-indexer/opensearch.yml``. The default list is ``all_access`` and ``security_rest_api_access``, so only the ``admin`` user can change it out of the box. The ``restapi:admin/tenants`` permission alone isn't enough, and the change is refused if ``plugins.security.restapi.endpoints_disabled.<role>.TENANTS`` includes ``PUT`` for the user's role. Users without a role in that list don't see the **Authentication** page.

The Wazuh dashboard log records every change attempt with the user name, the previous and new values, and the result. For example:

.. code-block:: none

   Session inactivity timeout change by user [admin]: success, from 900000 ms to 1800000 ms

Setting the timeout with the Wazuh indexer API
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

The timeout is the ``session_ttl`` field of the security configuration, in milliseconds, from ``60000`` to ``86400000``. To set it to 30 minutes, run this request in **Indexer management** > **Dev Tools**:

.. code-block:: none

   PUT /_plugins/_security/api/tenancy/config
   {
     "session_ttl": 1800000
   }

To remove it, send ``{ "session_ttl": null }``. You can also set ``session_ttl`` in the ``kibana`` section of ``/etc/wazuh-indexer/wazuh-indexer-security/config.yml``. A change in that file applies after you load the security configuration with ``/usr/share/wazuh-indexer/bin/indexer-security-init.sh``.

.. warning::

   Loading the security configuration files using ``indexer-security-init.sh`` or ``securityadmin.sh -cd`` overwrites the session timeout configured in the Wazuh dashboard with the ``session_ttl`` value in ``config.yml``. If ``config.yml`` does not define this value, the timeout setting is removed. This also applies to other security settings configured through the Wazuh dashboard, such as internal users, roles, and role mappings.

.. _creating_custom_dashboards:

Creating custom dashboards
--------------------------

The Wazuh dashboard provides visualization and dashboarding capabilities that enable users to create custom views of their security and operational data. Users can build visualizations from Wazuh indices, combine multiple visualizations into a single dashboard, and customize the layout to focus on specific security monitoring, threat hunting, compliance, or operational requirements.

This section describes the process of creating a set of custom visualizations using the Wazuh dashboard component. We also show how to add individually created visualizations together to create a custom dashboard.

Visualizing the data
^^^^^^^^^^^^^^^^^^^^

Data visualization helps security analysts understand and interpret large volumes of security data collected by Wazuh. By presenting data in charts, maps, tables, and dashboards, users can identify attack patterns, monitor threat activity, track vulnerabilities, assess compliance status, and gain visibility into the overall security posture of their environment.

The Wazuh dashboard supports multiple visualization types, including bar charts, line charts, area charts, pie charts, heat maps, data tables, maps, and time-series visualizations. These visualizations can be customized, saved, combined into dashboards, and shared with other users.

This section demonstrates how to create different visualization types in the Wazuh dashboard and combine them into custom dashboards for security monitoring and analysis.

Creating visualizations
^^^^^^^^^^^^^^^^^^^^^^^

To create a visualization, click **☰** to open the menu and navigate to **Explore** > **Visualize**. This opens the Visualize page, where you can view existing visualizations or create new visualizations.

Click **Create new visualization**, or **Create visualization** once the page lists visualizations. Then select the visualization type from the New Visualization screen.

.. thumbnail:: /images/wazuh-dashboard/custom-dashboards/create-new-visualization.png
   :align: center
   :width: 80%
   :title: Create new visualization
   :alt: Create new visualization

Choose the visualization option that best suits your data by clicking on the visualization type box. Here, we selected the **Area** chart visualization.

After selecting a visualization type, the next step for most visualization types is to choose the index pattern to use. The selected index pattern serves as the data source for building the visualization. The Wazuh dashboard creates the index patterns used in this section, such as ``wazuh-findings-v5*``, ``wazuh-events-v5*``, and ``wazuh-states-sca*``, when it runs its health check. You select them; you don't create them.

.. thumbnail:: /images/wazuh-dashboard/custom-dashboards/choose-source.png
   :align: center
   :width: 80%
   :title: Choose a source
   :alt: Choose a source

Wazuh dashboard aggregation
^^^^^^^^^^^^^^^^^^^^^^^^^^^

The Wazuh dashboard visualization contains two main aggregation objects:

- Metrics aggregation.
- Bucket aggregation.

Metric aggregation
~~~~~~~~~~~~~~~~~~

Metric aggregation calculates metrics by aggregating data values. This contains the actual values of the metric to be calculated. Metric aggregation is typically represented on the Y-axis.

There are different types of metric aggregations as shown below:

-  Average: This is the average of a numeric field. It calculates the arithmetic mean of an existing set of data values. The average is obtained by adding up all the data values and dividing their sum by the total count.
   Average aggregation helps calculate the average duration of security incidents, the average severity score of alerts, the average response time to resolve incidents, and more.

   .. thumbnail:: /images/wazuh-dashboard/custom-dashboards/average-metric-aggregation.png
      :align: center
      :width: 80%
      :title: Average metrics aggregation
      :alt: Average metrics aggregation

-  Count: This is the number of data values that match a query within the selected index pattern. It counts the number of data points in a set and provides the total count of a queried event.
   Count aggregation helps determine the total number of security events, the number of alerts triggered by a specific rule, the number of failed login attempts, and more.

-  Max: This is the maximum value of a numeric field within a selected index pattern. Max identifies the highest value among a group of values.
   Max aggregation helps identify the maximum severity level of alerts, maximum CPU usage, and more.

   .. thumbnail:: /images/wazuh-dashboard/custom-dashboards/max-metric-aggregation.png
      :align: center
      :width: 80%
      :title: Max metrics aggregation
      :alt: Max metrics aggregation

-  Median: This is the median value in a numeric field. Median determines the middle value in a sorted set of values within a selected index pattern by separating the higher half from the lower half of the data.
   Median aggregation provides the middle value of event durations, helping to identify the typical or median response time.

-  Min: This is the minimum value in a numeric field set. Min identifies the lowest value among a group of values.
   Min aggregation determines the minimum severity level of alerts, minimum disk space usage, minimum number of successful logins, and more.

   .. thumbnail:: /images/wazuh-dashboard/custom-dashboards/min-metric-aggregation.png
      :align: center
      :width: 80%
      :title: Min metrics aggregation
      :alt: Min metrics aggregation

-  Percentile Ranks: This is the ranking for values within a given numeric field in percentiles. Percentile rank calculates the percentage of values below a specific value in a set and expresses how a given value compares to the distribution of the data.
   Percentile rank aggregation helps in assessing the relative severity of alerts in comparison to the entire dataset. This determines the percentile rank of a specific severity score.

-  **Percentiles**: This aggregation changes numeric field values into percentile bands. Percentile identifies specific data values that correspond to specific percentiles. For example, the 90th percentile represents the value below which 90% of the data falls.

   .. thumbnail:: /images/wazuh-dashboard/custom-dashboards/percentiles-metric-aggregation.png
      :align: center
      :width: 80%
      :title: Percentiles metrics aggregation
      :alt: Percentiles metrics aggregation

-  Standard Deviation: This measures the amount of variation in a set of numeric field values. It evaluates the average distance between each value and the mean value.
   Standard deviation aggregation can help identify changes in event durations. This provides insights into the volatility or stability of security events.

-  Sum: This is the total sum of a numeric field. Sum calculates the total sum of a set of values by adding up all the values in the dataset within a selected index pattern.
   Sum aggregation determines the total count of specific event types, the total number of successful logins, the total disk space used, and more.

-  Top Hit: This aggregation identifies the top data point based on a specified criterion or sort order. Top hit is commonly used to extract specific information from the dataset based on the top metric. Top hit aggregation helps in extracting key information from security events, such as retrieving the most recent log entry for a particular host or user.

   .. thumbnail:: /images/wazuh-dashboard/custom-dashboards/top-hit-aggregation.png
      :align: center
      :width: 80%
      :title: Top Hit metrics aggregation
      :alt: Top Hit metrics aggregation

-  Unique Count: This is the count of unique values within a designated field. It counts the number of unique or distinct values in a set. Unique count disregards any duplicate events and provides the count of unique values.
   Unique count aggregation helps in determining the number of distinct IP addresses accessing a system, the number of unique users triggering alerts, the count of unique event types, and more.

Parent pipeline aggregations
""""""""""""""""""""""""""""

This category of pipeline aggregations is able to compute new buckets based on other parent aggregations.

.. thumbnail:: /images/wazuh-dashboard/custom-dashboards/parent-pipelines-aggregations.png
   :align: center
   :width: 80%
   :title: Parent pipelines aggregation
   :alt: Parent pipelines aggregation

-  Cumulative Sum: Calculates the running sum of a metric across a specified set of data points. It shows the progressive total as each data point is added. Cumulative sum aggregation can be used to track the total count of security events over time, providing insights into the cumulative impact of incidents.

-  Derivative: Calculates the rate of change of values over time. Derivative is the difference between consecutive values in a time series or dataset. Derivative aggregation helps in calculating the rate of change in event counts or severity scores. This enables the detection of sudden spikes or anomalies.

-  Moving Avg: Calculates the average of a metric over a moving window of data points. It provides a neat representation of the data, hence reducing noise or fluctuations. This helps identify trends, patterns, and anomalies in event counts or resource usage over time.

-  Serial Diff: Calculates the difference between consecutive values in a time series or ordered dataset. It measures the absolute change from one data point to the next. Serial diff aggregation identifies the difference in event counts or resource usage between consecutive data points, showing changes or trends.

Sibling pipeline aggregations
"""""""""""""""""""""""""""""

This category of aggregations computes new aggregations that will be at the same level as the sibling aggregation from which its input was provided.

.. thumbnail:: /images/wazuh-dashboard/custom-dashboards/sibling-pipeline-aggregations.png
   :align: center
   :width: 80%
   :title: Sibling pipeline aggregations
   :alt: Sibling pipeline aggregations

-  Average Bucket: This is the average value of a metric within each bucket of a specified aggregation. The average bucket provides the average value per group or category. Average bucket aggregation helps in calculating the average severity score or event count within specific time intervals or categories.

-  Max Bucket: This is the maximum value of a metric within each bucket of a specified aggregation. It identifies the highest value per group. Max bucket aggregation enables the identification of the maximum severity level or event count within specific time intervals or categories.

-  Min Bucket: This is the minimum value of a metric within each bucket of a specified aggregation. It identifies the lowest value per group or category. Min bucket aggregation helps identify the minimum severity level or event count within specific time intervals or categories.

-  Sum Bucket: This is the total sum of a metric within each bucket of a specified aggregation. It adds up the values per group. Sum bucket aggregation helps in calculating the total count or severity score within specific time intervals or categories.

Bucket aggregation
~~~~~~~~~~~~~~~~~~

This is used to determine the type of information we are trying to get from the dataset. The bucket aggregation determines how the data is segmented or grouped, such as by date. It is typically represented on the X-axis.

.. thumbnail:: /images/wazuh-dashboard/custom-dashboards/bucket-aggregation.png
   :align: center
   :width: 80%
   :title: Bucket aggregation
   :alt: Bucket aggregation

The following are the types of bucket aggregations:

-  Date Histogram: This aggregation is used to display data organized by a date.
-  Date Range: This aggregation is used to report the values within a date range which we can specify.
-  Filters: This aggregation is used to apply filters to data.
-  Histogram: This aggregation is used for numeric fields, where we can provide the integer interval for the selected field.
-  IPv4 Range: This aggregation provides us with the option to set the range using IPv4 addresses.
-  Range: This aggregation is used to provide the range of numeric field values.
-  Significant Terms: This aggregation returns interesting or unusual occurrences of terms in a set.
-  Terms: This aggregation enables us to pick the top or bottom n elements of the selected field.

Both the Y-axis and the X-axis are used to plot the data points on a visualization chart.

Basic charts
^^^^^^^^^^^^

The following is a list of the basic charts for visualization:

-  Bar, area, and line charts: These charts are used for comparing different series on the ``x-axis`` and ``y-axis``.
-  Pie charts: These charts are used when all of the fields are related to each other.
-  Heat maps: These are used to shade the cells within a matrix.

Bar charts
~~~~~~~~~~

Bar charts are a type of visualization that is used to compare specific measures for different data categories. These are the most common types of visualization and are easy to create and interpret. Bar charts are used to present categorical data in the form of rectangular bars with heights/lengths that are proportional to the given values.

**Creating a Bar chart**

Horizontal Bar: This is a type of bar chart where rectangular bars are displayed horizontally. The length or width of each bar corresponds to a particular value. This allows an easy comparison between different data points. Horizontal bar charts are often used to visualize data that has distinct categories or to show rankings.

The steps below show how to create a horizontal bar visualization that shows varying numbers of MITRE tactics detected within a set timeframe.

#. Click **Create visualization** from the Visualize tab, select the **Horizontal Bar** visualization format, and use ``wazuh-findings-v5*`` as the index pattern name.
#. Set the following value in the Data section, on the ``Y-axis``, in Metrics:

   -  ``Aggregation`` = ``Count``

#. Add an ``X-axis`` in Bucket and set the following values:

   -  ``Aggregation`` = ``Terms``
   -  ``Field`` = ``wazuh.rule.mitre.tactic.name``
   -  ``Order by`` = ``Metric: Count``
   -  ``Order`` = ``Descending``
   -  ``Size`` = ``10``

#. Click the **Update** button.

   .. thumbnail:: /images/wazuh-dashboard/custom-dashboards/create-horizontal-bar-visualization-update-button.png
      :align: center
      :width: 80%
      :title: Update button
      :alt: Update button

#. Click the **Save** button in the top right corner and assign a title to save the visualization.

Vertical Bar: This is a type of bar chart where the bars are displayed vertically, with the length or height of each bar representing a particular value. Vertical bar charts are suitable for comparing data across different categories. They are commonly used to display rankings, comparisons, or the distribution of values.

The steps below show how to create a vertical bar visualization that shows varying numbers of MITRE tactics detected within a set timeframe.

#. Click **Create visualization** from the Visualize tab, select the **Vertical Bar** visualization format, and use ``wazuh-findings-v5*`` as the index pattern name.
#. Set the following value in the Data section, on the ``Y-axis``, in Metrics:

   -  ``Aggregation`` = ``Count``

#. Add an ``X-axis`` in Bucket and set the following values:

   -  ``Aggregation`` = ``Terms``
   -  ``Field`` = ``wazuh.rule.mitre.tactic.name``
   -  ``Order by`` = ``Metric: Count``
   -  ``Order`` = ``Descending``
   -  ``Size`` = ``10``

#. Click the **Update** button.

   .. thumbnail:: /images/wazuh-dashboard/custom-dashboards/create-vertical-bar-visualization-update-button.png
      :align: center
      :width: 80%
      :title: Update button
      :alt: Update button

#. Click the **Save** button in the top right corner and assign a title to save the visualization.

Pie charts
~~~~~~~~~~

This is a circular chart that is divided into sectors, with each sector representing a percentage of the whole data set. They are commonly used to show market share, composition of data, or distribution of categories. The total slice size of a pie chart is calculated by the metrics aggregation. In the case of a pie chart, we use the count, sum, and unique count.

The steps below show how to create a Pie chart visualization that shows MITRE tactics count within a timeframe.

**Creating a Pie chart**

#. Click **Create visualization** from the Visualize tab, select the **Pie** visualization format, and use ``wazuh-findings-v5*`` as the index pattern name.
#. Set the following value in the Data section, on the ``Slice size``, in Metrics:

   -  ``Aggregation`` = ``Count``

#. Add a ``Split slices`` in Bucket and set the following values:

   -  ``Aggregation`` = ``Terms``
   -  ``Field`` = ``wazuh.rule.mitre.tactic.name``
   -  ``Order by`` = ``Metric: Count``
   -  ``Order`` = ``Descending``
   -  ``Size`` = ``10``

#. Customize the Pie chart by turning on **Show labels** in the **Options** tab.
#. Click the **Update** button.

   .. thumbnail:: /images/wazuh-dashboard/custom-dashboards/create-pie-visualization-update-button.png
      :align: center
      :width: 80%
      :title: Update button
      :alt: Update button

#. Click the **Save** button in the top right corner and assign a title to save the visualization.

Area charts
~~~~~~~~~~~

This is used to display graphically quantitative data using filled-in areas. The areas between axes and lines are typically filled with colors or patterns to differentiate between different categories or data points. This emphasizes the quantity beneath a line chart. Area charts are useful for showing the magnitude and distribution of data over time or categories. They are often used to display trends, comparisons, or cumulative values.

The steps below show how to create an Area chart that visualizes the highest source port recorded over time.

**Creating an Area chart**

#. Click **Create visualization** from the **Visualize** tab, select the **Area** visualization format, and use ``wazuh-events-v5*`` as the index pattern name.
#. Set the following value in the **Data** section, on the ``Y-axis``, in Metrics:

   -  ``Aggregation`` = ``Max``
   -  ``Field`` = ``source.port``

#. Add an ``X-axis`` in Bucket and set the following values:

   -  ``Aggregation`` = ``Date Histogram``
   -  ``Field`` = ``@timestamp``

#. Click the **Update** button.

   .. thumbnail:: /images/wazuh-dashboard/custom-dashboards/create-area-visualization-update-button.png
      :align: center
      :width: 80%
      :title: Update button
      :alt: Update button

#. Click the **Save** button in the top right corner and assign a title to save the visualization.

Line charts
~~~~~~~~~~~

This visualization represents data points connected by straight lines. It is commonly used to display trends, patterns, relationships over time, or a continuous range. By plotting data along a Cartesian coordinate system, lines are drawn to connect the data points. This provides a clear depiction of how the values change.

The steps below show how to create a Line chart that visualizes the highest source port recorded in each time interval.

**Creating a Line chart**

#. Click **Create visualization** from the Visualize tab, select the **Line** visualization format, and use ``wazuh-events-v5*`` as the index pattern name.
#. Set the following value in the Data section, on the ``Y-axis``, in Metrics:

   -  ``Aggregation`` = ``Max``
   -  ``Field`` = ``source.port``

#. Add an ``X-axis`` in Buckets and set the following values:

   -  ``Aggregation`` = ``Date Histogram``
   -  ``Field`` = ``@timestamp``
   -  ``Minimum interval`` = ``Minute``

#. Click the **Update** button.

   .. thumbnail:: /images/wazuh-dashboard/custom-dashboards/create-line-visualization-update-button.png
      :align: center
      :width: 80%
      :title: Update button
      :alt: Update button

#. Click the **Save** button in the top right corner and assign a title to save the visualization.

Heat maps
~~~~~~~~~

This is a graphical representation that uses colors to visualize the density of certain variables. Heat maps display data points as colored cells, with each color representing a different value or level of intensity. Heat maps are useful for identifying patterns, trends, or variations within a dataset.

The steps below show how to create a Heat map that visualizes the mapping of Wazuh integrations and event categories.

**Creating a Heat Map**

#. Click **Create visualization** from the Visualize tab, select the **Heat Map** visualization format, and use ``wazuh-events-v5*`` as the index pattern name.
#. Set the following value in the Data section, on **Value**, in **Metrics**:

   -  ``Aggregation`` = ``Count``

#. Add an ``X-axis`` in Buckets and set the following values:

   -  ``Aggregation`` = ``Terms``
   -  ``Field`` = ``wazuh.integration.name``
   -  ``Order by`` = ``Metric: Count``
   -  ``Order`` = ``Descending``
   -  ``Size`` = ``5``

#. Add a ``Y-axis`` in Buckets and set the following values:

   -  ``Aggregation`` = ``Terms``
   -  ``Field`` = ``wazuh.integration.category``
   -  ``Order by`` = ``Metric: Count``
   -  ``Order`` = ``Descending``
   -  ``Size`` = ``5``

#. Click the **Update** button.

   .. thumbnail:: /images/wazuh-dashboard/custom-dashboards/create-heat-map-visualization-update-button.png
      :align: center
      :width: 80%
      :title: Update button
      :alt: Update button

#. Click the **Save** button in the top right corner and assign a title to save the visualization.

Data
^^^^

Data metric visualization is a single number that displays any count or calculation.

The following is a list of data visualizations:

- Data table: This is where the data is shown in tabular form.
- Metric: This is where a single number is displayed, which we can use to show any important metric data.
- Goal and gauge: This is used when we want to display any progress.

Data table
~~~~~~~~~~

This is a tabular representation of data that is organized into rows and columns. It provides a structured format to display and analyze data. Each row represents a specific entry, and each column represents a different variable. Data tables are widely used for data analysis, reporting, and providing a clear overview of multiple variables.

The following steps show how to create a Data table to show how many findings each Wazuh rule level has.

**Creating a Data table**

#. Click **Create visualization** from the Visualize tab, select the **Data Table** visualization format, and use ``wazuh-findings-v5*`` as the index pattern name.
#. Set the following metrics in the Data section:

   -  ``Aggregation`` = ``Count``

#. Add a ``Split rows`` in Buckets and set the following values:

   -  ``Aggregation`` = ``Terms``
   -  ``Field`` = ``wazuh.rule.level``
   -  ``Order by`` = ``Metric: Count``
   -  ``Order`` = ``Descending``
   -  ``Size`` = ``5``

#. Click the **Update** button.

   .. thumbnail:: /images/wazuh-dashboard/custom-dashboards/create-data-table-visualization-update-button.png
      :align: center
      :width: 80%
      :title: Update button
      :alt: Update button

#. Click the **Save** button in the top right corner and assign a title to save the visualization.

Metric
~~~~~~

This is a quantifiable measurement that is used to evaluate performance, progress, or specific characteristics. A metric represents a calculation as a single numerical value. They are applicable in various domains, including business analytics, key performance indicators (KPIs), and performance monitoring.

The following steps show how to create a Metric to visualize the number of SCA checks.

**Creating a Metric**

#. Click **Create visualization** from the Visualize tab, select the **Metric** visualization format, and use ``wazuh-states-sca*`` as the index pattern name.
#. Set the following metrics in the Data section:

   -  ``Aggregation = Count``

#. Add a ``Split group`` in Buckets and set the following values:

   -  ``Aggregation`` = ``Filters``
   -  ``Filter`` = ``check.result: "Passed"``

#. Click the **Update** button.

   .. thumbnail:: /images/wazuh-dashboard/custom-dashboards/create-metric-visualization-update-button.png
      :align: center
      :width: 80%
      :title: Update button
      :alt: Update button

#. Click the **Save** button in the top right corner and assign a title to save the visualization.

Gauge
~~~~~

This is a visualization that is represented as a meter. It is commonly used to display a single value within a specific range. The gauge consists of a pointer that shows the current value. This is displayed as a position along a circular or linear scale. Gauges are used to indicate progress, performance metrics, or levels of achievement. It shows how a metric’s value relates to reference threshold values.

The steps below show how to create a Gauge to visualize the SCA failed counts.

**Creating a Gauge**

#. Click **Create visualization** from the Visualize tab, select the **Gauge** visualization format, and use ``wazuh-states-sca*`` as the index pattern name.
#. Set the following metrics in the Data section:

   -  ``Aggregation = Count``

#. Add a ``Split group`` in Buckets and set the following values:

   -  ``Aggregation`` = ``Filters``
   -  ``Filter`` = ``check.result: "Failed"``

#. Click the **Update** button.

   .. thumbnail:: /images/wazuh-dashboard/custom-dashboards/create-gauge-visualization-update-button.png
      :align: center
      :width: 80%
      :title: Update button
      :alt: Update button

#. Click the **Save** button in the top right corner and assign a title to save the visualization.

Maps
^^^^

These are visual representations of geographical regions. Maps display spatial data, such as locations, boundaries, or distributions, on a graphical interface. They provide a means to explore and analyze geographic information, making them valuable for various applications, including navigation, data visualization, and spatial analysis.

The steps below show how to create a geographic map.

Creating a map
~~~~~~~~~~~~~~

#. Click **Create visualization** from the Visualize tab, and select the **Maps** visualization format.

   .. thumbnail:: /images/wazuh-dashboard/custom-dashboards/create-map-visualization.png
      :align: center
      :width: 80%
      :title: Create map visualization
      :alt: Create map visualization

#. Click on **Add layer**.

   .. thumbnail:: /images/wazuh-dashboard/custom-dashboards/create-map-visualization-add-layer.png
      :align: center
      :width: 80%
      :title: Add layer
      :alt: Add layer

#. Select ``Documents`` as the Data layer.
#. Set the following values in the New layer:

   -  ``Index pattern`` = ``wazuh-events-v5*``
   -  ``Geospatial field`` = ``destination.geo.location``
   -  ``Number of documents = 1000``
   -  Set the time picker to a range that holds events with a destination.geo.location value, for example **Last 24 hours**.

#. Click the **Update** button.

   .. thumbnail:: /images/wazuh-dashboard/custom-dashboards/create-map-visualization-update-button.png
      :align: center
      :width: 80%
      :title: Update button
      :alt: Update button

#. Click the **Save** button in the top right corner and assign a title to save the visualization.

The following is a list of maps used in visualization:

- Coordinate map: This can be used for linking the aggregation of data fields with geographic locations.
- Region map: This is a kind of thematic map where we use color intensity to show a metric's value with locations.

Coordinate Map
~~~~~~~~~~~~~~

This uses geographic coordinates to display data points or regions on a map. Coordinate maps allow you to plot and visualize information in relation to specific locations or geographical areas. By using latitude and longitude coordinates, you can represent data in a spatial context.

Coordinate maps are ideal for plotting latitude and longitude coordinates. This allows the visualization of spatial data, such as locations, regions, or density. They are commonly used in geographical analysis, tracking data by location, or displaying demographic information.

The steps below show how to create a coordinate map based on the origin location.

**Creating a Coordinate map**

#. Click **Create visualization** from the Visualize tab, select the **Coordinate Map** visualization format, and use ``wazuh-events-v5*`` as the index pattern name.

   .. thumbnail:: /images/wazuh-dashboard/custom-dashboards/create-coordinate-map-visualization.png
      :align: center
      :width: 80%
      :title: Create coordinate map visualization
      :alt: Create coordinate map visualization

#. Set the following values on **Value**, in **Metrics**:

   -  ``Aggregation`` = ``Count``

#. Add **Geo coordinates** in **Buckets** and set the following values:

   -  ``Aggregation`` = ``Geohash``
   -  ``Field`` = ``destination.geo.location``

#. Click the **Update** button.

   .. thumbnail:: /images/wazuh-dashboard/custom-dashboards/create-coordinate-map-visualization-update-button.png
      :align: center
      :width: 80%
      :title: Update button
      :alt: Update button

#. Click the **Save** button in the top right corner and assign a title to save the visualization.

Region Map
~~~~~~~~~~

This is a map-based visualization that displays data by dividing regions into distinct boundaries. Region maps are suitable for displaying data at a territorial level. They are often used in geopolitical analysis, demographic comparisons, or election results.

The steps below show how to create a region map based on the destination country.

**Create region map**

#. Click **Create visualization** from the Visualize tab, select the **Region Map** visualization format, and use ``wazuh-events-v5*`` as the index pattern name.

   .. thumbnail:: /images/wazuh-dashboard/custom-dashboards/create-region-map-visualization.png
      :align: center
      :width: 80%
      :title: Create region map visualization
      :alt: Create region map visualization

#. Set the following values on **Value**, in **Metrics**:

   -  ``Aggregation`` = ``Count``

#. Add a ``Shape field`` in Buckets and set the following values:

   -  ``Aggregation`` = ``Terms``
   -  ``Field`` = ``destination.geo.country_name``
   -  ``Order by`` = ``Metric: Count``
   -  ``Order`` = ``Descending``

#. Select ``Name`` as **Join field** under the **Layer Options** tab.
#. Click the **Update** button.

   .. thumbnail:: /images/wazuh-dashboard/custom-dashboards/create-region-map-visualization-update-button.png
      :align: center
      :width: 80%
      :title: Update button
      :alt: Update button

#. Click the **Save** button in the top right corner and assign a title to save the visualization.

Time series
^^^^^^^^^^^

The following is a list of time series used in visualization:

- VisBuilder: This is used to display the results from single or multiple indices by combining data from multiple time series datasets.
- Time series visual builder: This is used to visualize time series data using data aggregations.

VisBuilder
~~~~~~~~~~

Visualization Builder is an intuitive tool that allows users to create customized visualizations without programming knowledge. It is beneficial for users who want to quickly generate visual representations of their data without extensive technical knowledge.

In Wazuh 5.0, this visualization is experimental. Its design and implementation can change in later versions.

The steps below show how to use Visualization Builder to present the Wazuh integration name and category.

**Creating a Visualization Builder**

#. Click **Create visualization** from the Visualize tab, select the **VisBuilder** visualization format. In **Data Source**, select ``wazuh-events-v5*``.

   .. thumbnail:: /images/wazuh-dashboard/custom-dashboards/create-visbuilder-visualization.png
      :align: center
      :width: 80%
      :title: Create VisBuilder visualization
      :alt: Create VisBuilder visualization

#. Drag a field to the configuration panel to generate a visualization.
#. Drag **Count** to **Y-axis**.
#. Drag ``wazuh.integration.name`` to **X-axis**.
#. Drag ``wazuh.integration.category`` to **Split series**.

   .. thumbnail:: /images/wazuh-dashboard/custom-dashboards/create-visbuilder-visualization-data.png
      :align: center
      :width: 80%
      :title: VisBuilder data configuration
      :alt: VisBuilder data configuration

#. Click the **Save** button in the top right corner and assign a title to save the visualization.

TSVB
~~~~

Time Series Visual Builder (TSVB) is a component of the Wazuh dashboard that allows users to create visualizations and analyze time series data using a visual pipeline interface. It provides features such as aggregations, filters, and metrics specifically tailored for time-based analysis.

The steps below show how to use Time Series Visual Builder to visualize Wazuh integration count within a timeframe.

**Creating a TSVB**

#. Click **Create visualization** from the Visualize tab and select the **TSVB** visualization format. In **Panel options**, set **Index name** to ``wazuh-events-v5*``.

   .. thumbnail:: /images/wazuh-dashboard/custom-dashboards/create-tsvb-visualization.png
      :align: center
      :width: 80%
      :title: Create TSVB visualization
      :alt: Create TSVB visualization

#. Set the following values **on the Metrics tab in Data**:

   -  ``Aggregation`` = ``Count``
   -  ``Group by`` = ``Terms``
   -  ``By`` = ``wazuh.integration.category``
   -  ``Top`` = ``10``
   -  ``Order by`` = ``Doc Count (default)``
   -  ``Direction`` = ``Descending``

   .. thumbnail:: /images/wazuh-dashboard/custom-dashboards/create-tsvb-visualization-data.png
      :align: center
      :width: 80%
      :title: TSVB data configuration
      :alt: TSVB data configuration

#. Click the **Save** button in the top right corner and assign a title to save the visualization.

Others
^^^^^^

Here are some other items that are used in visualization:

-  Tag cloud: This is where selected field values are picked for creating a cloud of words.
-  Markdown: This will display a form for showing information or instructions.
-  **Controls**: Adds option lists and range sliders that filter a dashboard.
-  **Timeline**: Builds a time series from functional expressions.
-  **Vega**: Builds a custom visualization from a JSON specification.

Tag Cloud
~~~~~~~~~

This is a visual representation of text data where words are displayed in varying sizes based on their importance. Tag clouds are often used in data visualization, text analysis, or content analysis.

**Creating a tag cloud**

#. Click **Create visualization** from the Visualize tab, select the **Tag cloud** visualization format, and use ``wazuh-events-v5*`` as the index pattern name.

   .. thumbnail:: /images/wazuh-dashboard/custom-dashboards/create-tag-cloud-visualization.png
      :align: center
      :width: 80%
      :title: Create tag cloud visualization
      :alt: Create tag cloud visualization

#. Set the following value on **Tag size**, in **Metrics**:

   -  ``Tag size`` = ``Count``

#. Add **Tags** in **Buckets** and set the following values:

   -  ``Aggregation`` = ``Terms``
   -  ``Field`` = ``wazuh.integration.name``
   -  ``Order by`` = ``Metric: Count``

#. Click the **Update** button.

   .. thumbnail:: /images/wazuh-dashboard/custom-dashboards/create-tag-cloud-visualization-update-button.png
      :align: center
      :width: 80%
      :title: Update button
      :alt: Update button

#. Click the **Save** button in the top right corner and assign a title to save the visualization.

Markdown
~~~~~~~~

Markdown is a lightweight markup language that is used for formatting text. It allows users to add structure, emphasis, and styling to plain text documents without the need for complex coding. Markdown is often utilized in documentation, websites, and note-taking applications to create easily readable and formatted content.

**Creating a markdown**

#. Click **Create visualization** from the Visualize tab, select the **Markdown** visualization format.

   .. thumbnail:: /images/wazuh-dashboard/custom-dashboards/create-markdown-visualization.png
      :align: center
      :width: 80%
      :title: Create markdown visualization
      :alt: Create markdown visualization

#. Add the text content in the given text area on the **Data** tab.
#. Increase or decrease the font using the controller on the **Options** tab.
#. Click on the **Update** button to show the markdown:

   .. thumbnail:: /images/wazuh-dashboard/custom-dashboards/create-markdown-visualization-update-button.png
      :align: center
      :width: 80%
      :title: Update button
      :alt: Update button

#. Click the **Save** button in the top right corner and assign a title to save the visualization.

Controls
~~~~~~~~

These are interactive tools that provide users with the ability to manipulate or adjust parameters or settings within a software application or user interface. These controls enable users to customize their experience or modify certain aspects of the system according to their preferences. Controls are typically used in interactive applications or interfaces where users need to adjust settings, parameters, or filters to customize their experience or analyze specific aspects of the data.

In Wazuh 5.0, this visualization is experimental. Its design and implementation can change in later versions.

**Creating controls**

#. Click **Create visualization** from the Visualize tab, and select the **Controls** visualization format.

   .. thumbnail:: /images/wazuh-dashboard/custom-dashboards/create-controls-visualization.png
      :align: center
      :width: 80%
      :title: Create controls visualization
      :alt: Create controls visualization

#. Click on the **Add** button to add a new ``Options list`` and set the **Control Label** as ``MITRE tactic``.
#. Set ``wazuh-findings-v5*`` as the **Index Pattern** name.
#. Select the field ``wazuh.rule.mitre.tactic.name``.

   .. thumbnail:: /images/wazuh-dashboard/custom-dashboards/select-rule-mitre-tactic.png
      :align: center
      :width: 80%
      :title: Select wazuh.rule.mitre.tactic.name
      :alt: Select wazuh.rule.mitre.tactic.name

#. Click the **Update** button.
#. In the dropdown list, select ``Range slider`` and click on the **Add** button. Set the **Control Label** as ``Quantity``.

   .. thumbnail:: /images/wazuh-dashboard/custom-dashboards/add-range-slider.png
      :align: center
      :width: 80%
      :title: Add range slider
      :alt: Add range slider

#. Select ``wazuh-events-v5*`` as the **Index Pattern** name.
#. Select ``source.port`` as the Field.
#. Click the **Update** button.

   .. thumbnail:: /images/wazuh-dashboard/custom-dashboards/create-controls-visualization-update-button.png
      :align: center
      :width: 80%
      :title: Update button
      :alt: Update button

#. Click the **Save** button in the top right corner and assign a title to save the visualization.

Timeline
~~~~~~~~

This is a chronological display of events or activities, often depicted as a horizontal line with dates or time periods marked along it. Timeline builds a time-series using functional expressions.

They are commonly used in historical analysis, project planning, or storytelling.

**Creating Timeline**

#. Click **Create visualization** from the Visualize tab, and select the **Timeline** visualization format.

   .. thumbnail:: /images/wazuh-dashboard/custom-dashboards/create-timeline-visualization.png
      :align: center
      :width: 80%
      :title: Create timeline visualization
      :alt: Create timeline visualization

#. Choose a source for the chart in the **Timeline expression** field. The default expression, ``.opensearch(*)``, queries every index in the Wazuh indexer. Replace it with the following expression to query ``wazuh-events-v5*`` only, then click **Update**.

   .. code-block:: none

      .opensearch(index=wazuh-events-v5*)

   .. thumbnail:: /images/wazuh-dashboard/custom-dashboards/create-timeline-visualization-source.png
      :align: center
      :width: 80%
      :title: Timeline source configuration
      :alt: Timeline source configuration

   Where:

   -  **Index** represents the data storage unit containing the data to be used for visualization.
   -  **Interval** represents the time duration between data points or events.
   -  **Timefield** represents a specific field in a dataset that holds timestamp or time information for each data point.
   -  **Metric** represents the quantitative measure to be used from the data.
   -  **Offset** is used to adjust the time displayed on the timeline for aligning with specific events.
   -  **opensearchDashboards** represents a platform that provides a web-based interface for visualizing and exploring real-time data.
   -  **Q** represents a query or set of queries used to filter and retrieve specific data for display.
   -  **Split** represents the function that divides or groups data into segments based on a specified parameter for visualization and analysis.

   A sample query:

   .. code-block:: none

      .opensearch(index=wazuh-events-v5*, timefield=@timestamp, metric=count).aggregate(function=avg)

Vega
~~~~

This is a versatile declarative language for creating interactive visualizations. It defines complex visualizations in JSON and suits advanced data visualization needs.

Creating a dashboard
^^^^^^^^^^^^^^^^^^^^

Dashboards transform your data from one or more single visualization perspectives into a group of visualizations that provide a clear representation of your data. This allows you to concentrate solely on the data that matters to you by presenting a dynamic representation of your data.

To create a custom dashboard, do the following:

#. Click **☰** to open the menu and navigate to **Explore** > **Dashboards**. Click **Create new dashboard**, or **Create Dashboard** when the page already lists dashboards.

   .. thumbnail:: /images/wazuh-dashboard/custom-dashboards/create-new-dashboard.png
      :align: center
      :width: 80%
      :title: Create dashboard
      :alt: Create dashboard

#. Click **Add an existing** and select the newly created visualizations to populate the dashboard.

   .. thumbnail:: /images/wazuh-dashboard/custom-dashboards/create-new-dashboard-add-visualizations.png
      :align: center
      :width: 80%
      :title: Add visualizations
      :alt: Add visualizations

#. Click **Save** in the top navigation bar, enter a title, and click Save.

   .. thumbnail:: /images/wazuh-dashboard/custom-dashboards/create-new-dashboard-save.png
      :align: center
      :width: 80%
      :title: Save dashboard
      :alt: Save dashboard
