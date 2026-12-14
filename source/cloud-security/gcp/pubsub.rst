.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: Learn how to integrate Wazuh with the Google Cloud Pub/Sub messaging and ingestion service using the Wazuh module for Google Cloud Pub/Sub in this section of the documentation.

Monitoring Google Cloud Pub/Sub
===============================

Use the Wazuh module for Google Cloud Pub/Sub to collect the logs that a Log Router sink publishes to a Pub/Sub topic. It collects the following logs:

-  Cloud Audit Logs
-  DNS query logs
-  VPC Flow Logs
-  VPC firewall rule logs

The Wazuh manager decodes these events and stores them in the Wazuh indexer. The Wazuh indexer then evaluates them against its :doc:`detection rules </user-manual/data-analysis/index>` and generates findings, which you view in **Cloud security** > **Google Cloud** on the Wazuh dashboard.

The following diagram shows how Wazuh pulls log messages from a Pub/Sub subscription. To learn more about the Pub/Sub service, see `Pub/Sub basics in the Google Cloud documentation <https://docs.cloud.google.com/pubsub/docs/pubsub-basics>`__.

.. thumbnail:: /images/cloud-security/gcp/gcp-wazuh-dataflow.png
   :title: Data flow between Google Cloud Pub/Sub and Wazuh
   :alt: Data flow between Google Cloud Pub/Sub and Wazuh
   :align: center
   :width: 80%

Configuring Google Cloud Pub/Sub
--------------------------------

To integrate Wazuh with Google Cloud Pub/Sub, first create a topic and a subscription, then configure the Wazuh agent with the subscription details and credentials.

Creating a topic
^^^^^^^^^^^^^^^^

#. In the Google Cloud console, click **Pub/Sub** or search for **Pub/Sub** in the search bar, then select it.
#. Click on the **Topics** tab and select **Create Topic**.
#. Enter a name for your topic in **Topic ID** and click **Create** to create the topic.

   .. thumbnail:: /images/cloud-security/gcp/gcp-create-topic.png
      :title: Create topic
      :alt: Create topic
      :align: center
      :width: 80%

.. note::

   Keep **Add a default subscription** selected, and note the subscription ID for the Wazuh configuration. If Google Cloud does not create a subscription automatically, follow the steps below. Otherwise, skip this section.

Adding a subscription
^^^^^^^^^^^^^^^^^^^^^

#. In the left-hand navigation pane, click on **Pub/Sub** to open the **Pub/Sub** section.
#. Click on **Topics** and select the topic you just created.
#. In the **Subscription** tab, click on **Create subscription** and fill in the subscription form:

   -  Fill in the Subscription ID
   -  Select a topic from Select a Cloud Pub/Sub topic
   -  Choose Pull in the Delivery type field
   -  Select the duration of the Message retention duration
   -  Select the duration in days of the Expiration period

.. thumbnail:: /images/cloud-security/gcp/gcp-create-subscription.png
   :title: Create subscription
   :alt: Create subscription
   :align: center
   :width: 80%

Exporting Google Cloud logs through a sink
-------------------------------------------

Create a Log Router sink that sends the logs you want to your Pub/Sub topic. First enable logging for each service, then create the sink.

-  :ref:`Enable logging for the supported services <gcp_enable_logging_supported_services>`
-  :ref:`Create a log Sink <gcp_creating_log_sink>`

.. _gcp_enable_logging_supported_services:

Enable logging for the supported services
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Follow these steps to enable logging for the services whose logs you want to route.

VPC Flow Logs
~~~~~~~~~~~~~

VPC Flow Logs record network flow information for traffic to and from Compute Engine instances.

#. In the Google Cloud console, navigate to **VPC network > VPC networks**, and select the subnet whose traffic you want to monitor.
#. Click **Edit**, set **Flow logs** to **On**, and click **Save**.

VPC firewall rules logging
~~~~~~~~~~~~~~~~~~~~~~~~~~~

VPC firewall rule logging records connections evaluated against a firewall rule, including whether they were allowed or denied.

#. Navigate to **VPC network > Firewall**, and select the rule you want to monitor.
#. Click **Edit**, set **Logs** to **On**, select **Include all metadata** for full event details, and click **Save**.
#. Repeat these steps for each firewall rule you want to monitor.

DNS query logging
~~~~~~~~~~~~~~~~~~

Cloud DNS query logging records queries Cloud DNS resolves for the VPC networks covered by a DNS server policy.

#. In the Google Cloud console, navigate to **Network Services > Cloud DNS > Server Policies**, and click **Create Policy**.
#. Provide a name, set **Logs** to **On**, and select the VPC networks the policy applies to. Leave inbound query forwarding disabled unless required.

.. _gcp_enabling_cloud_audit_logs_data_access:

Enabling Cloud Audit Logs (Data Access)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Data Access audit logs record reads and writes of data in supported Google Cloud services. For Cloud Storage, they replace the legacy usage and storage logs, and you enable them in the Google Cloud console.

Follow the steps below to enable Data Access audit logs for Google Cloud Storage.

#. In the Google Cloud console, navigate to **IAM & Admin > Audit Logs**, and search for ``Google Cloud Storage`` in the service list.

   .. thumbnail:: /images/cloud-security/gcp/gcp-audit-logs-search-storage.png
      :title: Search for Google Cloud Storage in the Audit Logs service list
      :alt: Search for Google Cloud Storage in the Audit Logs service list
      :align: center
      :width: 80%

#. Click **Google Cloud Storage** to expand it, select **Data Read** and **Data Write**, then click **Save**.

   .. thumbnail:: /images/cloud-security/gcp/gcp-audit-logs-enable-data-access.png
      :title: Enable Data Access audit logs for Google Cloud Storage
      :alt: Enable Data Access audit logs for Google Cloud Storage
      :align: center
      :width: 80%

.. _gcp_creating_log_sink:

Creating a log sink on Google Cloud
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Follow these steps to create the sink in the Google Cloud console.

#. In the Google Cloud console, click **Logging** or search for ``Log Router`` in the search bar, then select it.
#. Select **Log Router**, then click **Create Sink**.
#. Follow the steps below to complete the **Create logs routing sink** form.

   #. Provide a name and description for the logs routing sink.

      .. thumbnail:: /images/cloud-security/gcp/gcp-sink-details.png
         :title: Sink details
         :alt: Sink details
         :align: center
         :width: 80%

   #. Select the sink service type and destination. Under **Select sink service**, select **Cloud Pub/Sub topic**, and then create or choose a topic to be used as a destination. Then click **Next**.

      .. thumbnail:: /images/cloud-security/gcp/gcp-select-sink.png
         :title: Sink destination
         :alt: Sink destination
         :align: center
         :width: 80%

   #. Create an inclusion filter to determine which logs are included. Add the following inclusion filter for the logs enabled in the previous section.

      +--------------------+---------------------------------------------------------------------------------+
      | Log type           | Inclusion filter                                                                |
      +====================+=================================================================================+
      | Cloud Audit Logs   | ``logName:"cloudaudit.googleapis.com"``                                         |
      +--------------------+---------------------------------------------------------------------------------+
      | VPC Flow Logs      | ``resource.type="gce_subnetwork"``                                              |
      +--------------------+---------------------------------------------------------------------------------+
      | Firewall rule logs | ``logName="projects/<YOUR_PROJECT_ID>/logs/compute.googleapis.com%2Ffirewall"`` |
      +--------------------+---------------------------------------------------------------------------------+
      | DNS query logs     | ``resource.type="dns_query"``                                                   |
      +--------------------+---------------------------------------------------------------------------------+

      .. note::

         Admin Activity audit logs are enabled by default for every Google Cloud service and cannot be turned off.

      To enable multiple log types on the same sink, combine their inclusion filters using the ``OR`` operator.

      .. code-block:: none

         logName:"cloudaudit.googleapis.com" OR resource.type="gce_subnetwork" OR resource.type="dns_query" OR logName="projects/<YOUR_PROJECT_ID>/logs/compute.googleapis.com%2Ffirewall"

      .. thumbnail:: /images/cloud-security/gcp/gcp-choose-logs.png
         :title: Choose logs to include in sink
         :alt: Choose logs to include in sink
         :align: center
         :width: 80%

   #. Click **Create Sink**.

Granting the sink permission to publish
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

After creating the sink, Google Cloud provides a writer identity. Grant this identity permission to publish logs to the destination topic. In the Google Cloud console, navigate to **Logging** > **Log Router** and select the Sink to view the writer identity.

The writer identity is in the following format:

.. code-block:: none

   service-<PROJECT_NUMBER>@gcp-sa-logging.iam.gserviceaccount.com

Grant this identity permission to publish to the destination Pub/Sub topic:

#. Open the Pub/Sub topic used as the sink destination and click the **Permissions** tab.
#. Click **Add Principal**.
#. Enter the sink writer identity.
#. Assign the **Pub/Sub Publisher** role.
#. Click **Save.**

   .. thumbnail:: /images/cloud-security/gcp/gcp-grant-sink-permission.png
      :title: Grant the sink writer identity permission to publish
      :alt: Grant the sink writer identity permission to publish
      :align: center
      :width: 80%

Configuring the Wazuh module for Google Cloud Pub/Sub
------------------------------------------------------

Follow the next steps to configure the Wazuh module for Google Cloud Pub/Sub on your Wazuh agent to access the Pub/Sub services.

#. Append the following configuration to the ``/var/ossec/etc/ossec.conf`` configuration file of the Wazuh agent where you installed the dependencies:

   .. code-block:: xml
      :emphasize-lines: 5,6,7

      <ossec_config>
        <gcp-pubsub>
          <pull_on_start>yes</pull_on_start>
          <interval>1m</interval>
          <project_id><YOUR_PROJECT_ID></project_id>
          <subscription_name><YOUR_SUBSCRIPTION_ID></subscription_name>
          <credentials_file>/var/ossec/wodles/gcloud/<AUTHENTICATION_FILE_NAME>.json</credentials_file>
        </gcp-pubsub>
      </ossec_config>

   Where:

   -  ``<pull_on_start>``: pulls logs when the Wazuh agent service starts or restarts. It is set to ``yes`` by default.
   -  ``<interval>``: sets the time between pulls. The default is ``1h``.
   -  ``<project_id>``: your Google Cloud project ID. Replace ``<YOUR_PROJECT_ID>`` with it.
   -  ``<subscription_name>``: the subscription you noted when you created the topic. Replace ``<YOUR_SUBSCRIPTION_ID>`` with its ID.
   -  ``<credentials_file>``: the absolute path to the credentials file. Replace ``<AUTHENTICATION_FILE_NAME>`` with its name. The file must exist when the Wazuh agent starts, or the configuration fails to load.

   .. note::

      The Wazuh module for Google Cloud Pub/Sub supports only one ``gcp-pubsub`` block per configuration file. By default, each run of the Wazuh module for Google Cloud Pub/Sub pulls at most 100 messages with one thread. For a busy subscription, add the ``<max_messages>`` option to the ``gcp-pubsub`` block to pull more messages, and the ``<num_threads>`` option to pull them in parallel. To read more than one subscription, configure each one on a different Wazuh agent.

#. Restart the Wazuh agent service to apply the changes:

   .. code-block:: console

      # systemctl restart wazuh-agent

If a pull fails or exceeds a Pub/Sub quota, the Wazuh agent logs an error. Messages that the module didn't collect stay in the subscription, and the next run pulls them.

Visualizing Google Cloud events on the Wazuh dashboard
---------------------------------------------------------

Navigate to **Cloud security** > **Google Cloud** to view the findings from Google Cloud events. New findings appear after the next pull, which runs once per ``<interval>``.

.. thumbnail:: /images/cloud-security/gcp/gcp-dashboard.png
   :title: Google Cloud events on the Wazuh dashboard
   :alt: Google Cloud events on the Wazuh dashboard
   :align: center
   :width: 80%

The **Findings** tab displays findings generated from Google Cloud events.

.. thumbnail:: /images/cloud-security/gcp/gcp-dashboard-findings.png
   :title: Findings generated from Google Cloud events
   :alt: Findings generated from Google Cloud events
   :align: center
   :width: 80%
