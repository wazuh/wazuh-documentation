.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: Learn what to expect when the Wazuh central components run without an Internet connection, how to update the detection content offline, and which outbound access to allow if the deployment goes online.

Running Wazuh offline
=====================

Threat detection and vulnerability detection work without Internet access, because the Wazuh indexer and Wazuh manager packages include their detection content. To load newer content, see :ref:`Updating the content offline <offline_installation_updating_content>`.

-  After the first start, the Wazuh indexer loads the content bundled in its package, such as the ruleset and the indicators of compromise (IoCs). Detections are complete only after this load. To check it, run the ``.wazuh-cti-consumers`` query in :ref:`Updating the content offline <offline_installation_updating_content>`. Each content type shows ``ready`` when it has loaded.
-  The Wazuh manager discards incoming events until it logs ``[CMSync] Event processing is now active``. In tests, this took about 5 minutes on the first start, and a few seconds after a restart. Vulnerability detection starts when the Wazuh manager logs ``CVE feed fully loaded``, followed by ``per-agent scans unblocked``. Until then, it can log ``CVE feed not yet available``. The first load takes from a few minutes to about 2 hours, depending on the host. Run the following command on a Wazuh manager node to check both:

   .. code-block:: console

      # grep -E 'Event processing is now active|CVE feed fully loaded' /var/wazuh-manager/logs/wazuh-manager.log

-  After each start, and then once a day, the Wazuh manager tries to download a GeoIP manifest. Each failed try logs a ``[Geo::Manager] Cannot download manifest from '<URL>': <REASON>`` warning.
-  Each Wazuh indexer node also logs a ``[Geo::Manager] Cannot download manifest from '<URL>': <REASON>`` warning in ``/var/log/wazuh-indexer/wazuh-engine.log`` when it starts and once a day. It keeps using the GeoIP databases of its package.
-  The Wazuh indexer tries to update its content from Wazuh CTI when it starts and on its update schedule. If you set ``plugins.content_manager.catalog.update_on_start`` to ``false``, the Wazuh indexer loads no content until you send the request in step 4 of :ref:`Updating the content offline <offline_installation_updating_content>`. Without Internet access, it logs these expected ``WARN`` and ``ERROR`` messages in ``/var/log/wazuh-indexer/wazuh-cluster.log``:

   -  ``Could not reach catalog URL``
   -  ``CTI API request [<REQUEST>] failed (<REASON>); retrying in <N>s (attempt <N>/<N>).``
   -  ``retrying the startup sync once in <N> ms``
   -  ``<CONTENT_TYPE> did not fully synchronize this pass (unreachable feed, indices not yet provisioned, or a phase left pending); retrying.``
   -  ``Synchronization failed; triggering one immediate retry.``
   -  ``Couldn't obtain catalog plans from CTI``, which a Wazuh dashboard login can add
   -  ``Couldn't obtain consumer from CTI``
   -  ``Immediate retry also failed; waiting for the next scheduled run.``

-  Optionally, set ``plugins.content_manager.telemetry.enabled: false`` in ``/etc/wazuh-indexer/opensearch.yml``. It stops only the daily update-check ping and its log lines.
-  If the deployment gets Internet access later, allow outbound HTTPS on port 443/TCP for updates. The Wazuh indexer and Wazuh manager nodes download GeoIP databases from ``api.cloud.wazuh.com``. The Wazuh indexer nodes download ruleset, IoC, and vulnerability content from ``api.pre.cloud.wazuh.com``.

.. _offline_installation_updating_content:

Updating the content offline
----------------------------

To update the detection content, load newer snapshots from Wazuh CTI:

#. On a Wazuh indexer node, display the snapshot manifest. Each snapshot, such as ``vulnerabilities.zip``, has a ``resource`` value, which is the Wazuh CTI address you use in the next step:

   .. code-block:: console

      # cat /usr/share/wazuh-indexer/plugins/wazuh-indexer-content-manager/snapshots/manifest.json

   The output looks like the following example. The ``resource`` line of each snapshot holds its address:

   .. code-block:: none
      :class: output

      {
        "vulnerabilities.zip": {
          "name": "public-vulnerabilities-5",
          "context": "t1-vulnerabilities-5",
          "type": "cti:catalog:consumer:vulnerabilities",
          "resource": "https://api.pre.cloud.wazuh.com/api/v1/catalog/contexts/t1-vulnerabilities-5/consumers/public-vulnerabilities-5",
          "is_public": true,
          "remote_offset": 1134726
        },
        "iocs.zip": {
          "name": "public-iocs-5",
          "context": "t1-iocs-5",
          "type": "cti:catalog:consumer:iocs",
          "resource": "https://api.pre.cloud.wazuh.com/api/v1/catalog/contexts/t1-iocs-5/consumers/public-iocs-5",
          "is_public": true,
          "remote_offset": 1368060
        },
        "ruleset.zip": {
          "name": "t1-public-ruleset-5-rc3",
          "context": "t1-ruleset-5",
          "type": "cti:catalog:consumer:ruleset",
          "resource": "https://api.pre.cloud.wazuh.com/api/v1/catalog/contexts/t1-ruleset-5/consumers/public-ruleset-5",
          "is_public": true,
          "remote_offset": 1056
        }
      }

#. On a system with Internet access, download the latest snapshot of each content type you want to update. The command needs ``curl`` and ``python3`` on that system. Replace ``<RESOURCE>`` with its ``resource`` value, and ``<FILE>`` with its name in the manifest, which is ``vulnerabilities.zip``, ``ruleset.zip``, or ``iocs.zip``:

   .. code-block:: console

      # curl -sSf -o <FILE> "$(curl -sSf "<RESOURCE>" | python3 -c 'import json,sys; print(json.load(sys.stdin)["data"]["last_snapshot_link"])')"

#. Check that each file isn't empty with ``ls -l <FILE>``. Copy the files to every Wazuh indexer node, and place them in the snapshots directory:

   .. code-block:: console

      # install -m 0640 -o wazuh-indexer -g wazuh-indexer <FILE> /usr/share/wazuh-indexer/plugins/wazuh-indexer-content-manager/snapshots/

#. On one Wazuh indexer node, request the update and enter the ``admin`` password. Replace ``<WAZUH_INDEXER_ADDRESS>`` with the ``network.host`` value in ``/etc/wazuh-indexer/opensearch.yml`` on that node, or with ``127.0.0.1`` if that value is ``0.0.0.0``:

   .. code-block:: console

      # curl --cacert /etc/wazuh-indexer/export/ca.pem -u admin -X POST "https://<WAZUH_INDEXER_ADDRESS>:9200/_plugins/_content_manager/update?offline=true"

   The response shows ``"status":202`` when the Wazuh indexer accepts the request. A ``409`` response with ``A content update is already in progress.`` means another content update is still running. Without Internet access, the Wazuh indexer tries an online update when it starts and then every hour. Each try holds the update for about 25 minutes. The request is accepted after ``/var/log/wazuh-indexer/wazuh-cluster.log`` shows ``Immediate retry also failed; waiting for the next scheduled run.`` Send the request again every few minutes until it answers ``202``. After it loads a file, the Wazuh indexer renames it, for example to ``vulnerabilities.stable.zip``. A ``400`` response means the snapshots directory holds no new file to load.

#. Check that each content type shows ``ready``. Loading the vulnerability content takes a few minutes. Use the same address as in the previous step:

   .. code-block:: console

      # curl --cacert /etc/wazuh-indexer/export/ca.pem -u admin "https://<WAZUH_INDEXER_ADDRESS>:9200/.wazuh-cti-consumers/_search?filter_path=hits.hits._source.type,hits.hits._source.status,hits.hits._source.local_offset&pretty"

   The Wazuh manager loads the new vulnerability content from the Wazuh indexer at its next feed update. The ``feed-update-interval`` setting sets how often it runs, 60 minutes by default. Run the following command on a Wazuh manager node to check it:

   .. code-block:: console

      # grep 'Feed update process completed (changed=true)' /var/wazuh-manager/logs/wazuh-manager.log | tail -1

   The update is done when the output shows a line newer than your update request. The ``local_offset`` value rises only when the snapshot holds newer content. If it stays the same, the Wazuh manager logs ``Feed update process completed (changed=false)``, and there was nothing new to load.

Next steps
----------

Next, install a Wazuh agent on each endpoint you want to monitor, as described in :doc:`Install Wazuh agents on hosts without Internet access <install-agents>`.

To uninstall all the Wazuh central components, see the :doc:`Uninstalling the Wazuh central components </installation-guide/uninstalling-wazuh/central-components>` section.
