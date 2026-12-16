.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: Filter the results of the Wazuh manager API with the Wazuh Query Language (WQL) through the q parameter.

Filtering data using Wazuh Query Language (WQL)
===============================================

Advanced filtering is possible using the Wazuh manager API queries. Use the ``q`` parameter to filter list results with the Wazuh Query Language (WQL). A query combines a field name, an operator, and a value, and a separator joins several queries.

-  **Field name**: Field name to filter by, where an incorrect field name returns an error
-  **Operator**: Operator to filter by:

   -  ``=``: equal to
   -  ``!=``: not equal to
   -  ``<``: less than
   -  ``>``: greater than
   -  ``~``: contains (like)
   -  ``()``: grouping operators
-  **Value**: Value to filter by
-  **Separator**: Operator to join multiple "queries":

   -  ``,``: represents an ``OR``
   -  ``;``: represents an ``AND``

.. note::

   Percent-encode reserved characters in a query, such as ``;`` as ``%3B``. The cURL ``--data-urlencode`` option does it for you.

Comparisons are not case-sensitive. For example, ``os.name=ubuntu`` matches ``Ubuntu``. This applies to endpoints that read from the Wazuh manager database, such as ``GET /agents``. Endpoints that filter their results in memory, such as ``GET /cluster/nodes``, compare values case-sensitively and don't support the ``()`` grouping operators. The ``<`` and ``>`` operators compare text character by character, so for ``os.major``, ``os.minor``, and ``os.version``, ``9`` is greater than ``18``. Use them only with values that have the same number of digits. The Wazuh manager API validates the whole query and rejects a query that doesn't follow this syntax, such as a fragment after a separator that isn't a complete term, with error ``1407``.

To filter by a date, such as ``dateAdd``, write the time in UTC with the ``Z`` suffix, for example ``dateAdd>2026-12-15T00:00:00Z``.

On the MITRE endpoints, the fields ``deprecated``, ``network_requirements``, and ``remote_support`` are booleans returned as ``0`` or ``1``. The ``=`` and ``!=`` operators also accept ``true`` and ``false`` for them, in any case, for example ``deprecated=false``. The value ``null`` with ``=`` and ``!=`` matches a field that has no value. For example, ``revoked_by=null`` returns the objects that aren't revoked, and ``revoked_by!=null`` returns the revoked ones. On the endpoints that read from the Wazuh manager database, such as ``GET /agents``, the value ``null`` also matches a field that has no value, for example ``group=null``. These endpoints recognize only lowercase ``null``. On the endpoints that filter results in memory, such as ``GET /cluster/nodes``, ``null`` is plain text.

The MITRE techniques, mitigations, groups, and software include the objects that MITRE has deprecated or revoked, next to the current ones. A deprecated object has ``deprecated`` set to ``1``. A revoked object has ``revoked_by`` set to the ID of the object that replaces it. To get only current objects, filter on both fields, for example ``q=deprecated=false;revoked_by=null`` on ``GET /mitre/mitigations``.

Some agent endpoints also accept filter parameters in addition to ``q``. :api-ref:`GET /agents <operation/api.controllers.agent_controller.get_agents>`, :api-ref:`DELETE /agents <operation/api.controllers.agent_controller.delete_agents>`, :api-ref:`PUT /agents/upgrade <operation/api.controllers.agent_controller.put_upgrade_agents>`, and :api-ref:`PUT /agents/upgrade_custom <operation/api.controllers.agent_controller.put_upgrade_custom_agents>` accept ``os.arch``, ``os.major``, ``os.minor``, ``os.name``, ``os.platform``, ``os.type``, ``os.version``, ``version``, ``group``, ``name``, ``ip``, and ``registerIP``.

Examples
--------

The commands in this section send a JWT stored in ``TOKEN``, as described in :ref:`Authentication <api_getting_started_authentication>`. Replace ``<WAZUH_MANAGER_IP_ADDRESS>`` with the IP address of the Wazuh manager. For example, to filter Ubuntu Wazuh agents with a major version higher than 20, use the following query. Remember that the value of the parameter ``q`` is being encoded with ``--data-urlencode``:

.. code-block:: console

   # curl -G --data-urlencode "q=os.name=ubuntu;os.major>20" -k -X GET "https://<WAZUH_MANAGER_IP_ADDRESS>:55000/agents?limit=500&pretty=true&select=id,name,os.name,os.version,os.major" -H "Authorization: Bearer $TOKEN"

The command output looks similar to this:

.. code-block:: json
   :class: output

   {
      "data": {
         "affected_items": [
            {
               "os": {
                  "major": "24",
                  "name": "Ubuntu",
                  "version": "24.04.5 LTS (Noble Numbat)"
               },
               "id": "001",
               "name": "Ubuntu-24.04"
            }
         ],
         "total_affected_items": 1,
         "total_failed_items": 0,
         "failed_items": []
      },
      "message": "All selected agents information was returned",
      "error": 0
   }

You can use the same field more than once to narrow the result. The following query gets Ubuntu agents with a major version higher than 20 and lower than 30:

.. code-block:: console

   # curl -G --data-urlencode "q=os.name=ubuntu;os.major>20;os.major<30" -k -X GET "https://<WAZUH_MANAGER_IP_ADDRESS>:55000/agents?limit=500&pretty=true&select=id,name,os.name,os.version,os.major" -H "Authorization: Bearer $TOKEN"

The response lists the matching agent:

.. code-block:: none
   :class: output

   {
      "data": {
         "affected_items": [
            { "id": "001", "name": "Ubuntu-24.04", "os": { "major": "24", "name": "Ubuntu", ... } }
         ],
         "total_affected_items": 1,
         ...
   }

The following query uses the OR (``,``) and contains (``~``) operators. It gets the Wazuh agents whose operating system name contains ``ubuntu`` or ``windows``:

.. code-block:: console

   # curl -G --data-urlencode "q=os.name~ubuntu,os.name~windows" -k -X GET "https://<WAZUH_MANAGER_IP_ADDRESS>:55000/agents?limit=500&pretty=true&select=id,name,os.name,os.version,os.major" -H "Authorization: Bearer $TOKEN"

The response lists the matching agents:

.. code-block:: none
   :class: output

   {
      "data": {
         "affected_items": [
            { "id": "001", "name": "Ubuntu-24.04", "os": { "major": "24", "name": "Ubuntu", ... } },
            { "id": "002", "name": "Windows-11", "os": { "major": "10", "name": "Microsoft Windows 11 Pro", ... } }
         ],
         "total_affected_items": 2,
         ...
   }

The following example combines multiple operators. It gets the Wazuh agents with an ID lower than ``003`` whose operating system name contains ``windows`` or ``ubuntu``:

.. code-block:: console

   # curl -G --data-urlencode "q=id<003;(os.name~windows,os.name~ubuntu)" -k -X GET "https://<WAZUH_MANAGER_IP_ADDRESS>:55000/agents?limit=500&pretty=true&select=id,name,os.name,os.version,os.major" -H "Authorization: Bearer $TOKEN"

The response lists the matching agents:

.. code-block:: none
   :class: output

   {
      "data": {
         "affected_items": [
            { "id": "001", "name": "Ubuntu-24.04", "os": { "major": "24", "name": "Ubuntu", ... } },
            { "id": "002", "name": "Windows-11", "os": { "major": "10", "name": "Microsoft Windows 11 Pro", ... } }
         ],
         "total_affected_items": 2,
         ...
   }

The following query gets agents with an ID higher than 0 that run on Windows or whose operating system major version is 22 or 24:

.. code-block:: console

   # curl -G --data-urlencode "q=id>0;(os.name~windows,(os.major=22,os.major=24))" -k -X GET "https://<WAZUH_MANAGER_IP_ADDRESS>:55000/agents?limit=500&pretty=true&select=id,name,os.name,os.version,os.major" -H "Authorization: Bearer $TOKEN"

The response lists the matching agents:

.. code-block:: none
   :class: output

   {
      "data": {
         "affected_items": [
            { "id": "001", "name": "Ubuntu-24.04", "os": { "major": "24", "name": "Ubuntu", ... } },
            { "id": "002", "name": "Windows-11", "os": { "major": "10", "name": "Microsoft Windows 11 Pro", ... } }
         ],
         "total_affected_items": 2,
         ...
   }
