.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
  :description: Learn about the indexer configuration section of wazuh-manager.conf, which configures the connection between the Wazuh manager and the Wazuh indexer.

.. _reference_wazuh_manager_conf_indexer:

indexer
=======

.. topic:: XML section name

   .. code-block:: xml

      <indexer>
      </indexer>

The ``<indexer>`` section configures the connection between the Wazuh manager and one or more Wazuh indexer nodes for data indexing and feed synchronization.

Options
-------

- `hosts`_
- `ssl`_

``<hosts>`` is required. ``<ssl>`` is optional. It sets the CA certificates that the Wazuh manager uses to verify the Wazuh indexer certificate, and the client certificate and key that the Wazuh manager presents for mutual TLS.

When a host uses ``https://`` and ``<certificate_authorities>`` isn't set, the Wazuh manager verifies the Wazuh indexer certificate against the first system CA bundle it finds, for example ``/etc/ssl/certs/ca-certificates.crt`` or ``/etc/pki/tls/certs/ca-bundle.crt``. If the system has no CA bundle, the Wazuh manager refuses the configuration: ``wazuh-manager-control check``, every start, and a configuration upload through the Wazuh manager API report ``no certificate authority to verify the indexer with``. The Wazuh manager presents a client certificate only when both ``certificate`` and ``key`` are set.

hosts
^^^^^

List of Wazuh indexer node URLs. Each node is specified with a ``<host>`` child element.

host
~~~~~

Specifies the URLs of the Wazuh indexer nodes. Define each node in a separate ``<host>`` element. The Wazuh manager uses the configured hosts to establish the connection and can connect to another listed host if one becomes unavailable.

+--------------------+----------------------------------------+
| **Required**       | yes                                    |
+--------------------+----------------------------------------+
| **Allowed values** | ``http://<address>:<port>`` or         |
|                    | ``https://<address>:<port>``           |
+--------------------+----------------------------------------+

Both schemes are accepted. Use ``https://`` for TLS-protected deployments.

The Wazuh manager validates the host value: it must start with ``http://`` or ``https://``. Include the port: without one, the scheme's default port is used (443 for ``https://``, 80 for ``http://``), not the Wazuh indexer port, 9200 by default.

.. code-block:: xml

   <hosts>
     <host>https://127.0.0.1:9200</host>
   </hosts>

ssl
^^^

Configuration options for the TLS/SSL parameters.

certificate_authorities
~~~~~~~~~~~~~~~~~~~~~~~~~

Path to one or more CA certificates used to verify the Wazuh indexer TLS certificate. Each CA is listed with a ``<ca>`` child element.

ca: CA certificate file path. The path must exist on disk at startup time.

+----------------------+---------------------------------------------------------------------------------------------+
| **Default value**    | None (The installer sets this automatically to /etc/wazuh-manager/certs/indexer-ca.pem, the |
|                      | CA of the Wazuh indexer)                                                                    |
+----------------------+---------------------------------------------------------------------------------------------+
| **Allowed values**   | Absolute path, or a path relative to /var/wazuh-manager, to a PEM-encoded CA certificate    |
|                      | directly in /etc/wazuh-manager/certs (existence checked at startup)                         |
+----------------------+---------------------------------------------------------------------------------------------+

certificate
~~~~~~~~~~~~

Optional. Path to a client certificate that the Wazuh manager presents to the Wazuh indexer. The Wazuh manager authenticates with the ``wazuh-manager`` password, and the Wazuh indexer doesn't require a client certificate, so the installer leaves this setting empty. Set it together with ``key``. If set, the path must exist on disk at startup time.

+--------------------+----------------------------------------------------------------------------------------+
| **Default value**  | None                                                                                   |
+--------------------+----------------------------------------------------------------------------------------+
| **Allowed values** | Absolute path, or a path relative to /var/wazuh-manager, to a PEM-encoded certificate  |
|                    | directly in /etc/wazuh-manager/certs (existence checked at startup)                    |
+--------------------+----------------------------------------------------------------------------------------+

key
~~~~

Optional. Path to the private key of ``certificate``. Set both or neither. If set, the path must exist on disk at startup time.

+----------------------+------------------------------------------------------------------------------------------+
| **Default value**    | None                                                                                     |
+----------------------+------------------------------------------------------------------------------------------+
| **Allowed values**   | Absolute path, or a path relative to /var/wazuh-manager, to a PEM-encoded private key    |
|                      | directly in /etc/wazuh-manager/certs (existence checked at startup)                      |
+----------------------+------------------------------------------------------------------------------------------+

Sample configuration
---------------------

Single node:

.. code-block:: xml

   <indexer>
     <hosts>
       <host>https://127.0.0.1:9200</host>
     </hosts>
     <ssl>
       <certificate_authorities>
         <ca>/etc/wazuh-manager/certs/indexer-ca.pem</ca>
       </certificate_authorities>
     </ssl>
   </indexer>

Multi-node cluster:

.. code-block:: xml

   <indexer>
     <hosts>
       <host>https://127.0.0.1:9200</host>
       <host>https://10.0.0.2:9200</host>
       <host>https://10.0.0.3:9200</host>
     </hosts>
     <ssl>
       <certificate_authorities>
         <ca>/etc/wazuh-manager/certs/indexer-ca.pem</ca>
       </certificate_authorities>
     </ssl>
   </indexer>

Wazuh indexer credentials
--------------------------

The Wazuh manager authenticates to the Wazuh indexer with the username and password stored in its keystore. They're never set in ``wazuh-manager.conf``. The credential resolver (``wazuh-manager-resolve-credentials``) stores them during the installation and before every start: the username is ``wazuh-manager``, and the password is the first value of ``WAZUH_INDEXER_MANAGER_PASSWORD`` it finds in:

#. The environment of the installation command.
#. ``/etc/wazuh-manager/local.env``.
#. ``/etc/wazuh-indexer/export/credentials.env``, when the Wazuh indexer is installed on the same host.

When the Wazuh indexer is on the same host, the resolver also imports its CA into ``/etc/wazuh-manager/certs/indexer-ca.pem``. When the Wazuh indexer is on another host, copy ``/etc/wazuh-indexer/export/ca.pem`` from a Wazuh indexer node to ``/etc/wazuh-manager/certs/indexer-ca.pem``. Set its owner to ``root:wazuh-manager`` and its mode to ``0640``.

If the password or the CA is missing, the Wazuh manager doesn't start, and ``wazuh-manager-control`` prints a ``MISSING`` line that names the missing item, then ``Unresolved credentials. Exiting``. With ``-j``, its JSON output has error 21. See :doc:`wazuh-manager-control </user-manual/reference/tools/wazuh-manager-control>` in Tools.

The resolver never replaces a password already in the keystore. After you change the ``wazuh-manager`` password on the Wazuh indexer, write the new one with ``wazuh-manager-keystore`` and restart the Wazuh manager:

.. code-block:: console
   :emphasize-lines: 1

   # echo '<PASSWORD>' | /var/wazuh-manager/bin/wazuh-manager-keystore -f indexer -k password
   # systemctl restart wazuh-manager

Verifying connectivity
------------------------

Run the following command as root to verify connectivity to the Wazuh indexer. It uses the same CA certificate and ``wazuh-manager`` password, read from the keystore, as the Wazuh manager. Replace ``<WAZUH_INDEXER_ADDRESS>`` with a Wazuh indexer address from the output of ``/var/wazuh-manager/bin/wazuh-manager-conf get indexer.hosts``:

.. code-block:: console
   :emphasize-lines: 3

   # curl --cacert /etc/wazuh-manager/certs/indexer-ca.pem \
        -u "wazuh-manager:$(/var/wazuh-manager/bin/wazuh-manager-keystore -f indexer -k password -g)" \
        https://<WAZUH_INDEXER_ADDRESS>:9200/_cluster/health

A successful response returns the Wazuh indexer cluster health information with a status such as ``green`` or ``yellow``.
