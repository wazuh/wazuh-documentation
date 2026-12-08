.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: Learn how to restore a backup of your Wazuh central components, including the Wazuh indexer security configuration and a Wazuh indexer snapshot, on a new installation.

Wazuh central components
========================

Perform the following actions to restore the Wazuh central component data, depending on your deployment type.

.. note::

   For a multi-node setup, there must be a backup file for each node in the cluster. You need root user privileges to execute the commands below. On a default installation, some cp commands report cannot stat because the folder is empty, such as ``jvm.options.d``, agentless, multigroups, and reports. You can ignore these messages.

Single-node data restoration
----------------------------

You need to have a new installation of Wazuh. Follow the :doc:`/quickstart` documentation to perform a fresh installation of the Wazuh central components on a new server.

Perform the following steps to restore the data on a single-node deployment.

Preparing the data restoration
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

#. Compress the files generated after performing the steps in the :doc:`../creating/index` section and transfer them to the new server:

   .. code-block:: console

      # (umask 077 && tar -cvzf wazuh_central_components.tar.gz ~/wazuh_files_backup/)

#. Move the compressed file to the root ``/`` directory of your node:

   .. code-block:: console

      # mv wazuh_central_components.tar.gz /
      # cd /

#. Decompress the backup files and change to the backup directory. Replace ``<DATE_TIME>`` with its name, which is the date and time of the backup:

   .. code-block:: console
      :emphasize-lines: 2

      # tar -xzvf wazuh_central_components.tar.gz
      # cd ~/wazuh_files_backup/<DATE_TIME>

Restoring Wazuh indexer files
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Perform the following steps to restore Wazuh indexer files on the new server.

#. Stop the Wazuh indexer to prevent any modifications to the Wazuh indexer files during the restoration process:

   .. code-block:: console

      # systemctl stop wazuh-indexer

#. Restore the Wazuh indexer configuration files and change the file permissions and ownership accordingly:

   .. code-block:: console

      # cp etc/wazuh-indexer/jvm.options /etc/wazuh-indexer/jvm.options
      # chown wazuh-indexer:wazuh-indexer /etc/wazuh-indexer/jvm.options
      # cp -r etc/wazuh-indexer/jvm.options.d/* /etc/wazuh-indexer/jvm.options.d/
      # chown wazuh-indexer:wazuh-indexer /etc/wazuh-indexer/jvm.options.d
      # cp etc/wazuh-indexer/log4j2.properties /etc/wazuh-indexer/log4j2.properties
      # chown wazuh-indexer:wazuh-indexer /etc/wazuh-indexer/log4j2.properties
      # cp etc/wazuh-indexer/opensearch.keystore /etc/wazuh-indexer/opensearch.keystore
      # chown wazuh-indexer:wazuh-indexer /etc/wazuh-indexer/opensearch.keystore
      # cp -r etc/wazuh-indexer/opensearch-observability/* /etc/wazuh-indexer/opensearch-observability/
      # chown -R wazuh-indexer:wazuh-indexer /etc/wazuh-indexer/opensearch-observability/
      # cp -r etc/wazuh-indexer/opensearch-reports-scheduler/* /etc/wazuh-indexer/opensearch-reports-scheduler/
      # chown -R wazuh-indexer:wazuh-indexer /etc/wazuh-indexer/opensearch-reports-scheduler/
      # cp usr/lib/sysctl.d/wazuh-indexer.conf /usr/lib/sysctl.d/wazuh-indexer.conf

   Keep the ``opensearch.yml`` file of the new installation. It holds the node name, address, and certificate names of the new node. If you changed other settings in the old file, compare it with ``etc/wazuh-indexer/opensearch.yml`` in the backup and copy those settings over.

#. Restore the snapshot repository from the backup and add it to the Wazuh indexer configuration:

   .. code-block:: console

      # mkdir -p /mnt/snapshots
      # rsync -a mnt/snapshots/ /mnt/snapshots/
      # chown -R wazuh-indexer:wazuh-indexer /mnt/snapshots
      # echo "path.repo: /mnt/snapshots" >> /etc/wazuh-indexer/opensearch.yml

#. Start the Wazuh indexer service:

   .. code-block:: console

      # systemctl start wazuh-indexer

Restoring the Wazuh indexer security configuration
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Restore the internal users, roles, role mappings, tenants, and authentication settings of your old deployment. Stop the Wazuh manager, Filebeat, and the Wazuh dashboard, then restore the configuration. The services use the new passwords, which stop working after the restore. Stopping them also keeps them from writing to the indices you restore in the next section. You start them again when you restore the Wazuh server and Wazuh dashboard files.

Run the ``systemctl`` command on every node where these services run. Run the ``securityadmin.sh`` command on the Wazuh indexer node.

.. code-block:: console

   # systemctl stop wazuh-manager filebeat wazuh-dashboard
   # export JAVA_HOME=/usr/share/wazuh-indexer/jdk/ && bash /usr/share/wazuh-indexer/plugins/opensearch-security/tools/securityadmin.sh -cd indexer-security/ -icl -nhnv -cacert /etc/wazuh-indexer/certs/root-ca.pem -cert /etc/wazuh-indexer/certs/admin.pem -key /etc/wazuh-indexer/certs/admin-key.pem -h 127.0.0.1

After this step, the Wazuh indexer users, including ``admin`` and ``kibanaserver``, have the passwords of your old deployment. The passwords in the new ``wazuh-install-files.tar`` file no longer apply. The Filebeat, Wazuh manager, and Wazuh dashboard keystores that you restore in the next sections hold the same old passwords.

Restoring the Wazuh indexer data
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Restore the indices from the snapshot you took during the backup. The restore keeps the original timestamps of alerts and archives.

#. Register the snapshot repository.

   .. code-block:: console

      # curl -k --cert /etc/wazuh-indexer/certs/admin.pem --key /etc/wazuh-indexer/certs/admin-key.pem -X PUT "https://127.0.0.1:9200/_snapshot/wazuh-backup" -H 'Content-Type: application/json' -d '{"type": "fs", "settings": {"location": "/mnt/snapshots"}}'

#. List the snapshots in the repository and find the one you took during the backup:

   .. code-block:: console

      # curl -k --cert /etc/wazuh-indexer/certs/admin.pem --key /etc/wazuh-indexer/certs/admin-key.pem "https://127.0.0.1:9200/_cat/snapshots/wazuh-backup?v"

#. Delete the indices that the new installation created and that the snapshot also holds. A restore can't overwrite an open index.

   .. code-block:: console

      # curl -k --cert /etc/wazuh-indexer/certs/admin.pem --key /etc/wazuh-indexer/certs/admin-key.pem -X DELETE "https://127.0.0.1:9200/wazuh-alerts-*,wazuh-archives-*,wazuh-monitoring-*,wazuh-statistics-*,.kibana*,.opendistro-ism-config?ignore_unavailable=true"

#. Restore the indices. Replace ``<SNAPSHOT_NAME>`` with the name of your snapshot.

   .. code-block:: console

      # curl -k --cert /etc/wazuh-indexer/certs/admin.pem --key /etc/wazuh-indexer/certs/admin-key.pem -X POST "https://127.0.0.1:9200/_snapshot/wazuh-backup/<SNAPSHOT_NAME>/_restore?wait_for_completion=true" -H 'Content-Type: application/json' -d '{"indices": "wazuh-alerts-*,wazuh-archives-*,wazuh-monitoring-*,wazuh-statistics-*,.kibana*,.opendistro-ism-config", "ignore_unavailable": true, "include_global_state": false}'
      # curl -k --cert /etc/wazuh-indexer/certs/admin.pem --key /etc/wazuh-indexer/certs/admin-key.pem -X DELETE "https://127.0.0.1:9200/wazuh-states-*-<NEW_NAME>"
      # curl -k --cert /etc/wazuh-indexer/certs/admin.pem --key /etc/wazuh-indexer/certs/admin-key.pem -X POST "https://127.0.0.1:9200/_snapshot/wazuh-backup/<SNAPSHOT_NAME>/_restore?wait_for_completion=true" -H 'Content-Type: application/json' -d '{"indices": "wazuh-states-*", "rename_pattern": "(wazuh-states-.*)-<OLD_NAME>", "rename_replacement": "$1-<NEW_NAME>", "include_global_state": false}'

   Both restore responses show ``"failed":0`` in the shards object. The last two commands restore the ``wazuh-states-*`` indices, which hold the inventory and vulnerability states, under their new name. Replace ``<OLD_NAME>`` with the old Wazuh server host name, or the cluster name on a Wazuh server cluster. Replace ``<NEW_NAME>`` with the same value on the new deployment. The ``host-info.txt`` file in the backup shows the old host name.

.. _restoring-server-single-node:

Restoring Wazuh server files
^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Perform the following steps to restore Wazuh server files on the new server:

#. Stop the Wazuh manager and Filebeat to prevent any modification to the Wazuh server files during the restore process:

   .. code-block:: console

      # systemctl stop filebeat
      # systemctl stop wazuh-manager

#. Copy the Wazuh server data and configuration files, and change the file permissions and ownership accordingly:

   .. code-block:: console

      # cp etc/filebeat/filebeat.reference.yml /etc/filebeat/
      # cp var/lib/filebeat/filebeat.keystore /var/lib/filebeat/
      # cp etc/filebeat/fields.yml /etc/filebeat/
      # cp -r etc/filebeat/modules.d/* /etc/filebeat/modules.d/
      # if [ -d etc/postfix ]; then cp -r etc/postfix/* /etc/postfix/; fi
      # cp var/ossec/etc/client.keys /var/ossec/etc/
      # chown root:wazuh /var/ossec/etc/client.keys
      # cp -r var/ossec/etc/sslmanager* /var/ossec/etc/
      # cp var/ossec/etc/ossec.conf /var/ossec/etc/
      # chown root:wazuh /var/ossec/etc/ossec.conf
      # cp var/ossec/etc/internal_options.conf /var/ossec/etc/
      # chown root:wazuh /var/ossec/etc/internal_options.conf
      # cp var/ossec/etc/local_internal_options.conf /var/ossec/etc/
      # chown root:wazuh /var/ossec/etc/local_internal_options.conf
      # cp -rp var/ossec/etc/rules/* /var/ossec/etc/rules/
      # cp -rp var/ossec/etc/decoders/* /var/ossec/etc/decoders
      # cp -rp var/ossec/etc/lists/* /var/ossec/etc/lists/
      # cp -rp var/ossec/etc/shared/* /var/ossec/etc/shared/
      # chown root:wazuh /var/ossec/etc/shared/ar.conf
      # rsync -a --exclude '/alerts/**.json' --exclude '/alerts/**.log' --exclude '/archives/**.json' --exclude '/archives/**.log' var/ossec/logs/ /var/ossec/logs/
      # cp -r var/ossec/queue/agentless/*  /var/ossec/queue/agentless/
      # chown -R wazuh:wazuh /var/ossec/queue/agentless/
      # cp var/ossec/queue/agents-timestamp /var/ossec/queue/
      # chown root:wazuh /var/ossec/queue/agents-timestamp
      # cp -r var/ossec/queue/fts/* /var/ossec/queue/fts/
      # chown -R wazuh:wazuh /var/ossec/queue/fts/
      # cp -r var/ossec/queue/keystore/* /var/ossec/queue/keystore/
      # cp -r var/ossec/queue/rids/* /var/ossec/queue/rids/
      # chown -R wazuh:wazuh /var/ossec/queue/rids/
      # cp -r var/ossec/stats/* /var/ossec/stats/
      # chown -R wazuh:wazuh /var/ossec/stats/
      # cp -r var/ossec/var/multigroups/* /var/ossec/var/multigroups/
      # chown -R wazuh:wazuh /var/ossec/var/multigroups/

   The alert and archive files of the day of the backup, ``.json`` and ``.log``, aren't compressed yet. They stay in the backup folder. The snapshot already holds their events, and Filebeat indexes them a second time if you restore them. Older days are compressed (``.json.gz``) and are restored.

   If your old deployment indexed archives, set ``archives: enabled: true`` in ``/etc/filebeat/filebeat.yml`` again. Keep the rest of the new ``filebeat.yml`` file, which points to the new Wazuh indexer nodes.

   If the new Wazuh indexer has a different address, set each ``<host>`` in the ``<indexer>`` section of ``/var/ossec/etc/ossec.conf`` to the new address. If the new Wazuh server runs a different operating system, check the ``<localfile>`` blocks. The restored file monitors the log files of the old operating system.

#. Restore certificates for Wazuh agent and Wazuh server communication, and additional configuration files if present:

   .. code-block:: console

      # cp -r var/ossec/etc/*.pem /var/ossec/etc/
      # chown -R root:wazuh /var/ossec/etc/*.pem
      # if [ -f var/ossec/etc/authd.pass ]; then cp var/ossec/etc/authd.pass /var/ossec/etc/ && chown root:wazuh /var/ossec/etc/authd.pass; fi

#. Restore your custom files. If you have custom active response scripts, integrations, or wodles, adapt the following commands accordingly:

   .. code-block:: console

      # cp var/ossec/active-response/bin/<CUSTOM_ACTIVE_RESPONSE_SCRIPT> /var/ossec/active-response/bin/
      # chown root:wazuh /var/ossec/active-response/bin/<CUSTOM_ACTIVE_RESPONSE_SCRIPT>
      # cp var/ossec/integrations/<CUSTOM_INTEGRATION_SCRIPT> /var/ossec/integrations/
      # chown root:wazuh /var/ossec/integrations/<CUSTOM_INTEGRATION_SCRIPT>
      # cp var/ossec/wodles/<CUSTOM_WODLE_SCRIPT> /var/ossec/wodles/
      # chown root:wazuh /var/ossec/wodles/<CUSTOM_WODLE_SCRIPT>

#. Restore the Wazuh databases that contain collected data from the Wazuh agents:

   .. code-block:: console

      # cp var/ossec/queue/db/* /var/ossec/queue/db/
      # chown -R wazuh:wazuh /var/ossec/queue/db/

#. Restore the Wazuh server API configuration and RBAC database. On a multi-node cluster, do this on the master node only:

   .. code-block:: console

      # cp var/ossec/api/configuration/api.yaml /var/ossec/api/configuration/
      # chown root:wazuh /var/ossec/api/configuration/api.yaml
      # cp -r var/ossec/api/configuration/security/* /var/ossec/api/configuration/security/
      # chown wazuh:wazuh /var/ossec/api/configuration/security/*

   The restored RBAC database contains the Wazuh server API users and passwords of your old deployment, including ``wazuh`` and ``wazuh-wui``. Use the old passwords, not the ones in the new ``wazuh-install-files.tar`` file. Restore the ``wazuh.yml`` file on the Wazuh dashboard as described below.

#. Start the Filebeat service:

   .. code-block:: console

      # systemctl start filebeat

#. Start the Wazuh manager service:

   .. code-block:: console

      # systemctl start wazuh-manager

Restoring Wazuh dashboard files
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Perform the following steps to restore Wazuh reports and custom images on the new server if you have any from your backup.

#. Restore your Wazuh reports using the following command:

   .. code-block:: console

      # mkdir -p /usr/share/wazuh-dashboard/data/wazuh/downloads/reports/
      # cp -r usr/share/wazuh-dashboard/data/wazuh/downloads/reports/* /usr/share/wazuh-dashboard/data/wazuh/downloads/reports/
      # chown -R wazuh-dashboard:wazuh-dashboard /usr/share/wazuh-dashboard/data/wazuh/downloads/

#. Restore the Wazuh dashboard application configuration and keystore, which contain the ``wazuh-wui`` and ``kibanaserver`` passwords of your old deployment. Then restart the Wazuh dashboard:

   .. code-block:: console

      # cp usr/share/wazuh-dashboard/data/wazuh/config/wazuh.yml /usr/share/wazuh-dashboard/data/wazuh/config/wazuh.yml
      # chown wazuh-dashboard:wazuh-dashboard /usr/share/wazuh-dashboard/data/wazuh/config/wazuh.yml
      # cp etc/wazuh-dashboard/opensearch_dashboards.keystore /etc/wazuh-dashboard/
      # chown wazuh-dashboard:wazuh-dashboard /etc/wazuh-dashboard/opensearch_dashboards.keystore
      # systemctl restart wazuh-dashboard

   In a distributed deployment, update the ``url`` value of each entry under ``hosts`` in ``wazuh.yml`` with the address of the new Wazuh server, and restart the Wazuh dashboard again.

#. Navigate to **Dashboard management > App Settings > Custom branding** from the Wazuh dashboard and upload your custom images. They are in ``usr/share/wazuh-dashboard/plugins/wazuh/public/assets/custom/images/`` in the backup folder. Until you upload them, the Wazuh dashboard shows a broken logo.

Restoring old alerts from a backup without a snapshot
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Skip this section if you restored a snapshot. The alerts are already in the Wazuh indexer with their original timestamps, and these steps index them a second time.

Follow this section only if your backup has no snapshot of the Wazuh indexer data. It re-indexes alerts from the compressed alert logs. It doesn't restore archives. The restored alerts keep their original timestamps.

By default, Wazuh compresses logs older than a day. While performing old log restoration in the :ref:`restoring-server-single-node` section, the old logs remain compressed.

Perform the following actions on your Wazuh server to decompress these logs and index them in the new Wazuh indexer:

#. Create a Python script called ``recovery.py`` on your Wazuh server. This script decompresses all the old logs and stores them in the ``recovery.json`` file in the ``/tmp`` directory:

   .. code-block:: console

      # touch recovery.py

#. Add the following content to the ``recovery.py`` script:

   .. code-block:: python3

      #!/usr/bin/env python3

      import gzip
      import time
      import json
      import argparse
      import re
      import os
      from datetime import datetime
      from datetime import timedelta

      def log(msg):
          now_date = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
          final_msg = "{0} wazuh-reinjection: {1}".format(now_date, msg)
          print(final_msg)
          if log_file:
              f_log.write(final_msg + "\n")

      EPS_MAX = 400
      wazuh_path = '/var/ossec/'
      max_size=1
      log_file = None

      parser = argparse.ArgumentParser(description='Reinjection script')
      parser.add_argument('-eps','--eps', metavar='eps', type=int, required = False, help='Events per second.')
      parser.add_argument('-min', '--min_timestamp', metavar='min_timestamp', type=str, required = True, help='Min timestamp. Example: 2017-12-13T23:59:06')
      parser.add_argument('-max', '--max_timestamp', metavar='max_timestamp', type=str, required = True, help='Max timestamp. Example: 2017-12-13T23:59:06')
      parser.add_argument('-o', '--output_file', metavar='output_file', type=str, required = True, help='Output filename.')
      parser.add_argument('-log', '--log_file', metavar='log_file', type=str, required = False, help='Logs output')
      parser.add_argument('-w', '--wazuh_path', metavar='wazuh_path', type=str, required = False, help='Path to Wazuh. By default:/var/ossec/')
      parser.add_argument('-sz', '--max_size', metavar='max_size', type=float, required = False, help='Max output file size in Gb. Default: 1Gb. Example: 2.5')

      args = parser.parse_args()

      if args.log_file:
          log_file = args.log_file
          f_log = open(log_file, 'a+')


      if args.max_size:
          max_size = args.max_size

      if args.wazuh_path:
          wazuh_path = args.wazuh_path

      output_file = args.output_file

      #Gb to bytes
      max_bytes = int(max_size * 1024 * 1024 * 1024)

      if (max_bytes <= 0):
          log("Error: Incorrect max_size")
          exit(1)

      month_dict = ['Null','Jan','Feb','Mar','Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov','Dec']

      if args.eps:
          EPS_MAX = args.eps

      if EPS_MAX < 0:
          log("Error: incorrect EPS")
          exit(1)

      min_date = re.search('(\\d\\d\\d\\d)-(\\d\\d)-(\\d\\d)T\\d\\d:\\d\\d:\\d\\d', args.min_timestamp)
      if min_date:
          min_year = int(min_date.group(1))
          min_month = int(min_date.group(2))
          min_day = int(min_date.group(3))
      else:
          log("Error: Incorrect min timestamp")
          exit(1)

      max_date = re.search('(\\d\\d\\d\\d)-(\\d\\d)-(\\d\\d)T\\d\\d:\\d\\d:\\d\\d', args.max_timestamp)
      if max_date:
          max_year = int(max_date.group(1))
          max_month = int(max_date.group(2))
          max_day = int(max_date.group(3))
      else:
          log("Error: Incorrect max timestamp")
          exit(1)

      # Converting timestamp args to datetime
      min_timestamp = datetime.strptime(args.min_timestamp, '%Y-%m-%dT%H:%M:%S')
      max_timestamp = datetime.strptime(args.max_timestamp, '%Y-%m-%dT%H:%M:%S')

      chunk = 0
      written_alerts = 0
      trimmed_alerts = open(output_file, 'w')

      max_time=datetime(max_year, max_month, max_day)
      current_time=datetime(min_year, min_month, min_day)

      while current_time <= max_time:
          alert_file = "{0}logs/alerts/{1}/{2}/ossec-alerts-{3:02}.json.gz".format(wazuh_path,current_time.year,month_dict[current_time.month],current_time.day)

          if os.path.exists(alert_file):
              daily_alerts = 0
              compressed_alerts = gzip.open(alert_file, 'r')
              log("Reading file: "+ alert_file)
              for line in compressed_alerts:
                  # Transform line to json object
                  try:
                      line_json = json.loads(line.decode("utf-8", "replace"))

                      # Remove unnecessary part of the timestamp
                      string_timestamp = line_json['timestamp'][:19]

                      # Ensure timestamp integrity
                      while len(line_json['timestamp'].split("+")[0]) < 23:
                          line_json['timestamp'] = line_json['timestamp'][:20] + "0" + line_json['timestamp'][20:]

                      # Get the timestamp readable
                      event_date = datetime.strptime(string_timestamp, '%Y-%m-%dT%H:%M:%S')

                      # Check the timestamp belongs to the selected range
                      if (event_date <= max_timestamp and event_date >= min_timestamp):
                          chunk+=1
                          trimmed_alerts.write(json.dumps(line_json))
                          trimmed_alerts.write("\n")
                          trimmed_alerts.flush()
                          daily_alerts += 1
                          if chunk >= EPS_MAX:
                              chunk = 0
                              time.sleep(2)
                          if os.path.getsize(output_file) >= max_bytes:
                              trimmed_alerts.close()
                              log("Output file reached max size, setting it to zero and restarting")
                              time.sleep(EPS_MAX/100)
                              trimmed_alerts = open(output_file, 'w')

                  except ValueError as e:
                      print("Oops! Something went wrong reading: {}".format(line))
                      print("This is the error: {}".format(str(e)))

              compressed_alerts.close()
              log("Extracted {0} alerts from day {1}-{2}-{3}".format(daily_alerts,current_time.day,month_dict[current_time.month],current_time.year))
          else:
              log("Couldn't find file {}".format(alert_file))

          #Move to next file
          current_time += timedelta(days=1)

      trimmed_alerts.close()

   While you run the ``recovery.py`` script, you need to consider the following parameters:

   .. code-block:: none

      usage: recovery.py [-h] [-eps eps] -min min_timestamp -max max_timestamp -o
                            output_file [-log log_file] [-w wazuh_path]
                            [-sz max_size]

        -eps eps, --eps eps   Events per second. Default: 400
        -min min_timestamp, --min_timestamp min_timestamp
                              Min timestamp. Example: 2019-11-13T08:42:17
        -max max_timestamp, --max_timestamp max_timestamp
                              Max timestamp. Example: 2019-11-13T23:59:06
        -o output_file, --output_file output_file
                              Alerts output file.
        -log log_file, --log_file log_file
                              Logs output.
        -w wazuh_path, --wazuh_path wazuh_path
                              Path to Wazuh. By default:/var/ossec/
        -sz max_size, --max_size max_size
                              Max output file size in Gb. Default: 1Gb. Example: 2.5

#. Run the command below to make the ``recovery.py`` script executable:

   .. code-block:: console

      # chmod +x recovery.py

#. Execute the script using the ``nohup`` command in the background to keep it running after the session is closed. The script can take a long time, depending on the size of the old logs. Set ``-min`` to the start of the oldest day to recover, and ``-max`` to the end of the day before the backup. The day of the backup isn't compressed, so the script doesn't read it.

   Usage example:

   .. code-block:: console

      # nohup python3 ./recovery.py -eps 500 -min 2023-06-10T00:00:00 -max 2023-06-18T23:59:59 -o /tmp/recovery.json -log ./recovery.log -sz 2.5 &

#. Add the ``/tmp/recovery.json`` path to the Wazuh Filebeat module ``/usr/share/filebeat/module/wazuh/alerts/manifest.yml`` so that Filebeat sends the old alerts to the Wazuh indexer for indexing:

   .. code-block:: yaml
      :emphasize-lines: 7

      module_version: 0.1

      var:
        - name: paths
          default:
            - /var/ossec/logs/alerts/alerts.json
            - /tmp/recovery.json
        - name: index_prefix
          default: wazuh-alerts-4.x-

      input: config/alerts.yml

      ingest_pipeline: ingest/pipeline.json

#. Restart Filebeat for the changes to take effect:

   .. code-block:: console

      # systemctl restart filebeat

Verifying data restoration
^^^^^^^^^^^^^^^^^^^^^^^^^^

#. List the restored indices and their document counts, and compare them with the old deployment. The new Wazuh manager adds alerts after the restore, so the counts for the day of the restore can be higher:

   .. code-block:: console

      # curl -k --cert /etc/wazuh-indexer/certs/admin.pem --key /etc/wazuh-indexer/certs/admin-key.pem "https://127.0.0.1:9200/_cat/indices/wazuh-alerts-*,wazuh-archives-*?v&s=index"

#. Using the Wazuh dashboard, navigate to the **Threat Hunting**, **File Integrity Monitoring**, **Vulnerability Detection**, and any other modules to see if the data is restored successfully. Set the time range to cover the dates of the old deployment.

Multi-node data restoration
---------------------------

Perform the actions below to restore the Wazuh central components on their respective Wazuh nodes.

Preparing the data restoration
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

#. Compress the files generated after performing the steps in the :doc:`../creating/index` section and transfer them to the respective new servers:

   .. code-block:: console

      # (umask 077 && tar -cvzf <SERVER_HOSTNAME>.tar.gz ~/wazuh_files_backup/)

   **Where:**

   -  ``<SERVER_HOSTNAME>`` is the host name of the current server. If the host names don't show the node type, add a suffix such as ``_indexer``, ``_server``, or ``_dashboard``.

   .. note::

      Make sure that Wazuh indexer compressed files are transferred to the new Wazuh indexer nodes, Wazuh server compressed files are transferred to the new Wazuh server nodes, and Wazuh dashboard compressed files are transferred to the new Wazuh dashboard nodes.

#. Move the compressed file to the root ``/`` directory of each node:

   .. code-block:: console
      :emphasize-lines: 1

      # mv <SERVER_HOSTNAME>.tar.gz /
      # cd /

#. Decompress the backup files and change to the backup directory. Replace ``<DATE_TIME>`` with its name, which is the date and time of the backup:

   .. code-block:: console

      # tar -xzvf <SERVER_HOSTNAME>.tar.gz
      # cd ~/wazuh_files_backup/<DATE_TIME>

Restoring Wazuh indexer files
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

You need to have a new installation of the Wazuh indexer. Follow the :doc:`Wazuh indexer - Installation guide </installation-guide/wazuh-indexer/index>` to perform a fresh Wazuh indexer installation.

Perform the following steps on each Wazuh indexer node.

#. Stop the Wazuh indexer to prevent any modification to the Wazuh indexer files during the restore process:

   .. code-block:: console

      # systemctl stop wazuh-indexer

#. Restore the Wazuh indexer configuration files, and change the file permissions and ownership accordingly:

   .. code-block:: console

      # cp etc/wazuh-indexer/jvm.options /etc/wazuh-indexer/jvm.options
      # chown wazuh-indexer:wazuh-indexer /etc/wazuh-indexer/jvm.options
      # cp -r etc/wazuh-indexer/jvm.options.d/* /etc/wazuh-indexer/jvm.options.d/
      # chown wazuh-indexer:wazuh-indexer /etc/wazuh-indexer/jvm.options.d
      # cp etc/wazuh-indexer/log4j2.properties /etc/wazuh-indexer/log4j2.properties
      # chown wazuh-indexer:wazuh-indexer /etc/wazuh-indexer/log4j2.properties
      # cp etc/wazuh-indexer/opensearch.keystore /etc/wazuh-indexer/opensearch.keystore
      # chown wazuh-indexer:wazuh-indexer /etc/wazuh-indexer/opensearch.keystore
      # cp -r etc/wazuh-indexer/opensearch-observability/* /etc/wazuh-indexer/opensearch-observability/
      # chown -R wazuh-indexer:wazuh-indexer /etc/wazuh-indexer/opensearch-observability/
      # cp -r etc/wazuh-indexer/opensearch-reports-scheduler/* /etc/wazuh-indexer/opensearch-reports-scheduler/
      # chown -R wazuh-indexer:wazuh-indexer /etc/wazuh-indexer/opensearch-reports-scheduler/
      # cp usr/lib/sysctl.d/wazuh-indexer.conf /usr/lib/sysctl.d/wazuh-indexer.conf

   Keep the ``opensearch.yml`` file of the new installation. It contains the new node's name, address, and certificate names. If you changed other settings in the old file, compare it with ``etc/wazuh-indexer/opensearch.yml`` in the backup and copy those settings over.

#. Make the snapshot repository available at ``/mnt/snapshots`` and add it to the Wazuh indexer configuration. If the repository is on a shared file system, mount it on every new Wazuh indexer node as described in :ref:`Migrating Wazuh indices <migrating_indices_setup_shared_file_system>`. Skip its ``opensearch.yml`` change and restart, and run only the last command below on every node. If you copied the repository into the backup folder, run all the commands below on every node:

   .. code-block:: console

      # mkdir -p /mnt/snapshots
      # rsync -a mnt/snapshots/ /mnt/snapshots/
      # chown -R wazuh-indexer:wazuh-indexer /mnt/snapshots
      # echo "path.repo: /mnt/snapshots" >> /etc/wazuh-indexer/opensearch.yml

#. Start the Wazuh indexer service:

   .. code-block:: console

      # systemctl start wazuh-indexer

Restoring the Wazuh indexer security configuration
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Restore the internal users, roles, role mappings, tenants, and authentication settings of your old deployment. Stop the Wazuh manager, Filebeat, and the Wazuh dashboard, then restore the configuration. The services use the new passwords, which stop working after the restore. Stopping them also keeps them from writing to the indices you restore in the next section. You start them again when you restore the Wazuh server and Wazuh dashboard files.

Run the ``systemctl`` command on every node where these services run. On a node without the Wazuh dashboard, ``systemctl`` reports that its unit isn't loaded, and the other services still stop. Run the ``securityadmin.sh`` command on the Wazuh indexer node that has the ``indexer-security`` folder in its backup.

.. code-block:: console
   :emphasize-lines: 2

   # systemctl stop wazuh-manager filebeat wazuh-dashboard
   # export JAVA_HOME=/usr/share/wazuh-indexer/jdk/ && bash /usr/share/wazuh-indexer/plugins/opensearch-security/tools/securityadmin.sh -cd indexer-security/ -icl -nhnv -cacert /etc/wazuh-indexer/certs/root-ca.pem -cert /etc/wazuh-indexer/certs/admin.pem -key /etc/wazuh-indexer/certs/admin-key.pem -h <WAZUH_INDEXER_IP_ADDRESS>

Replace ``<WAZUH_INDEXER_IP_ADDRESS>`` with the ``network.host`` value in the ``/etc/wazuh-indexer/opensearch.yml`` file.

After this step, the Wazuh indexer users, including ``admin`` and ``kibanaserver``, have the passwords of your old deployment. The passwords in the new ``wazuh-install-files.tar`` file no longer apply. The Filebeat, Wazuh manager, and Wazuh dashboard keystores that you restore in the next sections hold the same old passwords.

Restoring the Wazuh indexer data
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Restore the indices from the snapshot you took during the backup. The restore keeps the original timestamps of alerts and archives.

#. Register the snapshot repository. Run this and the next steps on one Wazuh indexer node.

   .. code-block:: console

      # curl -k --cert /etc/wazuh-indexer/certs/admin.pem --key /etc/wazuh-indexer/certs/admin-key.pem -X PUT "https://<WAZUH_INDEXER_IP_ADDRESS>:9200/_snapshot/wazuh-backup" -H 'Content-Type: application/json' -d '{"type": "fs", "settings": {"location": "/mnt/snapshots"}}'

#. List the snapshots in the repository and find the one you took during the backup:

   .. code-block:: console

      # curl -k --cert /etc/wazuh-indexer/certs/admin.pem --key /etc/wazuh-indexer/certs/admin-key.pem "https://<WAZUH_INDEXER_IP_ADDRESS>:9200/_cat/snapshots/wazuh-backup?v"

#. Delete the indices that the new installation created and that the snapshot also holds. A restore can't overwrite an open index.

   .. code-block:: console

      # curl -k --cert /etc/wazuh-indexer/certs/admin.pem --key /etc/wazuh-indexer/certs/admin-key.pem -X DELETE "https://<WAZUH_INDEXER_IP_ADDRESS>:9200/wazuh-alerts-*,wazuh-archives-*,wazuh-monitoring-*,wazuh-statistics-*,.kibana*,.opendistro-ism-config?ignore_unavailable=true"

#. Restore the indices. Replace ``<SNAPSHOT_NAME>`` with the name of your snapshot.

   .. code-block:: console

      # curl -k --cert /etc/wazuh-indexer/certs/admin.pem --key /etc/wazuh-indexer/certs/admin-key.pem -X POST "https://<WAZUH_INDEXER_IP_ADDRESS>:9200/_snapshot/wazuh-backup/<SNAPSHOT_NAME>/_restore?wait_for_completion=true" -H 'Content-Type: application/json' -d '{"indices": "wazuh-alerts-*,wazuh-archives-*,wazuh-monitoring-*,wazuh-statistics-*,.kibana*,.opendistro-ism-config", "ignore_unavailable": true, "include_global_state": false}'
      # curl -k --cert /etc/wazuh-indexer/certs/admin.pem --key /etc/wazuh-indexer/certs/admin-key.pem -X DELETE "https://<WAZUH_INDEXER_IP_ADDRESS>:9200/wazuh-states-*-<NEW_NAME>"
      # curl -k --cert /etc/wazuh-indexer/certs/admin.pem --key /etc/wazuh-indexer/certs/admin-key.pem -X POST "https://<WAZUH_INDEXER_IP_ADDRESS>:9200/_snapshot/wazuh-backup/<SNAPSHOT_NAME>/_restore?wait_for_completion=true" -H 'Content-Type: application/json' -d '{"indices": "wazuh-states-*", "rename_pattern": "(wazuh-states-.*)-<OLD_NAME>", "rename_replacement": "$1-<NEW_NAME>", "include_global_state": false}'

   Both restore responses show ``"failed":0`` in the shards object. The last two commands restore the ``wazuh-states-*`` indices, which hold the inventory and vulnerability states, under their new name. Replace ``<OLD_NAME>`` with the old Wazuh server host name, or the cluster name on a Wazuh server cluster. Replace ``<NEW_NAME>`` with the same value on the new deployment. The ``host-info.txt`` file in the backup shows the old host name.

.. _restoring-server-multi-node:

Restoring Wazuh server files
^^^^^^^^^^^^^^^^^^^^^^^^^^^^

You need to have a new installation of a Wazuh server. Follow the :doc:`Wazuh server - Installation guide </installation-guide/wazuh-server/index>` to perform a multi-node Wazuh server installation. There will be at least one master node and one worker node as node types.

Run these steps on every Wazuh server node. Step 6 runs on the master node only.

#. Stop the Wazuh manager and Filebeat to prevent any modification to the Wazuh server files during the restore process:

   .. code-block:: console

      # systemctl stop filebeat
      # systemctl stop wazuh-manager

#. Copy Wazuh server data and configuration files, and change the file permissions and ownership accordingly:

   .. code-block:: console

      # cp etc/filebeat/filebeat.reference.yml /etc/filebeat/
      # cp var/lib/filebeat/filebeat.keystore /var/lib/filebeat/
      # cp etc/filebeat/fields.yml /etc/filebeat/
      # cp -r etc/filebeat/modules.d/* /etc/filebeat/modules.d/
      # if [ -d etc/postfix ]; then cp -r etc/postfix/* /etc/postfix/; fi
      # cp var/ossec/etc/client.keys /var/ossec/etc/
      # chown root:wazuh /var/ossec/etc/client.keys
      # cp -r var/ossec/etc/sslmanager* /var/ossec/etc/
      # cp var/ossec/etc/ossec.conf /var/ossec/etc/
      # chown root:wazuh /var/ossec/etc/ossec.conf
      # cp var/ossec/etc/internal_options.conf /var/ossec/etc/
      # chown root:wazuh /var/ossec/etc/internal_options.conf
      # cp var/ossec/etc/local_internal_options.conf /var/ossec/etc/
      # chown root:wazuh /var/ossec/etc/local_internal_options.conf
      # cp -rp var/ossec/etc/rules/* /var/ossec/etc/rules/
      # cp -rp var/ossec/etc/decoders/* /var/ossec/etc/decoders
      # cp -rp var/ossec/etc/lists/* /var/ossec/etc/lists/
      # cp -rp var/ossec/etc/shared/*  /var/ossec/etc/shared/
      # chown root:wazuh /var/ossec/etc/shared/ar.conf
      # rsync -a --exclude '/alerts/**.json' --exclude '/alerts/**.log' --exclude '/archives/**.json' --exclude '/archives/**.log' var/ossec/logs/ /var/ossec/logs/
      # cp -r var/ossec/queue/agentless/*  /var/ossec/queue/agentless/
      # chown -R wazuh:wazuh /var/ossec/queue/agentless/
      # cp var/ossec/queue/agents-timestamp /var/ossec/queue/
      # chown root:wazuh /var/ossec/queue/agents-timestamp
      # cp -r var/ossec/queue/fts/* /var/ossec/queue/fts/
      # chown -R wazuh:wazuh /var/ossec/queue/fts/
      # cp -r var/ossec/queue/keystore/* /var/ossec/queue/keystore/
      # cp -r var/ossec/queue/rids/* /var/ossec/queue/rids/
      # chown -R wazuh:wazuh /var/ossec/queue/rids/
      # cp -r var/ossec/stats/* /var/ossec/stats/
      # chown -R wazuh:wazuh /var/ossec/stats/
      # cp -r var/ossec/var/multigroups/* /var/ossec/var/multigroups/
      # chown -R wazuh:wazuh /var/ossec/var/multigroups/

   The alert and archive files of the day of the backup, .json and .log, aren't compressed yet. They stay in the backup folder. The snapshot already holds their events, and Filebeat indexes them a second time if you restore them. Older days are compressed (``.json.gz``) and are restored.

   If your old deployment indexed archives, set ``archives: enabled: true`` in ``/etc/filebeat/filebeat.yml`` again. Keep the rest of the new ``filebeat.yml`` file, which points to the new Wazuh indexer nodes.

   On every Wazuh server node, edit ``/var/ossec/etc/ossec.conf`` before you start the Wazuh manager. The restored file still points to the old nodes. In the ``<cluster>`` section, set ``<node>`` to the IP address of the new master node. In the ``<indexer>`` section, set each ``<host>`` to ``https://<WAZUH_INDEXER_IP_ADDRESS>:9200`` for the new Wazuh indexer nodes. If the new Wazuh server runs a different operating system, check the ``<localfile>`` blocks. The restored file monitors the log files of the old operating system.

#. Restore certificates for Wazuh agent and Wazuh server communication, and additional configuration files if present:

   .. code-block:: console

      # cp -r var/ossec/etc/*.pem /var/ossec/etc/
      # chown -R root:wazuh /var/ossec/etc/*.pem
      # if [ -f var/ossec/etc/authd.pass ]; then cp var/ossec/etc/authd.pass /var/ossec/etc/ && chown root:wazuh /var/ossec/etc/authd.pass; fi

#. Restore your custom files. If you have custom active response scripts, integrations, or wodle commands, adapt the following commands accordingly:

   .. code-block:: console

      # cp var/ossec/active-response/bin/<CUSTOM_ACTIVE_RESPONSE_SCRIPT> /var/ossec/active-response/bin/
      # chown root:wazuh /var/ossec/active-response/bin/<CUSTOM_ACTIVE_RESPONSE_SCRIPT>
      # cp var/ossec/integrations/<CUSTOM_INTEGRATION_SCRIPT> /var/ossec/integrations/
      # chown root:wazuh /var/ossec/integrations/<CUSTOM_INTEGRATION_SCRIPT>
      # cp var/ossec/wodles/<CUSTOM_WODLE_SCRIPT> /var/ossec/wodles/
      # chown root:wazuh /var/ossec/wodles/<CUSTOM_WODLE_SCRIPT>

#. Restore the Wazuh databases that contain collected data from Wazuh agents:

   .. code-block:: console

      # cp var/ossec/queue/db/* /var/ossec/queue/db/
      # chown -R wazuh:wazuh /var/ossec/queue/db/

#. Restore the Wazuh server API configuration and RBAC database. On a multi-node cluster, do this on the master node only:

   .. code-block:: console

      # cp var/ossec/api/configuration/api.yaml /var/ossec/api/configuration/
      # chown root:wazuh /var/ossec/api/configuration/api.yaml
      # cp -r var/ossec/api/configuration/security/* /var/ossec/api/configuration/security/
      # chown wazuh:wazuh /var/ossec/api/configuration/security/*

   The restored RBAC database contains the Wazuh server API users and passwords of your old deployment, including ``wazuh`` and ``wazuh-wui``. Use the old passwords, not the ones in the new ``wazuh-install-files.tar`` file. Restore the ``wazuh.yml`` file on the Wazuh dashboard as described below.

#. Start the Filebeat service:

   .. code-block:: console

      # systemctl start filebeat

#. Start the Wazuh manager service. Then run ``/var/ossec/bin/cluster_control`` ``-l`` on the master node and check that every node shows its new address:

   .. code-block:: console

      # systemctl start wazuh-manager

Restoring Wazuh dashboard files
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

You need to have a new installation of the Wazuh dashboard. Follow the :doc:`Wazuh dashboard - Installation guide </installation-guide/wazuh-dashboard/index>` to perform Wazuh dashboard installation.

Perform the following steps to restore Wazuh reports and custom images on the new server if you have any from your backup.

#. Restore your Wazuh reports using the following command:

   .. code-block:: console

      # mkdir -p /usr/share/wazuh-dashboard/data/wazuh/downloads/reports/
      # cp -r usr/share/wazuh-dashboard/data/wazuh/downloads/reports/* /usr/share/wazuh-dashboard/data/wazuh/downloads/reports/
      # chown -R wazuh-dashboard:wazuh-dashboard /usr/share/wazuh-dashboard/data/wazuh/downloads/

#. Restore the Wazuh dashboard application configuration and keystore, which contain the ``wazuh-wui`` and ``kibanaserver`` passwords of your old deployment. Then restart the Wazuh dashboard:

   .. code-block:: console

      # cp usr/share/wazuh-dashboard/data/wazuh/config/wazuh.yml /usr/share/wazuh-dashboard/data/wazuh/config/wazuh.yml
      # chown wazuh-dashboard:wazuh-dashboard /usr/share/wazuh-dashboard/data/wazuh/config/wazuh.yml
      # cp etc/wazuh-dashboard/opensearch_dashboards.keystore /etc/wazuh-dashboard/
      # chown wazuh-dashboard:wazuh-dashboard /etc/wazuh-dashboard/opensearch_dashboards.keystore
      # systemctl restart wazuh-dashboard

   In a distributed deployment, the restored ``wazuh.yml`` still points to the old Wazuh server. Set the ``url`` of each entry under ``hosts`` to the address of the new master node, and run ``systemctl`` restart wazuh-dashboard again.

#. Navigate to **Dashboard management > App Settings > Custom branding** from the Wazuh dashboard and upload your custom images. They are in ``/usr/share/wazuh-dashboard/plugins/wazuh/public/assets/custom/images/`` in the backup folder. Until you upload them, the Wazuh dashboard shows a broken logo.

Restoring old alerts from a backup without a snapshot
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Skip this section if you restored a snapshot. The alerts are already in the Wazuh indexer with their original timestamps, and these steps index them a second time.

Follow this section only if your backup has no snapshot of the Wazuh indexer data. It re-indexes alerts from the compressed alert logs. It doesn't restore archives. The restored alerts keep their original timestamps.

By default, Wazuh compresses logs older than a day. While performing log restoration in the :ref:`restoring-server-multi-node` section, the old logs remain compressed.

Perform the following actions on the master and worker nodes of your Wazuh server. They decompress the old logs and send them to the Wazuh indexer.

#. Create a Python script called ``recovery.py`` on your Wazuh server. This script decompresses all the old logs and stores them in the ``recovery.json`` file in ``/tmp`` directory.

   .. code-block:: console

      # touch recovery.py

#. Add the following content to the ``recovery.py`` script:

   .. code-block:: python3

      #!/usr/bin/env python3

      import gzip
      import time
      import json
      import argparse
      import re
      import os
      from datetime import datetime
      from datetime import timedelta

      def log(msg):
          now_date = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
          final_msg = "{0} wazuh-reinjection: {1}".format(now_date, msg)
          print(final_msg)
          if log_file:
              f_log.write(final_msg + "\n")

      EPS_MAX = 400
      wazuh_path = '/var/ossec/'
      max_size=1
      log_file = None

      parser = argparse.ArgumentParser(description='Reinjection script')
      parser.add_argument('-eps','--eps', metavar='eps', type=int, required = False, help='Events per second.')
      parser.add_argument('-min', '--min_timestamp', metavar='min_timestamp', type=str, required = True, help='Min timestamp. Example: 2017-12-13T23:59:06')
      parser.add_argument('-max', '--max_timestamp', metavar='max_timestamp', type=str, required = True, help='Max timestamp. Example: 2017-12-13T23:59:06')
      parser.add_argument('-o', '--output_file', metavar='output_file', type=str, required = True, help='Output filename.')
      parser.add_argument('-log', '--log_file', metavar='log_file', type=str, required = False, help='Logs output')
      parser.add_argument('-w', '--wazuh_path', metavar='wazuh_path', type=str, required = False, help='Path to Wazuh. By default:/var/ossec/')
      parser.add_argument('-sz', '--max_size', metavar='max_size', type=float, required = False, help='Max output file size in Gb. Default: 1Gb. Example: 2.5')

      args = parser.parse_args()

      if args.log_file:
          log_file = args.log_file
          f_log = open(log_file, 'a+')


      if args.max_size:
          max_size = args.max_size

      if args.wazuh_path:
          wazuh_path = args.wazuh_path

      output_file = args.output_file

      #Gb to bytes
      max_bytes = int(max_size * 1024 * 1024 * 1024)

      if (max_bytes <= 0):
          log("Error: Incorrect max_size")
          exit(1)

      month_dict = ['Null','Jan','Feb','Mar','Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov','Dec']

      if args.eps:
          EPS_MAX = args.eps

      if EPS_MAX < 0:
          log("Error: incorrect EPS")
          exit(1)

      min_date = re.search('(\\d\\d\\d\\d)-(\\d\\d)-(\\d\\d)T\\d\\d:\\d\\d:\\d\\d', args.min_timestamp)
      if min_date:
          min_year = int(min_date.group(1))
          min_month = int(min_date.group(2))
          min_day = int(min_date.group(3))
      else:
          log("Error: Incorrect min timestamp")
          exit(1)

      max_date = re.search('(\\d\\d\\d\\d)-(\\d\\d)-(\\d\\d)T\\d\\d:\\d\\d:\\d\\d', args.max_timestamp)
      if max_date:
          max_year = int(max_date.group(1))
          max_month = int(max_date.group(2))
          max_day = int(max_date.group(3))
      else:
          log("Error: Incorrect max timestamp")
          exit(1)

      # Converting timestamp args to datetime
      min_timestamp = datetime.strptime(args.min_timestamp, '%Y-%m-%dT%H:%M:%S')
      max_timestamp = datetime.strptime(args.max_timestamp, '%Y-%m-%dT%H:%M:%S')

      chunk = 0
      written_alerts = 0
      trimmed_alerts = open(output_file, 'w')

      max_time=datetime(max_year, max_month, max_day)
      current_time=datetime(min_year, min_month, min_day)

      while current_time <= max_time:
          alert_file = "{0}logs/alerts/{1}/{2}/ossec-alerts-{3:02}.json.gz".format(wazuh_path,current_time.year,month_dict[current_time.month],current_time.day)

          if os.path.exists(alert_file):
              daily_alerts = 0
              compressed_alerts = gzip.open(alert_file, 'r')
              log("Reading file: "+ alert_file)
              for line in compressed_alerts:
                  # Transform line to json object
                  try:
                      line_json = json.loads(line.decode("utf-8", "replace"))

                      # Remove unnecessary part of the timestamp
                      string_timestamp = line_json['timestamp'][:19]

                      # Ensure timestamp integrity
                      while len(line_json['timestamp'].split("+")[0]) < 23:
                          line_json['timestamp'] = line_json['timestamp'][:20] + "0" + line_json['timestamp'][20:]

                      # Get the timestamp readable
                      event_date = datetime.strptime(string_timestamp, '%Y-%m-%dT%H:%M:%S')

                      # Check the timestamp belongs to the selected range
                      if (event_date <= max_timestamp and event_date >= min_timestamp):
                          chunk+=1
                          trimmed_alerts.write(json.dumps(line_json))
                          trimmed_alerts.write("\n")
                          trimmed_alerts.flush()
                          daily_alerts += 1
                          if chunk >= EPS_MAX:
                              chunk = 0
                              time.sleep(2)
                          if os.path.getsize(output_file) >= max_bytes:
                              trimmed_alerts.close()
                              log("Output file reached max size, setting it to zero and restarting")
                              time.sleep(EPS_MAX/100)
                              trimmed_alerts = open(output_file, 'w')

                  except ValueError as e:
                      print("Oops! Something went wrong reading: {}".format(line))
                      print("This is the error: {}".format(str(e)))

              compressed_alerts.close()
              log("Extracted {0} alerts from day {1}-{2}-{3}".format(daily_alerts,current_time.day,month_dict[current_time.month],current_time.year))
          else:
              log("Couldn't find file {}".format(alert_file))

          #Move to next file
          current_time += timedelta(days=1)

      trimmed_alerts.close()

   While you run the ``recovery.py`` script, you need to consider the following parameters:

   .. code-block:: none

      usage: recovery.py [-h] [-eps eps] -min min_timestamp -max max_timestamp -o
                            output_file [-log log_file] [-w wazuh_path]
                            [-sz max_size]

        -eps eps, --eps eps   Events per second. Default: 400
        -min min_timestamp, --min_timestamp min_timestamp
                              Min timestamp. Example: 2019-11-13T08:42:17
        -max max_timestamp, --max_timestamp max_timestamp
                              Max timestamp. Example: 2019-11-13T23:59:06
        -o output_file, --output_file output_file
                              Alerts output file.
        -log log_file, --log_file log_file
                              Logs output.
        -w wazuh_path, --wazuh_path wazuh_path
                              Path to Wazuh. By default:/var/ossec/
        -sz max_size, --max_size max_size
                              Max output file size in Gb. Default: 1Gb. Example: 2.5

#. Run the command below to make the ``recovery.py`` script executable:

   .. code-block:: console

      # chmod +x recovery.py

#. Execute the script using the ``nohup`` command in the background to keep it running after the session is closed. The script can take a long time, depending on the size of the old logs. Set ``-min`` to the start of the oldest day to recover, and ``-max`` to the end of the day before the backup. The day of the backup isn't compressed, so the script doesn't read it.

   Usage example:

   .. code-block:: console

      # nohup python3 ./recovery.py -eps 500 -min 2023-06-10T00:00:00 -max 2023-06-18T23:59:59 -o /tmp/recovery.json -log ./recovery.log -sz 2.5 &

#. Add the ``/tmp/recovery.json`` path to the Wazuh Filebeat module ``/usr/share/filebeat/module/wazuh/alerts/manifest.yml`` so that Filebeat sends the old alerts to the Wazuh indexer for indexing:

   .. code-block:: yaml
      :emphasize-lines: 7

      module_version: 0.1

      var:
        - name: paths
          default:
            - /var/ossec/logs/alerts/alerts.json
            - /tmp/recovery.json
        - name: index_prefix
          default: wazuh-alerts-4.x-

      input: config/alerts.yml

      ingest_pipeline: ingest/pipeline.json

#. Restart Filebeat for the changes to take effect.

   .. code-block:: console

      # systemctl restart filebeat

Verifying data restoration
^^^^^^^^^^^^^^^^^^^^^^^^^^

#. List the restored indices and their document counts, and compare them with the old deployment. The new Wazuh manager adds alerts after the restore, so the counts for the day of the restore can be higher:

   .. code-block:: console

      # curl -k --cert /etc/wazuh-indexer/certs/admin.pem --key /etc/wazuh-indexer/certs/admin-key.pem "https://<WAZUH_INDEXER_IP_ADDRESS>:9200/_cat/indices/wazuh-alerts-*,wazuh-archives-*?v&s=index"

#. Using the Wazuh dashboard, navigate to the Threat Hunting, File Integrity Monitoring, Vulnerability Detection, and any other modules to see if the data is restored successfully. Set the time range to cover the dates of the old deployment.
