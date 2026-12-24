.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: Learn about the Wazuh server API configuration in this section of the documentation.

Configuration
=============

This section covers how to configure and secure the Wazuh server API. Proper configuration and hardening are essential for production environments to prevent unauthorized access and ensure reliable operation.

.. _api_configuration_file:

Wazuh server API configuration file
-----------------------------------

The Wazuh server API configuration file is located at ``/var/ossec/api/configuration/api.yaml`` on the Wazuh server. By default, most settings are commented out. To apply a different configuration, uncomment and edit the desired line.

Below are some of the available settings for the ``/var/ossec/api/configuration/api.yaml`` configuration file. For more information on each of the settings, check the :ref:`configuration options <api_configuration_options>`:

.. code-block:: yaml

   host: ['0.0.0.0', '::']
   port: 55000

   drop_privileges: yes
   experimental_features: no
   max_upload_size: 10485760
   authentication_pool_size: 2

   intervals:
      request_timeout: 10

   https:
      enabled: yes
      key: "server.key"
      cert: "server.crt"
      use_ca: False
      ca: "ca.crt"
      ssl_protocol: "auto"
      ssl_ciphers: ""

   logs:
      level: "info"
      format: "plain"
      max_size:
       enabled: false

   cors:
      enabled: no
      source_route: "*"
      expose_headers: "*"
      allow_headers: "*"
      allow_credentials: no

   access:
      max_login_attempts: 50
      block_time: 300
      max_request_per_minute: 300

   upload_configuration:
      remote_commands:
         localfile:
            allow: yes
            exceptions: []
         wodle_command:
            allow: yes
            exceptions: []
      limits:
         eps:
            allow: yes
      agents:
         allow_higher_versions:
            allow: yes
      indexer:
         allow: yes
      integrations:
         virustotal:
            public_key:
               allow: yes
               minimum_quota: 240

.. note::

   When running a Wazuh server cluster, the master node does not automatically send its local Wazuh server API configuration file to the worker nodes. Each node maintains its own Wazuh server API configuration. Therefore, if any changes are made to the configuration file on the master node, you must manually update the configuration on each worker node to ensure consistency. Ensure that the IP address and port are not overwritten in the local configuration of each worker.

Make sure to restart the Wazuh server API using the Wazuh manager service after editing the configuration file:

  .. include:: /_templates/common/restart_manager.rst

.. _api_configuration_options:

API configuration options
^^^^^^^^^^^^^^^^^^^^^^^^^

host
^^^^

+-------------------------------------------+---------------------+------------------------------------------------------------------------------------------+
| Allowed values                            | Default value       | Description                                                                              |
+===========================================+=====================+==========================================================================================+
| A list of valid IP addresses or hostnames | ['0.0.0.0', '::']   | IP addresses or hostnames of the Wazuh manager where the Wazuh server API is running.    |
+-------------------------------------------+---------------------+------------------------------------------------------------------------------------------+

port
^^^^

+-------------------------------+---------------+----------------------------------------------+
| Allowed values                | Default value | Description                                  |
+===============================+===============+==============================================+
| Any value between 1 and 65535 | 55000         | Port where the Wazuh server API will listen. |
+-------------------------------+---------------+----------------------------------------------+

use_only_authd
~~~~~~~~~~~~~~

.. deprecated:: 4.3.0

+----------------------+---------------+--------------------------------------------------------------------+
| Allowed values       | Default value | Description                                                        |
+======================+===============+====================================================================+
| yes, true, no, false | false         | Force the use of wazuh-authd when registering and removing agents. |
+----------------------+---------------+--------------------------------------------------------------------+

drop_privileges
~~~~~~~~~~~~~~~

+----------------------+---------------+----------------------------------------------+
| Allowed values       | Default value | Description                                  |
+======================+===============+==============================================+
| yes, true, no, false | true          | Run wazuh-api process as the ``wazuh`` user. |
+----------------------+---------------+----------------------------------------------+

experimental_features
~~~~~~~~~~~~~~~~~~~~~

+----------------------+---------------+-----------------------------------+
| Allowed values       | Default value | Description                       |
+======================+===============+===================================+
| yes, true, no, false | false         | Enable features under development |
+----------------------+---------------+-----------------------------------+

max_upload_size
~~~~~~~~~~~~~~~

+----------------------+---------------+------------------------------------------------------------------------------+
| Allowed values       | Default value | Description                                                                  |
+======================+===============+==============================================================================+
| Any positive integer | 10485760      | Set the maximum body size that the API can accept, in bytes (0 -> limitless) |
+----------------------+---------------+------------------------------------------------------------------------------+

authentication_pool_size
^^^^^^^^^^^^^^^^^^^^^^^^

.. versionadded:: 4.11.2

+------------------------------+---------------+------------------------------------------------------------------------------+
| Allowed values               | Default value | Description                                                                  |
+==============================+===============+==============================================================================+
| Any integer between 1 and 50 | 2             | Number of processes dedicated to processing authentication requests.         |
+------------------------------+---------------+------------------------------------------------------------------------------+

intervals
~~~~~~~~~

+-----------------+----------------------+---------------+-----------------------------------------------------------------+
| Sub-fields      | Allowed values       | Default value | Description                                                     |
+=================+======================+===============+=================================================================+
| request_timeout | Any positive integer | 10            | Set the maximum response time (in seconds) for each API request |
+-----------------+----------------------+---------------+-----------------------------------------------------------------+

https
~~~~~

+--------------+------------------------------------+----------------------------------+------------------------------------------------------------------------------------------------------------+
| Sub-fields   | Allowed values                     | Default value                    | Description                                                                                                |
+==============+====================================+==================================+============================================================================================================+
| enabled      | yes, true, no, false               | true                             | Enable or disable SSL (https) in the Wazuh server API.                                                     |
+--------------+------------------------------------+----------------------------------+------------------------------------------------------------------------------------------------------------+
| key          | Any text string                    | server.key                       | Name of the private key. Stored in ``/var/ossec/api/configuration/ssl``.                                   |
+--------------+------------------------------------+----------------------------------+------------------------------------------------------------------------------------------------------------+
| cert         | Any text string                    | server.crt                       | Name of the certificate. Stored in ``/var/ossec/api/configuration/ssl``.                                   |
+--------------+------------------------------------+----------------------------------+------------------------------------------------------------------------------------------------------------+
| use_ca       | yes, true, no, false               | false                            | Whether to use a certificate from a Certificate Authority or not.                                          |
+--------------+------------------------------------+----------------------------------+------------------------------------------------------------------------------------------------------------+
| ca           | Any text string                    | ca.crt                           | Name of the certificate of the Certificate Authority (CA). Stored in ``/var/ossec/api/configuration/ssl``. |
+--------------+------------------------------------+----------------------------------+------------------------------------------------------------------------------------------------------------+
| ssl_protocol | TLS, TLSv1, TLSv1.1, TLSv1.2, auto |                                  |                                                                                                            |
|              |                                    |                                  |                                                                                                            |
|              |                                    | auto                             | SSL protocol to allow. Its value is not case sensitive.                                                    |
+--------------+------------------------------------+----------------------------------+------------------------------------------------------------------------------------------------------------+
| ssl_ciphers  | Any text string                    | None                             | SSL ciphers to allow. Its value is not case sensitive.                                                     |
+--------------+------------------------------------+----------------------------------+------------------------------------------------------------------------------------------------------------+

logs
~~~~

+---------------------------+----------------------------------------------------------------------------------------+---------------+--------------------------------------------------------+
| Sub-fields                | Allowed values                                                                         | Default value | Description                                            |
+===========================+========================================================================================+===============+========================================================+
| level                     | disabled, info, warning, error, debug, debug2 (each level includes the previous level) | info          | Set the verbosity level of the Wazuh server API logs.  |
+---------------------------+----------------------------------------------------------------------------------------+---------------+--------------------------------------------------------+
| path                      | Any text string.                                                                       | logs/api.log  | .. deprecated:: 4.3.0                                  |
|                           |                                                                                        |               |                                                        |
|                           |                                                                                        |               | Path where the Wazuh server API logs will be saved.    |
+---------------------------+----------------------------------------------------------------------------------------+---------------+--------------------------------------------------------+
| format                    | plain, json or both (plain,json)                                                       | plain         |                                                        |
|                           |                                                                                        |               |                                                        |
|                           |                                                                                        |               | Set the format of the Wazuh server API logs.           |
+---------------------------+----------------------------------------------------------------------------------------+---------------+--------------------------------------------------------+

max_size
~~~~~~~~

+------------+-----------------------------------------------+---------------+----------------------------------------------------------------------------------------------------------------------------+
| Sub-fields | Allowed values                                | Default value | Description                                                                                                                |
+============+===============================================+===============+============================================================================================================================+
| enabled    | yes, true, no, false                          | false         | Toggle between time-based and size-based Wazuh API log rotation.                                                           |
|            |                                               |               | Enabling this option disables time-based rotation, enabling rotation based on file size instead.                           |
+------------+-----------------------------------------------+---------------+----------------------------------------------------------------------------------------------------------------------------+
| size       | Any positive number followed by a valid unit. | 1M            | Set the maximum file size to not trigger size-based log rotation. Lower than 1 M values are considered as 1 M.             |
|            | K/k for kilobytes, M/m for megabytes.         |               |                                                                                                                            |
+------------+-----------------------------------------------+---------------+----------------------------------------------------------------------------------------------------------------------------+


cors
~~~~

+-------------------+----------------------+---------------+-----------------------------------------------------------------------------------------------+
| Sub-fields        | Allowed values       | Default value | Description                                                                                   |
+===================+======================+===============+===============================================================================================+
| enabled           | yes, true, no, false | false         | Enable or disable the use of CORS in the Wazuh server API.                                    |
+-------------------+----------------------+---------------+-----------------------------------------------------------------------------------------------+
| source_route      | Any text string      | ``*``         | Sources for which the resources will be available. For example ``http://client.example.org``. |
+-------------------+----------------------+---------------+-----------------------------------------------------------------------------------------------+
| expose_headers    | Any text string      | ``*``         | Which headers can be exposed as part of the response.                                         |
+-------------------+----------------------+---------------+-----------------------------------------------------------------------------------------------+
| allow_headers     | Any text string      | ``*``         | Which HTTP headers can be used during the actual request.                                     |
+-------------------+----------------------+---------------+-----------------------------------------------------------------------------------------------+
| allow_credentials | yes, true, no, false | false         | Tell browsers whether to expose the response to frontend JavaScript or not.                   |
+-------------------+----------------------+---------------+-----------------------------------------------------------------------------------------------+

.. _api_configuration_access:

access
~~~~~~
+------------------------+----------------------+---------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| Sub-fields             | Allowed values       | Default value | Description                                                                                                                                                                                                                                                                                                                                                                                   |
+========================+======================+===============+===============================================================================================================================================================================================================================================================================================================================================================================================+
| max_login_attempts     | Any positive integer | 50            | Set a maximum number of failed login attempts during a specified ``block_time`` number of seconds.                                                                                                                                                                                                                                                                                            |
+------------------------+----------------------+---------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| block_time             | Any positive integer | 300           | Established period of time (in seconds) to attempt login requests. If the established number of requests (``max_login_attempts``) is exceeded within this time limit, the IP address is blocked until the end of the block time period.                                                                                                                                                       |
+------------------------+----------------------+---------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| max_request_per_minute | Any positive integer | 300           | The maximum number of requests allowed per minute. It applies to all Wazuh server API endpoints except for authentication requests. Reaching this limit in less than a minute blocks all incoming requests from any user for the remaining time. A value of ``0`` disables this feature. For ``POST /events`` requests, the effective value is ``30`` for values greater than 30.             |
+------------------------+----------------------+---------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+

upload_configuration
^^^^^^^^^^^^^^^^^^^^

remote_commands (localfile and wodle "command")
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

+------------+----------------------+---------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| Sub-fields | Allowed values       | Default value | Description                                                                                                                                                                                                                                                                                                                                 |
+============+======================+===============+=============================================================================================================================================================================================================================================================================================================================================+
| allow      | yes, true, no, false | true          | Allow uploading configurations with remote commands through the Wazuh server API. Setting this option to ``false`` prevents uploading ``ossec.conf`` files that contain the :ref:`wodle "command" option <wodle_command>` or the ``<command>`` option inside the :ref:`localfile <reference_ossec_localfile>` tag.                          |
+------------+----------------------+---------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| exceptions | command list         | [ ]           | Set a list of commands allowed to be uploaded through the API. These exceptions can always be uploaded regardless of the ``allow`` configuration.                                                                                                                                                                                           |
+------------+----------------------+---------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+

limits
~~~~~~

.. rubric:: eps
   :class: h5

+------------+----------------------+---------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| Sub-fields | Allowed values       | Default value | Description                                                                                                                                                                                                                                                                                                                                 |
+============+======================+===============+=============================================================================================================================================================================================================================================================================================================================================+
| allow      | yes, true, no, false | true          | Allow uploading configurations with modified EPS limits through the Wazuh server API. Setting this option to ``false`` prevents uploading ``ossec.conf`` files if the ``<limits><eps>`` section inside the :ref:`global <reference_ossec_global>` tag has changed.                                                                          |
+------------+----------------------+---------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+

agents
~~~~~~

.. rubric:: allow_higher_versions
   :class: h5

+------------+----------------------+---------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| Sub-fields | Allowed values       | Default value | Description                                                                                                                                                                                                                                                                                                                                        |
+============+======================+===============+====================================================================================================================================================================================================================================================================================================================================================+
| allow      | yes, true, no, false | true          | Allow uploading configurations that accept higher agent versions through the Wazuh server API. Setting this option to ``false`` prevents uploading ``ossec.conf`` files that contain the ``<allow_higher_versions>`` section with the ``yes`` value inside the :ref:`auth <reference_ossec_auth>` or :ref:`remote <reference_ossec_remote>` tags.  |
+------------+----------------------+---------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+

.. rubric:: indexer
   :class: h5

+------------+----------------------+---------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| Sub-fields | Allowed values       | Default value | Description                                                                                                                                                                                                                                                                                                                                 |
+============+======================+===============+=============================================================================================================================================================================================================================================================================================================================================+
| allow      | yes, true, no, false | true          | Allows uploading an updated :doc:`indexer configuration </user-manual/reference/ossec-conf/indexer>` section through the Wazuh server API. Setting this option to ``false`` prevents updating the indexer configuration when uploading ``ossec.conf``.                                                                                      |
+------------+----------------------+---------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+

.. rubric:: integrations
   :class: h5

.. rubric:: virustotal (public_key)
   :class: h6

+-----------------+----------------------+---------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| Sub-fields      | Allowed values       | Default value | Description                                                                                                                                                                                                                                                                                                                                 |
+=================+======================+===============+=============================================================================================================================================================================================================================================================================================================================================+
| allow           | yes, true, no, false | true          | Allows uploading an updated :doc:`Virus Total integration configuration section </user-manual/reference/ossec-conf/integration>` using a public API key through the Wazuh server API. Setting this option to ``false`` prevents updating the integrations Virus Total configuration when uploading ``ossec.conf``.                          |
+-----------------+----------------------+---------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| minimum_quota   | Any positive integer | 240           | Minimum quota value for Virus Total public API key.                                                                                                                                                                                                                                                                                         |
+-----------------+----------------------+---------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+

Wazuh server API security configuration
---------------------------------------

Security-related settings such as token expiration ``auth_token_exp_timeout``, and RBAC behavior ``rbac_mode`` are managed exclusively through the Wazuh server API endpoints:

-  :api-ref:`GET /security/config <operation/api.controllers.security_controller.get_security_config>` - View current security configuration
-  :api-ref:`PUT /security/config <operation/api.controllers.security_controller.put_security_config>` - Update security settings
-  :api-ref:`DELETE /security/config <operation/api.controllers.security_controller.delete_security_config>` - Reset to default values

The ``auth_token_exp_timeout`` defines the duration in seconds before an authentication token expires and requires renewal. The ``rbac_mode`` determines the overall behavior of the Role-Based Access Control system, which can be configured to either broadly permit or restrict access to resources and endpoints based on user roles and permissions. Refer to the :doc:`Role-Based Access Control <rbac/index>` documentation for more details. The configuration is applied to every Wazuh server API in a cluster if applicable.

For more information on each of the settings, please check the :ref:`security configuration options <api_security_configuration_options>`.

Example security configuration settings
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Use the following API endpoints (requires administrator privileges and a valid JWT token).

All examples assume you have ``$TOKEN`` set from :ref:`authentication steps <api_log_in>`.

**View current settings (GET /security/config)**

.. code-block:: console

   # curl -k -X GET "https://<WAZUH_MANAGER_IP>:55000/security/config?pretty=true" \
        -H "Authorization: Bearer $TOKEN"

.. code-block:: json
   :class: output

   {
     "data": {
       "auth_token_exp_timeout": 900,
       "rbac_mode": "white"
     },
     "error": 0
   }

**Update settings (PUT /security/config)**

-  For ``auth_token_exp_timeout``: Set the token expiration time in seconds (for example, 1800 for 30 minutes).
-  For ``rbac_mode``: Choose ``white`` (allow only permitted resources – more secure) or ``black`` (deny only restricted resources).

The ``PUT /security/config`` request replaces the whole security configuration. Any setting left out of the request body goes back to its default value, so include both settings in every request.

**Example: Update token expiration to 30 minutes**

.. code-block:: console

   # curl -k -X PUT "https://<WAZUH_MANAGER_IP>:55000/security/config" \
        -H "Authorization: Bearer $TOKEN" \
        -H "Content-Type: application/json" \
        -d '{"auth_token_exp_timeout": 1800, "rbac_mode": "white"}'

**Example: Change RBAC mode to black**

.. code-block:: console

   # curl -k -X PUT "https://<WAZUH_MANAGER_IP>:55000/security/config" \
        -H "Authorization: Bearer $TOKEN" \
        -H "Content-Type: application/json" \
        -d '{"auth_token_exp_timeout": 900, "rbac_mode": "black"}'

**Reset to defaults (DELETE /security/config)**

This resets both settings back to defaults (``auth_token_exp_timeout``: ``900``, ``rbac_mode``: ``white``).

.. code-block:: console

   # curl -k -X DELETE "https://<WAZUH_MANAGER_IP>:55000/security/config?pretty=true" \
        -H "Authorization: Bearer $TOKEN"

.. warning::

   For security reasons, changing the security configuration revokes all JWTs. You will need to log in and obtain a new token after the change.

.. _api_security_configuration_options:

Security configuration options
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

auth_token_exp_timeout
~~~~~~~~~~~~~~~~~~~~~~
+-----------------------+---------------+---------------------------------------------------------+
| Allowed values        | Default value | Description                                             |
+=======================+===============+=========================================================+
| Any positive integer  | 900           | Set how many seconds it takes for JWT tokens to expire. |
+-----------------------+---------------+---------------------------------------------------------+

rbac_mode
~~~~~~~~~
+----------------+---------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| Allowed values | Default value | Description                                                                                                                                                                                                                                                                                                                                                           |
+================+===============+=======================================================================================================================================================================================================================================================================================================================================================================+
| black,white    | white         | Set the behavior of RBAC. By default, everything is allowed in black mode while everything is denied in white mode. Choose the rbac_mode that better suits the desired RBAC infrastructure. In black mode it is very easy to deny a few specific action-resources pairs with just some policies while white mode is more secure and requires building from scratch.   |
+----------------+---------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+

Configuration endpoints
-----------------------

The Wazuh server API has several endpoints that allow querying its current configuration. To modify the general API configuration, edit the ``/var/ossec/api/configuration/api.yaml`` file as detailed in the :ref:`Wazuh server API configuration file <api_configuration_file>` section.

Get configuration
^^^^^^^^^^^^^^^^^

-  :api-ref:`GET /manager/api/config <operation/api.controllers.manager_controller.get_api_config>`: Get the complete local Wazuh server API configuration.
-  :api-ref:`GET /cluster/api/config <operation/api.controllers.cluster_controller.get_api_config>`: Get the complete Wazuh server API configuration of all (or a list) of the cluster nodes.
-  :api-ref:`GET /security/config <operation/api.controllers.security_controller.get_security_config>`: Get the current security configuration.

Modify configuration
^^^^^^^^^^^^^^^^^^^^

-  :api-ref:`PUT /security/config <operation/api.controllers.security_controller.put_security_config>`: Modify the security configuration.

Restore configuration
^^^^^^^^^^^^^^^^^^^^^

-  :api-ref:`DELETE /security/config <operation/api.controllers.security_controller.delete_security_config>`: Restore the default security configuration.

SSL certificate
---------------

.. note::

   This process is done automatically when the Wazuh server API is run for the first time.

The SSL certificate ensures secure communication between the Wazuh server API and its clients. The certificate files are stored within the ``/var/ossec/api/configuration/ssl/`` directory.

Take the following steps to generate new certificates for the Wazuh server API:

#. Generate the key and certificate request (the ``openssl`` package is required):

   .. code-block:: console

      # cd /var/ossec/api/configuration/ssl
      # openssl req -newkey rsa:2048 -new -nodes -x509 -days 365 -keyout server.key -out server.crt

   By default, the key's password must be entered every time the server is run. If the key was generated by the Wazuh server API or the command above, it would not have a password.

#. (Optional) Secure the key with a password:

   .. code-block:: console

      # ssh-keygen -p -f server.key

   You will be prompted to enter and confirm the new password.
