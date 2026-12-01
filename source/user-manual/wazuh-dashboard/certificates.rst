.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
  :description: Learn more about certificates deployment in this section of the Wazuh user manual.

Certificates deployment
=======================

SSL certificates secure communication between Wazuh components and verify the identity of participating nodes. The Wazuh certificates tool generates the SSL/TLS certificates of a Wazuh deployment, including the root certificate authority (CA), node certificates, and administrative certificates. The :ref:`installation guide <installation_guide>` uses the Wazuh certificates tool to create certificates. You can also use any other certificate generation method, such as `OpenSSL <https://www.openssl.org/>`__. The Wazuh dashboard issues its own certificate at installation, so the dashboard node in ``config.yml`` is optional. See :ref:`dashboard_certificate`. For the options of the tool, its ``config.yml`` file, and the root CA directory, see :doc:`Wazuh certs tool </user-manual/reference/installation-utilities/certs-tools>`.

.. _dashboard_certificate:

The Wazuh dashboard certificate
-------------------------------

The Wazuh dashboard does not need the Wazuh certificates tool. At installation, it creates its own certificate authority (CA) and issues the certificate it serves to browsers. The files are in ``/etc/wazuh-dashboard``:

-  ``ca/root-ca.pem`` and ``ca/root-ca.key``: the Wazuh dashboard CA. Only root can read this directory.
-  ``export/ca.pem``: a copy of the Wazuh dashboard CA certificate. Import it into your browsers to trust the Wazuh dashboard.
-  ``certs/dashboard.pem`` and ``certs/dashboard-key.pem``: the certificate and key that the Wazuh dashboard serves.
-  ``certs/indexer-ca.pem`` and ``certs/manager-ca.pem``: the CA certificates that the Wazuh dashboard uses to verify the Wazuh indexer and the Wazuh manager API.

Every file that the Wazuh dashboard reads must be owned by root, must not be writable by group or others, and must not be a symbolic link. The ``certs`` directory and its files belong to the ``wazuh-dashboard`` group, with modes ``0750`` and ``0640``. Otherwise, the Wazuh dashboard does not start.

.. _dashboard_certificate_issue:

Issuing a new Wazuh dashboard certificate
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

The certificate includes the host name and the IP addresses of the host, plus ``localhost``, ``127.0.0.1``, and ``::1``. To set other names or addresses, add the following line to ``/etc/wazuh-dashboard/local.env``. The list replaces the host name and the IP addresses, so include every name and address in use. The certificate always keeps ``localhost``, ``127.0.0.1``, and ``::1``. If the file does not exist, create it owned by root with mode ``0600``.

.. code-block:: ini

   WAZUH_DASHBOARD_CERT_SANS=<DNS_NAME>,<IP_ADDRESS>

Replace ``<DNS_NAME>`` and ``<IP_ADDRESS>`` with the names and addresses that users reach the Wazuh dashboard at, separated by commas. Then remove the current certificate, issue a new one, and restart the Wazuh dashboard:

.. code-block:: console

   # rm /etc/wazuh-dashboard/certs/dashboard.pem /etc/wazuh-dashboard/certs/dashboard-key.pem
   # /usr/share/wazuh-dashboard/bin/resolve-credentials --install
   # systemctl restart wazuh-dashboard

Using your own certificate authority
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

To issue the Wazuh dashboard certificate from your own CA, place its certificate and RSA private key in ``/etc/wazuh-dashboard/ca`` before you install the Wazuh dashboard. Replace ``<CA_CERTIFICATE>`` and ``<CA_KEY>`` with the full paths of your CA files:

.. code-block:: console
   :emphasize-lines: 3,4

   # install -d -m 0750 -o root -g root /etc/wazuh-dashboard
   # install -d -m 0700 -o root -g root /etc/wazuh-dashboard/ca
   # install -m 0644 -o root -g root <CA_CERTIFICATE> /etc/wazuh-dashboard/ca/root-ca.pem
   # install -m 0400 -o root -g root <CA_KEY> /etc/wazuh-dashboard/ca/root-ca.key

The installation issues the Wazuh dashboard certificate from this CA and publishes the CA certificate as ``/etc/wazuh-dashboard/export/ca.pem``. The Wazuh dashboard keeps the CA files you placed.

On an installed Wazuh dashboard, replace the two files in ``/etc/wazuh-dashboard/ca`` the same way and remove ``/etc/wazuh-dashboard/ca/.wazuh-dashboard-bootstrap-ca``. Then follow :ref:`dashboard_certificate_issue`.

Removing the Wazuh dashboard RPM package deletes ``/etc/wazuh-dashboard/ca``, including the private key. Back up the directory first.

To back up ``/etc/wazuh-dashboard``, which holds the Wazuh dashboard settings, keystore, and certificates, run the following commands:

.. code-block:: console

   # systemctl stop wazuh-dashboard
   # tar -cpzf wazuh-dashboard-backup.tar.gz /etc/wazuh-dashboard
   # systemctl start wazuh-dashboard

The archive contains the CA private key, so store it where only root can read it.

.. _dashboard_certificate_elsewhere:

Using a certificate issued elsewhere
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

You can serve a certificate from the Wazuh certificates tool or from your own public key infrastructure (PKI) instead of the issued one. Copy the certificate and its key over the issued pair, then restart the Wazuh dashboard. Replace ``<CERTIFICATE>`` and ``<KEY>`` with the full paths of your files:

.. code-block:: console
   :emphasize-lines: 1,2

   # install -m 0640 -o root -g wazuh-dashboard <CERTIFICATE> /etc/wazuh-dashboard/certs/dashboard.pem
   # install -m 0640 -o root -g wazuh-dashboard <KEY> /etc/wazuh-dashboard/certs/dashboard-key.pem
   # systemctl restart wazuh-dashboard

For a pair from the Wazuh certificates tool, use ``dashboard.pem`` and ``dashboard-key.pem`` from the ``wazuh-certificates`` directory. Browsers then trust the CA that issued the pair, such as ``root-ca.pem`` from the same directory, instead of ``/etc/wazuh-dashboard/export/ca.pem``. The Wazuh dashboard keeps this pair across restarts and upgrades.

.. toctree::
   :maxdepth: 2

   configuring-third-party-certs/index