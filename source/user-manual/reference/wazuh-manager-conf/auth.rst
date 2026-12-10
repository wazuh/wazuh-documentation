.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
  :description: Learn about the auth configuration section of wazuh-manager.conf, which configures Wazuh agent enrollment.

.. _reference_wazuh_manager_conf_auth:

auth
====

.. topic:: XML section name

   .. code-block:: xml

      <auth>
      </auth>

The ``<auth>`` section configures the Wazuh enrollment service (:doc:`wazuh-manager-authd </user-manual/reference/daemons/wazuh-manager-authd>`). The service registers new agents and manages enrollment requests.

Options
-------

- `disabled`_
- `port`_
- `ipv6`_
- `use_source_ip`_
- `purge`_
- `use_password`_
- `remote_enrollment`_
- `legacy_enrollment`_
- `ciphers`_
- `ssl_agent_ca`_
- `ssl_verify_host`_
- `ssl_manager_cert`_
- `ssl_manager_key`_
- `force`_
- `agents/allow_higher_versions`_

disabled
^^^^^^^^

Disables the enrollment service entirely. When the ``<auth>`` block is present but this option is not set, the service starts (``disabled=no``).

+----------------------+-----------+
| **Default value**    | no        |
+----------------------+-----------+
| **Allowed values**   | yes, no   |
+----------------------+-----------+

port
^^^^

TCP port on which the enrollment service listens for incoming requests.

+----------------------+---------------------------+
| **Default value**    | 1515                      |
+----------------------+---------------------------+
| **Allowed values**   | Integer from 1 to 65535   |
+----------------------+---------------------------+

ipv6
^^^^

Enables IPv6 support for the enrollment service.

+----------------------+-----------+
| **Default value**    | no        |
+----------------------+-----------+
| **Allowed values**   | yes, no   |
+----------------------+-----------+

use_source_ip
^^^^^^^^^^^^^^

Registers agents with the source IP address of their enrollment request instead of registering them with the address ``any``. When enabled, an enrollment from the network (port ``1515``, or ``POST /enroll`` on port ``1517``) can replace the agent that holds the requested IP address only when the request comes from that address, or when that agent also holds the requested name. Otherwise, the Wazuh manager refuses the enrollment with ``Duplicate IP``. Enrollments through the Wazuh manager API or the command line have no such restriction.

+----------------------+-----------+
| **Default value**    | no        |
+----------------------+-----------+
| **Allowed values**   | yes, no   |
+----------------------+-----------+

purge
^^^^^

Controls whether the Wazuh manager keeps a record of a removed agent in ``client.keys``. An agent is removed when you delete it or when a re-enrollment replaces it. With ``no``, the Wazuh manager keeps a placeholder line that starts with ``!``, so the old ID, name, and IP address aren't reused. With ``yes``, it removes the entry completely.

+----------------------+-------------------------------------+
| **Default value**    | no                                  |
+----------------------+-------------------------------------+
| **Allowed values**   | yes, no                             |
+----------------------+-------------------------------------+

use_password
^^^^^^^^^^^^^

Require agents to provide a shared enrollment password.

+----------------------+-------------------------------------+
| **Default value**    | yes                                 |
+----------------------+-------------------------------------+
| **Allowed values**   | yes, no                             |
+----------------------+-------------------------------------+

When enabled, the password is read from ``/etc/wazuh-manager/authd.pass``. If the file does not exist, ``wazuh-manager-authd`` generates a random password on start, stores it in that file, and reuses it on later starts. If the file exists but is empty or invalid, ``wazuh-manager-authd`` does not start.

In a Wazuh manager cluster, the enrollment password is maintained on the master node and distributed to worker nodes. A worker node rejects enrollment until it receives the file.

Agent-side setup: Wazuh 5.x agents enroll with an enrollment token by default. The token carries its own credential, so ``use_password`` doesn't apply to token enrollment. See :ref:`Generate the enrollment token <generate_enrollment_token>`.

A Wazuh 5.x agent still sends the enrollment password when the file set in ``<enrollment><authorization_pass_path>`` exists. The Wazuh agent installer doesn't create this file, and upgrading a Wazuh 4.x agent to 5.0 deletes it from the default path. To enroll an agent with the password, first retrieve it from the Wazuh manager:

.. code-block:: console

   $ sudo cat /etc/wazuh-manager/authd.pass

Then, on the Wazuh agent, write it to the agent's password file. The Wazuh agent daemon (``wazuh-agentd``) runs as the ``wazuh`` user, so the file must be readable by that user:

.. code-block:: console

   $ echo "<PASSWORD>" | sudo tee /var/ossec/etc/authd.pass
   $ sudo chown root:wazuh /var/ossec/etc/authd.pass
   $ sudo chmod 640 /var/ossec/etc/authd.pass

For the full procedure, including Windows and macOS agents, see :doc:`Using password authentication </user-manual/agent/agent-enrollment/security-options/using-password-authentication>`.

**Password rotation**: The generated password persists across restarts. To rotate it, delete ``/etc/wazuh-manager/authd.pass`` on the :ref:`master node <reference_wazuh_manager_conf_cluster_node_type>` and restart the Wazuh manager with ``systemctl restart wazuh-manager``. ``wazuh-manager-authd`` generates a new password and distributes it to the worker nodes.

remote_enrollment
^^^^^^^^^^^^^^^^^^

Turns network enrollment on or off. It covers the enrollment service on port 1515 and the HTTPS enrollment endpoint of the agent listener, port 1517 by default. To turn off only port 1515, use ``legacy_enrollment``. Enrollment through the Wazuh manager API and ``manage_agents`` keeps working either way.

+----------------------+-----------+
| **Default value**    | yes       |
+----------------------+-----------+
| **Allowed values**   | yes, no   |
+----------------------+-----------+

legacy_enrollment
^^^^^^^^^^^^^^^^^^

Turns the enrollment service on port 1515 on or off while the HTTPS enrollment endpoint keeps working. It applies only when ``remote_enrollment`` is ``yes``.

+--------------+-----------------------+-----------------------+-----------+------------------+
| ``disabled`` | ``remote_enrollment`` | ``legacy_enrollment`` | Port 1515 | ``POST /enroll`` |
+==============+=======================+=======================+===========+==================+
| yes          | --                    | --                    | off       | off              |
+--------------+-----------------------+-----------------------+-----------+------------------+
| no           | no                    | --                    | off       | off              |
+--------------+-----------------------+-----------------------+-----------+------------------+
| no           | yes                   | yes                   | on        | on               |
+--------------+-----------------------+-----------------------+-----------+------------------+
| no           | yes                   | no                    | off       | on               |
+--------------+-----------------------+-----------------------+-----------+------------------+

+--------------------+------------------------------------------------------------------------------------------+
| **Default value**  | None. When absent, it follows ``<remote><legacy><enabled>``. A configuration without the |
|                    | ``<legacy>`` block therefore has no legacy enrollment.                                   |
+--------------------+------------------------------------------------------------------------------------------+
| **Allowed values** | yes, no                                                                                  |
+--------------------+------------------------------------------------------------------------------------------+

ciphers
^^^^^^^

Colon-separated list of TLS 1.3 cipher suites. ``wazuh-manager-authd`` requires TLS 1.3 and rejects legacy OpenSSL cipher-list strings, such as ``HIGH:!ADH:...``, at startup.

+--------------------+--------------------------------------------------------------------------------+
| **Default value**  | TLS_AES_256_GCM_SHA384:TLS_CHACHA20_POLY1305_SHA256:TLS_AES_128_GCM_SHA256     |
+--------------------+--------------------------------------------------------------------------------+
| **Allowed values** | Colon-separated combination of TLS_AES_128_GCM_SHA256, TLS_AES_256_GCM_SHA384, |
|                    | TLS_CHACHA20_POLY1305_SHA256, TLS_AES_128_CCM_SHA256, TLS_AES_128_CCM_8_SHA256 |
+--------------------+--------------------------------------------------------------------------------+

ssl_agent_ca
^^^^^^^^^^^^^

Path to the CA certificate that the enrollment service on port 1515 uses to verify agent client certificates. HTTPS enrollment on port 1517 uses the ``<remote><https>`` settings instead.

+----------------------+--------------------------------------------------------------------------------------+
| **Default value**    | none (agent certificate verification disabled)                                       |
+----------------------+--------------------------------------------------------------------------------------+
| **Allowed values**   | Path to a PEM-encoded CA certificate. The file must exist when the service starts.   |
+----------------------+--------------------------------------------------------------------------------------+

ssl_verify_host
^^^^^^^^^^^^^^^^

Verify that the CN of the agent certificate matches the Wazuh agent's IP address. Requires ``ssl_agent_ca`` to be set. It applies only to the enrollment service on port 1515.

+----------------------+-----------+
| **Default value**    | no        |
+----------------------+-----------+
| **Allowed values**   | yes, no   |
+----------------------+-----------+

ssl_manager_cert
^^^^^^^^^^^^^^^^^

Path to the Wazuh manager's TLS certificate presented to agents during enrollment. Set it together with ``ssl_manager_key``. The file must exist directly in ``/etc/wazuh-manager/certs``, even when ``<disabled>`` is ``yes``. The Wazuh manager checks the certificate content only while ``wazuh-manager-authd`` is enabled.

+----------------------+----------------------------------------------------------------------------------------------+
| **Default value**    | /etc/wazuh-manager/certs/remoted.pem                                                         |
+----------------------+----------------------------------------------------------------------------------------------+
| **Allowed values**   | Absolute path to a PEM-encoded certificate in /etc/wazuh-manager/certs                       |
+----------------------+----------------------------------------------------------------------------------------------+

ssl_manager_key
^^^^^^^^^^^^^^^^

Path to the private key corresponding to ``ssl_manager_cert``.

+----------------------+----------------------------------------------------------------------------------------------+
| **Default value**    | /etc/wazuh-manager/certs/remoted-key.pem                                                     |
+----------------------+----------------------------------------------------------------------------------------------+
| **Allowed values**   | Absolute path to a PEM-encoded private key in /etc/wazuh-manager/certs                       |
+----------------------+----------------------------------------------------------------------------------------------+

.. _reference_wazuh_manager_conf_auth_force:

force
^^^^^

The ``<force>`` element configures the conditions under which an existing agent entry can be replaced during enrollment.

.. code-block:: xml

   <force>
     <enabled>yes</enabled>
     <key_mismatch>yes</key_mismatch>
     <disconnected_time enabled="yes">1h</disconnected_time>
     <after_registration_time>1h</after_registration_time>
   </force>

force/enabled
~~~~~~~~~~~~~~

Allow forced re-enrollment (overwrite an existing agent entry).

+----------------------+-----------+
| **Default value**    | yes       |
+----------------------+-----------+
| **Allowed values**   | yes, no   |
+----------------------+-----------+

force/key_mismatch
~~~~~~~~~~~~~~~~~~~~~~

Force re-enrollment when an agent reconnects with a key that does not match what the manager has stored.

+----------------------+-----------+
| **Default value**    | yes       |
+----------------------+-----------+
| **Allowed values**   | yes, no   |
+----------------------+-----------+

force/disconnected_time
~~~~~~~~~~~~~~~~~~~~~~~~~~~

Minimum time an agent must have been disconnected before it can be forcibly re-enrolled. The ``enabled`` attribute gates this check. The value is the duration; ``enabled`` controls whether the check is active.

+----------------------+---------------------------------------------------------------------------+
| **Default value**    | 1h with enabled="yes"                                                     |
+----------------------+---------------------------------------------------------------------------+
| **Allowed values**   | Seconds, or a number with the suffix ``s``, ``m``, ``h``, or ``d``, up to |
|                      | 999999999 seconds. Attribute ``enabled``: ``yes`` or ``no``.              |
+----------------------+---------------------------------------------------------------------------+

.. code-block:: xml

   <!-- Enable the check, require 2h disconnection -->
   <disconnected_time enabled="yes">2h</disconnected_time>
   <!-- Disable the check entirely -->
   <disconnected_time enabled="no">0</disconnected_time>

force/after_registration_time
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Minimum time since an agent was last registered before a forced re-enrollment is permitted. This prevents an agent from being replaced immediately after its initial enrollment.

+----------------------+------------------------------------------------+
| **Default value**    | 1h                                             |
+----------------------+------------------------------------------------+
| **Allowed values**   | Seconds, or a number with the suffix ``s``,    |
|                      | ``m``, ``h``, or ``d``, up to 999999999        |
|                      | seconds. ``0`` disables the check.             |
+----------------------+------------------------------------------------+

.. _auth_agents_allow_higher_versions:

agents/allow_higher_versions
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Accept enrollment from agents running a newer Wazuh version than the manager. It applies to the enrollment service on port 1515 and to HTTPS ``POST /enroll``.

+----------------------+-----------+
| **Default value**    | no        |
+----------------------+-----------+
| **Allowed values**   | yes, no   |
+----------------------+-----------+

.. note::
   ``<remote><agents><allow_higher_versions>`` must also be ``yes`` so that the agent can connect after it enrolls. See the :doc:`remote section <remote>`.

.. code-block:: xml

   <agents>
     <allow_higher_versions>no</allow_higher_versions>
   </agents>

Sample configuration
---------------------

.. code-block:: xml

   <auth>
     <disabled>no</disabled>
     <port>1515</port>
     <use_source_ip>no</use_source_ip>
     <purge>yes</purge>
     <use_password>yes</use_password>
     <ssl_verify_host>no</ssl_verify_host>
     <ssl_manager_cert>/etc/wazuh-manager/certs/remoted.pem</ssl_manager_cert>
     <ssl_manager_key>/etc/wazuh-manager/certs/remoted-key.pem</ssl_manager_key>
     <force>
       <enabled>yes</enabled>
       <key_mismatch>yes</key_mismatch>
       <disconnected_time enabled="yes">1h</disconnected_time>
       <after_registration_time>1h</after_registration_time>
     </force>
   </auth>
