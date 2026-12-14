.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: Learn how to install the Wazuh dashboard using the assisted installation method. The Wazuh dashboard is a flexible and intuitive web interface for mining and visualizing security data.

Installing the Wazuh dashboard using the assisted installation method
=====================================================================

.. note::

   To install every component on one host, use the :doc:`Quickstart </quickstart>`, which does it with one command.

Wazuh dashboard installation
----------------------------

#. Download the Wazuh installation assistant. Skip this step if the Wazuh installation assistant is already in your working directory:

   .. code-block:: console

      # curl -fsSO |WAZUH_PACKAGES_URL|/|WAZUH_CURRENT_MAJOR|/installation-assistant/wazuh-install-|WAZUH_INSTALLER_VERSION|.sh

#. Run the Wazuh installation assistant with the option ``--wazuh-dashboard`` and the node name to install and configure the Wazuh dashboard. The node name must be the same one used in ``config.yml`` for the initial configuration, for example, ``dashboard``:

   .. note::

      Make sure that a copy of ``wazuh-install-files.tar``, created in :ref:`Initial configuration <wazuh_indexer_assisted_initial_configuration>` of the Wazuh indexer assisted installation, is in your working directory.

   .. code-block:: console

      # bash wazuh-install-|WAZUH_INSTALLER_VERSION|.sh --wazuh-dashboard dashboard -id|WAZUH_INSTALL_PRERELEASE_OPTION|

   .. note::

      The assistant places this node's two passwords in ``/etc/wazuh-dashboard/local.env``, and its certificate and key in ``/etc/wazuh-dashboard/certs``. It also places the root CA certificate of ``wazuh-install-files.tar`` there as ``indexer-ca.pem`` and ``manager-ca.pem``. The Wazuh dashboard package then issues no certificate of its own.

   .. raw:: html

      <details>
      <summary><b>If the host runs firewalld, or to use another port</b></summary>

   The default Wazuh web user interface port is 443, used by the Wazuh dashboard. To use another port after the installation, set ``server.port`` in ``/etc/wazuh-dashboard/opensearch_dashboards.yml`` to the new port and restart the Wazuh dashboard service. The Wazuh dashboard package opens no port. To open 443/TCP on a host with ``firewalld``, run:

   .. code-block:: console

      # firewall-cmd --permanent --add-port=443/tcp
      # firewall-cmd --reload

   .. raw:: html

      </details>

   When the installation finishes, the assistant prints the address of the Wazuh dashboard, the username, the command that shows the password, and how to enroll agents:

   .. code-block:: none
      :class: output

      INFO: Wazuh dashboard web application initialized.
      INFO: --- Summary ---
      INFO: You can access the web interface https://<WAZUH_DASHBOARD_ADDRESS>:443
      INFO:     User: admin (Wazuh dashboard login and Wazuh indexer administrator)
      INFO:     Password: to read it from wazuh-install-files.tar, run:
      INFO:         sudo tar -xOf wazuh-install-files.tar wazuh-install-files/credentials.env | grep '^WAZUH_INDEXER_ADMIN_PASSWORD=' | cut -d= -f2-
      INFO: The passwords of the other users are in wazuh-install-files/credentials.env of wazuh-install-files.tar.
      INFO: --- Next steps ---
      INFO: To enroll agents, use Deploy new agent in the Wazuh dashboard, or create an enrollment token on the Wazuh manager (the master node in a cluster):
      INFO:     sudo /var/wazuh-manager/bin/wazuh-manager-authd --create-enrollment-token --address <WAZUH_MANAGER_ADDRESS> 2>/dev/null
      INFO: It prints only the token. Without 2>/dev/null it also prints the token details, before or after the token. If it prints nothing, run it without 2>/dev/null to see the error.
      INFO: For more information, see https://documentation.wazuh.com/5.0/installation-guide/wazuh-agent/index.html
      INFO: Installation finished.

   The assistant prints one URL for each address in the Wazuh dashboard certificate. Use the one your browser can reach.

   You have now installed and configured the Wazuh dashboard.

#. Get the ``admin`` password. Read it from ``wazuh-install-files.tar``:

   .. code-block:: console

      # tar -xOf wazuh-install-files.tar wazuh-install-files/credentials.env | grep '^WAZUH_INDEXER_ADMIN_PASSWORD=' | cut -d= -f2-

#. Access the Wazuh web interface with your ``admin`` user credentials. This is the default administrator account for the Wazuh indexer and it allows you to access the Wazuh dashboard.

   -  **URL:** ``https://<WAZUH_DASHBOARD_ADDRESS>``
   -  **Username:** ``admin``
   -  **Password:** the password from step 3

   The browser warns that the certificate wasn't issued by a trusted authority, because Wazuh creates its own certificate authority. Add an exception in the browser, or, for better security, import ``wazuh-install-files/root-ca.pem`` from ``wazuh-install-files.tar`` into the browser's certificate manager. It is the same file as ``/etc/wazuh-dashboard/certs/indexer-ca.pem`` on this node: the assistant creates no separate Wazuh dashboard CA. Keep a copy of the file before :ref:`Securing your Wazuh installation <wazuh_dashboard_assisted_securing_installation>` removes the archive. You can also :doc:`configure a certificate </user-manual/wazuh-dashboard/configuring-third-party-certs/index>` from a trusted authority.

.. _wazuh_dashboard_assisted_securing_installation:

Securing your Wazuh installation
--------------------------------

After the installation, each component keeps the passwords it needs in its own keystore or database. The copies of the passwords in ``wazuh-install-files.tar``, and in ``/etc/wazuh-dashboard/local.env`` on a separate Wazuh dashboard node, aren't needed anymore: deleting them doesn't affect running or restarted components. Follow these steps to save the passwords and remove those copies. Keep the files that the components use, as the steps below explain.

#. Log in to the Wazuh dashboard. A successful login shows that the Wazuh dashboard reaches the Wazuh indexer. Then open the menu and go to **Dashboard management** > **Server API**. In the **API connection** card, the **Host** is the address of the Wazuh manager master node, and the **Status** is **Online**. This shows that the Wazuh dashboard reaches the Wazuh manager.

   .. raw:: html

      <details>
      <summary><b>If the Status is Offline</b></summary>

   Run these checks in order:

   -  On the Wazuh manager master node, check that the Wazuh manager is running. The output shows ``active (running)``:

      .. code-block:: console

         # systemctl status wazuh-manager

   -  On the Wazuh dashboard host, check that it reaches the Wazuh manager API on port ``55000/TCP``. Replace ``<HOST>`` with the address in the **Host** field:

      .. code-block:: console

         # curl -k -s -o /dev/null -w '%{http_code}\n' https://<HOST>:55000

      ``401`` means the API answered: the port is reachable, and the API asks for a login. ``000`` means the host can't reach it: open ``55000/TCP`` on the master node's firewall, and on any firewall between the two hosts.

   -  Check that the Wazuh manager API certificate lists the address in the **Host** field. To list the addresses in the certificate, run this command on the master node:

      .. code-block:: console

         # openssl x509 -in /etc/wazuh-manager/certs/apid.pem -noout -ext subjectAltName

   -  Check that ``/etc/wazuh-dashboard/certs/manager-ca.pem`` exists on the Wazuh dashboard host.

   -  To see the cause, run the following command on the Wazuh dashboard host, then click **Refresh**:

      .. code-block:: console

         # journalctl -u wazuh-dashboard -n 50

   .. raw:: html

      </details>

#. Store the five passwords in a safe place. The ``credentials.env`` file in ``wazuh-install-files.tar`` holds all five. They are ``WAZUH_INDEXER_ADMIN_PASSWORD``, ``WAZUH_INDEXER_KIBANASERVER_PASSWORD``, ``WAZUH_INDEXER_MANAGER_PASSWORD``, ``WAZUH_MANAGER_API_PASSWORD``, and ``WAZUH_MANAGER_WUI_PASSWORD``. Run the following command to show them:

   .. code-block:: console

      # tar -xOf wazuh-install-files.tar wazuh-install-files/credentials.env

#. Remove the installation files and the copies of the passwords. On every node except the one where you ran ``--generate-config-files``, run the following command from the directory where you ran the installation assistant:

   .. code-block:: console

      # rm -rf ./wazuh-install-files.tar ./config.yml ./artifact_urls_|WAZUH_INSTALLER_VERSION|.yaml ./wazuh-install-|WAZUH_INSTALLER_VERSION|.sh

   On the host where you ran ``--generate-config-files``, keep ``config.yml`` with the ``wazuh-ca`` directory. You need both to add nodes or issue certificates again. Run this command there instead:

   .. code-block:: console

      # rm -f ./wazuh-install-files.tar ./artifact_urls_|WAZUH_INSTALLER_VERSION|.yaml

   The passwords of the Wazuh indexer and Wazuh manager stay in ``local.env`` and ``export/credentials.env`` in their configuration directories. Keep them readable by ``root`` only: the components check these files at every start and refuse to start if one has the wrong owner or permissions.

#. On each Wazuh dashboard node, remove the two passwords from ``/etc/wazuh-dashboard/local.env``. The Wazuh dashboard keeps them in its keystore. Skip this step on a host installed with the quickstart (``-a``) which has no such file:

   .. code-block:: console

      # sed -i -E '/^(WAZUH_INDEXER_KIBANASERVER_PASSWORD|WAZUH_MANAGER_WUI_PASSWORD)=/d' /etc/wazuh-dashboard/local.env

#. Only the host where you ran ``--generate-config-files`` keeps the root CA private key and all five passwords, in the ``wazuh-ca`` directory beside the installation assistant. Back up the whole directory securely: its ``root-ca.key`` and ``credentials.env`` are what you need to add nodes or renew certificates later. To add a node, don't run ``--generate-config-files`` again: it creates a new cluster key. On every node, the components hold only ``root-ca.pem``. Run the following command to check:

   .. code-block:: console

      # ls -A /etc/wazuh-indexer/ca /etc/wazuh-manager/ca 2>/dev/null

   .. raw:: html

      <details>
      <summary><b>If the command lists <code class="docutils literal notranslate"><span class="pre">root-ca.key</span></code></b></summary>

   Remove the key there. Don't remove the key from the ``wazuh-ca`` directory, because you need it to add nodes or renew certificates later:

   .. code-block:: console

      # rm -f /etc/wazuh-indexer/ca/root-ca.key /etc/wazuh-manager/ca/root-ca.key /etc/wazuh-manager/ca/root-ca.srl

   .. raw:: html

      </details>

Changing a password
-------------------

Editing ``local.env`` after installation doesn't change any password. To change a password after installation, see the :doc:`password management </user-manual/user-administration/password-management>` documentation. After you change one:

-  In a distributed deployment, if you changed the ``kibanaserver`` or ``wazuh-internal-client`` password, also update the keystore of each Wazuh dashboard node where you didn't run the Wazuh passwords tool, as described in :ref:`Update the Wazuh dashboard configuration <update_wazuh_dashboard_configuration>`.

-  If you changed it on another host, also update ``wazuh-ca/credentials.env`` on the host where you ran ``--generate-config-files``, so the nodes you add later get the current password.

Wazuh package updates
---------------------

The installation assistant installs the Wazuh packages from downloaded files and doesn't add a Wazuh package repository, so the package manager doesn't upgrade them.

Next steps
----------

All the Wazuh central components are successfully installed.

.. raw:: html

  <div class="link-boxes-group layout-3" data-step="4">
    <div class="steps-line">
      <div class="steps-number past-step">1</div>
      <div class="steps-number past-step">2</div>
      <div class="steps-number past-step">3</div>
    </div>
    <div class="link-boxes-item past-step">
      <a class="link-boxes-link" href="../wazuh-indexer/index.html">
        <p class="link-boxes-label">Install the Wazuh indexer</p>

.. image:: ../../images/installation/Indexer-Circle.png
     :alt: Wazuh indexer logo
     :align: center
     :height: 61px

.. raw:: html

      </a>
    </div>

    <div class="link-boxes-item past-step">
      <a class="link-boxes-link" href="../wazuh-manager/index.html">
        <p class="link-boxes-label">Install the Wazuh manager</p>

.. image:: ../../images/installation/Server-Circle.png
     :alt: Wazuh manager logo
     :align: center
     :height: 61px

.. raw:: html

      </a>
    </div>

    <div class="link-boxes-item past-step">
      <a class="link-boxes-link" href="index.html">
        <p class="link-boxes-label">Install the Wazuh dashboard</p>

.. image:: ../../images/installation/Dashboard-Circle.png
     :alt: Wazuh dashboard logo
     :align: center
     :height: 61px

.. raw:: html

      </a>
    </div>
  </div>

Next, install the :doc:`Wazuh agent </installation-guide/wazuh-agent/index>` on the endpoints you want to monitor, as described in Wazuh agent.
