.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: Learn how to configure RBAC policies, roles, rules, and users in the Wazuh manager API.

Wazuh RBAC configuration
========================

.. note::

   You must authenticate to the Wazuh manager API before attempting to add or modify any RBAC configuration, such as policies, roles, users, or security rules. See the :ref:`authentication <api_getting_started_authentication>` section for authentication instructions.

.. _api_rbac_configuration_create_a_new_policy:

Create a new policy
-------------------

Policies specify which actions you can take on given resources. You can use the :api-ref:`POST /security/policies <operation/api.controllers.security_controller.add_policy>` endpoint to create a new policy.

For example, a Managed Security Service Provider (MSSP) can grant a group of analysts in "Team Alpha" access to Wazuh agents in a specific customer's environment. To do this, you must create a policy outlining permissible actions on those agents. Define the necessary policy as follows:

.. code-block:: json

   {
     "name": "customer_x_agents",
     "policy": {
       "actions": [
         "agent:read"
       ],
       "resources": [
         "agent:id:001",
         "agent:id:002",
         "agent:id:003",
         "agent:id:004"
       ],
       "effect": "allow"
     }
   }

To create this policy, use the following Wazuh manager API request:

.. code-block:: console

   # curl -k -X POST "https://<WAZUH_MANAGER_IP_ADDRESS>:55000/security/policies?pretty=true" -H "Authorization: Bearer $TOKEN" -H "Content-Type: application/json" -d "{\"name\":\"customer_x_agents\",\"policy\":{\"actions\":[\"agent:read\"],\"resources\":[\"agent:id:001\",\"agent:id:002\",\"agent:id:003\",\"agent:id:004\"],\"effect\":\"allow\"}}"

The Wazuh manager API response is similar to the following. Note the highlighted policy ID, which you use later to assign the policy to the role:

.. code-block:: json
   :class: output
   :emphasize-lines: 5

   {
     "data": {
       "affected_items": [
         {
           "id": 100,
           "name": "customer_x_agents",
           "policy": {
             "actions": [
               "agent:read"
             ],
             "resources": [
               "agent:id:001",
               "agent:id:002",
               "agent:id:003",
               "agent:id:004"
             ],
             "effect": "allow"
           },
           "roles": []
         }
       ],
       "total_affected_items": 1,
       "total_failed_items": 0,
       "failed_items": []
     },
     "message": "Policy was successfully created",
     "error": 0
   }

This policy grants read access to Wazuh agents with IDs ``001``, ``002``, ``003``, and ``004``. You can create additional policies as needed and modify any policy, for example, to add new agents.

To retrieve the policy ID and other information, use the :api-ref:`GET /security/policies endpoint <operation/api.controllers.security_controller.get_policies>`. For a comprehensive list of resources and actions, refer to the :doc:`RBAC reference </user-manual/api/rbac/reference>` section.

Create a new role
-----------------

Roles are links between users and policies. You can assign multiple users to the same role and link multiple policies to a role. Create roles using the :api-ref:`POST /security/roles <operation/api.controllers.security_controller.add_role>` endpoint.

To continue the "Team Alpha" example in an MSSP, create the following role. You assign "Team Alpha" to it later:

.. code-block:: json

   {
     "name": "team-alpha"
   }

To create this role, use the following Wazuh manager API request:

.. code-block:: console

   # curl -k -X POST "https://<WAZUH_MANAGER_IP_ADDRESS>:55000/security/roles?pretty=true" -H "accept: application/json" -H "Authorization: Bearer $TOKEN" -H "Content-Type: application/json" -d "{\"name\":\"team-alpha\"}"

The Wazuh manager API response is similar to the following. Note the highlighted role ID, which you use later to link policies to this role:

.. code-block:: json
   :class: output
   :emphasize-lines: 5

   {
     "data": {
       "affected_items": [
         {
           "id": 100,
           "name": "team-alpha",
           "policies": [],
           "users": [],
           "rules": []
         }
       ],
       "total_affected_items": 1,
       "total_failed_items": 0,
       "failed_items": []
     },
     "message": "Role was successfully created",
     "error": 0
   }

.. _api_rbac_configuration_create_a_new_user:

Create a new user
-----------------

Create a new user by sending a request to the :api-ref:`POST /security/users <operation/api.controllers.security_controller.create_user>` endpoint. Specify the following information, using ``alpha-member-1`` as an example username:

.. code-block:: json

   {
     "username": "alpha-member-1",
     "password": "Alpha-Member-1"
   }

To create this user, use the following Wazuh manager API request:

.. code-block:: console

   # curl -k -X POST "https://<WAZUH_MANAGER_IP_ADDRESS>:55000/security/users?pretty=true" -H "accept: application/json" -H "Authorization: Bearer $TOKEN" -H "Content-Type: application/json" -d "{\"username\":\"alpha-member-1\",\"password\":\"Alpha-Member-1\"}"

The Wazuh manager API response is similar to the following:

.. code-block:: json
   :class: output

   {
      "data": {
         "affected_items": [
            {
               "id": 100,
               "username": "alpha-member-1",
               "allow_run_as": false,
               "roles": []
            }
         ],
         "total_affected_items": 1,
         "total_failed_items": 0,
         "failed_items": []
      },
      "message": "User was successfully created",
      "error": 0
   }

The ``allow_run_as`` parameter on the highlighted line is set to ``false`` by default. When set to ``true``, it enables the user to log in using an authorization context (``auth_context``), which allows automatic role assignment based on rules.

See the :doc:`authorization context </user-manual/api/rbac/auth-context>` section for more details.

.. _api_rbac_configuration_assign_policies_to_roles:

Assign policies to roles
------------------------

You assign one or more policies to a role using the :api-ref:`POST /security/roles/{role_id}/policies <operation/api.controllers.security_controller.set_role_policy>` endpoint. This endpoint requires the role ID and the policy IDs you want to link. A role can have multiple policies, and a policy can link to multiple roles.

The :api-ref:`POST /security/roles/{role_id}/policies <operation/api.controllers.security_controller.set_role_policy>` endpoint includes an optional ``position`` parameter that determines the order of policy application, because policies can conflict. For details on managing these conflicts, see the :ref:`priority of roles and policies <api_rbac_configuration_priority_of_roles_and_policies>` section.

The following request assigns the "``customer_x_agents``" policy from the :ref:`create a new policy <api_rbac_configuration_create_a_new_policy>` section to the "``team-alpha``" role. Both ``role_id`` and ``policy_id`` are 100:

.. code-block:: console

   # curl -k -X POST "https://<WAZUH_MANAGER_IP_ADDRESS>:55000/security/roles/100/policies?policy_ids=100&pretty=true" -H "Authorization: Bearer $TOKEN"

The command output looks similar to this:

.. code-block:: json
   :class: output

   {
     "data": {
       "affected_items": [
         {
           "id": 100,
           "name": "team-alpha",
           "policies": [
             100
           ],
           "users": [],
           "rules": []
         }
       ],
       "total_affected_items": 1,
       "total_failed_items": 0,
       "failed_items": []
     },
     "message": "All policies were linked to role 100",
     "error": 0
   }

.. _api_rbac_configuration_assign_roles_to_a_user:

Assign roles to a user
----------------------

Use the :api-ref:`POST /security/users/{user_id}/roles <tag/Security/operation/api.controllers.security_controller.set_user_role>` endpoint to assign users to one or more roles. You can add existing users to a role by specifying the user ID and role ID you want to assign.

The :api-ref:`POST /security/users/{user_id}/roles <tag/Security/operation/api.controllers.security_controller.set_user_role>` endpoint features an optional ``position`` parameter to set the order of role application, which is crucial when roles contain conflicting policies. For more details, see :ref:`priority of roles and policies <api_rbac_configuration_priority_of_roles_and_policies>`.

For example, the following request assigns the ``team-alpha`` role, with ``role_id`` 100, to the user ``alpha-member-1``. Replace ``<USER_ID>`` with the ``id`` value returned when you created ``alpha-member-1``. The first user you create gets ID 100, and each later user gets the next ID. If you ran the POST example in :doc:`Practical examples </user-manual/api/api-examples>` first, the ID is 101:

.. code-block:: console

   # curl -k -X POST "https://<WAZUH_MANAGER_IP_ADDRESS>:55000/security/users/<USER_ID>/roles?role_ids=100&pretty=true" -H "Authorization: Bearer $TOKEN"

Expected successful response:

.. code-block:: json
   :class: output

   {
      "data": {
         "affected_items": [
            {
               "id": 100,
               "username": "alpha-member-1",
               "allow_run_as": false,
               "roles": [
                  100
               ]
            }
         ],
         "total_affected_items": 1,
         "total_failed_items": 0,
         "failed_items": []
      },
      "message": "All roles were linked to user alpha-member-1",
      "error": 0
   }

The user can now execute actions defined in its policies by linking "``alpha-member-1``" to the "``team-alpha``" role.

Check the policies of the current user
--------------------------------------

Log in as ``alpha-member-1`` to confirm that the ``team-alpha`` role grants read access only to Wazuh agents ``001`` to ``004``.

#. Obtain a token as ``alpha-member-1`` and store it in the ``TOKEN_ALPHA`` variable:

   .. code-block:: console

      # TOKEN_ALPHA=$(curl -s -u alpha-member-1:Alpha-Member-1 -k -X POST "https://<WAZUH_MANAGER_IP_ADDRESS>:55000/security/user/authenticate?raw=true")

#. List the Wazuh agents with this token:

   .. code-block:: console

      # curl -k -s "https://<WAZUH_MANAGER_IP_ADDRESS>:55000/agents?pretty=true&select=id,name,status" -H "Authorization: Bearer $TOKEN_ALPHA"

   The command output looks similar to this:

   .. code-block:: json
      :class: output

      {
         "data": {
            "affected_items": [
               {
                  "id": "001",
                  "name": "Ubuntu-24.04",
                  "status": "active"
               },
               {
                  "id": "002",
                  "name": "Windows-11",
                  "status": "active"
               },
               {
                  "id": "003",
                  "name": "UBUNTU_AGENT_01",
                  "status": "active"
               }
            ],
            "total_affected_items": 3,
            "total_failed_items": 0,
            "failed_items": []
         },
         "message": "All selected agents information was returned",
         "error": 0
      }

   The response lists only the Wazuh agents among ``001`` to ``004`` that exist, here ``001``, ``002``, and ``003``. An ID in the policy without a Wazuh agent, such as ``004`` here, causes no error. The response leaves out every other Wazuh agent.

#. Get the information of the current user:

   .. code-block:: console

      # curl -k -s "https://<WAZUH_MANAGER_IP_ADDRESS>:55000/security/users/me?pretty=true" -H "Authorization: Bearer $TOKEN_ALPHA"

   The command output looks similar to this:

   .. code-block:: json
      :class: output

      {
         "data": {
            "affected_items": [
               {
                  "id": 100,
                  "username": "alpha-member-1",
                  "allow_run_as": false,
                  "roles": [
                     {
                        "id": 100,
                        "name": "team-alpha"
                     }
                  ]
               }
            ],
            "total_affected_items": 1,
            "total_failed_items": 0,
            "failed_items": []
         },
         "message": "Current user information was returned",
         "error": 0
      }

   The roles list shows the ``team-alpha`` role by ID and name.

#. View the final policies applied to the current user:

   .. code-block:: console

      # curl -k -s "https://<WAZUH_MANAGER_IP_ADDRESS>:55000/security/users/me/policies?pretty=true" -H "Authorization: Bearer $TOKEN_ALPHA"

   The command output looks similar to this:

   .. code-block:: json
      :class: output

      {
         "data": {
            "agent:read": {
               "agent:id:001": "allow",
               "agent:id:002": "allow",
               "agent:id:003": "allow",
               "agent:id:004": "allow"
            },
            "rbac_mode": "white"
         },
         "message": "Current user processed policies information was returned",
         "error": 0
      }

The response lists ``agent:read`` with the ``allow`` effect on ``agent:id:001`` to ``agent:id:004``, the resources of the ``customer_x_agents`` policy, followed by the RBAC mode.

.. _api_rbac_configuration_priority_of_roles_and_policies:

Priority of roles and policies
------------------------------

When a role has multiple policies or a user has multiple roles with conflicting permissions, the priority determines the final permission. For example, one policy says allow and another says deny for the same action on the same resource. A simple rule is the last applied policy or role wins.

Consider this example:

.. code-block:: yaml
   :emphasize-lines: 7,13

   example_role:
       policy0:
           actions:
               agent:read
           resources:
               agent:id:001
           effect: allow
       policy1:
           actions:
               agent:read
           resources:
               agent:id:001
           effect: deny

In this scenario, "``example_role``" links to both ``policy0``, allowing reading of agent ``001``, and ``policy1``, denying it. The system applies the most recently added policy to the role. Thus, the policy listed last when viewing the role's policies with the :api-ref:`GET /security/roles endpoint <operation/api.controllers.security_controller.get_roles>` takes precedence. Here, the user does not have permission to read agent ``001``.

The same principle applies when a user has multiple roles; the last applied role dictates behavior in conflicts.

How the position parameter sets priority
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

You can specify a policy's position in the list (starting at 0) using the ``position`` parameter when creating a new policy-role or role-user relationship. With it, you can place a new, conflicting policy in a different list position to override a subsequent policy.

For instance, if you link ``policy1`` to ``example_role`` with the ``position`` parameter set to ``0``, it takes the first position in the list. As a result, ``policy0`` applies last and grants the user read access to agent ``001``:

.. code-block:: yaml
   :emphasize-lines: 7,13

   example_role:
       policy1:
           actions:
               agent:read
           resources:
               agent:id:001
           effect: deny
       policy0:
           actions:
               agent:read
           resources:
               agent:id:001
           effect: allow

Example: Give an allow policy priority over a deny policy
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

-  Role ``example_role`` (``ID: 101``)
-  Policy ``policy-deny-read`` (``ID: 101``) deny read on ``agent:id:001``
-  Policy ``customer_x_agents`` (``ID: 100``) allow read on ``agent:id:001``

This example assumes that the role and both policies already exist. Create ``example_role`` with :api-ref:`POST /security/roles <operation/api.controllers.security_controller.add_role>` and ``policy-deny-read`` with :api-ref:`POST /security/policies <operation/api.controllers.security_controller.add_policy>`, as shown in the earlier sections. Replace ``101`` with the IDs that the Wazuh manager API returns. You want the ``allow`` policy to win. Assign the ``deny`` policy first (lower priority, position 0) and the ``allow`` policy second (higher priority, position 1).

#. Assign the deny policy at position 0 (lower priority):

   .. code-block:: console

      # curl -k -X POST "https://<WAZUH_MANAGER_IP_ADDRESS>:55000/security/roles/101/policies?policy_ids=101&position=0&pretty=true" \
           -H "Authorization: Bearer $TOKEN"

   The command output looks similar to this:

   .. code-block:: json
      :class: output

      {
        "data": {
          "affected_items": [
            {
              "id": 101,
              "name": "example_role",
              "policies": [
                101
              ],
              "users": [],
              "rules": []
            }
          ],
          "total_affected_items": 1,
          "total_failed_items": 0,
          "failed_items": []
        },
        "message": "All policies were linked to role 101",
        "error": 0
      }

#. Assign the allow policy at position 1 (higher priority, overrides deny):

   .. code-block:: console

      # curl -k -X POST "https://<WAZUH_MANAGER_IP_ADDRESS>:55000/security/roles/101/policies?policy_ids=100&position=1&pretty=true" \
           -H "Authorization: Bearer $TOKEN"

   The command output looks similar to this:

   .. code-block:: json
      :class: output

      {
        "data": {
          "affected_items": [
            {
              "id": 101,
              "name": "example_role",
              "policies": [
                101,
                100
              ],
              "users": [],
              "rules": []
            }
          ],
          "total_affected_items": 1,
          "total_failed_items": 0,
          "failed_items": []
        },
        "message": "All policies were linked to role 101",
        "error": 0
      }

   Even though the deny policy exists, the allow policy wins because it is applied last (higher position). A user with the ``example_role`` role can now read agent 001.

#. Verify the order:

   .. code-block:: console

      # curl -k -X GET "https://<WAZUH_MANAGER_IP_ADDRESS>:55000/security/roles?pretty=true&role_ids=101" \
           -H "Authorization: Bearer $TOKEN"

   .. note::

      The position parameter only applies when first assigning a policy to a role. It does not move a policy that is already linked. To reorder a policy, unlink it from the role and link it again at the new position.
