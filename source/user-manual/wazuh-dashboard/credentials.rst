.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: Learn which credentials the Wazuh dashboard uses to connect to the Wazuh indexer and the Wazuh manager API, where their passwords are, and how to change them.

Wazuh dashboard credentials
===========================

The Wazuh dashboard has no default passwords. You log in as the ``admin`` user, with the ``WAZUH_INDEXER_ADMIN_PASSWORD`` value in ``/etc/wazuh-indexer/export/credentials.env`` on a Wazuh indexer node.

The Wazuh dashboard also signs in to two other components. It uses the ``kibanaserver`` user for the Wazuh indexer and the ``wazuh-internal-client`` user for the Wazuh manager API. It keeps both passwords in its keystore, ``/etc/wazuh-dashboard/opensearch_dashboards.keystore``. At installation and at every start, it finds the values in the following table by itself.

.. list-table::
   :header-rows: 1
   :widths: 30 35 35

   * - **Value**
     - **Read from**
     - **Stored by the Wazuh dashboard as**
   * - ``WAZUH_INDEXER_KIBANASERVER_PASSWORD``
     - ``/etc/wazuh-indexer/export/credentials.env``
     - ``opensearch.password`` in the keystore
   * - ``WAZUH_MANAGER_WUI_PASSWORD``
     - ``/etc/wazuh-manager/export/credentials.env`` on the Wazuh manager master node
     - ``wazuh_core.hosts.default.password`` in the keystore
   * - Wazuh indexer CA certificate
     - ``/etc/wazuh-indexer/export/ca.pem``
     - ``/etc/wazuh-dashboard/certs/indexer-ca.pem``
   * - Wazuh manager CA certificate
     - ``/etc/wazuh-manager/export/ca.pem`` on the Wazuh manager master node
     - ``/etc/wazuh-dashboard/certs/manager-ca.pem``

Changing a service account password
-----------------------------------

To change either password, write the new value to the Wazuh dashboard keystore and restart the Wazuh dashboard. When the Wazuh dashboard runs on the same host, the Wazuh passwords tool updates the keystore for you. For the commands, see :ref:`Unauthorized errors after a password change <dashboard_troubleshooting_password_change>`.

The keystore wins, with one exception. A newer ``credentials.env`` file on the same host that holds a different password replaces the keystore entry at the next start. This happens only when no environment variable or ``local.env`` value sets that password. The Wazuh dashboard takes each password from the first of these places that has a value:

#. Its keystore.
#. The ``/etc/wazuh-dashboard/opensearch_dashboards.yml`` file. When this file sets the password, the Wazuh dashboard writes nothing to the keystore.
#. An environment variable, ``WAZUH_INDEXER_KIBANASERVER_PASSWORD`` or ``WAZUH_MANAGER_WUI_PASSWORD``.
#. The ``/etc/wazuh-dashboard/local.env`` file.
#. The ``export/credentials.env`` file of the Wazuh indexer or the Wazuh manager on the same host.

When the Wazuh dashboard finds a password in an environment variable, ``local.env``, or ``credentials.env``, it saves the value in its keystore. After that, changing the value in an environment variable or in ``local.env`` has no effect. A newer ``credentials.env`` file that holds a different password still replaces it, as described above.

The local.env file
------------------

Create ``/etc/wazuh-dashboard/local.env`` when the Wazuh dashboard runs on a different host from the Wazuh indexer or the Wazuh manager. You also need it to set the names in the Wazuh dashboard certificate. On a single host, the Wazuh dashboard finds everything without the file. Make it owned by root, with mode ``0600``, and write one ``KEY=VALUE`` pair per line. It accepts these keys:

-  ``WAZUH_INDEXER_KIBANASERVER_PASSWORD``: The password of the ``kibanaserver`` user.
-  ``WAZUH_MANAGER_WUI_PASSWORD``: The password of the ``wazuh-internal-client`` user.
-  ``WAZUH_DASHBOARD_CERT_SANS``: The names and IP addresses of the Wazuh dashboard certificate. See :ref:`dashboard_certificate_issue`.

Use ``local.env`` rather than exported environment variables. ``sudo`` resets the environment by default, so an exported variable never reaches the package scripts.

Certificate authorities of the Wazuh indexer and the Wazuh manager
------------------------------------------------------------------

The Wazuh dashboard verifies the Wazuh indexer with ``/etc/wazuh-dashboard/certs/indexer-ca.pem`` and the Wazuh manager API with ``/etc/wazuh-dashboard/certs/manager-ca.pem``. It checks each file at every start:

-  A file that you place there yourself stays as it is. On a Wazuh dashboard host without the Wazuh indexer or the Wazuh manager, copy their ``ca.pem`` files to these paths.
-  Otherwise, the Wazuh dashboard copies ``/etc/wazuh-indexer/export/ca.pem`` or ``/etc/wazuh-manager/export/ca.pem`` from the same host. It copies the file again whenever the source changes.

Without the Wazuh indexer CA certificate, the Wazuh dashboard refuses to start. Without the Wazuh manager CA certificate, it starts and shows Wazuh indexer data, but it refuses every connection to the Wazuh manager API. The host in the ``url`` setting of ``wazuh_core.hosts`` must also be a name or IP address in the Wazuh manager API certificate. See :ref:`dashboard_troubleshooting_manager_api_certificate`.

Building images that contain the Wazuh dashboard
------------------------------------------------

A container image built by installing the Wazuh dashboard package keeps the keystore, the certificate, and the CA key of the build host. Every container started from the image then shares them. To give each container its own, run this command at the end of the image build:

.. code-block:: console

   # /usr/share/wazuh-dashboard/bin/resolve-credentials --clear

Run this command in the container entrypoint, before the first start:

.. code-block:: console

   # /usr/share/wazuh-dashboard/bin/resolve-credentials --install
