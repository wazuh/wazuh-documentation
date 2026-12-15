.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: Wazuh can be integrated with several Identity Providers (IdP) to implement Single Sign-On (SSO). Learn more about it in this section of the Wazuh documentation.

Single Sign-On
==============

Single sign-on (SSO) lets users log in to the Wazuh dashboard with their identity provider (IdP) account. Wazuh uses the Security Assertion Markup Language (SAML) standard, and the group or role that the IdP sends sets the user's access in Wazuh. Internal users, such as ``admin``, keep logging in with a user name and password.

You need a running Wazuh installation and an account with administrator privileges on the Wazuh dashboard. To install Wazuh, see the :doc:`installation guide </installation-guide/index>`.

Required parameters
-------------------

The following parameters are required in the ``saml_auth_domain`` section of the ``/etc/wazuh-indexer/wazuh-indexer-security/config.yml`` file on the Wazuh indexer:

-  ``idp.metadata_url``: URL of the IdP metadata XML for your SAML app. Use it or ``idp.metadata_file``.
-  ``idp.metadata_file``: Path to the IdP metadata XML file, when the IdP gives you a file instead of a URL. Use it or ``idp.metadata_url``.
-  ``idp.entity_id``: Entity ID of the Identity Provider. This is a unique value assigned to an Identity Provider.
-  ``sp.entity_id``: Entity ID that identifies Wazuh to the IdP. It must match the identifier you set in the IdP app.
-  ``kibana_url``: URL to access the Wazuh dashboard.
-  ``roles_key``: Name of the SAML assertion attribute that carries the user's groups or roles.
-  ``exchange_key``: The key that the Wazuh indexer uses to sign the token it issues after a successful SAML login. It must be a valid base64url string, such as the 64-character output of ``openssl rand -hex 32``.

.. note::

   -  You can use your own group and role names.
   -  The values in the IdP and in the SAML configuration of the Wazuh indexer are case-sensitive and must match exactly.
   -  Clear the browser cache and cookies before you start.
   -  On a Wazuh Kubernetes deployment, run the commands in a Wazuh indexer pod, for example with ``kubectl exec``. In the pod, the certificates are in ``/usr/share/wazuh-indexer/config/certs/`` and the security configuration files are in ``/usr/share/wazuh-indexer/config/wazuh-indexer-security/``. Use these paths in the ``securityadmin`` commands.
   -  Each IdP group maps to one backend role. To add another role, such as read-only, create another group for it.
   -  Each domain in the ``authc`` section of ``/etc/wazuh-indexer/wazuh-indexer-security/config.yml`` needs its own ``order`` value. The Wazuh indexer keeps one domain for each ``order`` value and ignores the others. If you already set up LDAP authentication with ``order: 1``, use ``order: 2`` in ``saml_auth_domain``.

Identity Providers
------------------

Each IdP section sets up an administrator role and a read-only role. Each role has three parts: IdP, Wazuh indexer, and Wazuh dashboard configuration. In the IdP, you create a SAML app and a group for the role. In the Wazuh indexer, you add the IdP to the saml_auth_domain section of config.yml. You then map the group to a Wazuh indexer role and, in the Wazuh dashboard, to a Wazuh manager API role.

.. toctree::
   :maxdepth: 1

   okta
   microsoft-entra-id
   pingone
   google
   jumpcloud
   onelogin
   keycloak
   authentik

If single sign-on fails
-----------------------

If two domains in the ``authc`` section use the same ``order`` value, the ``securityadmin`` script still reports success, but single sign-on fails. **Log in with single sign-on** opens a **Single sign-on failed** page that reads ``The identity provider configuration was rejected by the indexer. Contact your administrator.`` The Wazuh dashboard log shows ``Failed to get saml header`` with ``Authentication finally failed``. To fix it, set a different ``order`` value in ``saml_auth_domain`` and run the ``securityadmin`` script again.

.. thumbnail:: /images/single-sign-on/single-sign-on-failed-page.png
   :title: Single sign-on failed page
   :alt: Wazuh dashboard Single sign-on failed page saying the indexer rejected the identity provider configuration, with a Back to login button.
   :align: center
   :width: 80%
