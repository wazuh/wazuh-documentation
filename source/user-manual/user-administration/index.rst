.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: Wazuh lets you control who can access the platform and what they can do. Learn how to manage passwords, create internal users with RBAC, enable single sign-on (SSO), and integrate with Active Directory or LDAP.

User administration
===================

Control who can log in to the Wazuh dashboard and what each user can see and do. Choose how users log in. Internal users live in the Wazuh indexer and need no other system. Single sign-on suits organizations that use a SAML identity provider (IdP). Active Directory and LDAP integration suits organizations that keep their accounts in a directory.

Password management shows how to change the passwords of the Wazuh indexer users and the Wazuh manager API users with the ``wazuh-passwords-tool.sh`` script.

RBAC explains how to create Wazuh indexer users, also known as internal users, assign them roles, and map them to Wazuh manager API roles. You can create an admin user, a read-only user, or a custom user, and limit a user to one agent group.

Single Sign-On lets users log in to the Wazuh dashboard with their IdP account, and their IdP group sets their role in Wazuh. It covers Okta, Microsoft Entra ID, PingOne, Google Workspace, JumpCloud, OneLogin, Keycloak, and authentik.

Active Directory and LDAP integration lets users log in to the Wazuh dashboard with their directory account and maps their directory groups to Wazuh roles.

.. toctree::
   :maxdepth: 3

   password-management
   Internal users and RBAC <rbac>
   single-sign-on/index
   ldap
