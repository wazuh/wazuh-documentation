.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: The Wazuh indexer connector bridges the Wazuh manager and the Wazuh indexer to forward and synchronize processed events. Learn more in this section of the documentation.

Wazuh indexer connector
=======================

The Wazuh indexer connector sends events, vulnerability results, and Wazuh agent state to the Wazuh indexer. It also pulls the decoders, policies, and threat intelligence that the Wazuh normalization engine uses. The ``wazuh-manager-clusterd`` daemon also reads the ``<indexer>`` block of the Wazuh manager configuration and connects to the Wazuh indexer through its own client.

The connector uses TLS and checks the Wazuh indexer certificate against the Wazuh indexer CA. It logs in as the ``wazuh-manager`` user, with the password stored in the :doc:`Wazuh manager keystore </user-manual/reference/tools/wazuh-manager-keystore>`. Without these credentials, the Wazuh manager doesn't start, and ``wazuh-manager-control`` prints :ref:`Unresolved credentials. Exiting <manager_credentials_start_refusals_and_troubleshooting>`.

To change these credentials, follow these steps. These steps change only the credentials that the Wazuh manager stores in its keystore. The new values must match a user that already exists on the Wazuh indexer. Run the steps as root.

#. Create a file whose first line is the new password, and restrict it to root, for example with ``chmod 600``.

#. Store the user name: ``/var/wazuh-manager/bin/wazuh-manager-keystore -f indexer -k username -v <USERNAME>``

#. Store the password: ``/var/wazuh-manager/bin/wazuh-manager-keystore -f indexer -k password -vp <PASSWORD_FILE>``

#. Delete the password file.

#. If the Wazuh indexer runs on the same endpoint, also set ``WAZUH_INDEXER_MANAGER_PASSWORD`` to the new password in :ref:`/etc/wazuh-manager/local.env <manager_credentials_local_env>`, so the next start keeps it.

#. Run ``/var/wazuh-manager/bin/wazuh-manager-control check``.

#. When every check passes, restart the Wazuh manager with ``systemctl restart wazuh-manager``.

#. Confirm that ``/var/wazuh-manager/logs/wazuh-manager.log`` shows ``The indexer is reachable; inventory documents can be delivered.``

Where ``<USERNAME>`` is the Wazuh indexer user that the Wazuh manager authenticates as, ``wazuh-manager`` by default, and ``<PASSWORD_FILE>`` is a file whose first line is the password. The ``-f`` option selects the keystore family, ``-k`` selects the key, ``-v`` sets the value, and ``-vp`` reads the value from the first line of a file.

The credential resolver doesn't replace a password that is already in the keystore with a value from the environment or :ref:`/etc/wazuh-manager/local.env <manager_credentials_local_env>`, so the password you set persists across restarts. When the Wazuh indexer runs on the same endpoint and ``local.env`` doesn't set ``WAZUH_INDEXER_MANAGER_PASSWORD``, the resolver reads the password from ``/etc/wazuh-indexer/export/credentials.env`` instead. If that value differs from the stored one, for example after you reinstall the Wazuh indexer, every start replaces the stored password and prints ``replaced the indexer password in the keystore with the one from /etc/wazuh-indexer/export/credentials.env:<LINE>``.

.. warning::

   The indexer connector uses in-memory buffering. It discards buffered documents when the Wazuh manager stops or restarts. Ensure that the :doc:`Wazuh indexer cluster </user-manual/wazuh-indexer-cluster/index>` can handle the expected data volume and event rate rather than relying on the Wazuh manager to absorb sustained indexing delays.

Configuration
-------------

Configure the Wazuh indexer connector in the ``<indexer>`` block of the ``/etc/wazuh-manager/wazuh-manager.conf`` file on the Wazuh manager. The default configuration is shown below:

.. code-block:: xml
   :emphasize-lines: 3-12

   <wazuh_config>
     ...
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
     ...
   </wazuh_config>

Where:

-  ``<indexer>`` specifies the configuration options for the Wazuh indexer connector.
-  ``<hosts>`` specifies a list of Wazuh indexer nodes to connect to. Use the ``<host>`` option to set up each node connection.
-  ``<host>`` specifies the URL of a Wazuh indexer node to connect to. The URL must start with ``http://`` or ``https://`` and include the Wazuh indexer port, 9200 by default. Without a port, the Wazuh manager uses the scheme's default port (``443`` for ``https://``, ``80`` for ``http://``) and can't reach the Wazuh indexer. For example, ``https://192.168.3.2:9200``. On an all-in-one deployment, the installer sets it to the loopback address ``https://127.0.0.1:9200``. On a distributed deployment, it sets the address of the Wazuh indexer node.
-  ``<ssl>`` specifies the configuration options for the SSL parameters.
-  ``<certificate_authorities>`` specifies a path to one or more certificate authority (CA) certificates used to verify the Wazuh indexer TLS certificate. Use the ``<ca>`` option for setting up each CA certificate file path.
-  ``<ca>`` specifies the root CA certificate for HTTPS server verifications. The installer sets it to ``/etc/wazuh-manager/certs/indexer-ca.pem``, the CA of the Wazuh indexer. When the option is absent, the default is an empty list, which makes the connector use the system trust store. If a host uses ``https://`` and the system has no CA bundle, ``wazuh-manager-control check`` and the Wazuh manager start refuse the configuration. The allowed value is an absolute path to a PEM-encoded CA certificate in ``/etc/wazuh-manager/certs``.
-  ``<certificate>`` specifies the path to a client TLS certificate that the Wazuh manager presents to a :ref:`Wazuh indexer that requires client certificates <manager_credentials_trust_a_remote_wazuh_indexer>`. The installer doesn't set it. The default is empty, which means no client certificate, and the connector authenticates with the ``wazuh-manager`` user and password only. Set ``<certificate>`` and ``<key>`` together. The client certificate must be issued by the Wazuh indexer CA and include the clientAuth extended key usage. The allowed value is an absolute path to a PEM-encoded certificate in ``/etc/wazuh-manager/certs``, for example ``/etc/wazuh-manager/certs/indexer-connector.pem``.
-  ``<key>`` specifies the path to the private key of the client certificate. The installer doesn't set it. The default is empty. Set it together with ``<certificate>``. The allowed value is an absolute path to a PEM-encoded private key in ``/etc/wazuh-manager/certs``, for example ``/etc/wazuh-manager/certs/indexer-connector-key.pem``.

You can learn more about the available configuration options in the :doc:`indexer </user-manual/reference/wazuh-manager-conf/indexer>` section of the reference guide.
