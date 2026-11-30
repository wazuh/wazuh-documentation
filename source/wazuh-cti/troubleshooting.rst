.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: Diagnose and resolve issues with Wazuh CTI content synchronization and Content Manager operations.

Troubleshooting Wazuh CTI
=========================

Use the following procedures to diagnose Wazuh CTI synchronization and Content Manager issues. Start with the synchronization state of the affected content category, then review the Content Manager configuration and the Wazuh indexer logs. You can send the Wazuh indexer API requests in this section with ``curl`` or from the **Dev Tools** console on the Wazuh dashboard.

CTI content is not updating
---------------------------

If CTI content isn't updating, verify the connection to Wazuh CTI, the subscription status, and the synchronization state.

Perform the following checks:

#. Check that scheduled synchronization is on. ``plugins.content_manager.catalog.update_on_schedule`` must be ``true``. Check ``/etc/wazuh-indexer/opensearch.yml`` and the cluster settings with ``GET _cluster/settings?flat_settings=true``.

#. Verify network connectivity. Confirm that the Wazuh indexer can reach the Wazuh CTI API over HTTPS on port 443 through any firewall or proxy. The check passes when ``curl`` connects and verifies the certificate, even though the response is a ``404``.

   .. code-block:: console

      $ curl -v https://cti.wazuh.com/api/v1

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

   If the request returns a ``502`` status, the Wazuh indexer can't retrieve the subscription plan from the Wazuh CTI service. The registration is unchanged. Check the connectivity to Wazuh CTI and try again later.

#. Check the content category synchronization state. Run the following command:

   .. code-block:: console

      $ curl -k -u <WAZUH_INDEXER_USERNAME>:<WAZUH_INDEXER_PASSWORD> \
        "https://<WAZUH_INDEXER_IP>:9200/.wazuh-cti-consumers/_search?pretty"

   Review the ``status``, ``local_offset``, and ``remote_offset`` fields for the affected content category.

   -  If ``local_offset`` equals ``remote_offset``, the content category is synchronized with the currently available content.
   -  If ``local_offset`` is lower than ``remote_offset``, newer content is available but isn't synchronized yet.
   -  If ``local_offset`` is ``0``, the content category hasn't completed its initial synchronization, or is applying a newly registered plan. If scheduled synchronization is disabled, trigger a content synchronization.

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

CTI synchronization fails behind a TLS-intercepting proxy
---------------------------------------------------------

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

Trigger a content synchronization, as :ref:`Triggering a content synchronization <wazuh_cti_triggering_sync>` describes. Wait about a minute, then check that ``/var/log/wazuh-indexer/wazuh-cluster.log`` shows no new ``PKIX path building failed`` errors.

.. note::

   The copied truststore doesn't receive the CA updates of later Wazuh indexer packages. After you upgrade the Wazuh indexer, copy the truststore and import the CA certificate again.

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
