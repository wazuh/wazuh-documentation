.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: This guide outlines how to start using the authorization context login method.

Authorization context
=====================

An authorization context is data a user sends at login, which the Wazuh manager API matches against security rules to assign roles.

Authorization context login method
----------------------------------

With the authorization context login, a user with ``allow_run_as`` enabled logs in with extra data, such as a name and a department. The Wazuh manager API matches the data against your rules and grants the roles those rules point to. The token carries only those roles. An empty context, ``{}``, matches no rule and gets no roles.

To allow a user to log in this way, see :ref:`Edit allow_run_as <api_rbac_auth_context_edit_allow_run_as>`.

The following image outlines the decision process for granting permissions through authorization context. It covers the steps from a user's login attempt to the assignment of permissions based on enabled settings and rule validation.

.. thumbnail:: /images/manual/api/granting-permissions-process-outline.png
   :title: Granting permissions process outline
   :alt: Granting permissions process outline
   :align: center
   :width: 80%

.. _api_rbac_auth_context_rules_and_roles:

Rules and roles
---------------

A rule defines logical and search operations that apply to an incoming authorization context. When the Wazuh manager API processes an authentication request through an authorization context, it checks all rules against it. It grants the user any roles associated with the rules that yield an affirmative result.

The following authorization context illustrates each operation in the rules and how it matches the examples:

.. code-block:: json

   {
       "name": "Initial_auth",
       "auth": {
           "name": "Wazuh",
           "office": ["20", "21", "30"]
       }
   }

Search operations
^^^^^^^^^^^^^^^^^

The search operations in the rules are used to search in the authorization context for a specific object or string.

-  ``MATCH``: This operation searches the authorization context for the structure indicated inside ``MATCH``. An **exact** match is not necessary. In the following case, it searches for an ``auth`` key and, within it, an ``office`` key whose value must contain the number ``20``:

   .. code-block:: json

      {
          "MATCH": {
              "auth": {
                  "office": "20"
              }
          }
      }
-  ``MATCH$``: This operation is the same as ``MATCH`` with the difference that it is strict in terms of content. It evaluates to **False** even if the clause is contained in a larger set (list) in the authorization context. The previous example does not evaluate to True, because the content of the ``auth`` key is not an exact match. For this rule to evaluate to True, use the exact list of values:

   .. code-block:: json

      {
          "MATCH$": {
              "auth": {
                  "office": ["20", "21", "30"]
              }
          }
      }
-  ``FIND``: This operation is a recursive ``MATCH``, up to eight levels deep, of the authorization context. ``MATCH`` searches the structure only at the root of the authorization context. In the ``FIND`` case, the operation also searches the nested objects, down to a key inside eight nested objects below the root. A key nested more deeply never matches, and the role is not granted. In the following example, you can omit the key auth, because the ``FIND`` operation searches for the key ``office`` inside all the authorization contexts:

   .. code-block:: json

      {
          "FIND": {
              "office": "20"
          }
      }
-  ``FIND$``: This operation is a recursive ``MATCH$``, up to eight levels deep, of the authorization context. As with the ``MATCH$`` operation, the exact list of values in the office key must be included for it to evaluate to True. The ``name`` is optional as it depends on how specific it needs to be:

   .. code-block:: json

      {
          "FIND$": {
              "name": "Wazuh",
              "office": ["20", "21", "30"]
          }
      }

Logical operations
^^^^^^^^^^^^^^^^^^

Rules combine clauses with the ``AND``, ``OR``, and ``NOT`` logical operations.

-  ``AND``: Requires all contained clauses to be true for the overall expression to be true. For example:

   .. code-block:: json

      {
          "AND": [
              {
                  "MATCH$": {
                      "name": "r'.+'"
                  }
              },
              {
                  "FIND": {
                      "auth": {
                          "office": "20"
                      }
                  }
              }
          ]
      }
-  ``OR``: The result is true if at least one of the enclosed clauses is satisfied. For example:

   .. code-block:: json

      {
          "OR": [
              {
                  "MATCH$": {
                      "name": "NameNotFound"
                  }
              },
              {
                  "FIND$": {
                      "auth": {
                          "name": "Wazuh",
                          "office": ["20", "21", "30"]
                      }
                  }
              }
          ]
      }
-  ``NOT``: This operation inverts the result of the enclosed clause, resulting in it being true only if the enclosed clause is false. For example:

   .. code-block:: json

      {
          "NOT": {
              "OR": [
                  {
                      "MATCH$": {
                          "name": "NameNotFound"
                      }
                  },
                  {
                      "FIND$": {
                          "auth": {
                              "name": "Wazuh",
                              "office": ["20", "30"]
                          }
                      }
                  }
              ]
          }
      }

Advanced examples
-----------------

Each of the following examples shows a rule as a :api-ref:`POST /security/rules <operation/api.controllers.security_controller.add_rule>` body, an authorization context, and whether the context matches the rule.

Example 1: OR rule that matches root-level keys
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

-  Send the following body to :api-ref:`POST /security/rules <operation/api.controllers.security_controller.add_rule>` to create the rule of this example:

   .. code-block:: json

      {
        "name": "First",
        "rule": {
          "OR": [
            {
              "FIND$": {
                "office": "r'^[0-9]+$'"
              }
            },
            {
              "AND": [
                {
                  "MATCH": {
                    "authLevel": "administrator",
                    "department": "Technical"
                  }
                }
              ]
            }
          ]
        }
      }

.. thumbnail:: /images/manual/api/example-1.png
   :title: Example 1
   :alt: Example 1
   :align: center
   :width: 80%

-  With the following authorization context, the user intends to gain the necessary permissions:

   .. code-block:: json

      {
          "name": "Eleventh_auth",
          "auth": {
              "test": "New",
              "department": [
                  "Technical1"
              ],
              "authLevel": [
                  "basic1"
              ]
          },
          "authLevel": [
              "administrator"
          ],
          "department": [
              "Technical"
          ]
      }

The ``OR`` operation in the rule contains two sub-operations. The first is a ``FIND$`` operation looking for an ``office`` key matching any positive number. The second is an ``AND`` operation requiring a ``MATCH`` on both ``authLevel`` as ``administrator`` and ``department`` as ``Technical``. The ``FIND$`` operation fails because the context has no office key. The ``AND`` operation succeeds, because the authorization context directly matches the required ``authLevel`` and ``department``. Consequently, since one of the conditions within the ``OR`` operation succeeds, the rule matches, allowing the authorization process to proceed.

Example 2: Nested rule that fails because MATCH searches only the root
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

-  Send the following body to :api-ref:`POST /security/rules <operation/api.controllers.security_controller.add_rule>` to create the rule of this example. Each ``r'...'`` value is a regular expression:

   .. code-block:: json

      {
        "name": "Second",
        "rule": {
          "AND": [
            {
              "MATCH": {
                "office": "r'^[0-9]+$'"
              }
            },
            {
              "FIND": {
                "r'^auth[a-zA-Z]+$'": [
                  "r'^admin[a-z0-9]+$'"
                ],
                "area": [
                  "agents"
                ]
              }
            },
            {
              "OR": [
                {
                  "MATCH$": {
                    "name": "Wazuh",
                    "office": "20"
                  }
                },
                {
                  "OR": [
                    {
                      "FIND": {
                        "department": [
                          "Commercial"
                        ]
                      }
                    },
                    {
                      "MATCH": {
                        "authLevel": [
                          "administrator"
                        ],
                        "department": [
                          "Technical"
                        ]
                      }
                    }
                  ]
                }
              ]
            }
          ]
        }
      }

.. thumbnail:: /images/manual/api/example-2.png
   :title: Example 2
   :alt: Example 2
   :align: center
   :width: 80%

-  For this match, the user uses the following authorization context:

   .. code-block:: json

      {
          "name": "First_example",
          "auth": {
              "disabled": false,
              "name": "Wazuh",
              "office": "20",
              "department": [
                  "Technical"
              ],
              "bindings": {
                  "authLevel": [
                      "basic",
                      "advanced-agents",
                      "administrator"
                  ],
                  "area": [
                      "agents",
                      "syscheck",
                      "syscollector"
                  ]
              },
              "test": {
                  "new": {
                      "test2": [
                          "new"
                      ],
                      "test3": {
                          "test4": [
                              "a",
                              "b",
                              "c",
                              "d4"
                          ]
                      }
                  },
                  "test": "new2"
              }
          }
      }

This context does not satisfy the rule. ``MATCH`` searches only at the root of the authorization context, and this context holds office under auth. The first ``MATCH`` clause of the outermost ``AND`` operation therefore fails. The ``FIND`` operation meets the criteria with the help of the regular expression matching. The concluding ``OR`` operation fails too. Its ``MATCH$`` clause looks for the name Wazuh and the office 20 at the root of the context. There, the name is First_example and there is no office key. Neither clause of the nested ``OR`` operation matches. An ``AND`` operation is true only when all its clauses are true, so the rule does not match. The login gets no role from this rule.

Grant roles at login with a rule
--------------------------------

Rules let a user with ``allow_run_as`` enabled get roles from the data it sends at login. The following steps continue the Team Alpha example from :doc:`Wazuh RBAC configuration </user-manual/api/rbac/configuration>`. They let ``alpha-member-1`` get the ``team-alpha`` role from a rule when it logs in with an authorization context. Complete them in order.

.. _api_rbac_auth_context_edit_allow_run_as:

Edit allow_run_as
^^^^^^^^^^^^^^^^^

By default, newly created users have the ``allow_run_as`` parameter set to ``false``. As a result, they can't authenticate with an authorization context, which rules need to assign roles.

To enable authorization context login for a user, set ``allow_run_as`` to ``true`` with the :api-ref:`PUT /security/users/{user_id}/run_as <operation/api.controllers.security_controller.edit_run_as>` endpoint. Replace ``<USER_ID>`` with the ID of ``alpha-member-1``. To enable the parameter, you also need ``security:update`` on all roles (``role:id:*``). A user with ``allow_run_as`` enabled can obtain any role that a rule maps. To disable it, you need only ``security:edit_run_as``. The change revokes the existing tokens of the user.

.. code-block:: console

   # curl -k -X PUT "https://<WAZUH_MANAGER_IP_ADDRESS>:55000/security/users/<USER_ID>/run_as?allow_run_as=true" -H "Authorization: Bearer $TOKEN"

The Wazuh manager API response is similar to the following:

.. code-block:: json
   :class: output

   {
     "data": {
       "affected_items": [{
         "id": 100,
         "username": "alpha-member-1",
         "allow_run_as": true,
         "roles": [
           100
         ]
       }],
       "total_affected_items": 1,
       "total_failed_items": 0,
       "failed_items": []
     },
     "message": "Parameter allow_run_as has been enabled for the user",
     "error": 0
   }

Create a new rule
^^^^^^^^^^^^^^^^^

Security rules check whether the ``auth_context`` sent at login matches specific conditions. If it matches a rule, the Wazuh manager API assigns the roles linked to that rule to the user for that login session only.

For example, the following rule, ``alpha_rule``, matches any authorization context that includes the key ``username`` with the value ``alpha-member-1``:

.. code-block:: json

   {
     "name": "alpha_rule",
     "rule": {
       "FIND": {
         "username": "alpha-member-1"
       }
     }
   }

The ``alpha_rule`` rule works as follows:

-  A user logs in and sends an ``auth_context`` that includes the key ``username`` with the value ``alpha-member-1``.
-  The rule matches, because ``FIND`` searches up to eight levels deep in the authorization context.
-  The Wazuh manager API assigns the roles linked to this rule to that user for the current session.

Rules assign roles from the data sent at login, so you don't need to assign roles to each user in advance.

Run the following command to create the rule:

.. code-block:: console

   # curl -k -X POST "https://<WAZUH_MANAGER_IP_ADDRESS>:55000/security/rules?pretty=true" -H "accept: application/json" -H "Authorization: Bearer $TOKEN" -H "Content-Type: application/json" -d "{\"name\":\"alpha_rule\",\"rule\":{\"FIND\":{\"username\":\"alpha-member-1\"}}}"

The Wazuh manager API response is similar to the following:

.. code-block:: json
   :class: output

   {
      "data": {
         "affected_items": [
            {
               "id": 100,
               "name": "alpha_rule",
               "rule": {
                  "FIND": {
                     "username": "alpha-member-1"
                  }
               },
               "roles": []
            }
         ],
         "total_affected_items": 1,
         "total_failed_items": 0,
         "failed_items": []
      },
      "message": "Security rule was successfully created",
      "error": 0
   }

For the operations you can use in a rule, see :ref:`Rules and roles <api_rbac_auth_context_rules_and_roles>`.

Assign rules to roles
^^^^^^^^^^^^^^^^^^^^^

Use the :api-ref:`POST /security/roles/{role_id}/rules <operation/api.controllers.security_controller.set_role_rule>` endpoint to link rules to a role. A role can have multiple rules, and you can link a rule to multiple roles.

For example, to link ``alpha_rule``, with ID ``100``, to the ``team-alpha`` role, with ID ``100``, use this request:

.. code-block:: console

   # curl -k -X POST "https://<WAZUH_MANAGER_IP_ADDRESS>:55000/security/roles/100/rules?rule_ids=100&pretty=true" -H "accept: application/json" -H "Authorization: Bearer $TOKEN"

The Wazuh manager API response is similar to the following:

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
               "users": [
                  100
               ],
               "rules": [
                  100
               ]
            }
         ],
         "total_affected_items": 1,
         "total_failed_items": 0,
         "failed_items": []
      },
      "message": "All security rules were linked to role 100",
      "error": 0
   }

.. _api_rbac_auth_context_log_in_with_an_authorization_context:

Log in with an authorization context
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Log in as ``alpha-member-1`` with an authorization context that ``alpha_rule`` matches. The command stores the token in the ``RUN_AS_TOKEN`` variable:

.. code-block:: console

   # RUN_AS_TOKEN=$(curl -s -k -u alpha-member-1:Alpha-Member-1 -X POST "https://<WAZUH_MANAGER_IP_ADDRESS>:55000/security/user/authenticate/run_as?raw=true" -H "Content-Type: application/json" -d '{"username": "alpha-member-1"}')

The token carries only the roles of the rules that match, here ``team-alpha``. A user without ``allow_run_as`` enabled, such as the ``wazuh`` user by default, gets HTTP ``403`` and error ``6004``.

Check the roles granted at login
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Send :api-ref:`GET /security/users/me/policies <operation/api.controllers.security_controller.get_user_me_policies>` with the new token to view the permissions that the matching rules grant:

.. code-block:: console

   # curl -k -s "https://<WAZUH_MANAGER_IP_ADDRESS>:55000/security/users/me/policies?pretty=true" -H "Authorization: Bearer $RUN_AS_TOKEN"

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

The response lists ``agent:read`` on ``agent:id:001`` to ``agent:id:004``, the permissions of the ``customer_x_agents`` policy in the ``team-alpha`` role.

API log for authorization context logins
----------------------------------------

An authorization context login can grant a different set of permissions each time, depending on the data sent. The API log tags each request of such a login with a fingerprint of that data, in parentheses after the username. With the fingerprint, you can trace which authorization context produced a request.

To view the log entries of the login in :ref:`Log in with an authorization context <api_rbac_auth_context_log_in_with_an_authorization_context>`, run the following command on the Wazuh manager:

.. code-block:: console

   # tail -n 2 /var/wazuh-manager/logs/api.log

The command output looks similar to this:

.. code-block:: none
   :class: output

   2026/11/29 16:09:10 INFO: alpha-member-1 (65bb998e151cddb43af3cc6f283fce8e) ::1 "POST /security/user/authenticate/run_as" with parameters {"raw": "true"} and body "<authorization context not logged; see hash_auth_context>" done in 0.308s: 200
   2026/11/29 16:09:12 INFO: alpha-member-1 (65bb998e151cddb43af3cc6f283fce8e) ::1 "GET /security/users/me/policies" with parameters {"pretty": "true"} and body {} done in 0.034s: 200

At the default ``info`` log level, the API log replaces the authorization context with a placeholder, and the hash in parentheses identifies it. The same context always gives the same hash. The log records the full context only when ``logs.level`` is ``debug`` or ``debug2``.

A request from a basic login has no fingerprint after the username, as in the following entry:

.. code-block:: none
   :class: output

   2026/11/29 16:09:12 INFO: wazuh ::1 "GET /" with parameters {"pretty": "true"} and body {} done in 0.025s: 200
