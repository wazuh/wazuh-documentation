.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: Migrate a Wazuh 4.14 deployment on Docker or Kubernetes to Wazuh 5.0 by moving the Wazuh agent registrations to a new Wazuh 5.0 deployment.

Migrating Docker and Kubernetes deployments
===========================================

Use the following procedures to migrate a Wazuh 4.14 deployment on Docker or Kubernetes. You deploy Wazuh 5.0 as a new deployment and move the Wazuh agent registrations to it with the ``wazuh-migrate-identity.py`` script. The migration tool, ``wazuh-migrate.sh``, covers package installations only.

The ``wazuh-migrate-identity.py`` script migrates the following data:

+---------------------------+----------------------------------------------------------------------------------------------------------+
| Data                      | Description                                                                                              |
+===========================+==========================================================================================================+
| Wazuh agent registrations | Wazuh agent IDs, names, keys, and groups. The Wazuh agents connect to Wazuh 5.0 without enrolling again. |
+---------------------------+----------------------------------------------------------------------------------------------------------+
| Custom groups             | The ``agent.conf`` file of each group and the SCA policy files that it loads.                            |
+---------------------------+----------------------------------------------------------------------------------------------------------+
| Default group settings    | Settings of a customized default ``agent.conf`` file.                                                    |
+---------------------------+----------------------------------------------------------------------------------------------------------+
| Wazuh server API users    | Wazuh server API users, roles, and policies. Optional, with the ``--with-rbac`` option.                  |
+---------------------------+----------------------------------------------------------------------------------------------------------+
| Enrollment password       | The Wazuh 4.14 enrollment password. Optional, with the ``--with-password`` option.                       |
+---------------------------+----------------------------------------------------------------------------------------------------------+

You recreate the configuration, rules, decoders, custom Wazuh indexer users and roles, and dashboard saved objects in Wazuh 5.0 yourself. You can also copy the Wazuh 4.14 alerts to the Wazuh 5.0 indexer.

Docker deployments
------------------

Use the following procedure to deploy a new Wazuh 5.0 deployment of the same type, single-node or multi-node, next to your Wazuh 4.14 deployment, on the same Docker host. Then you move the Wazuh agent registrations to it. The Wazuh 5.0 manager uses new paths and a new configuration format, and it starts with new volumes instead of the Wazuh 4.14 ones.

Prerequisites
^^^^^^^^^^^^^

You need root privileges to run the commands in this section. If you use Docker as a non-root user, run them with ``sudo``.

Replace the following placeholders in the commands of this section:

-  ``<WAZUH_4X_DIRECTORY>``: the absolute path of the directory where you cloned the Wazuh Docker repository for Wazuh 4.14, for example, ``/root/wazuh-4x``. Relative paths don't work in the ``docker run -v`` commands.
-  ``<WAZUH_4X_TAG>``: the image tag of your Wazuh 4.14 deployment, from the ``image`` field in ``<WAZUH_4X_DIRECTORY>/wazuh-docker/single-node/docker-compose.yml``, for example, ``4.14.10``.
-  ``<WAZUH_5X_DIRECTORY>``: the absolute path of a new directory for the Wazuh 5.0 clone, for example, ``/root/wazuh-5``.
-  ``<DOCKER_HOST_IP>``: the address that the Wazuh 4.14 agents connect to, which is the address in the ``<client><server><address>`` section of their ``ossec.conf`` file.

.. note::

   On a multi-node deployment, use the volumes and the service of the master node: ``master-wazuh-etc``, ``master-wazuh-queue``, ``master-wazuh-api-configuration``, and ``wazuh.master``. Use the ``multi-node`` folder instead of ``single-node`` in the paths, and the ``multi-node_`` prefix in the volume names.

.. note::

   Run ``wazuh-migrate-identity.py`` with the Python that the Wazuh manager image bundles, as the following steps do. The downloaded script isn't executable, and the Wazuh 5.0 manager image has no ``python3`` on its ``PATH``. The image doesn't include ``sqlite3`` or ``ssh`` either.

To keep the Wazuh 4.14 alerts, take the snapshot in steps 1 and 2 of :ref:`Copying the Wazuh 4.14 alerts <migration_guide_copying_the_wazuh_4_14_alerts>`. On a multi-node deployment, replace step 1 with the multi-node instructions at the end of that section. Complete these steps before you stop the Wazuh 4.14 deployment.

.. _migration_guide_exporting_the_wazuh_agent_registrations_from_wazuh_4_14:

Exporting the Wazuh agent registrations from Wazuh 4.14
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Stop the Wazuh 4.14 deployment and export the Wazuh agent registrations from its volumes. Perform the following steps:

#. Stop the Wazuh 4.14 deployment:

   .. warning::

      Don't add the ``-v`` flag to ``docker compose down``. It deletes the Wazuh 4.14 volumes, including the Wazuh agent registrations and indexed data.

   .. code-block:: console

      # cd <WAZUH_4X_DIRECTORY>/wazuh-docker/single-node/
      # docker compose down

   List the Wazuh 4.14 volumes. Docker Compose names them after the deployment directory, for example ``single-node_wazuh_etc``. If your volume names don't start with ``single-node_``, use their prefix in the following steps:

   .. code-block:: console

      # docker volume ls --filter name=wazuh

   The Wazuh 4.14 agents keep running. Until you connect them to Wazuh 5.0, they log ``(1216): Unable to connect`` and keep retrying.

#. Download the ``wazuh-migrate-identity.py`` script and create a directory for the export:

   .. code-block:: console

      # curl -fsSLo <WAZUH_4X_DIRECTORY>/wazuh-docker/single-node/wazuh-migrate-identity.py https://raw.githubusercontent.com/wazuh/wazuh/v|WAZUH_CURRENT_TAG|/tools/migration/wazuh-migrate-identity.py
      # mkdir <WAZUH_4X_DIRECTORY>/wazuh-docker/single-node/wazuh-4x-bundle

#. Preview the export. The command runs the ``wazuh-migrate-identity.py`` script in a one-off container of your Wazuh 4.14 manager image, with the Wazuh 4.14 volumes mounted read-only:

   .. code-block:: console

      # docker run --rm --entrypoint /var/ossec/framework/python/bin/python3 \
        -v single-node_wazuh_etc:/var/ossec/etc:ro \
        -v single-node_wazuh_queue:/var/ossec/queue:ro \
        -v single-node_wazuh_api_configuration:/var/ossec/api/configuration:ro \
        -v <WAZUH_4X_DIRECTORY>/wazuh-docker/single-node/wazuh-migrate-identity.py:/wazuh-migrate-identity.py:ro \
        -v <WAZUH_4X_DIRECTORY>/wazuh-docker/single-node/wazuh-4x-bundle:/bundle \
        wazuh/wazuh-manager:<WAZUH_4X_TAG> /wazuh-migrate-identity.py export /bundle/identity --with-rbac --dry-run

   The ``--with-rbac`` option exports the Wazuh server API users, roles, and policies. Add ``--with-password`` to also export the enrollment password, which Wazuh 4.14 agents use only if they still need to enroll. The output ends with a ``Review before going on`` list. It names the group files that the tool doesn't migrate and the Wazuh 4.14 manager settings to recreate in Wazuh 5.0. Note each item, and act on it after you deploy Wazuh 5.0, as described in :ref:`Recreating the configuration <migration_guide_recreating_the_configuration>`. For example, the list can name files to copy from ``/var/ossec/etc/shared/default/`` on Wazuh 4.14 to ``/etc/wazuh-manager/shared/default/`` on Wazuh 5.0. The Wazuh 4.14 agents use these files for rootkit checks until you upgrade them.

#. Run the same command without ``--dry-run`` to export the Wazuh agent registrations. The output is similar to the following:

   .. code-block:: none

      Exported 1 agent(s) and 1 group(s) from 4.14.10
      Bundle: /bundle/identity
      It carries agent keys and API password hashes. Move it like a credential.

   The ``wazuh-4x-bundle/identity/`` directory contains Wazuh agent keys and password hashes, and only root can read it. Handle it as a credential. You delete it at the end of this procedure.

Deploying Wazuh 5.0 for the migration
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Deploy a Wazuh 5.0 deployment next to the Wazuh 4.14 deployment. The Wazuh manager ports stay closed until the import is complete. Perform the following steps:

#. Clone the Wazuh Docker repository into a new directory, then go to its ``single-node`` directory:

   .. code-block:: console

      # mkdir -p <WAZUH_5X_DIRECTORY>
      # cd <WAZUH_5X_DIRECTORY>
      # git clone https://github.com/wazuh/wazuh-docker.git -b v|WAZUH_CURRENT_DOCKER_TAG|
      # cd wazuh-docker/single-node/

#. Set a Docker Compose project name for the Wazuh 5.0 deployment. Do this before you run any ``docker compose`` command in this directory:

   .. code-block:: console

      # echo "COMPOSE_PROJECT_NAME=wazuh-5" > <WAZUH_5X_DIRECTORY>/wazuh-docker/single-node/.env

   The project name keeps the two deployments apart. Use a project name that no other Docker Compose deployment on the host uses, because deployments with the same project name share volumes. The Wazuh 5.0 ``docker-compose.yml`` file uses the same volume names as Wazuh 4.14, such as ``wazuh_etc`` and ``wazuh_queue``. With the ``wazuh-5`` project name, the Wazuh 5.0 volumes are named ``wazuh-5_wazuh_etc`` and so on. Keep the ``.env`` file, because Docker Compose reads it in every later command in this directory.

#. Prepare the certificates and create the credentials, as described in Prepare the certificates and Create the credentials in :doc:`Wazuh Docker deployment </deployment-options/docker/wazuh-container>`. Run the commands from ``<WAZUH_5X_DIRECTORY>/wazuh-docker/single-node/``. Pass ``--agent-san <DOCKER_HOST_IP>`` to the certificate creation script, because ``config.yml`` lists only container names. Repeat ``--agent-san`` for every other address that the Wazuh 4.14 agents connect to, such as a DNS name.

#. Start the Wazuh 5.0 deployment without publishing the Wazuh manager ports. With the ports closed, no Wazuh agent reaches the Wazuh manager before the import. This step requires Docker Compose 2.24 or later:

   .. code-block:: console

      # printf 'services:\n  wazuh.manager:\n    ports: !reset []\n' > docker-compose.migration.yml
      # docker compose -f docker-compose.yml -f docker-compose.migration.yml up -d

   On a multi-node deployment, the ``nginx`` service publishes the Wazuh agent ports ``1514`` and ``1517``. Reset the ports of both ``wazuh.master`` and ``nginx`` in the override file instead, and start the deployment with the same ``docker compose`` command:

   .. code-block:: console

      # printf 'services:\n  wazuh.master:\n    ports: !reset []\n  nginx:\n    ports: !reset []\n' > docker-compose.migration.yml

#. Wait until ``docker compose ps`` shows the containers as ``(healthy)``, and the ``PORTS`` column of the Wazuh manager shows no ``0.0.0.0`` address. On a multi-node deployment, the ``nginx`` container shows ``Up``, without a health status:

   .. code-block:: console

      # docker compose ps

Importing the Wazuh agent registrations
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Run the following commands from ``<WAZUH_5X_DIRECTORY>/wazuh-docker/single-node/``.

#. Copy the export and the ``wazuh-migrate-identity.py`` script into the Wazuh manager container:

   .. code-block:: console

      # docker compose cp <WAZUH_4X_DIRECTORY>/wazuh-docker/single-node/wazuh-4x-bundle/identity wazuh.manager:/tmp/identity
      # docker compose cp <WAZUH_4X_DIRECTORY>/wazuh-docker/single-node/wazuh-migrate-identity.py wazuh.manager:/tmp/

#. Preview the import. The tool reads the ``wazuh`` user password from standard input and connects to the Wazuh manager API inside the container:

   .. code-block:: console

      # sed -n 's/^WAZUH_MANAGER_API_PASSWORD=//p' config/credentials/manager.env | \
        docker compose exec -T wazuh.manager /var/wazuh-manager/framework/python/bin/python3 \
        /tmp/wazuh-migrate-identity.py import /tmp/identity --with-rbac --api-password-file - --dry-run

   Use the same options as in the export. With ``--with-rbac``, the output starts with a warning that the ``wazuh`` and ``wazuh-internal-client`` users get their Wazuh 4.14 passwords. You set them back in :ref:`Connecting the Wazuh agents to Wazuh 5.0 <migration_guide_connecting_the_wazuh_agents_to_wazuh_5_0>`.

#. Run the same command without ``--dry-run`` to import the Wazuh agent registrations. The output is similar to the following:

   .. code-block:: none

      Inserted 1 of 1 agent(s), 1 group membership(s).
      Next: open the manager to the fleet, then run this tool's 'check'.

.. _migration_guide_connecting_the_wazuh_agents_to_wazuh_5_0:

Connecting the Wazuh agents to Wazuh 5.0
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Publish the Wazuh manager ports to let the Wazuh agents reconnect with their existing keys. Perform the following steps:

#. Stop the Wazuh manager with a 120-second timeout, then start the deployment without the ``docker-compose.migration.yml`` file. Docker recreates the Wazuh manager container with its ports published and removes the copies in ``/tmp``. On a multi-node deployment, stop ``wazuh.master`` instead:

   .. code-block:: console

      # docker compose stop -t 120 wazuh.manager
      # docker compose up -d

   .. note::

      The Wazuh manager saves the imported group memberships to its database only when it stops cleanly, which can take from a few seconds to about a minute. By default, Docker stops a container 10 seconds after asking it to stop. With a plain ``docker compose up -d`` or ``restart``, every Wazuh agent can end up in the ``default`` group only.

#. Set the ``wazuh`` and ``wazuh-internal-client`` passwords back to the values in ``config/credentials/manager.env`` if you used ``--with-rbac``. After the import, both users have their Wazuh 4.14 passwords, and the Wazuh dashboard can't connect to the Wazuh manager API. The ``wazuh-internal-client`` user is the Wazuh 4.14 ``wazuh-wui`` user:

   .. code-block:: console

      # sed -n 's/^WAZUH_MANAGER_API_PASSWORD=//p' config/credentials/manager.env | \
        docker compose exec -T wazuh.manager /var/wazuh-manager/bin/rbac_control change-password -u wazuh -p -
      # sed -n 's/^WAZUH_MANAGER_WUI_PASSWORD=//p' config/credentials/manager.env | \
        docker compose exec -T wazuh.manager /var/wazuh-manager/bin/rbac_control change-password -u wazuh-internal-client -p -

   The Wazuh server API users that you created in Wazuh 4.14 keep their Wazuh 4.14 passwords and roles. The Wazuh 4.14 agents connect to port ``1514`` of the Docker host with their existing keys and need no changes.

Verifying the migration
^^^^^^^^^^^^^^^^^^^^^^^

Check that the Wazuh 5.0 manager has the exported registrations and that the Wazuh agents are connected. Perform the following steps:

#. Compare the Wazuh manager with the export, then remove the copies from the container:

   .. code-block:: console

      # docker compose cp <WAZUH_4X_DIRECTORY>/wazuh-docker/single-node/wazuh-4x-bundle/identity wazuh.manager:/tmp/identity
      # docker compose cp <WAZUH_4X_DIRECTORY>/wazuh-docker/single-node/wazuh-migrate-identity.py wazuh.manager:/tmp/
      # sed -n 's/^WAZUH_MANAGER_API_PASSWORD=//p' config/credentials/manager.env | \
        docker compose exec -T wazuh.manager /var/wazuh-manager/framework/python/bin/python3 \
        /tmp/wazuh-migrate-identity.py check /tmp/identity --api-password-file -
      # docker compose exec -T wazuh.manager rm -rf /tmp/identity /tmp/wazuh-migrate-identity.py

   The output ends with ``The target matches the bundle.`` If it reports ``agent <ID> is not in <GROUP>``, the Wazuh manager didn't stop cleanly in step 1 of :ref:`Connecting the Wazuh agents to Wazuh 5.0 <migration_guide_connecting_the_wazuh_agents_to_wazuh_5_0>`, or the import refused that membership. Assign the group with the Wazuh manager API endpoint ``PUT /agents/<ID>/group/<GROUP>``. To remove a group that the bundle didn't carry, run ``docker compose exec -T wazuh.manager /var/wazuh-manager/bin/agent_groups -r -i <ID> -g <GROUP> -q``.

#. Check that the Wazuh manager loaded the imported Wazuh agent keys. The last line shows ``Loaded <N> agent key(s)``, where ``<N>`` is the number of exported Wazuh agents. Earlier lines with ``0`` are from before the import:

   .. code-block:: console

      # docker compose exec -T wazuh.manager grep 'agent key' /var/wazuh-manager/logs/wazuh-manager.log

   On the Wazuh dashboard, the Wazuh 4.14 agents show as active, with their Wazuh 4.14 IDs, names, and groups. Their registration date is the date of the import. On a multi-node deployment, a worker node can briefly log ``claims agent ID '<ID>', which is not registered``. The message stops when the worker node receives the keys from the master node.

#. Delete the export, the ``wazuh-migrate-identity.py`` script, and the ``docker-compose.migration.yml`` file:

   .. code-block:: console

      # rm -rf <WAZUH_4X_DIRECTORY>/wazuh-docker/single-node/wazuh-4x-bundle <WAZUH_4X_DIRECTORY>/wazuh-docker/single-node/wazuh-migrate-identity.py
      # rm <WAZUH_5X_DIRECTORY>/wazuh-docker/single-node/docker-compose.migration.yml

The Wazuh 5.0 deployment uses the ``wazuh-5`` project name in its volume names and project labels, for example ``wazuh-5_wazuh_etc`` and ``wazuh-5_wazuh-indexer-data``. Where the :doc:`Wazuh Docker deployment </deployment-options/docker/wazuh-container>` documentation uses ``single-node`` in a volume name or a project label, use ``wazuh-5`` instead. Container names keep the names in ``docker-compose.yml``, for example ``single-node-wazuh.manager``. To upgrade the Wazuh 4.14 agents, see :ref:`Upgrading a Wazuh agent manually <migration_guide_upgrading_a_wazuh_agent_manually>`.

.. _migration_guide_recreating_the_configuration:

Recreating the configuration
^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Recreate the Wazuh 4.14 settings that you need in the Wazuh 5.0 files. Read the running configuration from the ``wazuh_etc`` volume, because the mounted ``config/wazuh_cluster/`` file isn't always the one Wazuh 4.14 applied. While Wazuh 4.14 is stopped, read the volumes with a one-off container, as in step 3 of :ref:`Exporting the Wazuh agent registrations from Wazuh 4.14 <migration_guide_exporting_the_wazuh_agent_registrations_from_wazuh_4_14>`. The Wazuh 4.14 files go to the following places in Wazuh 5.0:

-  ``ossec.conf`` and ``local_internal_options.conf`` (``wazuh_etc`` volume): recreate them as ``wazuh-manager.conf`` and ``wazuh-manager-internal-options.conf``, and mount ``wazuh-manager.conf`` at ``/wazuh-config-mount/etc/wazuh-manager.conf``.
-  Rules, decoders, and CDB lists (``wazuh_etc`` volume): recreate them as detection rules, decoders, and key-value databases (KVDBs).
-  Group files in ``/var/ossec/etc/shared/<GROUP>/`` (``wazuh_etc`` volume): ``wazuh-migrate-identity.py`` carries them over. Each ``agent.conf`` file must be valid for Wazuh 5.0.
-  ``api.yaml`` (``wazuh_api_configuration`` volume): mount the Wazuh 5.0 file at ``/wazuh-config-mount/api/configuration/api.yaml``.
-  ``config/wazuh_indexer/wazuh.indexer.yml``: set the settings as environment variables of the indexer service, or mount a Wazuh 5.0 ``opensearch.yml``. Don't reuse the Wazuh 4.14 file, because it names other certificate files.
-  ``config/wazuh_indexer/internal_users.yml``: Wazuh 5.0 doesn't mount this file. The default users take their passwords from ``config/credentials/indexer.env``. Create your own users through the security API.
-  ``config/wazuh_dashboard/opensearch_dashboards.yml``: set the settings as environment variables of the dashboard service, or mount a Wazuh 5.0 file at the same path.
-  ``config/wazuh_dashboard/wazuh.yml``: Wazuh 5.0 doesn't use a ``wazuh.yml`` file. Set the Wazuh manager API URL with ``WAZUH_API_URL``.

On a multi-node deployment, the Wazuh manager files are on the ``master-wazuh-etc`` and ``master-wazuh-api-configuration`` volumes, and the indexer files are ``wazuh1.indexer.yml`` to ``wazuh3.indexer.yml``.

A file that you mount into the Wazuh 5.0 indexer or dashboard must be owned by ``root``, group ``101``, with mode ``0640``. Otherwise, the Wazuh indexer restarts with ``AccessDeniedException`` in its log, and the Wazuh dashboard stops with ``UNSAFE <PATH>``. Validate the Wazuh manager configuration before you restart the Wazuh manager:

.. code-block:: console

   # docker compose exec wazuh.manager /var/wazuh-manager/bin/wazuh-manager-conf validate

If the configuration is valid, the output is ``/etc/wazuh-manager/wazuh-manager.conf: configuration is valid.``

The Wazuh 4.14 dashboard checked only the certificate chain of the Wazuh indexer. The Wazuh 5.0 dashboard also verifies the Wazuh indexer hostname, because ``OPENSEARCH_SSL_VERIFICATION_MODE`` defaults to ``full``. If you keep the default ``OPENSEARCH_HOSTS`` value, no change is needed. If you change it, check that every host it lists is in the Wazuh indexer certificate:

.. code-block:: console

   # openssl x509 -in config/wazuh_indexer/certs/wazuh.indexer.pem -noout -ext subjectAltName

On a multi-node deployment, check ``config/wazuh1_indexer/certs/wazuh1.indexer.pem`` to ``config/wazuh3_indexer/certs/wazuh3.indexer.pem`` the same way.

.. _migration_guide_copying_the_wazuh_4_14_alerts:

Copying the Wazuh 4.14 alerts
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

The Wazuh 5.0 indexer doesn't read the Wazuh 4.14 indices. To search the Wazuh 4.14 alerts from Wazuh 5.0, take a snapshot of them into a host directory while Wazuh 4.14 is still running. After the migration, restore the snapshot into the Wazuh 5.0 indexer. To view the copied alerts in **Discover**, create the ``restored-wazuh-alerts-4.x-*`` index pattern with ``timestamp`` as the time field.

#. Add ``path.repo`` to the Wazuh 4.14 indexer configuration and mount a directory at that path, before you stop the Wazuh 4.14 deployment. The Wazuh 4.14 indexer doesn't read settings from environment variables, and the default ``wazuh.indexer.yml`` file has no newline at the end. The following command adds one before the setting:

   .. code-block:: console

      # cd <WAZUH_4X_DIRECTORY>/wazuh-docker/single-node/
      # printf '\npath.repo: ["/mnt/snapshots"]\n' >> config/wazuh_indexer/wazuh.indexer.yml
      # mkdir wazuh-4x-snapshots
      # chown 1000:1000 wazuh-4x-snapshots
      # printf 'services:\n  wazuh.indexer:\n    volumes:\n      - ./wazuh-4x-snapshots:/mnt/snapshots\n' > docker-compose.snapshot.yml
      # docker compose -f docker-compose.yml -f docker-compose.snapshot.yml up -d wazuh.indexer

#. Register the directory and take the snapshot. Replace ``<WAZUH_4X_ADMIN_PASSWORD>`` with the Wazuh 4.14 ``admin`` password:

   .. code-block:: console

      # curl -sk -u admin:<WAZUH_4X_ADMIN_PASSWORD> -X PUT https://localhost:9200/_snapshot/wazuh-4x \
        -H 'Content-Type: application/json' -d '{"type":"fs","settings":{"location":"/mnt/snapshots"}}'
      # curl -sk -u admin:<WAZUH_4X_ADMIN_PASSWORD> -X PUT 'https://localhost:9200/_snapshot/wazuh-4x/alerts-4x?wait_for_completion=true' \
        -H 'Content-Type: application/json' -d '{"indices":"wazuh-alerts-4.x-*","include_global_state":false}'

   The output ends with ``"state":"SUCCESS"``. Check that ``shards`` shows a total above 0. A pattern that matches no index also returns ``SUCCESS``. To also keep the Wazuh 4.14 inventory, add ``wazuh-states-*`` to ``indices``.

#. Mount the same directory read-only in the Wazuh 5.0 indexer and set ``path.repo`` as an environment variable, after you verify the migration. Run the following commands from ``<WAZUH_5X_DIRECTORY>/wazuh-docker/single-node/``:

   .. code-block:: console

      # printf 'services:\n  wazuh.indexer:\n    environment:\n      - path.repo=/mnt/snapshots\n    volumes:\n      - <WAZUH_4X_DIRECTORY>/wazuh-docker/single-node/wazuh-4x-snapshots:/mnt/snapshots:ro\n' > docker-compose.restore.yml
      # docker compose -f docker-compose.yml -f docker-compose.restore.yml up -d wazuh.indexer

#. Register the directory read-only and restore the snapshot under another name once the Wazuh indexer is healthy. Then unregister the directory, because the Wazuh indexer can't reach it after step 5:

   .. code-block:: console
      :emphasize-lines: 7

      # ADMIN_PASSWORD=$(sed -n 's/^WAZUH_INDEXER_ADMIN_PASSWORD=//p' config/credentials/indexer.env)
      # docker compose exec -T wazuh.indexer curl -sk -u "admin:$ADMIN_PASSWORD" -X PUT https://localhost:9200/_snapshot/wazuh-4x \
        -H 'Content-Type: application/json' -d '{"type":"fs","settings":{"location":"/mnt/snapshots","readonly":true}}'
      # docker compose exec -T wazuh.indexer curl -sk -u "admin:$ADMIN_PASSWORD" -X POST 'https://localhost:9200/_snapshot/wazuh-4x/alerts-4x/_restore?wait_for_completion=true' \
        -H 'Content-Type: application/json' -d '{"indices":"wazuh-alerts-4.x-*","include_global_state":false,"rename_pattern":"(.+)","rename_replacement":"restored-$1"}'
      # docker compose exec -T wazuh.indexer curl -sk -u "admin:$ADMIN_PASSWORD" 'https://localhost:9200/_cat/indices/restored-*?v&h=health,index,docs.count'
      # docker compose exec -T wazuh.indexer curl -sk -u "admin:$ADMIN_PASSWORD" -X DELETE https://localhost:9200/_snapshot/wazuh-4x

#. Start the deployment without the override file. The restored indices stay in the Wazuh 5.0 indexer volume:

   .. code-block:: console

      # docker compose up -d

On a multi-node deployment, replace step 1 with the following instructions, before you stop the Wazuh 4.14 deployment. Add ``path.repo`` to the three Wazuh indexer files. The ``wazuh2.indexer.yml`` and ``wazuh3.indexer.yml`` files don't end with a newline either:

.. code-block:: console

   # cd <WAZUH_4X_DIRECTORY>/wazuh-docker/multi-node/
   # printf '\npath.repo: ["/mnt/snapshots"]\n' | tee -a config/wazuh_indexer/wazuh1.indexer.yml config/wazuh_indexer/wazuh2.indexer.yml config/wazuh_indexer/wazuh3.indexer.yml > /dev/null

Then create the ``wazuh-4x-snapshots`` folder with owner ``1000:1000``, as in step 1. Write ``docker-compose.snapshot.yml`` with the step 1 volumes entry under each of ``wazuh1.indexer``, ``wazuh2.indexer``, and ``wazuh3.indexer``, and start the three services with it. Step 2 works unchanged. After the migration, write ``docker-compose.restore.yml`` on Wazuh 5.0 with the step 3 entries under each of the three services, and start them with it. In step 4, replace ``wazuh.indexer`` with ``wazuh1.indexer`` once the three Wazuh indexer containers show ``(healthy)``.

When you no longer need the Wazuh 4.14 data, remove the Wazuh 4.14 volumes and images. The ``docker compose down -v`` command deletes only the volumes of the Wazuh 4.14 deployment, whose names start with ``single-node_``:

.. code-block:: console

   # cd <WAZUH_4X_DIRECTORY>/wazuh-docker/single-node/
   # docker compose down -v
   # docker image rm wazuh/wazuh-manager:<WAZUH_4X_TAG> wazuh/wazuh-indexer:<WAZUH_4X_TAG> wazuh/wazuh-dashboard:<WAZUH_4X_TAG>

.. _migration_guide_kubernetes_deployments:

Kubernetes deployments
----------------------

Use the following procedure to move the Wazuh agent registrations of a Wazuh 4.14 Kubernetes deployment to a new Wazuh 5.0 deployment. The new deployment runs in another namespace of the same cluster. The cluster needs enough resources for both deployments at once. On ``local-env``, the Wazuh 5.0 deployment and the Wazuh 4.14 indexer and dashboard request about 4 CPUs and 8 GiB of memory. On ``eks``, the Wazuh 5.0 deployment requests about 4.7 CPUs and 9.5 GiB. The Wazuh 4.14 indexer and dashboard keep about 1.7 CPUs and 3.5 GiB more, besides the cluster's own pods. Two nodes of 4 vCPUs aren't enough: use at least three before you start. Wazuh 5.0 needs a new deployment, because its manifest differs from Wazuh 4.14 in credentials, storage paths, and StatefulSet settings.

The Wazuh 5.0 manifests use the ``wazuh`` namespace and the same workload names as Wazuh 4.14. Deploy Wazuh 5.0 in a different namespace from your running Wazuh 4.14 deployment. In the same namespace, the Wazuh 4.14 deployment stops, and the Wazuh 5.0 components don't start. The following steps deploy Wazuh 5.0 in the ``wazuh-5`` namespace. To keep the ``wazuh`` namespace, see :ref:`Reusing the wazuh namespace <migration_guide_reusing_the_wazuh_namespace>`.

Prerequisites
^^^^^^^^^^^^^

Run the commands of this section from a host with ``kubectl`` access to the cluster and ``python3`` installed. Run the export, import, and verification commands from one folder, which holds the export files. Run the commands of :ref:`Deploying Wazuh 5.0 for the migration <migration_guide_deploying_wazuh_5_0_for_the_migration>` and :ref:`Copying the Wazuh 4.14 alerts <migration_guide_copying_the_wazuh_4_14_alerts_2>` from the root of your Wazuh 5.0 checkout.

Replace the following placeholders in the commands of this section:

-  ``<WAZUH_4X_TAG>``: the image tag of your Wazuh 4.14 manager, for example, ``4.14.10``.
-  ``<OVERLAY>``: the Kustomize overlay that you deploy with, ``eks`` or ``local-env``.

.. note::

   The Wazuh 5.0 manager image doesn't include ``tar`` or a ``python3`` on its ``PATH``. The following steps run the ``wazuh-migrate-identity.py`` script with the Python that the Wazuh manager bundles. They copy files with ``kubectl exec -i``, because ``kubectl cp`` needs ``tar`` in the container.

.. _migration_guide_exporting_the_wazuh_agent_registrations_from_wazuh_4_14_2:

Exporting the Wazuh agent registrations from Wazuh 4.14
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Stop the Wazuh 4.14 managers and export the Wazuh agent registrations from the master claim. Perform the following steps:

#. Stop the Wazuh 4.14 managers. Their claims, which hold the Wazuh agent registrations, stay when the StatefulSets scale to zero:

   .. code-block:: console

      $ kubectl -n wazuh scale statefulset wazuh-manager-master wazuh-manager-worker --replicas=0
      $ kubectl -n wazuh wait --for=delete pod -l app=wazuh-manager --timeout=300s

   On ``eks``, the ``wazuh`` and ``wazuh-workers`` load balancers keep their addresses, with no endpoints behind them. The Wazuh 4.14 agents log ``(1137): Lost connection with manager`` and keep retrying. A Wazuh agent that can't connect tries to enroll again. Make sure that it doesn't reach a Wazuh manager before you import the registrations.

#. Download the ``wazuh-migrate-identity.py`` script and store it in a ConfigMap that a pod can mount:

   .. code-block:: console

      $ curl -fsSLo wazuh-migrate-identity.py https://raw.githubusercontent.com/wazuh/wazuh/v|WAZUH_CURRENT_TAG|/tools/migration/wazuh-migrate-identity.py
      $ kubectl -n wazuh create configmap wazuh-migrate-identity --from-file=wazuh-migrate-identity.py

#. Create a one-off pod of your Wazuh 4.14 manager image. It mounts the master claim read-only, with the same subPaths as the Wazuh 4.14 manager, and the ``wazuh-migrate-identity.py`` script:

   .. code-block:: console

      $ cat > wazuh-4x-export.yaml <<'EOT'
      apiVersion: v1
      kind: Pod
      metadata:
        name: wazuh-4x-export
      spec:
        restartPolicy: Never
        containers:
          - name: export
            image: wazuh/wazuh-manager:<WAZUH_4X_TAG>
            command: ["sleep", "3600"]
            volumeMounts:
              - {name: master, mountPath: /var/ossec/etc, subPath: wazuh/var/ossec/etc, readOnly: true}
              - {name: master, mountPath: /var/ossec/queue, subPath: wazuh/var/ossec/queue, readOnly: true}
              - {name: master, mountPath: /var/ossec/api/configuration, subPath: wazuh/var/ossec/api/configuration, readOnly: true}
              - {name: tool, mountPath: /opt/migration}
        volumes:
          - name: master
            persistentVolumeClaim:
              claimName: wazuh-manager-master-wazuh-manager-master-0
          - name: tool
            configMap:
              name: wazuh-migrate-identity
      EOT
      $ kubectl -n wazuh apply -f wazuh-4x-export.yaml
      $ kubectl -n wazuh wait --for=condition=Ready pod/wazuh-4x-export --timeout=300s

#. Preview the export:

   .. code-block:: console

      $ kubectl -n wazuh exec wazuh-4x-export -- /var/ossec/framework/python/bin/python3 \
        /opt/migration/wazuh-migrate-identity.py export /tmp/identity --with-rbac --dry-run

   The ``--with-rbac`` option exports the Wazuh server API users, roles, and policies. Add ``--with-password`` to also export the enrollment password, which Wazuh 4.14 agents use only if they still need to enroll. The output ends with a ``Review before going on`` list. It names the group files that the tool doesn't migrate and the Wazuh 4.14 manager settings to recreate in Wazuh 5.0. Note each item, and act on it after you deploy Wazuh 5.0, as described in :ref:`Recreating the configuration <migration_guide_recreating_the_configuration_2>`.

#. Export the Wazuh agent registrations, copy the export to this host as ``wazuh-4x-identity.tar``, then delete the pod and the ConfigMap:

   .. code-block:: console

      $ kubectl -n wazuh exec wazuh-4x-export -- /var/ossec/framework/python/bin/python3 \
        /opt/migration/wazuh-migrate-identity.py export /tmp/identity --with-rbac
      $ kubectl -n wazuh exec wazuh-4x-export -- tar -C /tmp -cf - identity > wazuh-4x-identity.tar
      $ chmod 600 wazuh-4x-identity.tar
      $ kubectl -n wazuh delete pod wazuh-4x-export
      $ kubectl -n wazuh delete configmap wazuh-migrate-identity

   The ``wazuh-4x-identity.tar`` file contains Wazuh agent keys and password hashes, and only your user can read it. Handle it as a credential. You delete it at the end of this procedure.

.. _migration_guide_deploying_wazuh_5_0_for_the_migration:

Deploying Wazuh 5.0 for the migration
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Deploy Wazuh 5.0 in a separate namespace, ``wazuh-5``, next to the Wazuh 4.14 deployment. Perform the following steps:

#. Deploy Wazuh 5.0 in the ``wazuh-5`` namespace, as described in :doc:`Deploying Wazuh on Kubernetes </deployment-options/deploying-with-kubernetes/kubernetes-deployment>`, with the changes in steps 2 to 4. Use ``-n wazuh-5`` wherever the deployment procedure uses ``-n wazuh``. On ``local-env``, the Wazuh 4.14 dashboard port-forward still holds port ``8443``. Forward the Wazuh 5.0 dashboard to another local port, for example ``8444:443``.

#. Make Traefik watch the ``wazuh-5`` namespace before you apply the Traefik runtime on ``eks``. On ``local-env``, go to the next step, because ``local-env`` exposes the Wazuh agent ports with ``kubectl port-forward``:

   .. code-block:: console

      $ sed -i 's/kubernetescrd.namespaces=wazuh"/kubernetescrd.namespaces=wazuh-5"/' traefik/runtime/traefik-deployment.yaml

#. Replace ``wazuh`` with ``wazuh-5`` in every ``*.wazuh.svc.cluster.local`` name in ``config.yml``. The Wazuh indexer nodes verify each other against ``wazuh-indexer-<N>.wazuh-indexer.<NAMESPACE>.svc.cluster.local``. The certificates must include the new namespace, so make this change before you generate them. In the ``wazuh/`` folder of your checkout, run ``sed -i 's/\.wazuh\.svc\.cluster\.local/.wazuh-5.svc.cluster.local/' config.yml``.

#. Apply your overlay through another overlay that sets the namespace:

   .. code-block:: console

      $ mkdir -p envs/wazuh-5
      $ printf 'resources:\n  - ../<OVERLAY>\nnamespace: wazuh-5\n' > envs/wazuh-5/kustomization.yml
      $ kubectl apply -k envs/wazuh-5/

Wazuh 5.0 creates its claims through its own StorageClass, ``wazuh-volumes``. The Wazuh 4.14 ``wazuh-storage`` StorageClass stays as it is and keeps serving the Wazuh 4.14 claims. On ``eks``, the ``wazuh-volumes`` StorageClass uses the Retain reclaim policy. If you remove a Wazuh 5.0 deployment there, delete its released volumes too. On ``local-env``, it uses the Delete reclaim policy, so removing a claim deletes its data.

Don't change the address that the Wazuh 4.14 agents use yet. Until you do, they keep trying the Wazuh 4.14 load balancers, which have no endpoints. On ``eks``, no Wazuh agent reaches the Wazuh 5.0 manager before the import. On ``local-env``, the ``kubectl port-forward`` commands expose Wazuh 5.0 on the address that the agents use. Until the import, the Wazuh agents log ``Invalid password``, which is expected.

.. _migration_guide_importing_the_wazuh_agent_registrations:

Importing the Wazuh agent registrations
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Import the Wazuh agent registrations into the Wazuh 5.0 manager master node. Perform the following steps:

#. Copy the ``wazuh-migrate-identity.py`` script and the export into the Wazuh 5.0 master pod:

   .. code-block:: console

      $ PY=/var/wazuh-manager/framework/python/bin/python3
      $ kubectl -n wazuh-5 exec -i wazuh-manager-master-0 -c wazuh-manager -- \
        sh -c 'cat > /tmp/wazuh-migrate-identity.py' < wazuh-migrate-identity.py
      $ kubectl -n wazuh-5 exec -i wazuh-manager-master-0 -c wazuh-manager -- \
        $PY -c 'import sys, tarfile; tarfile.open(fileobj=sys.stdin.buffer, mode="r|").extractall("/tmp", filter="data")' \
        < wazuh-4x-identity.tar

#. Preview the import. The tool reads the ``wazuh`` user password from ``/run/secrets/wazuh-credentials`` in the master pod, and connects to the Wazuh manager API inside the pod:

   .. code-block:: console

      $ kubectl -n wazuh-5 exec wazuh-manager-master-0 -c wazuh-manager -- sh -c \
        "sed -n 's/^WAZUH_MANAGER_API_PASSWORD=//p' /run/secrets/wazuh-credentials | \
         $PY /tmp/wazuh-migrate-identity.py import /tmp/identity --with-rbac --api-password-file - --dry-run"

   Use the same options as in the export. With ``--with-rbac``, the output starts with a warning that the ``wazuh`` and ``wazuh-internal-client`` users get their Wazuh 4.14 passwords. You set them back in :ref:`Connecting the Wazuh agents to Wazuh 5.0 <migration_guide_connecting_the_wazuh_agents_to_wazuh_5_0_2>`.

#. Run the same command without ``--dry-run`` to import the Wazuh agent registrations. The output includes ``Inserted N of N agent(s)``, where ``N`` is the number of exported Wazuh agents. It ends with a reminder to run the ``check`` command, which you run in :ref:`Verifying the migration <migration_guide_verifying_the_migration>`.

   .. code-block:: console

      $ kubectl -n wazuh-5 exec wazuh-manager-master-0 -c wazuh-manager -- sh -c \
        "sed -n 's/^WAZUH_MANAGER_API_PASSWORD=//p' /run/secrets/wazuh-credentials | \
         $PY /tmp/wazuh-migrate-identity.py import /tmp/identity --with-rbac --api-password-file - "

.. _migration_guide_connecting_the_wazuh_agents_to_wazuh_5_0_2:

Connecting the Wazuh agents to Wazuh 5.0
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Make the Wazuh 5.0 deployment available to the Wazuh agents. The Wazuh agents reconnect with their existing keys. Perform the following steps:

#. Restart the Wazuh 5.0 master pod. With ``--with-rbac``, the Wazuh manager API loads the imported users when it starts. On ``local-env``, the restart also stops every ``kubectl port-forward`` to the master pod. Start them again with ``-n wazuh-5``, as described in :doc:`Deploying Wazuh on Kubernetes </deployment-options/deploying-with-kubernetes/kubernetes-deployment>`. The Wazuh manager saves the imported group memberships only when it stops cleanly, which can take about a minute. By default, Kubernetes stops a pod 30 seconds after asking it to stop. The ``--grace-period=120`` option gives the Wazuh manager up to 120 seconds. The restart also empties ``/tmp``:

   .. code-block:: console

      $ kubectl -n wazuh-5 delete pod wazuh-manager-master-0 --grace-period=120
      $ kubectl -n wazuh-5 wait --for=condition=Ready pod/wazuh-manager-master-0 --timeout=600s

#. Set the ``wazuh`` and ``wazuh-internal-client`` passwords back to the Wazuh 5.0 values if you used ``--with-rbac``. After the import, both users have their Wazuh 4.14 passwords, and the Wazuh dashboard can't connect to the Wazuh manager API:

   .. code-block:: console

      $ kubectl -n wazuh-5 exec wazuh-manager-master-0 -c wazuh-manager -- sh -c \
        "sed -n 's/^WAZUH_MANAGER_API_PASSWORD=//p' /run/secrets/wazuh-credentials | /var/wazuh-manager/bin/rbac_control change-password -u wazuh -p -"
      $ kubectl -n wazuh-5 exec wazuh-manager-master-0 -c wazuh-manager -- sh -c \
        "sed -n 's/^WAZUH_MANAGER_WUI_PASSWORD=//p' /run/secrets/wazuh-credentials | /var/wazuh-manager/bin/rbac_control change-password -u wazuh-internal-client -p -"

   The Wazuh server API users that you created in Wazuh 4.14 keep their Wazuh 4.14 passwords and roles.

#. On ``eks``, get the address of the Traefik load balancer, which serves the Wazuh agent ports ``1514``, ``1515``, and ``1517``. The ``EXTERNAL-IP`` column shows it as a hostname or an IP address. On ``local-env``, skip the command and use the address of the host where you run ``kubectl port-forward``, as described in :doc:`Deploying Wazuh on Kubernetes </deployment-options/deploying-with-kubernetes/kubernetes-deployment>`:

   .. code-block:: console

      $ kubectl -n traefik get svc traefik

#. Point the Wazuh 4.14 agents to that address. Change the DNS record that the Wazuh agents resolve, or the ``<address>`` setting in their configuration. If the Wazuh agents run as the Wazuh 4.14 DaemonSet, set ``WAZUH_MANAGER`` and ``WAZUH_REGISTRATION_SERVER`` in ``wazuh-agent-daemonset.yaml`` to that address and run ``kubectl apply -f wazuh-agent-daemonset.yaml``. The Wazuh agents connect with their existing keys, without enrolling again.

.. _migration_guide_verifying_the_migration:

Verifying the migration
^^^^^^^^^^^^^^^^^^^^^^^

Check that the Wazuh 5.0 manager has the exported registrations and that the Wazuh agents are connected. Perform the following steps:

#. Copy the ``wazuh-migrate-identity.py`` script and the export into the master pod again, because the restart emptied ``/tmp``, then compare the Wazuh manager with the export:

   .. code-block:: console

      $ PY=/var/wazuh-manager/framework/python/bin/python3
      $ kubectl -n wazuh-5 exec -i wazuh-manager-master-0 -c wazuh-manager -- \
        sh -c 'cat > /tmp/wazuh-migrate-identity.py' < wazuh-migrate-identity.py
      $ kubectl -n wazuh-5 exec -i wazuh-manager-master-0 -c wazuh-manager -- \
        $PY -c 'import sys, tarfile; tarfile.open(fileobj=sys.stdin.buffer, mode="r|").extractall("/tmp", filter="data")' \
        < wazuh-4x-identity.tar
      $ kubectl -n wazuh-5 exec wazuh-manager-master-0 -c wazuh-manager -- sh -c \
        "sed -n 's/^WAZUH_MANAGER_API_PASSWORD=//p' /run/secrets/wazuh-credentials | \
         $PY /tmp/wazuh-migrate-identity.py check /tmp/identity --api-password-file -"

   The output ends with ``The target matches the bundle.`` If it reports ``agent <ID> is not in <GROUP>``, the Wazuh manager didn't stop cleanly in step 1 of :ref:`Connecting the Wazuh agents to Wazuh 5.0 <migration_guide_connecting_the_wazuh_agents_to_wazuh_5_0_2>`, or the import refused that membership. Assign the group with the Wazuh manager API endpoint ``PUT /agents/<ID>/group/<GROUP>``.

#. Check that the Wazuh manager loaded the imported Wazuh agent keys. The last line shows ``Loaded <N> agent key(s)``, where ``<N>`` is the number of exported Wazuh agents. Earlier lines with ``0`` are from before the import:

   .. code-block:: console

      $ kubectl -n wazuh-5 exec wazuh-manager-master-0 -c wazuh-manager -- grep 'agent key' /var/wazuh-manager/logs/wazuh-manager.log

#. Check on the Wazuh dashboard that the Wazuh 4.14 agents show as active, with their Wazuh 4.14 IDs, names, and groups. Their registration date is the date of the import.

#. Delete the copies in the master pod and the export files on this host:

   .. code-block:: console

      $ kubectl -n wazuh-5 exec wazuh-manager-master-0 -c wazuh-manager -- rm -rf /tmp/identity /tmp/wazuh-migrate-identity.py
      $ rm -f wazuh-4x-identity.tar wazuh-4x-export.yaml wazuh-migrate-identity.py

Keep the ``wazuh`` namespace and its claims until the migration is complete. To keep the Wazuh 4.14 alerts, copy them as described in :ref:`Copying the Wazuh 4.14 alerts <migration_guide_copying_the_wazuh_4_14_alerts_2>` before you remove the namespace. To upgrade the Wazuh 4.14 agents, see :ref:`Upgrading a Wazuh agent manually <migration_guide_upgrading_a_wazuh_agent_manually>`.

.. _migration_guide_recreating_the_configuration_2:

Recreating the configuration
^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Wazuh 5.0 doesn't read the Wazuh 4.14 configuration files. Recreate the settings you need. Read the Wazuh 4.14 files from your Wazuh 4.14 checkout, or from the master claim. To read the claim, use a one-off pod, as in step 3 of :ref:`Exporting the Wazuh agent registrations from Wazuh 4.14 <migration_guide_exporting_the_wazuh_agent_registrations_from_wazuh_4_14_2>`. Leave out the ``tool`` volume and its mount, because step 5 of that section deleted the ``wazuh-migrate-identity`` ConfigMap. The Wazuh 4.14 files go to the following places in Wazuh 5.0:

-  ``master.conf`` and ``worker.conf`` (ConfigMap ``wazuh-conf-<HASH>``): the Wazuh 4.14 ``ossec.conf`` of the master and worker nodes. Recreate them as ``/etc/wazuh-manager/wazuh-manager.conf`` on the claim of each Wazuh manager. Replace ``<HASH>`` with the suffix that ``kubectl -n wazuh get configmap`` shows for each ConfigMap.
-  Rules, decoders, and CDB lists (master claim): recreate them as detection rules, decoders, and KVDBs.
-  Group files in ``/var/ossec/etc/shared/<GROUP>/`` (master claim): ``wazuh-migrate-identity.py`` carries them over. The export lists the files that it leaves out, such as the Wazuh 4.14 rootcheck files of the ``default`` group.
-  ``api.yaml`` (master claim): set the settings that you changed in ``/var/wazuh-manager/api/configuration/api.yaml`` on the master claim. Don't copy the Wazuh 4.14 file. Wazuh 5.0 rejects its ``drop_privileges`` and ``experimental_features`` options, and the Wazuh manager API stops with a configuration error.
-  ``opensearch.yml`` and ``internal_users.yml`` (ConfigMap ``indexer-conf-<HASH>``): set the settings as environment variables in ``indexer-sts.yaml``. The default users take their passwords from ``wazuh/config/credentials/indexer.env``.
-  ``opensearch_dashboards.yml`` (ConfigMap ``dashboard-conf-<HASH>``): set the settings as environment variables in ``dashboard-deploy.yaml``, such as ``OPENSEARCH_HOSTS`` and ``WAZUH_API_URL``.
-  The ``indexer-cred``, ``dashboard-cred``, and ``wazuh-api-cred`` Secrets: Wazuh 5.0 takes the credentials from ``wazuh/config/credentials/*.env``.
-  The ``wazuh-authd-pass`` Secret: ``wazuh-migrate-identity.py`` carries the enrollment password over with ``--with-password``.
-  Custom Wazuh indexer users, roles, role mappings, and Wazuh dashboard saved objects: recreate them in Wazuh 5.0. Do this before you remove the ``wazuh`` namespace, which holds their only copy.

Validate the Wazuh manager configuration before you restart the Wazuh manager:

.. code-block:: console

   $ kubectl -n wazuh-5 exec wazuh-manager-master-0 -c wazuh-manager -- /var/wazuh-manager/bin/wazuh-manager-conf validate

If the configuration is valid, the output is ``/etc/wazuh-manager/wazuh-manager.conf: configuration is valid.``

.. _migration_guide_copying_the_wazuh_4_14_alerts_2:

Copying the Wazuh 4.14 alerts
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

The Wazuh 5.0 indexer doesn't read the Wazuh 4.14 indices. Copy the Wazuh 4.14 alerts with a reindex from remote while the Wazuh 4.14 indexer still runs. The Wazuh 5.0 indexer pulls them over port ``9200``. It needs the Wazuh 4.14 root CA, three static settings, and a NetworkPolicy that lets it reach the Wazuh 4.14 indexer. To view the copied alerts in **Discover**, create the ``restored-wazuh-alerts-4.x-*`` index pattern with ``timestamp`` as the time field.

#. Open the Wazuh 5.0 indexer to the Wazuh 4.14 indexer with a second overlay on top of ``envs/wazuh-5/``. Take the Wazuh 4.14 root CA from the ``indexer-certs`` Secret of the ``wazuh`` namespace. Replace ``<HASH>`` with the suffix of the Secret name that the second command shows:

   .. code-block:: console

      $ mkdir -p envs/wazuh-5-reindex && cd envs/wazuh-5-reindex
      $ kubectl -n wazuh get secret -o name | grep indexer-certs
      $ kubectl -n wazuh get secret indexer-certs-<HASH> -o jsonpath='{.data.root-ca\.pem}' | base64 -d > root-ca-4x.pem
      $ cat > kustomization.yml <<'EOT'
      resources:
        - ../wazuh-5
        - indexer-egress-4x.yaml
      namespace: wazuh-5
      secretGenerator:
        - name: indexer-4x-ca
          files:
            - root-ca.pem=root-ca-4x.pem
      patches:
        - path: indexer-reindex.yaml
      EOT
      $ cat > indexer-reindex.yaml <<'EOT'
      apiVersion: apps/v1
      kind: StatefulSet
      metadata:
        name: wazuh-indexer
        namespace: wazuh-5
      spec:
        template:
          spec:
            volumes:
              - name: indexer-4x-ca
                secret:
                  secretName: indexer-4x-ca
                  defaultMode: 0444
            containers:
              - name: wazuh-indexer
                env:
                  - name: reindex.remote.allowlist
                    value: "indexer.wazuh.svc.cluster.local:9200"
                  - name: reindex.ssl.certificate_authorities
                    value: "/usr/share/wazuh-indexer/config/certs-4x/root-ca.pem"
                  - name: reindex.ssl.verification_mode
                    value: "certificate"
                volumeMounts:
                  - name: indexer-4x-ca
                    mountPath: /usr/share/wazuh-indexer/config/certs-4x
                    readOnly: true
      EOT
      $ cat > indexer-egress-4x.yaml <<'EOT'
      apiVersion: networking.k8s.io/v1
      kind: NetworkPolicy
      metadata:
        name: indexer-egress-4x
      spec:
        podSelector:
          matchLabels:
            app: wazuh-indexer
        policyTypes:
          - Egress
        egress:
          - to:
              - namespaceSelector:
                  matchLabels:
                    kubernetes.io/metadata.name: wazuh
                podSelector:
                  matchLabels:
                    app: wazuh-indexer
            ports:
              - protocol: TCP
                port: 9200
      EOT
      $ cd ../..
      $ kubectl apply -k envs/wazuh-5-reindex/
      $ kubectl -n wazuh-5 rollout status statefulset/wazuh-indexer --timeout=900s

   The Wazuh indexer pods restart one at a time, which can take several minutes.

   The Wazuh 4.14 node certificate doesn't include a subject alternative name. The ``certificate`` verification mode checks the certificate chain but not the hostname.

#. Create the template of the copied indices from the Wazuh 4.14 ``wazuh`` template, to keep the Wazuh 4.14 field types:

   .. code-block:: console

      $ kubectl -n wazuh exec wazuh-indexer-0 -c wazuh-indexer -- sh -c 'cd /usr/share/wazuh-indexer/config/certs; \
        curl -sk --cert admin.pem --key admin-key.pem https://localhost:9200/_template/wazuh' > wazuh-4x-template.json
      $ python3 -c 'import json; t=json.load(open("wazuh-4x-template.json"))["wazuh"]; t["index_patterns"]=["restored-wazuh-alerts-4.x-*"]; t.pop("version",None); json.dump(t, open("restored-template.json","w"))'
      $ kubectl -n wazuh-5 exec -i wazuh-indexer-0 -c wazuh-indexer -- sh -c 'cd /usr/share/wazuh-indexer/config/certs; \
        curl -sk --cert admin.pem --key admin-key.pem -X PUT https://localhost:9200/_template/restored-wazuh-alerts-4.x \
        -H "Content-Type: application/json" --data-binary @-' < restored-template.json

#. Copy the alerts. The command reads the Wazuh 4.14 ``admin`` password from the ``indexer-cred`` Secret. Each Wazuh 4.14 index goes to ``restored-<INDEX_NAME>``:

   .. code-block:: console

      $ kubectl -n wazuh get secret indexer-cred -o jsonpath='{.data.password}' | base64 -d | \
        kubectl -n wazuh-5 exec -i wazuh-indexer-0 -c wazuh-indexer -- sh -c 'read -r P; cd /usr/share/wazuh-indexer/config/certs; \
        curl -sk --cert admin.pem --key admin-key.pem -X POST "https://localhost:9200/_reindex?wait_for_completion=true" \
        -H "Content-Type: application/json" -d "{\"source\":{\"remote\":{\"host\":\"https://indexer.wazuh.svc.cluster.local:9200\",\"username\":\"admin\",\"password\":\"$P\"},\"index\":\"wazuh-alerts-4.x-*\",\"size\":1000},\"dest\":{\"index\":\"restored-wazuh-alerts-4.x\"},\"script\":{\"lang\":\"painless\",\"source\":\"ctx._index = '\''restored-'\'' + ctx._index\"}}"'

   In the output, ``"created"`` equals ``"total"``, and ``"failures"`` is ``[]``. Check that ``total`` is above 0. Compare the document counts of ``_cat/indices/restored-*?v&h=index,docs.count`` on Wazuh 5.0 and ``_cat/indices/wazuh-alerts-4.x-*`` on Wazuh 4.14, with the ``kubectl exec`` and ``curl`` form of the template step. The count on Wazuh 5.0 can lag for several seconds after the copy ends. If the counts differ, compare them again.

#. Remove the reindex settings. Apply the plain overlay and wait for the Wazuh indexer pods to restart. Then delete the NetworkPolicy, the CA Secret, and the reindex files. The copied indices stay:

   .. code-block:: console

      $ kubectl apply -k envs/wazuh-5/
      $ kubectl -n wazuh-5 rollout status statefulset/wazuh-indexer --timeout=900s
      $ kubectl -n wazuh-5 delete networkpolicy indexer-egress-4x
      $ kubectl -n wazuh-5 get secret -o name | grep indexer-4x-ca
      $ kubectl -n wazuh-5 delete <SECRET_NAME>
      $ rm -rf wazuh-4x-template.json restored-template.json envs/wazuh-5-reindex

   Replace ``<SECRET_NAME>`` with the name from the output of the fourth command ``kubectl -n wazuh-5 get secret -o name | grep indexer-4x-ca``.

.. _migration_guide_reusing_the_wazuh_namespace:

Reusing the wazuh namespace
^^^^^^^^^^^^^^^^^^^^^^^^^^^

Use this path on Amazon EKS to keep the ``wazuh`` namespace for Wazuh 5.0. On ``local-env``, migrate into the ``wazuh-5`` namespace instead. There, the Minikube volume provisioner names each volume folder after the namespace and claim. In the ``wazuh`` namespace, Wazuh 5.0 then opens and upgrades the Wazuh 4.14 data. On this path, you remove Wazuh 4.14 first, so Wazuh 4.14 is down until Wazuh 5.0 is ready, and you can't roll back. You copy the Wazuh 4.14 alerts from the volumes that Wazuh 4.14 leaves behind. To shorten the downtime, prepare Traefik, the certificates, and the credentials of :doc:`Deploying Wazuh on Kubernetes </deployment-options/deploying-with-kubernetes/kubernetes-deployment>` before you remove Wazuh 4.14.

#. Stop the Wazuh 4.14 managers and export the Wazuh agent registrations, as described in :ref:`Exporting the Wazuh agent registrations from Wazuh 4.14 <migration_guide_exporting_the_wazuh_agent_registrations_from_wazuh_4_14_2>`.

#. Check that the Wazuh 4.14 volumes outlive their claims. The reclaim policy must be ``Retain``:

   .. code-block:: console

      $ kubectl get storageclass wazuh-storage -o jsonpath='{.reclaimPolicy}'
      $ kubectl get pv

   With the ``Delete`` reclaim policy, removing the claims deletes the Wazuh 4.14 data, including the indices. If a Wazuh 4.14 volume shows ``Delete``, set it to ``Retain``. Replace ``<PV_NAME>`` with the volume name:

   .. code-block:: console

      $ kubectl patch pv <PV_NAME> -p '{"spec":{"persistentVolumeReclaimPolicy":"Retain"}}'

#. Copy the Wazuh 4.14 files that you need for Recreating the configuration. The next step removes the master claim and the ConfigMaps. Delete the ``tool`` volume mount and the ``tool`` volume from ``wazuh-4x-export.yaml``, because the next commands don't need the script. Then start the export pod again and copy the files to this host:

   .. code-block:: console

      $ kubectl -n wazuh apply -f wazuh-4x-export.yaml
      $ kubectl -n wazuh wait --for=condition=Ready pod/wazuh-4x-export --timeout=300s
      $ kubectl -n wazuh exec wazuh-4x-export -- tar -C /var/ossec -cf - etc/rules etc/decoders etc/lists etc/shared api/configuration/api.yaml > wazuh-4x-config.tar
      $ kubectl -n wazuh get configmap -o name | grep '^configmap/wazuh-conf-' | xargs kubectl -n wazuh get -o yaml > wazuh-4x-conf.yaml
      $ chmod 600 wazuh-4x-config.tar wazuh-4x-conf.yaml
      $ kubectl -n wazuh delete pod wazuh-4x-export

#. Remove Wazuh 4.14, including its claims. Run the following command from your Wazuh 4.14 checkout:

   .. code-block:: console

      $ kubectl delete -k envs/<OVERLAY>/

   The command removes the namespace, its load balancers, and the ``wazuh-storage`` StorageClass. The Wazuh 4.14 volumes stay as ``Released``, and no new claim binds them.

#. Deploy Wazuh 5.0 in the ``wazuh`` namespace, as described in :doc:`Deploying Wazuh on Kubernetes </deployment-options/deploying-with-kubernetes/kubernetes-deployment>`. On Amazon EKS, Wazuh 5.0 creates new volumes. Then follow :ref:`Importing the Wazuh agent registrations <migration_guide_importing_the_wazuh_agent_registrations>`, :ref:`Connecting the Wazuh agents to Wazuh 5.0 <migration_guide_connecting_the_wazuh_agents_to_wazuh_5_0_2>`, and :ref:`Verifying the migration <migration_guide_verifying_the_migration>` with ``-n wazuh`` instead of ``-n wazuh-5``. Then recreate the configuration as described in Recreating the configuration. Read the Wazuh 4.14 files from ``wazuh-4x-config.tar`` and ``wazuh-4x-conf.yaml`` instead of the master claim.

#. Start the Wazuh 4.14 indexer again in the ``wazuh-4x`` namespace on its own volumes, to copy the Wazuh 4.14 alerts. Point each Wazuh 4.14 indexer volume to a claim in ``wazuh-4x``. The loop takes one value per Wazuh indexer node, counting from 0:

   .. code-block:: console

      $ for n in 0 1 2; do
        pv=$(kubectl get pv -o jsonpath="{range .items[?(@.spec.claimRef.name=='wazuh-indexer-wazuh-indexer-$n')]}{.metadata.name} {.spec.claimRef.namespace} {.status.phase}{'\n'}{end}" | awk '$2=="wazuh" && $3=="Released" {print $1}')
        kubectl patch pv "$pv" --type json -p "[{\"op\":\"replace\",\"path\":\"/spec/claimRef\",\"value\":{\"namespace\":\"wazuh-4x\",\"name\":\"wazuh-indexer-wazuh-indexer-$n\"}}]"
      done

#. Create an overlay in your Wazuh 4.14 checkout that keeps only the Wazuh indexer, with its indexer Service internal, and apply it:

   .. code-block:: console

      $ mkdir -p envs/wazuh-4x-indexer
      $ cat > envs/wazuh-4x-indexer/kustomization.yml <<'EOT'
      resources:
        - ../<OVERLAY>
      namespace: wazuh-4x
      patches:
        - target: {kind: StatefulSet, name: wazuh-manager-.*}
          patch: '{"$patch": "delete", "apiVersion": "apps/v1", "kind": "StatefulSet", "metadata": {"name": "any"}}'
        - target: {kind: Deployment, name: wazuh-dashboard}
          patch: '{"$patch": "delete", "apiVersion": "apps/v1", "kind": "Deployment", "metadata": {"name": "any"}}'
        - target: {kind: Service, name: "^(dashboard|wazuh|wazuh-workers|wazuh-cluster)$"}
          patch: '{"$patch": "delete", "apiVersion": "v1", "kind": "Service", "metadata": {"name": "any"}}'
        - target: {kind: StorageClass}
          patch: '{"$patch": "delete", "apiVersion": "storage.k8s.io/v1", "kind": "StorageClass", "metadata": {"name": "any"}}'
        - target: {kind: Service, name: indexer}
          patch: '[{"op": "replace", "path": "/spec/type", "value": "ClusterIP"}]'
      EOT
      $ kubectl apply -k envs/wazuh-4x-indexer/
      $ kubectl -n wazuh-4x rollout status statefulset/wazuh-indexer --timeout=900s

   The cluster health is ``red`` until every Wazuh indexer node joins, then ``green`` with the Wazuh 4.14 indices.

#. Follow :ref:`Copying the Wazuh 4.14 alerts <migration_guide_copying_the_wazuh_4_14_alerts_2>` with the following differences:

   The reindex overlay lists ``../<OVERLAY>`` as its resource and sets ``namespace: wazuh``. The metadata of ``indexer-reindex.yaml`` sets the same namespace.

   The ``reindex.remote.allowlist`` value is ``indexer.wazuh-4x.svc.cluster.local:9200``, the NetworkPolicy selects the ``wazuh-4x`` namespace, and the reindex ``host`` is ``https://indexer.wazuh-4x.svc.cluster.local:9200``.

   Read the Wazuh 4.14 root CA, the Wazuh 4.14 template, and the ``indexer-cred`` Secret with ``-n wazuh-4x``, and run the Wazuh 5.0 commands with ``-n wazuh``.

   To remove the reindex settings, apply ``envs/<OVERLAY>/`` instead of ``envs/wazuh-5/``.

#. Before you remove the Wazuh 4.14 indexer, recreate the custom Wazuh indexer users, roles, role mappings, and Wazuh dashboard saved objects in Wazuh 5.0. The Wazuh 4.14 indexer in the ``wazuh-4x`` namespace holds their only copy. Then remove the Wazuh 4.14 indexer. Run the following command from your Wazuh 4.14 checkout. Its volumes are ``Released`` again:

   .. code-block:: console

      $ kubectl delete -k envs/wazuh-4x-indexer/

The Wazuh 4.14 volumes are the only copy of the Wazuh 4.14 deployment. With the ``Retain`` reclaim policy, deleting their claims or the cluster doesn't delete them. When the migration is complete, delete the ``PersistentVolume`` objects and the volumes at your cloud provider. The Wazuh 4.14 volumes use the ``wazuh-storage`` StorageClass:

.. code-block:: console

   $ kubectl get pv -o custom-columns=PV:.metadata.name,CLASS:.spec.storageClassName,CLAIM:.spec.claimRef.name,STATUS:.status.phase,EBS:.spec.awsElasticBlockStore.volumeID,CSI:.spec.csi.volumeHandle | grep -E '^PV|wazuh-storage'
