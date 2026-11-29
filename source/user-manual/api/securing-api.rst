.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: The communication between the Wazuh dashboard and the Wazuh manager API is encrypted with HTTPS by default. Learn how to secure the Wazuh manager API further.

Securing the Wazuh manager API
==============================

The Wazuh manager API uses HTTPS by default. Every installation creates two Wazuh manager API users, each with a generated password:

-  ``wazuh``
-  ``wazuh-internal-client``

To get the generated passwords, see :ref:`Authenticate the Wazuh manager API from the command line <api_getting_started_authenticate_the_wazuh_manager_api_from_the_command_line>`.

Secure the Wazuh manager API right after you install the Wazuh manager. Start by changing the generated passwords.

.. note::

   Clients trust the Wazuh manager API certificate only when they trust the Wazuh manager CA. Copy ``/etc/wazuh-manager/export/ca.pem`` to every client that connects to the Wazuh manager API.

Recommended changes to secure the Wazuh manager API
---------------------------------------------------

Use a trusted certificate
^^^^^^^^^^^^^^^^^^^^^^^^^

The Wazuh manager API has HTTPS enabled by default and serves ``/etc/wazuh-manager/certs/apid.pem`` and ``apid-key.pem``. The installation issues them from the Wazuh manager CA. If the configured files are missing, unreadable, or do not match, the Wazuh manager does not start. Clients verify the Wazuh manager API with the Wazuh manager CA certificate, ``/etc/wazuh-manager/export/ca.pem``. The certificate covers the names in ``WAZUH_MANAGER_APID_CERT_SANS`` in ``/etc/wazuh-manager/local.env`` or, if that variable is not set, the hostnames and addresses found at installation.

To issue a new certificate or install your own, follow :ref:`SSL certificate <api_configuration_ssl_certificate>`. You can change these HTTPS options, including their status or the certificate filenames, by editing the Wazuh manager API configuration file located at ``/var/wazuh-manager/api/configuration/api.yaml``:

.. code-block:: yaml

   https:
     enabled: yes
     key: "apid-key.pem"               # filename in /etc/wazuh-manager/certs/
     cert: "apid.pem"              # filename in /etc/wazuh-manager/certs/
     use_ca: false                   # true requires a client certificate signed by ca
     ca: "root-ca.pem"                    # optional CA file
     ssl_ciphers: ""

Set ``key`` and ``cert`` to filenames in ``/etc/wazuh-manager/certs/``, not to paths. Each file must be owned by ``root:wazuh-manager`` with mode ``0640``. A path, or a wrong owner or mode, stops the Wazuh manager from starting.

Restart the Wazuh manager API using the Wazuh manager service to apply the changes:

.. tabs::

   .. group-tab:: Systemd

      .. code-block:: console

         # systemctl restart wazuh-manager

   .. group-tab:: SysV init

      .. code-block:: console

         # service wazuh-manager restart

Change the passwords of the administrative users
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

To change the passwords of the administrative users ``wazuh`` and ``wazuh-internal-client``, use the Wazuh passwords tool, ``wazuh-passwords-tool.sh``, as described in :ref:`Change the password for a Wazuh manager API user <change_password_api_user>`. The tool also updates ``/etc/wazuh-manager/export/credentials.env``.

Use a password of 12 to 64 characters that includes at least one uppercase letter, one lowercase letter, one number, and one of the symbols ``. , _ + : @ % ^ = ~ -``. Use no other characters, so that both the Wazuh passwords tool and the Wazuh manager API accept it.

Alternatively, change the passwords with the Wazuh manager API request :api-ref:`PUT /security/users/{user_id} <operation/api.controllers.security_controller.update_user>`, as in the following cURL example:

.. note::

   The Wazuh manager API request doesn't update ``/etc/wazuh-manager/export/credentials.env``. Send it from a terminal with a token of the ``wazuh`` user, because the Wazuh manager API rejects ``run_as`` tokens, such as those that Dev Tools in the Wazuh dashboard uses, with error ``5011``. Change the ``wazuh`` password last, because changing a password revokes every token of that user.

#. Obtain a token as the ``wazuh`` user, replacing ``<WAZUH_PASSWORD>`` with its password as described in the :ref:`authentication steps <api_getting_started_authenticate_the_wazuh_manager_api_from_the_command_line>`:

   .. code-block:: console

      # TOKEN=$(curl -s -u wazuh:<WAZUH_PASSWORD> -k -X POST "https://<WAZUH_MANAGER_IP_ADDRESS>:55000/security/user/authenticate?raw=true")

#. List the users to confirm the user IDs of ``wazuh-internal-client`` and ``wazuh``:

   .. code-block:: console

      curl -s -k -X GET "https://<WAZUH_MANAGER_IP_ADDRESS>:55000/security/users?pretty=true" -H "Authorization: Bearer $TOKEN"

#. Change the ``wazuh-internal-client`` password (user ID 2) first and the ``wazuh`` password (user ID 1) last, replacing ``<NEW_WAZUH_INTERNAL_CLIENT_PASSWORD>`` and ``<NEW_WAZUH_PASSWORD>`` with the new passwords:

   .. code-block:: console

      # curl -s -k -X PUT "https://<WAZUH_MANAGER_IP_ADDRESS>:55000/security/users/2" -H "Authorization: Bearer $TOKEN" -H "Content-Type: application/json" -d '{"password":"<NEW_WAZUH_INTERNAL_CLIENT_PASSWORD>"}'
      # curl -s -k -X PUT "https://<WAZUH_MANAGER_IP_ADDRESS>:55000/security/users/1" -H "Authorization: Bearer $TOKEN" -H "Content-Type: application/json" -d '{"password":"<NEW_WAZUH_PASSWORD>"}'

   .. warning::

      Changing the ``wazuh-internal-client`` user password breaks the Wazuh dashboard connection. After you change it, store the new password in the ``wazuh_core.hosts.default.password`` entry of the Wazuh dashboard keystore, ``/etc/wazuh-dashboard/opensearch_dashboards.keystore``, and restart the Wazuh dashboard. See the :ref:`Update the wazuh-internal-client password <update_wazuh_internal_client_password>` section of the Password management documentation for details.

.. _api_securing_api_change_the_default_host_and_port:

Change the default host and port
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

The Wazuh manager API listens on port ``55000`` by default. The Wazuh manager package sets host to ``['0.0.0.0', '::']``, so the Wazuh manager API accepts connections on all network interfaces. An all-in-one installation with the :doc:`installation assistant </user-manual/reference/installation-utilities/installation-assistant>`, such as the :doc:`Quickstart </quickstart>`, sets ``host: ['127.0.0.1', '::1']`` instead, unless you install with ``-ap`` or ``--api-san``. The Wazuh manager API then accepts connections only from the Wazuh manager itself. To reach it from other hosts, set ``host: ['0.0.0.0', '::']`` and restart the Wazuh manager.

To restrict access, edit the Wazuh manager API configuration in ``/var/wazuh-manager/api/configuration/api.yaml``. For example, the following setting makes the Wazuh manager API accept connections only on the loopback interface of the Wazuh manager. With this setting, a Wazuh dashboard on another host can no longer reach the Wazuh manager API:

.. code-block:: yaml

   host: ['127.0.0.1']

You can also change the default port. If you do, set the same port in ``wazuh_core.hosts.default.port`` in ``/etc/wazuh-dashboard/opensearch_dashboards.yml`` and restart the Wazuh dashboard. Otherwise, the Wazuh dashboard can't connect. Set the port in ``api.yaml``:

.. code-block:: yaml

   port: 55000

After configuring these parameters, restart the Wazuh manager API using the Wazuh manager service with Systemd or SysV init:

.. tabs::

   .. group-tab:: Systemd

      .. code-block:: console

         # systemctl restart wazuh-manager

   .. group-tab:: SysV init

      .. code-block:: console

         # service wazuh-manager restart

Enable rate limiting
^^^^^^^^^^^^^^^^^^^^

To prevent overloading the Wazuh manager API, you can implement rate limiting to establish the maximum number of requests the API can handle per minute. The limit applies to each client address separately. A client over the limit gets HTTP ``429`` for the rest of the minute, and other clients are not affected.

The default limit is 300 requests per minute for each client address. Adjust it by changing the ``max_request_per_minute`` setting in ``/var/wazuh-manager/api/configuration/api.yaml``. The Wazuh manager API ignores the ``X-Forwarded-For`` header. Behind a reverse proxy, all clients share the address of the proxy, so they share the same rate limits and login block.

.. note::

   To disable rate limiting, set ``max_request_per_minute`` to 0.

.. _api_securing_api_limit_login_attempts:

Limit login attempts
^^^^^^^^^^^^^^^^^^^^

To protect against brute-force attacks, the Wazuh manager API counts the failed login attempts of each user from each IP address. When a user reaches ``max_login_attempts`` failed attempts (50 by default) from an address, the API rejects the logins of that user from that address with HTTP ``403`` and error ``6000``. Other users can still log in from that address until it reaches ten times ``max_login_attempts`` failed attempts across all users. The count and the block are cleared ``block_time`` seconds (300 by default) after the first failed attempt. Successful logins do not count toward this limit.

To adjust these limits, edit the ``max_login_attempts`` setting, the ``block_time`` setting, or both in ``/var/wazuh-manager/api/configuration/api.yaml``.

For the complete configuration guide, see :ref:`Wazuh manager API configuration file <api_configuration_wazuh_manager_api_configuration_file>`.
