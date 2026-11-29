.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: Perform several tasks to manage your installation after deploying Wazuh with Docker.

Wazuh Docker utilities
======================

These tasks manage a running Wazuh Docker deployment: opening a shell in a container, backing up volumes, changing the configuration and passwords, and switching stacks.

Access to services and containers
---------------------------------

List the Wazuh containers of a stack and open a shell inside one, for example, to read a log file or edit a configuration file.

#. From the ``wazuh-docker/single-node/`` directory, or ``wazuh-docker/multi-node/`` for the multi-node stack, list the containers:

   .. code-block:: console

      # docker compose ps

   The command output looks similar to this:

   .. code-block:: none
      :class: output

      NAME                          IMAGE                             COMMAND                  SERVICE           CREATED              STATUS                        PORTS
      single-node-wazuh.dashboard   wazuh/wazuh-dashboard:|WAZUH_CURRENT_DOCKER|-|WAZUH_CURRENT_DOCKER_REV|   "/entrypoint.sh"         wazuh.dashboard   About a minute ago   Up 32 seconds (healthy)       0.0.0.0:443->443/tcp, [::]:443->443/tcp
      single-node-wazuh.indexer     wazuh/wazuh-indexer:|WAZUH_CURRENT_DOCKER|-|WAZUH_CURRENT_DOCKER_REV|     "/entrypoint.sh open…"   wazuh.indexer     About a minute ago   Up About a minute (healthy)   9200/tcp
      single-node-wazuh.manager     wazuh/wazuh-manager:|WAZUH_CURRENT_DOCKER|-|WAZUH_CURRENT_DOCKER_REV|     "/usr/local/bin/tini…"   wazuh.manager     About a minute ago   Up 48 seconds (healthy)       0.0.0.0:1514-1515->1514-1515/tcp, [::]:1514-1515->1514-1515/tcp, 0.0.0.0:1517->1517/tcp, [::]:1517->1517/tcp, 0.0.0.0:55000->55000/tcp, [::]:55000->55000/tcp, 1516/tcp

   In a working stack, every container shows ``(healthy)``, except the multi-node ``nginx`` container, which has no health check. Port ``9200`` on the Wazuh indexer is reachable only from the other containers, because the ``docker-compose.yml`` file does not publish it.

#. From the same directory, open a shell inside a container:

   .. code-block:: console

      # docker compose exec <SERVICE> bash

   Replace ``<SERVICE>`` with a name from the ``SERVICE`` column of the output above, for example ``wazuh.manager``. In the multi-node stack, the Wazuh manager services are ``wazuh.master`` and ``wazuh.worker``.

   When you are done, run ``exit`` to close the shell and return to the terminal of the Docker host.

.. _docker-service-data-volumes:

Wazuh service data volumes
--------------------------

Each stack keeps the configuration, data, and logs of the Wazuh components in named Docker volumes. The volumes persist when Docker removes or recreates the containers. Use this section to list the volumes, back up and restore a deployment, and add your own volumes.

Listing existing volumes
^^^^^^^^^^^^^^^^^^^^^^^^

Run the following to see the persistent volumes on your Docker host:

.. code-block:: console

   # docker volume ls

The command output looks similar to this:

.. code-block:: none
   :class: output

   DRIVER    VOLUME NAME
   local     single-node_wazuh-dashboard-config
   local     single-node_wazuh-dashboard-custom
   local     single-node_wazuh-indexer-data
   local     single-node_wazuh_api_configuration
   local     single-node_wazuh_data
   local     single-node_wazuh_etc
   local     single-node_wazuh_logs
   local     single-node_wazuh_queue
   local     single-node_wazuh_var_multigroups

You can also view these volumes directly in the ``volumes`` section of the ``docker-compose.yml`` file.

Backing up a deployment
^^^^^^^^^^^^^^^^^^^^^^^

To back up the deployment, stop the stack with ``docker compose stop``, so that the databases are consistent. The backup holds the following:

-  The named volumes of the stack, which ``docker volume ls`` lists. In the multi-node stack, they include ``wazuh-cluster-key``, the key that the Wazuh manager nodes share.
-  ``config/credentials/``: the passwords of the deployment.
-  ``config/*/certs/``: the certificates that the containers mount.
-  ``wazuh-ca/``: the root CA and its private key. Git ignores this directory, so ``git clean -fd`` in the clone keeps it, but ``git clean -fdx`` deletes it.

To back up a single-node deployment, run the following commands as root from ``wazuh-docker/single-node/``. For a multi-node deployment, run them from ``wazuh-docker/multi-node/``, and replace ``single-node`` with ``multi-node`` in the volume filter. The one-off containers use the ``ubuntu:24.04`` image, because the Wazuh images don't include ``tar``. The last two commands restrict the backup to root and start the stack again:

.. code-block:: console

   # docker compose stop
   # mkdir -p /root/wazuh-backup
   # for v in $(docker volume ls -q --filter label=com.docker.compose.project=single-node); do docker run --rm -v $v:/source:ro -v /root/wazuh-backup:/backup ubuntu:24.04 tar -C /source --numeric-owner -czpf /backup/$v.tar.gz . ; done
   # tar -czpf /root/wazuh-backup/files.tar.gz config/credentials config/*/certs wazuh-ca
   # chmod 700 /root/wazuh-backup
   # docker compose start

To check the backup, run ``ls /root/wazuh-backup/``. It lists a ``.tar.gz`` file for each volume, and ``files.tar.gz``. For each Wazuh manager queue volume, ``tar`` prints ``socket ignored`` for the files in ``sockets/``. The Wazuh manager creates these sockets again when it starts.

Restoring a deployment
^^^^^^^^^^^^^^^^^^^^^^

To restore the deployment, run the following commands as root from the same directory. For a multi-node deployment, replace ``single-node`` with ``multi-node`` in the volume filter. The volume names start with the directory name, so restore into a directory with the same name. On the Docker host that runs the stack, first run ``docker compose down -v``. It deletes the current containers and volumes, and the commands below create the volumes again from the backup. On a new Docker host, first clone the same release of the Wazuh Docker repository:

.. code-block:: console

   # tar -xzpf /root/wazuh-backup/files.tar.gz
   # docker compose create
   # for v in $(docker volume ls -q --filter label=com.docker.compose.project=single-node); do docker run --rm -v $v:/target -v /root/wazuh-backup:/backup:ro ubuntu:24.04 tar -C /target --numeric-owner -xzpf /backup/$v.tar.gz ; done
   # docker compose start

Check the restore. Run ``docker compose ps`` until every container shows ``(healthy)``. Then log in to the Wazuh dashboard as ``admin``, with the password in the restored ``config/credentials/indexer.env``. To check that the Wazuh agents reconnected, run the following commands from the same directory:

.. code-block:: console

   # TOKEN=$(curl -sk -u "wazuh:$(grep '^WAZUH_MANAGER_API_PASSWORD=' config/credentials/manager.env | cut -d= -f2-)" -X POST "https://localhost:55000/security/user/authenticate?raw=true")
   # curl -sk -H "Authorization: Bearer $TOKEN" "https://localhost:55000/agents?select=name,status,lastKeepAlive&pretty=true"

Each lastKeepAlive value is later than the time you ran docker compose start. The values are in UTC, so note the start time with ``date -u``. A Wazuh agent can take about a minute to reconnect. If a value is still earlier, wait a minute and run the second command again. Check this value rather than status, because the status can keep its backup value for several minutes.

The label filter selects the volumes of the stack, because Docker Compose names the project after its directory. It leaves out the ``wazuh-agent_wazuh_agent_etc`` volume of a Wazuh agent container, which ``docker volume ls`` also lists. For a multi-node deployment, run the same commands from ``wazuh-docker/multi-node/``, and replace ``single-node`` with ``multi-node`` in both label filters. Restore in a directory with the same name as the one you backed up, because the volume names start with it.

Adding a custom volume
^^^^^^^^^^^^^^^^^^^^^^

To make a directory of the Docker host available in a container, add an entry for it to the ``volumes`` section of the service in your ``docker-compose.yml`` file. A directory needs no entry in the top-level ``volumes`` section. To apply the change, run ``docker compose up -d`` from the directory of your stack. For example, these entries mount the ``my-files`` directory, next to ``docker-compose.yml``, at ``/opt/my-files`` in the Wazuh manager container:

.. code-block:: yaml

   services:
     wazuh.manager:
       . . .
       volumes:
         - ./my-files:/opt/my-files

To check the mount, run ``docker compose exec wazuh.manager ls /opt/my-files`` from the directory of your stack. The output lists the files in ``my-files``.

To keep another path of a container when Docker recreates it, give the path a named volume. Add an entry for it to the ``volumes`` section of the service, and declare the name in the top-level ``volumes`` section. The ``volumes`` the stack already has use this format. For example, these are the entries that keep the Wazuh manager API configuration:

.. code-block:: yaml
   :emphasize-lines: 4,5,7,8

   services:
     wazuh.manager:
       . . .
       volumes:
         - wazuh_api_configuration:/var/wazuh-manager/api/configuration
       . . .
   volumes:
     wazuh_api_configuration:

Changing the configuration
--------------------------

Configure the Wazuh components in three ways: edit files under a mounted path, set environment variables in ``docker-compose.yml``, or mount your own configuration file.

Changes persist only under the paths mounted as volumes, such as ``/etc/wazuh-manager`` in the Wazuh manager container. The ``volumes`` section of each service in ``wazuh-docker/single-node/docker-compose.yml`` or ``wazuh-docker/multi-node/docker-compose.yml`` lists them. Changes anywhere else are lost when Docker recreates the container, for example, after ``docker compose down``, or after ``docker compose up -d`` applies a change to ``docker-compose.yml``.

At every start, the Wazuh manager container sets the Wazuh indexer hosts, the cluster settings, and the listener addresses in ``/etc/wazuh-manager/wazuh-manager.conf`` from its environment variables. Change those settings in the ``environment`` section of the ``docker-compose.yml`` file instead. After you change ``docker-compose.yml``, run ``docker compose up -d``, because ``docker compose restart`` doesn't apply changes to that file.

+------------------------------+--------------------------------------------------------------+------------------------------------------+
| **Variable**                 | **Setting in** ``wazuh-manager.conf``                        | **When the variable isn't set**          |
+------------------------------+--------------------------------------------------------------+------------------------------------------+
| ``WAZUH_INDEXER_HOSTS``      | ``<indexer><hosts>``: a comma-separated list of Wazuh        | The file keeps its value.                |
|                              | indexer nodes, such as                                       |                                          |
|                              | ``wazuh1.indexer:9200,wazuh2.indexer:9200``. The scheme      |                                          |
|                              | defaults to ``https`` and the port to 9200.                  |                                          |
+------------------------------+--------------------------------------------------------------+------------------------------------------+
| ``WAZUH_NODE_NAME``          | ``<cluster><node_name>``                                     | The container hostname.                  |
+------------------------------+--------------------------------------------------------------+------------------------------------------+
| ``WAZUH_NODE_TYPE``          | ``<cluster><node_type>``: ``master`` or ``worker``.          | ``master``                               |
+------------------------------+--------------------------------------------------------------+------------------------------------------+
| ``WAZUH_CLUSTER_KEY``        | ``<cluster><key>``                                           | In the multi-node stack, the key in the  |
|                              |                                                              | ``wazuh-cluster-key`` volume. Otherwise, |
|                              |                                                              | the key in the file, or a key the        |
|                              |                                                              | container generates on its first start.  |
+------------------------------+--------------------------------------------------------------+------------------------------------------+
| ``WAZUH_CLUSTER_NODES``      | ``<cluster><nodes>``: the address of the Wazuh manager       | The file keeps its value.                |
|                              | master node.                                                 |                                          |
+------------------------------+--------------------------------------------------------------+------------------------------------------+
| ``WAZUH_CLUSTER_BIND_ADDR``  | ``<cluster><bind_addr>``                                     | ``0.0.0.0``                              |
+------------------------------+--------------------------------------------------------------+------------------------------------------+
| ``WAZUH_REMOTE_BIND_ADDR``   | The address that the Wazuh agent listeners on ports 1517 and | ``0.0.0.0``                              |
|                              | 1514 bind to.                                                |                                          |
+------------------------------+--------------------------------------------------------------+------------------------------------------+

The Wazuh manager nodes of the multi-node stack share their cluster key through the ``wazuh-cluster-key`` volume. To set the key yourself, for example, for Wazuh manager nodes on different Docker hosts, give every node the same ``WAZUH_CLUSTER_KEY`` value. In the multi-node stack, ``docker-compose.yml`` reads ``WAZUH_CLUSTER_KEY`` from a ``.env`` file in ``wazuh-docker/multi-node/``. Run the following commands from that directory to generate a key, restrict the file to ``root``, and apply it:

.. code-block:: console

   # echo "WAZUH_CLUSTER_KEY=$(openssl rand -hex 16)" > .env
   # chmod 600 .env
   # docker compose up -d

To use your own ``opensearch.yml`` or ``opensearch_dashboards.yml``, start from the file that the running container uses. A file written from scratch lacks settings that the container needs, such as its TLS paths and security plugin settings.

#. From the directory of your stack, copy the file out of the container. For the Wazuh dashboard, run:

   .. code-block:: console

      # docker compose cp wazuh.dashboard:/usr/share/wazuh-dashboard/config/opensearch_dashboards.yml ./opensearch_dashboards.yml

   For the Wazuh indexer, run:

   .. code-block:: console

      # docker compose cp wazuh.indexer:/usr/share/wazuh-indexer/config/opensearch.yml ./opensearch.yml

   These commands use the service names of the single-node stack.

#. Set the owner and mode of the file. The container uses the file only if it's owned by ``root``, with group ``101`` and mode ``0640``. A copy from ``docker compose cp`` has group ``root``. Run the following commands on the Docker host. Replace ``<FILE>`` with the path of your file:

   .. code-block:: console

      # chown 0:101 <FILE>
      # chmod 640 <FILE>

#. Edit the file, then mount it: add its line to the ``volumes`` section of the service, the first line for ``wazuh.dashboard``, the second one for ``wazuh.indexer``:

   .. code-block:: yaml

      - ./opensearch_dashboards.yml:/usr/share/wazuh-dashboard/config/opensearch_dashboards.yml
      - ./opensearch.yml:/usr/share/wazuh-indexer/config/opensearch.yml

   Settings in the ``environment`` section of the service take precedence over the same settings in the file. When a setting has no variable in that section, the container keeps the value in the file. The container always writes ``opensearch.ssl.verificationMode``, from ``OPENSEARCH_SSL_VERIFICATION_MODE``, or as ``full`` when that variable isn't set. At every start, the Wazuh dashboard container writes these values into your file on the Docker host. To change one of these settings, set its variable in the ``environment`` section, not in the file.

   The container keeps the owner and mode of the mounted file. With another owner, group, or mode, the container doesn't start, and Docker restarts it in a loop. ``docker compose logs <SERVICE>`` then shows ``UNSAFE <PATH>: <REASON>``. With group ``root``, the Wazuh indexer shows ``AccessDeniedException[/usr/share/wazuh-indexer/config/opensearch.yml]`` instead.

#. To apply the change, run the following command from the directory of your stack:

   .. code-block:: console

      # docker compose up -d

.. _docker_changing_password:

Changing a password
-------------------

Change the password of a Wazuh indexer or Wazuh manager API account with the password tool in its container. The tool changes the account on the running deployment. It then prints the commands that apply the new password everywhere else the account is used. Editing the files in ``config/credentials/`` after the first start changes no password.

You need root user privileges to run the commands below. If you use Docker as a non-root user, run them with ``sudo``.

#. From the ``wazuh-docker/single-node/`` directory, or ``wazuh-docker/multi-node/`` for the multi-node stack, change the password. Replace ``<USER>`` with the account name:

   -  **Wazuh indexer accounts**: ``admin``, ``kibanaserver``, and ``wazuh-manager``. In the multi-node stack, replace ``wazuh.indexer`` with ``wazuh1.indexer``:

      .. code-block:: console

         # docker compose exec wazuh.indexer /password-tool.sh --user <USER>

   -  **Wazuh manager API accounts**: ``wazuh`` and ``wazuh-internal-client``. In the multi-node stack, replace ``wazuh.manager`` with ``wazuh.master``:

      .. code-block:: console

         # docker compose exec wazuh.manager /password-tool.sh --user <USER>

   To choose the password yourself, pass it on standard input with the ``--stdin`` option. The example below changes a Wazuh indexer account. For a Wazuh manager API account, or in the multi-node stack, use the service name from the commands above:

   .. code-block:: console

      # printf '%s\n' '<PASSWORD>' | docker compose exec -T wazuh.indexer /password-tool.sh --user <USER> --stdin

   Replace ``<PASSWORD>`` with 12 to 64 characters from ``A-Z``, ``a-z``, ``0-9``, and the symbols ``. , _ + : @ % ^ = ~ -``. It needs at least one lowercase letter, one uppercase letter, one digit, and one symbol.

#. Run the commands the tool prints from the same directory. The components that use the account keep the password they stored, and these commands update the credential files and the keystores of those components. Run them right away. Until you do, the components that use the account can't authenticate.

   In the multi-node stack, the printed commands use the single-node service names. Replace them with the multi-node ones. For the ``wazuh-manager`` account, run the two ``sed`` commands once. The next three commands stop the Wazuh manager, write the new password to its keystore, and start it again. Run them for ``wazuh.master``, then again for ``wazuh.worker``. For ``wazuh.master``, they look like this, with your new password in place of ``<PASSWORD>``:

   .. code-block:: console

      # docker compose stop wazuh.master
      # printf '%s' '<PASSWORD>' | docker compose run --rm -T --no-deps --entrypoint /var/wazuh-manager/bin/wazuh-manager-keystore wazuh.master -f indexer -k password
      # docker compose start wazuh.master

#. Check the change. Run ``docker compose ps`` until every container shows ``(healthy)``. For ``admin``, log in to the Wazuh dashboard with the new password. For ``wazuh-internal-client``, go to **Agents management** > **Summary** and check that the page loads.

.. _docker-switching-stacks:

Switching between stacks
------------------------

To switch stacks, run the following command from the directory of the running stack, ``wazuh-docker/single-node/`` or ``wazuh-docker/multi-node/``:

.. code-block:: console

   # docker compose down

This command removes the stack's containers and keeps its data volumes. The stacks do not share volumes, so switching does not need the ``-v`` flag, which deletes the stack's data. Docker Compose names the volumes after the directory of the stack. Another clone of the Wazuh Docker repository on this Docker host uses the same volume names. While this stack keeps its volumes, deploy no stack from another clone.

If you already tried to start the other stack while this one was running, also run ``docker compose down`` in the other stack's directory before you start it. Otherwise, Docker can start its Wazuh manager without a network, and the stack doesn't work.

Each stack creates its own root CA, in the ``wazuh-ca/`` directory of the stack. Wazuh agents enrolled with one stack don't connect to the other, and their logs show ``Could not verify the manager's certificate``. To connect a Wazuh agent container to the stack you switch to, enroll it again. Create an enrollment token on that stack and put it in the ``docker-compose.yml`` file of the Wazuh agent, as described in :ref:`Wazuh agent <docker-wazuh-agent>`. Then run ``docker compose down -v`` and ``docker compose up -d`` from ``wazuh-docker/wazuh-agent/``. The ``-v`` flag deletes the stored enrollment. Without it, the Wazuh agent keeps its old settings and ignores the new token.

If the stack you switch to enrolled this Wazuh agent before, it keeps the old entry. If the Wazuh agent keeps the same ``WAZUH_AGENT_NAME``, its logs then show ``Enrollment rejected by the manager: duplicate agent. Duplicate name``. To enroll it again, remove the old entry with the Wazuh manager API, or set another ``WAZUH_AGENT_NAME``. Run the following commands from the directory of the stack, and replace ``<AGENT_ID>`` with the ID of the old entry:

.. code-block:: console

   # TOKEN=$(curl -sk -u "wazuh:$(grep '^WAZUH_MANAGER_API_PASSWORD=' config/credentials/manager.env | cut -d= -f2-)" -X POST "https://localhost:55000/security/user/authenticate?raw=true")
   # curl -sk -X DELETE -H "Authorization: Bearer $TOKEN" "https://localhost:55000/agents?agents_list=<AGENT_ID>&status=all&older_than=0s"

The Wazuh agent retries and enrolls with the new token.
