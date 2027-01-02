.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: Wazuh supports the deployment of the central components on Docker. Learn more in this section of the documentation.

Wazuh Docker deployment
=======================

You can deploy the Wazuh central components on Docker as a single-node or multi-node stack, and the Wazuh agent as a container. This guide covers the requirements and the deployment steps for each. Wazuh consists of a multi-platform Wazuh agent and three central components: the Wazuh manager, the Wazuh indexer, and the Wazuh dashboard. For more information, refer to the :doc:`Wazuh components </getting-started/components/index>` documentation.

Deployment options
------------------

-  :ref:`Single-node stack <deploying-central-components>`: one Wazuh manager, one Wazuh indexer, and one Wazuh dashboard, each in its own container.
-  :ref:`Multi-node stack <deploying-central-components>`: each Wazuh component in its own container:

   -  Three Wazuh indexer containers: they form one cluster that stores and replicates the indexed data.
   -  Two Wazuh manager containers: one master node and one worker node. The master node runs the Wazuh manager API and keeps the Wazuh agent registry, enrollment tokens, and agent group configuration, which it syncs to the worker. Both nodes receive Wazuh agent connections, so the worker adds redundancy and load distribution.
   -  One Wazuh dashboard container.
   -  One Nginx container: the entry point for Wazuh agents. It passes each agent connection on ports 1517 and 1514 to the Wazuh manager master or worker node.

The multi-node stack provides persistent storage and secure communication, and all its containers run on one Docker host. Nginx picks the Wazuh manager node by the agent's IP address. Agents that share one address go to one node, such as Wazuh agent containers on the Docker host or agents behind one NAT. The ``wazuh.cluster.node`` field of an agent's events shows which node processes its data. If one Wazuh manager node stops, Nginx passes new agent connections to the other node. While the Wazuh manager master node is stopped, the Wazuh manager API on port 55000 and the Wazuh dashboard pages that use it are unavailable.

-  `Wazuh agent`_: a Wazuh agent that runs as a container on any Docker host.

Prerequisites
-------------
Before deploying Wazuh on Docker, ensure your environment meets the following requirements.
.. note::

   For Ubuntu/Debian systems, ensure you have the ``software-properties-common`` package installed before starting:
   
   .. code-block:: bash

      sudo apt-get update && sudo apt-get install -y software-properties-common

System requirements
^^^^^^^^^^^^^^^^^^^

-  **Operating system**: Linux, Windows, or macOS
-  **Architecture**: AMD64 or ARM64 (AARCH64)
-  **Single-node stack**: at least 4 CPU cores, 8 GB of RAM, and 50 GB of storage for Docker images and data volumes
-  **Multi-node stack**: at least 4 CPU cores, 16 GB of RAM, and 100 GB of storage for Docker images and data volumes
-  **Wazuh agent container**: at least 2 CPU cores, 1 GB of RAM, and 10 GB of storage for Docker images and logs

Software requirements
^^^^^^^^^^^^^^^^^^^^^

.. tabs::

   .. group-tab:: Linux

      -  **Docker Engine**: version 20.10.10 or newer. See `Install Docker Engine <https://docs.docker.com/engine/install/>`__.
      -  **Docker Compose plugin**: provides the ``docker compose`` command that this guide uses. The Docker Engine installation installs it as the ``docker-compose-plugin`` package. To install it separately, see `Install the Docker Compose plugin <https://docs.docker.com/compose/install/linux/>`__. Run ``docker compose version`` to check that it's installed.
      -  **Git**: required for cloning the Wazuh Docker repository. Install the latest version of `Git <https://git-scm.com/install/>`__.

   .. group-tab:: Windows

      -  **Docker Desktop**: requires WSL 2 and includes Docker Compose. See `Install Docker Desktop <https://docs.docker.com/desktop/setup/install/windows-install/>`__.
      -  **Git**: required for cloning the Wazuh Docker repository. Install the latest version of `Git <https://git-scm.com/install/>`__.

   .. group-tab:: macOS

      -  **Docker Desktop**: includes Docker Compose. See `Install Docker Desktop <https://docs.docker.com/desktop/setup/install/mac-install/>`__.
      -  **Git**: required for cloning the Wazuh Docker repository. Install the latest version of `Git <https://git-scm.com/install/>`__.
      -  **Bash shell**
      -  Install `OpenSSL <https://formulae.brew.sh/formula/openssl@3>`__
      -  **GNU versions of sed, awk, and grep**: install `GNU sed <https://formulae.brew.sh/formula/gnu-sed>`__, `GNU awk <https://formulae.brew.sh/formula/gawk>`__, and `GNU grep <https://formulae.brew.sh/formula/grep>`__.

Linux host requirements
^^^^^^^^^^^^^^^^^^^^^^^

On a Linux Docker host, complete these steps before you deploy Wazuh on Docker.

#. Check the ``max_map_count`` value on your Docker host. The Wazuh indexer creates a large number of virtual memory-mapped areas (VMAs), so it needs a value of at least ``262144``. The Linux kernel default is ``65530``, but some distributions set a higher value. For example, Ubuntu 24.04 sets ``1048576``.

   .. code-block:: console

      # sysctl vm.max_map_count

   If the value is lower than ``262144``, run the following command to set it:

   .. code-block:: console

      # sysctl -w vm.max_map_count=262144

   This setting is lost when the Docker host restarts. To keep it, add it to a ``sysctl`` configuration file and reload the settings:

   .. code-block:: console

      # echo "vm.max_map_count=262144" > /etc/sysctl.d/99-wazuh-max-map-count.conf
      # sysctl --system

   .. warning::

      If ``max_map_count`` is lower than ``262144`` on your Linux host, the Wazuh indexer will not work correctly.

#. If you want to use Docker as a non-root user, add the user to the ``docker`` group:

   .. code-block:: console

      # usermod -aG docker <USER>

   Replace ``<USER>`` with your username. Log out and back in for changes to take effect.

.. _docker-exposed-ports:

Exposed ports
^^^^^^^^^^^^^

Each stack publishes the following ports on all network interfaces of the Docker host.

In the multi-node stack, the Nginx container publishes ports 1517 and 1514, and the Wazuh manager master node publishes ports 1515 and 55000. Neither stack publishes the Wazuh indexer API on port 9200. Only the other containers can reach it. The Wazuh dashboard container reaches the Wazuh manager API through the Docker network. If no other host needs port 55000, remove its line from the ports section of the service in ``docker-compose.yml``. You can also bind it to the local host, for example, ``"127.0.0.1:55000:55000"``. Do the same for ports 1514 and 1515 when no Wazuh 4.x agent connects.

+----------+-------------------------------------------+
| **Port** | **Component**                             |
+==========+===========================================+
| 1517     | Wazuh 5.x agent connection and enrollment |
+----------+-------------------------------------------+
| 1514     | Wazuh 4.x agent connection                |
+----------+-------------------------------------------+
| 1515     | Wazuh 4.x agent enrollment                |
+----------+-------------------------------------------+
| 55000    | Wazuh manager API                         |
+----------+-------------------------------------------+
| 443      | Wazuh dashboard HTTPS                     |
+----------+-------------------------------------------+

Wazuh central components
------------------------

Below are the steps for deploying the Wazuh central components in :ref:`single-node and multi-node <deploying-central-components>` stacks.

.. warning::

   Do not run the single-node and multi-node stacks simultaneously on the same Docker host. Both stacks publish the same host ports: ``443``, ``1514``, ``1515``, ``1517``, and ``55000``.

.. _deploying-central-components:

Deploying the central components
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Follow the steps below to deploy the Wazuh central components. Steps that differ between the stacks show the single-node and multi-node values in tabs, so select the stack you chose. The tab you select applies to the whole procedure.

.. note::

   You need root user privileges to run the commands below. If you use Docker as a non-root user, run them with ``sudo``.

   All deployment commands provided apply to Windows, macOS, and Linux environments. Some commands may require minor syntax adjustments depending on the shell or terminal in use.

Cloning the repository
~~~~~~~~~~~~~~~~~~~~~~

Perform the following to clone the Wazuh Docker repository. If you already cloned the same release, for example, in :doc:`Building Docker images locally <build-docker-images-locally>`, skip to step 2.

#. Clone the `Wazuh Docker <https://github.com/wazuh/wazuh-docker>`__ repository to your system:

   .. code-block:: console

      # git clone https://github.com/wazuh/wazuh-docker.git -b v|WAZUH_CURRENT_DOCKER_TAG|

#. Navigate to the directory of your stack to execute all the following commands.

   .. tabs::

      .. group-tab:: Single-node stack

         .. code-block:: console

            # cd wazuh-docker/single-node/

      .. group-tab:: Multi-node stack

         .. code-block:: console

            # cd wazuh-docker/multi-node/

.. _multi-node-certificates:

Prepare the certificates
~~~~~~~~~~~~~~~~~~~~~~~~

The Wazuh components encrypt their connections with certificates. Follow the steps below to prepare and generate the certificates:

#. Run the following command to download the certificate creation tool of Wazuh |WAZUH_CURRENT|:

   .. code-block:: console

      # curl -fsS -o wazuh-certs-tool.sh https://packages.wazuh.com/production/|WAZUH_CURRENT_MAJOR|/installation-assistant/wazuh-certs-tool-|WAZUH_CURRENT|.sh

#. Create a ``config.yml`` file with the following content:

   .. tabs::

      .. group-tab:: Single-node stack

         .. code-block:: yaml

            nodes:
              # Wazuh indexer server nodes
              indexer:
                - name: wazuh.indexer
                  dns: "wazuh.indexer"

              # Wazuh manager nodes
              # Use node_type only with more than one Wazuh manager
              manager:
                - name: wazuh.manager
                  dns: "wazuh.manager"

              # Wazuh dashboard node
              dashboard:
                - name: wazuh.dashboard
                  dns: "wazuh.dashboard"

      .. group-tab:: Multi-node stack

         .. code-block:: yaml

            nodes:
              # Wazuh indexer server nodes
              indexer:
                - name: wazuh1.indexer
                  dns: "wazuh1.indexer"
                - name: wazuh2.indexer
                  dns: "wazuh2.indexer"
                - name: wazuh3.indexer
                  dns: "wazuh3.indexer"

              # Wazuh manager nodes
              # Use node_type only with more than one Wazuh manager
              manager:
                - name: wazuh.master
                  dns: "wazuh.master"
                  node_type: master
                - name: wazuh.worker
                  dns: "wazuh.worker"
                  node_type: worker

              # Wazuh dashboard node
              dashboard:
                - name: wazuh.dashboard
                  dns: "wazuh.dashboard"

#. Run the certificate creation script and replace ``<DOCKER_HOST_IP>`` with the IP address that Wazuh agents use to reach the Docker host:

   .. code-block:: console

      # bash ../tools/utils/deployment/certificates-conf.sh --cert --copy --priv --agent-san <DOCKER_HOST_IP>

   Where:

   -  ``--cert`` generates the certificates.
   -  ``--copy`` copies the certificates to the ``config/`` directory, where the ``docker-compose.yml`` file mounts them from.
   -  ``--priv`` option sets the file owners the Wazuh containers need.
   -  ``--agent-san`` option adds the address to the certificate the Wazuh manager presents to Wazuh agents. Wazuh agents check that this certificate names the address they connect to, and the Wazuh manager creates enrollment tokens only for addresses it names. Repeat ``--agent-san`` for each address agents use, such as a DNS name.

   .. tabs::

      .. group-tab:: Single-node stack

         The Wazuh manager API certificate names only ``wazuh.manager``, ``localhost``, ``127.0.0.1``, and ``::1``. If API clients reach port 55000 through the Docker host and verify the certificate, add the Docker host address with ``--api-san <DOCKER_HOST_IP>``. Repeat ``--api-san`` for each address.

         The certificate creation tool keeps the root CA certificate and its private key in ``wazuh-ca/``, in the directory of your stack. Back up ``wazuh-ca/``. You need it to create certificates for new nodes or new Wazuh agent addresses. Always run the script from the directory of your stack. From another directory, the tool creates a new root CA, and your enrolled Wazuh agents reject the certificates it signs. To keep the root CA somewhere else, set ``WAZUH_CA_DIR`` to its absolute path before you run the script.

      .. group-tab:: Multi-node stack

         The script adds this address to the agent certificate of both Wazuh manager nodes, so agents can verify whichever node answers. Don't add the address to ``config.yml`` instead. The script rejects an address that repeats across Wazuh manager nodes. Each Wazuh manager API certificate names only its node, ``wazuh.master`` or ``wazuh.worker``, plus ``localhost``, ``127.0.0.1``, and ``::1``. If API clients reach port 55000 through the Docker host and verify the certificate, add the Docker host address with ``--api-san <DOCKER_HOST_IP>``. The script adds it to both Wazuh manager nodes. Repeat ``--api-san`` for each address.

         The certificate creation tool keeps the root CA certificate and its private key in ``wazuh-ca/``, in the directory of your stack. Back up ``wazuh-ca/``. You need it to create certificates for new nodes or new Wazuh agent addresses. Always run the script from the directory of your stack. From another directory, the tool creates a new root CA, and your enrolled Wazuh agents reject the certificates it signs. To keep the root CA somewhere else, set ``WAZUH_CA_DIR`` to its absolute path before you run the script.

   The ``--priv`` option sets the owner, group, and mode that the containers require on each certificate file. Keep these values if you replace a certificate, for example, with one from your own certificate authority. :ref:`Troubleshooting <docker-troubleshooting>` lists the values.

.. _docker-create-credentials:

Create the credentials
~~~~~~~~~~~~~~~~~~~~~~

The Wazuh Docker images ship no passwords. Generate the passwords for your deployment once, after you prepare the certificates and before you start the stack for the first time.

Run the credentials creation script:

.. code-block:: console

   # bash ../tools/utils/deployment/credentials-conf.sh

The script writes a random password for each account to ``config/credentials/indexer.env``, ``config/credentials/manager.env``, and ``config/credentials/dashboard.env``. The stack doesn't start without these files. Keep them, because they are the only record of your passwords. Editing them after the first start changes no password. To change one, see :ref:`Changing a password <docker_changing_password>` in :doc:`Wazuh Docker utilities <container-usage>`. To write the files to another directory, add ``--output <DIRECTORY>``, then copy them to ``config/credentials/`` before you start the stack.

Starting the single-node or multi-node stack
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Start the Wazuh Docker deployment using the ``docker compose`` command:

.. tabs::

   .. group-tab:: Background

      .. code-block:: console

         # docker compose up -d

   .. group-tab:: Foreground

      .. code-block:: console

         # docker compose up

Check that the stack is ready. Run the following command from the directory of your stack. If you started the stack in the foreground, use another terminal.

.. code-block:: console

   # docker compose ps

.. tabs::

   .. group-tab:: Single-node stack

      The stack is ready when all three containers show ``(healthy)`` in the ``STATUS`` column. On a host with the minimum requirements, this takes about 2 minutes on the first run, image download included.

   .. group-tab:: Multi-node stack

      The stack is ready when the six Wazuh containers show ``(healthy)`` in the ``STATUS`` column. The Nginx container has no health check, so it shows only ``Up``. On a host with the minimum requirements, this takes about 4 minutes on the first run, image download included.

      To check that the Wazuh manager cluster and the Wazuh indexer cluster formed, run the following commands from the directory of your stack. The first one lists the ``master`` and ``worker01`` nodes. The second one shows ``"status" : "green"`` and ``"number_of_nodes" : 3``. Run the second one again after you restart a Wazuh indexer container.

      .. code-block:: console

         # docker compose exec wazuh.master /var/wazuh-manager/bin/cluster_control -l
         # docker compose exec wazuh1.indexer curl -sk -u "admin:$(grep '^WAZUH_INDEXER_ADMIN_PASSWORD=' config/credentials/indexer.env | cut -d= -f2-)" "https://localhost:9200/_cluster/health?pretty"

If a container doesn't become healthy, see :ref:`Troubleshooting <docker-troubleshooting>`.

The Wazuh central components don't reload their configuration while they run. After you change a configuration file inside a container, restart that container. Replace ``<SERVICE>`` with its service name, such as ``wazuh.manager`` in the single-node stack or ``wazuh.master`` in the multi-node stack:

.. code-block:: console

   # docker compose restart <SERVICE>

.. _docker-accessing-dashboard:

Accessing the Wazuh dashboard
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

After deploying the stack, you can access the Wazuh dashboard using your Docker host's IP address or localhost.

.. code-block:: none

   https://<DOCKER_HOST_IP>

.. note::

   If you open the Wazuh dashboard, your browser warns that it can't verify its certificate. To continue, accept the warning in your browser. To remove the warning, import ``config/root-ca/certs/root-ca.pem`` from the directory of your stack into the trust store of your browser or operating system. Then open ``https://wazuh.dashboard`` from a computer that resolves that name to the Docker host, for example, through its hosts file.

Log in to the Wazuh dashboard with the ``admin`` username. The password is the ``WAZUH_INDEXER_ADMIN_PASSWORD`` value in ``config/credentials/indexer.env``. Run the following command from the directory of your stack to print it:

.. code-block:: console

   # grep '^WAZUH_INDEXER_ADMIN_PASSWORD=' config/credentials/indexer.env | cut -d= -f2-

If the browser can't connect, or shows ``server is not ready yet``, wait until ``docker compose ps`` shows the ``wazuh.dashboard`` container as ``(healthy)``, then reload the page.

.. _docker-wazuh-agent:

Wazuh agent
-----------

Run a Wazuh agent as a container on any Docker host. To monitor the Docker host itself, install the Wazuh agent on it from packages.

.. _agent_deployment_docker:

Deploying the Wazuh agent container
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Follow these steps to deploy the Wazuh agent using Docker.

You need root user privileges to run the commands below. If you use Docker as a non-root user, run them with ``sudo``.

#. On the Docker host that runs the Wazuh central components, create an enrollment token. Run the command from the ``single-node`` or ``multi-node`` directory. Replace ``<DOCKER_HOST_IP>`` with an address you added with ``--agent-san`` when preparing the certificates:

   .. tabs::

      .. group-tab:: Single-node stack

         .. code-block:: console

            # docker compose exec wazuh.manager /var/wazuh-manager/bin/wazuh-manager-authd --create-enrollment-token --address <DOCKER_HOST_IP> --max-uses 1 --ttl 1h

      .. group-tab:: Multi-node stack

         .. code-block:: console

            # docker compose exec wazuh.master /var/wazuh-manager/bin/wazuh-manager-authd --create-enrollment-token --address <DOCKER_HOST_IP> --max-uses 1 --ttl 1h

   The first line of the output is the enrollment token. Copy it. The ``--max-uses 1`` and ``--ttl 1h`` options limit the token to one Wazuh agent and one hour. Without them, the token works for 30 days and for any number of Wazuh agents. A token made for an IP address stops working if the Docker host address changes. To use a DNS name instead, add it with ``--agent-san`` as described in :ref:`Troubleshooting <docker-troubleshooting>`, and pass it to ``--address``. You can also use the token to enroll a Wazuh agent installed from packages. Pass it in ``WAZUH_ENROLLMENT_TOKEN`` when you :doc:`install the Wazuh agent </installation-guide/wazuh-agent/index>`.

   If the command returns ``address not in certificate SAN``, see :ref:`Troubleshooting <docker-troubleshooting>`.

#. Go to the ``wazuh-agent`` directory of the Wazuh Docker repository.

   -  **On the Docker host that runs the Wazuh central components,** use the repository you cloned for the stack. Run the following command from the ``wazuh-docker/single-node/`` or ``wazuh-docker/multi-node/`` directory:

      .. code-block:: console

         # cd ../wazuh-agent

   -  **On another Docker host:** clone the Wazuh Docker repository, then go to its ``wazuh-agent`` directory:

      .. code-block:: console

         # git clone https://github.com/wazuh/wazuh-docker.git -b v|WAZUH_CURRENT_DOCKER_TAG|
         # cd wazuh-docker/wazuh-agent

#. Edit the ``docker-compose.yml`` file. Replace ``<TOKEN MINTED BY THE MANAGER>`` with the enrollment token from step 1:

   .. code-block:: yaml
      :emphasize-lines: 7,8

      # Wazuh App Copyright (C) Wazuh Inc. (License GPLv2)
      services:
        wazuh.agent:
          image: wazuh/wazuh-agent:|WAZUH_CURRENT_DOCKER_TAG|
          restart: always
          environment:
            - WAZUH_ENROLLMENT_TOKEN=<TOKEN MINTED BY THE MANAGER>
            #- WAZUH_AGENT_NAME=<WAZUH_AGENT_NAME>
          volumes:
            - wazuh_agent_etc:/var/ossec/etc
      volumes:
        wazuh_agent_etc:

   The token carries the Wazuh manager address and identifies its certificate authority, so the Wazuh agent needs no other connection settings. Don't set ``WAZUH_MANAGER_SERVER`` or ``WAZUH_MANAGER_ENDPOINT`` together with the token. On the first start, the container exits with an error when both are set, and Docker restarts it in a loop. To name the Wazuh agent, uncomment ``WAZUH_AGENT_NAME`` and replace ``<WAZUH_AGENT_NAME>``.

   The ``wazuh_agent_etc`` volume keeps the Wazuh agent enrollment when you recreate the container. After the first start, the container keeps the connection settings stored in this volume and ignores ``WAZUH_ENROLLMENT_TOKEN`` and ``WAZUH_MANAGER_SERVER``.

#. Start the Wazuh agent deployment using ``docker compose``:

   .. tabs::

      .. group-tab:: Background

         .. code-block:: console

            # docker compose up -d

      .. group-tab:: Foreground

         .. code-block:: console

            # docker compose up

#. In the Wazuh dashboard, select **Agents management** > **Summary**, and check that the Wazuh agent container is active.

   If the Wazuh agent doesn't appear, see The Wazuh agent doesn't enroll in :ref:`Troubleshooting <docker-troubleshooting>`.

#. Remove the enrollment token from the ``docker-compose.yml`` file. The file and the container settings keep the token, and ``docker inspect`` shows it. After the Wazuh agent is active, run ``git checkout docker-compose.yml`` and then ``docker compose up -d`` from ``wazuh-docker/wazuh-agent/``. The ``wazuh_agent_etc`` volume keeps the enrollment, so the Wazuh agent stays active with the same ID.

.. _docker-troubleshooting:

Troubleshooting
---------------

A Wazuh manager container doesn't start
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

If a Wazuh manager container doesn't start, check for either of these messages:

-  ``docker compose logs <SERVICE>`` shows ``the manager Server API certificate is missing or unreadable`` and ``UNSAFE /etc/wazuh-manager/certs/apid.pem: not a regular file``, and the container restarts in a loop.
-  ``docker compose up -d`` stops with ``Are you trying to mount a directory onto a file (or vice-versa)?``

Both mean that a certificate for that node was missing from ``config/`` when the container started, and Docker created an empty directory in its place. Run the following commands from the directory of your stack to remove the directories and create the certificates again. Replace the following placeholders:

-  ``<SERVICE>``: ``wazuh.manager`` in the single-node stack, or ``wazuh.master`` or ``wazuh.worker`` in the multi-node stack.
-  ``<NODE_DIRECTORY>``: ``wazuh_manager``, ``wazuh_master``, or ``wazuh_worker``, to match ``<SERVICE>``.
-  ``<DOCKER_HOST_IP>``: the address you passed with ``--agent-san`` when you prepared the certificates. Repeat ``--agent-san`` for every address agents use, and add every ``--api-san`` option you used, because the script creates all the certificates again.

.. code-block:: console

   # docker compose stop <SERVICE>
   # rm -rf config/<NODE_DIRECTORY>/certs/<SERVICE>-apid.pem config/<NODE_DIRECTORY>/certs/<SERVICE>-apid-key.pem
   # rm -rf wazuh-certificates/
   # bash ../tools/utils/deployment/certificates-conf.sh --cert --copy --priv --agent-san <DOCKER_HOST_IP>
   # docker compose up -d

If ``docker compose up -d`` still stops with ``Are you trying to mount a directory onto a file``, the volume of that node holds the same directories. Remove them, then start the stack again. Replace ``<VOLUME>`` with ``single-node_wazuh_etc``, ``multi-node_master-wazuh-etc``, or ``multi-node_worker-wazuh-etc``, to match ``<SERVICE>``:

.. code-block:: console

   # docker run --rm -v <VOLUME>:/v --entrypoint rmdir wazuh/wazuh-manager:|WAZUH_CURRENT_DOCKER_TAG| /v/certs/apid.pem /v/certs/apid-key.pem
   # docker compose up -d

Creating an enrollment token returns address not in certificate SAN
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

If ``wazuh-manager-authd --create-enrollment-token`` returns ``address not in certificate SAN``, the address isn't in the Wazuh manager agent listener certificate. Use an address you passed with ``--agent-san``, or add the address. To add it, run the following commands from the ``single-node`` or ``multi-node`` directory. Pass every address agents use, and every ``--api-san`` address you added, because the script creates the certificates again from ``config.yml`` and these options:

.. tabs::

   .. group-tab:: Single-node stack

      .. code-block:: console

         # rm -rf wazuh-certificates/
         # bash ../tools/utils/deployment/certificates-conf.sh --cert --copy --priv --agent-san <DOCKER_HOST_IP>
         # docker compose up -d --force-recreate --no-deps wazuh.manager

   .. group-tab:: Multi-node stack

      .. code-block:: console

         # rm -rf wazuh-certificates/
         # bash ../tools/utils/deployment/certificates-conf.sh --cert --copy --priv --agent-san <DOCKER_HOST_IP>
         # docker compose up -d --force-recreate --no-deps wazuh.master wazuh.worker

The certificate creation script doesn't replace existing certificates. If you run it again without removing ``wazuh-certificates/``, it stops with ``Error: wazuh-certs-tool.sh failed (exit code 1). No certificates were copied.`` The script signs the new certificates with the root CA in ``wazuh-ca/``, so enrolled Wazuh agents keep trusting the Wazuh manager.

Starting a stack fails with a port conflict
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

While one stack is running, starting the other stack fails with ``port is already allocated``. Both stacks publish ports 443, 1514, 1515, 1517, and 55000. The Wazuh manager and the containers that depend on it don't start. Run ``docker compose down`` in the directory of the other stack, then start this stack again.

Cloning the repository fails because the directory exists
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Running ``git clone`` again in the same directory stops with ``fatal: destination path 'wazuh-docker' already exists and is not an empty directory.`` If you already cloned the same release, skip the clone and go to the directory of your stack.

The credentials script refuses to replace existing files
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

If the credential files already exist, the script stops with ``credentials already exist`` and doesn't replace them. To replace them, add ``--force``, but only if you haven't started the stack yet. After the first start, see :ref:`Changing a password <docker_changing_password>`.

Certificate errors restart a container
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

If a certificate file has another owner, group, or mode, the container restarts in a loop. The output of ``docker compose logs <SERVICE>`` shows ``UNSAFE <PATH>: <REASON>``. This happens, for example, when you replace a certificate with one from your own certificate authority.

The ``--priv`` option sets every certificate file to owner root, group 101, and mode 0640. The Wazuh indexer admin pair, ``admin.pem`` and ``admin-key.pem``, gets owner root, group root, and mode 0600 instead. Keep these values in any certificate you replace.

Inside the containers, group 101 is the wazuh-indexer, wazuh-manager, or wazuh-dashboard group. On the Docker host, ``ls -l`` shows the local group with ID 101, such as ``messagebus`` on Ubuntu 24.04. Members of that group can read the private keys unless a parent directory, such as ``/root``, blocks them.

The Wazuh dashboard container uses ``config/root-ca/certs/root-ca.pem`` twice: as ``indexer-ca.pem`` to verify the Wazuh indexer, and as ``manager-ca.pem`` to verify the Wazuh manager API.

Wazuh dashboard host name mismatch
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

If you change ``WAZUH_API_URL`` in the ``wazuh.dashboard`` service, use a host name that the Wazuh manager API certificate includes. Otherwise, the Wazuh dashboard reports ``The hostname does not match the certificate's Subject Alternative Names``.

Enrollment fails with a new token
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

In the multi-node stack, the master node syncs a new token to the worker node within about 10 seconds. Until then, an enrollment that reaches the worker node fails with ``The manager does not know this token``. The Wazuh agent container retries for up to 60 seconds. For a Wazuh agent installed from packages, wait about 10 seconds after you create the token, or run the enrollment again.

The Wazuh agent container keeps restarting
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

When a combination of connection variables is invalid, the container exits with an ``ERROR`` line in ``docker compose logs``. Docker then restarts it in a loop. Don't set ``WAZUH_MANAGER_SERVER`` or ``WAZUH_MANAGER_ENDPOINT`` together with ``WAZUH_ENROLLMENT_TOKEN``.

A token enrollment needs no other connection variables, because the token provides the certificate authority. For an enrollment without a token, the container takes these variables:

``WAZUH_MANAGER_CA`` is the path, in the container, of the certificate authority that signs the Wazuh manager certificate. ``WAZUH_AGENT_SSL_VERIFICATION`` sets how the Wazuh agent verifies that certificate: ``certificate``, ``full``, ``system``, or ``none``. The ``certificate`` and ``full`` values need ``WAZUH_MANAGER_CA``, and the ``system`` refuses it. ``WAZUH_AGENT_SSL_CERT`` and ``WAZUH_AGENT_SSL_KEY`` set a client certificate and its key, together, for a Wazuh manager that requires one.

The Wazuh agent doesn't enroll
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Run ``docker compose logs wazuh.agent`` from ``wazuh-docker/wazuh-agent/``. If the Wazuh manager refused the token, for example, because it was revoked, the first enrollment lines show ``token_revoked``. The container then restarts, and the later lines show ``Enrollment rejected by the manager: invalid_request: Invalid client authentication. Retrying.`` Meanwhile, ``docker compose ps`` can show the container as ``(healthy)``.

The container keeps the settings stored in its volume, so a new token alone doesn't help. Create a new token as in :ref:`Deploying the Wazuh agent container <agent_deployment_docker>`, and put it in ``docker-compose.yml``. Then run ``docker compose down -v``, followed by ``docker compose up -d``.

The Wazuh agent then enrolls with the new token as a new Wazuh agent, with a new ID. The old entry stays in **Agents management** > **Summary** as disconnected. To remove it, see :doc:`Remove agents </user-manual/agent/agent-management/remove-agents>`.

Next steps
----------

To monitor more endpoints, deploy Wazuh agents on them as described in :doc:`Wazuh agent </installation-guide/wazuh-agent/index>`. To remove the deployment, see :doc:`Uninstalling the Wazuh Docker deployment <uninstalling-wazuh-docker>`.
