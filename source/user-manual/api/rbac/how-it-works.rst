.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: The operation of RBAC is based on the relationship between four components: users, roles, rules, and policies. Learn more here.

How it works
============

RBAC in the Wazuh manager API is built around four main components, which link each user to the permissions it holds.

-  **Users**: Entities who send requests to the Wazuh manager API endpoints.
-  **Roles**: Collections of access rights, each defined by specific rules and policies it is associated with. A role groups rules and policies together.
-  **Rules**: Conditions on the authorization context that grant a role at login.
-  **Policies**: Specific permissions that define allowed actions on resources.

You assign roles to users instead of individual policies, which makes permission management much easier. Update a role once, and every user with that role picks up the change. A role already carries its rules and policies, so you never assign a policy to a user directly.

RBAC in the Wazuh environment allows for precise access management. Consider the following example depicting fine-grained control of permissions assigned to roles within an organization:

-  **Security analysts**: They get **read-only** access to monitoring tools and incident reports. This access enables them to analyze and identify potential threats without the risk of changing any configurations or data.
-  **Security engineers**: They get full **read**, **modify**, and **delete** permissions on policies, rules, and system configurations. These permissions allow them to adjust security policies, modify system configurations, and update rules to respond to incidents.

This division of roles ensures that each team member has access tailored to their responsibilities and expertise. It enhances overall security by enforcing the principle of least privilege, giving team members only the access they need.

RBAC policies
-------------

Policies control the Wazuh manager API permissions using three elements: actions, resources, and effect.

An action is what a user can do. It names both the component the action belongs to and the action itself, written as ``component:action``. The structure it follows looks like the example below, where the restart of an agent is specified.

.. code-block:: none

   agent:restart

A resource is what an action applies to, such as agent ``001``, the agents in group ``default``, or a cluster node. Wazuh defines the resource types, and your deployment supplies the resources. Use ``*`` for every resource of a type. For example:

.. code-block:: none

   agent:id:001
   node:id:*

The effect is ``allow`` or ``deny``.

Secret values have actions of their own, so permission to read or change a configuration does not reveal them. The :doc:`RBAC reference </user-manual/api/rbac/reference>` lists the endpoints under ``cluster:read_secrets`` and ``agent:read_secrets``.

.. note::

   For the complete list of resources and actions, see the :doc:`RBAC reference </user-manual/api/rbac/reference>` section.

RBAC modes
----------

The RBAC mode decides what happens to an action that no policy covers. White mode, the default, denies it. Black mode allows it. A policy with an ``allow`` or ``deny`` effect works the same in both modes. We recommend white mode in production for maximum security. To change the RBAC mode, see :ref:`Update settings (PUT /security/config) <api_configuration_update_settings_put_security_config>`.
