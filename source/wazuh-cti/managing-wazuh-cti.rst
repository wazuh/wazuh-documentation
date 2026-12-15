.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: Learn how to configure Wazuh CTI synchronization, manage it through the Wazuh indexer API, and administer your Wazuh CTI subscription.

Managing Wazuh CTI
==================

This section describes how to configure CTI synchronization, run administrative operations through the Wazuh indexer API, and manage your Wazuh CTI subscription.

.. _configuring_wazuh_cti:

Configuring Wazuh CTI
---------------------

You can configure how the Content Manager connects to Wazuh CTI and synchronizes content. Its settings use the ``plugins.content_manager`` prefix.

These settings are optional and aren't in the ``/etc/wazuh-indexer/opensearch.yml`` file by default. Add only the settings that you want to configure. Unless stated otherwise, restart the Wazuh indexer to apply changes. In a Wazuh indexer cluster, make the change on every node and restart each node. You can also change ``plugins.content_manager.catalog.sync_interval``, ``plugins.content_manager.catalog.update_on_schedule``, and ``plugins.content_manager.telemetry.enabled`` without a restart through the cluster settings API. A value set through the cluster settings API takes precedence over the file.

The following table shows the Content Manager settings related to Wazuh CTI synchronization:

+---------------------------------------------------------------+---------+------------------------------------------------------------------+------------------------------------------+
| Setting                                                       | Type    | Default                                                          | Description                              |
+===============================================================+=========+==================================================================+==========================================+
| ``plugins.content_manager.catalog.sync_interval``             | Integer | ``60``                                                           | Defines the interval, in minutes,        |
|                                                               |         |                                                                  | between scheduled synchronization        |
|                                                               |         |                                                                  | cycles. The allowed range is ``10`` to   |
|                                                               |         |                                                                  | ``1440``.                                |
+---------------------------------------------------------------+---------+------------------------------------------------------------------+------------------------------------------+
| ``plugins.content_manager.catalog.update_on_start``           | Boolean | ``true``                                                         | Specifies whether the Content Manager    |
|                                                               |         |                                                                  | checks for content updates when it       |
|                                                               |         |                                                                  | starts. The allowed value is ``true`` or |
|                                                               |         |                                                                  | ``false``.                               |
+---------------------------------------------------------------+---------+------------------------------------------------------------------+------------------------------------------+
| ``plugins.content_manager.catalog.update_on_schedule``        | Boolean | ``true``                                                         | Enables or disables scheduled content    |
|                                                               |         |                                                                  | synchronization. The allowed value is    |
|                                                               |         |                                                                  | ``true`` or ``false``.                   |
+---------------------------------------------------------------+---------+------------------------------------------------------------------+------------------------------------------+
| ``plugins.content_manager.catalog.update_on_demand``          | Boolean | ``true``                                                         | Enables or disables manual               |
|                                                               |         |                                                                  | synchronization through the Wazuh        |
|                                                               |         |                                                                  | indexer API. The allowed value is        |
|                                                               |         |                                                                  | ``true`` or ``false``. When ``false``,   |
|                                                               |         |                                                                  | manual synchronization requests return   |
|                                                               |         |                                                                  | 403 for every user, including ``admin``. |
+---------------------------------------------------------------+---------+------------------------------------------------------------------+------------------------------------------+
| ``plugins.content_manager.client.timeout``                    | Long    | ``10``                                                           | Defines the timeout, in seconds, for     |
|                                                               |         |                                                                  | requests to the Wazuh CTI service. The   |
|                                                               |         |                                                                  | allowed range is ``10`` to ``50``.       |
+---------------------------------------------------------------+---------+------------------------------------------------------------------+------------------------------------------+
| ``plugins.content_manager.cti.api``                           | String  | ``https://api.cloud.wazuh.com/api/v1``                           | Defines the base URL of the Wazuh CTI    |
|                                                               |         |                                                                  | API and the Wazuh Console API. Change it |
|                                                               |         |                                                                  | only if Wazuh support asks you to.       |
+---------------------------------------------------------------+---------+------------------------------------------------------------------+------------------------------------------+
| ``plugins.content_manager.cti.console.timeout``               | Integer | ``5``                                                            | Defines the timeout, in seconds, for     |
|                                                               |         |                                                                  | requests to the Wazuh Console, such as   |
|                                                               |         |                                                                  | deployment registration. The allowed     |
|                                                               |         |                                                                  | range is ``1`` to ``120``.               |
+---------------------------------------------------------------+---------+------------------------------------------------------------------+------------------------------------------+
| ``plugins.content_manager.client.max_retries``                | Integer | ``3``                                                            | Defines how many times the Content       |
|                                                               |         |                                                                  | Manager retries a Wazuh CTI request      |
|                                                               |         |                                                                  | after a timeout, a closed connection, or |
|                                                               |         |                                                                  | a 429 response. The allowed range is     |
|                                                               |         |                                                                  | ``0`` to ``10``.                         |
+---------------------------------------------------------------+---------+------------------------------------------------------------------+------------------------------------------+
| ``plugins.content_manager.client.retry_backoff_base_seconds`` | Integer | ``30``                                                           | Defines the base delay, in seconds,      |
|                                                               |         |                                                                  | between retries. The delay doubles with  |
|                                                               |         |                                                                  | each retry. The allowed range is ``1``   |
|                                                               |         |                                                                  | to ``300``.                              |
+---------------------------------------------------------------+---------+------------------------------------------------------------------+------------------------------------------+
| ``plugins.content_manager.engine.socket_path``                | String  | ``/usr/share/wazuh-indexer/engine/sockets/engine-api-http.sock`` | Defines the path of the Wazuh engine API |
|                                                               |         |                                                                  | socket.                                  |
+---------------------------------------------------------------+---------+------------------------------------------------------------------+------------------------------------------+
| ``plugins.content_manager.max_items_per_bulk``                | Integer | ``1000``                                                         | Defines the maximum number of documents  |
|                                                               |         |                                                                  | included in each bulk indexing operation |
|                                                               |         |                                                                  | during synchronization. The allowed      |
|                                                               |         |                                                                  | range is ``10`` to ``1000``.             |
+---------------------------------------------------------------+---------+------------------------------------------------------------------+------------------------------------------+
| ``plugins.content_manager.max_concurrent_bulks``              | Integer | ``5``                                                            | Defines the maximum number of bulk       |
|                                                               |         |                                                                  | indexing operations that the Content     |
|                                                               |         |                                                                  | Manager can run concurrently. The        |
|                                                               |         |                                                                  | allowed range is ``1`` to ``5``.         |
+---------------------------------------------------------------+---------+------------------------------------------------------------------+------------------------------------------+
| ``plugins.content_manager.telemetry.enabled``                 | Boolean | ``true``                                                         | Enables or disables the update check     |
|                                                               |         |                                                                  | service. Once a day, it sends the        |
|                                                               |         |                                                                  | deployment ID and Wazuh version to Wazuh |
|                                                               |         |                                                                  | CTI so that the Wazuh dashboard can      |
|                                                               |         |                                                                  | report new versions. It doesn't send     |
|                                                               |         |                                                                  | rules, events, or logs. The allowed      |
|                                                               |         |                                                                  | value is ``true`` or ``false``.          |
+---------------------------------------------------------------+---------+------------------------------------------------------------------+------------------------------------------+

Configuring synchronization interval
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

By default, the Content Manager checks for CTI content updates every 60 minutes. To change it, use the ``plugins.content_manager.catalog.sync_interval`` setting.

For example, the following configuration changes the synchronization interval to 1440 minutes, or 24 hours:

.. code-block:: yaml

   plugins.content_manager.catalog.sync_interval: 1440

Set the value to how often you want the Content Manager to check for updates. The allowed range is ``10`` to ``1440`` minutes.

Restart the Wazuh indexer after modifying this setting.

.. code-block:: console

   # systemctl restart wazuh-indexer

Alternatively, apply the setting without a restart through the cluster settings API, for example from **Indexer management** > **Dev Tools**:

.. code-block:: none

   PUT _cluster/settings
   {
     "persistent": {
       "plugins.content_manager.catalog.sync_interval": 1440
     }
   }

Configuring synchronization performance
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

The Content Manager stores CTI content in the Wazuh indexer with bulk indexing operations. You can adjust the number of documents in each bulk operation and the number of bulk operations that run concurrently.

The ``plugins.content_manager.max_items_per_bulk`` setting sets the maximum number of documents in each bulk indexing request:

.. code-block:: yaml

   plugins.content_manager.max_items_per_bulk: 1000

The allowed range is ``10`` to ``1000``.

The ``plugins.content_manager.max_concurrent_bulks`` setting sets the maximum number of concurrent bulk operations:

.. code-block:: yaml

   plugins.content_manager.max_concurrent_bulks: 5

The allowed range is ``1`` to ``5``.

In environments with limited resources, reduce these values to use fewer resources during synchronization. For example:

.. code-block:: yaml

   plugins.content_manager.max_items_per_bulk: 100
   plugins.content_manager.max_concurrent_bulks: 2

Reducing these values can decrease the resource usage associated with synchronization but can increase the time required to process large content updates.

Restart the Wazuh indexer after modifying this setting.

.. code-block:: console

   # systemctl restart wazuh-indexer

Configuring an offline deployment
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

In a Wazuh environment without internet connectivity, the Wazuh Content Manager initializes CTI content from the snapshot packaged with the installed Wazuh indexer, and Wazuh uses that content while disconnected. The content stays at the version packaged with the installed Wazuh indexer until you restore connectivity to the Wazuh CTI service and turn scheduled synchronization back on.

Disable scheduled synchronization, because its cycles fail without connectivity. Optionally, also disable the update check service, a daily request that reports the deployment ID and Wazuh version to Wazuh CTI:

.. code-block:: yaml

   plugins.content_manager.catalog.update_on_schedule: false
   plugins.content_manager.telemetry.enabled: false

Restart the Wazuh indexer after modifying this setting.

.. code-block:: console

   # systemctl restart wazuh-indexer

.. warning::

   Don't set ``plugins.content_manager.catalog.update_on_start`` to ``false``. The Content Manager loads the packaged snapshots when the Wazuh indexer starts. Without them, the Wazuh indexer has no rules, decoders, or vulnerability content.

If ``plugins.content_manager.catalog.update_on_start`` was set to ``false`` and a Wazuh indexer node started without content, load the packaged snapshots with ``POST /_plugins/_content_manager/update?offline=true``. To receive updated content later, restore connectivity to the Wazuh CTI service and re-enable scheduled synchronization.

Configuring an outbound HTTP proxy
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

If the Wazuh indexer reaches the internet through an HTTP proxy, configure the proxy on every Wazuh indexer node. The proxy must allow ``CONNECT`` requests to port 443 of the Wazuh CTI hosts.

#. Create the ``/etc/wazuh-indexer/jvm.options.d/proxy.options`` file with the following content. Replace ``<PROXY_HOST>`` and ``<PROXY_PORT>`` with the address and port of the proxy:

   .. code-block:: none

      -Dhttps.proxyHost=<PROXY_HOST>
      -Dhttps.proxyPort=<PROXY_PORT>

#. Add the following lines to ``/etc/default/wazuh-indexer`` on Debian-based systems or ``/etc/sysconfig/wazuh-indexer`` on Red Hat-based systems:

   .. code-block:: none
      :emphasize-lines: 1

      https_proxy=http://<PROXY_HOST>:<PROXY_PORT>
      no_proxy=localhost,127.0.0.1

#. Restart the Wazuh indexer:

   .. code-block:: console

      # systemctl restart wazuh-indexer

If the proxy requires credentials, also add ``-Dhttps.proxyUser=<USER>`` and ``-Dhttps.proxyPassword=<PASSWORD>`` to the ``proxy.options`` file, and include them in the ``https_proxy`` URL: ``http://<USER>:<PASSWORD>@<PROXY_HOST>:<PROXY_PORT>``. To reach some hosts directly, without the proxy, add ``-Dhttp.nonProxyHosts=<HOSTS>``, with the hosts separated by ``|``.

In a container deployment, pass the JVM options in the ``OPENSEARCH_JAVA_OPTS`` environment variable, and set ``https_proxy`` and ``no_proxy`` in the container environment.

.. note::

   These settings apply to the whole Wazuh indexer, so other outbound requests, such as Notifications webhooks, also go through the proxy.

Using a TLS-intercepting proxy
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

If your network inspects outbound HTTPS traffic with a TLS-intercepting proxy, the Wazuh indexer rejects the certificate of the proxy. The ``/var/log/wazuh-indexer/wazuh-cluster.log`` file then shows ``PKIX path building failed`` errors. To fix this, add the CA certificate of the proxy to a truststore for the Wazuh indexer. Perform the following steps as root on each Wazuh indexer node.

#. Copy the default truststore of the Wazuh indexer and import the CA certificate of the proxy. Replace ``<PROXY_CA_CERT>`` with the path to the CA certificate in PEM format:

   .. code-block:: console

      # cp /usr/share/wazuh-indexer/jdk/lib/security/cacerts /etc/wazuh-indexer/proxy-truststore.p12
      # /usr/share/wazuh-indexer/jdk/bin/keytool -importcert -noprompt -alias proxy-ca -file <PROXY_CA_CERT> -keystore /etc/wazuh-indexer/proxy-truststore.p12 -storepass changeit
      # chown root:wazuh-indexer /etc/wazuh-indexer/proxy-truststore.p12
      # chmod 640 /etc/wazuh-indexer/proxy-truststore.p12

#. Create the ``/etc/wazuh-indexer/jvm.options.d/proxy-truststore.options`` file with the following content. ``changeit`` is the default password of the copied truststore:

   .. code-block:: none

      -Djavax.net.ssl.trustStore=/etc/wazuh-indexer/proxy-truststore.p12
      -Djavax.net.ssl.trustStorePassword=changeit

#. Restart the Wazuh indexer:

   .. code-block:: console

      # systemctl restart wazuh-indexer

Also add the CA certificate of the proxy to the trust store of the operating system on each Wazuh indexer node.

Trigger a content synchronization, as :ref:`Triggering a content synchronization <wazuh_cti_triggering_sync>` describes. Wait about a minute, then check that ``/var/log/wazuh-indexer/wazuh-cluster.log`` shows no new ``PKIX path building failed`` errors.

.. note::

   The copied truststore doesn't receive the CA updates of later Wazuh indexer packages. After you upgrade the Wazuh indexer, copy the truststore and import the CA certificate again.

.. _wazuh_indexer_api:

Wazuh indexer API
-----------------

The Content Manager endpoints of the Wazuh indexer API let you trigger a content synchronization, check the synchronization state, and manage the deployment's registration.

The following examples use the Wazuh indexer API. Replace ``<WAZUH_INDEXER_IP>``, ``<WAZUH_INDEXER_USERNAME>``, and ``<WAZUH_INDEXER_PASSWORD>`` with the address of a Wazuh indexer node and the credentials of a Wazuh indexer user. On an all-in-one deployment, use ``127.0.0.1``, because the Wazuh indexer listens only on the loopback address. These requests require a Wazuh indexer user with the ``all_access`` role, such as admin. By default, no other role holds the permissions for these requests.

To read the generated admin password, run ``sudo grep '^WAZUH_INDEXER_ADMIN_PASSWORD=' /etc/wazuh-indexer/export/credentials.env | cut -d= -f2-`` on a Wazuh indexer node.

To let another user trigger a synchronization, create a role that holds the ``cluster:admin/content_manager/update/trigger`` permission and map the user to it. The ``-k`` option skips certificate verification. To verify the certificate, replace ``-k`` with ``--cacert`` and the path to the root CA certificate.

.. _wazuh_cti_triggering_sync:

Triggering a content synchronization
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

The Content Manager synchronizes CTI content on the configured schedule. To synchronize right away, send a request to the Wazuh indexer API from a terminal, or run the same request in **Indexer management** > **Dev Tools** on the Wazuh dashboard.

Terminal
~~~~~~~~

Run the following request:

.. code-block:: console

   $ curl -k -u <WAZUH_INDEXER_USERNAME>:<WAZUH_INDEXER_PASSWORD> \
     -X POST "https://<WAZUH_INDEXER_IP>:9200/_plugins/_content_manager/update"

The command output looks similar to this:

.. code-block:: json
   :class: output

   {
     "message": "The update request has been accepted for processing.",
     "status": 202
   }

The ``202`` status means that the Content Manager accepted the request. The operation runs asynchronously, and the response doesn't mean that synchronization is complete.

The following table shows other responses that the request can return:

+---------+----------------------------------------------------------+
| Status  | Description                                              |
+=========+==========================================================+
| ``202`` | Content Manager accepted the synchronization request for |
|         | processing.                                              |
+---------+----------------------------------------------------------+
| ``403`` | The user lacks permission to trigger a synchronization,  |
|         | or on-demand synchronization is disabled.                |
+---------+----------------------------------------------------------+
| ``409`` | A content synchronization is already in progress.        |
+---------+----------------------------------------------------------+

On-demand synchronization is enabled by default. If you set the ``plugins.content_manager.catalog.update_on_demand`` setting to ``false``, the Content Manager rejects manual synchronization requests.

With the ``?offline=true`` parameter, the request loads the snapshot files in ``/usr/share/wazuh-indexer/plugins/wazuh-indexer-content-manager/snapshots/`` instead. It returns ``400`` when that directory holds no new snapshot file. The snapshots load alongside the current content, which stays in use until the load completes. Make sure the Wazuh indexer nodes have free disk space for a second copy of the largest content category that you update.

.. _wazuh_cti_trigger_sync_dashboard:

Wazuh dashboard
~~~~~~~~~~~~~~~

Navigate to **Threat intelligence** > **CTI feed** and click **Check for updates**.

.. thumbnail:: /images/wazuh-cti/cti-feed-check-for-updates.png
   :title: Check for updates on the CTI feed page
   :alt: Check for updates on the CTI feed page
   :align: center
   :width: 80%

You can also use the **Dev Tools** console on the Wazuh dashboard.

Navigate to **Indexer management** > **Dev Tools** and send the following request:

.. code-block:: none

   POST _plugins/_content_manager/update

.. thumbnail:: /images/wazuh-cti/content-synchronization-dev-tools.png
   :title: Content synchronization via Wazuh Dev Tools
   :alt: Content synchronization via Wazuh Dev Tools
   :align: center
   :width: 80%

.. _wazuh_cti_checking_sync_status:

Checking synchronization status
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

The Content Manager keeps synchronization information for each CTI content category. Check it to see the synchronization status and to compare the local content with the content available from Wazuh CTI. Send the requests to the Wazuh indexer API from a terminal, or run them in **Indexer management** > **Dev Tools** on the Wazuh dashboard.

Terminal
~~~~~~~~

Run the following request:

.. code-block:: console

   $ curl -k -u <WAZUH_INDEXER_USERNAME>:<WAZUH_INDEXER_PASSWORD> \
     "https://<WAZUH_INDEXER_IP>:9200/.wazuh-cti-consumers/_search?pretty"

The command output looks similar to this:

.. code-block:: json
   :emphasize-lines: 23, 25, 40, 42, 65, 67
   :class: output

   {
     "took" : 1,
     "timed_out" : false,
     "_shards" : {
       "total" : 1,
       "successful" : 1,
       "skipped" : 0,
       "failed" : 0
     },
     "hits" : {
       "total" : {
         "value" : 4,
         "relation" : "eq"
       },
       "max_score" : 1.0,
       "hits" : [
         {
           "_index" : ".wazuh-cti-consumers",
           "_id" : "cti:catalog:consumer:ruleset",
           "_score" : 1.0,
           "_source" : {
             "name" : "public-ruleset-5",
             "context" : "<CONTEXT>",
             "type" : "cti:catalog:consumer:ruleset",
             "resource" : "<RESOURCE_URL>",
             "is_public" : true,
             "status" : "ready",
             "local_offset" : 1230,
             "remote_offset" : 1230,
             "pending_sync_phases" : [ ],
             "updated_at" : "2026-11-16T19:21:13.643Z"
           }
         },
         {
           "_index" : ".wazuh-cti-consumers",
           "_id" : "cti:catalog:consumer:iocs",
           "_score" : 1.0,
           "_source" : {
             "name" : "public-iocs-5",
             "context" : "<CONTEXT>",
             "type" : "cti:catalog:consumer:iocs",
             "resource" : "<RESOURCE_URL>",
             "is_public" : true,
             "status" : "ready",
             "local_offset" : 255096,
             "remote_offset" : 255096,
             "pending_sync_phases" : [ ],
             "updated_at" : "2026-11-16T19:29:03.701Z"
           }
         },
         {
           "_index" : ".wazuh-cti-consumers",
           "_id" : "cti:catalog:global",
           "_score" : 1.0,
           "_source" : {
             "last_checked_at" : "2026-11-16T19:43:41.081Z"
           }
         },
         {
           "_index" : ".wazuh-cti-consumers",
           "_id" : "cti:catalog:consumer:vulnerabilities",
           "_score" : 1.0,
           "_source" : {
             "name" : "public-vulnerabilities-5",
             "context" : "<CONTEXT>",
             "type" : "cti:catalog:consumer:vulnerabilities",
             "resource" : "<RESOURCE_URL>",
             "is_public" : true,
             "status" : "ready",
             "local_offset" : 595699,
             "remote_offset" : 595699,
             "pending_sync_phases" : [ ],
             "updated_at" : "2026-11-16T19:30:44.160Z"
           }
         }
       ]
     }
   }

The ``name``, ``context``, ``resource``, and offset values differ on your deployment. Check ``status``, and compare ``local_offset`` with ``remote_offset``. The ``ruleset`` content category holds detection content, ``iocs`` holds indicators of compromise, and ``vulnerabilities`` holds vulnerability intelligence. The ``cti:catalog:global`` document records when the Content Manager last checked Wazuh CTI for updates. While a synchronization runs, ``pending_sync_phases`` lists the phases it still has to complete.

Wazuh dashboard
~~~~~~~~~~~~~~~

You can also perform this action using the **Dev Tools** console on the Wazuh dashboard. Navigate to **Indexer management** > **Dev Tools** and send the following request.

.. code-block:: none

   GET .wazuh-cti-consumers/_search?pretty

.. thumbnail:: /images/wazuh-cti/checking-synchronization-status-dev-tools.png
   :title: Checking synchronization status via Wazuh Dev Tools
   :alt: Checking synchronization status via Wazuh Dev Tools
   :align: center
   :width: 80%

The response shows the synchronization state of each CTI content category, including its type, status, and local and remote offsets.

Use the ``status`` field to determine the state of a content category:

+-------------+---------------------------------------------------------+
| Status      | Description                                             |
+=============+=========================================================+
| ``ready``   | Synchronization is complete, and the content is         |
|             | available for use.                                      |
+-------------+---------------------------------------------------------+
| ``running`` | A synchronization operation is currently in progress.   |
+-------------+---------------------------------------------------------+
| ``failed``  | The previous synchronization attempt was interrupted by |
|             | an error.                                               |
+-------------+---------------------------------------------------------+

You can also compare the local and remote synchronization offsets:

-  ``local_offset`` equals ``remote_offset``: The content category is synchronized with the available CTI content.
-  ``local_offset`` is lower than ``remote_offset``: Newer content is available, and the content category requires synchronization.
-  ``local_offset`` is ``0``: The content category hasn't completed its initial synchronization, or it's applying a newly registered plan. If scheduled synchronization is disabled, trigger a content synchronization.

If a content category stays ``running`` for a long time or shows ``failed``, check the Wazuh indexer logs ``/var/log/wazuh-indexer/wazuh-cluster.log`` for Content Manager synchronization errors.

Wazuh CTI subscription
----------------------

Wazuh CTI provides a free Open Feed and a Professional Feed. The Open Feed is included with every installation and updates on its own. It needs no registration or subscription. The Professional Feed is early access to fresh IOCs, rules, decoders, and CVEs.

The following table compares the two feeds.

+--------------------------+--------------------------+-------------------+
| Content                  | Open Feed (free)         | Professional Feed |
+==========================+==========================+===================+
| Vulnerabilities          | 7 days after validation  | Early access      |
+--------------------------+--------------------------+-------------------+
| Indicators of compromise | 14 days after validation | Early access      |
+--------------------------+--------------------------+-------------------+
| Ruleset                  | 30 days after validation | Early access      |
+--------------------------+--------------------------+-------------------+

New intelligence from Wazuh reaches the Open Feed on the usual schedule. Vulnerabilities arrive 7 days after validation, indicators 14 days after, and the ruleset 30 days after. When publishing one of them faster is the responsible choice, Wazuh sends it to both feeds together. Community contributions are published to both feeds at the same time.

Validation is the moment Wazuh accepts the intelligence for publication. The Professional Feed receives it then. The Open Feed receives it on the usual schedule, unless Wazuh publishes it to both feeds together.

You can purchase and manage subscriptions in the `Wazuh Console <https://console.cloud.wazuh.com>`__. The Wazuh indexer API identifies the Open Feed as the Open plan.

The Wazuh Content Manager uses a deployment's registration to authenticate requests to Wazuh CTI and retrieve the content available under its assigned plan. When you register a deployment, the Content Manager securely stores the registration in the Wazuh indexer for subsequent requests.

To register a deployment, generate a one-time code in the Wazuh dashboard and enter it in the Wazuh Console. The dashboard then completes the registration with the Content Manager. For more information, see the :ref:`Registering a deployment <wazuh_cti_registering_deployment>` section.

You can check a registration through the Wazuh indexer API. Until a deployment is registered and assigned a Professional Feed subscription, the Content Manager synchronizes Open Feed content on schedule or on demand.

.. _wazuh_cti_buying_subscription:

Buying a Professional Feed subscription
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

You buy Professional Feed subscriptions in the Wazuh Console. Each subscription covers one deployment, and you can buy several at once and assign them later. You need the **Editor** role in your console organization to buy, assign, cancel, and resume subscriptions. On the Wazuh Console, click **Organization** > **Members** to view user roles.

#. In the `Wazuh Console <https://console.cloud.wazuh.com>`__, go to https://console.cloud.wazuh.com/cti/feeds and click **Buy Subscription** on the Professional Feed.

   .. thumbnail:: /images/wazuh-cti/buy-professional-feed-subscription.png
      :title: Buy Subscription on the Professional Feed
      :alt: Buy Subscription on the Professional Feed
      :align: center
      :width: 80%

#. Set **Deployments covered** to the number of deployments to cover, and select the **Billing period**. Optional: click **Apply discount code**, enter your code, and click **Validate**.

   .. thumbnail:: /images/wazuh-cti/professional-feed-subscription-details.png
      :title: Professional Feed subscription details
      :alt: Professional Feed subscription details
      :align: center
      :width: 80%

#. Accept the terms and conditions, and click **Continue to payment**.

#. Select a card under **Saved methods**, or add one under **New card**, and click **Confirm purchase**.

#. Select the deployments to receive the Professional Feed and click **Assign**. Alternatively, click **Do this later**, then click **Assign subscription** on a deployment at https://console.cloud.wazuh.com/cti/deployments.

If your organization has paid subscriptions that no deployment uses, the **Deployments** page shows how many are unassigned. It also lists the deployments without a subscription.

Subscriptions renew automatically. To cancel one, select **Billing** > **Subscriptions** in the Wazuh Console and open the options menu of the subscription. Click **Unsubscribe**, then click **Unsubscribe** again to confirm. The subscription stays active until the end of the current billing period. To call off the cancellation while the subscription is Canceling, open its options menu, click **Resume subscription**, and confirm.

.. _wazuh_cti_registering_deployment:

Registering a deployment
^^^^^^^^^^^^^^^^^^^^^^^^

Registration connects your Wazuh deployment to your Wazuh Console organization. The Wazuh dashboard requests a one-time code from the console, and you confirm the code in the console. You need the Editor role in your Wazuh Console organization. Your Wazuh indexer user also needs the ``cluster:admin/content_manager/subscription/create`` permission to register from the Wazuh dashboard.

Follow these steps to register a deployment from the Wazuh dashboard:

Wazuh dashboard
~~~~~~~~~~~~~~~

#. Navigate to **Threat intelligence** > **CTI feed** and click **Register** in the **Subscription** panel. Confirm the registration in the **Register this deployment** dialog. If the Wazuh Console prompts you, log in first. The Wazuh Console opens on the **Register Deployment** dialog with the code already filled in.

   .. thumbnail:: /images/wazuh-cti/cti-feed-register-deployment.png
      :title: Register in the Subscription panel of the CTI feed page
      :alt: Register in the Subscription panel of the CTI feed page
      :align: center
      :width: 80%

#. Check that the **Code shown in your Wazuh XDR** value matches the code on your Wazuh dashboard.

   .. thumbnail:: /images/wazuh-cti/one-time-use-code.png
      :title: User code in the Wazuh dashboard registration dialog
      :alt: User code in the Wazuh dashboard registration dialog
      :align: center
      :width: 80%

#. Enter a name for the deployment in **Deployment name**. You can change it later. Click **Register deployment**. Keep the **Threat intelligence** > **CTI feed** page open in the Wazuh dashboard until its **Subscription** panel shows **Registered**. The dashboard applies the registration while this page is open.

   .. thumbnail:: /images/wazuh-cti/registering-deployment-wazuh-dashboard.gif
      :title: Registering a deployment from the Wazuh dashboard
      :alt: Registering a deployment from the Wazuh dashboard
      :align: center
      :width: 80%

Wazuh Console
~~~~~~~~~~~~~

You can also open the registration page directly at https://console.cloud.wazuh.com/cti/deployments/register. Enter a deployment name and the user code shown on your Wazuh dashboard, and click **Register deployment**. Keep the **Threat intelligence** > **CTI feed** page open until it shows **Registered**.

.. thumbnail:: /images/wazuh-cti/register-deployment-wazuh-cloud-console.png
   :title: Register Deployment dialog in the Wazuh Console
   :alt: Register Deployment dialog in the Wazuh Console
   :align: center
   :width: 80%

.. warning::

   Only confirm a code that you started from your own Wazuh dashboard. Confirming a code that someone else sent you connects their deployment to your organization.

To check that the deployment is connected, find it at https://console.cloud.wazuh.com/cti/deployments in the Wazuh Console. **Last seen at** shows the last time the deployment reported in, or **Not seen** if it hasn't reported yet.

.. thumbnail:: /images/wazuh-cti/registered-deployment-wazuh-cloud-console.png
   :title: Registered deployment in the Wazuh Console
   :alt: Registered deployment in the Wazuh Console
   :align: center
   :width: 80%

If the registration fails, the **Code shown in your Wazuh XDR** field in the Wazuh Console shows one of the following messages:

-  **not found**: the code is wrong. Enter the code shown on your Wazuh dashboard again.
-  **already granted** or **already denied**: the code was already used or rejected. The Wazuh dashboard cancels the registration, but the Wazuh Console keeps the same code until it expires. Wait for the code to expire, and then start the registration again from the Wazuh dashboard.
-  **Deployment already exists**: the deployment is already registered, or the deployment name already exists. Delete the deployment in the `Wazuh Console <https://console.cloud.wazuh.com/cti/deployments>`__, and then enter the same code again.

.. _wazuh_cti_assigning_subscription:

Assigning a subscription plan
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Wazuh Console
~~~~~~~~~~~~~

Follow these steps to assign or change the subscription of a deployment.

#. In the Wazuh Console, go to https://console.cloud.wazuh.com/cti/deployments.

#. On the deployment, click **Assign subscription**, or **Change subscription** if it already has one.

#. Select the subscription to use. The free subscription keeps the deployment on the Open Feed.

#. Click **Confirm**.

When the plan changes, the Content Manager downloads the content of the new plan. For several minutes, every content category whose content changes shows the ``running`` status, with ``local_offset`` at ``0``. The new content downloads alongside the current content, which stays in use. The update needs free disk space for a second copy. To see how much space the CTI indices use, run ``GET _cat/indices/*threatintel*?v&expand_wildcards=all&s=store.size:desc`` in **Indexer management** > **Dev Tools**. If scheduled synchronization is disabled, trigger a content synchronization to apply the plan.

Checking registration status
^^^^^^^^^^^^^^^^^^^^^^^^^^^^

You can check a deployment's registration status and plan on the Wazuh dashboard or through the Wazuh indexer API.

Wazuh dashboard
~~~~~~~~~~~~~~~

On the Wazuh dashboard, navigate to **Threat intelligence** > **CTI feed**. The **Subscription** panel shows **Registered**, the subscription plan, the environment ID, and **Manage in Wazuh Console**.

.. thumbnail:: /images/wazuh-cti/wazuh-cloud-registration-status.png
   :title: Registration status on the Wazuh dashboard
   :alt: Registration status on the Wazuh dashboard
   :align: center
   :width: 80%

You can also check the deployment registration status using the Wazuh indexer API.

Terminal
~~~~~~~~

Run the following command from an authorized endpoint:

.. code-block:: console

   $ curl -k -u <WAZUH_INDEXER_USERNAME>:<WAZUH_INDEXER_PASSWORD> \
     -X GET "https://<WAZUH_INDEXER_IP>:9200/_plugins/_content_manager/subscription"

For a registered deployment, the response shows the registration and the active plan:

.. code-block:: none
   :class: output

   {
     "message": {
       "plan": {
         "name": "<SUBSCRIPTION_PLAN>",
         "is_public": false
       },
       "is_registered": true,
       "environment": {
         "name": "<DEPLOYMENT_NAME>",
         "registered_at": "<REGISTRATION_DATE>",
         "organization": {
           "name": "<ORGANIZATION_NAME>"
         },
         "plans": [
           {
             "name": "<SUBSCRIPTION_PLAN>",
             "is_public": false,
             "features": [ ... ]
           }
         ],
         "subscriptions": [
           {
             "plan": "<SUBSCRIPTION_PLAN>",
             "interval": "year",
             "started_at": "<START_DATE>",
             "renews_at": "<RENEWAL_DATE>",
             "expires_at": null,
             "past_due_ends_at": null
           }
         ]
       }
     },
     "status": 200
   }

The ``environment`` object shows the deployment details from the Wazuh Console, including the deployment name, organization, plans, and subscriptions.

If the deployment isn't registered, the Content Manager reports the Open plan:

.. code-block:: json
   :class: output

   {
     "message": {
       "plan": {
         "name": "Open",
         "is_public": true
       },
       "is_registered": false
     },
     "status": 200
   }

The Content Manager validates the deployment's registration when you check its status. If the Wazuh CTI service rejects the registration, for example because it expired or was revoked, the Content Manager removes it. The deployment then reverts to the unregistered state.

Unregistering a deployment
^^^^^^^^^^^^^^^^^^^^^^^^^^

When you unregister a deployment, the Content Manager removes its registration and then synchronizes only Open Feed content.

The Wazuh Console keeps its records unchanged:

-  The deployment stays listed at https://console.cloud.wazuh.com/cti/deployments. To remove it from your organization, click **Delete** on the deployment and **Confirm**.
-  If the deployment has a Professional Feed subscription, the subscription stays active, and you're still billed for it. To stop billing, cancel the subscription as described in :ref:`Buying a Professional Feed subscription <wazuh_cti_buying_subscription>`.

To connect the deployment again later, delete it in the Wazuh Console first, and then register it again from the Wazuh dashboard. Until you delete it, the Wazuh Console rejects the code with the **Deployment already exists** message.

Wazuh dashboard
~~~~~~~~~~~~~~~

Navigate to **Threat intelligence** > **CTI feed**. In the **Subscription** panel, open the options menu and click **Clear local registration**. Click **Clear local registration** again to confirm.

Terminal
~~~~~~~~

Run the following request on the Wazuh indexer to unregister the deployment:

.. code-block:: console

   $ curl -k -u <WAZUH_INDEXER_USERNAME>:<WAZUH_INDEXER_PASSWORD> \
     -X DELETE "https://<WAZUH_INDEXER_IP>:9200/_plugins/_content_manager/subscription"

The command output looks similar to this:

.. code-block:: json
   :class: output

   {
     "message": "Credentials removed",
     "status": 200
   }
