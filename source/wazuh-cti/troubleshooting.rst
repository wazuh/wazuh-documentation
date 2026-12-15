.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: Diagnose and resolve issues with Wazuh CTI content synchronization, the Wazuh normalization engine ruleset load, and deployment registration.

Troubleshooting Wazuh CTI
=========================

Use the following procedures to diagnose Wazuh Cyber Threat Intelligence (CTI) synchronization and Content Manager issues. Start with the synchronization state of the affected content category, then review the Content Manager configuration and the Wazuh indexer logs. You can send the Wazuh indexer API requests in this section with ``curl`` or from the **Dev Tools** console on the Wazuh dashboard.

CTI content is not updating
---------------------------

If CTI content isn't updating, verify the connection to Wazuh CTI, the subscription status, and the synchronization state.

Perform the following checks:

#. Check that scheduled synchronization is on. ``plugins.content_manager.catalog.update_on_schedule`` must be ``true``. Check ``/etc/wazuh-indexer/opensearch.yml`` and the cluster settings with ``GET _cluster/settings?flat_settings=true``.

#. Verify network connectivity. Confirm that the Wazuh indexer can reach the Wazuh CTI API over HTTPS on port 443 through any firewall or proxy. The Content Manager downloads all Wazuh CTI content from this host, the default of ``plugins.content_manager.cti.api``. The check passes when ``curl`` connects and verifies the certificate, even though the response is a ``401``.

   .. code-block:: console

      $ curl -v https://api.cloud.wazuh.com/api/v1/ping

   The command output looks similar to this:

   .. code-block:: none
      :class: output

      * Host cti.wazuh.com:443 was resolved.
      * IPv6: 2606:4700:3036::ac43:9d25, 2606:4700:3037::6815:28dc
      * IPv4: 172.67.157.37, 104.21.40.220
      *   Trying [2606:4700:3036::ac43:9d25]:443...
      * Immediate connect fail for 2606:4700:3036::ac43:9d25: Network is unreachable
      *   Trying 172.67.157.37:443...
      * ALPN: curl offers h2,http/1.1
      * TLSv1.3 (OUT), TLS handshake, Client hello (1):
      ...
      * SSL connection using TLSv1.3 / TLS_AES_256_GCM_SHA384 / x25519 / id-ecPublicKey
      * ALPN: server accepted h2
      * Server certificate:
      *   subject: CN=cti.wazuh.com
      *   issuer: C=US; O=Google Trust Services; CN=WE1
      *   subjectAltName: "cti.wazuh.com" matches cert's "cti.wazuh.com"
      * SSL certificate verified via OpenSSL.
      * Established connection to cti.wazuh.com (172.67.157.37 port 443) from 172.31.73.157 port 52044
      > GET /api/v1 HTTP/2
      > Host: cti.wazuh.com
      > User-Agent: curl/8.21.0
      > Accept: */*
      >
      < HTTP/2 404
      < content-type: application/json; charset=utf-8
      < server: cloudflare
      ...
      {"errors":{"detail":"Not Found"}}

#. Check the registration status. If the deployment isn't registered, the Content Manager synchronizes only the Open Feed content:

   .. code-block:: console

      $ curl -k -u <WAZUH_INDEXER_USERNAME>:<WAZUH_INDEXER_PASSWORD> \
        -X GET "https://<WAZUH_INDEXER_IP>:9200/_plugins/_content_manager/subscription"

   If the request returns a 502 status, the Wazuh indexer can't retrieve the subscription plan from the Wazuh CTI service. The registration is unchanged. Check the connectivity to Wazuh CTI and try again later.

#. Check the content category synchronization state. Run the following command:

   .. code-block:: console

      $ curl -k -u <WAZUH_INDEXER_USERNAME>:<WAZUH_INDEXER_PASSWORD> \
        "https://<WAZUH_INDEXER_IP>:9200/.wazuh-cti-consumers/_search?pretty"

   Review the ``status``, ``local_offset``, and ``remote_offset`` fields for the affected content category, as described in :ref:`Checking synchronization status <wazuh_cti_checking_sync_status>`.

#. Check the Wazuh indexer logs. Review ``/var/log/wazuh-indexer/wazuh-cluster.log`` for Content Manager or CTI-related errors.

CTI synchronization fails
-------------------------

A content category shows ``failed`` when an unexpected error interrupts its synchronization.

Check the content synchronization state to identify the affected content category:

.. code-block:: console

   $ curl -k -u <WAZUH_INDEXER_USERNAME>:<WAZUH_INDEXER_PASSWORD> \
     "https://<WAZUH_INDEXER_IP>:9200/.wazuh-cti-consumers/_search?pretty"

Then review the Wazuh indexer log:

.. code-block:: console

   # grep -E "\[c\.w\.c\." /var/log/wazuh-indexer/wazuh-cluster.log

To search for related errors, run:

.. code-block:: console

   # grep -E "\[ERROR\]\[c\.w\.c\." /var/log/wazuh-indexer/wazuh-cluster.log

Common causes include connectivity problems, an expired or revoked registration, unavailable CTI services, and errors while processing or storing synchronized content.

The Content Manager retries a failed scheduled synchronization in the next cycle. Fix the cause, and check that the state returns to ``ready`` after the next synchronization.

If the log shows a timeout or a closed connection on a CTI request, such as ``Timeout deadline: 10000 MILLISECONDS``, every retry of that request failed. The Content Manager retries these errors and 429 responses with an increasing delay. The next synchronization resumes from the last checkpoint. If the failure repeats, increase ``plugins.content_manager.client.max_retries`` or ``plugins.content_manager.client.retry_backoff_base_seconds``. For a slow connection, increase ``plugins.content_manager.client.timeout``.

Manual synchronization fails
----------------------------

If an on-demand synchronization request fails, use the returned status code to identify the cause.

+---------+----------------------------------------+-------------------------------------------------------+
| Status  | Cause                                  | Action                                                |
+=========+========================================+=======================================================+
| ``403`` | The user lacks permission to trigger a | Use a user with the ``all_access`` role, such         |
|         | synchronization, or on-demand          | as admin, or with a role that holds the               |
|         | synchronization is disabled.           | ``cluster:admin/content_manager/update/trigger``      |
|         |                                        | permission. If on-demand synchronization is           |
|         |                                        | disabled, enable                                      |
|         |                                        | ``plugins.content_manager.catalog.update_on_demand``. |
+---------+----------------------------------------+-------------------------------------------------------+
| ``409`` | A content synchronization operation is | Wait for the current synchronization to               |
|         | already running.                       | complete before trying again.                         |
+---------+----------------------------------------+-------------------------------------------------------+

On-demand synchronization is enabled by default, and ``/etc/wazuh-indexer/opensearch.yml`` carries no line for it unless you added one. Check that the file doesn't contain the following line:

.. code-block:: yaml

   plugins.content_manager.catalog.update_on_demand: false

If you remove or change this line, restart the Wazuh indexer.

After resolving the issue, trigger synchronization again:

.. code-block:: console

   $ curl -k -u <WAZUH_INDEXER_USERNAME>:<WAZUH_INDEXER_PASSWORD> \
     -X POST "https://<WAZUH_INDEXER_IP>:9200/_plugins/_content_manager/update"

A successful request returns a ``202`` status, which means that the request was accepted.

Synchronized content looks incomplete
-------------------------------------

To confirm that the Content Manager populated the content indices, check their document count.

For example, check the number of synchronized rules:

.. code-block:: console

   $ curl -k -u <WAZUH_INDEXER_USERNAME>:<WAZUH_INDEXER_PASSWORD> \
     "https://<WAZUH_INDEXER_IP>:9200/wazuh-threatintel-rules/_count?pretty"

The command output looks similar to this:

.. code-block:: json
   :emphasize-lines: 2
   :class: output

   {
     "count" : 268,
     "_shards" : {
       "total" : 1,
       "successful" : 1,
       "skipped" : 0,
       "failed" : 0
     }
   }

Run the same check on each CTI content index:

-  ``wazuh-threatintel-rules``
-  ``wazuh-threatintel-decoders``
-  ``wazuh-threatintel-integrations``
-  ``wazuh-threatintel-kvdbs``
-  ``wazuh-threatintel-policies``
-  ``wazuh-threatintel-filters``
-  ``wazuh-threatintel-enrichments``
-  ``.wazuh-threatintel-vulnerabilities``

A non-zero document count confirms that the index contains content, but it doesn't by itself confirm that the content is current. On the Open Feed, ``wazuh-threatintel-filters`` can hold zero documents on a deployment that synchronizes correctly.

Sometimes the rules are synchronized, but **Ruleset management** > **Detectors** lists no detectors. Search the Wazuh indexer log for ``detector(s) missing from the Security Analytics plugin``. Trigger a synchronization with ``POST /_plugins/_content_manager/update``. Then check the log for the error that stops the detector creation, such as missing ``wazuh-events-v5-*`` indices. Each synchronization checks for missing detectors and creates them again. The check doesn't run while ``plugins.content_manager.catalog.create_detectors`` is ``false``.

The Wazuh normalization engine doesn't load the ruleset content
---------------------------------------------------------------

The ruleset content category shows ``ready`` with equal offsets, but ``pending_sync_phases`` lists ``engine_load``. The content is synchronized, but the engine of at least one node isn't running it. The Wazuh dashboard shows the ruleset feed as Retry pending. To see which node failed and why, check ``engine_load_error``:

.. code-block:: console

   $ curl -k -u <WAZUH_INDEXER_USERNAME>:<WAZUH_INDEXER_PASSWORD> \
     "https://<WAZUH_INDEXER_IP>:9200/.wazuh-cti-consumers/_doc/cti:catalog:consumer:ruleset?filter_path=_source.pending_sync_phases,_source.engine_load_error&pretty"

The node retries the load by itself, with a delay that grows from 5 seconds to 5 minutes. The ``reason`` field shows the cause:

-  ``refused``: The engine rejected the content, and ``message`` names the asset that failed. An engine version that doesn't match the content is a common cause. Trigger a content synchronization, or align the Wazuh manager and Wazuh indexer versions on that node.
-  ``unreachable``: The engine of that node isn't running, or its socket isn't available. Check that the socket file exists and that the Wazuh indexer process can access it:

   .. code-block:: console

      # ls -la /usr/share/wazuh-indexer/engine/sockets/engine-api-http.sock

Content Manager jobs do not start
---------------------------------

The Content Manager uses scheduled jobs to perform periodic CTI synchronization and the update check service. These jobs require the ``.wazuh-content-manager-jobs`` index to reach yellow or green status, with at least one active shard, before they can register.

Check the status of the Content Manager jobs index:

.. code-block:: console

   $ curl -k -u <WAZUH_INDEXER_USERNAME>:<WAZUH_INDEXER_PASSWORD> \
     "https://<WAZUH_INDEXER_IP>:9200/_cat/indices/.wazuh-content-manager-jobs?v&expand_wildcards=all"

You can also inspect the Content Manager job metadata:

.. code-block:: console

   $ curl -k -u <WAZUH_INDEXER_USERNAME>:<WAZUH_INDEXER_PASSWORD> \
     "https://<WAZUH_INDEXER_IP>:9200/.wazuh-content-manager-jobs/_search?pretty"

If a job can't register during startup, the Content Manager retries the registration up to three times. The retries use increasing delays of 15, 30, and 45 seconds. If all attempts fail, the Content Manager records an error in the Wazuh indexer log. It tries to register the job again at the next Wazuh indexer restart.

Search the logs for job scheduling errors. ``c.w.c`` is the prefix of the Content Manager log entries (``com.wazuh.contentmanager``):

.. code-block:: console

   # grep -Ei "\[c\.w\.c\..*job" /var/log/wazuh-indexer/wazuh-cluster.log

If the ``.wazuh-content-manager-jobs`` index is unavailable or unhealthy, investigate the Wazuh indexer cluster health and shard allocation before restarting the affected Wazuh indexer node.

Resetting CTI content
---------------------

To download and index all CTI content again, delete the synchronization state. Use this only when synchronization problems persist, because the Content Manager downloads and indexes all content from scratch:

.. code-block:: console

   $ curl -k -u <WAZUH_INDEXER_USERNAME>:<WAZUH_INDEXER_PASSWORD> -X POST \
     "https://<WAZUH_INDEXER_IP>:9200/.wazuh-cti-consumers/_delete_by_query?refresh=true" \
     -H 'Content-Type: application/json' -d '{"query":{"match_all":{}}}'

Restart the Wazuh indexer to start the synchronization:

.. code-block:: console

   # systemctl restart wazuh-indexer

Deployment registration fails
-----------------------------

Registration starts on the **Threat intelligence** > **CTI feed** page of the Wazuh dashboard. It completes after you confirm the user code in the Wazuh Console. For the messages in the **Code shown in your Wazuh XDR** field, see :ref:`Registering a deployment <wazuh_cti_registering_deployment>`.

Clearing the registration stored in the Wazuh indexer doesn't cancel billing and doesn't remove the deployment from the Wazuh Console. To clear it, send ``DELETE /_plugins/_content_manager/subscription``. The response is ``Credentials removed``, and the Content Manager then synchronizes only Open Feed content. To register the deployment again, delete it in the Wazuh Console first.

The user code expired
^^^^^^^^^^^^^^^^^^^^^

While the registration waits, the registration dialog shows when the user code expires. If the code expires first, the dialog shows **The user code expired before it was confirmed in the Wazuh Console**. Close the dialog, and click **Register** in the **Subscription** panel to get a new code.

The Wazuh Console shows Deployment already exists
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

The Wazuh Console shows **Deployment already exists** when the deployment is still registered in a Wazuh Console organization. The Wazuh Console doesn't report the rejection to the Wazuh dashboard. The registration dialog keeps waiting until the code expires.

To register the deployment again, go to https://console.cloud.wazuh.com/cti/deployments in the Wazuh Console organization that holds it, and delete the deployment. The registration dialog shows the deployment ID to look for. Then confirm the same user code again in the Wazuh Console. The Wazuh Console keeps the same code until it expires, and the registration completes on the Wazuh dashboard.

Deleting the deployment also drops the subscription assigned to it. After the registration completes, assign the subscription again, as described in :ref:`Assigning a subscription plan <wazuh_cti_assigning_subscription>`.

A registered deployment receives only Open Feed content
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

A registered deployment stays on the Open Feed until it has a Professional Feed subscription. Assign one, as described in :ref:`Assigning a subscription plan <wazuh_cti_assigning_subscription>`. After the plan changes, the affected content categories show the ``running`` status for several minutes while the new content downloads.
