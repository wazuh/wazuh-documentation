.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
  :description: Learn about the agent configuration section of ossec.conf, the Wazuh 5.0 equivalent of client, which configures the agent's connection to the manager and enrollment settings.

.. _reference_ossec_agent:

agent
=====

.. topic:: XML section name

   .. code-block:: xml

      <agent>
      </agent>

The ``<agent>`` section is the Wazuh 5.0 equivalent of ``<client>``. It configures the agent's connection to the manager and enrollment settings.

Options
-------

- `manager`_
- `ssl`_
- `config-profile`_
- `notify_time`_
- `auto_restart`_
- `disable-active-response`_
- `stats_report`_
- `config_report`_
- `enrollment`_
- `batch`_

manager
^^^^^^^

Manager connection configuration block.

endpoint
~~~~~~~~

The complete connection target: the Wazuh manager's address, optionally a port, and optionally a URL path prefix. This replaces the separate ``address`` and ``port`` tags.

+--------------------+-------------------------------------------------------------------------------------------------+
| **Required**       | Yes (host is the only mandatory part)                                                           |
+--------------------+-------------------------------------------------------------------------------------------------+
| **Allowed values** | [ "``https://``" ] host [ ":" port ] [ "/" [ prefix ] ] - host is an IPv4 address, hostname, or |
|                    | bracketed IPv6 literal. Port defaults to 1517. Without a slash, the prefix is                   |
|                    | ``wazuh-manager``, which matches the default ``<global_prefix>`` of the Wazuh manager. A        |
|                    | trailing slash with nothing after it means no prefix, for a Wazuh manager whose                 |
|                    | ``<global_prefix>`` is /.                                                                       |
+--------------------+-------------------------------------------------------------------------------------------------+
| **Example**        | ``192.168.1.100``, ``manager.example.com:8443/gateway``, ``[2001:db8::1]:1517``                 |
+--------------------+-------------------------------------------------------------------------------------------------+

address / port (deprecated)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Replaced by ``endpoint``. A Wazuh agent upgraded from 4.x still reads ``address`` and ``port``, and logs the equivalent ``<endpoint>`` line. When ``endpoint`` is also set, the agent uses ``endpoint`` and logs a warning.

protocol / max_retries / retry_interval (deprecated, ignored)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

These options have no effect. The Wazuh agent always connects over HTTPS.

ssl
^^^

TLS configuration for the agent's HTTPS connection to the manager.

Sub options

+-----------------------------+-----------------------------------------------------------------------+-----------------------------------------------------------------+----------------------------------------------------------------------+
| Option                      | Description                                                           | Default                                                         | Allowed values                                                       |
+=============================+=======================================================================+=================================================================+======================================================================+
| ``certificate``             | Optional client (mTLS) certificate the agent presents to the manager. | None                                                            | Path to a PEM-encoded certificate file, readable by the agent        |
|                             | Must be set together with ``key`` - setting only one of the two is    |                                                                 |                                                                      |
|                             | rejected.                                                             |                                                                 |                                                                      |
+-----------------------------+-----------------------------------------------------------------------+-----------------------------------------------------------------+----------------------------------------------------------------------+
| ``key``                     | Private key matching ``certificate``. Must be set together with       | None                                                            | Path to a PEM-encoded private key file, readable by the agent        |
|                             | ``certificate``.                                                      |                                                                 |                                                                      |
+-----------------------------+-----------------------------------------------------------------------+-----------------------------------------------------------------+----------------------------------------------------------------------+
| ``certificate_authorities`` | CA bundle that the Wazuh agent uses to verify the Wazuh manager       | None                                                            | Path to a PEM-encoded CA bundle file, readable by the agent          |
|                             | certificate. Optional: without it, the agent uses its trust anchor,   |                                                                 |                                                                      |
|                             | ``etc/certs/root-ca.pem``. Set it when the agent has no trust anchor. |                                                                 |                                                                      |
|                             | Otherwise, the agent doesn't connect to the Wazuh manager. Don't set  |                                                                 |                                                                      |
|                             | it with ``verification_mode`` ``system``. With ``none``, the agent    |                                                                 |                                                                      |
|                             | ignores it.                                                           |                                                                 |                                                                      |
|                             |                                                                       |                                                                 |                                                                      |
+-----------------------------+-----------------------------------------------------------------------+-----------------------------------------------------------------+----------------------------------------------------------------------+
| ``verification_mode``       | How strictly the agent verifies the manager's TLS certificate.        | Depends on the trust material available: ``certificate`` when   | none: no verification, for testing only. certificate: verify the     |
|                             |                                                                       | ``certificate_authorities`` is set; otherwise ``full`` when the | ``certificate`` against the CA, without a host name check. full:     |
|                             |                                                                       | enrollment CA file ``etc/certs/root-ca.pem`` exists; otherwise  | verify the certificate and the host name. system: verify against the |
|                             |                                                                       | ``none``.                                                       | operating system trust store instead of certificate_authorities. The |
|                             |                                                                       |                                                                 | agent rejects any other value when it reads the configuration.       |
+-----------------------------+-----------------------------------------------------------------------+-----------------------------------------------------------------+----------------------------------------------------------------------+
| ``ciphers``                 | TLS 1.3 ciphersuite list to offer during the handshake.               | None (libcurl/OpenSSL TLS 1.3 default)                          | Colon-separated list of TLS 1.3 ciphersuite names, e.g.              |
|                             |                                                                       |                                                                 | ``TLS_AES_256_GCM_SHA384:TLS_CHACHA20_POLY1305_SHA256``              |
+-----------------------------+-----------------------------------------------------------------------+-----------------------------------------------------------------+----------------------------------------------------------------------+

.. note::
   When ``<ssl>`` names no CA, the agent verifies the Wazuh manager against its trust anchor, the file ``etc/certs/root-ca.pem`` (``certs\root-ca.pem`` on Windows). This file is the Wazuh manager's own CA. The enrollment-token bootstrap, a WPK upgrade from Wazuh 4.x, or an operator writes it, and the agent replaces it when the Wazuh manager publishes a newer CA bundle. An agent whose ``<certificate_authorities>`` names another file, or whose ``<verification_mode>`` is ``none`` or ``system``, doesn't get these updates.

config-profile
^^^^^^^^^^^^^^^

Specifies the ``agent.conf`` profile(s) to be used by the agent.

+--------------------+----------------------------------------------------------------------+
| **Default value**  | n/a                                                                  |
+--------------------+----------------------------------------------------------------------+
| **Allowed values** | Multiple profiles can be included, separated by a comma and a space. |
+--------------------+----------------------------------------------------------------------+

notify_time
^^^^^^^^^^^^

Specifies the interval, in seconds, between agent keepalive messages sent to the Wazuh manager. Lower values propagate centrally distributed configuration updates more quickly but increase the load on the Wazuh manager when many agents are connected.

+--------------------+--------------------------------------------------+
| **Default value**  | 10                                               |
+--------------------+--------------------------------------------------+
| **Allowed values** | 0 or a positive number (seconds). 0 uses the     |
|                    | default value.                                   |
+--------------------+--------------------------------------------------+

.. note::
   Set this value lower than the :ref:`agents_disconnection_time <reference_manager_agents_disconnection_time>` option of the Wazuh manager, 15 minutes by default. This ensures that the agent sends a keepalive before the manager marks it as disconnected.

auto_restart
^^^^^^^^^^^^^

Reloads the Wazuh agent when the Wazuh manager provides a changed shared configuration, ``agent.conf`` and the group files, or changed module limits. On Linux and macOS, the reload restarts every daemon except ``wazuh-agentd``. On Windows, it restarts the whole service. With ``no``, the Wazuh agent stores the changed configuration, applies it at the next restart, and logs ``Agent must restart to apply the new shared configuration; auto_restart is disabled.`` A newly enrolled Wazuh agent reloads once to apply its group configuration, whatever this option says.

+----------------------+-----------+
| **Default value**    | yes       |
+----------------------+-----------+
| **Allowed values**   | yes, no   |
+----------------------+-----------+

disable-active-response
^^^^^^^^^^^^^^^^^^^^^^^^^

Deprecated. Linux and macOS agents ignore this option. On Windows agents, ``yes`` drops every active response that the Wazuh manager sends, and active response timeouts stop expiring. Don't set it on Windows agents. To turn off active response, set ``<disabled>`` to ``yes`` in the ``<active-response>`` section.

+--------------------+---------+
| **Default value**  | no      |
+--------------------+---------+
| **Allowed values** | yes, no |
+--------------------+---------+

stats_report
^^^^^^^^^^^^

Periodically sends Wazuh agent statistics to the Wazuh manager. These statistics fill the agent's **Stats** view in the Wazuh dashboard. The option is disabled by default, so enable it to see them. Set it in the Wazuh agent's local ``ossec.conf`` and restart the agent. The agent then sends a report every interval, 60 seconds by default.

+--------------+--------------------------------+---------+--------------------------------------------------+
| Option       | Description                    | Default | Allowed values                                   |
+==============+================================+=========+==================================================+
| ``enabled``  | Enables the statistics report. | no      | yes, no                                          |
+--------------+--------------------------------+---------+--------------------------------------------------+
| ``interval`` | Time between reports.          | 60s     | Positive time value with optional suffix s, m, h |
|              |                                |         | or d. Maximum 86400s (1d).                       |
+--------------+--------------------------------+---------+--------------------------------------------------+

.. note::

   Set this option in the Wazuh agent's local ``ossec.conf`` and restart the agent. It cannot be set from a group's ``agent.conf``: there, ``<agent>`` only accepts ``<batch>``, and the Wazuh manager rejects any other option with ``Invalid element in the configuration``.

Sample configuration:

.. code-block:: xml

   <agent>
     <stats_report>
       <enabled>yes</enabled>
       <interval>60s</interval>
     </stats_report>
   </agent>

config_report
^^^^^^^^^^^^^

Periodically sends a snapshot of the Wazuh agent configuration to the Wazuh manager. Set it in the Wazuh agent's local ``ossec.conf`` and restart the agent. It cannot be set from a group's ``agent.conf``, where ``<agent>`` only accepts ``<batch>``.

+--------------+-----------------------------------+------------+--------------------------------------------------+
| Option       | Description                       | Default    | Allowed values                                   |
+==============+===================================+============+==================================================+
| ``enabled``  | Enables the configuration report. | yes        | yes, no                                          |
+--------------+-----------------------------------+------------+--------------------------------------------------+
| ``interval`` | Time between reports.             | 3600s (1h) | Positive time value with optional suffix s, m, h |
|              |                                   |            | or d. Maximum 86400s (1d).                       |
+--------------+-----------------------------------+------------+--------------------------------------------------+

Sample configuration:

.. code-block:: xml

   <agent>
     <config_report>
       <enabled>yes</enabled>
       <interval>3600s</interval>
     </config_report>
   </agent>

The report shows the value of an inline credential as ``*****``: ``access_key`` and ``secret_key`` (aws-s3), ``api_token`` (github), ``client_secret`` (office365), ``secret_value`` (ms-graph), and ``application_key`` and ``account_key`` (azure-logs). Paths to files that hold a credential, such as ``client_secret_path``, ``auth_path`` or ``credentials_file``, are reported as they are, and so are free-text options such as a ``command`` line, so don't put credentials in them. To report credentials in clear, set ``wazuh_modules.unmask_credentials=1`` in ``local_internal_options.conf``.

.. _reference_ossec_agent_enrollment:

enrollment
^^^^^^^^^^^

Agent enrollment settings (optional). Enrollment uses the Wazuh manager address in ``<manager>`` and the TLS settings in ``<ssl>``. It runs over the same HTTPS connection as the rest of the agent traffic.

Sub options

+-----------------------------+--------------------------------------------------------------+--------------------+------------------------------------------+
| Option                      | Description                                                  | Default            | Allowed values                           |
+=============================+==============================================================+====================+==========================================+
| **enabled**                 | Enable automatic agent enrollment.                           | yes                | yes, no                                  |
+-----------------------------+--------------------------------------------------------------+--------------------+------------------------------------------+
| **agent_name**              | Custom agent name for enrollment.                            | System hostname    | 2 to 128 letters, digits, dots (.),      |
|                             |                                                              |                    | dashes (-), or underscores (_), not      |
|                             |                                                              |                    | starting with a dot                      |
+-----------------------------+--------------------------------------------------------------+--------------------+------------------------------------------+
| **groups**                  | Comma-separated list of groups to assign during enrollment.  | Not set. The Wazuh | Comma-separated group names              |
|                             |                                                              | manager assigns    |                                          |
|                             |                                                              | the agent to the   |                                          |
|                             |                                                              | default group.     |                                          |
+-----------------------------+--------------------------------------------------------------+--------------------+------------------------------------------+
| **authorization_pass_path** | Path to file containing enrollment authorization password.   | ``etc/authd.pass`` | Valid file path                          |
+-----------------------------+--------------------------------------------------------------+--------------------+------------------------------------------+
| **agent_address**           | IP address to register for the agent. When it's not set, the | Not set            | Valid IPv4 or IPv6 address               |
|                             | Wazuh manager registers ``any``, or the source IP address of |                    |                                          |
|                             | the request when its ``<auth><use_source_ip>`` option is     |                    |                                          |
|                             | ``yes``. If you also set ``use_source_ip``,                  |                    |                                          |
|                             | ``agent_address`` wins and the Wazuh agent ignores           |                    |                                          |
|                             | ``use_source_ip`` with a warning.                            |                    |                                          |
+-----------------------------+--------------------------------------------------------------+--------------------+------------------------------------------+
| **delay_after_enrollment**  | Delay in seconds after successful enrollment before starting | 20                 | Positive integer (seconds) from 1 upward |
|                             | normal agent operations. The Wazuh agent skips the delay     |                    |                                          |
|                             | after an enrollment with an enrollment token.                |                    |                                          |
+-----------------------------+--------------------------------------------------------------+--------------------+------------------------------------------+
| **use_source_ip**           | Registers the agent with the source IP address of its        | no                 | yes, no                                  |
|                             | enrollment request. The Wazuh agent ignores this option,     |                    |                                          |
|                             | with a warning, when ``agent_address`` is also set.          |                    |                                          |
+-----------------------------+--------------------------------------------------------------+--------------------+------------------------------------------+

.. note::
   Wazuh 5.x agents enroll with an enrollment token, set with ``WAZUH_ENROLLMENT_TOKEN`` at installation. The enrollment password is no longer used: ``WAZUH_REGISTRATION_PASSWORD`` is accepted but ignored, a fresh installation doesn't create ``etc/authd.pass``, and the upgrade to 5.0 deletes it from the default path. A path you set in ``authorization_pass_path`` is kept.

After it enrolls, the Wazuh agent stores a re-enrollment secret in ``etc/reenroll.secret`` (``reenroll.secret`` on Windows) and uses it when its key stops working. Agents enrolled before the upgrade to 5.0 don't have this secret. The secret doesn't restore an agent that was removed from the Wazuh manager. To enroll a removed agent again, stop it, run ``wazuh-agent-auth --token-file <TOKEN_FILE> --force-enroll`` with a new enrollment token, and start it. The agent gets a new agent ID. See :doc:`wazuh-agent-auth </user-manual/reference/tools/wazuh-agent-auth>`.

Deprecated and removed options
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

The Wazuh agent ignores these options and logs an INFO message for each one: ``manager_address``, ``port``, ``interface_index``, ``ssl_cipher``, ``server_ca_path``, ``agent_certificate_path``, ``agent_key_path``, and ``auto_method``. Set the Wazuh manager address in ``<manager><endpoint>``, including the zone ID of a link-local IPv6 address, such as ``[fe80::1%eth0]:1517``. Set the TLS files in ``<ssl>``.

The ``time-reconnect``, ``ip_update_interval``, ``force_reconnect_interval``, and ``crypto_method`` options have no effect in Wazuh 5.0. The Wazuh agent accepts them so that Wazuh 4.x configurations don't fail, and logs a message for each one. The Wazuh agent also accepts these Wazuh 4.x options in ``<agent>``: ``<local_ip>`` has no effect and logs a warning. ``<server-ip>`` and ``<server-hostname>`` are deprecated: they log a warning and still add the Wazuh manager address, so use ``<manager><endpoint>`` instead. Outside ``<agent>``, a top-level ``<client_buffer>`` section from Wazuh 4.x is ignored, with an INFO message. Use ``<agent><batch>`` instead.

Sample configuration
---------------------

.. code-block:: xml

   <agent>
     <manager>
       <endpoint>192.168.1.100:1517</endpoint>
     </manager>
     <config-profile>webserver, debian8</config-profile>
     <notify_time>60</notify_time>
     <auto_restart>yes</auto_restart>
     <enrollment>
       <enabled>yes</enabled>
       <agent_name>agent</agent_name>
       <groups>Group1</groups>
       <delay_after_enrollment>20</delay_after_enrollment>
     </enrollment>
   </agent>

batch
-----

.. topic:: XML section name

   .. code-block:: xml

      <agent>
        <batch></batch>
      </agent>

The ``<batch>`` section sets how the Wazuh agent groups events before it sends them to the Wazuh manager. It goes inside ``<agent>`` and replaces the Wazuh 4.x ``<client_buffer>`` section. The Wazuh agent keeps events in memory and sends them every ``interval``, or once ``size`` bytes are queued. The buffer holds up to four times ``size``, and new events are dropped when it is full. Events are kept in memory only. It is the only ``<agent>`` option that can be set in a group's ``agent.conf``. The other ``<agent>`` options only work in the local ``ossec.conf``.

Options
^^^^^^^

+--------------+---------------------------------------------------+------------+--------------------------------------------------+
| Option       | Description                                       | Default    | Allowed values                                   |
+==============+===================================================+============+==================================================+
| ``size``     | Maximum size of a batch of events.                | 1M (1 MiB) | Size in bytes, or with a K, M, or G suffix, such |
|              |                                                   |            | as ``512K`` or ``10M``. Maximum ``1G``.          |
+--------------+---------------------------------------------------+------------+--------------------------------------------------+
| ``interval`` | Maximum time the Wazuh agent waits before sending | 10s        | Positive time value with optional suffix s, m, h |
|              | a batch.                                          |            | or d. Maximum 86400s (1d).                       |
+--------------+---------------------------------------------------+------------+--------------------------------------------------+

Sample configuration
^^^^^^^^^^^^^^^^^^^^^

.. code-block:: xml

   <agent>
     <manager>
       <endpoint>192.168.1.100</endpoint>
     </manager>
     <batch>
       <size>10M</size>
       <interval>5s</interval>
     </batch>
   </agent>
