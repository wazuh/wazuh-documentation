.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: Point the Wazuh 4.14 agents to Wazuh 5.0 and upgrade them with the Wazuh migration tool, or upgrade a Wazuh agent manually.

Connecting and upgrading the Wazuh agents
=========================================

After the import, point the Wazuh agents to Wazuh 5.0 and upgrade them with the migration tool. The following sections also cover Wazuh agents whose address you changed, adding an address to the Wazuh manager certificate, and manual Wazuh agent upgrades.

.. _migration_guide_pointing_the_wazuh_agents_to_wazuh_5_0:

Pointing the Wazuh agents to Wazuh 5.0
--------------------------------------

Point the Wazuh agents to Wazuh 5.0 as soon as the import output shows ``Agents done``. On a cluster, point each Wazuh agent to the Wazuh 5.0 manager node that took the settings of its Wazuh 4.14 node. ``/root/wazuh-migrate/import/report.md`` lists these node pairs. Use one of the following methods:

-  **Redirect Wazuh agent connections to Wazuh 5.0 (recommended):** If the Wazuh agents connect to a DNS name or a hosts file entry, update it to resolve to the Wazuh 5.0 host. If they already connect to an IP address, reassign that IP address to the Wazuh 5.0 host. The Wazuh agents reconnect without a restart. To upgrade them, see :ref:`After redirecting Wazuh agent connections <migration_guide_after_redirecting_wazuh_agent_connections>`.
-  **Update the Wazuh agent configuration:** Change the ``<address>`` value in the ``<client><server>`` section of ``ossec.conf`` on each Wazuh agent, and restart the Wazuh agent. The restart drops the events that the Wazuh agent buffered during the downtime. Note the IDs of these Wazuh agents. You need them for the upgrade. To upgrade them, see :ref:`After updating the Wazuh agent configuration <migration_guide_after_updating_the_wazuh_agent_configuration>`.

Don't delete the ``client.keys`` file on the Wazuh agents. The Wazuh agents connect with their existing keys, without enrolling again.

Check that the Wazuh agents show as active in **Agents management** > **Summary** on the Wazuh dashboard.

.. _migration_guide_upgrading_the_wazuh_4_14_agents_to_5_0:

Upgrading the Wazuh 4.14 agents to 5.0
--------------------------------------

Upgrade the Wazuh agents to Wazuh 5.0 with the migration tool after you verify the migration. Before you upgrade, check for Wazuh agents that use UDP and check the connection to port 1517/tcp. Then follow the section that matches how you redirected the Wazuh agents to Wazuh 5.0:

-  You changed the address that the Wazuh agents resolve, or you migrated on the existing hosts: See :ref:`After redirecting Wazuh agent connections <migration_guide_after_redirecting_wazuh_agent_connections>`.
-  You changed the ``<address>`` value in ``ossec.conf``: See :ref:`After updating the Wazuh agent configuration <migration_guide_after_updating_the_wazuh_agent_configuration>`.

If you used both methods, follow both sections, in that order.

You can also upgrade each Wazuh agent as described in :ref:`Upgrading a Wazuh agent manually <migration_guide_upgrading_a_wazuh_agent_manually>`.

.. warning::

   A Wazuh agent upgraded to Wazuh 5.0 can't connect to Wazuh 4.14 again. Upgrade the Wazuh agents only after you verify the migration and no longer need to roll back. Wazuh 5.0 analyzes Windows event logs only after you upgrade the Windows Wazuh agents. Keep this period short.

.. note::

   -  The migration tool upgrades Linux, Windows, and macOS Wazuh agents, first to 4.14 if they're earlier versions.
   -  Wazuh agents on other systems, such as Solaris, AIX, HP-UX, or BSD, keep running Wazuh 4.14.
   -  After the upgrade, each Wazuh agent reloads its group configuration once and can lose the events of those few seconds.

.. _migration_guide_using_your_own_copy_of_the_wpk_packages:

Using your own copy of the WPK packages
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

The Wazuh manager downloads the Wazuh signed package (WPK) files from ``packages.wazuh.com``, where they are published under ``https://packages.wazuh.com/production/5.x/wpk/``, and serves them to the Wazuh agents. If the Wazuh 5.0 manager can't reach that address, follow these steps to serve the packages from a web server that it can reach:

#. Copy the WPK packages to the web server. Use the same folder structure as ``https://packages.wazuh.com/production/5.x/wpk/``, for example ``linux/deb/amd64/``.

#. Add a file named ``versions`` to each folder. List each package on its own line, with its version and the SHA-1 checksum of the WPK file, for example ``v5.0.0 <SHA1>``.

#. Add the 4.14 packages of ``https://packages.wazuh.com/4.x/wpk/`` if any Wazuh agent runs a version older than 4.14. Copy them to the same folders and add their versions to the same ``versions`` files. The Wazuh manager upgrades these Wazuh agents to 4.14 first.

#. Add ``--packages <URL>`` to the ``wazuh-migrate.sh import --upgrade-agents`` commands in the following sections. Replace ``<URL>`` with the base URL of your copy.

.. _migration_guide_checking_for_wazuh_agents_that_use_udp:

Checking for Wazuh agents that use UDP
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

The migration tool upgrades only the Wazuh agents that connect over TCP. A Wazuh agent that connects over UDP keeps running Wazuh 4.14. Its upgrade stays pending until it expires. Before you upgrade, check whether any Wazuh agents use UDP:

#. Run the following command on the Wazuh 5.0 manager. If ``legacy.protocol`` doesn't list ``udp``, no Wazuh agent uses UDP, and you can skip the next steps.

   .. code-block:: console

      # /var/wazuh-manager/bin/wazuh-manager-conf get remote

#. Find the Wazuh agents that use UDP. Their ``ossec.conf`` file has ``<protocol>udp</protocol>`` in the ``<client><server>`` section. The protocol is set on each Wazuh agent, and ``agent.conf`` can't change it.

#. Switch each of these Wazuh agents to TCP. Set ``<protocol>tcp</protocol>`` in the ``<client><server>`` section, restart the Wazuh agent, and wait until it shows as active. Port 1514/tcp must be open from the Wazuh agent.

To keep a Wazuh agent on UDP, upgrade it with the Wazuh 5.0 agent package instead. See :ref:`Upgrading a Wazuh agent manually <migration_guide_upgrading_a_wazuh_agent_manually>`.

.. _migration_guide_checking_the_connection_to_port_1517_tcp:

Checking the connection to port 1517/tcp
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

The upgraded Wazuh agents connect to the Wazuh manager on port 1517/tcp. Check that this port is open on each Wazuh manager node:

#. Run the following command on each Wazuh manager node to confirm that it's listening on port 1517/tcp:

   .. code-block:: console

      # ss -ltn 'sport = :1517'

#. Run the following command on a Linux or macOS endpoint to check that it can connect to the Wazuh manager node on port 1517/tcp:

   .. code-block:: console

      # nc -z <WAZUH_MANAGER_ADDRESS> 1517

   If ``nc`` isn't installed, as on Red Hat Enterprise Linux 9, run ``timeout 5 bash -c '</dev/tcp/<WAZUH_MANAGER_ADDRESS>/1517' && echo open``. It prints ``open`` when the port is reachable.

   On a Windows endpoint, run ``Test-NetConnection -ComputerName <WAZUH_MANAGER_ADDRESS> -Port 1517`` in PowerShell. It shows ``TcpTestSucceeded : True`` when the port is reachable.

.. _migration_guide_after_redirecting_wazuh_agent_connections:

After redirecting Wazuh agent connections
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Perform the following steps on the Wazuh 5.0 manager, or on the Wazuh 5.0 manager master node on a cluster:

#. Upgrade the Wazuh agents that you pointed by changing the address they resolve:

   .. code-block:: console

      # ./wazuh-migrate.sh import --upgrade-agents

#. Check the output. It shows how many Wazuh agents upgraded. The ``/root/wazuh-migrate/import/report.md`` file shows the result for each Wazuh agent. Each Wazuh agent upgrades at its next check-in, every 15 minutes by default. If a Wazuh agent didn't upgrade, do the following:

   #. The Wazuh agent wasn't connected: Run the command again later.

   #. The Wazuh agent failed to upgrade: It keeps working as a Wazuh 4.14 agent. See ``/var/ossec/logs/upgrade.log`` on the Wazuh agent for the cause.

   #. The migration tool skipped it because its address isn't in the Wazuh manager certificate: See :ref:`Adding an address to the Wazuh manager certificate <migration_guide_adding_an_address_to_the_wazuh_manager_certificate>`.

   #. The Wazuh agent connects over UDP: Switch it to TCP, and run the command again. See :ref:`Checking for Wazuh agents that use UDP <migration_guide_checking_for_wazuh_agents_that_use_udp>`.

.. _migration_guide_after_updating_the_wazuh_agent_configuration:

After updating the Wazuh agent configuration
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Use this procedure to upgrade the Wazuh agents that you pointed to Wazuh 5.0 by changing the ``<address>`` value in ``ossec.conf``.

The migration tool can't detect that you changed the address in ``ossec.conf``. As a result, it skips these Wazuh agents unless you list them with the ``--agents-moved`` option. Before an upgrade, the migration tool also checks that the Wazuh manager certificate includes the address that the Wazuh agent used to reach Wazuh 4.14. Once it has the Wazuh manager CA, a Wazuh 5.0 agent connects only to an address in this certificate. The upgrade with the migration tool installs the CA.

Perform the following steps on the Wazuh 5.0 manager, or on the Wazuh 5.0 manager master node on a cluster:

#. Get the IDs of the Wazuh agents whose ``ossec.conf`` file you changed. The IDs are in **Agents management** > **Summary** on the Wazuh dashboard.

#. Upgrade these Wazuh agents. Replace ``<AGENT_ID1>,<AGENT_ID2>`` with their IDs, separated by commas:

   .. code-block:: console

      # ./wazuh-migrate.sh import --upgrade-agents --agents-moved <AGENT_ID1>,<AGENT_ID2>

   The command waits until the Wazuh agents check in, every 15 minutes by default, and can take about 20 minutes. The output shows how many Wazuh agents upgraded, and ``/root/wazuh-migrate/import/report.md`` shows the result for each Wazuh agent.

If a Wazuh agent didn't upgrade, see the causes in :ref:`After redirecting Wazuh agent connections <migration_guide_after_redirecting_wazuh_agent_connections>`.

.. _migration_guide_adding_an_address_to_the_wazuh_manager_certificate:

Adding an address to the Wazuh manager certificate
--------------------------------------------------

Use this procedure to keep the address that your Wazuh agents already use, such as a DNS name or an Elastic IP. After you add it to the Wazuh manager certificate, the migration tool upgrades these Wazuh agents without any change to their configuration.

Perform the following steps on the Wazuh 5.0 manager. On a cluster, perform them on each Wazuh manager node that the Wazuh agents reach.

#. Check the names and addresses that the certificate includes:

   .. code-block:: console

      # openssl x509 -in /etc/wazuh-manager/certs/remoted.pem -noout -ext subjectAltName

#. Check that the Wazuh manager has the key of the certificate authority (CA) that signed its certificates:

   .. code-block:: console

      # ls -l /etc/wazuh-manager/ca/

   If ``root-ca.key`` is listed, go to the next step. Otherwise, copy ``root-ca.pem`` and ``root-ca.key`` of the Wazuh 5.0 CA to ``/root/wazuh-ca``. The installation assistant writes them to the ``wazuh-ca`` folder in the folder where you ran it with ``-g``. On an all-in-one deployment installed with ``-a``, ``root-ca.key`` is already in ``/etc/wazuh-manager/ca/``. On a distributed deployment, this is usually the first Wazuh indexer node. Don't use the Wazuh 4.14 CA. Check that both commands print the same fingerprint:

   .. code-block:: console

      # openssl x509 -in /root/wazuh-ca/root-ca.pem -noout -fingerprint -sha256
      # openssl x509 -in /etc/wazuh-manager/certs/root-ca.pem -noout -fingerprint -sha256

   If the fingerprints differ, don't continue. Change the Wazuh agent address instead. If they match, install the CA:

   .. code-block:: console

      # install -d -m 0700 -o root -g root /etc/wazuh-manager/ca
      # install -m 0644 -o root -g root /root/wazuh-ca/root-ca.pem /etc/wazuh-manager/ca/root-ca.pem
      # install -m 0400 -o root -g root /root/wazuh-ca/root-ca.key /etc/wazuh-manager/ca/root-ca.key

#. Back up the certificates:

   .. code-block:: console

      # cp -a /etc/wazuh-manager/certs /root/wazuh-manager-certs.before-san

#. Stop the Wazuh manager:

   .. code-block:: console

      # systemctl stop wazuh-manager

#. Set the addresses of the certificate in ``WAZUH_MANAGER_REMOTED_CERT_SANS`` in ``/etc/wazuh-manager/local.env``. List every entry from step 1 except ``localhost``, ``127.0.0.1``, and ``0:0:0:0:0:0:0:1``, then the new address, separated by commas. Write ``DNS:`` before a name and ``IP:`` before an address, so ``IP Address:`` becomes ``IP:``. If the file already holds this line, keep its entries and add the new address at the end. On a cluster installed with the installation assistant, the file holds only passwords, so add the line. If the file doesn't exist, create it with owner ``root`` and mode ``600``. For example:

   .. code-block:: ini

      WAZUH_MANAGER_REMOTED_CERT_SANS=DNS:wazuh,IP:192.0.2.10,IP:203.0.113.40

#. Create a Wazuh agent listener certificate that includes the new address. The following commands delete the current certificate, issue a new one from the same CA, and publish the CA bundle again. On a cluster, run the third command on the master node only:

   .. code-block:: console

      # rm -f /etc/wazuh-manager/certs/remoted.pem /etc/wazuh-manager/certs/remoted-key.pem
      # /var/wazuh-manager/bin/wazuh-manager-resolve-credentials --install
      # /var/wazuh-manager/bin/wazuh-manager-certs stamp

   Check that the certificate includes the new address and every address from step 1:

   .. code-block:: console

      # openssl x509 -in /etc/wazuh-manager/certs/remoted.pem -noout -ext subjectAltName

   If the ``remoted.pem`` file doesn't exist, the Wazuh manager didn't create the certificate. Undo the change: remove the line that you added to ``local.env`` in step 5, restore the backup from step 3, and start the Wazuh manager:

   .. code-block:: console

      # cp -a /root/wazuh-manager-certs.before-san/. /etc/wazuh-manager/certs/
      # systemctl start wazuh-manager

   If you copied the CA key in step 2, also remove it, as described in step 7. Then check ``/var/wazuh-manager/logs/wazuh-manager.log`` for the error.

#. Remove the CA key and its copy in ``/root/wazuh-ca`` from the Wazuh manager if you copied them there in step 2. Anyone who has this key can create certificates that your Wazuh agents trust:

   .. code-block:: console

      # rm -f /etc/wazuh-manager/ca/root-ca.key
      # rm -f /root/wazuh-ca/root-ca.key

#. Start the Wazuh manager. On a cluster, start it on every node that you changed, then run the Wazuh agent upgrade on the master node only:

   .. code-block:: console

      # systemctl start wazuh-manager
      # ./wazuh-migrate.sh import --upgrade-agents

   The Wazuh agents trust the new certificate right away, because the same CA signed it. Once the Wazuh manager is running, delete the certificate backup from step 3. The backup contains private keys:

   .. code-block:: console

      # rm -rf /root/wazuh-manager-certs.before-san

.. _migration_guide_upgrading_a_wazuh_agent_manually:

Upgrading a Wazuh agent manually
--------------------------------

Use these steps to upgrade a Linux, macOS, or Windows Wazuh agent without the migration tool. For example, use them after :doc:`Migrating Docker and Kubernetes deployments </migration-guide/docker-kubernetes-deployments>`. Run the Windows commands in PowerShell as Administrator.

The Wazuh 5.0 agent package installs over a Wazuh 4.14 agent. Upgrade an earlier Wazuh agent to 4.14 first with the Wazuh 4.14 agent package. On Debian and Ubuntu, install it without prompts to keep the existing ``ossec.conf`` file and agent key. Replace ``<VERSION>`` with the version of your package:

.. code-block:: console

   # DEBIAN_FRONTEND=noninteractive apt-get install -y -o Dpkg::Options::=--force-confold ./wazuh-agent_<VERSION>_amd64.deb

#. Download the Wazuh 5.0 agent package for the endpoint from the :doc:`Wazuh agent packages list </installation-guide/packages-list>`, and install it over the Wazuh 4.14 agent. The Wazuh agent keeps its ID and key. Use the command for the endpoint:

   -  Linux (RPM-based)

      .. code-block:: console

         # curl -sO |WAZUH_PACKAGES_URL|/|WAZUH_CURRENT_MAJOR|/yum/wazuh-agent-|WAZUH_AGENT_FILE_VERSION|.x86_64.rpm && dnf install -y ./wazuh-agent-|WAZUH_AGENT_FILE_VERSION|.x86_64.rpm

   -  Linux (DEB-based)

      .. code-block:: console

         # curl -sO |WAZUH_PACKAGES_URL|/|WAZUH_CURRENT_MAJOR|/apt/pool/main/w/wazuh-agent/wazuh-agent_|WAZUH_AGENT_FILE_VERSION|_amd64.deb && apt-get install -y ./wazuh-agent_|WAZUH_AGENT_FILE_VERSION|_amd64.deb

   -  macOS.

      .. code-block:: console

         # installer -pkg wazuh-agent-|WAZUH_OSX_FILE_VERSION|.<ARCH>.pkg -target /

      Replace ``<ARCH>`` with ``intel64`` or ``arm64``.

   -  Windows

      .. code-block:: ps1con

         > Start-Process msiexec.exe -ArgumentList '/i C:\wazuh-agent-|WAZUH_WINDOWS_FILE_VERSION|.msi /qn' -Wait

#. Change the ``<address>`` value in the ``<client><server>`` section of ``ossec.conf`` to the address that the Wazuh agents use to reach the Wazuh 5.0 manager. If the address doesn't change, skip this step. On Amazon EKS, this is the Traefik load balancer hostname. The file is at ``/var/ossec/etc/ossec.conf`` on Linux, ``/Library/Ossec/etc/ossec.conf`` on macOS, and ``C:\Program Files (x86)\ossec-agent\ossec.conf`` on Windows.

#. Create a token on the Wazuh 5.0 manager, or on the master node of a cluster. The Wazuh agent uses the token only to install the Wazuh manager CA, and keeps its ID and key. Replace ``<MANAGER_IP>`` with the address that the Wazuh agents use to reach the Wazuh 5.0 manager. On Docker, run the second command from the deployment folder, starting with ``docker compose exec -T wazuh.manager``. On a multi-node deployment, start it with ``docker compose exec -T wazuh.master``. On Kubernetes, start it with ``kubectl -n <NAMESPACE> exec wazuh-manager-master-0 -c wazuh-manager --``, where ``<NAMESPACE>`` is the Wazuh 5.0 namespace. The redirect writes the token on your kubectl host, so write it to ``agent.token`` in your working folder instead of ``/root/agent.token``. On a package installation, run the commands as shown:

   .. code-block:: console

      # umask 077
      # /var/wazuh-manager/bin/wazuh-manager-authd --create-enrollment-token --address <MANAGER_IP> --no-credential > /root/agent.token

#. Copy the token file to the Wazuh agent, and install the Wazuh manager certificate authority with it:

   -  Linux

      .. code-block:: console

         # systemctl stop wazuh-agent
         # /var/ossec/bin/wazuh-agent-auth --token-file /root/agent.token --certs-only
         # systemctl start wazuh-agent

   -  macOS

      .. code-block:: console

         # /Library/Ossec/bin/wazuh-control stop
         # /Library/Ossec/bin/wazuh-agent-auth --token-file /tmp/agent.token --certs-only
         # /Library/Ossec/bin/wazuh-control start

   -  Windows

      .. code-block:: ps1con

         > Stop-Service WazuhSvc
         > & "C:\Program Files (x86)\ossec-agent\wazuh-agent-auth.exe" --token-file C:\agent.token --certs-only
         > Start-Service WazuhSvc

   The output includes ``anchor installed``. On a Wazuh agent upgraded from 4.14, the output also says that ``<agent><manager><endpoint>`` isn't configured. The Wazuh agent then uses the ``<address>`` value with the default port 1517, so start it as shown. After it starts, it logs which Wazuh 4.14 settings it ignores. These messages are expected.

   The master node mints a token for a worker node address only when its agent listener certificate lists that address. Otherwise, the command fails with ``ERROR 9025`` and leaves an empty token file. For a Wazuh agent that reports to such a worker node, use the master node address instead. ``wazuh-agent-auth`` then installs the CA and exits with status 6, asking you to point ``<endpoint>`` at the master node. Every node uses the same CA, so skip that edit and start the Wazuh agent, which keeps reporting to the worker node. Until this step, the Wazuh agent connects with TLS verification disabled.

#. Delete the token file from the Wazuh agent and from the host where you created it.
