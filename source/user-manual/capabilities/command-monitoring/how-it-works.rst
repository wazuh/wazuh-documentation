.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
  :description: Learn how the Wazuh command monitoring capability works, from configuring a command to viewing findings on the Wazuh dashboard.

How it works
============

Command monitoring works on every endpoint with a Wazuh agent. A command result reaches the Wazuh dashboard as a finding in these steps:

-  You add the desired command to the Wazuh agent configuration file or remotely through the Wazuh dashboard. To distribute commands from the Wazuh dashboard, you must first enable remote command execution on the Wazuh agent, as described in :ref:`Requirements <command_monitoring_requirements_remote_command_execution>`.
-  The Wazuh agent reads the configuration and executes the command on the endpoint at the set interval.
-  The Wazuh agent sends the command output to the Wazuh manager, which turns it into an event.
-  The Wazuh manager sends the structured event to the Wazuh indexer, which applies detection rules to generate findings. You must create a detection rule for the command output first. Visit the :ref:`Create a custom rule <data_analysis_create_custom_rule>` section for the steps.
-  The Wazuh dashboard queries the Wazuh indexer and displays the findings.

The image below shows the components involved in the command monitoring process.

.. thumbnail:: /images/manual/command-monitoring/command-monitoring-workflow.png
  :title: Command monitoring workflow
  :alt: Command monitoring workflow
  :align: center
  :width: 80%

A default decoder, ``decoder/wazuh-command-monitoring/0``, handles command output, so you get events with no decoder work.

To extract custom fields from your command output, you must create a custom decoder. Visit the :doc:`Create a security analytics detection workflow </user-manual/data-analysis/detection-workflow>` section for more information.