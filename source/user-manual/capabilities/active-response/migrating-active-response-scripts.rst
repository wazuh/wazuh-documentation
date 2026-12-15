.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: Learn what changes to make to custom active response scripts when migrating from Wazuh 4.x to Wazuh 5.x.

Migrating active response scripts from Wazuh 4.x to Wazuh 5.x
================================================================

Wazuh 5.x changes how custom active response scripts are configured, triggered, and receive information from Wazuh. If you use custom active response scripts from Wazuh 4.x, update them to account for the following changes before using them with Wazuh 5.x:

-  Active response conditions move to Alerting monitors. In Wazuh 4.x, the ``<active-response>`` block in the Wazuh manager configuration specifies conditions such as rule IDs, rule levels, and rule groups that trigger a response. In Wazuh 5.x, configure these conditions through an :ref:`Active Response monitor <active_response_creating_monitor>`. The monitor contains a trigger and an Add active response action that specifies which active response configuration to execute when the conditions are met. Active response monitors evaluate each finding on its own. A Wazuh 4.x response tied to a frequency rule, such as five failed logins, now runs for every matching finding.

-  ``ar.conf`` no longer exists. In Wazuh 4.x, a script's execution information, including name, executable, type (stateless or stateful), and timeout, is defined separately in ``ar.conf`` and looked up by the agent at execution time. In Wazuh 5.x, there is no local lookup file. The same metadata is embedded directly inside the ``wazuh.active_response`` object of every message the script receives. The message includes the timeout of a stateful response, but Wazuh, not the script, schedules the ``disable`` command. As in Wazuh 4.x, a stateful script must send a ``check_keys`` message so that Wazuh schedules it.

-  The commands used to execute and revert active response actions have changed. In Wazuh 4.x, the manager sends ``"command": "add"`` to perform an action and ``"command": "delete"`` to revert it. Wazuh 5.x replaces these values with ``"command": "enable"`` and ``"command": "disable"``, respectively. Custom scripts that evaluate the command field must be updated to recognize the new values.

-  The JSON message structure has changed. In Wazuh 4.x, active response scripts receive the finding data under ``parameters.alert``, along with fields such as ``parameters.extra_args`` and ``parameters.program``. In Wazuh 5.x, the ``wazuh.active_response`` object contains the active response metadata, while relevant finding data is provided through top-level `Wazuh Common Schema <https://github.com/wazuh/wazuh-indexer-plugins/blob/main/wcs/stateless/events/main/docs/fields.csv>`__ (WCS) fields, such as ``source.ip``, ``user.name``, ``wazuh.rule.id``, and ``file.path``. Update custom scripts to read the fields of the Wazuh 5.x message, described in :ref:`Active response message structure <active_response_message_structure>`. For example, ``parameters.alert.data.srcip`` is now ``source.ip``, and the ``parameters.extra_args`` array is now the ``wazuh.active_response.extra_arguments`` string, or ``null``. To start from a working Wazuh 5.x script, use the :doc:`Python active response script sample <python-active-response-script-sample>`.

-  Wazuh 5.x replaces the firewall-specific scripts of Wazuh 4.x, such as ``firewall-drop``, ``host-deny``, and ``route-null``, with one ``block-ip`` executable for each platform. Use ``block-ip`` wherever a Wazuh 4.x active response ran one of those scripts.

-  Active response configuration no longer requires a restart. In Wazuh 5.x, creating or updating an active response configuration from the dashboard takes effect without restarting the Wazuh manager or agent.

-  Agent restart and reload actions move to the control module of the Wazuh agent. The module restarts or reloads the agent when the Wazuh manager requests it. In Wazuh 4.x, some active response scripts, such as ``restart-wazuh``/``restart.sh``, restart or reload the Wazuh agent as part of their response action. In Wazuh 5.x, redesign any custom script that relies on these actions to use the Wazuh manager API instead, such as ``PUT /agents/{agent_id}/restart``.
