.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: Learn how to start and stop the Wazuh manager API, use the API console in the Wazuh dashboard, and authenticate with a JSON Web Token.

Getting started with the Wazuh manager API
==========================================

The Wazuh manager API runs inside the Wazuh manager service and listens on port 55000. In a cluster, it runs only on the master node. Every request except the two login requests must carry a JSON Web Token (JWT).

Prerequisites
-------------

The steps in this guide target Wazuh |WAZUH_CURRENT|, in an all-in-one or a distributed deployment. The credential and configuration steps need root access on the Wazuh manager. The command-line examples use cURL, and the Wazuh agent examples need at least one enrolled Wazuh agent. You can run the cURL commands and scripts on the Wazuh manager or on any endpoint that reaches it on port 55000. To get the password of the ``wazuh`` user, see :ref:`Authenticate the Wazuh manager API from the command line <api_getting_started_authenticate_the_wazuh_manager_api_from_the_command_line>`.

After an all-in-one installation with the :doc:`installation assistant </user-manual/reference/installation-utilities/installation-assistant>`, such as the :doc:`Quickstart </quickstart>`, the Wazuh manager API accepts connections only from the Wazuh manager itself. To send requests from another endpoint, change ``host`` as described in :ref:`Change the default host and port <api_securing_api_change_the_default_host_and_port>`.

Start and stop the Wazuh manager API
------------------------------------

The Wazuh manager API is automatically installed and runs as part of the Wazuh manager service. You can manage or monitor the Wazuh manager API by executing the ``systemctl`` or ``service`` commands with the Wazuh manager service:

.. tabs::

   .. group-tab:: Systemd

      .. code-block:: console

         # systemctl <ACTION> wazuh-manager

   .. group-tab:: SysV init

      .. code-block:: console

         # service wazuh-manager <ACTION>

Replace ``<ACTION>`` with ``start``, ``status``, ``stop``, or ``restart``.

To check whether a Wazuh manager node is ready to process events, send :api-ref:`GET /cluster/{node_id}/status <operation/api.controllers.cluster_controller.get_status_node>`. In Wazuh 5.0, it reports for each Wazuh manager daemon whether it is running and ready.

Using the API console from the Wazuh dashboard
----------------------------------------------

You can interact with the Wazuh manager API through the built-in API console in the Wazuh dashboard.

#. Log in to the Wazuh dashboard as a user with administrator privileges, such as the default ``admin`` user.
#. Click the menu icon and select **Server management > Dev Tools** to access the Wazuh manager API console.

   .. thumbnail:: /images/manual/api/api-console-access.png
      :title: Access the Wazuh manager API console
      :alt: Access the Wazuh manager API console
      :align: center
      :width: 80%

#. In the **API Console**:

   -  Enter the HTTP method (``GET``, ``POST``, ``PUT``, or ``DELETE``) at the start of a new line in the editor.
   -  Enter the endpoint, such as ``/cluster/nodes`` or ``/cluster/<NODE_NAME>/info``.
   -  Add any query parameters, such as ``?pretty=true``.

   .. thumbnail:: /images/manual/api/api-console-query-suggestions.png
      :title: Query parameter suggestions in the API console
      :alt: Query parameter suggestions in the API console
      :align: center
      :width: 80%

   -  Click **Send request**, the play icon at the end of the request line.

All requests are automatically authenticated using your current dashboard session. See :doc:`Wazuh manager API requests and responses </user-manual/api/requests-responses>` to learn more about the basic concepts.

.. thumbnail:: /images/manual/api/api-console-execution.png
   :title: Execute API request in console
   :alt: Execute API request in console
   :align: center
   :width: 80%

.. _api_getting_started_authentication:

Authentication
--------------

All endpoints except :api-ref:`POST /security/user/authenticate <operation/api.controllers.security_controller.login_user>` and :api-ref:`POST /security/user/authenticate/run_as <operation/api.controllers.security_controller.run_as_login>` require authentication using a JSON Web Token (JWT). These two endpoints use HTTP basic authentication.

.. _api_getting_started_authenticate_the_wazuh_manager_api_from_the_command_line:

Authenticate the Wazuh manager API from the command line
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Obtain a token from :api-ref:`POST /security/user/authenticate <operation/api.controllers.security_controller.login_user>` and send it with each request.

-  Print the password of the ``wazuh`` user. Run the following command as root on the Wazuh manager:

   .. code-block:: console

      # sed -n 's/^WAZUH_MANAGER_API_PASSWORD=//p' /etc/wazuh-manager/export/credentials.env

The installation generates a password for each of the ``wazuh`` and ``wazuh-internal-client`` Wazuh manager API users. It stores them in ``/etc/wazuh-manager/export/credentials.env`` as ``WAZUH_MANAGER_API_PASSWORD`` and ``WAZUH_MANAGER_WUI_PASSWORD``. Only root can read this file. In a distributed deployment, the same values are in ``wazuh-install-files/credentials.env`` inside the ``wazuh-install-files.tar`` file. The Wazuh dashboard uses ``wazuh-internal-client``, so use ``wazuh`` for your own requests.

The file holds the passwords set at installation. If you changed the ``wazuh`` password later or can't retrieve it, see :ref:`Change the password for a Wazuh manager API user <change_password_api_user>`.

#. Run the following command to authenticate with the Wazuh manager API and store the returned JWT in the ``TOKEN`` variable, replacing ``<WAZUH_API_USER>`` with ``wazuh`` and ``<WAZUH_API_PASSWORD>`` with the password from the previous step.

   .. code-block:: console

      # TOKEN=$(curl -s -u <WAZUH_API_USER>:<WAZUH_API_PASSWORD> -k -X POST "https://<WAZUH_MANAGER_IP_ADDRESS>:55000/security/user/authenticate?raw=true")

   .. note::

      -  The Wazuh manager certificate authority (CA) issues the Wazuh manager API certificate. Add ``-k`` to skip certificate verification, or use ``--cacert`` with a copy of ``/etc/wazuh-manager/export/ca.pem`` to verify the certificate. We recommend the ``raw=true`` query parameter when you authenticate with cURL. It returns the token in plain text, which simplifies handling long JWTs.

#. Verify that the token has been generated:

   .. code-block:: console

      # echo $TOKEN

   The command output looks similar to this:

   .. code-block:: none
      :class: output

      eyJhXXXXXXX5cCJ9.eyJpc3MXXXXXXXXXXXXXXXXXXXXG7arhdQnnqOa5VUyryDQ0

   If the authentication fails, the output either displays an error message or remains blank. In such cases, double-check your user credentials and make sure you have network connectivity to the Wazuh manager API.

   After you authenticate, you can access any API endpoint using the following structure. Replace ``<METHOD>`` with the desired method and ``<ENDPOINT>`` with the string corresponding to the endpoint you wish to access. If you are not using an environment variable, replace ``$TOKEN`` with the obtained JWT.

   .. code-block:: console

      # curl -k -X <METHOD> "https://<WAZUH_MANAGER_IP_ADDRESS>:55000/<ENDPOINT>" -H "Authorization: Bearer $TOKEN"

#. Send an API request to return basic API info about the Wazuh manager:

   .. code-block:: console

      # curl -k -s -X GET "https://<WAZUH_MANAGER_IP_ADDRESS>:55000/?pretty=true" -H "Authorization: Bearer $TOKEN"

   Replace ``<WAZUH_MANAGER_IP_ADDRESS>`` with the IP address of your Wazuh manager.

   The command output looks similar to this:

   .. code-block:: json
      :class: output

      {
         "data": {
            "title": "Wazuh API REST",
            "api_version": "5.0.0",
            "revision": "rc3",
            "license_name": "GPL 2.0",
            "license_url": "https://github.com/wazuh/wazuh/blob/v5.0.0-rc3/LICENSE",
            "hostname": "ip-10-42-1-79",
            "timestamp": "2026-09-23T07:30:59Z"
         },
         "error": 0
      }

To end a session, send :api-ref:`DELETE /security/user/authenticate <operation/api.controllers.security_controller.logout_user>` with the token. The request invalidates every token of the current user. For a token from :api-ref:`POST /security/user/authenticate/run_as <operation/api.controllers.security_controller.run_as_login>`, the request invalidates only the tokens granted for the same authorization context.

A token expires after 900 seconds by default. Request a new token when it expires. To change the lifetime, use :api-ref:`PUT /security/config <operation/api.controllers.security_controller.put_security_config>`. This change revokes all existing tokens. To learn how the Wazuh manager API blocks repeated failed logins, see :ref:`Limit login attempts <api_securing_api_limit_login_attempts>`.

Authenticate the Wazuh manager API with scripts
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

To authenticate from a script, see the Python and PowerShell examples in :doc:`Practical examples of Wazuh manager API usage </user-manual/api/api-examples>`. Each script obtains a JWT and uses it to send a request.
