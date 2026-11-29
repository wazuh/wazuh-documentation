.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
  :description: Learn about the remote configuration section of wazuh-manager.conf, which configures the listeners that receive events from Wazuh agents.

.. _reference_wazuh_manager_conf_remote:

remote
======

.. topic:: XML section name

   .. code-block:: xml

      <remote>
      </remote>

The ``<remote>`` section configures the Wazuh manager listeners that receive connections from Wazuh agents. Wazuh 5.0 managers accept two kinds of agent connections at once: a legacy TCP/UDP listener for Wazuh 4.x agents (``<legacy>``), and an HTTPS listener for Wazuh 5.0 agents (``<https>``). Both can be active simultaneously; ``<https>`` has no enable/disable toggle of its own; it always starts. If the certificate, the private key or the CA certificate (``ca_certificate``) that it uses is missing or can't be read, the Wazuh manager refuses to start.

Each listener needs its own port. These ports must all be different: the legacy listener port (``<legacy><port>``, when the legacy listener is enabled), the HTTPS listener port (``<https><port>``), the agent enrollment port (``<auth><port>``, unless ``<auth><disabled>`` is ``yes``), and the cluster port (``<cluster><port>``). The Wazuh manager doesn't start when two of them are the same.

Legacy listener options (``<legacy>``)
----------------------------------------

.. topic:: XML section name

   .. code-block:: xml

      <remote>
        <legacy>
        </legacy>
      </remote>

- `enabled`_
- `ca_delivery`_
- :ref:`port <reference_wazuh_manager_conf_remote_legacy_port>`
- `protocol`_
- `ipv6`_
- `local_ip`_
- `queue_size`_
- `rids_closing_time`_
- `connection_overtake_time`_

enabled
^^^^^^^^

Enables the classic TCP/UDP listener that serves 4.x agents.

+--------------------+-----------------------------------------------------------------------------------+
| **Default value**  | yes, when ``<legacy>`` is present. The absence of the whole ``<legacy>`` block is |
|                    | equivalent to ``no``                                                              |
+--------------------+-----------------------------------------------------------------------------------+
| **Allowed values** | yes, no                                                                           |
+--------------------+-----------------------------------------------------------------------------------+

.. note::
   With ``no``, remoted binds no legacy socket and only 5.x agents (served over ``<https>``) can connect. Disabling this also causes remote-upgrade task creation for agents below v5.0.0 to be rejected at creation time.

ca_delivery
^^^^^^^^^^^^

Sends the Wazuh manager CA certificate to Wazuh agents below v5.0.0 during a remote upgrade, over the WPK transfer channel, so the upgraded agent has a trust anchor. Disable it when a corporate PKI or a configuration-management tool distributes the CA certificate instead.

+----------------------+-----------+
| **Default value**    | yes       |
+----------------------+-----------+
| **Allowed values**   | yes, no   |
+----------------------+-----------+

.. _reference_wazuh_manager_conf_remote_legacy_port:

port
^^^^

Port of the legacy TCP/UDP listener, which serves Wazuh 4.x agents.

+----------------------+---------------------------+
| **Default value**    | 1514                      |
+----------------------+---------------------------+
| **Allowed values**   | Integer from 1 to 65535   |
+----------------------+---------------------------+

protocol
^^^^^^^^

Network protocol used for agent communication. Specify one protocol or a comma-separated pair to enable both protocols.

+----------------------+-------------+
| **Default value**    | tcp         |
+----------------------+-------------+
| **Allowed values**   | - tcp       |
|                      | - udp       |
|                      | - tcp,udp   |
|                      | - udp,tcp   |
+----------------------+-------------+

The order of the values does not affect the configuration.

ipv6
^^^^

Enable IPv6 support for this listener.

+----------------------+-----------+
| **Default value**    | no        |
+----------------------+-----------+
| **Allowed values**   | yes, no   |
+----------------------+-----------+

local_ip
^^^^^^^^

Local IP address to which the listener binds. Use this option on hosts with multiple network interfaces.

+--------------------+---------------------------------------------------------------------------------------------+
| **Default value**  | 0.0.0.0 (all IPv4 interfaces) when ``ipv6`` is ``no``; ``::`` (all IPv6 interfaces) when    |
|                    | ``ipv6`` is ``yes``                                                                         |
+--------------------+---------------------------------------------------------------------------------------------+
| **Allowed values** | Any valid IPv4 or IPv6 address configured on the host. IPv6 addresses are expanded to their |
|                    | full form.                                                                                  |
+--------------------+---------------------------------------------------------------------------------------------+

queue_size
^^^^^^^^^^

Maximum number of messages that the internal queue can hold while worker threads process incoming events.

+----------------------+----------------------------------------------------------------------------------------------+
| **Default value**    | 131072                                                                                       |
+----------------------+----------------------------------------------------------------------------------------------+
| **Allowed values**   | Positive integer (minimum: 1). Values above 262144 generate a startup warning about          |
|                      | potential increase in memory usage.                                                          |
+----------------------+----------------------------------------------------------------------------------------------+

rids_closing_time
^^^^^^^^^^^^^^^^^^

Time after which the Wazuh manager closes the RIDS (remote IDs) files of inactive Wazuh agents to release file descriptors. The Wazuh manager keeps one RIDS file per Wazuh agent in ``/var/wazuh-manager/queue/rids/``. The file stores the agent's message counters, which the Wazuh manager uses to detect duplicated or replayed messages.

+----------------------+----------------------------------------------------------------------------------------------+
| **Default value**    | 300 (5 minutes)                                                                              |
+----------------------+----------------------------------------------------------------------------------------------+
| **Allowed values**   | Positive time value with optional suffix - s, m, h, d, w. The value 300 without a suffix is  |
|                      | treated as seconds.                                                                          |
+----------------------+----------------------------------------------------------------------------------------------+

connection_overtake_time
^^^^^^^^^^^^^^^^^^^^^^^^^

Time, in seconds, that the Wazuh manager waits before allowing a new connection to replace an existing connection for the same Wazuh agent. Set this option to ``0`` to disable connection overtake protection.

+----------------------+--------------------------+
| **Default value**    | 60                       |
+----------------------+--------------------------+
| **Allowed values**   | Integer from 0 to 3600   |
+----------------------+--------------------------+

Agents options (``<agents>``)
--------------------------------

.. topic:: XML section name

   .. code-block:: xml

      <remote>
        <agents>
        </agents>
      </remote>

-  `allow_higher_versions`_

allow_higher_versions
^^^^^^^^^^^^^^^^^^^^^^

Controls whether agents running a newer Wazuh version than the Wazuh manager can connect. It applies to the HTTPS listener (port 1517) and to the legacy listener (port 1514).

+----------------------+-----------+
| **Default value**    | no        |
+----------------------+-----------+
| **Allowed values**   | yes, no   |
+----------------------+-----------+

.. note::
   This option controls the connection gate. There is an independent option with the same name under ``<auth><agents>`` that controls the enrollment gate, both through HTTPS ``POST /enroll`` and through the enrollment service on port 1515. Both must be set to ``yes`` for a higher-version agent to enroll and connect. If you set them differently, for example allowing connection but not enrollment, agents cannot obtain keys and therefore cannot communicate.

The ``<allow_higher_versions>`` option is nested under an ``<agents>`` sub-element:

.. code-block:: xml

   <remote>
     <agents>
       <allow_higher_versions>no</allow_higher_versions>
     </agents>
   </remote>

HTTPS listener options (``<https>``)
----------------------------------------

.. topic:: XML section name

   .. code-block:: xml

      <remote>
        <https>
        </https>
      </remote>

All options are optional. An absent ``<https>`` block, or an absent individual option, falls back to built-in defaults.

- :ref:`port <reference_wazuh_manager_conf_remote_https_port>`
- `bind_addr`_
- `global_prefix`_
- `dual_stack`_
- `certificate`_
- `key`_
- `ca`_
- `ca_certificate`_
- `verification_mode`_
- `ciphers`_
- `groups`_
- `max_body_size`_
- `enroll_rate_limit`_
- `cacerts_rate_limit`_

.. _reference_wazuh_manager_conf_remote_https_port:

port
^^^^

Port of the HTTPS listener, which serves Wazuh 5.0 agents.

+----------------------+---------------------------+
| **Default value**    | 1517                      |
+----------------------+---------------------------+
| **Allowed values**   | Integer from 1 to 65535   |
+----------------------+---------------------------+

bind_addr
^^^^^^^^^

Address the HTTPS listener binds to.

+--------------------+----------------------------------------------------------------------------------------+
| **Default value**  | 0.0.0.0 (all IPv4 interfaces). The listener is reachable from any interface unless you |
|                    | restrict it.                                                                           |
+--------------------+----------------------------------------------------------------------------------------+
| **Allowed values** | Valid IPv4 or IPv6 address                                                             |
+--------------------+----------------------------------------------------------------------------------------+

global_prefix
^^^^^^^^^^^^^

URL path prefix every HTTPS endpoint is served under (for example, with ``/wazuh-manager/`` configured, the health probe is ``GET /wazuh-manager/``). This is a URL routing path, unrelated to the ``/var/wazuh-manager`` install directory.

+--------------------+-------------------------------------+
| **Default value**  | ``/wazuh-manager/``                 |
+--------------------+-------------------------------------+
| **Allowed values** | ``/``, or ``/segment[/segment...]`` |
+--------------------+-------------------------------------+

dual_stack
^^^^^^^^^^

Whether an IPv6 ``bind_addr`` also accepts IPv4 clients on the same socket. The option applies only to an IPv6 ``bind_addr``. With an IPv4 ``bind_addr``, ``yes`` has no effect and the Wazuh manager logs a warning. ``no`` is the same as leaving the option out, and logs no warning.

+----------------------+----------------------------------------------------------------------------------------------+
| **Default value**    | no (force IPv6-only)                                                                         |
+----------------------+----------------------------------------------------------------------------------------------+
| **Allowed values**   | yes (force dual-stack on), no (force IPv6-only); any other value is rejected as a            |
|                      | configuration error                                                                          |
+----------------------+----------------------------------------------------------------------------------------------+

certificate
^^^^^^^^^^^

Path to the TLS certificate chain (PEM) presented by the server. Set it together with ``key``: setting only one of the two makes the configuration invalid.

+--------------------+--------------------------------------------------------------------------------------------+
| **Default value**  | /etc/wazuh-manager/certs/remoted.pem                                                       |
+--------------------+--------------------------------------------------------------------------------------------+
| **Allowed values** | Absolute path to a PEM-encoded certificate directly in /etc/wazuh-manager/certs, at most   |
|                    | 511 characters                                                                             |
+--------------------+--------------------------------------------------------------------------------------------+

key
^^^

Path to the TLS private key (PEM) matching ``certificate``. Set it together with ``certificate``.

+--------------------+--------------------------------------------------------------------------------------------+
| **Default value**  | /etc/wazuh-manager/certs/remoted-key.pem                                                   |
+--------------------+--------------------------------------------------------------------------------------------+
| **Allowed values** | Absolute path to a PEM-encoded private key directly in /etc/wazuh-manager/certs, at most   |
|                    | 511 characters                                                                             |
+--------------------+--------------------------------------------------------------------------------------------+

ca
^^

Path to a CA bundle (PEM) used to verify client (agent) certificates.

+--------------------+---------------------------------------------------------------------------------------------+
| **Default value**  | Empty (agent certificate verification disabled). If ``verification_mode`` is set explicitly |
|                    | and ``ca`` is empty, ``/etc/wazuh-manager/certs/root-ca.pem`` is used.                      |
+--------------------+---------------------------------------------------------------------------------------------+
| **Allowed values** | Path to a PEM-encoded CA bundle, absolute or relative to /var/wazuh-manager, at most 511    |
|                    | characters                                                                                  |
+--------------------+---------------------------------------------------------------------------------------------+

.. _remote_ca_certificate:

ca_certificate
^^^^^^^^^^^^^^

Path to the CA certificate that signs the HTTPS listener certificate. The Wazuh manager serves it on ``GET /cacerts``, and enrollment tokens pin it. This is not the CA used to verify agent certificates (``ca``).

+--------------------+--------------------------------------------------------------------------------------------+
| **Default value**  | /etc/wazuh-manager/certs/root-ca.pem                                                       |
+--------------------+--------------------------------------------------------------------------------------------+
| **Allowed values** | Absolute path to a PEM-encoded CA certificate directly in /etc/wazuh-manager/certs, at     |
|                    | most 511 characters                                                                        |
+--------------------+--------------------------------------------------------------------------------------------+

verification_mode
^^^^^^^^^^^^^^^^^^

Client-certificate verification strictness.

+--------------------+----------------------------------------------------------------------------------------------+
| **Default value**  | ``certificate`` when ``ca`` is set; ``none`` otherwise.                                      |
+--------------------+----------------------------------------------------------------------------------------------+
| **Allowed values** | - ``none``: the client certificate is not verified.                                          |
|                    | - ``certificate``: the client certificate chain is validated against ``ca``.                 |
|                    | - ``full``: same as ``certificate``, plus the address the peer connects from must appear as  |
|                    |   an IP entry in that certificate's Subject Alternative Name.                                |
+--------------------+----------------------------------------------------------------------------------------------+

ciphers
^^^^^^^

TLS 1.3 ciphersuite override for the HTTPS listener (``SSL_CTX_set_ciphersuites()`` naming scheme, for example ``TLS_AES_256_GCM_SHA384``). The listener requires TLS 1.3 as its minimum protocol version. Any other suite name fails the configuration validation, and the Wazuh manager doesn't start.

+--------------------+--------------------------------------------------------------------------------+
| **Default value**  | TLS_AES_256_GCM_SHA384:TLS_CHACHA20_POLY1305_SHA256:TLS_AES_128_GCM_SHA256     |
+--------------------+--------------------------------------------------------------------------------+
| **Allowed values** | Colon-separated combination of TLS_AES_128_GCM_SHA256, TLS_AES_256_GCM_SHA384, |
|                    | TLS_CHACHA20_POLY1305_SHA256, TLS_AES_128_CCM_SHA256, TLS_AES_128_CCM_8_SHA256 |
+--------------------+--------------------------------------------------------------------------------+

groups
^^^^^^

TLS 1.3 key exchange groups that the HTTPS listener offers, in order of preference (``SSL_CTX_set1_groups_list()`` naming scheme). Use it to exclude, for example, the finite-field (``ffdhe*``) or the hybrid post-quantum (``*MLKEM*``) groups. A name that is not in the allowed values fails the configuration validation. A name that the TLS library can't use makes the Wazuh manager fail to start with the error ``Unable to configure the requested TLS key exchange groups '<VALUE>'``.

+--------------------+----------------------------------------------------------------------------------------------+
| **Default value**  | Not set: the groups of the TLS library (OpenSSL), or the groups that its configuration file  |
|                    | sets.                                                                                        |
+--------------------+----------------------------------------------------------------------------------------------+
| **Allowed values** | Colon-separated combination of X25519, X448, P-256, P-384, P-521, secp256r1, secp384r1,      |
|                    | secp521r1, ffdhe2048, ffdhe3072, ffdhe4096, ffdhe6144, ffdhe8192, brainpoolP256r1tls13,      |
|                    | brainpoolP384r1tls13, brainpoolP512r1tls13, X25519MLKEM768, SecP256r1MLKEM768,               |
|                    | SecP384r1MLKEM1024, MLKEM512, MLKEM768, MLKEM1024, spelled as shown. At most 255 characters. |
|                    | The OpenSSL list syntax (``DEFAULT``, ``?``, ``-``, ``/``) is not accepted.                  |
+--------------------+----------------------------------------------------------------------------------------------+

.. note::
   The configuration file of the TLS library is the file that the ``OPENSSL_CONF`` environment variable names in the service environment, for example through a systemd drop-in with ``Environment=OPENSSL_CONF=<PATH>``. The Wazuh manager reads it as root when ``wazuh-manager-remoted`` starts. A ``Groups`` line under ``system_default`` in that file applies to this listener, as it does to the Wazuh manager API. An explicit ``groups`` value overrides it.

Example:

.. code-block:: xml

   <remote>
     <https>
       <groups>X25519:P-256:P-384:P-521</groups>
     </https>
   </remote>

max_body_size
^^^^^^^^^^^^^

Maximum accepted HTTP request body size.

+--------------------+-----------------------------------------------------------------------------------------+
| **Default value**  | 10M (10 MiB)                                                                            |
+--------------------+-----------------------------------------------------------------------------------------+
| **Allowed values** | Size with an optional unit suffix: B, K, M or G (case-insensitive). A bare number is in |
|                    | bytes. From 1 byte to ``1G`` (1073741824 bytes).                                        |
+--------------------+-----------------------------------------------------------------------------------------+

enroll_rate_limit
^^^^^^^^^^^^^^^^^

Maximum sustained number of ``POST /enroll`` requests per second that the Wazuh manager forwards to ``wazuh-manager-authd``. The limit uses two buckets with this rate: one for enrollments whose password or enrollment token was verified, and one for everything else, such as re-enrollments and enrollments without a credential. A request is charged only after it passes the credential check. The limit applies to the manager as a whole, not per agent. Requests above the limit receive HTTP 429. Short bursts of up to twice the value are absorbed. Set it to ``0`` to disable the limit.

+--------------------+--------------------------+
| **Default value**  | 100                      |
+--------------------+--------------------------+
| **Allowed values** | Integer from 0 to 100000 |
+--------------------+--------------------------+

cacerts_rate_limit
^^^^^^^^^^^^^^^^^^

Maximum sustained number of ``GET /cacerts`` requests per second that the Wazuh manager serves. The limit applies to the manager as a whole, not per agent. Requests above the limit receive HTTP 429. Short bursts of up to twice the value are absorbed. Set it to ``0`` to disable the limit.

+--------------------+--------------------------+
| **Default value**  | 50                       |
+--------------------+--------------------------+
| **Allowed values** | Integer from 0 to 100000 |
+--------------------+--------------------------+

Sample configuration
---------------------

.. code-block:: xml

   <remote>
     <https>
       <port>1517</port>
       <bind_addr>0.0.0.0</bind_addr>
       <global_prefix>/wazuh-manager/</global_prefix>
       <certificate>/etc/wazuh-manager/certs/remoted.pem</certificate>
       <key>/etc/wazuh-manager/certs/remoted-key.pem</key>
     </https>
     <legacy>
       <enabled>yes</enabled>
       <port>1514</port>
       <protocol>tcp</protocol>
       <local_ip>0.0.0.0</local_ip>
       <queue_size>131072</queue_size>
     </legacy>
     <agents>
       <allow_higher_versions>no</allow_higher_versions>
     </agents>
   </remote>
