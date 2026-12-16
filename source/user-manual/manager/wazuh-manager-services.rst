.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: The Wazuh manager services handle agent enrollment and connection, vulnerability detection, cluster operations, and API access. Learn more in this section of the documentation.

Wazuh manager services
======================

The Wazuh manager runs a service for each job: enrolling Wazuh agents, receiving their data, detecting vulnerabilities, and keeping the cluster in sync. You configure each service in its own block of ``/etc/wazuh-manager/wazuh-manager.conf``. The Wazuh manager API runs only on the master node. To stop all Wazuh agent enrollment, set ``<disabled>`` to ``yes`` in the ``<auth>`` block.

The following table lists the daemon and the configuration block of each Wazuh manager service:

+--------------------------------------------------------------------------+----------------------------+-------------------------------+
| **Service**                                                              | **Daemon**                 | **Configuration block**       |
+==========================================================================+============================+===============================+
| :ref:`Agent enrollment service <agent_enrollment_service>`               | ``wazuh-manager-authd``    | ``<auth>``                    |
+--------------------------------------------------------------------------+----------------------------+-------------------------------+
| :ref:`Agent connection service <agent_connection_service>`               | ``wazuh-manager-remoted``  | ``<remote>``                  |
+--------------------------------------------------------------------------+----------------------------+-------------------------------+
| :ref:`Vulnerability detection service <vulnerability_detection_service>` | ``wazuh-manager-modulesd`` | ``<vulnerability-detection>`` |
+--------------------------------------------------------------------------+----------------------------+-------------------------------+
| :ref:`Cluster service <cluster_service>`                                 | ``wazuh-manager-clusterd`` | ``<cluster>``                 |
+--------------------------------------------------------------------------+----------------------------+-------------------------------+

For the limits the systemd unit sets on each daemon, see :doc:`Service sandbox </user-manual/manager/service-sandbox>`.

.. note::

   Whenever you change the ``/etc/wazuh-manager/wazuh-manager.conf`` file, restart the Wazuh manager with ``systemctl restart wazuh-manager`` to apply changes. Before you restart it, run ``/var/wazuh-manager/bin/wazuh-manager-control check`` to check the file and the credentials.

.. _agent_enrollment_service:

Agent enrollment service
------------------------

The agent enrollment service registers each Wazuh agent and gives it a unique client key. The Wazuh agent uses the key to authenticate every later request.

Wazuh 5.x agents enroll over HTTPS on port ``1517``, with an enrollment token or the :doc:`shared enrollment password </user-manual/agent/agent-enrollment/security-options/using-password-authentication>`. The Wazuh manager generates the password at first startup and stores it in ``/etc/wazuh-manager/authd.pass``. For Wazuh 4.x agents, see :ref:`Wazuh 4.x agents <manager_services_wazuh_4_x_agents>`.

.. _manager_services_enrollment_tokens:

Enrollment tokens
^^^^^^^^^^^^^^^^^

An enrollment token is a credential that a Wazuh 5.x agent presents during enrollment. It contains the Wazuh manager address, the certificate authority (CA) to trust, and an enrollment credential. By default, tokens expire after 30 days and have no usage limit.

You can create an enrollment token on the Wazuh manager using the following command as root:

.. code-block:: console

   # /var/wazuh-manager/bin/wazuh-manager-authd --create-enrollment-token --address <ADDRESS>

Replace ``<ADDRESS>`` with the DNS name or IP address that Wazuh agents use to reach the Wazuh manager. The command prints the token on standard output, and the token ID, address, expiry time, and pin on standard error.

You can also create tokens using the :ref:`/agents/enrollment-tokens <enrollment_tokens_wazuh_manager_api_equivalents>` endpoint of the Wazuh manager API. The ``wazuh-manager-authd`` command also supports listing, displaying, revoking, and purging tokens through the ``--list-enrollment-tokens``, ``--show-token``, ``--revoke-enrollment-token``, and ``--purge-enrollment-tokens`` options.

Specify the address that the Wazuh agent uses to connect to the Wazuh manager. The enrollment service validates this address against the :ref:`Subject Alternative Names (SANs) <manager_credentials_sans>` in the Wazuh manager certificate. It rejects tokens that specify an address not included in the certificate.

For command output and available options, see the :doc:`Enrollment token command-line reference </user-manual/reference/tools/enrollment-tokens>`.

To enroll a Wazuh agent using a token, set the :doc:`WAZUH_ENROLLMENT_TOKEN variable </user-manual/agent/agent-enrollment/deployment-variables/index>` when installing the Wazuh agent package. Alternatively, run the following command as root on an installed Linux Wazuh agent:

.. code-block:: console

   # /var/ossec/bin/wazuh-agent-auth --token-file <TOKEN_FILE>

Replace ``<TOKEN_FILE>`` with the path to a file that holds the enrollment token, for example a file that you saved with ``--create-enrollment-token > <TOKEN_FILE>``.

To confirm the enrollment, run ``/var/wazuh-manager/bin/wazuh-manager-authd --list-enrollment-tokens`` on the Wazuh manager. The ``USES`` column counts each enrollment with the token.

For installation instructions, see the :doc:`Wazuh agent installation </installation-guide/wazuh-agent/index>` guide.

In a :doc:`Wazuh manager cluster </user-manual/wazuh-server-cluster/index>`, the master node creates all enrollment tokens. It validates each address against its own certificate. A token for a worker node address is rejected unless the master certificate also includes that address.

.. note::

   A certificate with only loopback addresses in its SANs cannot be used to create enrollment tokens. Configure the :ref:`HTTPS listener certificate <manager_credentials_reissue_pair>` with the addresses that Wazuh agents use before creating tokens.

.. _manager_services_configuration:

Configuration
^^^^^^^^^^^^^

The following ``<auth>`` block shows the default agent enrollment service configuration in the ``<wazuh_config>`` block of the ``/etc/wazuh-manager/wazuh-manager.conf`` file:

.. code-block:: xml
   :emphasize-lines: 3-14

   <wazuh_config>
     ...
     <auth>
       <disabled>no</disabled>
       <port>1515</port>
       <use_source_ip>no</use_source_ip>
       <purge>yes</purge>
       <use_password>yes</use_password>
       <ciphers>TLS_AES_256_GCM_SHA384:TLS_CHACHA20_POLY1305_SHA256:TLS_AES_128_GCM_SHA256</ciphers>
       <!-- <ssl_agent_ca></ssl_agent_ca> -->
       <ssl_verify_host>no</ssl_verify_host>
       <ssl_manager_cert>/etc/wazuh-manager/certs/remoted.pem</ssl_manager_cert>
       <ssl_manager_key>/etc/wazuh-manager/certs/remoted-key.pem</ssl_manager_key>
     </auth>
     ...
   </wazuh_config>

Where:

-  ``<disabled>`` enables or disables the process of the Wazuh agent enrolling and authenticating with the Wazuh manager through both the ``POST /enroll`` endpoint and port ``1515``. The default value is ``no``. The allowed values are ``yes`` and ``no``.
-  ``<use_source_ip>`` defines whether to register a Wazuh agent with its source IP address instead of ``any``. The allowed values are ``yes`` and ``no``. When the value is ``no``, the Wazuh agent can connect to the Wazuh manager even if the source IP used for enrollment changes. However, when the value is ``yes``, the Wazuh agent cannot connect to the Wazuh manager if the source IP address changes.
-  ``<purge>`` specifies whether the ``client.keys`` file keeps a record of removed Wazuh agents. When the value is ``no``, the file keeps each removed Wazuh agent as an entry marked as removed. When the value is ``yes``, the Wazuh manager removes the entry without leaving a trace. The installer sets the value to ``yes``, and the value is ``no`` when the option is absent. The possible values are ``yes`` and ``no``.
-  ``<use_password>`` determines the use of shared password authentication. The default value is ``yes``, both when the option is absent and in the configuration that the installer generates. When the value is ``no``, this option is disabled. When the value is set to ``yes``, a shared password is read from the ``/etc/wazuh-manager/authd.pass`` file. If you write the password in this file yourself, its first line must be 16 to 4095 bytes long. A non-ASCII character counts as more than one byte. With a shorter password, the master node doesn't start, and ``wazuh-manager-control check`` reports the error.
-  ``<ssl_verify_host>`` toggles source host verification for Wazuh 4.x agents that enroll on port ``1515`` when ``<ssl_agent_ca>`` is set. The agent enrollment service checks that the agent certificate names the source address, first in its Subject Alternative Names and then in its Common Name field. HTTPS enrollment on port ``1517`` doesn't use this option. The default value is ``no``. The allowed values are ``yes`` and ``no``.
-  ``<ssl_manager_cert>`` specifies the path to the Wazuh manager SSL certificate that the agent enrollment service presents to Wazuh 4.x agents on port ``1515``. HTTPS enrollment on port ``1517`` uses the ``<certificate>`` option of the ``<https>`` block in ``<remote>`` instead. The default value is ``/etc/wazuh-manager/certs/remoted.pem``. The possible value is an absolute path to a file in ``/etc/wazuh-manager/certs``.
-  ``<ssl_manager_key>`` specifies the path to the private key of the ``<ssl_manager_cert>`` certificate, used on port ``1515``. The default value is ``/etc/wazuh-manager/certs/remoted-key.pem``. The possible value is an absolute path to a file in ``/etc/wazuh-manager/certs``.

For ``<port>`` and ``<ciphers>``, see :ref:`Wazuh 4.x agents <manager_services_wazuh_4_x_agents>`. For all the options, see :ref:`auth <reference_wazuh_manager_conf_auth>`.

.. note::

   The Wazuh manager does not generate TLS certificates at startup. The :doc:`credential resolver </user-manual/manager/credentials>` issues the certificate pair during installation. The Wazuh manager doesn't start if the files that ``<ssl_manager_cert>`` and ``<ssl_manager_key>`` name are missing and port ``1515`` is open. With the default values, these are the same files that the ``<https>`` block in ``<remote>`` uses, so the Wazuh manager always needs them.

.. _agent_connection_service:

Agent connection service
------------------------

The agent connection service receives events and inventory data from your Wazuh agents and sends them their group configuration and pending tasks, such as upgrades.

In Wazuh 5.0, agents communicate over an HTTPS API on port ``1517``. The Wazuh manager also checks the request source address against the Wazuh agent ``client.keys`` entry.

For Wazuh 4.x agents, see :ref:`Wazuh 4.x agents <manager_services_wazuh_4_x_agents>`.

Configuration
^^^^^^^^^^^^^

The following ``<remote>`` block shows the default connection service configuration in the ``<wazuh_config>`` block of the ``/etc/wazuh-manager/wazuh-manager.conf`` file:

.. code-block:: xml
   :emphasize-lines: 3-24

   <wazuh_config>
     ...
     <remote>
       <https>
         <port>1517</port>
         <bind_addr>0.0.0.0</bind_addr>
         <global_prefix>/wazuh-manager/</global_prefix>
         <certificate>/etc/wazuh-manager/certs/remoted.pem</certificate>
         <key>/etc/wazuh-manager/certs/remoted-key.pem</key>
         <ca_certificate>/etc/wazuh-manager/certs/root-ca.pem</ca_certificate>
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
     ...
   </wazuh_config>

Where:

**HTTPS options**

-  ``<https>`` specifies the configuration parameters for the HTTPS listener. All options are optional. When the ``<https>`` block or one of its options is absent, the listener uses the default values listed below.
-  ``<port>`` specifies the HTTPS listening port. The default port value is ``1517``. The allowed value is any port number between ``1`` and ``65535``.
-  ``<bind_addr>`` specifies the address the HTTPS listener binds to. The default value is ``0.0.0.0``. The allowed values are any valid IPv4 or IPv6 address.
-  ``<global_prefix>`` specifies the URL path prefix every HTTPS endpoint is served under. The default path is ``/wazuh-manager/``.
-  ``<certificate>`` specifies the path to the TLS certificate chain (PEM) presented by the Wazuh manager. The default path is ``/etc/wazuh-manager/certs/remoted.pem``. It must be an absolute path to a file in ``/etc/wazuh-manager/certs``.
-  ``<key>`` specifies the path to the TLS private key (PEM) that matches the ``certificate``. The default path is ``/etc/wazuh-manager/certs/remoted-key.pem``. It must be an absolute path to a file in ``/etc/wazuh-manager/certs``.
-  ``<ca_certificate>`` specifies the path to the :doc:`CA certificate (PEM) </user-manual/reference/tools/wazuh-manager-certs>` that issued the listener certificate. The default path is ``/etc/wazuh-manager/certs/root-ca.pem``. It must be an absolute path to a file in ``/etc/wazuh-manager/certs``.

**Agents options**

-  ``<allow_higher_versions>`` allows the Wazuh manager to accept connections from Wazuh agents running a Wazuh version higher than the manager. The default value is ``no``. Enable it only while you upgrade Wazuh agents to a new minor or major version before the Wazuh manager. To let these Wazuh agents also enroll, set ``<allow_higher_versions>`` in the :ref:`<agents> block of \<auth> <auth_agents_allow_higher_versions>` too.

For the ``<legacy>`` options, see :ref:`Wazuh 4.x agents <manager_services_wazuh_4_x_agents>`. You can find more configuration options in the :doc:`remote </user-manual/reference/wazuh-manager-conf/remote>` section of the reference guide.

.. _vulnerability_detection_service:

Vulnerability detection service
-------------------------------

The vulnerability detection service :doc:`detects known security vulnerabilities </user-manual/capabilities/vulnerability-detection/index>` on monitored endpoints. Each Wazuh agent sends its operating system, package, and hotfix inventory to the Wazuh manager. A scan runs when new inventory data arrives. The service correlates the inventory with CVE data from `Wazuh Cyber Threat Intelligence (CTI) <https://cti.wazuh.com/vulnerabilities/cves>`__, which the Wazuh manager reads from the Wazuh indexer.

Configuration
^^^^^^^^^^^^^

Enable or disable the service and tune the CVE feed download using the ``<vulnerability-detection>`` block in the ``/etc/wazuh-manager/wazuh-manager.conf`` file. The following block shows the default configuration:

.. code-block:: xml
   :emphasize-lines: 3-6

   <wazuh_config>
     ...
     <vulnerability-detection>
       <enabled>yes</enabled>
       <feed-update-interval>60m</feed-update-interval>
     </vulnerability-detection>
     ...
   </wazuh_config>

Where:

-  ``<enabled>`` specifies whether the vulnerability detection service is enabled. The default value is ``yes``. The allowed values are ``yes`` and ``no``. In a Wazuh manager cluster, the master node decides. A worker node applies the master node value in place of its own.
-  ``<feed-update-interval>`` specifies the time interval for periodic feed updates. The default value is ``60m`` (one hour). The allowed value is a positive number that contains a suffix character indicating a time unit, such as ``s`` (seconds), ``m`` (minutes), ``h`` (hours), and ``d`` (days). The minimum is ``1s``. The Wazuh manager doesn't start with a value of ``0``.

Scan frequency follows the rate at which Wazuh agents synchronize their inventory.

In a Wazuh manager cluster, vulnerability detection is enabled or disabled for the whole cluster. To enable or disable vulnerability detection, change ``<enabled>`` on the master node, then reload every node, for example with the ``PUT /cluster/reload`` endpoint of the Wazuh manager API.

When a Wazuh manager node starts with vulnerability detection enabled after running with it disabled, it scans every Wazuh agent once from the stored inventory. This scan indexes the findings but sends no vulnerability events for vulnerabilities that the Wazuh agents already had. The Wazuh manager logs ``Vulnerability scan finished after vulnerability detection was enabled`` when the scan completes.

You can find more configuration options in the :doc:`vulnerability detection </user-manual/reference/wazuh-manager-conf/vulnerability-detection>` section of the reference guide.

.. _cluster_service:

Cluster service
---------------

The cluster service synchronizes shared information across the nodes of a Wazuh manager cluster. It is managed by the ``wazuh-manager-clusterd`` daemon. Synchronized data includes Wazuh agent registration information, shared configuration, and Wazuh agent group assignments.

Every Wazuh manager installation runs as a cluster node, including single-node deployments. A cluster has exactly one :ref:`master node and any number of worker nodes <wazuh_manager_cluster_types_of_nodes>`. Worker nodes provide horizontal scalability, and a :doc:`load balancer </user-manual/wazuh-server-cluster/load-balancers>` in front of them distributes Wazuh agent connections across the nodes.

Configuration
^^^^^^^^^^^^^

The following ``<cluster>`` block is a template of the cluster configuration in the Wazuh manager ``/etc/wazuh-manager/wazuh-manager.conf`` file:

.. code-block:: xml
   :emphasize-lines: 3-14

   <wazuh_config>
     ...
     <cluster>
       <name>wazuh</name>
       <node_name>node01</node_name>
       <node_type>master</node_type>
       <key><CLUSTER_ENCRYPTION_KEY></key>
       <port>1516</port>
       <bind_addr>127.0.0.1</bind_addr>
       <nodes>
           <node><MASTER_NODE_IP></node>
       </nodes>
       <hidden>no</hidden>
     </cluster>
     ...
   </wazuh_config>

Where:

-  ``<name>`` specifies the name of the Wazuh manager cluster this node belongs to. All nodes in the same cluster must use the same name. The default value is ``wazuh``.
-  ``<node_name>`` specifies the name of the current Wazuh manager node. Each node must have a unique name.
-  ``<key>`` specifies a unique 32-character key used to encrypt the communication between the Wazuh manager nodes. It must be the same on the master node and worker nodes. The installer writes a random key. To set your own, run ``openssl rand -hex 16`` and replace ``<CLUSTER_ENCRYPTION_KEY>`` with the output. Copy the master node key to every worker node.
-  ``<node_type>`` specifies the role of the Wazuh manager node. It can be either ``master`` or ``worker``. Set it to ``worker`` on worker nodes.
-  ``<port>`` specifies the port to use for the Wazuh manager cluster communications. The master node listens on it, and each worker node connects to the master node on its own ``<port>`` value, so set the same port on every node. The default value is ``1516``. The allowed value is any port number between ``1025`` and ``65534``.
-  ``<bind_addr>`` specifies the IP address the master node listens on for worker node connections (0.0.0.0 or a specific IP address). Worker nodes ignore this option. The default value is ``127.0.0.1``. Worker nodes can't connect to a master node that listens on ``127.0.0.1``. On the master node of a multi-node cluster, set it to an address that the worker nodes can reach, such as its address on the management network, or to ``0.0.0.0``. Avoid ``0.0.0.0`` on an endpoint whose other interfaces face Wazuh agents or users.
-  ``<node>`` specifies the address of the master node within the ``<nodes>`` block. Specify this value in all Wazuh manager nodes, including the master node itself. Replace ``<MASTER_NODE_IP>`` with the IP address or a DNS name of the master node. The installer sets it to ``127.0.0.1``.
-  ``<hidden>`` has no effect in Wazuh 5.0. The Wazuh manager accepts the option only for configuration compatibility. Allowed values are ``yes`` and ``no``. The default value is ``no``.

You can learn more about the configuration options in the :doc:`cluster </user-manual/reference/wazuh-manager-conf/cluster>` section of the reference guide.

.. _manager_services_wazuh_4_x_agents:

Wazuh 4.x agents
----------------

The Wazuh manager also serves Wazuh 4.x agents. They enroll and connect on their own ports, and they don't use enrollment tokens.

Wazuh 4.x agents enroll on port ``1515`` with the :doc:`shared enrollment password </user-manual/agent/agent-enrollment/security-options/using-password-authentication>`. The ``<auth>`` options in the following table apply only to this port. The ``<ssl_verify_host>``, ``<ssl_manager_cert>``, and ``<ssl_manager_key>`` options described in :ref:`Configuration <manager_services_configuration>` also apply only to port ``1515``.

+---------------+---------------------------------------------------------------------------------+
| **Option**    | **Description**                                                                 |
+===============+=================================================================================+
| ``<port>``    | Specifies the TCP port for Wazuh 4.x agent enrollment                           |
|               | connections. The default value is ``1515``. The allowed                         |
|               | value is any port number between ``1`` and ``65535``.                           |
+---------------+---------------------------------------------------------------------------------+
| ``<ciphers>`` | Sets the TLS 1.3 cipher suites that the agent enrollment                        |
|               | service accepts on port ``1515``. The default value is                          |
|               | ``TLS_AES_256_GCM_SHA384:TLS_CHACHA20_POLY1305_SHA256:TLS_AES_128_GCM_SHA256``. |
+---------------+---------------------------------------------------------------------------------+

Wazuh 4.x agents connect on port ``1514`` while the ``<legacy>`` block under ``<remote>`` is enabled. The installer enables this block by default. When you disable it, the Wazuh manager also closes enrollment port ``1515``. Only Wazuh 5.x agents can then enroll and connect.

The ``<legacy_enrollment>`` option under ``<auth>`` controls port ``1515``. If unset, it follows the ``<legacy>`` block. An explicitly configured value overrides the ``<legacy>`` block.

The following table lists the ``<legacy>`` options.

+------------------+--------------------------------------------------------------+
| **Option**       | **Description**                                              |
+==================+==============================================================+
| ``<enabled>``    | Enables the TCP/UDP listener and every subsystem that only   |
|                  | serves Wazuh 4.x agents. The default value is ``yes`` when   |
|                  | ``<legacy>`` is present. The allowed values are ``yes`` and  |
|                  | ``no``.                                                      |
+------------------+--------------------------------------------------------------+
| ``<port>``       | Specifies the listening port. The default value is ``1514``. |
|                  | The allowed value is any port number between ``1`` and       |
|                  | ``65535``.                                                   |
+------------------+--------------------------------------------------------------+
| ``<protocol>``   | Specifies the protocols to accept from Wazuh agents. The     |
|                  | default value is ``tcp``. The allowed values are ``tcp``,    |
|                  | ``udp``, or ``tcp,udp``.                                     |
+------------------+--------------------------------------------------------------+
| ``<local_ip>``   | Binds ``wazuh-manager-remoted`` to a specific local IP       |
|                  | address. The default value is ``0.0.0.0``. The allowed       |
|                  | values are any valid IPv4 or IPv6 address.                   |
+------------------+--------------------------------------------------------------+
| ``<queue_size>`` | Specifies the message queue size for incoming agent          |
|                  | messages. The default value is ``131072``. The allowed       |
|                  | values are integers from ``1`` to ``134217728``. A value     |
|                  | above ``262144`` logs the warning Queue size is very high.   |
|                  | The application may run out of memory. When the queue is     |
|                  | full, the Wazuh manager discards incoming messages and logs  |
|                  | an Input queue discarded warning at most once every 90       |
|                  | seconds.                                                     |
+------------------+--------------------------------------------------------------+
